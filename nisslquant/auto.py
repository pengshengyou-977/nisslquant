# -*- coding: utf-8 -*-
"""全自动标注入口与“建议 ROI 候选”的溯源记录（v1.19.0）。

解决的问题
----------
“建议 ROI”给出 3 个候选（选中排第 1，另有备选 1、2），界面「下一个候选 ROI」可切换。
为保证全流程自动化时的参数一致性并可报告“用的是哪个候选”，约定：

1. 全自动路径（``auto_annotate``、命令行 ``--cli --auto``、job JSON ``"auto": true``）**永远只用候选 1**
   （即顶层 polygon，与 v1.16 以来的选中规则完全一致），不自动切换；低置信只做标记（low_confidence），
   不改选。因此对同一图像、同一 um_per_px、同一算法版本，全自动的 ROI 与结果逐位可复现（无随机数）。
2. 交互路径（界面「下一个候选 ROI」）切换后，选中的候选序号、阈值名、置信度随工程文件
   （``.nqproj`` 的 ``roi_info``）与 results.csv 的 ``roi_*`` 列一起保存；随后的批处理/命令行
   （``--cli --project``）直接读取工程里保存的多边形，不再重新建议，所以与界面里看到的完全一致。
3. 手工修改（拖动顶点等）后候选身份作废，记作 manual；多边形本身仍是唯一权威输入。

``roi_info`` 字段：source（auto / suggest / manual）、candidate（1 起，manual 为 0）、
n_candidates、method（阈值名，如 p70、D-otsu）、field（A/B）、width_um、confidence、iou_other、
low_confidence、switched、algorithm、version、um_per_px。
"""
from __future__ import annotations

import hashlib
from typing import Dict, List, Optional, Sequence

import numpy as np

from .autoref import suggest_reference_points
from .autoroi import suggest_roi
from .config import VERSION, Params


def polygon_md5(poly) -> str:
    """多边形指纹：坐标保留 2 位小数后取 md5 前 12 位，用于判断“轮廓未改、沿用来源”。"""
    try:
        a = np.round(np.asarray(poly, dtype=float), 2)
        return hashlib.md5(a.tobytes()).hexdigest()[:12]
    except Exception:
        return ""


def polygons_equal(a, b, tol: float = 0.75) -> bool:
    """两个多边形是否逐顶点一致（容差 tol px）。"""
    try:
        pa = np.asarray(a, dtype=float)
        pb = np.asarray(b, dtype=float)
    except Exception:
        return False
    if pa.ndim != 2 or pb.ndim != 2 or pa.shape != pb.shape or pa.size == 0:
        return False
    return bool(np.max(np.abs(pa - pb)) <= tol)


def roi_info_from_result(r: Dict, idx: int = 0, source: str = "auto",
                         params: Optional[Params] = None) -> Dict:
    """由 suggest_roi() 的返回与候选序号（0 起）生成溯源记录。"""
    cands = r.get("candidates") or []
    idx = int(idx)
    c = cands[idx] if 0 <= idx < len(cands) else r
    return {
        "source": source,
        "polygon_md5": polygon_md5(c.get("polygon", r.get("polygon", []))),
        "candidate": idx + 1,
        "n_candidates": len(cands) if cands else 1,
        "method": c.get("method", r.get("method", "")),
        "field": c.get("field", r.get("primary_field", "")),
        "width_um": round(float(c.get("width_um", r.get("width_um", float("nan")))), 1),
        "confidence": r.get("confidence"),
        "iou_other": r.get("iou_other"),
        "low_confidence": bool(r.get("low_confidence", False)),
        "switched": idx > 0,
        "algorithm": "suggest_roi",
        "version": VERSION,
        "um_per_px": (round(float(params.um_per_px), 4) if params is not None else None),
    }


def manual_roi_info() -> Dict:
    return {"source": "manual", "candidate": 0, "n_candidates": 0}


def roi_row_fields(info: Optional[Dict]) -> Dict:
    """把 roi_info 压成 results.csv 的 roi_* 列。"""
    if not info:
        return {"roi_source": "", "roi_candidate": "", "roi_method": "",
                "roi_confidence": "", "roi_low_confidence": ""}
    src = str(info.get("source", ""))
    cand = int(info.get("candidate") or 0)
    n = int(info.get("n_candidates") or 0)
    if src == "manual" or cand <= 0:
        return {"roi_source": src or "manual", "roi_candidate": "", "roi_method": "",
                "roi_confidence": "", "roi_low_confidence": ""}
    return {
        "roi_source": src,
        "roi_candidate": f"{cand}/{n}",
        "roi_method": info.get("method", ""),
        "roi_confidence": info.get("confidence", ""),
        "roi_low_confidence": bool(info.get("low_confidence", False)),
    }


def auto_annotate(image, params: Optional[Params] = None) -> Optional[Dict]:
    """对一张图做全自动标注：建议 ROI（固定取候选 1）+ 自动参考点。

    image 可为路径或已读入的 LoadedImage（带 .rgb）。返回
    dict(polygon, light_pts, dark_pts, roi_info)；失败返回 None。
    """
    p = params or Params()
    img = image if hasattr(image, "rgb") else None
    if img is None:
        from .imageio import read_image
        img = read_image(image)
    r = suggest_roi(img.rgb, um_per_px=p.um_per_px)
    if r is None:
        return None
    rr = suggest_reference_points(img.rgb, r["mask"], channel=p.channel, n_points=3,
                                  patch_radius=p.ref_patch_radius,
                                  saturation_level=p.saturation_level)
    if rr is None or not rr["light_pts"] or not rr["dark_pts"]:
        return None
    info = roi_info_from_result(r, 0, source="auto", params=p)
    return {
        "polygon": [(float(x), float(y)) for x, y in r["polygon"]],
        "light_pts": [(float(x), float(y)) for x, y in rr["light_pts"]],
        "dark_pts": [(float(x), float(y)) for x, y in rr["dark_pts"]],
        "roi_info": info,
        "suggest": r,
        "refs": rr,
    }
