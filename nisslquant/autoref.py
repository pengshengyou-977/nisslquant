# -*- coding: utf-8 -*-
"""ROI 内“建议参考点”：自动寻找浅染与深染参考点（各至多 3 处，仅依赖 NumPy/OpenCV）。

v1.12 起，深染点采用“局部深染斑块核心”法：先在 ROI 内找出局部深染区（15×15 局部中值
低于 ROI 内 15 百分位），腐蚀 15×15 得到“核心”，只有整个 15×15 参考块都落在深染区内的
位置才可选点——保证红色参考点完全落在深染斑块内部，而不是压在深染与浅染的交界处。

v1.17 起两处调整（按 40× DG 人工标注 25 张的核对结果）：
- 浅染点目标由 ROI 内局部中值的 60 百分位改为 50 百分位：原 60 百分位使自动 L 平均比人工
  浅染点高 10.5 灰度、阈值中点偏高 5.7 灰度；改为 50 百分位后 L 差 +0.4、中点差 −0.3；
- 深染点不再按 ROI 主轴分带，而是在全部 ROI 的深染核心中取“最深的 3 处”（彼此间距 ≥
  dark_sep_px，默认 80 px；相当于按“刻意取最深”的口径），核心做法不变：原分带法在某段
  没有很深的斑块时会把较浅的点也并入中位强度（如 3-184 的 D 偏高 36 灰度），改为全局取最
  深后 D 差 −1.1（|差| 最大 3.0）。

步骤
----
1. 只在 ROI 内部搜索（向内缩 10 px，保证 15×15 px 参考块完整落在 ROI 内）；
2. 用 15×15 中值滤波得到每个像素的“局部代表强度”（与软件取参考块的方式一致，抗噪点）；
3. 排除不可靠位置：浅染点避开过饱和（R ≤ saturation_level 的像素占比 > 15%）、近空白
   （≥244 且局部标准差 < 8）与边缘/折痕/刀痕；深染点按“刻意取最深”的口径**允许**极深/过饱和
   像素（只避开近空白与高梯度边缘）；
4. 浅染点：沿 ROI 主轴（主成分方向）把 ROI 分上 / 中 / 下 3 段，每段取局部中位强度最接近
   ROI 内 50 百分位、且局部标准差最小（最均匀）的有效位置——即“较浅、均匀的神经毡”，
   刻意不取最亮处，避免把空白孔洞或过曝区当作浅染参考；同类点间距 ≥ max(3×参考块半径, 24) px；
5. 深染点（局部核心法，全局取最深）：阈值取 ROI 内局部中值的 15 百分位 → 深染掩膜（3×3 开
   运算）→ 15×15 腐蚀得到核心 → 在“核心 ∩ 有效位置”内取局部中值最小（最深）者，随后抑制
   其周围 dark_sep_px 范围再取下一个，至多 n 个；无可用核心时依次放宽到 20 / 25 百分位、
   11×11 / 9×9 腐蚀，最后才退化为直接取全局最深位置；间距过大取不满时自动减半再取。

返回 dict：light_pts / dark_pts（[(x, y), ...]）、light_target、n_light、n_dark、dark_tier；
ROI 过小或无法生成时返回 None。

v1.18 说明（浅染点“神经毡特征”的验证结论 + 稳健性自检字段）
------------------------------------------------------------
按计划尝试过用“神经毡特征”改进浅染点，在 40× DG 人工标注 25 张（人工 ROI 内，
对照人工浅染点中位强度 L）上均未优于现有规则（现有：dL 均值 +1.1、SD 11.8、|差| 9.5、
最大 26.5 灰度；dmid SD 6.0、最大 13.2）：
- 邻域暗像素占比惩罚（σ = 20/30/50 µm，权重 60/120/250 px）：dL SD 11.6–12.0，无改善；
- 距离变换避让深染区、每带独立目标、带数 1–7、ROI 内缩 20/30 px：均无改善（等于或略差）；
- 目标改由直方图估计：Otsu 阈值（|差| 25.6）、浅峰众数（38.4）、“神经毡类”中位（47.1）、
  全直方图众数（13.9，最大 110）都远差于 ROI 局部中位 50 百分位（|差| 9.4）；
- 目标百分位随对比度自适应（40×/20× 人工点百分位中位 50/43，与 L−D 相关）：用人工对比度
  时看似有效（SD 11.8→10.5），但那含泄漏；改用自动代理对比度（ROI 局部中位 50 百分位 −
  自动深染点 D）后 40× 无改善（SD 11.6–12.2），20× 仅均值 +3.6→+1.8、|差| 7.5→7.2。
原因：人工浅染点在 ROI 局部中位分布中的百分位本身散布很宽（p10 25、p90 81），其偏差已属
标注者间变异，单凭图像无法再预测。故浅染/深染选点规则保持 v1.17 不变。
v1.18 只新增诊断字段供质控与界面提示：light_value、dark_value（与软件同一算法：参考块
像素合并取中位）、contrast = light_value − dark_value、light_std（浅染点处局部标准差中位）、
low_contrast（contrast < contrast_min，默认 30 灰度；40× 25 张仅 2-A80 为 25 灰度被标出，提示参考点需人工核对）。
"""
from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import cv2
import numpy as np

from .calibration import patch_values


