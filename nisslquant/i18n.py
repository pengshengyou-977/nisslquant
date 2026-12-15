# -*- coding: utf-8 -*-
"""界面多语言支持。

支持：简体中文、繁體中文、English、Français、Русский、日本語、한국어。
新增语言只需在 LANGUAGES 与 T 中增加条目；缺失的键回退到英文，再回退到简体中文。
"""
from __future__ import annotations

from typing import Dict

LANGUAGES = {
    "zh_CN": "简体中文",
    "zh_TW": "繁體中文",
    "en": "English",
    "fr": "Français",
    "ru": "Русский",
    "ja": "日本語",
    "ko": "한국어",
}

_current = "zh_CN"


def set_language(code: str) -> None:
    global _current
    if code in LANGUAGES:
        _current = code


def current_language() -> str:
    return _current


def ui_family() -> str:
    """当前语言在 Windows 上较合适的界面字体。"""
    return {
        "zh_CN": "Microsoft YaHei",
        "zh_TW": "Microsoft JhengHei",
        "ja": "Yu Gothic UI",
        "ko": "Malgun Gothic",
    }.get(_current, "Segoe UI")


def tr(key: str, **kw) -> str:
    text = T.get(_current, {}).get(key)
    if text is None:
        text = T["en"].get(key, T["zh_CN"].get(key, key))
    try:
        return text.format(**kw) if kw else text
    except Exception:
        return text


