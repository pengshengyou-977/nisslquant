# -*- coding: utf-8 -*-
"""NisslQuant 的编程接口。

两种用法：

1. Python
    from nisslquant.api import quantify
    r = quantify("S001.jpg", polygon, light_pts, dark_pts, code="S001")
    print(r["daf_pct"], r["qc_grade"])

2. 命令行 / QuPath
    NisslQuant.exe --job job.json --out result.json

job.json 结构：
    {
      "image": "D:/data/S001.jpg",
      "code": "S001",
      "polygon": [[x1, y1], ...],
      "light_pts": [[x, y], ...],
      "dark_pts": [[x, y], ...],
      "params": {"threshold_frac": 0.5, "um_per_px": 0.4975, "alpha": 0.01}
    }

返回结构见 result_to_dict()，所有面积单位为 mm²，面积比为百分数。
"""
from __future__ import annotations

from typing import Any, Dict, Iterable, Optional, Sequence, Tuple

from .config import Params, VERSION
from .pipeline import analyze


def _as_points(pts: Iterable) -> list:
    return [(float(p[0]), float(p[1])) for p in (pts or [])]


def result_to_dict(res) -> Dict[str, Any]:
    m = res.metrics
    return {
        "ok": True,
        "code": res.code,
        "image": res.path,
        "version": VERSION,
        "daf_pct": round(float(m.daf_pct), 4),
        "ci_low": round(float(m.ci_low), 4),
        "ci_high": round(float(m.ci_high), 4),
        "dark_mm2": round(float(m.dark_mm2), 6),
        "roi_mm2": round(float(res.roi_mask.sum() * res.params.um_per_px ** 2 / 1e6), 6),
        "focal_pct": round(float(m.focal_pct), 4),
        "daf_raw_pct": round(float(m.daf_raw_pct), 4),
        "artifact_pct": round(float(m.artifact_pct), 4),
        "tau_int": round(float(res.tau_int), 3),
        "tau_u": round(float(res.tau_u), 6),
        "daf_tau_low": round(float(m.daf_tau_low), 4),
        "daf_tau_mid": round(float(m.daf_tau_mid), 4),
        "daf_tau_high": round(float(m.daf_tau_high), 4),
        "n_objects": int(m.n_objects),
        "qc_grade": res.qc.grade,
        "qc_score": int(res.qc.score),
        "qc_flags": [{"code": f.code, "level": f.level, "message": f.message,
                      "value": f.value, "limit": f.limit} for f in res.qc.flags],
        "params": {"threshold_frac": res.params.threshold_frac,
                   "um_per_px": res.params.um_per_px,
                   "alpha": res.params.alpha},
    }


def quantify(image: str,
             polygon: Sequence[Tuple[float, float]],
             light_pts: Sequence[Tuple[float, float]],
             dark_pts: Sequence[Tuple[float, float]],
             code: str = "",
             params: Optional[Params] = None,
             **overrides) -> Dict[str, Any]:
    """对单张图像计算深染面积比，返回可 JSON 序列化的字典。"""
    p = params or Params()
    for k, v in overrides.items():
        if hasattr(p, k):
            setattr(p, k, v)
    poly = _as_points(polygon)
    lp = _as_points(light_pts)
    dp = _as_points(dark_pts)
    if len(poly) < 3:
        return {"ok": False, "error": "polygon needs at least 3 points", "code": code}
    if not lp or not dp:
        return {"ok": False, "error": "light and dark reference points are required", "code": code}
    res = analyze(image, poly, lp, dp, p, code=code)
    return result_to_dict(res)


def quantify_job(job: Dict[str, Any]) -> Dict[str, Any]:
    """执行一个 job 字典（QuPath/HTTP 调用入口）。"""
    try:
        p = Params()
        for k, v in (job.get("params") or {}).items():
            if hasattr(p, k):
                setattr(p, k, v)
        return quantify(job["image"], job.get("polygon", []),
                        job.get("light_pts", []), job.get("dark_pts", []),
                        code=str(job.get("code", "")), params=p)
    except Exception as ex:
        return {"ok": False, "error": str(ex), "code": job.get("code", "")}
