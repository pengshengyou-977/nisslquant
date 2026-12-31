# -*- coding: utf-8 -*-
"""DG 颗粒层“建议 ROI”的经典图像处理实现（仅依赖 NumPy/OpenCV）。

v1.15 算法（尺度自适应 + 物理厚度先验的候选选择）
------------------------------------------------
1. Otsu 分出深染（细胞）像素 → 高斯密度图 D = G(σ=10 µm) 估计局部细胞密度；
   σ 与闭运算核都按 µm/px 换算成像素（40× 0.25 µm/px：σ=40 px、闭运算≈34 px；
   20× 0.4975 µm/px：σ≈20 px、闭运算≈17 px），不再写死像素值。
2. 多阈值候选：对密度图取一组阈值——Otsu（在密度图上）以及 55～90 百分位（步长 5）——
   各自做闭运算、取最大连通域并填洞，得到若干候选轮廓。
3. 候选过滤：面积占比 5%～50%、贴边像素 <15%。
4. **按颗粒层的物理厚度选候选**：DG 颗粒细胞层是一条厚度相对稳定的带（本课题 49 张 20×
   手工轮廓平均宽度 50～70 µm、中位约 60 µm；25 张 40× 手工轮廓 47～64 µm、中位 55 µm）。
   用“平均宽度” w = 2·面积 / 周长（µm）衡量每条候选带；取 w 最接近 58 µm 的候选，
   并列时取带内平均密度更高者。这样不再用“全图最高 20%”这一固定面积上限，也没有
   固定的面积先验，而是用生物学上可解释的层厚先验来自适应地选阈值。
5. 返回可编辑多边形与形态质控指标；人工确认后才能用于计算。

v1.16 增加“过染兜底”
--------------------
个别切片整体染色过深（背景神经毡也被染成深蓝），R 通道 Otsu 会把大半张图判为“细胞”
（如 2-A80：Otsu 判为深染的像素占 82%，正常切片约 18%～30%，20× 过染切片 39%～88%），
二值细胞掩膜失去对比，密度图在整张图上都接近 1，候选取到的是连成一片的背景大块
（2-A80 Dice 仅 0.436）。当 Otsu 深染像素占全图 > 1/3 时，改用连续“暗度” 1 − R/255
的高斯密度图（同一 σ、同一闭运算与候选阈值规则、同一厚度先验）作为密度场；
候选阈值名以 “D-” 前缀标识（如 D-otsu、D-p70），返回字段 mode = "darkness"。

验证（见 13_自动ROI/40倍DG自动验证/）：
- 40× DG 人工标注 25 张：Dice 中位 0.935、均值 0.928，25/25 ≥0.8（v1.15：0.935 / 0.912，
  24/25 ≥0.8，2-A80 为 0.436 → v1.16 为 0.848）；
- 20× 旧 49 张基准：Dice 中位 0.897、均值 0.896，49/49 ≥0.8（v1.15：0.883 / 0.766，32/8/9）。

v1.18 增加“双密度场候选 + 候选列表 + 置信度”
--------------------------------------------
- 两套密度场（A：Otsu 细胞密度；B：暗度 1 − R/255 密度）总是同时计算，各出 9 个阈值候选；
  选中带的主场仍按 v1.16 规则（Otsu 细胞占比 > 1/3 用 B，否则用 A）——实测把两场候选
  混在一起按宽度排序会让部分正常切片错选到暗度场的候选（40× 均值 0.928 → 0.923，
  20× 0.896 → 0.828），主场规则最优，故保留。
- 返回 top-3 无重叠候选（candidates，第 1 个即选中带；备选来自两场，按 |w − 58 µm| 排序，
  与已选候选 IoU ≥ 0.95 视为同一候选不重复列出），界面可一键切换备选。
- 置信度：iou_other = 选中带与另一密度场全部候选的最大 IoU（两场互证）；再结合与最佳
  不重叠备选的宽度差 w_gap，confidence = 0.5·min(max(w_gap,0),20)/20 + 0.5·iou_other；
  iou_other < 0.5 或形态不合理（plausible=False）时 low_confidence=True。
  在 40× 25 张 + 20× 49 张上：iou_other 与 Dice 的相关系数 0.54（40×）/ 0.66（20×），
  iou_other < 0.5 标出 1/25（40×）与 9/49（20×，其中 7/49 Dice < 0.87）的困难图。
"""
from __future__ import annotations

