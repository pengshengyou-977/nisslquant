# -*- coding: utf-8 -*-
"""ROI 内“建议参考点”：自动寻找浅染与深染参考点（各至多 3 处，仅依赖 NumPy/OpenCV）。

思路（与界面提示“浅染选较浅、均匀的神经毡；深染选最深、细胞最密集处”一致）
---------------------------------------------------------------------
1. 只在 ROI 内部搜索（向内缩 10 px，保证 15×15 px 参考块完整落在 ROI 内）；
2. 用 15×15 中值滤波得到每个像素的“局部代表强度”，与软件取参考块的方式一致，且对
   孤立噪点/小沉淀稳健；
3. 排除不可靠位置：过饱和（R ≤ saturation_level 的像素占比 > 15%）、近空白（≥244 且局部
   标准差 < 8）、以及梯度处于 ROI 内最高 30% 的边缘/折痕/刀痕处；
4. 沿 ROI 的主轴（主成分方向）把 ROI 分成上 / 中 / 下 3 段：
   - 深染点：每段内取局部中位强度最小（最深）的位置；
   - 浅染点：每段内取局部中位强度最接近 ROI 内 60 百分位、且局部标准差最小（最均匀）的
     位置——即“较浅、均匀的神经毡”，避免把空白孔洞或过曝处当作浅染参考；
   - 同类点之间保持最小间距（≥ max(3×patch_radius, 24) px）。
5. 返回候选坐标供界面填入；结果仅为建议，使用者可右键撤销、重选或「返回修改」。

返回 dict：light_pts / dark_pts（[(x, y), ...]）、light_target（浅染目标灰度）、
n_light / n_dark；ROI 过小或无法生成时返回 None。
"""
from __future__ import annotations

from typing import Dict, List, Optional, Sequence, Tuple

import cv2
import numpy as np


def suggest_reference_points(rgb: np.ndarray,
                             roi_mask: np.ndarray,
                             channel: int = 0,
                             n_points: int = 3,
                             patch_radius: int = 7,
                             saturation_level: float = 2.0,
                             light_percentile: float = 60.0) -> Optional[Dict]:
    """在 ROI 内自动寻找浅染/深染参考点。

    参数
    ----
    rgb : H×W×3 uint8 图像
    roi_mask : H×W 布尔掩膜（已闭合的 ROI）
    channel : 颜色通道（0=R，1=G，2=B）
    n_points : 每类参考点数量上限（1–3，默认 3）
    patch_radius : 参考块半径（px，默认 7 → 15×15）
    saturation_level : 过饱和阈值（与 Params.saturation_level 一致，默认 2）
    light_percentile : 浅染目标在 ROI 局部中位强度中的百分位（默认 60）
    """
    if rgb is None or roi_mask is None:
        return None
    mask = np.asarray(roi_mask).astype(bool)
    if mask.shape[:2] != rgb.shape[:2] or mask.sum() < 500:
        return None
    ch = rgb[:, :, int(channel)].astype(np.float32)
    h, w = ch.shape
    k = max(3, 2 * int(patch_radius) + 1)

    # 1) ROI 内缩：参考块（k×k）完整落在 ROI 内
    inner = None
    for margin in (int(patch_radius) + 3, int(patch_radius), max(2, int(patch_radius) - 4)):
        ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * margin + 1, 2 * margin + 1))
        cand = cv2.erode(mask.astype(np.uint8), ker).astype(bool)
        if cand.sum() >= max(1500, k * k * 6):
            inner = cand
            break
    if inner is None:
        inner = cv2.erode(mask.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    if inner.sum() < 200:
        return None

    # 2) 局部统计量
    ch8 = np.clip(ch, 0, 255).astype(np.uint8)
    med = cv2.medianBlur(ch8, k).astype(np.float32)          # 局部中位强度
    mean = cv2.boxFilter(ch, -1, (k, k))
    sq = cv2.boxFilter(ch * ch, -1, (k, k))
    std = np.sqrt(np.maximum(sq - mean * mean, 0.0))         # 局部标准差（纹理/均匀度）
    satfrac = cv2.boxFilter((ch <= float(saturation_level)).astype(np.float32), -1, (k, k))
    gb = cv2.GaussianBlur(ch, (0, 0), 2.0)
    grad = cv2.magnitude(cv2.Sobel(gb, cv2.CV_32F, 1, 0, ksize=3),
                         cv2.Sobel(gb, cv2.CV_32F, 0, 1, ksize=3))
    blank = (med >= 244) & (std < 8)
    # 3) 有效位置：避开边缘/折痕（梯度前 70%）、过饱和沉淀与近空白区
    g_thr = float(np.percentile(grad[inner], 70))
    base = inner & (satfrac < 0.15) & (~blank) & (grad <= g_thr)
    if base.sum() < 500:
        base = inner & (~blank)
    if base.sum() < 50:
        base = inner

    # 4) 沿 ROI 主轴分带（上 / 中 / 下）
    ys, xs = np.nonzero(inner)
    pts = np.stack([xs, ys], 1).astype(np.float32)
    mu = pts.mean(0)
    cov = np.cov((pts - mu).T) if len(pts) > 2 else np.eye(2)
    _, vecs = np.linalg.eigh(cov)
    axis = vecs[:, -1]
    if axis[1] < 0:
        axis = -axis
    t = (pts - mu) @ axis
    tlo, thi = np.percentile(t, [2, 98])
    tt = np.full((h, w), np.nan, dtype=np.float32)
    tt[ys, xs] = t

    n = int(max(1, min(3, int(n_points))))
    edges = np.linspace(tlo, thi, n + 1)
    light_target = float(np.percentile(med[inner], light_percentile))
    min_sep = max(3 * int(patch_radius), 24)

    def pick(side: str, suppress: np.ndarray) -> List[Tuple[float, float]]:
        out: List[Tuple[float, float]] = []
        for b in range(n):
            band = (tt >= edges[b]) & ((tt <= edges[b + 1]) if b == n - 1 else (tt < edges[b + 1]))
            valid = base & band
            if valid.sum() < 50:
                valid = inner & band
            if valid.sum() == 0:
                continue
            for _ in range(8):
                valid = valid & (suppress == 0)
                if valid.sum() < 30:
                    break
                if side == "dark":
                    score = -med
                else:
                    score = -np.abs(med - light_target) - 1.0 * std
                vals = np.where(valid, score, -np.inf)
                y, x = np.unravel_index(int(np.argmax(vals)), vals.shape)
                if not np.isfinite(vals[y, x]):
                    break
                if all((x - px) ** 2 + (y - py) ** 2 >= min_sep ** 2 for px, py in out):
                    out.append((float(x), float(y)))
                    cv2.circle(suppress, (int(x), int(y)), int(min_sep), 1, -1)
                    break
                cv2.circle(suppress, (int(x), int(y)), int(min_sep), 1, -1)
        return out

    suppress = np.zeros((h, w), dtype=np.uint8)
    light = pick("light", suppress)
    dark = pick("dark", suppress)
    if not light and not dark:
        return None
    return {"light_pts": light, "dark_pts": dark, "light_target": round(light_target, 2),
            "n_light": len(light), "n_dark": len(dark)}
