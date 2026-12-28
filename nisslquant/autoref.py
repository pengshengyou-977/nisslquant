# -*- coding: utf-8 -*-
"""ROI 内“建议参考点”：自动寻找浅染与深染参考点（各至多 3 处，仅依赖 NumPy/OpenCV）。

v1.12 起，深染点改为“局部深染斑块核心”法：先在 ROI 内找出局部深染区（15×15 局部中值
低于 ROI 内 15 百分位），腐蚀 15×15 得到“核心”，只有整个 15×15 参考块都落在深染区内的
位置才可选点，再在核心里取最暗者——保证红色参考点完全落在深染斑块内部，而不是压在深染
与浅染的交界处。

步骤
----
1. 只在 ROI 内部搜索（向内缩 10 px，保证 15×15 px 参考块完整落在 ROI 内）；
2. 用 15×15 中值滤波得到每个像素的“局部代表强度”（与软件取参考块的方式一致，抗噪点）；
3. 排除不可靠位置：过饱和（R ≤ saturation_level 的像素占比 > 15%）、近空白（≥244 且局部
   标准差 < 8）、梯度处于 ROI 内最高 30% 的边缘/折痕/刀痕处；
4. 沿 ROI 主轴（主成分方向）把 ROI 分上 / 中 / 下 3 段，每段取至多 1 个点：
   - 深染点（局部核心法）：阈值取 ROI 内局部中值的 15 百分位 → 深染掩膜 → 15×15 腐蚀得到
     核心 → 在“核心 ∩ 有效位置 ∩ 本段”内取局部中值最小（最深）者；某段无核心时依次放宽
     到 20 / 25 百分位、11×11 / 9×9 腐蚀，最后才退化为直接取本段最深位置；
   - 浅染点：局部中位强度最接近 ROI 内 60 百分位、且局部标准差最小（最均匀）的有效位置——
     即“较浅、均匀的神经毡”，刻意不取最亮处，避免把空白孔洞或过曝区当作浅染参考；
   - 同类点之间保持 ≥ max(3×参考块半径, 24) px 的间距。

返回 dict：light_pts / dark_pts（[(x, y), ...]）、light_target、n_light、n_dark；
ROI 过小或无法生成时返回 None。
"""
from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import cv2
import numpy as np


def suggest_reference_points(rgb: np.ndarray,
                             roi_mask: np.ndarray,
                             channel: int = 0,
                             n_points: int = 3,
                             patch_radius: int = 7,
                             saturation_level: float = 2.0,
                             light_percentile: float = 60.0,
                             dark_percentile: float = 15.0) -> Optional[Dict]:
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
    dark_percentile : 深染掩膜阈值在 ROI 局部中位强度中的百分位（默认 15）
    """
    if rgb is None or roi_mask is None:
        return None
    mask = np.asarray(roi_mask).astype(bool)
    if mask.shape[:2] != rgb.shape[:2] or mask.sum() < 500:
        return None
    ch = rgb[:, :, int(channel)].astype(np.float32)
    h, w = ch.shape
    r = int(patch_radius)
    k = max(3, 2 * r + 1)

    # 1) ROI 内缩：参考块（k×k）完整落在 ROI 内
    inner = None
    for margin in (r + 3, r, max(2, r - 4)):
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
    min_sep = max(3 * r, 24)
    suppress = np.zeros((h, w), dtype=np.uint8)

    def band_mask(b: int) -> np.ndarray:
        return (tt >= edges[b]) & ((tt <= edges[b + 1]) if b == n - 1 else (tt < edges[b + 1]))

    # 5a) 浅染点：较浅、均匀的神经毡
    light: List[Tuple[float, float]] = []
    for b in range(n):
        valid = base & band_mask(b) & (suppress == 0)
        if valid.sum() < 50:
            valid = inner & band_mask(b) & (suppress == 0)
        if valid.sum() == 0:
            continue
        for _ in range(8):
            score = -np.abs(med - light_target) - 1.0 * std
            vals = np.where(valid, score, -np.inf)
            y, x = np.unravel_index(int(np.argmax(vals)), vals.shape)
            if not np.isfinite(vals[y, x]):
                break
            light.append((float(x), float(y)))
            cv2.circle(suppress, (int(x), int(y)), int(min_sep), 1, -1)
            break

    # 5b) 深染点：深染斑块核心（15×15 参考块完全落在深染区内）
    #     逐级放宽：(阈值百分位, 腐蚀核大小)
    dark_tiers = [(dark_percentile, k), (dark_percentile + 5, k), (dark_percentile + 10, k),
                  (dark_percentile, max(5, k - 4)), (dark_percentile + 5, max(5, k - 4)),
                  (dark_percentile + 10, max(5, k - 4)),
                  (dark_percentile, max(3, k - 6)), (100, max(3, k - 6))]
    dark_cache = {}

    def dark_maps(pct: float):
        if pct not in dark_cache:
            T = np.inf if pct >= 100 else float(np.percentile(med[inner], min(pct, 99.0)))
            dm = ((med <= T) & inner).astype(np.uint8)
            dm = cv2.morphologyEx(dm, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
            dark_cache[pct] = dm
        return dark_cache[pct]

    dark: List[Tuple[float, float]] = []
    dark_tier: List[int] = []
    for b in range(n):
        band = band_mask(b)
        found = None
        for ti, (pct, ek) in enumerate(dark_tiers):
            dm = dark_maps(pct)
            core = cv2.erode(dm, np.ones((ek, ek), np.uint8)).astype(bool)
            valid = core & base & band & (suppress == 0)
            if valid.sum() == 0:
                continue
            vals = np.where(valid, med, np.inf)
            y, x = np.unravel_index(int(np.argmin(vals)), vals.shape)
            found = (float(x), float(y), ti)
            break
        if found is None:
            continue
        x, y, ti = found
        dark.append((x, y))
        dark_tier.append(ti)
        cv2.circle(suppress, (int(x), int(y)), int(min_sep), 1, -1)

    if not light and not dark:
        return None
    return {"light_pts": light, "dark_pts": dark, "light_target": round(light_target, 2),
            "n_light": len(light), "n_dark": len(dark), "dark_tier": dark_tier}