T: Dict[str, Dict[str, str]] = {
    # ------------------------------------------------------------------
    "zh_CN": {
        "app.name": "尼氏深染面积定量分析系统",
        "app.title": "尼氏深染面积定量分析系统  v{v}",
        "menu.file": "文件", "menu.file.open_files": "打开图像文件…",
        "menu.file.open_folder": "打开文件夹…", "menu.file.open_project": "打开工程…",
        "menu.file.save_project": "保存工程", "menu.file.save_as": "工程另存为…",
        "menu.file.export_csv": "导出逐张结果 CSV…", "menu.file.export_objects": "导出逐对象明细 CSV…",
        "menu.file.export_html": "导出 HTML 质控报告…", "menu.file.exit": "退出",
        "menu.edit": "编辑", "menu.edit.clear": "清除当前标注", "menu.edit.blind": "盲法随机代号",
        "menu.view": "视图", "menu.view.fit": "适应窗口", "menu.view.zoom_in": "放大",
        "menu.view.zoom_out": "缩小", "menu.settings": "设置", "menu.settings.language": "语言",
        "menu.help": "帮助", "menu.help.guide": "使用说明", "menu.help.methods": "方法学参数说明",
        "menu.help.about": "关于",

        "tb.roi": "① 勾画 ROI", "tb.light": "② 浅染参考", "tb.dark": "③ 深染参考",
        "tb.pan": "浏览/平移", "tb.close": "闭合轮廓", "tb.compute": "计算",
        "tb.prev": "◀ 上一张", "tb.next": "下一张 ▶", "tb.save_next": "保存并下一张", "tb.peek": "按住看原图",

        "tab.params": "参数", "tab.results": "结果", "tab.qc": "质控", "tab.list": "清单",
        "param.scale": "比例尺（µm/px）", "param.alpha": "错误率 α",
        "param.sigma": "分解尺度 σ（px）", "param.min_area": "最小对象面积（µm²）",
        "param.channel": "颜色通道（1=R）", "param.decompose": "启用局灶/弥漫分解",
        "param.apply": "应用参数", "param.tips": "操作提示", "param.language": "界面语言",
        "tip.text": ("1. 沿颗粒层外缘逐点单击，点回起点或按 Enter 闭合；\n"
                     "2. 在浅色组织上点 1–3 处浅染参考；\n"
                     "3. 在深色斑块上点 1–3 处深染参考；\n"
                     "4. 点「计算」，查看叠加图与质控；\n"
                     "5. 「保存并下一张」自动入库。\n\n"
                     "滚轮缩放，右键拖动平移，右键单击撤销上一个点。"),
        "canvas.open_hint": "请打开尼氏染色图像",
        "tree.code": "代号", "tree.daf": "深染%", "tree.grade": "可信度",

        "status.ready": "就绪", "status.first_hint": "请打开图像或文件夹开始；按 F1 查看使用说明",
        "status.mode_roi": "勾画 ROI：沿颗粒层外缘逐点单击，Enter 或点回起点闭合",
        "status.mode_light": "浅染参考：在浅色组织上点 1–3 处",
        "status.mode_dark": "深染参考：在深色斑块上点 1–3 处",
        "status.mode_pan": "浏览模式：左键拖动平移，滚轮缩放",
        "status.annotation": "ROI 顶点 {n} 个；浅参考 {l} 处；深参考 {d} 处",
        "status.params_applied": "参数已应用", "status.loaded": "已载入 {n} 张图像",
        "status.last": "已到最后一题", "status.saved_project": "工程已保存：{p}",
        "status.opened_project": "已打开工程：{p}", "status.blind_on": "已启用盲法：界面只显示随机代号",
        "status.closed": "轮廓已闭合，请点选浅染与深染参考区", "status.computing": "正在计算…",
        "status.compute_failed": "计算失败", "status.done": "完成：{code}　用时 {t:.2f} s",
        "status.exported": "已导出：{p}", "status.lang_changed": "界面语言已切换",

        "dlg.error": "错误", "dlg.param_error": "请检查参数格式：{e}",
        "dlg.open_images": "选择尼氏染色图像", "dlg.images_filter": "图像文件", "dlg.all_files": "全部文件",
        "dlg.open_folder": "选择图像文件夹", "dlg.warn": "提示", "dlg.no_images": "该文件夹内没有可识别的图像文件",
        "dlg.read_failed": "读取失败", "dlg.save_project": "保存工程", "dlg.nqproj": "NisslQuant 工程",
        "dlg.open_project": "打开工程", "dlg.open_failed": "打开失败", "dlg.blind_title": "盲法",
        "dlg.blind_confirm": "将把文件名替换为随机代号并打乱顺序，\n对应关系仅保存在工程文件中。是否继续？",
        "dlg.tip": "提示", "dlg.need_image": "请先打开图像", "dlg.need_roi": "请先勾画并闭合 ROI",
        "dlg.need_refs": "请分别点选浅染参考与深染参考", "dlg.compute_failed": "计算失败",
        "dlg.export_csv": "导出逐张结果", "dlg.export_objects": "导出逐对象明细",
        "dlg.export_html": "导出 HTML 报告", "dlg.no_results": "尚无已完成的结果",
        "dlg.objects_recompute": "逐对象明细需在本次会话中重新计算后导出",
        "dlg.exit": "退出", "dlg.save_before_exit": "是否保存工程后再退出？",
        "dlg.about": "关于", "dlg.guide": "使用说明", "dlg.methods": "方法学参数说明",

        "res.image": "图像", "res.file": "文件", "res.roi_area": "ROI 面积",
        "res.dark_area": "深染面积", "res.daf": "深染面积比", "res.daf_raw": "剔除前面积比",
        "res.artifact": "伪影占候选", "res.focal": "局灶深染比", "res.mean_u": "平均标准化密度",
        "res.diffuse": "弥漫染色指数", "res.excess": "超额染色负荷", "res.n_objects": "深染对象数",
        "res.obj_mean": "对象平均面积", "res.rejected": "伪影剔除", "res.light_ref": "浅参考 R",
        "res.dark_ref": "深参考 R", "res.span": "标定跨度 OD", "res.contrast": "参考对比度",
        "res.null": "零分布 μ/σ", "res.tau": "阈值 τ_u", "res.sensitivity": "阈值敏感性",
        "res.grade": "可信度",

        "qc.title": "综合可信度：{grade}（{score} 分）", "qc.none": "未见异常。",
        "qc.value": "当前值 {v}，阈值 {l}", "qc.note": "提示：质控只标注不确定性来源，不替代人工复核。",
        "grade.优": "优", "grade.良": "良", "grade.可疑": "可疑", "grade.不合格": "不合格",

        "qc.REF_N": "参考区点数不足", "qc.REF_CONTRAST_FAIL": "浅/深参考对比不足，标定不可靠",
        "qc.REF_CONTRAST_WARN": "参考对比偏低",
        "qc.UNIMODAL": "ROI 内染色密度近似单峰，深染与浅染为连续过渡，面积比应结合连续指标解读",
        "qc.CI_WIDE": "深染面积比的 95% 置信区间过宽", "qc.SATURATION": "过饱和像素比例偏高，深染区可能被低估",
        "qc.ARTIFACT": "候选深染面积剔除比例偏高，请检查切片折叠、染料沉淀或最小面积设置",
        "qc.DAF_LOW": "深染面积比接近零，可能参考区选择不当或切片过淡",
        "qc.DAF_HIGH": "深染面积比过高，可能阈值偏低或整体过染",
        "qc.TAU_SENS": "结果对阈值位置较敏感，应固定阈值位置并报告敏感性区间",

        "about.text": ("{name}\n版本 {v}\n\n面向尼氏染色海马齿状回颗粒层深染面积的\n半自动化定量工具。\n\n"
                       "算法：双参考光密度标定 + 两参考中点阈值 +\n多尺度密度分解 + 伪影剔除 + 不确定度评估。"),
        "help.text": ("【使用流程】\n\n1. 打开图像或文件夹（Ctrl+O / Ctrl+Shift+O）。\n"
                      "2. 选择「① 勾画 ROI」，沿颗粒层外缘逐点单击；点回起点、双击或按 Enter 闭合；右键撤销。\n"
                      "3. 选择「② 浅染参考」，在层内浅色组织上点 1–3 处。\n"
                      "4. 选择「③ 深染参考」，在深色斑块上点 1–3 处。\n"
                      "5. 点「计算」（Ctrl+Enter），查看叠加图、结果与质控。\n"
                      "6. 点「保存并下一张」入库；结束后导出 CSV 与 HTML 报告。\n\n"
                      "【操作技巧】\n- 滚轮缩放；「浏览/平移」模式下左键拖动平移。\n"
                      "- Esc 清除当前标注；F 适应窗口。\n- 参数改动后需重新点「计算」。\n\n"
                      "【质控含义】\n- 参考对比度过低：浅/深参考太接近，标定不可靠。\n"
                      "- 近似单峰：深染与浅染为连续过渡，面积比应按分布尾部解读。\n"
                      "- 置信区间过宽：该张结果不稳，建议复核参考点或 ROI。"),
        "methods.text": ("【指标定义】\n\n标准化染色密度  u = (OD − OD_L) / (OD_D − OD_L)\n"
                         "光密度          OD = −lg(I / I₀)，I₀ 取浅参考中位强度\n\n"
                         "深染面积比 DAF   = 深染像素面积 / ROI 面积 × 100%\n"
                         "局灶深染比 FDF   = 局灶分量超阈像素面积 / ROI 面积 × 100%\n"
                         "弥漫染色指数 DSI = ROI 内低频分量中位数\n"
                         "超额染色负荷 ESL = mean(max(0, u − τ))\n\n"
                         "【阈值】\n浅染参考中位强度 L 与深染参考中位强度 D 取中点：\n"
                         "τ = (L + D) / 2。\n软件同时输出阈值位置 0.4、0.5、0.6 的敏感性区间；\n"
                         "局灶分量仍按浅参考零分布的单侧错误率 α 定阈。\n\n"
                         "【局灶/弥漫分解】\nu_s = Gauss(σ) * u，u_f = u − u_s；\n"
                         "σ 默认 35 px，约合一个颗粒细胞胞体直径。\n\n"
                         "【不确定度】\nROI 像素 bootstrap，默认 120 次，报告 95% 置信区间。\n"
                         "该区间只反映抽样误差，不含染色与切片本身的不确定性。"),
    },

    # ------------------------------------------------------------------
    "zh_TW": {
        "app.name": "尼氏深染面積定量分析系統",
        "app.title": "尼氏深染面積定量分析系統  v{v}",
        "menu.file": "檔案", "menu.file.open_files": "開啟影像檔案…",
        "menu.file.open_folder": "開啟資料夾…", "menu.file.open_project": "開啟專案…",
        "menu.file.save_project": "儲存專案", "menu.file.save_as": "專案另存新檔…",
        "menu.file.export_csv": "匯出逐張結果 CSV…", "menu.file.export_objects": "匯出逐物件明細 CSV…",
        "menu.file.export_html": "匯出 HTML 品管報告…", "menu.file.exit": "結束",
        "menu.edit": "編輯", "menu.edit.clear": "清除目前標註", "menu.edit.blind": "盲法隨機代號",
        "menu.view": "檢視", "menu.view.fit": "符合視窗", "menu.view.zoom_in": "放大",
        "menu.view.zoom_out": "縮小", "menu.settings": "設定", "menu.settings.language": "語言",
        "menu.help": "說明", "menu.help.guide": "使用說明", "menu.help.methods": "方法學參數說明",
        "menu.help.about": "關於",

        "tb.roi": "① 描繪 ROI", "tb.light": "② 淺染參考", "tb.dark": "③ 深染參考",
        "tb.pan": "瀏覽/平移", "tb.close": "閉合輪廓", "tb.compute": "計算",
        "tb.prev": "◀ 上一張", "tb.next": "下一張 ▶", "tb.save_next": "儲存並下一張", "tb.peek": "按住看原圖",

        "tab.params": "參數", "tab.results": "結果", "tab.qc": "品管", "tab.list": "清單",
        "param.scale": "比例尺（µm/px）", "param.alpha": "錯誤率 α",
        "param.sigma": "分解尺度 σ（px）", "param.min_area": "最小物件面積（µm²）",
        "param.channel": "顏色通道（1=R）", "param.decompose": "啟用局灶/瀰漫分解",
        "param.apply": "套用參數", "param.tips": "操作提示", "param.language": "介面語言",
        "tip.text": ("1. 沿顆粒層外緣逐點點擊，點回起點或按 Enter 閉合；\n"
                     "2. 在淺色組織上點 1–3 處淺染參考；\n"
                     "3. 在深色斑塊上點 1–3 處深染參考；\n"
                     "4. 點「計算」，查看疊加圖與品管；\n"
                     "5. 「儲存並下一張」自動入庫。\n\n"
                     "滾輪縮放，右鍵拖動平移，右鍵點擊復原上一個點。"),
        "canvas.open_hint": "請開啟尼氏染色影像",
        "tree.code": "代號", "tree.daf": "深染%", "tree.grade": "可信度",

        "status.ready": "就緒", "status.first_hint": "請開啟影像或資料夾開始；按 F1 查看使用說明",
        "status.mode_roi": "描繪 ROI：沿顆粒層外緣逐點點擊，Enter 或點回起點閉合",
        "status.mode_light": "淺染參考：在淺色組織上點 1–3 處",
        "status.mode_dark": "深染參考：在深色斑塊上點 1–3 處",
        "status.mode_pan": "瀏覽模式：左鍵拖動平移，滾輪縮放",
        "status.annotation": "ROI 頂點 {n} 個；淺參考 {l} 處；深參考 {d} 處",
        "status.params_applied": "參數已套用", "status.loaded": "已載入 {n} 張影像",
        "status.last": "已到最後一題", "status.saved_project": "專案已儲存：{p}",
        "status.opened_project": "已開啟專案：{p}", "status.blind_on": "已啟用盲法：介面只顯示隨機代號",
        "status.closed": "輪廓已閉合，請點選淺染與深染參考區", "status.computing": "正在計算…",
        "status.compute_failed": "計算失敗", "status.done": "完成：{code}　用時 {t:.2f} s",
        "status.exported": "已匯出：{p}", "status.lang_changed": "介面語言已切換",

        "dlg.error": "錯誤", "dlg.param_error": "請檢查參數格式：{e}",
        "dlg.open_images": "選擇尼氏染色影像", "dlg.images_filter": "影像檔案", "dlg.all_files": "全部檔案",
        "dlg.open_folder": "選擇影像資料夾", "dlg.warn": "提示", "dlg.no_images": "該資料夾內沒有可辨識的影像檔案",
        "dlg.read_failed": "讀取失敗", "dlg.save_project": "儲存專案", "dlg.nqproj": "NisslQuant 專案",
        "dlg.open_project": "開啟專案", "dlg.open_failed": "開啟失敗", "dlg.blind_title": "盲法",
        "dlg.blind_confirm": "將把檔名替換為隨機代號並打亂順序，\n對應關係僅儲存在專案檔案中。是否繼續？",
        "dlg.tip": "提示", "dlg.need_image": "請先開啟影像", "dlg.need_roi": "請先描繪並閉合 ROI",
        "dlg.need_refs": "請分別點選淺染參考與深染參考", "dlg.compute_failed": "計算失敗",
        "dlg.export_csv": "匯出逐張結果", "dlg.export_objects": "匯出逐物件明細",
        "dlg.export_html": "匯出 HTML 報告", "dlg.no_results": "尚無已完成的結果",
        "dlg.objects_recompute": "逐物件明細需在本次工作階段重新計算後匯出",
        "dlg.exit": "結束", "dlg.save_before_exit": "是否儲存專案後再結束？",
        "dlg.about": "關於", "dlg.guide": "使用說明", "dlg.methods": "方法學參數說明",

        "res.image": "影像", "res.file": "檔案", "res.roi_area": "ROI 面積",
        "res.dark_area": "深染面積", "res.daf": "深染面積比", "res.daf_raw": "剔除前面積比",
        "res.artifact": "偽影占候選", "res.focal": "局灶深染比", "res.mean_u": "平均標準化密度",
        "res.diffuse": "瀰漫染色指數", "res.excess": "超額染色負荷", "res.n_objects": "深染物件數",
        "res.obj_mean": "物件平均面積", "res.rejected": "偽影剔除", "res.light_ref": "淺參考 R",
        "res.dark_ref": "深參考 R", "res.span": "標定跨度 OD", "res.contrast": "參考對比度",
        "res.null": "零分布 μ/σ", "res.tau": "閾值 τ_u", "res.sensitivity": "閾值敏感性",
        "res.grade": "可信度",

        "qc.title": "綜合可信度：{grade}（{score} 分）", "qc.none": "未見異常。",
        "qc.value": "目前值 {v}，閾值 {l}", "qc.note": "提示：品管只標註不確定性來源，不替代人工複核。",
        "grade.优": "優", "grade.良": "良", "grade.可疑": "可疑", "grade.不合格": "不合格",

        "qc.REF_N": "參考區點數不足", "qc.REF_CONTRAST_FAIL": "淺/深參考對比不足，標定不可靠",
        "qc.REF_CONTRAST_WARN": "參考對比偏低",
        "qc.UNIMODAL": "ROI 內染色密度近似單峰，深染與淺染為連續過渡，面積比應結合連續指標解讀",
        "qc.CI_WIDE": "深染面積比的 95% 信賴區間過寬", "qc.SATURATION": "過飽和像素比例偏高，深染區可能被低估",
        "qc.ARTIFACT": "候選深染面積剔除比例偏高，請檢查切片摺疊、染料沉澱或最小面積設定",
        "qc.DAF_LOW": "深染面積比接近零，可能參考區選擇不當或切片過淡",
        "qc.DAF_HIGH": "深染面積比過高，可能閾值偏低或整體過染",
        "qc.TAU_SENS": "結果對閾值位置較敏感，應固定閾值位置並報告敏感性區間",

        "about.text": ("{name}\n版本 {v}\n\n面向尼氏染色海馬齒狀回顆粒層深染面積的\n半自動化定量工具。\n\n"
                       "演算法：雙參考光密度標定 + 兩參考中點閾值 +\n多尺度密度分解 + 偽影剔除 + 不確定度評估。"),
        "help.text": ("【使用流程】\n\n1. 開啟影像或資料夾（Ctrl+O / Ctrl+Shift+O）。\n"
                      "2. 選擇「① 描繪 ROI」，沿顆粒層外緣逐點點擊；點回起點、雙擊或按 Enter 閉合；右鍵復原。\n"
                      "3. 選擇「② 淺染參考」，在層內淺色組織上點 1–3 處。\n"
                      "4. 選擇「③ 深染參考」，在深色斑塊上點 1–3 處。\n"
                      "5. 點「計算」（Ctrl+Enter），查看疊加圖、結果與品管。\n"
                      "6. 點「儲存並下一張」入庫；結束後匯出 CSV 與 HTML 報告。\n\n"
                      "【操作技巧】\n- 滾輪縮放；「瀏覽/平移」模式下左鍵拖動平移。\n"
                      "- Esc 清除目前標註；F 符合視窗。\n- 參數變更後需重新點「計算」。\n\n"
                      "【品管含義】\n- 參考對比度過低：淺/深參考太接近，標定不可靠。\n"
                      "- 近似單峰：深染與淺染為連續過渡，面積比應按分布尾部解讀。\n"
                      "- 信賴區間過寬：該張結果不穩，建議複核參考點或 ROI。"),
        "methods.text": ("【指標定義】\n\n標準化染色密度  u = (OD − OD_L) / (OD_D − OD_L)\n"
                         "光密度          OD = −lg(I / I₀)，I₀ 取淺參考中位強度\n\n"
                         "深染面積比 DAF   = 深染像素面積 / ROI 面積 × 100%\n"
                         "局灶深染比 FDF   = 局灶分量超閾像素面積 / ROI 面積 × 100%\n"
                         "瀰漫染色指數 DSI = ROI 內低頻分量中位數\n"
                         "超額染色負荷 ESL = mean(max(0, u − τ))\n\n"
                         "【閾值】\n淺染參考中位強度 L 與深染參考中位強度 D 取中點：\n"
                         "τ = (L + D) / 2。\n軟體同時輸出閾值位置 0.4、0.5、0.6 的敏感性區間；\n"
                         "局灶分量仍按淺參考零分布的單側錯誤率 α 定閾。\n\n"
                         "【局灶/瀰漫分解】\nu_s = Gauss(σ) * u，u_f = u − u_s；\n"
                         "σ 預設 35 px，約合一個顆粒細胞胞體直徑。\n\n"
                         "【不確定度】\nROI 像素 bootstrap，預設 120 次，報告 95% 信賴區間。\n"
                         "該區間只反映抽樣誤差，不含染色與切片本身的不確定性。"),
    },

    # ------------------------------------------------------------------
    "en": {
        "app.name": "Nissl Dark-Area Quantifier",
        "app.title": "Nissl Dark-Area Quantifier  v{v}",
        "menu.file": "File", "menu.file.open_files": "Open Image Files…",
        "menu.file.open_folder": "Open Folder…", "menu.file.open_project": "Open Project…",
        "menu.file.save_project": "Save Project", "menu.file.save_as": "Save Project As…",
        "menu.file.export_csv": "Export Results CSV…", "menu.file.export_objects": "Export Object Details CSV…",
        "menu.file.export_html": "Export HTML QC Report…", "menu.file.exit": "Exit",
        "menu.edit": "Edit", "menu.edit.clear": "Clear Annotation", "menu.edit.blind": "Blind Random Codes",
        "menu.view": "View", "menu.view.fit": "Fit to Window", "menu.view.zoom_in": "Zoom In",
        "menu.view.zoom_out": "Zoom Out", "menu.settings": "Settings", "menu.settings.language": "Language",
        "menu.help": "Help", "menu.help.guide": "User Guide", "menu.help.methods": "Method Notes",
        "menu.help.about": "About",

        "tb.roi": "① Draw ROI", "tb.light": "② Light Reference", "tb.dark": "③ Dark Reference",
        "tb.pan": "Browse/Pan", "tb.close": "Close Contour", "tb.compute": "Compute",
        "tb.prev": "◀ Previous", "tb.next": "Next ▶", "tb.save_next": "Save & Next", "tb.peek": "Hold to Compare",

        "tab.params": "Parameters", "tab.results": "Results", "tab.qc": "QC", "tab.list": "List",
        "param.scale": "Scale (µm/px)", "param.alpha": "Error rate α",
        "param.sigma": "Decomposition σ (px)", "param.min_area": "Min object area (µm²)",
        "param.channel": "Color channel (1=R)", "param.decompose": "Enable focal/diffuse decomposition",
        "param.apply": "Apply Parameters", "param.tips": "Workflow tips", "param.language": "Language",
        "tip.text": ("1. Click along the outer edge of the granule layer; click the first point or press Enter to close.\n"
                     "2. Mark 1–3 light reference areas on pale tissue.\n"
                     "3. Mark 1–3 dark reference areas on dark plaques.\n"
                     "4. Click Compute to view the overlay and QC.\n"
                     "5. Click Save & Next to store the result.\n\n"
                     "Wheel to zoom; right-drag to pan; right-click to undo the last point."),
        "canvas.open_hint": "Open a Nissl image",
        "tree.code": "Code", "tree.daf": "Dark %", "tree.grade": "Confidence",

        "status.ready": "Ready", "status.first_hint": "Open an image or folder to start; press F1 for help",
        "status.mode_roi": "Draw ROI: click along the granule layer; Enter or click the first point to close",
        "status.mode_light": "Light reference: click 1–3 pale areas",
        "status.mode_dark": "Dark reference: click 1–3 dark plaques",
        "status.mode_pan": "Browse: drag with the left button to pan, wheel to zoom",
        "status.annotation": "ROI vertices: {n}; light refs: {l}; dark refs: {d}",
        "status.params_applied": "Parameters applied", "status.loaded": "Loaded {n} images",
        "status.last": "Already at the last image", "status.saved_project": "Project saved: {p}",
        "status.opened_project": "Project opened: {p}", "status.blind_on": "Blind mode enabled: only random codes are shown",
        "status.closed": "Contour closed; now mark light and dark references", "status.computing": "Computing…",
        "status.compute_failed": "Computation failed", "status.done": "Done: {code} in {t:.2f} s",
        "status.exported": "Exported: {p}", "status.lang_changed": "Interface language changed",

        "dlg.error": "Error", "dlg.param_error": "Please check the parameter format: {e}",
        "dlg.open_images": "Select Nissl images", "dlg.images_filter": "Image files", "dlg.all_files": "All files",
        "dlg.open_folder": "Select image folder", "dlg.warn": "Notice", "dlg.no_images": "No recognizable image files in this folder",
        "dlg.read_failed": "Read failed", "dlg.save_project": "Save project", "dlg.nqproj": "NisslQuant project",
        "dlg.open_project": "Open project", "dlg.open_failed": "Open failed", "dlg.blind_title": "Blind mode",
        "dlg.blind_confirm": "File names will be replaced by random codes and shuffled.\nThe key is stored only in the project file. Continue?",
        "dlg.tip": "Notice", "dlg.need_image": "Please open an image first", "dlg.need_roi": "Please draw and close the ROI first",
        "dlg.need_refs": "Please mark both light and dark references", "dlg.compute_failed": "Computation failed",
        "dlg.export_csv": "Export results", "dlg.export_objects": "Export object details",
        "dlg.export_html": "Export HTML report", "dlg.no_results": "No completed results yet",
        "dlg.objects_recompute": "Object details must be recomputed in this session before export",
        "dlg.exit": "Exit", "dlg.save_before_exit": "Save the project before exiting?",
        "dlg.about": "About", "dlg.guide": "User Guide", "dlg.methods": "Method Notes",

        "res.image": "Image", "res.file": "File", "res.roi_area": "ROI area",
        "res.dark_area": "Dark area", "res.daf": "Dark-area fraction", "res.daf_raw": "Fraction before rejection",
        "res.artifact": "Artifacts among candidates", "res.focal": "Focal dark fraction", "res.mean_u": "Mean standardized density",
        "res.diffuse": "Diffuse staining index", "res.excess": "Excess staining load", "res.n_objects": "Dark objects",
        "res.obj_mean": "Mean object area", "res.rejected": "Artifacts rejected", "res.light_ref": "Light reference R",
        "res.dark_ref": "Dark reference R", "res.span": "Calibration span OD", "res.contrast": "Reference contrast",
        "res.null": "Null μ/σ", "res.tau": "Threshold τ_u", "res.sensitivity": "Threshold sensitivity",
        "res.grade": "Confidence",

        "qc.title": "Overall confidence: {grade} ({score})", "qc.none": "No abnormality detected.",
        "qc.value": "Current value {v}, limit {l}", "qc.note": "Note: QC flags sources of uncertainty; it does not replace manual review.",
        "grade.优": "Excellent", "grade.良": "Good", "grade.可疑": "Questionable", "grade.不合格": "Unacceptable",

        "qc.REF_N": "Too few reference points", "qc.REF_CONTRAST_FAIL": "Light/dark reference contrast too low; calibration unreliable",
        "qc.REF_CONTRAST_WARN": "Reference contrast is low",
        "qc.UNIMODAL": "The density histogram is nearly unimodal; dark and light form a continuum, so interpret the fraction together with continuous metrics",
        "qc.CI_WIDE": "The 95% CI of the dark-area fraction is too wide", "qc.SATURATION": "High saturated-pixel fraction; dark area may be underestimated",
        "qc.ARTIFACT": "High rejection fraction; check folding, dye precipitate, or the minimum-area setting",
        "qc.DAF_LOW": "Dark-area fraction is near zero; references may be misplaced or the section too pale",
        "qc.DAF_HIGH": "Dark-area fraction is very high; the threshold may be too low or the section overstained",
        "qc.TAU_SENS": "The result is sensitive to threshold position; fix the position and report the sensitivity range",

        "about.text": ("{name}\nVersion {v}\n\nA semi-automated tool for quantifying the dark-stained\n"
                       "area of the hippocampal dentate gyrus in Nissl sections.\n\n"
                       "Algorithm: dual-reference optical-density calibration + midpoint threshold +\n"
                       "multi-scale density decomposition + artifact rejection + uncertainty."),
        "help.text": ("[Workflow]\n\n1. Open images or a folder (Ctrl+O / Ctrl+Shift+O).\n"
                      "2. Select ① Draw ROI and click along the granule layer; close by clicking the first point, double-clicking, or pressing Enter; right-click to undo.\n"
                      "3. Select ② Light Reference and mark 1–3 pale areas.\n"
                      "4. Select ③ Dark Reference and mark 1–3 dark plaques.\n"
                      "5. Click Compute (Ctrl+Enter) to view the overlay, results and QC.\n"
                      "6. Click Save & Next; export CSV and HTML at the end.\n\n"
                      "[Tips]\n- Wheel to zoom; in Browse/Pan mode, drag with the left button.\n"
                      "- Esc clears the annotation; F fits the window.\n- Recompute after changing parameters.\n\n"
                      "[QC]\n- Low reference contrast: light and dark references are too close.\n"
                      "- Near-unimodal: dark and light form a continuum; read the fraction as a distribution tail.\n"
                      "- Wide CI: the result is unstable; recheck references or the ROI."),
        "methods.text": ("[Definitions]\n\nStandardized density  u = (OD − OD_L) / (OD_D − OD_L)\n"
                         "Optical density      OD = −lg(I / I₀), with I₀ the median light-reference intensity\n\n"
                         "DAF   = dark pixel area / ROI area × 100%\n"
                         "FDF   = focal-component area above threshold / ROI area × 100%\n"
                         "DSI   = median of the low-frequency component within the ROI\n"
                         "ESL   = mean(max(0, u − τ))\n\n"
                         "[Threshold]\nThe threshold is the midpoint between the median light reference L\n"
                         "and the median dark reference D: τ = (L + D) / 2.\n"
                         "The software also reports the range at positions 0.4, 0.5 and 0.6.\n"
                         "The focal component still uses the one-sided error rate α of the light-reference null.\n\n"
                         "[Focal/diffuse decomposition]\nu_s = Gauss(σ) * u, u_f = u − u_s;\n"
                         "σ defaults to 35 px, about one granule-cell soma.\n\n"
                         "[Uncertainty]\nROI pixel bootstrap, 120 resamples by default, 95% CI.\n"
                         "It reflects sampling error only, not staining or sectioning uncertainty."),
    },

    # ------------------------------------------------------------------
    "fr": {
        "app.name": "Quantification de l'aire sombre de Nissl",
        "app.title": "Quantification de l'aire sombre de Nissl  v{v}",
        "menu.file": "Fichier", "menu.file.open_files": "Ouvrir des images…",
        "menu.file.open_folder": "Ouvrir un dossier…", "menu.file.open_project": "Ouvrir un projet…",
        "menu.file.save_project": "Enregistrer le projet", "menu.file.save_as": "Enregistrer sous…",
        "menu.file.export_csv": "Exporter les résultats CSV…", "menu.file.export_objects": "Exporter les détails des objets CSV…",
        "menu.file.export_html": "Exporter le rapport HTML…", "menu.file.exit": "Quitter",
        "menu.edit": "Édition", "menu.edit.clear": "Effacer l'annotation", "menu.edit.blind": "Codes aléatoires (aveugle)",
        "menu.view": "Affichage", "menu.view.fit": "Ajuster à la fenêtre", "menu.view.zoom_in": "Zoom avant",
        "menu.view.zoom_out": "Zoom arrière", "menu.settings": "Paramètres", "menu.settings.language": "Langue",
        "menu.help": "Aide", "menu.help.guide": "Guide d'utilisation", "menu.help.methods": "Notes méthodologiques",
        "menu.help.about": "À propos",

        "tb.roi": "① Tracer la ROI", "tb.light": "② Référence claire", "tb.dark": "③ Référence sombre",
        "tb.pan": "Parcourir/Déplacer", "tb.close": "Fermer le contour", "tb.compute": "Calculer",
        "tb.prev": "◀ Précédent", "tb.next": "Suivant ▶", "tb.save_next": "Enregistrer et suivant", "tb.peek": "Maintenir pour comparer",

        "tab.params": "Paramètres", "tab.results": "Résultats", "tab.qc": "CQ", "tab.list": "Liste",
        "param.scale": "Échelle (µm/px)", "param.alpha": "Taux d'erreur α",
        "param.sigma": "Échelle de décomposition σ (px)", "param.min_area": "Aire minimale (µm²)",
        "param.channel": "Canal de couleur (1=R)", "param.decompose": "Activer la décomposition focale/diffuse",
        "param.apply": "Appliquer", "param.tips": "Conseils", "param.language": "Langue de l'interface",
        "tip.text": ("1. Cliquez le long du bord externe de la couche granulaire ; cliquez le premier point ou appuyez sur Entrée pour fermer.\n"
                     "2. Marquez 1–3 zones claires de référence sur le tissu pâle.\n"
                     "3. Marquez 1–3 zones sombres de référence sur les plaques sombres.\n"
                     "4. Cliquez Calculer pour voir la superposition et le CQ.\n"
                     "5. Cliquez Enregistrer et suivant pour stocker le résultat.\n\n"
                     "Molette pour zoomer ; glisser avec le bouton droit pour déplacer ; clic droit pour annuler le dernier point."),
        "canvas.open_hint": "Ouvrez une image Nissl",
        "tree.code": "Code", "tree.daf": "Sombre %", "tree.grade": "Fiabilité",

        "status.ready": "Prêt", "status.first_hint": "Ouvrez une image ou un dossier ; F1 pour l'aide",
        "status.mode_roi": "Tracer la ROI : cliquez le long de la couche granulaire ; Entrée ou premier point pour fermer",
        "status.mode_light": "Référence claire : cliquez 1–3 zones pâles",
        "status.mode_dark": "Référence sombre : cliquez 1–3 plaques sombres",
        "status.mode_pan": "Parcourir : glisser au bouton gauche pour déplacer, molette pour zoomer",
        "status.annotation": "Sommets ROI : {n} ; réf. claires : {l} ; réf. sombres : {d}",
        "status.params_applied": "Paramètres appliqués", "status.loaded": "{n} images chargées",
        "status.last": "Déjà à la dernière image", "status.saved_project": "Projet enregistré : {p}",
        "status.opened_project": "Projet ouvert : {p}", "status.blind_on": "Mode aveugle activé : seuls les codes aléatoires sont affichés",
        "status.closed": "Contour fermé ; marquez maintenant les références claire et sombre", "status.computing": "Calcul en cours…",
        "status.compute_failed": "Échec du calcul", "status.done": "Terminé : {code} en {t:.2f} s",
        "status.exported": "Exporté : {p}", "status.lang_changed": "Langue de l'interface modifiée",

        "dlg.error": "Erreur", "dlg.param_error": "Vérifiez le format des paramètres : {e}",
        "dlg.open_images": "Sélectionner des images Nissl", "dlg.images_filter": "Images", "dlg.all_files": "Tous les fichiers",
        "dlg.open_folder": "Sélectionner un dossier d'images", "dlg.warn": "Information", "dlg.no_images": "Aucune image reconnaissable dans ce dossier",
        "dlg.read_failed": "Échec de lecture", "dlg.save_project": "Enregistrer le projet", "dlg.nqproj": "Projet NisslQuant",
        "dlg.open_project": "Ouvrir un projet", "dlg.open_failed": "Échec de l'ouverture", "dlg.blind_title": "Mode aveugle",
        "dlg.blind_confirm": "Les noms de fichiers seront remplacés par des codes aléatoires et mélangés.\nLa correspondance n'est conservée que dans le projet. Continuer ?",
        "dlg.tip": "Information", "dlg.need_image": "Ouvrez d'abord une image", "dlg.need_roi": "Tracez et fermez d'abord la ROI",
        "dlg.need_refs": "Marquez les références claire et sombre", "dlg.compute_failed": "Échec du calcul",
        "dlg.export_csv": "Exporter les résultats", "dlg.export_objects": "Exporter les détails des objets",
        "dlg.export_html": "Exporter le rapport HTML", "dlg.no_results": "Aucun résultat terminé",
        "dlg.objects_recompute": "Les détails des objets doivent être recalculés dans cette session avant l'export",
        "dlg.exit": "Quitter", "dlg.save_before_exit": "Enregistrer le projet avant de quitter ?",
        "dlg.about": "À propos", "dlg.guide": "Guide d'utilisation", "dlg.methods": "Notes méthodologiques",

        "res.image": "Image", "res.file": "Fichier", "res.roi_area": "Aire ROI",
        "res.dark_area": "Aire sombre", "res.daf": "Fraction sombre", "res.daf_raw": "Fraction avant rejet",
        "res.artifact": "Artefacts parmi les candidats", "res.focal": "Fraction focale", "res.mean_u": "Densité standardisée moyenne",
        "res.diffuse": "Indice de coloration diffuse", "res.excess": "Charge de coloration excessive", "res.n_objects": "Objets sombres",
        "res.obj_mean": "Aire moyenne des objets", "res.rejected": "Artefacts rejetés", "res.light_ref": "Référence claire R",
        "res.dark_ref": "Référence sombre R", "res.span": "Étendue de calibration OD", "res.contrast": "Contraste des références",
        "res.null": "Nulle μ/σ", "res.tau": "Seuil τ_u", "res.sensitivity": "Sensibilité au seuil",
        "res.grade": "Fiabilité",

        "qc.title": "Fiabilité globale : {grade} ({score})", "qc.none": "Aucune anomalie détectée.",
        "qc.value": "Valeur actuelle {v}, limite {l}", "qc.note": "Note : le CQ signale les sources d'incertitude ; il ne remplace pas la relecture manuelle.",
        "grade.优": "Excellent", "grade.良": "Bon", "grade.可疑": "Douteux", "grade.不合格": "Inacceptable",

        "qc.REF_N": "Trop peu de points de référence", "qc.REF_CONTRAST_FAIL": "Contraste clair/sombre insuffisant ; calibration non fiable",
        "qc.REF_CONTRAST_WARN": "Contraste des références faible",
        "qc.UNIMODAL": "L'histogramme est presque unimodal ; sombre et clair forment un continuum, à interpréter avec les indices continus",
        "qc.CI_WIDE": "L'IC à 95 % de la fraction sombre est trop large", "qc.SATURATION": "Fraction de pixels saturés élevée ; l'aire sombre peut être sous-estimée",
        "qc.ARTIFACT": "Fraction de rejet élevée ; vérifiez les plis, le précipité de colorant ou l'aire minimale",
        "qc.DAF_LOW": "La fraction sombre est proche de zéro ; références peut-être mal placées ou coupe trop pâle",
        "qc.DAF_HIGH": "La fraction sombre est très élevée ; seuil peut-être trop bas ou coloration excessive",
        "qc.TAU_SENS": "Le résultat est sensible à la position du seuil ; fixez-la et rapportez l'intervalle de sensibilité",

        "about.text": ("{name}\nVersion {v}\n\nOutil semi-automatique de quantification de l'aire\n"
                       "intensément colorée du gyrus denté de l'hippocampe sur coupes de Nissl.\n\n"
                       "Algorithme : calibration optique à double référence + seuil médian +\n"
                       "décomposition multi-échelle + rejet des artefacts + incertitude."),
        "help.text": ("[Flux de travail]\n\n1. Ouvrez des images ou un dossier (Ctrl+O / Ctrl+Shift+O).\n"
                      "2. Choisissez ① Tracer la ROI et cliquez le long de la couche granulaire ; fermez par clic sur le premier point, double-clic ou Entrée ; clic droit pour annuler.\n"
                      "3. Choisissez ② Référence claire et marquez 1–3 zones pâles.\n"
                      "4. Choisissez ③ Référence sombre et marquez 1–3 plaques sombres.\n"
                      "5. Cliquez Calculer (Ctrl+Entrée) pour voir la superposition, les résultats et le CQ.\n"
                      "6. Cliquez Enregistrer et suivant ; exportez CSV et HTML à la fin.\n\n"
                      "[Astuces]\n- Molette pour zoomer ; en mode Parcourir, glisser au bouton gauche.\n"
                      "- Échap efface l'annotation ; F ajuste la fenêtre.\n- Recalculez après tout changement de paramètre.\n\n"
                      "[CQ]\n- Contraste faible : les références sont trop proches.\n"
                      "- Quasi unimodal : lire la fraction comme une queue de distribution.\n"
                      "- IC large : résultat instable ; revérifiez les références ou la ROI."),
        "methods.text": ("[Définitions]\n\nDensité standardisée  u = (OD − OD_L) / (OD_D − OD_L)\n"
                         "Densité optique      OD = −lg(I / I₀), I₀ = intensité médiane de la référence claire\n\n"
                         "DAF   = aire sombre / aire ROI × 100 %\n"
                         "FDF   = aire focale au-dessus du seuil / aire ROI × 100 %\n"
                         "DSI   = médiane de la composante basse fréquence dans la ROI\n"
                         "ESL   = moyenne(max(0, u − τ))\n\n"
                         "[Seuil]\nSeuil = milieu entre la référence claire médiane L et la référence sombre médiane D :\n"
                         "τ = (L + D) / 2.\nLe logiciel rapporte aussi les positions 0,4 ; 0,5 et 0,6.\n"
                         "La composante focale utilise toujours le taux d'erreur unilatéral α de la référence claire.\n\n"
                         "[Décomposition focale/diffuse]\nu_s = Gauss(σ) * u, u_f = u − u_s ;\n"
                         "σ = 35 px par défaut, environ un soma de cellule granulaire.\n\n"
                         "[Incertitude]\nBootstrap des pixels de la ROI, 120 rééchantillonnages, IC 95 %.\n"
                         "Il reflète l'erreur d'échantillonnage, pas l'incertitude de coloration ou de coupe."),
    },

    # ------------------------------------------------------------------
    "ru": {
        "app.name": "Количественная оценка тёмной области Nissl",
        "app.title": "Количественная оценка тёмной области Nissl  v{v}",
        "menu.file": "Файл", "menu.file.open_files": "Открыть изображения…",
        "menu.file.open_folder": "Открыть папку…", "menu.file.open_project": "Открыть проект…",
        "menu.file.save_project": "Сохранить проект", "menu.file.save_as": "Сохранить как…",
        "menu.file.export_csv": "Экспорт результатов CSV…", "menu.file.export_objects": "Экспорт деталей объектов CSV…",
        "menu.file.export_html": "Экспорт HTML-отчёта…", "menu.file.exit": "Выход",
        "menu.edit": "Правка", "menu.edit.clear": "Очистить разметку", "menu.edit.blind": "Слепые коды",
        "menu.view": "Вид", "menu.view.fit": "По размеру окна", "menu.view.zoom_in": "Увеличить",
        "menu.view.zoom_out": "Уменьшить", "menu.settings": "Настройки", "menu.settings.language": "Язык",
        "menu.help": "Справка", "menu.help.guide": "Руководство", "menu.help.methods": "Методические пояснения",
        "menu.help.about": "О программе",

        "tb.roi": "① Обвести ROI", "tb.light": "② Светлый эталон", "tb.dark": "③ Тёмный эталон",
        "tb.pan": "Просмотр/панорама", "tb.close": "Замкнуть контур", "tb.compute": "Рассчитать",
        "tb.prev": "◀ Назад", "tb.next": "Вперёд ▶", "tb.save_next": "Сохранить и далее", "tb.peek": "Удерживать: оригинал",

        "tab.params": "Параметры", "tab.results": "Результаты", "tab.qc": "Контроль", "tab.list": "Список",
        "param.scale": "Масштаб (µm/px)", "param.alpha": "Доля ошибки α",
        "param.sigma": "Масштаб разложения σ (px)", "param.min_area": "Мин. площадь объекта (µm²)",
        "param.channel": "Канал цвета (1=R)", "param.decompose": "Включить локальное/диффузное разложение",
        "param.apply": "Применить", "param.tips": "Подсказки", "param.language": "Язык интерфейса",
        "tip.text": ("1. Щёлкайте по внешнему краю зернистого слоя; замкните, щёлкнув первую точку или нажав Enter.\n"
                     "2. Отметьте 1–3 светлых эталонных участка на бледной ткани.\n"
                     "3. Отметьте 1–3 тёмных эталонных участка на тёмных бляшках.\n"
                     "4. Нажмите «Рассчитать», чтобы увидеть наложение и контроль.\n"
                     "5. Нажмите «Сохранить и далее».\n\n"
                     "Колесо — масштаб; правая кнопка — панорама и отмена последней точки."),
        "canvas.open_hint": "Откройте изображение Nissl",
        "tree.code": "Код", "tree.daf": "Тёмное %", "tree.grade": "Надёжность",

        "status.ready": "Готово", "status.first_hint": "Откройте изображение или папку; F1 — справка",
        "status.mode_roi": "Обводка ROI: щёлкайте по зернистому слою; Enter или первая точка — замкнуть",
        "status.mode_light": "Светлый эталон: отметьте 1–3 бледных участка",
        "status.mode_dark": "Тёмный эталон: отметьте 1–3 тёмные бляшки",
        "status.mode_pan": "Просмотр: перетаскивание левой кнопкой, колесо — масштаб",
        "status.annotation": "Вершин ROI: {n}; светлых эталонов: {l}; тёмных: {d}",
        "status.params_applied": "Параметры применены", "status.loaded": "Загружено изображений: {n}",
        "status.last": "Это последнее изображение", "status.saved_project": "Проект сохранён: {p}",
        "status.opened_project": "Проект открыт: {p}", "status.blind_on": "Слепой режим: показаны только случайные коды",
        "status.closed": "Контур замкнут; отметьте светлый и тёмный эталоны", "status.computing": "Расчёт…",
        "status.compute_failed": "Ошибка расчёта", "status.done": "Готово: {code} за {t:.2f} с",
        "status.exported": "Экспортировано: {p}", "status.lang_changed": "Язык интерфейса изменён",

        "dlg.error": "Ошибка", "dlg.param_error": "Проверьте формат параметров: {e}",
        "dlg.open_images": "Выберите изображения Nissl", "dlg.images_filter": "Изображения", "dlg.all_files": "Все файлы",
        "dlg.open_folder": "Выберите папку с изображениями", "dlg.warn": "Внимание", "dlg.no_images": "В этой папке нет распознаваемых изображений",
        "dlg.read_failed": "Ошибка чтения", "dlg.save_project": "Сохранить проект", "dlg.nqproj": "Проект NisslQuant",
        "dlg.open_project": "Открыть проект", "dlg.open_failed": "Ошибка открытия", "dlg.blind_title": "Слепой режим",
        "dlg.blind_confirm": "Имена файлов будут заменены случайными кодами и перемешаны.\nСоответствие хранится только в проекте. Продолжить?",
        "dlg.tip": "Внимание", "dlg.need_image": "Сначала откройте изображение", "dlg.need_roi": "Сначала обведите и замкните ROI",
        "dlg.need_refs": "Отметьте светлый и тёмный эталоны", "dlg.compute_failed": "Ошибка расчёта",
        "dlg.export_csv": "Экспорт результатов", "dlg.export_objects": "Экспорт деталей объектов",
        "dlg.export_html": "Экспорт HTML-отчёта", "dlg.no_results": "Пока нет готовых результатов",
        "dlg.objects_recompute": "Детали объектов нужно пересчитать в этом сеансе перед экспортом",
        "dlg.exit": "Выход", "dlg.save_before_exit": "Сохранить проект перед выходом?",
        "dlg.about": "О программе", "dlg.guide": "Руководство", "dlg.methods": "Методические пояснения",

        "res.image": "Изображение", "res.file": "Файл", "res.roi_area": "Площадь ROI",
        "res.dark_area": "Тёмная площадь", "res.daf": "Доля тёмной площади", "res.daf_raw": "Доля до отсева",
        "res.artifact": "Артефакты среди кандидатов", "res.focal": "Локальная тёмная доля", "res.mean_u": "Средняя стандартизованная плотность",
        "res.diffuse": "Индекс диффузного окрашивания", "res.excess": "Избыточная нагрузка окраски", "res.n_objects": "Тёмные объекты",
        "res.obj_mean": "Средняя площадь объекта", "res.rejected": "Отсеяно артефактов", "res.light_ref": "Светлый эталон R",
        "res.dark_ref": "Тёмный эталон R", "res.span": "Диапазон калибровки OD", "res.contrast": "Контраст эталонов",
        "res.null": "Нулевое μ/σ", "res.tau": "Порог τ_u", "res.sensitivity": "Чувствительность к порогу",
        "res.grade": "Надёжность",

        "qc.title": "Общая надёжность: {grade} ({score})", "qc.none": "Аномалий не обнаружено.",
        "qc.value": "Текущее значение {v}, предел {l}", "qc.note": "Примечание: контроль указывает источники неопределённости и не заменяет ручную проверку.",
        "grade.优": "Отлично", "grade.良": "Хорошо", "grade.可疑": "Сомнительно", "grade.不合格": "Неприемлемо",

        "qc.REF_N": "Слишком мало эталонных точек", "qc.REF_CONTRAST_FAIL": "Контраст светлого/тёмного эталона недостаточен; калибровка ненадёжна",
        "qc.REF_CONTRAST_WARN": "Контраст эталонов низкий",
        "qc.UNIMODAL": "Гистограмма почти унимодальна; тёмное и светлое образуют континуум, интерпретируйте долю вместе с непрерывными индексами",
        "qc.CI_WIDE": "95% ДИ доли тёмной площади слишком широк", "qc.SATURATION": "Высокая доля насыщенных пикселей; тёмная площадь может быть занижена",
        "qc.ARTIFACT": "Высокая доля отсева; проверьте складки, осадок красителя или минимальную площадь",
        "qc.DAF_LOW": "Доля тёмной площади близка к нулю; эталоны могут быть выбраны неверно или срез слишком бледен",
        "qc.DAF_HIGH": "Доля тёмной площади очень велика; порог может быть слишком низким или срез перекрашен",
        "qc.TAU_SENS": "Результат чувствителен к положению порога; зафиксируйте его и сообщите диапазон чувствительности",

        "about.text": ("{name}\nВерсия {v}\n\nПолуавтоматический инструмент количественной оценки\n"
                       "тёмной площади зубчатой извилины гиппокампа на срезах Nissl.\n\n"
                       "Алгоритм: двухэталонная оптическая калибровка + срединный порог +\n"
                       "многомасштабное разложение + отсев артефактов + неопределённость."),
        "help.text": ("[Порядок работы]\n\n1. Откройте изображения или папку (Ctrl+O / Ctrl+Shift+O).\n"
                      "2. Выберите ① Обвести ROI и щёлкайте по зернистому слою; замкните первой точкой, двойным щелчком или Enter; правая кнопка — отмена.\n"
                      "3. Выберите ② Светлый эталон и отметьте 1–3 бледных участка.\n"
                      "4. Выберите ③ Тёмный эталон и отметьте 1–3 тёмные бляшки.\n"
                      "5. Нажмите «Рассчитать» (Ctrl+Enter).\n"
                      "6. Нажмите «Сохранить и далее»; в конце экспортируйте CSV и HTML.\n\n"
                      "[Советы]\n- Колесо — масштаб; в режиме просмотра — перетаскивание левой кнопкой.\n"
                      "- Esc очищает разметку; F — по размеру окна.\n- После изменения параметров пересчитайте.\n\n"
                      "[Контроль]\n- Низкий контраст эталонов: они слишком близки.\n"
                      "- Почти унимодально: читайте долю как хвост распределения.\n"
                      "- Широкий ДИ: результат нестабилен, проверьте эталоны или ROI."),
        "methods.text": ("[Определения]\n\nСтандартизованная плотность  u = (OD − OD_L) / (OD_D − OD_L)\n"
                         "Оптическая плотность      OD = −lg(I / I₀), I₀ — медиана светлого эталона\n\n"
                         "DAF   = площадь тёмных пикселей / площадь ROI × 100%\n"
                         "FDF   = площадь локальной компоненты выше порога / площадь ROI × 100%\n"
                         "DSI   = медиана низкочастотной компоненты в ROI\n"
                         "ESL   = mean(max(0, u − τ))\n\n"
                         "[Порог]\nПорог — середина между медианой светлого эталона L и медианой тёмного D:\n"
                         "τ = (L + D) / 2.\nПрограмма также сообщает положения 0,4; 0,5 и 0,6.\n"
                         "Локальная компонента по-прежнему использует одностороннюю ошибку α.\n\n"
                         "[Разложение]\nu_s = Gauss(σ) * u, u_f = u − u_s;\n"
                         "σ по умолчанию 35 px, около одного тела зернистой клетки.\n\n"
                         "[Неопределённость]\nBootstrap пикселей ROI, 120 повторов, 95% ДИ.\n"
                         "Он отражает только ошибку выборки, а не неопределённость окраски или среза."),
    },

    # ------------------------------------------------------------------
    "ja": {
        "app.name": "ニッスル染色 濃染面積定量システム",
        "app.title": "ニッスル染色 濃染面積定量システム  v{v}",
        "menu.file": "ファイル", "menu.file.open_files": "画像ファイルを開く…",
        "menu.file.open_folder": "フォルダーを開く…", "menu.file.open_project": "プロジェクトを開く…",
        "menu.file.save_project": "プロジェクトを保存", "menu.file.save_as": "名前を付けて保存…",
        "menu.file.export_csv": "結果CSVを出力…", "menu.file.export_objects": "オブジェクト明細CSVを出力…",
        "menu.file.export_html": "HTMLレポートを出力…", "menu.file.exit": "終了",
        "menu.edit": "編集", "menu.edit.clear": "注釈を消去", "menu.edit.blind": "盲検用ランダムコード",
        "menu.view": "表示", "menu.view.fit": "ウィンドウに合わせる", "menu.view.zoom_in": "拡大",
        "menu.view.zoom_out": "縮小", "menu.settings": "設定", "menu.settings.language": "言語",
        "menu.help": "ヘルプ", "menu.help.guide": "使用説明", "menu.help.methods": "方法の説明",
        "menu.help.about": "バージョン情報",

        "tb.roi": "① ROIを描く", "tb.light": "② 淡染基準", "tb.dark": "③ 濃染基準",
        "tb.pan": "閲覧/移動", "tb.close": "輪郭を閉じる", "tb.compute": "計算",
        "tb.prev": "◀ 前へ", "tb.next": "次へ ▶", "tb.save_next": "保存して次へ", "tb.peek": "押して原画像",

        "tab.params": "パラメータ", "tab.results": "結果", "tab.qc": "品質管理", "tab.list": "一覧",
        "param.scale": "縮尺（µm/px）", "param.alpha": "誤差率 α",
        "param.sigma": "分解スケール σ（px）", "param.min_area": "最小面積（µm²）",
        "param.channel": "色チャンネル（1=R）", "param.decompose": "局所/びまん分解を有効化",
        "param.apply": "適用", "param.tips": "操作のヒント", "param.language": "表示言語",
        "tip.text": ("1. 顆粒層の外縁に沿ってクリックし、最初の点をクリックするか Enter で閉じます。\n"
                     "2. 淡い組織上に淡染基準を 1–3 か所クリックします。\n"
                     "3. 濃い斑塊上に濃染基準を 1–3 か所クリックします。\n"
                     "4. 「計算」で重ね合わせと品質管理を確認します。\n"
                     "5. 「保存して次へ」で保存します。\n\n"
                     "ホイールで拡大縮小、右ドラッグで移動、右クリックで直前の点を取消。"),
        "canvas.open_hint": "ニッスル画像を開いてください",
        "tree.code": "コード", "tree.daf": "濃染%", "tree.grade": "信頼度",

        "status.ready": "準備完了", "status.first_hint": "画像またはフォルダーを開いてください。F1 で説明",
        "status.mode_roi": "ROI 描画：顆粒層に沿ってクリックし、Enter または最初の点で閉じる",
        "status.mode_light": "淡染基準：淡い組織を 1–3 か所クリック",
        "status.mode_dark": "濃染基準：濃い斑塊を 1–3 か所クリック",
        "status.mode_pan": "閲覧モード：左ドラッグで移動、ホイールで拡大縮小",
        "status.annotation": "ROI 頂点 {n}、淡染基準 {l}、濃染基準 {d}",
        "status.params_applied": "パラメータを適用しました", "status.loaded": "{n} 枚の画像を読み込みました",
        "status.last": "最後の画像です", "status.saved_project": "プロジェクトを保存しました：{p}",
        "status.opened_project": "プロジェクトを開きました：{p}", "status.blind_on": "盲検モード：ランダムコードのみ表示",
        "status.closed": "輪郭を閉じました。淡染・濃染基準をクリックしてください", "status.computing": "計算中…",
        "status.compute_failed": "計算に失敗しました", "status.done": "完了：{code}　{t:.2f} 秒",
        "status.exported": "出力しました：{p}", "status.lang_changed": "表示言語を切り替えました",

        "dlg.error": "エラー", "dlg.param_error": "パラメータの形式を確認してください：{e}",
        "dlg.open_images": "ニッスル画像を選択", "dlg.images_filter": "画像ファイル", "dlg.all_files": "すべてのファイル",
        "dlg.open_folder": "画像フォルダーを選択", "dlg.warn": "お知らせ", "dlg.no_images": "このフォルダーに認識できる画像がありません",
        "dlg.read_failed": "読み込み失敗", "dlg.save_project": "プロジェクトを保存", "dlg.nqproj": "NisslQuant プロジェクト",
        "dlg.open_project": "プロジェクトを開く", "dlg.open_failed": "開けませんでした", "dlg.blind_title": "盲検",
        "dlg.blind_confirm": "ファイル名をランダムコードに置き換えて並べ替えます。\n対応表はプロジェクトにのみ保存されます。続行しますか？",
        "dlg.tip": "お知らせ", "dlg.need_image": "先に画像を開いてください", "dlg.need_roi": "先に ROI を描いて閉じてください",
        "dlg.need_refs": "淡染基準と濃染基準をそれぞれクリックしてください", "dlg.compute_failed": "計算に失敗しました",
        "dlg.export_csv": "結果を出力", "dlg.export_objects": "オブジェクト明細を出力",
        "dlg.export_html": "HTML レポートを出力", "dlg.no_results": "完了した結果がありません",
        "dlg.objects_recompute": "オブジェクト明細は今回のセッションで再計算してから出力してください",
        "dlg.exit": "終了", "dlg.save_before_exit": "終了前にプロジェクトを保存しますか？",
        "dlg.about": "バージョン情報", "dlg.guide": "使用説明", "dlg.methods": "方法の説明",

        "res.image": "画像", "res.file": "ファイル", "res.roi_area": "ROI 面積",
        "res.dark_area": "濃染面積", "res.daf": "濃染面積比", "res.daf_raw": "除去前面積比",
        "res.artifact": "候補中の偽影", "res.focal": "局所濃染比", "res.mean_u": "平均標準化密度",
        "res.diffuse": "びまん染色指数", "res.excess": "超過染色負荷", "res.n_objects": "濃染オブジェクト数",
        "res.obj_mean": "平均オブジェクト面積", "res.rejected": "偽影除去", "res.light_ref": "淡染基準 R",
        "res.dark_ref": "濃染基準 R", "res.span": "校正幅 OD", "res.contrast": "基準コントラスト",
        "res.null": "帰無 μ/σ", "res.tau": "閾値 τ_u", "res.sensitivity": "閾値感度",
        "res.grade": "信頼度",

        "qc.title": "総合信頼度：{grade}（{score} 点）", "qc.none": "異常は見られません。",
        "qc.value": "現在値 {v}、閾値 {l}", "qc.note": "注：品質管理は不確実性の所在を示すもので、目視確認の代わりではありません。",
        "grade.优": "優", "grade.良": "良", "grade.可疑": "疑わしい", "grade.不合格": "不合格",

        "qc.REF_N": "基準点が不足しています", "qc.REF_CONTRAST_FAIL": "淡染/濃染基準のコントラスト不足、校正が不確実",
        "qc.REF_CONTRAST_WARN": "基準コントラストが低い",
        "qc.UNIMODAL": "染色密度がほぼ単峰で、濃淡が連続しています。連続指標と併せて解釈してください",
        "qc.CI_WIDE": "濃染面積比の95%信頼区間が広すぎます", "qc.SATURATION": "飽和画素が多く、濃染面積が過小評価の可能性",
        "qc.ARTIFACT": "除外率が高い。切片の折れ、色素沈着、最小面積設定を確認してください",
        "qc.DAF_LOW": "濃染面積比がほぼゼロ。基準の位置または切片の淡さを確認してください",
        "qc.DAF_HIGH": "濃染面積比が高すぎます。閾値が低いか染色過多の可能性",
        "qc.TAU_SENS": "閾値位置に敏感です。位置を固定し、感度範囲を報告してください",

        "about.text": ("{name}\nバージョン {v}\n\nニッスル染色切片の海馬歯状回顆粒層における\n"
                       "濃染面積の半自動定量ツール。\n\n"
                       "アルゴリズム：二基準光密度校正 + 中点閾値 +\n多尺度分解 + 偽影除去 + 不確実性評価。"),
        "help.text": ("【使用手順】\n\n1. 画像またはフォルダーを開きます（Ctrl+O / Ctrl+Shift+O）。\n"
                      "2. 「① ROIを描く」で顆粒層の外縁をクリックし、最初の点・ダブルクリック・Enter で閉じます。右クリックで取消。\n"
                      "3. 「② 淡染基準」で淡い組織を1–3か所クリックします。\n"
                      "4. 「③ 濃染基準」で濃い斑塊を1–3か所クリックします。\n"
                      "5. 「計算」（Ctrl+Enter）で重ね合わせ・結果・品質管理を確認します。\n"
                      "6. 「保存して次へ」で保存し、最後に CSV と HTML を出力します。\n\n"
                      "【コツ】\n- ホイールで拡大縮小、閲覧モードでは左ドラッグで移動。\n"
                      "- Esc で注釈を消去、F でウィンドウに合わせます。\n- パラメータ変更後は再計算してください。\n\n"
                      "【品質管理】\n- 基準コントラストが低い：淡染と濃染が近すぎます。\n"
                      "- ほぼ単峰：面積比は分布の裾として解釈します。\n"
                      "- 信頼区間が広い：結果が不安定です。基準や ROI を再確認してください。"),
        "methods.text": ("【指標の定義】\n\n標準化染色密度  u = (OD − OD_L) / (OD_D − OD_L)\n"
                         "光密度          OD = −lg(I / I₀)、I₀ は淡染基準の中央値\n\n"
                         "濃染面積比 DAF   = 濃染画素面積 / ROI 面積 × 100%\n"
                         "局所濃染比 FDF   = 閾値超の局所成分面積 / ROI 面積 × 100%\n"
                         "びまん染色指数 DSI = ROI 内の低周波成分の中央値\n"
                         "超過染色負荷 ESL = mean(max(0, u − τ))\n\n"
                         "【閾値】\n淡染基準の中央値 L と濃染基準の中央値 D の中点：\n"
                         "τ = (L + D) / 2。\n閾値位置 0.4、0.5、0.6 の感度範囲も出力します。\n"
                         "局所成分は淡染基準の片側誤差率 α で定めます。\n\n"
                         "【局所/びまん分解】\nu_s = Gauss(σ) * u、u_f = u − u_s；\n"
                         "σ は既定 35 px（顆粒細胞の細胞体程度）。\n\n"
                         "【不確実性】\nROI 画素の bootstrap、既定 120 回、95% 信頼区間。\n"
                         "これは抽出誤差のみを反映し、染色や切片の不確実性は含みません。"),
    },

    # ------------------------------------------------------------------
    "ko": {
        "app.name": "니슬 염색 진한 영역 정량 시스템",
        "app.title": "니슬 염색 진한 영역 정량 시스템  v{v}",
        "menu.file": "파일", "menu.file.open_files": "이미지 파일 열기…",
        "menu.file.open_folder": "폴더 열기…", "menu.file.open_project": "프로젝트 열기…",
        "menu.file.save_project": "프로젝트 저장", "menu.file.save_as": "다른 이름으로 저장…",
        "menu.file.export_csv": "결과 CSV 내보내기…", "menu.file.export_objects": "객체 상세 CSV 내보내기…",
        "menu.file.export_html": "HTML 보고서 내보내기…", "menu.file.exit": "종료",
        "menu.edit": "편집", "menu.edit.clear": "주석 지우기", "menu.edit.blind": "블라인드 임의 코드",
        "menu.view": "보기", "menu.view.fit": "창에 맞추기", "menu.view.zoom_in": "확대",
        "menu.view.zoom_out": "축소", "menu.settings": "설정", "menu.settings.language": "언어",
        "menu.help": "도움말", "menu.help.guide": "사용 설명", "menu.help.methods": "방법 설명",
        "menu.help.about": "정보",

        "tb.roi": "① ROI 그리기", "tb.light": "② 연한 기준", "tb.dark": "③ 진한 기준",
        "tb.pan": "탐색/이동", "tb.close": "윤곽 닫기", "tb.compute": "계산",
        "tb.prev": "◀ 이전", "tb.next": "다음 ▶", "tb.save_next": "저장 후 다음", "tb.peek": "눌러서 원본",

        "tab.params": "매개변수", "tab.results": "결과", "tab.qc": "품질 관리", "tab.list": "목록",
        "param.scale": "축척(µm/px)", "param.alpha": "오류율 α",
        "param.sigma": "분해 척도 σ(px)", "param.min_area": "최소 면적(µm²)",
        "param.channel": "색상 채널(1=R)", "param.decompose": "국소/미만 분해 사용",
        "param.apply": "적용", "param.tips": "작업 안내", "param.language": "인터페이스 언어",
        "tip.text": ("1. 과립층 외곽을 따라 클릭하고, 첫 점을 클릭하거나 Enter로 닫습니다.\n"
                     "2. 연한 조직에 연한 기준을 1–3곳 클릭합니다.\n"
                     "3. 진한 반점에 진한 기준을 1–3곳 클릭합니다.\n"
                     "4. ‘계산’을 눌러 중첩 영상과 품질 관리를 확인합니다.\n"
                     "5. ‘저장 후 다음’으로 저장합니다.\n\n"
                     "휠로 확대/축소, 오른쪽 드래그로 이동, 오른쪽 클릭으로 마지막 점 취소."),
        "canvas.open_hint": "니슬 이미지를 여세요",
        "tree.code": "코드", "tree.daf": "진한 %", "tree.grade": "신뢰도",

        "status.ready": "준비됨", "status.first_hint": "이미지나 폴더를 여세요. F1은 도움말",
        "status.mode_roi": "ROI 그리기: 과립층을 따라 클릭하고 Enter 또는 첫 점으로 닫기",
        "status.mode_light": "연한 기준: 연한 조직을 1–3곳 클릭",
        "status.mode_dark": "진한 기준: 진한 반점을 1–3곳 클릭",
        "status.mode_pan": "탐색 모드: 왼쪽 드래그로 이동, 휠로 확대/축소",
        "status.annotation": "ROI 꼭짓점 {n}개; 연한 기준 {l}곳; 진한 기준 {d}곳",
        "status.params_applied": "매개변수를 적용했습니다", "status.loaded": "이미지 {n}장을 불러왔습니다",
        "status.last": "마지막 이미지입니다", "status.saved_project": "프로젝트 저장됨: {p}",
        "status.opened_project": "프로젝트 열림: {p}", "status.blind_on": "블라인드 모드: 임의 코드만 표시",
        "status.closed": "윤곽이 닫혔습니다. 연한/진한 기준을 클릭하세요", "status.computing": "계산 중…",
        "status.compute_failed": "계산 실패", "status.done": "완료: {code}, {t:.2f}초",
        "status.exported": "내보냄: {p}", "status.lang_changed": "인터페이스 언어가 변경되었습니다",

        "dlg.error": "오류", "dlg.param_error": "매개변수 형식을 확인하세요: {e}",
        "dlg.open_images": "니슬 이미지 선택", "dlg.images_filter": "이미지 파일", "dlg.all_files": "모든 파일",
        "dlg.open_folder": "이미지 폴더 선택", "dlg.warn": "알림", "dlg.no_images": "이 폴더에 인식 가능한 이미지가 없습니다",
        "dlg.read_failed": "읽기 실패", "dlg.save_project": "프로젝트 저장", "dlg.nqproj": "NisslQuant 프로젝트",
        "dlg.open_project": "프로젝트 열기", "dlg.open_failed": "열기 실패", "dlg.blind_title": "블라인드",
        "dlg.blind_confirm": "파일 이름을 임의 코드로 바꾸고 순서를 섞습니다.\n대응표는 프로젝트에만 저장됩니다. 계속할까요?",
        "dlg.tip": "알림", "dlg.need_image": "먼저 이미지를 여세요", "dlg.need_roi": "먼저 ROI를 그리고 닫으세요",
        "dlg.need_refs": "연한 기준과 진한 기준을 각각 클릭하세요", "dlg.compute_failed": "계산 실패",
        "dlg.export_csv": "결과 내보내기", "dlg.export_objects": "객체 상세 내보내기",
        "dlg.export_html": "HTML 보고서 내보내기", "dlg.no_results": "완료된 결과가 없습니다",
        "dlg.objects_recompute": "객체 상세는 이번 세션에서 다시 계산한 뒤 내보내야 합니다",
        "dlg.exit": "종료", "dlg.save_before_exit": "종료 전에 프로젝트를 저장할까요?",
        "dlg.about": "정보", "dlg.guide": "사용 설명", "dlg.methods": "방법 설명",

        "res.image": "이미지", "res.file": "파일", "res.roi_area": "ROI 면적",
        "res.dark_area": "진한 면적", "res.daf": "진한 면적비", "res.daf_raw": "제외 전 면적비",
        "res.artifact": "후보 중 인공물", "res.focal": "국소 진한 비", "res.mean_u": "평균 표준화 밀도",
        "res.diffuse": "미만 염색 지수", "res.excess": "초과 염색 부하", "res.n_objects": "진한 객체 수",
        "res.obj_mean": "객체 평균 면적", "res.rejected": "인공물 제외", "res.light_ref": "연한 기준 R",
        "res.dark_ref": "진한 기준 R", "res.span": "보정 폭 OD", "res.contrast": "기준 대비",
        "res.null": "귀무 μ/σ", "res.tau": "임계값 τ_u", "res.sensitivity": "임계값 민감도",
        "res.grade": "신뢰도",

        "qc.title": "종합 신뢰도: {grade}({score}점)", "qc.none": "이상이 없습니다.",
        "qc.value": "현재값 {v}, 기준 {l}", "qc.note": "참고: 품질 관리는 불확실성의 원인을 표시할 뿐, 육안 검토를 대체하지 않습니다.",
        "grade.优": "우수", "grade.良": "양호", "grade.可疑": "의심", "grade.不合格": "부적합",

        "qc.REF_N": "기준점이 부족합니다", "qc.REF_CONTRAST_FAIL": "연한/진한 기준 대비 부족, 보정 불신",
        "qc.REF_CONTRAST_WARN": "기준 대비가 낮습니다",
        "qc.UNIMODAL": "염색 밀도가 거의 단봉형입니다. 진한/연한이 연속이므로 연속 지표와 함께 해석하세요",
        "qc.CI_WIDE": "진한 면적비의 95% 신뢰구간이 너무 넓습니다", "qc.SATURATION": "포화 화소 비율이 높아 진한 면적이 과소평가될 수 있습니다",
        "qc.ARTIFACT": "제외 비율이 높습니다. 절편 주름, 염료 침전, 최소 면적 설정을 확인하세요",
        "qc.DAF_LOW": "진한 면적비가 거의 0입니다. 기준 위치나 절편의 옅음을 확인하세요",
        "qc.DAF_HIGH": "진한 면적비가 너무 높습니다. 임계값이 낮거나 과염색일 수 있습니다",
        "qc.TAU_SENS": "임계값 위치에 민감합니다. 위치를 고정하고 민감도 범위를 보고하세요",

        "about.text": ("{name}\n버전 {v}\n\n니슬 염색 절편의 해마 치상회 과립층 진한\n"
                       "면적을 반자동으로 정량하는 도구입니다.\n\n"
                       "알고리즘: 이중 기준 광밀도 보정 + 중점 임계값 +\n다중 척도 분해 + 인공물 제거 + 불확실성 평가."),
        "help.text": ("[사용 순서]\n\n1. 이미지나 폴더를 엽니다(Ctrl+O / Ctrl+Shift+O).\n"
                      "2. ‘① ROI 그리기’로 과립층 외곽을 클릭하고 첫 점, 더블클릭 또는 Enter로 닫습니다. 오른쪽 클릭은 취소.\n"
                      "3. ‘② 연한 기준’으로 연한 조직을 1–3곳 클릭합니다.\n"
                      "4. ‘③ 진한 기준’으로 진한 반점을 1–3곳 클릭합니다.\n"
                      "5. ‘계산’(Ctrl+Enter)으로 중첩, 결과, 품질 관리를 확인합니다.\n"
                      "6. ‘저장 후 다음’으로 저장하고 마지막에 CSV와 HTML을 내보냅니다.\n\n"
                      "[요령]\n- 휠로 확대/축소, 탐색 모드에서 왼쪽 드래그로 이동.\n"
                      "- Esc는 주석 지우기, F는 창에 맞추기.\n- 매개변수 변경 후 다시 계산하세요.\n\n"
                      "[품질 관리]\n- 기준 대비가 낮음: 연한/진한 기준이 너무 가깝습니다.\n"
                      "- 거의 단봉형: 면적비를 분포의 꼬리로 해석하세요.\n"
                      "- 신뢰구간이 넓음: 결과가 불안정하니 기준이나 ROI를 확인하세요."),
        "methods.text": ("[지표 정의]\n\n표준화 염색 밀도  u = (OD − OD_L) / (OD_D − OD_L)\n"
                         "광밀도            OD = −lg(I / I₀), I₀는 연한 기준 중앙값\n\n"
                         "DAF   = 진한 화소 면적 / ROI 면적 × 100%\n"
                         "FDF   = 임계값 초과 국소 성분 면적 / ROI 면적 × 100%\n"
                         "DSI   = ROI 내 저주파 성분의 중앙값\n"
                         "ESL   = mean(max(0, u − τ))\n\n"
                         "[임계값]\n연한 기준 중앙값 L과 진한 기준 중앙값 D의 중점:\n"
                         "τ = (L + D) / 2.\n임계값 위치 0.4, 0.5, 0.6의 민감도 범위도 출력합니다.\n"
                         "국소 성분은 연한 기준 귀무분포의 단측 오류율 α로 정합니다.\n\n"
                         "[국소/미만 분해]\nu_s = Gauss(σ) * u, u_f = u − u_s;\n"
                         "σ 기본값 35 px, 과립세포 세포체 크기 정도.\n\n"
                         "[불확실성]\nROI 화소 bootstrap, 기본 120회, 95% 신뢰구간.\n"
                         "이는 표본오차만 반영하며 염색이나 절편의 불확실성은 포함하지 않습니다."),
    },
}