def suggest_reference_points(rgb: np.ndarray,
                             roi_mask: np.ndarray,
                             channel: int = 0,
                             n_points: int = 3,
                             patch_radius: int = 7,
                             saturation_level: float = 2.0,
                             light_percentile: float = 50.0,
                             dark_percentile: float = 15.0,
                             dark_sep_px: int = 80,
                             contrast_min: float = 30.0) -> Optional[Dict]:
    """在 ROI 内自动寻找浅染/深染参考点。

    参数
    ----
    rgb : H×W×3 uint8 图像
    roi_mask : H×W 布尔掩膜（已闭合的 ROI）
    channel : 颜色通道（0=R，1=G，2=B）
    n_points : 每类参考点数量上限（1–3，默认 3）
    patch_radius : 参考块半径（px，默认 7 → 15×15）
    saturation_level : 过饱和阈值（与 Params.saturation_level 一致，默认 2）
    light_percentile : 浅染目标在 ROI 局部中位强度中的百分位（默认 50）
    dark_percentile : 深染掩膜阈值在 ROI 局部中位强度中的百分位（默认 15）
    dark_sep_px : 深染点之间的最小间距（px，默认 80；取不满时自动减半）
    contrast_min : 对比度诊断下限（灰度，默认 30；低于此值 low_contrast=True）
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
    # 图像边缘再内缩 r 像素：cv2.erode 默认把图像外当作“内侧”，ROI 触到图像边时需手工去掉边框，
    # 保证 15×15 参考块完整落在图像内（不出现半个参考块）
    if h > 2 * r and w > 2 * r:
        inner[:r, :] = False
        inner[-r:, :] = False
        inner[:, :r] = False
        inner[:, -r:] = False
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
    # 浅染点：避开过饱和沉淀、近空白与边缘
    base_l = inner & (satfrac < 0.15) & (~blank) & (grad <= g_thr)
    # 深染点：按使用者口径“刻意选最深的点”，允许 R <= saturation_level 的极深像素，只避开空白与边缘
    base_d = inner & (~blank) & (grad <= g_thr)
    if base_l.sum() < 500:
        base_l = inner & (~blank)
    if base_d.sum() < 500:
        base_d = inner & (~blank)
    if base_l.sum() < 50:
        base_l = inner
    if base_d.sum() < 50:
        base_d = inner

    # 4) 沿 ROI 主轴分带（上 / 中 / 下；用于浅染点）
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

    # 5a) 浅染点：较浅、均匀的神经毡（每段至多 1 个）
    light: List[Tuple[float, float]] = []
    for b in range(n):
        valid = base_l & band_mask(b) & (suppress == 0)
        if valid.sum() < 50:
            valid = inner & band_mask(b) & (suppress == 0)
        if valid.sum() == 0:
            continue
        score = -np.abs(med - light_target) - 1.0 * std
        vals = np.where(valid, score, -np.inf)
        y, x = np.unravel_index(int(np.argmax(vals)), vals.shape)
        if not np.isfinite(vals[y, x]):
            continue
        light.append((float(x), float(y)))
        cv2.circle(suppress, (int(x), int(y)), int(min_sep), 1, -1)

    # 5b) 深染点：深染斑块核心（15×15 参考块完全落在深染区内），全局取最深 + 间距抑制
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
    sep0 = int(max(12, dark_sep_px))
    for sep in (sep0, max(12, sep0 // 2), 12):
        while len(dark) < n:
            found = None
            for ti, (pct, ek) in enumerate(dark_tiers):
                dm = dark_maps(pct)
                core = cv2.erode(dm, np.ones((ek, ek), np.uint8)).astype(bool)
                valid = core & base_d & (suppress == 0)
                if valid.sum() == 0:
                    continue
                vals = np.where(valid, med, np.inf)
                y, x = np.unravel_index(int(np.argmin(vals)), vals.shape)
                found = (float(x), float(y), ti)
                break
            if found is None:
                break
            x, y, ti = found
            dark.append((x, y))
            dark_tier.append(ti)
            cv2.circle(suppress, (int(x), int(y)), int(sep), 1, -1)
        if len(dark) >= n:
            break

    if not light and not dark:
        return None
    # v1.18 稳健性自检字段（不影响选点，只用于质控与界面提示）
    lv = patch_values(ch, light, r) if light else np.array([], dtype=np.float32)
    dv = patch_values(ch, dark, r) if dark else np.array([], dtype=np.float32)
    light_value = float(np.median(lv)) if lv.size else None
    dark_value = float(np.median(dv)) if dv.size else None
    contrast = (light_value - dark_value) if (light_value is not None and dark_value is not None) else None
    light_std = float(np.median([std[int(y), int(x)] for x, y in light])) if light else None
    low_contrast = bool(contrast is not None and contrast < float(contrast_min))
    return {"light_pts": light, "dark_pts": dark, "light_target": round(light_target, 2),
            "n_light": len(light), "n_dark": len(dark), "dark_tier": dark_tier,
            "light_value": None if light_value is None else round(light_value, 1),
            "dark_value": None if dark_value is None else round(dark_value, 1),
            "contrast": None if contrast is None else round(contrast, 1),
            "light_std": None if light_std is None else round(light_std, 1),
            "low_contrast": low_contrast, "contrast_min": float(contrast_min)}