from typing import Dict, List, Optional

import cv2
import numpy as np


def _iou(a: np.ndarray, b: np.ndarray) -> float:
    inter = float(np.logical_and(a, b).sum())
    union = float(a.sum() + b.sum()) - inter
    return inter / max(union, 1.0)


def _field_candidates(base: np.ndarray, prefix: str, um: float, sigma_um: float,
                      ker: np.ndarray, border: np.ndarray) -> List[Dict]:
    """对一张密度场出 9 个阈值候选（otsu + p55～p90）。"""
    H, W = base.shape
    sig = max(1.0, sigma_um / um)
    dens = cv2.GaussianBlur(base, (0, 0), sigmaX=sig, sigmaY=sig)
    dens = dens - float(dens.min())
    dmax = float(dens.max())
    if dmax <= 1e-6:
        return []
    dn = dens / dmax
    d8 = np.clip(dn * 255.0, 0, 255).astype(np.uint8)
    th_o, _ = cv2.threshold(d8, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    thresholds = [(prefix + "otsu", th_o / 255.0)]
    for p in range(55, 91, 5):
        thresholds.append((prefix + "p%d" % p, float(np.percentile(dn, p))))

    cands: List[Dict] = []
    for name, T in thresholds:
        band = (dn >= T).astype(np.uint8)
        band = cv2.morphologyEx(band, cv2.MORPH_CLOSE, ker)
        n, lab, stats, _ = cv2.connectedComponentsWithStats(band, 8)
        if n <= 1:
            continue
        idx = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        mask = (lab == idx).astype(np.uint8)
        cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not cnts:
            continue
        c = max(cnts, key=cv2.contourArea)
        if cv2.contourArea(c) < 500:
            continue
        filled = np.zeros_like(mask)
        cv2.drawContours(filled, [c], -1, 1, -1)
        area = int(filled.sum())
        per = cv2.arcLength(c, True)
        width_um = 2.0 * area / max(per, 1.0) * um
        border_frac = float((filled.astype(bool) & border).sum() / max(area, 1))
        mean_d = float(dn[filled > 0].mean())
        cands.append(dict(name=name, c=c, filled=filled.astype(bool), area=area, width_um=width_um,
                          border_frac=border_frac, mean_d=mean_d, area_frac=area / (H * W)))
    return cands


def _describe(cand: Dict, um: float, selected: bool = False) -> Dict:
    """把内部候选转成对外返回的候选条目（多边形 + 掩膜 + 指标）。"""
    c = cand["c"]
    filled = cand["filled"]
    poly = cv2.approxPolyDP(c, 3.0, True).reshape(-1, 2).astype(float)
    area = int(cand["area"])
    dist = cv2.distanceTransform(filled.astype(np.uint8), cv2.DIST_L2, 5)
    width_px = float(dist.max() * 2)
    hull = cv2.convexHull(c)
    solidity = float(cv2.contourArea(c) / max(cv2.contourArea(hull), 1.0))
    area_frac = float(cand["area_frac"])
    border_frac = float(cand["border_frac"])
    width_um = float(cand["width_um"])
    plausible = bool((0.05 < area_frac < 0.5) and (solidity > 0.25) and (border_frac < 0.2)
                     and (35.0 <= width_um <= 95.0))
    return {
        "polygon": [(float(x), float(y)) for x, y in poly],
        "mask": filled,
        "area_px": area,
        "area_mm2": area * um ** 2 / 1e6,
        "width_px": width_px,
        "width_um": width_um,
        "solidity": solidity,
        "border_frac": border_frac,
        "area_frac": area_frac,
        "plausible": plausible,
        "method": cand["name"],
        "field": "B" if cand["name"].startswith("D-") else "A",
        "mean_d": float(cand["mean_d"]),
        "selected": bool(selected),
    }


def _top_candidates(best: Dict, cand_by: Dict[str, List[Dict]], target_width_um: float,
                    n_max: int = 3) -> List[Dict]:
    """选中候选排第 1，其余从两场候选中按 |w − 目标| 取不重叠（IoU<0.95）的备选。"""
    all_c = list(cand_by.get("A", [])) + list(cand_by.get("B", []))
    pool = [c for c in all_c if 0.05 <= c["area_frac"] <= 0.50 and c["border_frac"] < 0.15]
    if not pool:
        pool = all_c
    pool = sorted(pool, key=lambda c: (abs(c["width_um"] - target_width_um), -c["mean_d"]))
    out = [best]
    for c in pool:
        if all(_iou(c["filled"], u["filled"]) < 0.95 for u in out):
            out.append(c)
        if len(out) >= n_max:
            break
    return out


def suggest_roi(rgb: np.ndarray, um_per_px: float = 0.4975,
                sigma: Optional[float] = None, percentile: Optional[float] = None,
                sigma_um: float = 10.0, close_um: float = 8.5,
                target_width_um: float = 58.0,
                otsu_frac_max: float = 1.0 / 3.0) -> Optional[Dict]:
    """返回 dict：polygon, mask, area_px, area_mm2, width_px, solidity,
    border_frac, area_frac, plausible, width_um, method, mode, otsu_cell_frac,
    primary_field, confidence, low_confidence, iou_other, candidates（top-3）。
    无法生成时返回 None。

    sigma / percentile 为旧版参数，保留以兼容旧调用，现已不使用。
    otsu_frac_max：Otsu 深染像素占比超过此值时改用暗度密度场为主场（过染兜底）。
    """
    if rgb is None or rgb.ndim != 3:
        return None
    H, W = rgb.shape[:2]
    um = max(float(um_per_px), 1e-6)
    R = rgb[:, :, 0].astype(np.uint8)
    _, dark = cv2.threshold(R, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    cell = (dark > 0).astype(np.float32)
    cell_frac = float(cell.mean())

    # 主场：正常切片用 Otsu 细胞密度图（A），过染（细胞占比 > otsu_frac_max）用暗度密度图（B）
    primary = "B" if cell_frac > float(otsu_frac_max) else "A"
    fields = {"A": (cell, ""), "B": (1.0 - R.astype(np.float32) / 255.0, "D-")}

    k = int(round(close_um / um))
    if k % 2 == 0:
        k += 1
    k = max(3, k)
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))

    border = np.zeros((H, W), bool)
    m = 5
    border[:m, :] = border[-m:, :] = True
    border[:, :m] = border[:, -m:] = True

    cand_by: Dict[str, List[Dict]] = {}
    for fname, (base, pfx) in fields.items():
        cand_by[fname] = _field_candidates(base, pfx, um, sigma_um, ker, border)

    cands = cand_by[primary]
    if not cands:
        other = "B" if primary == "A" else "A"
        cands = cand_by[other]
        if not cands:
            return None
        primary = other

    pool = [c for c in cands if 0.05 <= c["area_frac"] <= 0.50 and c["border_frac"] < 0.15]
    if not pool:
        pool = cands
    best = min(pool, key=lambda c: (abs(c["width_um"] - target_width_um), -c["mean_d"]))

    info = _describe(best, um, selected=True)
    mode = "darkness" if primary == "B" else "otsu"

    # 置信度：另一密度场是否存在与选中带形状一致的候选（跨场互证）+ 最佳备选的宽度差
    other = "B" if primary == "A" else "A"
    iou_other = max((_iou(best["filled"], c["filled"]) for c in cand_by[other]), default=0.0)
    rest = [c for c in pool if _iou(best["filled"], c["filled"]) < 0.5]
    if rest:
        alt = min(rest, key=lambda c: (abs(c["width_um"] - target_width_um), -c["mean_d"]))
        w_gap = abs(alt["width_um"] - target_width_um) - abs(best["width_um"] - target_width_um)
        gap_term = min(max(w_gap, 0.0), 20.0) / 20.0
    else:
        w_gap = None
        gap_term = 1.0
    confidence = 0.5 * gap_term + 0.5 * iou_other
    low_conf = (not info["plausible"]) or (iou_other < 0.5)

    top = _top_candidates(best, cand_by, target_width_um, n_max=3)
    cand_list = []
    for i, c in enumerate(top):
        d = _describe(c, um, selected=(i == 0))
        cand_list.append(d)

    out = dict(info)
    out.pop("selected", None)
    out.update({
        "method": best["name"],
        "mode": mode,
        "otsu_cell_frac": round(cell_frac, 4),
        "primary_field": primary,
        "confidence": round(float(confidence), 3),
        "low_confidence": bool(low_conf),
        "iou_other": round(float(iou_other), 3),
        "w_gap_um": None if w_gap is None else round(float(w_gap), 1),
        "candidates": cand_list,
    })
    return out