# ---------------------------------------------------------------------------
# v1.3 追加：GeoJSON 互操作
# ---------------------------------------------------------------------------
_EXTRA = {
    "zh_CN": {
        "menu.file.import_geojson": "导入标注 GeoJSON…",
        "menu.file.export_geojson": "导出标注 GeoJSON…",
        "dlg.geojson_filter": "GeoJSON",
        "dlg.import_geojson": "导入标注",
        "dlg.export_geojson": "导出标注",
        "dlg.no_polygon": "未找到 ROI 多边形",
        "dlg.no_roi_to_export": "当前没有可导出的 ROI",
        "status.geojson_imported": "已导入标注：{p}",
        "status.geojson_exported": "已导出标注：{p}",
    },
    "zh_TW": {
        "menu.file.import_geojson": "匯入標註 GeoJSON…",
        "menu.file.export_geojson": "匯出標註 GeoJSON…",
        "dlg.geojson_filter": "GeoJSON",
        "dlg.import_geojson": "匯入標註",
        "dlg.export_geojson": "匯出標註",
        "dlg.no_polygon": "未找到 ROI 多邊形",
        "dlg.no_roi_to_export": "目前沒有可匯出的 ROI",
        "status.geojson_imported": "已匯入標註：{p}",
        "status.geojson_exported": "已匯出標註：{p}",
    },
    "en": {
        "menu.file.import_geojson": "Import Annotations (GeoJSON)…",
        "menu.file.export_geojson": "Export Annotations (GeoJSON)…",
        "dlg.geojson_filter": "GeoJSON",
        "dlg.import_geojson": "Import annotations",
        "dlg.export_geojson": "Export annotations",
        "dlg.no_polygon": "No ROI polygon found",
        "dlg.no_roi_to_export": "No ROI to export",
        "status.geojson_imported": "Annotations imported: {p}",
        "status.geojson_exported": "Annotations exported: {p}",
    },
    "fr": {
        "menu.file.import_geojson": "Importer des annotations (GeoJSON)…",
        "menu.file.export_geojson": "Exporter les annotations (GeoJSON)…",
        "dlg.geojson_filter": "GeoJSON",
        "dlg.import_geojson": "Importer des annotations",
        "dlg.export_geojson": "Exporter les annotations",
        "dlg.no_polygon": "Aucun polygone ROI trouvé",
        "dlg.no_roi_to_export": "Aucun ROI à exporter",
        "status.geojson_imported": "Annotations importées : {p}",
        "status.geojson_exported": "Annotations exportées : {p}",
    },
    "ru": {
        "menu.file.import_geojson": "Импорт разметки GeoJSON…",
        "menu.file.export_geojson": "Экспорт разметки GeoJSON…",
        "dlg.geojson_filter": "GeoJSON",
        "dlg.import_geojson": "Импорт разметки",
        "dlg.export_geojson": "Экспорт разметки",
        "dlg.no_polygon": "Многоугольник ROI не найден",
        "dlg.no_roi_to_export": "Нет ROI для экспорта",
        "status.geojson_imported": "Разметка импортирована: {p}",
        "status.geojson_exported": "Разметка экспортирована: {p}",
    },
    "ja": {
        "menu.file.import_geojson": "注釈を読み込む（GeoJSON）…",
        "menu.file.export_geojson": "注釈を書き出す（GeoJSON）…",
        "dlg.geojson_filter": "GeoJSON",
        "dlg.import_geojson": "注釈の読み込み",
        "dlg.export_geojson": "注釈の書き出し",
        "dlg.no_polygon": "ROI ポリゴンが見つかりません",
        "dlg.no_roi_to_export": "書き出す ROI がありません",
        "status.geojson_imported": "注釈を読み込みました：{p}",
        "status.geojson_exported": "注釈を書き出しました：{p}",
    },
    "ko": {
        "menu.file.import_geojson": "주석 가져오기(GeoJSON)…",
        "menu.file.export_geojson": "주석 내보내기(GeoJSON)…",
        "dlg.geojson_filter": "GeoJSON",
        "dlg.import_geojson": "주석 가져오기",
        "dlg.export_geojson": "주석 내보내기",
        "dlg.no_polygon": "ROI 다각형을 찾을 수 없습니다",
        "dlg.no_roi_to_export": "내보낼 ROI가 없습니다",
        "status.geojson_imported": "주석을 가져왔습니다: {p}",
        "status.geojson_exported": "주석을 내보냈습니다: {p}",
    },
}
for _lang, _kv in _EXTRA.items():
    T.setdefault(_lang, {}).update(_kv)
