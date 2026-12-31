# -*- coding: utf-8 -*-
"""命令行与接口模式。

三种用法：
1. 工程批处理
   NisslQuant.exe --cli --project batch.nqproj --out results.csv
   加 --auto：对工程中尚无完整标注（缺 ROI 或参考点）的图像，先全自动生成建议 ROI（固定取候选 1/3，
   不切换、不再人工确认）与自动参考点再计算；已有标注的图像一律按工程里保存的标注计算。
2. 单张 job（QuPath 调用）
   NisslQuant.exe --job job.json --out result.json
3. 本地 HTTP API
   NisslQuant.exe --serve --port 8765
   POST http://127.0.0.1:8765/quantify  (body 为 job.json)
   GET  http://127.0.0.1:8765/health
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .api import quantify_job
from .auto import auto_annotate, roi_row_fields
from .config import Params, VERSION
from .pipeline import analyze
from .report import export_html, export_methods_md, export_objects, export_results
from .session import Session


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="NisslQuant", description="尼氏深染面积定量（命令行/接口）")
    p.add_argument("--cli", action="store_true", help="工程批处理模式")
    p.add_argument("--project", default="", help="工程文件 .nqproj")
    p.add_argument("--job", default="", help="单张 job JSON")
    p.add_argument("--out", default="", help="结果输出路径（CSV 或 JSON）")
    p.add_argument("--serve", action="store_true", help="启动本地 HTTP API")
    p.add_argument("--host", default="127.0.0.1", help="HTTP 监听地址")
    p.add_argument("--port", type=int, default=8765, help="HTTP 端口")
    p.add_argument("--alpha", type=float, default=None, help="局灶分量错误率")
    p.add_argument("--sigma", type=float, default=None, help="分解尺度（px）")
    p.add_argument("--um", type=float, default=None, help="比例尺 µm/px")
    p.add_argument("--report", action="store_true", help="同时输出 HTML 报告")
    p.add_argument("--auto", action="store_true", help="对缺标注的图像先全自动生成建议 ROI（候选 1/3）与自动参考点再计算")
    p.add_argument("--version", action="store_true", help="输出版本号")
    return p


def _log(msg: str, logpath: str = "") -> None:
    print(msg)
    if logpath:
        try:
            with open(logpath, "a", encoding="utf-8") as fh:
                fh.write(msg + "\n")
        except Exception:
            pass


def run_job(args) -> int:
    try:
        with open(args.job, encoding="utf-8") as fh:
            job = json.load(fh)
    except Exception as ex:
        print(f"无法读取 job：{ex}")
        return 2
    result = quantify_job(job)
    out = args.out or (os.path.splitext(args.job)[0] + ".result.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=2)
    print(json.dumps({"ok": result.get("ok", False), "out": out,
                      "daf_pct": result.get("daf_pct")}, ensure_ascii=False))
    return 0 if result.get("ok") else 1


def serve(args) -> int:
    class Handler(BaseHTTPRequestHandler):
        def _send(self, code: int, obj) -> None:
            body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path.rstrip("/") in ("/health", ""):
                self._send(200, {"ok": True, "version": VERSION})
            else:
                self._send(404, {"ok": False, "error": "not found"})

        def do_POST(self):
            if self.path.rstrip("/") != "/quantify":
                self._send(404, {"ok": False, "error": "not found"})
                return
            try:
                n = int(self.headers.get("Content-Length", "0"))
                job = json.loads(self.rfile.read(n).decode("utf-8"))
            except Exception as ex:
                self._send(400, {"ok": False, "error": f"invalid JSON: {ex}"})
                return
            try:
                result = quantify_job(job)
                self._send(200 if result.get("ok") else 400, result)
            except Exception as ex:
                self._send(500, {"ok": False, "error": str(ex)})

        def log_message(self, fmt, *a):
            pass

    srv = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"NisslQuant {VERSION} API listening on http://{args.host}:{args.port}")
    print("POST /quantify  GET /health")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
    return 0


def run_cli(argv) -> int:
    args = build_parser().parse_args(argv)
    if args.version:
        print(VERSION)
        return 0
    if args.job:
        return run_job(args)
    if args.serve:
        return serve(args)
    if not args.project:
        print("需要 --project、--job 或 --serve 之一；用 --help 查看用法")
        return 2
    if not os.path.isfile(args.project):
        _log(f"找不到工程文件：{args.project}")
        return 2

    session = Session.load(args.project)
    params = session.params
    if args.alpha is not None:
        params.alpha = args.alpha
    if args.sigma is not None:
        params.sigma_px = args.sigma
    if args.um is not None:
        params.um_per_px = args.um

    rows = []
    objects = {}
    overlays = {}
    outdir = os.path.dirname(os.path.abspath(args.out)) if args.out else os.getcwd()
    os.makedirs(outdir, exist_ok=True)

    logpath = os.path.join(outdir, "nisslquant_cli.log")
    t0 = time.time()
    for i, e in enumerate(session.entries):
        if len(e.polygon) < 3 or not e.light_pts or not e.dark_pts:
            if not args.auto:
                _log(f"[跳过] {e.code}：标注不完整（可用 --auto 先自动生成 ROI 与参考点）", logpath)
                continue
            a = auto_annotate(e.path, params)
            if a is None:
                _log(f"[跳过] {e.code}：自动建议失败（ROI 或参考点未能生成）", logpath)
                continue
            polygon, lp, dp = a["polygon"], a["light_pts"], a["dark_pts"]
            roi_info = a["roi_info"]
            _log(f"[自动] {e.code}：ROI 候选 {roi_info['candidate']}/{roi_info['n_candidates']}"
                 f"（{roi_info['method']}，置信度 {roi_info['confidence']}，低置信={roi_info['low_confidence']}）"
                 f"；参考点 浅 {len(lp)} / 深 {len(dp)}", logpath)
        else:
            polygon, lp, dp = e.polygon, e.light_pts, e.dark_pts
            roi_info = e.roi_info or {"source": "manual"}
        try:
            res = analyze(e.path, polygon, lp, dp, params, code=e.code)
        except Exception as ex:
            _log(f"[失败] {e.code}：{ex}", logpath)
            continue
        row = res.as_row()
        row.update(roi_row_fields(roi_info))
        rows.append(row)
        objects[e.code] = [o.as_row() for o in res.objects]
        _log(f"[{i + 1}/{len(session.entries)}] {e.code}  DAF={res.metrics.daf_pct:.2f}%  "
             f"QC={res.qc.grade}", logpath)
        if args.report:
            from .imageio import read_image, save_overlay, format_caption
            img = read_image(e.path)
            p = os.path.join(outdir, "overlays", e.code + ".jpg")
            os.makedirs(os.path.dirname(p), exist_ok=True)
            save_overlay(p, img.rgb, res.roi_mask, res.dark_mask, res.focal_mask,
                         res.light_pts, res.dark_pts, res.polygon,
                         format_caption(e.code, res.metrics.daf_pct, res.metrics.dark_mm2, res.tau_u))
            overlays[e.code] = p

    if not rows:
        _log("没有可导出的结果", logpath)
        return 1

    out = args.out or os.path.join(outdir, "nisslquant_results.csv")
    export_results(out, rows)
    export_methods_md(os.path.splitext(out)[0] + "_方法说明.md", params)
    export_objects(os.path.splitext(out)[0] + "_逐对象.csv", objects)
    if args.report:
        export_html(os.path.splitext(out)[0] + ".html", rows, params, overlays,
                    project=session.project, operator=session.operator)
    _log(f"完成 {len(rows)} 张，用时 {time.time() - t0:.1f} s → {out}", logpath)
    return 0
