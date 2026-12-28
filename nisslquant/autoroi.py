# -*- coding: utf-8 -*-
"""DG 颗粒层“建议 ROI”的经典图像处理实现（仅依赖 NumPy/OpenCV）。

流程：Otsu 深染像素 → 高斯密度 → 高密度带 → 闭运算 → 最大连通域 → 填洞。
返回可编辑的多边形与形态质控指标；不保证正确，仅作为人工勾画的起点。
"""
from __future__ import annotations

from typing import Dict, List, Optional

import cv2
import numpy as np


def suggest_roi(rgb: np.ndarray, um_per_px: float = 0.4975,
                sigma: float = 20.0, percentile: float = 80.0) -> Optional[Dict]:
    """返回 dict：polygon, mask, area_px, area_mm2, width_px, solidity,
    border_frac, plausible。无法生成时返回 None。"""
    if rgb is None or rgb.ndim != 3:
        return None
    R = rgb[:, :, 0].astype(np.uint8)
    _, dark = cv2.threshold(R, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    cell = (dark > 0).astype(np.float32)
    dens = cv2.GaussianBlur(cell, (0, 0), sigmaX=sigma, sigmaY=sigma)
    thr = float(np.percentile(dens, percentile))
    band = (dens >= thr).astype(np.uint8)

    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))
    band = cv2.morphologyEx(band, cv2.MORPH_CLOSE, k)

    n, lab, stats, _ = cv2.connectedComponentsWithStats(band, 8)
    if n <= 1:
        return None
    idx = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    mask = (lab == idx).astype(np.uint8)
    cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not cnts:
        return None
    c = max(cnts, key=cv2.contourArea)
    if cv2.contourArea(c) < 500:
        return None
    filled = np.zeros_like(mask)
    cv2.drawContours(filled, [c], -1, 1, -1)

    poly = cv2.approxPolyDP(c, 3.0, True).reshape(-1, 2).astype(float)
    area = int(filled.sum())
    dist = cv2.distanceTransform(filled, cv2.DIST_L2, 5)
    width = float(dist.max() * 2)
    hull = cv2.convexHull(c)
    solidity = float(cv2.contourArea(c) / max(cv2.contourArea(hull), 1.0))

    h, w = filled.shape
    border = np.zeros_like(filled, bool)
    m = 5
    border[:m, :] = border[-m:, :] = True
    border[:, :m] = border[:, -m:] = True
    border_frac = float((filled.astype(bool) & border).sum() / max(area, 1))
    area_frac = float(area / (h * w))

    # 面积占比下限 0.13 由 49 张验证图校准：Dice<0.6 的 10 张全部低于此值，
    # Dice>=0.8 的 31 张均高于此值；只覆盖颗粒层一部分时给出警示
    plausible = (0.13 < area_frac < 0.5) and (solidity > 0.25) and (border_frac < 0.2)
    return {
        "polygon": [(float(x), float(y)) for x, y in poly],
        "mask": filled.astype(bool),
        "area_px": area,
        "area_mm2": area * um_per_px ** 2 / 1e6,
        "width_px": width,
        "solidity": solidity,
        "border_frac": border_frac,
        "area_frac": area_frac,
        "plausible": bool(plausible),
    }
