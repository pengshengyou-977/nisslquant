# -*- coding: utf-8 -*-
"""与 QuPath 兼容的 GeoJSON 标注导入/导出。

QuPath 的 GeoJSON 约定：
- FeatureCollection，每个标注一个 Feature
- Polygon 的 coordinates 为像素坐标，首尾闭合
- properties.objectType = "annotation"
- properties.classification.name 为类别名

本模块在此基础上额外写入 image、code、tau、daf_pct 等字段，
QuPath 会忽略不认识的属性，NisslQuant 读取时按类别名区分 ROI 与参考点。
"""
from __future__ import annotations

import json
from typing import Dict, List, Optional, Sequence, Tuple


def _polygon_coords(polygon: Sequence[Tuple[float, float]]) -> List[List[List[float]]]:
    pts = [[float(x), float(y)] for x, y in polygon]
    if pts and pts[0] != pts[-1]:
        pts.append(pts[0])
    return [pts]


def export_annotation(path: str,
                      image_path: str,
                      polygon: Sequence[Tuple[float, float]],
                      light_pts: Sequence[Tuple[float, float]] = (),
                      dark_pts: Sequence[Tuple[float, float]] = (),
                      code: str = "",
                      measurements: Optional[Dict[str, float]] = None) -> None:
    """写出与 QuPath 兼容的 GeoJSON。"""
    feats = []
    feats.append({
        "type": "Feature",
        "geometry": {"type": "Polygon", "coordinates": _polygon_coords(polygon)},
        "properties": {
            "objectType": "annotation",
            "classification": {"name": "ROI", "colorRGB": -14564369},
            "image": image_path,
            "code": code,
            "measurements": measurements or {},
        },
    })
    for name, pts in (("Light reference", light_pts), ("Dark reference", dark_pts)):
        for i, (x, y) in enumerate(pts, start=1):
            feats.append({
                "type": "Feature",
                "geometry": {"type": "Point", "coordinates": [float(x), float(y)]},
                "properties": {
                    "objectType": "annotation",
                    "classification": {"name": name, "colorRGB": -1},
                    "image": image_path,
                    "code": code,
                    "index": i,
                },
            })
    with open(path, "w", encoding="utf-8") as fh:
        json.dump({"type": "FeatureCollection", "features": feats}, fh,
                  ensure_ascii=False, indent=2)


def _is_light(name: str) -> bool:
    n = (name or "").lower()
    return ("light" in n) or ("浅" in n) or ("淡" in n)


def _is_dark(name: str) -> bool:
    n = (name or "").lower()
    return ("dark" in n) or ("深" in n)


def import_annotation(path: str):
    """读取 GeoJSON，返回 (polygon, light_pts, dark_pts, image_path, code)。"""
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    feats = data.get("features", []) if data.get("type") == "FeatureCollection" else [data]

    polygon: List[Tuple[float, float]] = []
    light: List[Tuple[float, float]] = []
    dark: List[Tuple[float, float]] = []
    image_path = ""
    code = ""

    for f in feats:
        geom = f.get("geometry") or {}
        props = f.get("properties") or {}
        name = ((props.get("classification") or {}).get("name") or "")
        image_path = image_path or props.get("image", "")
        code = code or props.get("code", "")
        if geom.get("type") == "Polygon" and not polygon:
            ring = (geom.get("coordinates") or [[]])[0]
            pts = [(float(p[0]), float(p[1])) for p in ring]
            if len(pts) > 1 and pts[0] == pts[-1]:
                pts = pts[:-1]
            polygon = pts
        elif geom.get("type") == "Point":
            x, y = geom["coordinates"][:2]
            if _is_light(name):
                light.append((float(x), float(y)))
            elif _is_dark(name):
                dark.append((float(x), float(y)))
    return polygon, light, dark, image_path, code
