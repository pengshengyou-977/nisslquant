# -*- coding: utf-8 -*-
"""主窗口与工作流（支持 7 种界面语言）。"""
from __future__ import annotations

import json
import os
import queue
import threading
import traceback
from typing import Dict, List, Optional

import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from ..config import APP_NAME, APP_NAME_CN, VERSION, Params, IMAGE_EXTS
from ..api import result_to_dict
from ..geojson import export_annotation, import_annotation
from ..autoroi import suggest_roi as make_suggestion
from ..autoref import suggest_reference_points
from ..auto import polygons_equal, polygon_md5, roi_info_from_result, manual_roi_info, roi_row_fields
from ..segmentation import polygon_mask
from ..i18n import LANGUAGES, current_language, set_language, tr, ui_family
from ..imageio import list_images, read_image, save_mask_png, save_overlay, format_caption
from ..pipeline import AnalysisResult, analyze
from ..report import export_html, export_methods_md, export_objects, export_results
from ..session import Session
from .canvas import ImageView


def font(size: int = 9, bold: bool = False):
    return (ui_family(), size, "bold") if bold else (ui_family(), size)


class ToolTip:
    """轻量悬浮提示。"""

    def __init__(self, widget, text, delay=450):
        self.widget = widget
        self.text = text
        self.delay = delay
        self.tip = None
        self.job = None
        widget.bind("<Enter>", self._schedule, add="+")
        widget.bind("<Leave>", self._hide, add="+")
        widget.bind("<ButtonPress>", self._hide, add="+")

    def _schedule(self, _ev=None):
        self._cancel()
        self.job = self.widget.after(self.delay, self._show)

    def _cancel(self):
        if self.job:
            try:
                self.widget.after_cancel(self.job)
            except Exception:
                pass
            self.job = None

    def _show(self):
        if self.tip or not self.text:
            return
        x = self.widget.winfo_rootx() + 18
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 4
        self.tip = tk.Toplevel(self.widget)
        self.tip.wm_overrideredirect(True)
        self.tip.wm_geometry(f"+{x}+{y}")
        lbl = tk.Label(self.tip, text=self.text, justify="left", wraplength=340,
                       background="#FFFFE0", relief="solid", borderwidth=1,
                       font=font(9), padx=8, pady=6)
        lbl.pack()

    def _hide(self, _ev=None):
        self._cancel()
        if self.tip:
            try:
                self.tip.destroy()
            except Exception:
                pass
            self.tip = None


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.session = Session()
        self.session.params = self._load_saved_params()
        set_language(self.session.params.language if self.session.params.language in LANGUAGES else "zh_CN")

        self.title(tr("app.title", v=VERSION))
        self.geometry("1400x860")
        self.minsize(1120, 720)
        self.after(150, self._center_window)
        self.configure(bg="#F2F5F8")

        self.index = 0
        self.current_image = None
        self.current_result: Optional[AnalysisResult] = None
        self.current_path: Optional[str] = None
        self._busy = False
        self._objects_by_code: Dict[str, List[Dict]] = {}
        self._queue: "queue.Queue" = queue.Queue()

        self._build_style()
        self._build_menu()
        self._build_toolbar()
        self._build_body()
        self._build_status()
        self._bind_keys()
        self.protocol("WM_DELETE_WINDOW", self.on_close)
        self.after(120, self._first_hint)
        self.after(300, self.view.redraw)

    def _center_window(self) -> None:
        self.update_idletasks()
        w, h = 1400, 860
        x = max(0, (self.winfo_screenwidth() - w) // 2)
        y = max(0, (self.winfo_screenheight() - h) // 2)
        self.geometry(f"{w}x{h}+{x}+{y}")

    @staticmethod
    def _params_path() -> str:
        return os.path.join(os.path.expanduser("~"), ".nisslquant_params.json")

    @classmethod
    def _load_saved_params(cls) -> Params:
        path = cls._params_path()
        if os.path.exists(path):
            try:
                return Params.load(path)
            except Exception:
                pass
        return Params()

    # ------------------------------------------------------------------
    # 界面构建
    # ------------------------------------------------------------------
    def _build_style(self) -> None:
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except Exception:
            pass
        style.configure("TFrame", background="#F2F5F8")
        style.configure("TLabel", background="#F2F5F8", font=font())
        style.configure("TButton", font=font(), padding=(8, 4))
        style.configure("Accent.TButton", font=font(bold=True), foreground="#FFFFFF", background="#1F4E79")
        style.map("Accent.TButton", background=[("active", "#2E6DA4")])
        style.configure("TNotebook", background="#F2F5F8")
        style.configure("TNotebook.Tab", font=font(), padding=(12, 5))
        style.configure("TLabelframe", background="#F2F5F8")
        style.configure("TLabelframe.Label", background="#F2F5F8", font=font(bold=True), foreground="#1F4E79")
        style.configure("Treeview", font=font(), rowheight=23)
        style.configure("Treeview.Heading", font=font(bold=True))

    def _build_menu(self) -> None:
        m = tk.Menu(self)
        fm = tk.Menu(m, tearoff=0)
        fm.add_command(label=tr("menu.file.open_files"), command=self.open_files, accelerator="Ctrl+O")
        fm.add_command(label=tr("menu.file.open_folder"), command=self.open_folder, accelerator="Ctrl+Shift+O")
        fm.add_separator()
        fm.add_command(label=tr("menu.file.open_project"), command=self.open_project)
        fm.add_command(label=tr("menu.file.save_project"), command=self.save_project, accelerator="Ctrl+S")
        fm.add_command(label=tr("menu.file.save_as"), command=lambda: self.save_project(True))
        fm.add_separator()
        fm.add_command(label=tr("menu.file.import_geojson"), command=self.import_geojson)
        fm.add_command(label=tr("menu.file.export_geojson"), command=self.export_geojson)
        fm.add_separator()
        fm.add_command(label=tr("menu.file.output_dir"), command=self._choose_output_dir)
        fm.add_separator()
        fm.add_command(label=tr("menu.file.export_csv"), command=self.export_csv)
        fm.add_command(label=tr("menu.file.export_objects"), command=self.export_objects)
        fm.add_command(label=tr("menu.file.export_html"), command=self.export_html)
        fm.add_separator()
        fm.add_command(label=tr("menu.file.exit"), command=self.on_close)
        m.add_cascade(label=tr("menu.file"), menu=fm)

        em = tk.Menu(m, tearoff=0)
        em.add_command(label=tr("menu.edit.clear"), command=self.clear_annotation, accelerator="Esc")
        em.add_command(label=tr("menu.edit.clear_all"), command=self.clear_all_annotations)
        em.add_command(label=tr("menu.edit.blind"), command=self.apply_blind)
        m.add_cascade(label=tr("menu.edit"), menu=em)

        vm = tk.Menu(m, tearoff=0)
        vm.add_command(label=tr("menu.view.fit"), command=lambda: self.view.fit(), accelerator="F")
        vm.add_command(label=tr("menu.view.zoom_in"), command=lambda: self.view.zoom_at(1.25, 450, 330))
        vm.add_command(label=tr("menu.view.zoom_out"), command=lambda: self.view.zoom_at(1 / 1.25, 450, 330))
        m.add_cascade(label=tr("menu.view"), menu=vm)

        sm = tk.Menu(m, tearoff=0)
        sm.add_command(label=tr("menu.settings.scalebar"), command=self.scale_from_scalebar)
        sm.add_separator()
        self.lang_var = tk.StringVar(value=current_language())
        sm.add_command(label=tr("menu.settings.language"), state="disabled")
        sm.add_separator()
        for code, name in LANGUAGES.items():
            sm.add_radiobutton(label=name, value=code, variable=self.lang_var,
                               command=lambda c=code: self.change_language(c))
        m.add_cascade(label=tr("menu.settings"), menu=sm)

        hm = tk.Menu(m, tearoff=0)
        hm.add_command(label=tr("menu.help.guide"), command=self.show_help)
        hm.add_command(label=tr("menu.help.refs"), command=self.show_ref_help)
        hm.add_command(label=tr("menu.help.artifacts"), command=self.show_artifact_help)
        hm.add_command(label=tr("menu.help.methods"), command=self.show_methods)
        hm.add_command(label=tr("menu.help.about"), command=self.show_about)
        m.add_cascade(label=tr("menu.help"), menu=hm)
        self.config(menu=m)

    def _build_toolbar(self) -> None:
        bar = ttk.Frame(self, padding=(10, 8))
        bar.pack(side="top", fill="x")
        self.mode_var = tk.StringVar(value="roi")
        self.mode_buttons = {}
        for text, val, tipkey in ((tr("tb.roi"), "roi", "tip.mode_roi"),
                                  (tr("tb.light"), "light", "tip.mode_light"),
                                  (tr("tb.dark"), "dark", "tip.mode_dark"),
                                  (tr("tb.pan"), "pan", "tip.mode_pan")):
            rb = ttk.Radiobutton(bar, text=text, value=val, variable=self.mode_var,
                                 command=self._mode_changed)
            rb.pack(side="left", padx=(0, 6))
            ToolTip(rb, tr(tipkey))
            self.mode_buttons[val] = rb
        ttk.Separator(bar, orient="vertical").pack(side="left", fill="y", padx=8)
        ttk.Button(bar, text=tr("tb.close"), command=self.close_roi).pack(side="left", padx=3)
        self.btn_suggest = ttk.Menubutton(bar, text=tr("tb.suggest"))
        smenu = tk.Menu(self.btn_suggest, tearoff=0)
        smenu.add_command(label=tr("tb.suggest_run"), command=self.suggest_roi)
        self.cand_menu = tk.Menu(smenu, tearoff=0)
        smenu.add_cascade(label=tr("tb.suggest_pick"), menu=self.cand_menu)
        smenu.configure(postcommand=self._fill_cand_menu)
        smenu.add_command(label=tr("tb.suggest_next"), command=self.suggest_roi_next)
        smenu.add_command(label=tr("tb.suggest_undo"), command=self.undo_suggest)
        self.btn_suggest["menu"] = smenu
        self.btn_suggest.pack(side="left", padx=3)
        self.btn_suggest_ref = ttk.Menubutton(bar, text=tr("tb.suggest_ref"))
        rmenu = tk.Menu(self.btn_suggest_ref, tearoff=0)
        rmenu.add_command(label=tr("tb.suggest_ref_all"), command=lambda: self.suggest_reference("both"))
        rmenu.add_command(label=tr("tb.suggest_ref_dark"), command=lambda: self.suggest_reference("dark"))
        rmenu.add_command(label=tr("tb.suggest_ref_light"), command=lambda: self.suggest_reference("light"))
        rmenu.add_separator()
        rmenu.add_command(label=tr("tb.suggest_ref_undo"), command=self.undo_suggest_reference)
        self.btn_suggest_ref["menu"] = rmenu
        self.btn_suggest_ref.pack(side="left", padx=3)
        ttk.Button(bar, text=tr("tb.compute"), style="Accent.TButton", command=self.compute).pack(side="left", padx=3)
        ttk.Button(bar, text=tr("tb.back_edit"), command=self.back_to_edit).pack(side="left", padx=3)
        self.btn_peek = ttk.Button(bar, text=tr("tb.peek"))
        self.btn_peek.pack(side="left", padx=3)
        self.btn_peek.bind("<ButtonPress-1>", lambda e: self.view.set_peek(True))
        self.btn_peek.bind("<ButtonRelease-1>", lambda e: self.view.set_peek(False))
        self.btn_peek.bind("<Leave>", lambda e: self.view.set_peek(False))
        ttk.Separator(bar, orient="vertical").pack(side="left", fill="y", padx=8)
        ttk.Button(bar, text=tr("tb.prev"), command=self.prev_image).pack(side="left", padx=3)
        ttk.Button(bar, text=tr("tb.next"), command=self.next_image).pack(side="left", padx=3)
        ttk.Button(bar, text=tr("tb.save_next"), command=self.save_and_next).pack(side="left", padx=3)
        self.progress = ttk.Progressbar(bar, mode="indeterminate", length=80)
        self.progress.pack(side="right", padx=6)
        self.guide_var = tk.StringVar(value="")
        self.guide_label = ttk.Label(self, textvariable=self.guide_var,
                                     foreground="#B9770E", padding=(12, 2))
        self.guide_label.pack(side="top", fill="x")

    def _build_body(self) -> None:
        body = ttk.PanedWindow(self, orient="horizontal")
        body.pack(fill="both", expand=True, padx=10, pady=(0, 6))

        left = ttk.Frame(body)
        self.view = ImageView(left, on_change=self._annotation_changed)
        self.view.pack(fill="both", expand=True)
        body.add(left, weight=4)

        right = ttk.Frame(body, width=380)
        right.pack_propagate(False)
        body.add(right, weight=1)
        self._build_right(right)

    def _build_right(self, parent) -> None:
        nb = ttk.Notebook(parent)
        nb.pack(fill="both", expand=True)
        self.nb = nb

        # --- 参数页 ---
        pf = ttk.Frame(nb, padding=10)
        nb.add(pf, text=tr("tab.params"))
        self.var_scale = tk.StringVar(value=str(self.session.params.um_per_px))
        self.var_alpha = tk.StringVar(value=str(self.session.params.alpha))
        self.var_sigma = tk.StringVar(value=str(self.session.params.sigma_px))
        self.var_minarea = tk.StringVar(value=str(self.session.params.min_area_um2))
        self.var_channel = tk.StringVar(value=str(self.session.params.channel + 1))
        self.var_decomp = tk.BooleanVar(value=self.session.params.decompose)
        self.var_threshold = tk.StringVar(value=str(self.session.params.threshold_frac))
        self.var_auto_reject = tk.BooleanVar(value=self.session.params.auto_reject)
        self.var_rej_small = tk.BooleanVar(value=self.session.params.reject_small)
        self.var_rej_border = tk.BooleanVar(value=self.session.params.reject_border)
        self.var_rej_sat = tk.BooleanVar(value=self.session.params.reject_sat)
        self.var_rej_shape = tk.BooleanVar(value=self.session.params.reject_shape)
        self.var_border_frac = tk.StringVar(value=str(self.session.params.border_frac_max * 100))
        self.var_border_area = tk.StringVar(value=str(self.session.params.border_area_um2))
        self.var_sat_frac = tk.StringVar(value=str(self.session.params.reject_sat_frac * 100))
        self.var_aspect = tk.StringVar(value=str(self.session.params.reject_aspect))
        self.var_solidity = tk.StringVar(value=str(self.session.params.reject_solidity))
        self.var_show_reject = tk.BooleanVar(value=False)
        self.var_output = tk.StringVar(value=self.session.params.output_dir)
        self.var_save_overlay = tk.BooleanVar(value=self.session.params.save_overlay)
        self.var_save_masks = tk.BooleanVar(value=self.session.params.save_masks)
        self.var_save_annot = tk.BooleanVar(value=self.session.params.save_annotations)

        rows = [(tr("param.scale"), self.var_scale), (tr("param.alpha"), self.var_alpha),
                (tr("param.threshold"), self.var_threshold),
                (tr("param.sigma"), self.var_sigma), (tr("param.min_area"), self.var_minarea),
                (tr("param.channel"), self.var_channel)]
        r = 0
        for label, var in rows:
            ttk.Label(pf, text=label).grid(row=r, column=0, sticky="w", pady=5)
            ttk.Entry(pf, textvariable=var, width=14).grid(row=r, column=1, sticky="e", pady=5)
            r += 1
        ttk.Button(pf, text=tr("param.scalebar_btn"), command=self.scale_from_scalebar).grid(
            row=r, column=0, columnspan=2, sticky="ew", pady=(0, 6))
        r += 1

        ttk.Label(pf, text=tr("param.threshold_note"), wraplength=330,
                  foreground="#666").grid(row=r, column=0, columnspan=2, sticky="w", pady=(0, 4))
        r += 1
        ttk.Label(pf, text=tr("param.language")).grid(row=r, column=0, sticky="w", pady=5)
        self.lang_combo = ttk.Combobox(pf, values=list(LANGUAGES.values()), state="readonly", width=14)
        self.lang_combo.set(LANGUAGES[current_language()])
        self.lang_combo.grid(row=r, column=1, sticky="e", pady=5)
        self.lang_combo.bind("<<ComboboxSelected>>", self._lang_from_combo)
        r += 1

        ttk.Checkbutton(pf, text=tr("param.decompose"), variable=self.var_decomp).grid(
            row=r, column=0, columnspan=2, sticky="w", pady=8)
        r += 1
        ttk.Button(pf, text=tr("param.apply"), command=self.apply_params).grid(
            row=r, column=0, columnspan=2, sticky="ew", pady=6)
        r += 1
        ttk.Separator(pf, orient="horizontal").grid(row=r, column=0, columnspan=2, sticky="ew", pady=10)
        r += 1
        ttk.Label(pf, text=tr("param.tips"), font=font(bold=True), foreground="#1F4E79").grid(
            row=r, column=0, columnspan=2, sticky="w")
        r += 1
        ttk.Label(pf, text=tr("tip.text"), justify="left", wraplength=330).grid(
            row=r, column=0, columnspan=2, sticky="w", pady=6)

        # --- 输出与伪影页 ---
        of = ttk.Frame(nb, padding=10)
        nb.add(of, text=tr("tab.output"))
        ro = 0
        ttk.Label(of, text=tr("param.output_dir")).grid(row=ro, column=0, columnspan=2, sticky="w", pady=(8, 2))
        ro += 1
        ttk.Entry(of, textvariable=self.var_output, width=34).grid(
            row=ro, column=0, columnspan=2, sticky="ew")
        ro += 1
        ttk.Button(of, text=tr("param.browse"), command=self._browse_output).grid(
            row=ro, column=0, columnspan=2, sticky="ew", pady=4)
        ro += 1
        ttk.Checkbutton(of, text=tr("param.save_overlay"), variable=self.var_save_overlay).grid(
            row=ro, column=0, columnspan=2, sticky="w")
        ro += 1
        ttk.Checkbutton(of, text=tr("param.save_masks"), variable=self.var_save_masks).grid(
            row=ro, column=0, columnspan=2, sticky="w")
        ro += 1
        ttk.Checkbutton(of, text=tr("param.save_annot"), variable=self.var_save_annot).grid(
            row=ro, column=0, columnspan=2, sticky="w")
        ro += 1

        ttk.Separator(of, orient="horizontal").grid(row=ro, column=0, columnspan=2, sticky="ew", pady=(6, 2))
        ro += 1
        ttk.Checkbutton(of, text=tr("param.auto_reject"), variable=self.var_auto_reject).grid(
            row=ro, column=0, columnspan=2, sticky="w")
        ro += 1
        ttk.Label(of, text=tr("param.auto_reject_note"), wraplength=330,
                  foreground="#666").grid(row=ro, column=0, columnspan=2, sticky="w")
        ro += 1
        lf = ttk.LabelFrame(of, text=tr("param.reject_rules"), padding=6)
        lf.grid(row=ro, column=0, columnspan=2, sticky="ew", pady=(6, 4))
        ro += 1
        ttk.Checkbutton(lf, text=tr("param.rej_small"), variable=self.var_rej_small).grid(
            row=0, column=0, columnspan=2, sticky="w")
        ttk.Entry(lf, textvariable=self.var_minarea, width=6).grid(row=0, column=2, sticky="e")
        ttk.Label(lf, text="µm²").grid(row=0, column=3, sticky="w")
        ttk.Checkbutton(lf, text=tr("param.rej_border"), variable=self.var_rej_border).grid(
            row=1, column=0, columnspan=2, sticky="w")
        ttk.Entry(lf, textvariable=self.var_border_frac, width=6).grid(row=1, column=2, sticky="e")
        ttk.Label(lf, text="%").grid(row=1, column=3, sticky="w")
        ttk.Label(lf, text=tr("param.rej_border_area")).grid(row=2, column=0, columnspan=2, sticky="w")
        ttk.Entry(lf, textvariable=self.var_border_area, width=6).grid(row=2, column=2, sticky="e")
        ttk.Label(lf, text="µm²").grid(row=2, column=3, sticky="w")
        ttk.Checkbutton(lf, text=tr("param.rej_sat"), variable=self.var_rej_sat).grid(
            row=3, column=0, columnspan=2, sticky="w")
        ttk.Entry(lf, textvariable=self.var_sat_frac, width=6).grid(row=3, column=2, sticky="e")
        ttk.Label(lf, text="%").grid(row=3, column=3, sticky="w")
        ttk.Checkbutton(lf, text=tr("param.rej_shape"), variable=self.var_rej_shape).grid(
            row=4, column=0, columnspan=2, sticky="w")
        ttk.Entry(lf, textvariable=self.var_aspect, width=6).grid(row=4, column=2, sticky="e")
        ttk.Label(lf, text=tr("param.rej_solidity")).grid(row=5, column=0, columnspan=1, sticky="w")
        ttk.Entry(lf, textvariable=self.var_solidity, width=6).grid(row=5, column=2, sticky="e")
        ttk.Button(lf, text=tr("param.preset_default"), command=self._preset_default).grid(
            row=6, column=0, columnspan=2, sticky="ew", pady=(6, 2))
        ttk.Button(lf, text=tr("param.preset_conservative"), command=self._preset_conservative).grid(
            row=6, column=2, columnspan=2, sticky="ew", pady=(6, 2))
        ro += 1
        ttk.Checkbutton(of, text=tr("param.show_reject"), variable=self.var_show_reject,
                        command=self._refresh_reject_overlay).grid(
            row=ro, column=0, columnspan=2, sticky="w")
        ro += 1
        ttk.Button(of, text=tr("param.artifact_help"), command=self.show_artifact_help).grid(
            row=ro, column=0, columnspan=2, sticky="ew", pady=4)
        ro += 1



        # --- 结果页 ---
        rf = ttk.Frame(nb, padding=10)
        nb.add(rf, text=tr("tab.results"))
        self.result_text = tk.Text(rf, height=16, font=("Consolas", 9), wrap="word",
                                   bg="#FFFFFF", relief="flat", padx=8, pady=8)
        self.result_text.pack(fill="both", expand=True)

        # --- 质控页 ---
        qf = ttk.Frame(nb, padding=10)
        nb.add(qf, text=tr("tab.qc"))
        self.qc_text = tk.Text(qf, height=10, font=font(), wrap="word",
                               bg="#FFFFFF", relief="flat", padx=8, pady=8)
        self.qc_text.pack(fill="both", expand=True)
        self.qc_text.tag_config("warn", foreground="#B9770E")
        self.qc_text.tag_config("fail", foreground="#C0392B")
        self.qc_text.tag_config("ok", foreground="#2E8B57")
        self.qc_text.tag_config("info", foreground="#1F4E79")

        # --- 列表页 ---
        lf = ttk.Frame(nb, padding=6)
        nb.add(lf, text=tr("tab.list"))
        cols = ("code", "daf", "grade")
        self.tree = ttk.Treeview(lf, columns=cols, show="headings", height=18)
        for c, t, w in (("code", tr("tree.code"), 110), ("daf", tr("tree.daf"), 80),
                        ("grade", tr("tree.grade"), 70)):
            self.tree.heading(c, text=t)
            self.tree.column(c, width=w, anchor="center")
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self._tree_select)

    def _build_status(self) -> None:
        bar = ttk.Frame(self, padding=(12, 4))
        bar.pack(side="bottom", fill="x")
        self.status = tk.StringVar(value=tr("status.ready"))
        ttk.Label(bar, textvariable=self.status, foreground="#555").pack(side="left")
        self.counter = tk.StringVar(value="0 / 0")
        ttk.Label(bar, textvariable=self.counter, foreground="#555").pack(side="right")

    def _bind_keys(self) -> None:
        self.bind("<Control-o>", lambda e: self.open_files())
        self.bind("<Control-O>", lambda e: self.open_folder())
        self.bind("<Control-s>", lambda e: self.save_project())
        self.bind("<Return>", lambda e: self.close_roi())
        self.bind("<Escape>", lambda e: self.clear_annotation())
        self.bind("<F>", lambda e: self.view.fit())
        self.bind("<Prior>", lambda e: self.prev_image())
        self.bind("<Next>", lambda e: self.next_image())
        self.bind("<Control-Return>", lambda e: self.compute())

    # ------------------------------------------------------------------
    # 语言切换
    # ------------------------------------------------------------------
    def _lang_from_combo(self, _ev=None) -> None:
        name = self.lang_combo.get()
        code = next((c for c, n in LANGUAGES.items() if n == name), None)
        if code and code != current_language():
            self.after(30, lambda: self.change_language(code))

    def change_language(self, code: str) -> None:
        if code == current_language() or code not in LANGUAGES:
            return
        set_language(code)
        self.session.params.language = code
        try:
            self.session.params.save(self._params_path())
        except Exception:
            pass
        self._rebuild_ui()
        self.set_status(tr("status.lang_changed"))

    def _rebuild_ui(self) -> None:
        res = self.current_result
        idx = self.index
        code = None
        if self.session.entries:
            code = self.session.entries[idx].code
        try:
            self.config(menu="")
        except Exception:
            pass
        for w in list(self.winfo_children()):
            try:
                w.destroy()
            except Exception:
                pass
        self._build_style()
        self._build_menu()
        self._build_toolbar()
        self._build_body()
        self._build_status()
        self.title(tr("app.title", v=VERSION))
        if self.session.entries:
            self.load_index(idx)
            if res is not None and code == res.code:
                self.current_result = res
                self.view.set_overlays(dark=res.dark_mask, focal=res.focal_mask, roi=res.roi_mask,
                               reject=res.rejected_mask if self.var_show_reject.get() else None)
                self._show_result(res)
        else:
            self.set_status(tr("status.first_hint"))

    # ------------------------------------------------------------------
    # 状态与提示
    # ------------------------------------------------------------------
    def _first_hint(self) -> None:
        self.status.set(tr("status.first_hint"))
        self.bind("<F1>", lambda e: self.show_help())
        self._update_guide()

    def set_status(self, text: str) -> None:
        self.status.set(text)

    def _mode_changed(self) -> None:
        self.view.set_mode(self.mode_var.get())
        names = {"roi": tr("status.mode_roi"), "light": tr("status.mode_light"),
                 "dark": tr("status.mode_dark"), "pan": tr("status.mode_pan")}
        self.set_status(names.get(self.mode_var.get(), ""))

    def _annotation_changed(self) -> None:
        # v1.19.0：用户手工改动轮廓后，“建议候选”的身份作废（记作 manual）；若恰好与某候选一致则认回该候选
        cands = getattr(self, "_roi_cands", None)
        if cands:
            ap = getattr(self, "_roi_applied_poly", None)
            if ap is None or not polygons_equal(self.view.polygon, ap):
                k = None
                for i, c in enumerate(cands):
                    if polygons_equal(self.view.polygon, c["polygon"]):
                        k = i
                        break
                if k is not None:
                    self._roi_cand_idx = k
                    self._roi_applied_poly = [tuple(p) for p in self.view.polygon]
                else:
                    self._roi_cands = None
                    self._roi_applied_poly = None
        n = len(self.view.polygon)
        self.set_status(tr("status.annotation", n=n, l=len(self.view.light_pts),
                           d=len(self.view.dark_pts)))
        self._update_guide()

    # ------------------------------------------------------------------
    # 参数
    # ------------------------------------------------------------------
    def collect_params(self) -> Params:
        p = Params()
        p.um_per_px = float(self.var_scale.get())
        p.alpha = float(self.var_alpha.get())
        p.threshold_frac = float(self.var_threshold.get())
        p.auto_reject = bool(self.var_auto_reject.get())
        p.reject_small = bool(self.var_rej_small.get())
        p.reject_border = bool(self.var_rej_border.get())
        p.reject_sat = bool(self.var_rej_sat.get())
        p.reject_shape = bool(self.var_rej_shape.get())
        p.border_frac_max = float(self.var_border_frac.get()) / 100.0
        p.border_area_um2 = float(self.var_border_area.get())
        p.reject_sat_frac = float(self.var_sat_frac.get()) / 100.0
        p.reject_aspect = float(self.var_aspect.get())
        p.reject_solidity = float(self.var_solidity.get())
        p.sigma_px = float(self.var_sigma.get())
        p.min_area_um2 = float(self.var_minarea.get())
        ch = int(self.var_channel.get())
        p.channel = max(0, min(2, ch - 1))
        p.decompose = bool(self.var_decomp.get())
        p.output_dir = self.var_output.get().strip()
        p.save_overlay = bool(self.var_save_overlay.get())
        p.save_masks = bool(self.var_save_masks.get())
        p.save_annotations = bool(self.var_save_annot.get())
        p.language = current_language()
        return p

    def apply_params(self) -> None:
        try:
            p = self.collect_params()
        except ValueError as e:
            messagebox.showerror(tr("dlg.error"), tr("dlg.param_error", e=e))
            return
        self.session.params = p
        p.save(self._params_path())
        self.set_status(tr("status.params_applied"))
        self._update_guide()

    # ------------------------------------------------------------------
    # 文件与工程
    # ------------------------------------------------------------------
    def open_files(self) -> None:
        paths = filedialog.askopenfilenames(
            title=tr("dlg.open_images"),
            filetypes=[(tr("dlg.images_filter"), "*.jpg *.jpeg *.png *.tif *.tiff *.bmp"),
                       (tr("dlg.all_files"), "*.*")])
        if not paths:
            return
        self.session.add_images(list(paths))
        self.index = max(0, len(self.session.entries) - len(paths))
        self.load_index(self.index)

    def open_folder(self) -> None:
        folder = filedialog.askdirectory(title=tr("dlg.open_folder"))
        if not folder:
            return
        paths = list_images(folder)
        if not paths:
            messagebox.showwarning(tr("dlg.warn"), tr("dlg.no_images"))
            return
        self.session.add_images(paths)
        self.index = 0
        self.load_index(0)
        self.set_status(tr("status.loaded", n=len(paths)))

    def load_index(self, i: int) -> None:
        if not self.session.entries:
            return
        i = max(0, min(i, len(self.session.entries) - 1))
        self.index = i
        e = self.session.entries[i]
        self.current_path = e.path
        try:
            self.current_image = read_image(e.path)
        except Exception as ex:
            messagebox.showerror(tr("dlg.read_failed"), f"{e.path}\n{ex}")
            return
        self.view.set_image(self.current_image.rgb)
        self.after(60, self.view.fit)
        self.view.polygon = [tuple(p) for p in e.polygon]
        self.view.light_pts = [tuple(p) for p in e.light_pts]
        self.view.dark_pts = [tuple(p) for p in e.dark_pts]
        self.view.closed = len(e.polygon) >= 3
        self.view.set_overlays()
        self.current_result = None
        self._roi_backup = None
        self._ref_backup = None
        self._roi_cands = None
        self._roi_applied_poly = None
        self._roi_cand_idx = 0
        self._clear_result_text()
        if e.row:
            self._show_row(e.row)
        self.counter.set(f"{i + 1} / {len(self.session.entries)}　{e.code}")
        self.set_status(f"{e.code}　{os.path.basename(e.path)}")
        self._refresh_tree()
        self._update_guide()

    def prev_image(self) -> None:
        if self.index > 0:
            self.load_index(self.index - 1)
        else:
            self.set_status(tr("status.first_image"))

    def next_image(self) -> None:
        if self.index + 1 < len(self.session.entries):
            self.load_index(self.index + 1)
        else:
            self.set_status(tr("status.last_image"))

    def save_and_next(self) -> None:
        if self.current_result is None:
            if not self._can_compute():
                return
            self.compute(after_save=True)
            return
        self._store_current()
        if not self._save_artifacts(self.current_result):
            return
        if self.index + 1 < len(self.session.entries):
            self.load_index(self.index + 1)
        else:
            self.set_status(tr("status.last"))

    def _store_current(self) -> None:
        if self.current_result is None:
            return
        self.session.update_from_result(self.current_result)
        self._attach_roi_info(self.current_result)
        self._refresh_tree()

    def save_project(self, save_as: bool = False) -> None:
        if not self.session.entries:
            return
        path = None
        if not save_as:
            path = getattr(self, "_project_path", None)
        if not path:
            path = filedialog.asksaveasfilename(
                title=tr("dlg.save_project"), defaultextension=".nqproj",
                filetypes=[(tr("dlg.nqproj"), "*.nqproj"), (tr("dlg.all_files"), "*.json")])
        if not path:
            return
        self.session.params = self.collect_params()
        self.session.save(path)
        self._project_path = path
        self.set_status(tr("status.saved_project", p=path))

    def open_project(self) -> None:
        path = filedialog.askopenfilename(
            title=tr("dlg.open_project"),
            filetypes=[(tr("dlg.nqproj"), "*.nqproj"), (tr("dlg.all_files"), "*.json")])
        if not path:
            return
        try:
            self.session = Session.load(path)
        except Exception as ex:
            messagebox.showerror(tr("dlg.open_failed"), str(ex))
            return
        self._project_path = path
        self.var_scale.set(str(self.session.params.um_per_px))
        self.var_alpha.set(str(self.session.params.alpha))
        self.var_threshold.set(str(self.session.params.threshold_frac))
        self.var_auto_reject.set(self.session.params.auto_reject)
        self.var_rej_small.set(self.session.params.reject_small)
        self.var_rej_border.set(self.session.params.reject_border)
        self.var_rej_sat.set(self.session.params.reject_sat)
        self.var_rej_shape.set(self.session.params.reject_shape)
        self.var_border_frac.set(str(self.session.params.border_frac_max * 100))
        self.var_border_area.set(str(self.session.params.border_area_um2))
        self.var_sat_frac.set(str(self.session.params.reject_sat_frac * 100))
        self.var_aspect.set(str(self.session.params.reject_aspect))
        self.var_solidity.set(str(self.session.params.reject_solidity))
        self.var_sigma.set(str(self.session.params.sigma_px))
        self.var_minarea.set(str(self.session.params.min_area_um2))
        self.var_channel.set(str(self.session.params.channel + 1))
        self.var_decomp.set(self.session.params.decompose)
        self.var_output.set(self.session.params.output_dir)
        self.var_save_overlay.set(self.session.params.save_overlay)
        self.var_save_masks.set(self.session.params.save_masks)
        self.var_save_annot.set(self.session.params.save_annotations)
        if self.session.entries:
            self.load_index(0)
        self.set_status(tr("status.opened_project", p=os.path.basename(path)))

    def apply_blind(self) -> None:
        if not self.session.entries:
            return
        if not messagebox.askyesno(tr("dlg.blind_title"), tr("dlg.blind_confirm")):
            return
        self.session.apply_blind()
        self.load_index(0)
        self.set_status(tr("status.blind_on"))

    def close_roi(self) -> None:
        if self.view.polygon and not self.view.closed:
            self.view.close_polygon()
            self.set_status(tr("status.closed"))

    def back_to_edit(self) -> None:
        if self.current_result is None:
            self.set_status(tr("status.no_result"))
            return
        self.current_result = None
        self.view.set_overlays()
        self._clear_result_text()
        self.mode_var.set("light")
        self._mode_changed()
        self._update_guide()
        self.set_status(tr("status.back_edit"))

    def show_ref_help(self) -> None:
        self._text_dialog(tr("dlg.ref_help_title"), tr("ref_help.text"), 640, 520)

    def _preset_default(self) -> None:
        self.var_rej_small.set(True); self.var_rej_border.set(True)
        self.var_rej_sat.set(True); self.var_rej_shape.set(True)
        self.var_minarea.set("12.0"); self.var_border_frac.set("60")
        self.var_border_area.set("200.0"); self.var_sat_frac.set("50")
        self.var_aspect.set("8.0"); self.var_solidity.set("0.5")
        self.set_status(tr("status.preset_default"))

    def _preset_conservative(self) -> None:
        self.var_rej_small.set(True); self.var_rej_border.set(True)
        self.var_rej_sat.set(True); self.var_rej_shape.set(True)
        self.var_minarea.set("6.0"); self.var_border_frac.set("80")
        self.var_border_area.set("400.0"); self.var_sat_frac.set("70")
        self.var_aspect.set("12.0"); self.var_solidity.set("0.3")
        self.set_status(tr("status.preset_conservative"))

    def _refresh_reject_overlay(self) -> None:
        res = self.current_result
        if res is None:
            return
        rej = res.rejected_mask if self.var_show_reject.get() else None
        self.view.set_overlays(dark=res.dark_mask, focal=res.focal_mask, roi=res.roi_mask, reject=rej)

    def show_artifact_help(self) -> None:
        text = tr("artifact_help.text") + chr(10) + chr(10) + tr("artifact_help.custom")
        self._text_dialog(tr("dlg.artifact_title"), text, 660, 600)

    def clear_annotation(self) -> None:
        self.view.undo_all()
        self._roi_cands = None
        self._roi_applied_poly = None
        self.current_result = None
        self.view.set_overlays()
        self._clear_result_text()

    def clear_all_annotations(self) -> None:
        """清空当前列表中全部图像的 ROI、参考点与已算结果（需确认，不可撤销）。"""
        entries = self.session.entries
        has_any = any(e.polygon or e.light_pts or e.dark_pts or e.done for e in entries)
        if not entries or not has_any:
            self.set_status(tr("status.clear_all_none"))
            return
        n = len(entries)
        if not messagebox.askyesno(tr("dlg.clear_all_title"),
                                   tr("dlg.clear_all_confirm", n=n)):
            return
        for e in entries:
            e.polygon = []
            e.light_pts = []
            e.dark_pts = []
            e.done = False
            e.row = {}
        self.current_result = None
        self._objects_by_code = {}
        self._roi_backup = None
        self._ref_backup = None
        self._roi_cands = None
        self._roi_applied_poly = None
        self._roi_cand_idx = 0
        self.view.polygon = []
        self.view.light_pts = []
        self.view.dark_pts = []
        self.view.closed = False
        self.view.set_overlays()
        self._clear_result_text()
        self._refresh_tree()
        self._annotation_changed()
        self.set_status(tr("status.clear_all_done", n=n))

    # ------------------------------------------------------------------
    # 从图中标尺计算比例尺（半自动：在放大预览上沿标尺拖线 + 填写标注长度）
    # ------------------------------------------------------------------
    def scale_from_scalebar(self) -> None:
        if self.current_image is None:
            messagebox.showinfo(tr("dlg.tip"), tr("dlg.need_image"))
            return
        import cv2
        from PIL import Image, ImageTk
        rgb = self.current_image.rgb
        H, W = rgb.shape[:2]
        cx0, cy0 = int(W * 0.50), int(H * 0.70)
        crop = np.ascontiguousarray(rgb[cy0:, cx0:])
        ch, cw = crop.shape[:2]
        z = min(760.0 / cw, 300.0 / ch)
        dw, dh = max(1, int(cw * z)), max(1, int(ch * z))
        disp = cv2.resize(crop, (dw, dh), interpolation=cv2.INTER_AREA)
        win = tk.Toplevel(self)
        win.title(tr("dlg.scalebar_title"))
        win.transient(self)
        win.resizable(False, False)
        ttk.Label(win, text=tr("scalebar.hint"), wraplength=760, padding=(10, 8), justify="left").pack(anchor="w")
        photo = ImageTk.PhotoImage(Image.fromarray(disp))
        cv_ = tk.Canvas(win, width=dw, height=dh, cursor="crosshair",
                        highlightthickness=1, highlightbackground="#888888")
        cv_.pack(padx=10)
        cv_.create_image(0, 0, image=photo, anchor="nw")
        cv_.image = photo
        state = {"start": None, "line": None}
        px_var = tk.StringVar(value="")
        known_var = tk.StringVar(value="100")
        res_var = tk.StringVar(value="—")

        def upd(*_):
            try:
                p = float(px_var.get())
                k = float(known_var.get())
                res_var.set(("%.4f µm/px" % (k / p)) if (p > 0 and k > 0) else "—")
            except Exception:
                res_var.set("—")

        px_var.trace_add("write", upd)
        known_var.trace_add("write", upd)

        def on_press(ev):
            state["start"] = (ev.x, ev.y)
            if state["line"] is not None:
                cv_.delete(state["line"])
            state["line"] = None

        def on_drag(ev):
            if state["start"] is None:
                return
            if state["line"] is not None:
                cv_.delete(state["line"])
            state["line"] = cv_.create_line(state["start"][0], state["start"][1], ev.x, ev.y,
                                            fill="#ff2020", width=2)

        def on_release(ev):
            if state["start"] is None:
                return
            dx = ev.x - state["start"][0]
            dy = ev.y - state["start"][1]
            d = (dx * dx + dy * dy) ** 0.5
            if d >= 4:
                px_var.set("%.1f" % (d / z))
            state["start"] = None
            state["line"] = None

        cv_.bind("<ButtonPress-1>", on_press)
        cv_.bind("<B1-Motion>", on_drag)
        cv_.bind("<ButtonRelease-1>", on_release)

        frm = ttk.Frame(win, padding=(10, 8))
        frm.pack(fill="x")
        ttk.Label(frm, text=tr("scalebar.pxlen")).grid(row=0, column=0, sticky="w")
        ttk.Entry(frm, textvariable=px_var, width=10).grid(row=0, column=1, sticky="w", padx=(6, 14))
        ttk.Label(frm, text=tr("scalebar.known")).grid(row=0, column=2, sticky="w")
        ttk.Combobox(frm, textvariable=known_var, width=7,
                     values=("10", "20", "50", "100", "200", "500", "1000")).grid(
            row=0, column=3, sticky="w", padx=(6, 4))
        ttk.Label(frm, text="µm").grid(row=0, column=4, sticky="w")
        ttk.Label(frm, text=tr("scalebar.result")).grid(row=1, column=0, sticky="w", pady=(8, 0))
        ttk.Label(frm, textvariable=res_var, foreground="#1F4E79").grid(
            row=1, column=1, columnspan=4, sticky="w", pady=(8, 0))

        def apply_scale():
            try:
                p = float(px_var.get())
                k = float(known_var.get())
            except Exception:
                p = k = 0.0
            if p <= 0 or k <= 0:
                messagebox.showwarning(tr("dlg.scalebar_title"), tr("scalebar.need_drag"), parent=win)
                return
            val = k / p
            self.var_scale.set("%.4f" % val)
            self.apply_params()
            self.set_status(tr("scalebar.done", k=("%g" % k), p=("%.1f" % p), u=("%.4f" % val)))
            win.destroy()

        btns = ttk.Frame(win, padding=(10, 4, 10, 10))
        btns.pack(fill="x")
        ttk.Button(btns, text=tr("scalebar.apply"), command=apply_scale).pack(side="right", padx=4)
        ttk.Button(btns, text=tr("scalebar.cancel"), command=win.destroy).pack(side="right")
        win.grab_set()

    # ------------------------------------------------------------------
    # 建议 ROI（自动轮廓，可编辑）
    # ------------------------------------------------------------------
    def suggest_roi(self) -> None:
        if self.current_image is None:
            messagebox.showinfo(tr("dlg.tip"), tr("dlg.need_image"))
            return
        self._roi_backup = {"polygon": list(self.view.polygon), "closed": bool(self.view.closed)}
        r = make_suggestion(self.current_image.rgb, self.session.params.um_per_px)
        if r is None:
            messagebox.showwarning(tr("dlg.suggest_title"), tr("dlg.suggest_fail"))
            return
        cands = list(r.get("candidates") or [])
        if not cands:
            cands = [dict(r, selected=True)]
        self._roi_cands = cands
        self._roi_result = r
        self._roi_confidence = r.get("confidence")
        self._apply_roi_candidate(0, first=True)
        if not r["plausible"]:
            messagebox.showwarning(tr("dlg.suggest_title"), tr("dlg.suggest_check"))
        elif r.get("low_confidence"):
            messagebox.showwarning(tr("dlg.suggest_title"), tr("dlg.suggest_lowconf"))

    def _apply_roi_candidate(self, idx: int, first: bool = False) -> None:
        """把第 idx 个候选（0 起）设为当前 ROI 多边形（v1.18 候选切换）。"""
        cands = getattr(self, "_roi_cands", None) or []
        if not cands:
            return
        idx = int(idx) % len(cands)
        c = cands[idx]
        self._roi_cand_idx = idx
        self.view.polygon = [tuple(p) for p in c["polygon"]]
        self._roi_applied_poly = [tuple(p) for p in c["polygon"]]
        self.view.closed = True
        self.view.mask_dark = None
        self.view.mask_focal = None
        self.view.mask_roi = None
        self.view.set_overlays()
        self.current_result = None
        self._clear_result_text()
        self._annotation_changed()
        if first:
            conf = getattr(self, "_roi_confidence", None)
            self.set_status(tr("status.suggest_cand", i=idx + 1, n=len(cands), m=c["method"],
                               a=f"{c['area_mm2']:.3f}", w=f"{c['width_um']:.1f}",
                               c="—" if conf is None else f"{conf:.2f}"))
        else:
            self.set_status(tr("status.suggest_alt", i=idx + 1, n=len(cands), m=c["method"],
                               a=f"{c['area_mm2']:.3f}", w=f"{c['width_um']:.1f}"))

    def _fill_cand_menu(self) -> None:
        """「建议 ROI ▾ → 选择候选 ROI」下拉清单（v1.20）：列出各候选的阈值名、宽度与面积，可直接点选。"""
        m = getattr(self, "cand_menu", None)
        if m is None:
            return
        m.delete(0, "end")
        cands = getattr(self, "_roi_cands", None) or []
        if not cands:
            m.add_command(label=tr("tb.suggest_pick_none"), state="disabled")
            return
        idx = int(getattr(self, "_roi_cand_idx", 0))
        for i, c in enumerate(cands):
            label = tr("tb.suggest_pick_item", mark=("● " if i == idx else "○ "), i=i + 1,
                       n=len(cands), m=c["method"], w=f"{c['width_um']:.1f}", a=f"{c['area_mm2']:.3f}")
            m.add_command(label=label, command=lambda k=i: self._apply_roi_candidate(k))

    def suggest_roi_next(self) -> None:
        """切换到下一个备选候选 ROI（top-3 候选循环）。"""
        cands = getattr(self, "_roi_cands", None) or []
        if len(cands) < 2:
            self.set_status(tr("status.suggest_noalt"))
            return
        idx = (getattr(self, "_roi_cand_idx", 0) + 1) % len(cands)
        self._apply_roi_candidate(idx)

    def undo_suggest(self) -> None:
        backup = getattr(self, "_roi_backup", None)
        if not backup:
            self.set_status(tr("status.suggest_none"))
            return
        self.view.polygon = [tuple(p) for p in backup["polygon"]]
        self.view.closed = bool(backup["closed"])
        self.view.set_overlays()
        self.current_result = None
        self._clear_result_text()
        self._annotation_changed()
        self._roi_backup = None
        self._roi_cands = None
        self._roi_applied_poly = None
        self.set_status(tr("status.suggest_undone"))

    # ------------------------------------------------------------------
    # 自动参考点（ROI 内建议浅染 / 深染参考点，可撤销）
    # ------------------------------------------------------------------
    def suggest_reference(self, which: str = "both") -> None:
        if self.current_image is None:
            messagebox.showinfo(tr("dlg.tip"), tr("dlg.need_image"))
            return
        if len(self.view.polygon) < 3 or not self.view.closed:
            messagebox.showinfo(tr("dlg.tip"), tr("dlg.suggest_ref_need_roi"))
            self.mode_var.set("roi")
            self._mode_changed()
            return
        rgb = self.current_image.rgb
        roi = polygon_mask(rgb.shape[:2], self.view.polygon)
        p = self.session.params
        r = suggest_reference_points(rgb, roi, channel=p.channel, n_points=3,
                                     patch_radius=p.ref_patch_radius,
                                     saturation_level=p.saturation_level)
        if r is None or (not r["light_pts"] and not r["dark_pts"]):
            messagebox.showwarning(tr("dlg.suggest_ref_title"), tr("dlg.suggest_ref_fail"))
            return
        self._ref_backup = {"light_pts": list(self.view.light_pts),
                            "dark_pts": list(self.view.dark_pts)}
        if which in ("both", "light") and r["light_pts"]:
            self.view.light_pts = [tuple(q) for q in r["light_pts"]]
        if which in ("both", "dark") and r["dark_pts"]:
            self.view.dark_pts = [tuple(q) for q in r["dark_pts"]]
        self.current_result = None
        self.view.set_overlays()
        self._clear_result_text()
        self._annotation_changed()
        self.mode_var.set("dark" if (which == "dark" or not self.view.light_pts) else "light")
        self._mode_changed()
        self.set_status(tr("status.suggest_ref_done", l=len(self.view.light_pts),
                           d=len(self.view.dark_pts),
                           c="—" if r.get("contrast") is None else f"{r['contrast']:.0f}"))
        if r.get("low_contrast"):
            messagebox.showwarning(tr("dlg.suggest_ref_title"),
                                   tr("dlg.suggest_ref_lowcontrast", c=f"{r['contrast']:.0f}"))

    def undo_suggest_reference(self) -> None:
        backup = getattr(self, "_ref_backup", None)
        if not backup:
            self.set_status(tr("status.suggest_ref_none"))
            return
        self.view.light_pts = [tuple(q) for q in backup["light_pts"]]
        self.view.dark_pts = [tuple(q) for q in backup["dark_pts"]]
        self.view.set_overlays()
        self.current_result = None
        self._clear_result_text()
        self._annotation_changed()
        self._ref_backup = None
        self.set_status(tr("status.suggest_ref_undone"))

    # ------------------------------------------------------------------
    # 计算
    # ------------------------------------------------------------------
    def _update_guide(self) -> None:
        if not hasattr(self, "guide_var"):
            return
        if self.current_image is None:
            text, color = tr("guide.open"), "#B9770E"
        elif len(self.view.polygon) < 3 or not self.view.closed:
            text, color = tr("guide.roi"), "#B9770E"
        elif not self.view.light_pts:
            text, color = tr("guide.light"), "#B9770E"
        elif not self.view.dark_pts:
            text, color = tr("guide.dark"), "#B9770E"
        elif self.current_result is None:
            text, color = tr("guide.compute"), "#B9770E"
        else:
            text, color = tr("guide.save"), "#2E8B57"
        self.guide_var.set(text)
        try:
            self.guide_label.configure(foreground=color)
        except Exception:
            pass

    def _missing_step(self):
        if self.current_image is None:
            return ("dlg.need_image", None)
        if len(self.view.polygon) < 3 or not self.view.closed:
            return ("dlg.need_roi", "roi")
        if not self.view.light_pts:
            return ("dlg.need_light", "light")
        if not self.view.dark_pts:
            return ("dlg.need_dark", "dark")
        return None

    def _can_compute(self) -> bool:
        miss = self._missing_step()
        if miss:
            key, mode = miss
            messagebox.showinfo(tr("dlg.guide_title"), tr(key))
            if mode:
                self.mode_var.set(mode)
                self._mode_changed()
            return False
        return True

    # ------------------------------------------------------------------
    # 输出目录与逐张保存
    # ------------------------------------------------------------------
    def _choose_output_dir(self) -> str:
        d = filedialog.askdirectory(title=tr("dlg.output_dir"))
        if not d:
            return ""
        self.session.params.output_dir = d
        if hasattr(self, "var_output"):
            self.var_output.set(d)
        try:
            self.session.params.save(self._params_path())
        except Exception:
            pass
        return d

    def _browse_output(self) -> None:
        d = self._choose_output_dir()
        if d:
            self.set_status(tr("status.saved_to", p=d))

    def _ensure_output_dir(self) -> str:
        if hasattr(self, "var_output"):
            typed = self.var_output.get().strip()
            if typed:
                self.session.params.output_dir = typed
        d = self.session.params.output_dir.strip()
        if d:
            try:
                os.makedirs(d, exist_ok=True)
            except Exception:
                pass
            return d
        return self._choose_output_dir()

    def _save_artifacts(self, res: AnalysisResult) -> bool:
        out = self._ensure_output_dir()
        if not out:
            self.set_status(tr("status.output_cancelled"))
            return False
        p = self.session.params
        if hasattr(self, "var_save_overlay"):
            p.save_overlay = bool(self.var_save_overlay.get())
            p.save_masks = bool(self.var_save_masks.get())
            p.save_annotations = bool(self.var_save_annot.get())
        try:
            os.makedirs(out, exist_ok=True)
            export_results(os.path.join(out, "results.csv"), self.session.results_rows())
            if p.save_annotations:
                ad = os.path.join(out, "annotations")
                os.makedirs(ad, exist_ok=True)
                ent = self.session.find(res.path)
                payload = {
                    "code": res.code, "image": res.path,
                    "polygon": [list(map(float, q)) for q in res.polygon],
                    "light_pts": [list(map(float, q)) for q in res.light_pts],
                    "dark_pts": [list(map(float, q)) for q in res.dark_pts],
                    "params": res.params.to_dict(),
                    "result": result_to_dict(res),
                    "roi_info": ent.roi_info if ent is not None else {},
                }
                with open(os.path.join(ad, res.code + ".json"), "w", encoding="utf-8") as fh:
                    json.dump(payload, fh, ensure_ascii=False, indent=2)
            if p.save_overlay and self.current_image is not None:
                od = os.path.join(out, "overlays")
                os.makedirs(od, exist_ok=True)
                save_overlay(os.path.join(od, res.code + ".jpg"), self.current_image.rgb,
                             res.roi_mask, res.dark_mask, res.focal_mask,
                             res.light_pts, res.dark_pts, res.polygon,
                             format_caption(res.code, res.metrics.daf_pct,
                                            res.metrics.dark_mm2, res.tau_u, res.qc.grade))
            if p.save_masks:
                md = os.path.join(out, "masks")
                os.makedirs(md, exist_ok=True)
                save_mask_png(os.path.join(md, res.code + "_roi.png"), res.roi_mask)
                save_mask_png(os.path.join(md, res.code + "_dark.png"), res.dark_mask)
                save_mask_png(os.path.join(md, res.code + "_focal.png"), res.focal_mask)
        except Exception as ex:
            messagebox.showerror(tr("dlg.error"), tr("dlg.save_failed", e=str(ex)))
            return False
        self.set_status(tr("status.saved_to", p=out))
        return True

    def compute(self, after_save: bool = False) -> None:
        if self._busy or not self._can_compute():
            return
        try:
            params = self.collect_params()
        except ValueError as e:
            messagebox.showerror(tr("dlg.error"), str(e))
            return
        self._busy = True
        self.progress.start(12)
        self.set_status(tr("status.computing"))
        poly = list(self.view.polygon)
        lp = list(self.view.light_pts)
        dp = list(self.view.dark_pts)
        img = self.current_image
        code = self.session.entries[self.index].code if self.session.entries else os.path.basename(img.path)
        path = img.path

        def work():
            try:
                res = analyze(path, poly, lp, dp, params, code=code, image=img)
                self._queue.put(("ok", (res, after_save)))
            except Exception as ex:
                self._queue.put(("err", (ex, traceback.format_exc())))

        threading.Thread(target=work, daemon=True).start()
        self.after(80, self._poll_queue)

    def _poll_queue(self) -> None:
        try:
            kind, payload = self._queue.get_nowait()
        except queue.Empty:
            self.after(80, self._poll_queue)
            return
        if kind == "ok":
            res, after_save = payload
            self._on_result(res, after_save)
        else:
            ex, err = payload
            self._on_error(ex, err)

    def _on_error(self, ex: Exception, err: str) -> None:
        self._busy = False
        self.progress.stop()
        self.set_status(tr("status.compute_failed"))
        messagebox.showerror(tr("dlg.compute_failed"),
                             f"{ex}\n\n{err.splitlines()[-3] if err else ''}")

    def _current_roi_info(self) -> dict:
        """当前 ROI 的来源记录：建议候选 i/n（含阈值名/置信度）或 manual。"""
        cands = getattr(self, "_roi_cands", None) or []
        if not cands:
            return manual_roi_info() if self.view.polygon else {}
        idx = int(getattr(self, "_roi_cand_idx", 0))
        if 0 <= idx < len(cands) and polygons_equal(self.view.polygon, cands[idx]["polygon"]):
            r = getattr(self, "_roi_result", None) or {}
            return roi_info_from_result(r, idx, source="suggest", params=self.session.params)
        return manual_roi_info() if self.view.polygon else {}

    def _attach_roi_info(self, res: AnalysisResult) -> None:
        e = self.session.find(res.path)
        if e is None:
            return
        info = self._current_roi_info()
        old = e.roi_info or {}
        if (info.get("source") == "manual" and old.get("candidate")
                and old.get("polygon_md5") == polygon_md5(self.view.polygon)):
            info = old            # 重新打开工程后未改动轮廓：沿用已有的候选来源记录
        e.roi_info = info
        e.row.update(roi_row_fields(info))

    def _on_result(self, res: AnalysisResult, after_save: bool) -> None:
        self._busy = False
        self.progress.stop()
        self.current_result = res
        self.session.params = res.params
        self.view.set_overlays(dark=res.dark_mask, focal=res.focal_mask, roi=res.roi_mask)
        self._show_result(res)
        self._objects_by_code[res.code] = [o.as_row() for o in res.objects]
        self.session.update_from_result(res)
        self._attach_roi_info(res)
        self._refresh_tree()
        self.set_status(tr("status.done", code=res.code, t=res.elapsed_s))
        self._update_guide()
        if after_save:
            if self._save_artifacts(res):
                if self.index + 1 < len(self.session.entries):
                    self.load_index(self.index + 1)

    def _clear_result_text(self) -> None:
        self.result_text.delete("1.0", "end")
        self.qc_text.delete("1.0", "end")

    def _show_result(self, res: AnalysisResult) -> None:
        m = res.metrics
        lines = [
            f'{tr("res.image")}: {res.code}',
            f'{tr("res.file")}: {os.path.basename(res.path)}',
            "",
            f'{tr("res.roi_area")}: {res.roi_mask.sum() * res.params.um_per_px ** 2 / 1e6:.4f} mm²',
            f'{tr("res.dark_area")}: {m.dark_mm2:.4f} mm²',
            f'{tr("res.daf")}: {m.daf_pct:.2f} %  (95%CI {m.ci_low:.2f}–{m.ci_high:.2f})',
            f'{tr("res.daf_raw")}: {m.daf_raw_pct:.2f} %',
            tr("res.artifact_line", p=f"{m.artifact_pct:.1f}", n=m.n_rejected),
            f'{tr("res.reject_state")}: ' + (tr("res.reject_on") if res.params.auto_reject else tr("res.reject_off")),
            f'{tr("res.focal")}: {m.focal_pct:.2f} %',
            "",
            f'{tr("res.mean_u")}: {m.mean_u:.3f}',
            f'{tr("res.diffuse")}: {m.diffuse_u:.3f}',
            f'{tr("res.excess")}: {m.excess_load:.4f}',
            "",
            f'{tr("res.n_objects")}: {m.n_objects}',
            f'{tr("res.obj_mean")}: {m.obj_mean_um2:.1f} µm²',

            "",
            f'{tr("res.light_ref")}: {res.calibration.light_value:.1f}',
            f'{tr("res.dark_ref")}: {res.calibration.dark_value:.1f}',
            f'{tr("res.span")}: {res.calibration.span:.3f}',
            f'{tr("res.contrast")}: {res.calibration.contrast:.2f}',
            f'{tr("res.null")}: {res.null.mu:.3f} / {res.null.sigma:.3f}',
            f'{tr("res.tau")}: {res.tau_u:.3f}  (R={res.tau_int:.0f})',
            "",
            f'{tr("res.sensitivity")}: {m.daf_tau_low:.2f} / {m.daf_tau_mid:.2f} / {m.daf_tau_high:.2f} %',
            f'{tr("res.grade")}: {self._grade(res.qc.grade)} ({res.qc.score})',
        ]
        info = self._current_roi_info()
        if info and info.get("candidate"):
            conf = info.get("confidence")
            lines.insert(4, tr("res.roi_src_suggest", i=info["candidate"], n=info["n_candidates"],
                               m=info.get("method", ""), c=("—" if conf is None else f"{conf:.2f}")))
        else:
            lines.insert(4, tr("res.roi_src_manual"))
        if m.artifact_pct > 0 and not self.var_show_reject.get():
            lines.append(tr("res.reject_note"))
        lines.append("")
        lines.append(tr("res.hint"))
        self.result_text.delete("1.0", "end")
        self.result_text.insert("1.0", "\n".join(lines))
        self._show_qc(res)

    def _grade(self, grade: str) -> str:
        text = tr("grade." + grade)
        return grade if text == "grade." + grade else text

    def _qc_message(self, flag) -> str:
        key = "qc." + flag.code
        text = tr(key)
        return flag.message if text == key else text

    def _show_qc(self, res: AnalysisResult) -> None:
        self.qc_text.delete("1.0", "end")
        tags = {"fail": "fail", "warn": "warn", "info": "info"}
        good = res.qc.grade in ("优", "良")
        self.qc_text.insert("end", tr("qc.title", grade=self._grade(res.qc.grade), score=res.qc.score) + "\n\n",
                            "ok" if good else "info")
        if not res.qc.flags:
            self.qc_text.insert("end", tr("qc.none") + "\n", "ok")
        for f in res.qc.flags:
            mark = {"fail": "✕", "warn": "!", "info": "i"}[f.level]
            self.qc_text.insert("end", f"[{mark}] {self._qc_message(f)}\n", tags.get(f.level, "info"))
            if f.value is not None:
                self.qc_text.insert("end", "      " + tr("qc.value", v=f"{f.value:.3g}", l=f"{f.limit:.3g}") + "\n")
        self.qc_text.insert("end", "\n" + tr("qc.note") + "\n")

    def _show_row(self, row: Dict) -> None:
        keys = ["code", "daf_pct", "dark_mm2", "focal_pct", "mean_u", "n_objects",
                "threshold_u", "ref_contrast", "qc_grade"]
        txt = "\n".join(f"{k:16s}{row.get(k, '')}" for k in keys)
        self.result_text.delete("1.0", "end")
        self.result_text.insert("1.0", txt)

    def _refresh_tree(self) -> None:
        for i in self.tree.get_children():
            self.tree.delete(i)
        for e in self.session.entries:
            daf = e.row.get("daf_pct", "")
            grade = e.row.get("qc_grade", "")
            if grade:
                grade = self._grade(grade)
            self.tree.insert("", "end", values=(e.code, f"{float(daf):.2f}" if daf != "" else "", grade))

    def _tree_select(self, ev) -> None:
        sel = self.tree.selection()
        if not sel:
            return
        idx = self.tree.index(sel[0])
        if 0 <= idx < len(self.session.entries) and idx != self.index:
            self.load_index(idx)

    # ------------------------------------------------------------------
    # GeoJSON 互操作（QuPath）
    # ------------------------------------------------------------------
    def import_geojson(self) -> None:
        if self.current_image is None:
            messagebox.showinfo(tr("dlg.tip"), tr("dlg.need_image"))
            return
        path = filedialog.askopenfilename(
            title=tr("dlg.import_geojson"),
            filetypes=[(tr("dlg.geojson_filter"), "*.geojson *.json"), (tr("dlg.all_files"), "*.*")])
        if not path:
            return
        try:
            poly, light, dark, _img, _code = import_annotation(path)
        except Exception as ex:
            messagebox.showerror(tr("dlg.open_failed"), str(ex))
            return
        if len(poly) < 3:
            messagebox.showwarning(tr("dlg.warn"), tr("dlg.no_polygon"))
            return
        self.view.polygon = [tuple(p) for p in poly]
        self.view.light_pts = [tuple(p) for p in light]
        self.view.dark_pts = [tuple(p) for p in dark]
        self.view.closed = True
        self.view.set_overlays()
        self._annotation_changed()
        self.set_status(tr("status.geojson_imported", p=os.path.basename(path)))

    def export_geojson(self) -> None:
        if len(self.view.polygon) < 3:
            messagebox.showinfo(tr("dlg.tip"), tr("dlg.no_roi_to_export"))
            return
        code = ""
        if self.session.entries:
            code = self.session.entries[self.index].code
        default = (code or "annotation") + ".geojson"
        path = filedialog.asksaveasfilename(
            title=tr("dlg.export_geojson"), defaultextension=".geojson",
            initialfile=default,
            filetypes=[(tr("dlg.geojson_filter"), "*.geojson"), (tr("dlg.all_files"), "*.*")])
        if not path:
            return
        meas = {}
        if self.current_result is not None:
            m = self.current_result.metrics
            meas = {"daf_pct": float(m.daf_pct), "ci_low": float(m.ci_low),
                    "ci_high": float(m.ci_high), "tau_int": float(self.current_result.tau_int),
                    "tau_u": float(self.current_result.tau_u),
                    "daf_tau_low": float(m.daf_tau_low), "daf_tau_mid": float(m.daf_tau_mid),
                    "daf_tau_high": float(m.daf_tau_high)}
        export_annotation(path, self.current_path or "", self.view.polygon,
                          self.view.light_pts, self.view.dark_pts, code=code, measurements=meas)
        self.set_status(tr("status.geojson_exported", p=os.path.basename(path)))

    # ------------------------------------------------------------------
    # 导出
    # ------------------------------------------------------------------
    def export_csv(self) -> None:
        rows = self.session.results_rows()
        if not rows:
            messagebox.showinfo(tr("dlg.tip"), tr("dlg.no_results"))
            return
        path = filedialog.asksaveasfilename(title=tr("dlg.export_csv"), defaultextension=".csv",
                                            filetypes=[("CSV", "*.csv")])
        if not path:
            return
        export_results(path, rows)
        base = os.path.splitext(path)[0]
        export_methods_md(base + "_methods.md", self.session.params)
        self.set_status(tr("status.exported", p=path))

    def export_objects(self) -> None:
        if not self.session.entries:
            return
        objects = dict(self._objects_by_code)
        if not objects:
            messagebox.showinfo(tr("dlg.tip"), tr("dlg.objects_recompute"))
            return
        path = filedialog.asksaveasfilename(title=tr("dlg.export_objects"), defaultextension=".csv",
                                            filetypes=[("CSV", "*.csv")])
        if path:
            export_objects(path, objects)
            self.set_status(tr("status.exported", p=path))

    def export_html(self) -> None:
        rows = self.session.results_rows()
        if not rows:
            messagebox.showinfo(tr("dlg.tip"), tr("dlg.no_results"))
            return
        path = filedialog.asksaveasfilename(title=tr("dlg.export_html"), defaultextension=".html",
                                            filetypes=[("HTML", "*.html")])
        if not path:
            return
        outdir = os.path.splitext(path)[0] + "_overlays"
        os.makedirs(outdir, exist_ok=True)
        overlays = {}
        if self.current_result is not None:
            p = os.path.join(outdir, self.current_result.code + ".jpg")
            res = self.current_result
            save_overlay(p, self.current_image.rgb, res.roi_mask, res.dark_mask, res.focal_mask,
                         res.light_pts, res.dark_pts, res.polygon,
                         format_caption(res.code, res.metrics.daf_pct, res.metrics.dark_mm2, res.tau_u))
            overlays[res.code] = p
        export_html(path, rows, self.session.params, overlays,
                    project=self.session.project, operator=self.session.operator)
        self.set_status(tr("status.exported", p=path))

    # ------------------------------------------------------------------
    # 帮助
    # ------------------------------------------------------------------
    def show_help(self) -> None:
        self._text_dialog(tr("dlg.guide"), tr("help.text"), 640, 580)

    def show_methods(self) -> None:
        self._text_dialog(tr("dlg.methods"), tr("methods.text"), 660, 580)

    def show_about(self) -> None:
        messagebox.showinfo(tr("dlg.about"),
                            tr("about.text", name=tr("app.name"), v=VERSION))

    def _text_dialog(self, title: str, text: str, w: int, h: int) -> None:
        win = tk.Toplevel(self)
        win.title(title)
        win.geometry(f"{w}x{h}")
        txt = tk.Text(win, font=font(10), wrap="word", padx=16, pady=14,
                      bg="#FFFFFF", relief="flat")
        txt.pack(fill="both", expand=True)
        txt.insert("1.0", text)
        txt.config(state="disabled")

    # ------------------------------------------------------------------
    def on_close(self) -> None:
        if self.session.entries and any(e.done for e in self.session.entries):
            if not messagebox.askyesno(tr("dlg.exit"), tr("dlg.save_before_exit")):
                self.destroy()
                return
            self.save_project()
        self.destroy()
