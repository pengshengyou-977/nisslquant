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

        "tab.params": "参数", "tab.output": "输出", "tab.results": "结果", "tab.qc": "质控", "tab.list": "清单",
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
        "status.mode_light": "浅染参考：不需要找最浅的；点层内较浅、均匀的神经毡 1–3 处；右键拖动可平移",
        "status.mode_dark": "深染参考：滚轮放大、右键拖动，圈出最深部分；若深染过多可少标几个点（最少 1 个）",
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
                         "【不确定度】\n对象级 bootstrap：对保留的深染斑块面积有放回重采样，默认 120 次，报告 95% 置信区间（保留斑块少于 30 个时改用像素级重采样）。\n"
                         "该区间只反映斑块构成带来的不确定性，不含染色与切片本身的不确定性。"),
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

        "tab.params": "參數", "tab.output": "輸出", "tab.results": "結果", "tab.qc": "品管", "tab.list": "清單",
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
                         "【不確定度】\n物件級 bootstrap：對保留的濃染斑塊面積有放回重採樣，預設 120 次，報告 95% 信賴區間（保留斑塊少於 30 個時改用像素級重採樣）。\n"
                         "該區間只反映斑塊組成帶來的不確定性，不含染色與切片本身的不確定性。"),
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

        "tab.params": "Parameters", "tab.output": "Output", "tab.results": "Results", "tab.qc": "QC", "tab.list": "List",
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
        "status.mode_light": "Light reference: no need for the palest area; 1-3 moderately pale, uniform neuropil regions; right-drag to pan",
        "status.mode_dark": "Dark reference: zoom and right-drag, enclose the darkest part; if dark area is too large, mark fewer points (min 1)",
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
                         "[Uncertainty]\nObject-level bootstrap: retained dark patches are resampled with replacement, 120 resamples by default, 95% CI (pixel-level resampling is used when fewer than 30 patches are retained).\n"
                         "It reflects the uncertainty from patch composition only, not staining or sectioning uncertainty."),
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

        "tab.params": "Paramètres", "tab.output": "Sortie", "tab.results": "Résultats", "tab.qc": "CQ", "tab.list": "Liste",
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
        "status.mode_light": "Référence claire : 1–3 zones de neuropile les plus pâles et uniformes ; évitez bords, plis et vides",
        "status.mode_dark": "Référence sombre : 1–3 zones les plus sombres et denses ; évitez précipité et marques de lame",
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
                         "[Incertitude]\nBootstrap au niveau des objets : les amas sombres retenus sont rééchantillonnés avec remise, 120 rééchantillonnages par défaut, IC 95 % (rééchantillonnage au niveau des pixels s'il reste moins de 30 amas).\n"
                         "Il reflète l'incertitude liée à la composition des amas, pas celle de la coloration ou de la coupe."),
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

        "tab.params": "Параметры", "tab.output": "Вывод", "tab.results": "Результаты", "tab.qc": "Контроль", "tab.list": "Список",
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
        "status.mode_light": "Светлый эталон: 1–3 самых бледных и однородных участка нейропиля; избегайте краёв, складок и пустот",
        "status.mode_dark": "Тёмный эталон: 1–3 самых тёмных и плотных участка; избегайте осадка и следов ножа",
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
                         "[Неопределённость]\nBootstrap на уровне объектов: площади сохранённых тёмных фрагментов повторно выбираются с возвращением, по умолчанию 120 повторов, 95% ДИ (при числе фрагментов менее 30 — попиксельный bootstrap).\n"
                         "Он отражает только неопределённость состава фрагментов, а не неопределённость окраски или среза."),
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

        "tab.params": "パラメータ", "tab.output": "出力", "tab.results": "結果", "tab.qc": "品質管理", "tab.list": "一覧",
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
        "status.mode_light": "淡染基準：層内で最も淡く均一な神経網を 1–3 か所。辺縁・折れ・空白は避ける",
        "status.mode_dark": "濃染基準：最も濃く細胞が密集する 1–3 か所。色素沈着・刀痕は避ける",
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
                         "【不確実性】\nオブジェクト単位の bootstrap：保持された濃染斑の面積を復元抽出、既定 120 回、95% 信頼区間（保持斑が 30 個未満のときは画素単位の再標本化）。\n"
                         "これは斑の構成による不確実性のみを反映し、染色や切片の不確実性は含みません。"),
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

        "tab.params": "매개변수", "tab.output": "출력", "tab.results": "결과", "tab.qc": "품질 관리", "tab.list": "목록",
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
        "status.mode_light": "연한 기준: 층 내 가장 연하고 균일한 신경망 1–3곳. 가장자리·주름·빈 영역은 피하세요",
        "status.mode_dark": "진한 기준: 가장 진하고 세포가 밀집한 1–3곳. 염료 침전·칼자국은 피하세요",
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
                         "[불확실성]\n객체 단위 bootstrap: 유지된 진한 반점의 면적을 복원추출, 기본 120회, 95% 신뢰구간(유지된 반점이 30개 미만이면 화소 단위 재표본).\n"
                         "이는 반점 구성에 따른 불확실성만 반영하며 염색이나 절편의 불확실성은 포함하지 않습니다."),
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


# ---------------------------------------------------------------------------
# v1.5 追加：建议 ROI
# ---------------------------------------------------------------------------
_EXTRA_AUTOROI = {
    "zh_CN": {"tb.suggest": "建议 ROI", "status.suggest_done": "已生成建议 ROI：面积 {a} mm²，最大带宽约 {w} px；可拖动顶点修改", "dlg.suggest_title": "建议 ROI", "dlg.suggest_fail": "未能生成建议 ROI，请手工勾画", "dlg.suggest_check": "建议 ROI 的形态不太合理（面积/实心度/贴边），请拖动顶点或手工重画后再计算"},
    "zh_TW": {"tb.suggest": "建議 ROI", "status.suggest_done": "已產生建議 ROI：面積 {a} mm²，最大頻寬約 {w} px；可拖動頂點修改", "dlg.suggest_title": "建議 ROI", "dlg.suggest_fail": "未能產生建議 ROI，請手動描繪", "dlg.suggest_check": "建議 ROI 的形態不太合理（面積/實心度/貼邊），請拖動頂點或手動重畫後再計算"},
    "en": {"tb.suggest": "Suggest ROI", "status.suggest_done": "Suggested ROI: {a} mm², max width ~{w} px; drag vertices to edit", "dlg.suggest_title": "Suggest ROI", "dlg.suggest_fail": "Could not generate a suggestion; please draw manually", "dlg.suggest_check": "The suggested ROI looks implausible (area/solidity/border); edit or redraw before computing"},
    "fr": {"tb.suggest": "Suggérer ROI", "status.suggest_done": "ROI suggéré : {a} mm², largeur max ~{w} px ; déplacez les sommets pour ajuster", "dlg.suggest_title": "Suggérer ROI", "dlg.suggest_fail": "Impossible de générer une suggestion ; tracez manuellement", "dlg.suggest_check": "Le ROI suggéré semble peu plausible (aire/solidité/bord) ; ajustez ou redessinez avant de calculer"},
    "ru": {"tb.suggest": "Предложить ROI", "status.suggest_done": "Предложен ROI: {a} мм², макс. ширина ~{w} px; вершины можно перетаскивать", "dlg.suggest_title": "Предложить ROI", "dlg.suggest_fail": "Не удалось построить ROI; обведите вручную", "dlg.suggest_check": "Предложенный ROI выглядит сомнительно (площадь/выпуклость/край); исправьте или перерисуйте"},
    "ja": {"tb.suggest": "ROI を提案", "status.suggest_done": "推奨 ROI：面積 {a} mm²、最大幅 約 {w} px。頂点をドラッグして調整できます", "dlg.suggest_title": "ROI の提案", "dlg.suggest_fail": "提案を生成できませんでした。手動で描いてください", "dlg.suggest_check": "提案 ROI の形状が不自然です（面積/充填度/辺）。頂点を調整するか描き直してください"},
    "ko": {"tb.suggest": "ROI 제안", "status.suggest_done": "제안 ROI: {a} mm², 최대 폭 ~{w} px; 꼭짓점을 드래그해 수정하세요", "dlg.suggest_title": "ROI 제안", "dlg.suggest_fail": "제안을 생성하지 못했습니다. 직접 그려 주세요", "dlg.suggest_check": "제안 ROI 형태가 부적절합니다(면적/충실도/가장자리). 수정하거나 다시 그린 뒤 계산하세요"},
}
for _lang, _kv in _EXTRA_AUTOROI.items():
    T.setdefault(_lang, {}).update(_kv)


# ---------------------------------------------------------------------------
# v1.5.1 追加：建议 ROI 下拉菜单
# ---------------------------------------------------------------------------
_EXTRA_SUGGEST_MENU = {
    "zh_CN": {"tb.suggest": "建议 ROI ▾", "tb.suggest_run": "生成建议 ROI", "tb.suggest_undo": "撤销建议", "status.suggest_undone": "已撤销建议，恢复原 ROI", "status.suggest_none": "没有可撤销的建议"},
    "zh_TW": {"tb.suggest": "建議 ROI ▾", "tb.suggest_run": "產生建議 ROI", "tb.suggest_undo": "復原建議", "status.suggest_undone": "已復原建議，恢復原 ROI", "status.suggest_none": "沒有可復原的建議"},
    "en": {"tb.suggest": "Suggest ROI ▾", "tb.suggest_run": "Generate suggested ROI", "tb.suggest_undo": "Undo suggestion", "status.suggest_undone": "Suggestion undone; previous ROI restored", "status.suggest_none": "No suggestion to undo"},
    "fr": {"tb.suggest": "Suggérer ROI ▾", "tb.suggest_run": "Générer un ROI suggéré", "tb.suggest_undo": "Annuler la suggestion", "status.suggest_undone": "Suggestion annulée ; ROI précédent restauré", "status.suggest_none": "Aucune suggestion à annuler"},
    "ru": {"tb.suggest": "Предложить ROI ▾", "tb.suggest_run": "Построить предложенный ROI", "tb.suggest_undo": "Отменить предложение", "status.suggest_undone": "Предложение отменено; прежний ROI восстановлен", "status.suggest_none": "Нет предложения для отмены"},
    "ja": {"tb.suggest": "ROI を提案 ▾", "tb.suggest_run": "推奨 ROI を生成", "tb.suggest_undo": "提案を元に戻す", "status.suggest_undone": "提案を取り消し、元の ROI に戻しました", "status.suggest_none": "取り消す提案がありません"},
    "ko": {"tb.suggest": "ROI 제안 ▾", "tb.suggest_run": "제안 ROI 생성", "tb.suggest_undo": "제안 취소", "status.suggest_undone": "제안을 취소하고 이전 ROI로 복구했습니다", "status.suggest_none": "취소할 제안이 없습니다"},
}
for _lang, _kv in _EXTRA_SUGGEST_MENU.items():
    T.setdefault(_lang, {}).update(_kv)


# ---------------------------------------------------------------------------
# v1.6 追加：流程指引与逐张保存
# ---------------------------------------------------------------------------
_EXTRA_GUIDE = {
    "zh_CN": {"guide.open": "① 打开图像或文件夹", "guide.roi": "② 勾画 ROI，或点「建议 ROI」", "guide.light": "③ 点浅染参考 1–3 处", "guide.dark": "④ 点深染参考 1–3 处", "guide.compute": "⑤ 点「计算」", "guide.save": "⑥ 点「保存并下一张」",
              "dlg.need_light": "还差浅染参考点：已切换到「浅染参考」模式，请在浅色组织上点 1–3 处。", "dlg.need_dark": "还差深染参考点：已切换到「深染参考」模式，请在深色斑块上点 1–3 处。", "dlg.guide_title": "还差一步",
              "dlg.output_dir": "选择逐张保存目录", "dlg.save_failed": "保存失败：{e}", "status.saved_to": "已保存到：{p}", "status.output_cancelled": "未选择输出目录，本次未保存", "status.last_image": "已是最后一张", "status.first_image": "已是第一张",
              "menu.file.output_dir": "设置输出目录…", "param.output_dir": "输出目录", "param.browse": "浏览…", "param.save_overlay": "保存叠加图", "param.save_masks": "保存掩膜", "param.save_annot": "保存标注与参数 JSON"},
    "zh_TW": {"guide.open": "① 開啟影像或資料夾", "guide.roi": "② 描繪 ROI，或點「建議 ROI」", "guide.light": "③ 點淡染參考 1–3 處", "guide.dark": "④ 點濃染參考 1–3 處", "guide.compute": "⑤ 點「計算」", "guide.save": "⑥ 點「儲存並下一張」",
              "dlg.need_light": "還差淡染參考點：已切換到「淡染參考」模式，請在淡色組織上點 1–3 處。", "dlg.need_dark": "還差濃染參考點：已切換到「濃染參考」模式，請在深色斑塊上點 1–3 處。", "dlg.guide_title": "還差一步",
              "dlg.output_dir": "選擇逐張儲存資料夾", "dlg.save_failed": "儲存失敗：{e}", "status.saved_to": "已儲存到：{p}", "status.output_cancelled": "未選擇輸出資料夾，本次未儲存", "status.last_image": "已是最後一張", "status.first_image": "已是第一張",
              "menu.file.output_dir": "設定輸出資料夾…", "param.output_dir": "輸出資料夾", "param.browse": "瀏覽…", "param.save_overlay": "儲存疊加圖", "param.save_masks": "儲存遮罩", "param.save_annot": "儲存標註與參數 JSON"},
    "en": {"guide.open": "① Open an image or folder", "guide.roi": "② Draw the ROI, or click Suggest ROI", "guide.light": "③ Mark 1–3 light references", "guide.dark": "④ Mark 1–3 dark references", "guide.compute": "⑤ Click Compute", "guide.save": "⑥ Click Save & Next",
           "dlg.need_light": "Light reference missing: switched to Light Reference mode; click 1–3 pale areas.", "dlg.need_dark": "Dark reference missing: switched to Dark Reference mode; click 1–3 dark plaques.", "dlg.guide_title": "One more step",
           "dlg.output_dir": "Choose the per-image output folder", "dlg.save_failed": "Save failed: {e}", "status.saved_to": "Saved to: {p}", "status.output_cancelled": "No output folder selected; nothing saved", "status.last_image": "Already at the last image", "status.first_image": "Already at the first image",
           "menu.file.output_dir": "Set Output Folder…", "param.output_dir": "Output folder", "param.browse": "Browse…", "param.save_overlay": "Save overlays", "param.save_masks": "Save masks", "param.save_annot": "Save annotation & params JSON"},
    "fr": {"guide.open": "① Ouvrez une image ou un dossier", "guide.roi": "② Tracez la ROI, ou cliquez Suggérer ROI", "guide.light": "③ Marquez 1–3 références claires", "guide.dark": "④ Marquez 1–3 références sombres", "guide.compute": "⑤ Cliquez Calculer", "guide.save": "⑥ Cliquez Enregistrer et suivant",
           "dlg.need_light": "Référence claire manquante : mode Référence claire activé ; cliquez 1–3 zones pâles.", "dlg.need_dark": "Référence sombre manquante : mode Référence sombre activé ; cliquez 1–3 plaques sombres.", "dlg.guide_title": "Encore une étape",
           "dlg.output_dir": "Choisir le dossier de sortie", "dlg.save_failed": "Échec de l'enregistrement : {e}", "status.saved_to": "Enregistré dans : {p}", "status.output_cancelled": "Aucun dossier sélectionné ; rien n'a été enregistré", "status.last_image": "Déjà à la dernière image", "status.first_image": "Déjà à la première image",
           "menu.file.output_dir": "Définir le dossier de sortie…", "param.output_dir": "Dossier de sortie", "param.browse": "Parcourir…", "param.save_overlay": "Enregistrer les superpositions", "param.save_masks": "Enregistrer les masques", "param.save_annot": "Enregistrer l'annotation et les paramètres JSON"},
    "ru": {"guide.open": "① Откройте изображение или папку", "guide.roi": "② Обведите ROI или нажмите «Предложить ROI»", "guide.light": "③ Отметьте 1–3 светлых эталона", "guide.dark": "④ Отметьте 1–3 тёмных эталона", "guide.compute": "⑤ Нажмите «Рассчитать»", "guide.save": "⑥ Нажмите «Сохранить и далее»",
           "dlg.need_light": "Не хватает светлого эталона: включён режим «Светлый эталон»; отметьте 1–3 бледных участка.", "dlg.need_dark": "Не хватает тёмного эталона: включён режим «Тёмный эталон»; отметьте 1–3 тёмные бляшки.", "dlg.guide_title": "Ещё один шаг",
           "dlg.output_dir": "Выберите папку для сохранения", "dlg.save_failed": "Ошибка сохранения: {e}", "status.saved_to": "Сохранено в: {p}", "status.output_cancelled": "Папка не выбрана; сохранение отменено", "status.last_image": "Это последнее изображение", "status.first_image": "Это первое изображение",
           "menu.file.output_dir": "Задать папку вывода…", "param.output_dir": "Папка вывода", "param.browse": "Обзор…", "param.save_overlay": "Сохранять наложения", "param.save_masks": "Сохранять маски", "param.save_annot": "Сохранять разметку и параметры JSON"},
    "ja": {"guide.open": "① 画像またはフォルダーを開く", "guide.roi": "② ROI を描く、または「ROI を提案」", "guide.light": "③ 淡染基準を 1–3 か所", "guide.dark": "④ 濃染基準を 1–3 か所", "guide.compute": "⑤ 「計算」を押す", "guide.save": "⑥ 「保存して次へ」を押す",
           "dlg.need_light": "淡染基準が未設定です。「淡染基準」モードに切り替えました。淡い組織を 1–3 か所クリックしてください。", "dlg.need_dark": "濃染基準が未設定です。「濃染基準」モードに切り替えました。濃い斑塊を 1–3 か所クリックしてください。", "dlg.guide_title": "あと 1 ステップ",
           "dlg.output_dir": "保存先フォルダーを選択", "dlg.save_failed": "保存に失敗しました：{e}", "status.saved_to": "保存先：{p}", "status.output_cancelled": "保存先が未選択のため保存しませんでした", "status.last_image": "最後の画像です", "status.first_image": "最初の画像です",
           "menu.file.output_dir": "出力フォルダーを設定…", "param.output_dir": "出力フォルダー", "param.browse": "参照…", "param.save_overlay": "重ね合わせ画像を保存", "param.save_masks": "マスクを保存", "param.save_annot": "注釈とパラメータ JSON を保存"},
    "ko": {"guide.open": "① 이미지 또는 폴더 열기", "guide.roi": "② ROI 그리기 또는 'ROI 제안'", "guide.light": "③ 연한 기준 1–3곳", "guide.dark": "④ 진한 기준 1–3곳", "guide.compute": "⑤ '계산' 클릭", "guide.save": "⑥ '저장 후 다음' 클릭",
           "dlg.need_light": "연한 기준이 없습니다. '연한 기준' 모드로 전환했습니다. 연한 조직을 1–3곳 클릭하세요.", "dlg.need_dark": "진한 기준이 없습니다. '진한 기준' 모드로 전환했습니다. 진한 반점을 1–3곳 클릭하세요.", "dlg.guide_title": "한 단계 남았습니다",
           "dlg.output_dir": "저장 폴더 선택", "dlg.save_failed": "저장 실패: {e}", "status.saved_to": "저장 위치: {p}", "status.output_cancelled": "출력 폴더를 선택하지 않아 저장하지 않았습니다", "status.last_image": "마지막 이미지입니다", "status.first_image": "첫 이미지입니다",
           "menu.file.output_dir": "출력 폴더 설정…", "param.output_dir": "출력 폴더", "param.browse": "찾아보기…", "param.save_overlay": "오버레이 저장", "param.save_masks": "마스크 저장", "param.save_annot": "주석 및 매개변수 JSON 저장"},
}
for _lang, _kv in _EXTRA_GUIDE.items():
    T.setdefault(_lang, {}).update(_kv)


# ---------------------------------------------------------------------------
# v1.7 追加：返回修改、参考点指引、阈值位置
# ---------------------------------------------------------------------------
_EXTRA_EDIT = {
    "zh_CN": {
        "menu.help.refs": "参考点怎么选", "tb.back_edit": "返回修改",
        "param.threshold": "阈值位置（0=浅，1=深）",
        "param.threshold_note": "0.5=两参考中点；调小更宽松（深染更多），调大更严格（深染更少）。报告时请注明。",
        "status.no_result": "当前没有计算结果", "status.back_edit": "已返回编辑：可调整参考点或阈值后重新计算",
        "dlg.ref_help_title": "参考点怎么选",
        "res.hint": "若仍有深染漏标：确认深染参考选在最深处；可增加 1–2 个深染参考点，或适当减小阈值位置（更宽松）后重算。",
        "ref_help.text": """【浅染参考怎么点】
选层内染色最浅、结构最均匀的神经毡；避开白质边缘、切片折叠、刀痕、空白与染料沉淀。在颗粒层的上、中、下不同位置点 1–3 处，不要都挤在一处。

【深染参考怎么点】
选颜色最深、颗粒细胞最密集的区域；避开染料沉淀、折叠重叠、刀痕等“假深染”。同样在层的不同位置点 1–3 处。

【点错了怎么办】
右键单击：撤销当前模式下最后一个点。
「返回修改」：计算后可回到编辑状态，调整参考点或阈值再算。
参考点改动后必须重新点「计算」。

【仍有深染没被标记】
先确认深染参考点是否选在真正最深、最密集处；可增加 1–2 个深染参考点；或在「参数」页把「阈值位置」从 0.5 略微调小（更宽松），再重算。调参后请在报告中注明阈值位置。""",
    },
    "zh_TW": {
        "menu.help.refs": "參考點怎麼選", "tb.back_edit": "返回修改",
        "param.threshold": "閾值位置（0=淡，1=深）",
        "param.threshold_note": "0.5=兩參考中點；調小較寬鬆（濃染更多），調大較嚴格（濃染更少）。報告時請註明。",
        "status.no_result": "目前沒有計算結果", "status.back_edit": "已返回編輯：可調整參考點或閾值後重新計算",
        "dlg.ref_help_title": "參考點怎麼選",
        "res.hint": "若仍有濃染漏標：確認濃染參考選在最深處；可增加 1–2 個濃染參考點，或適當減小閾值位置（更寬鬆）後重算。",
        "ref_help.text": """【淡染參考怎麼點】
選層內染色最淡、結構最均勻的神經氈；避開白質邊緣、切片摺疊、刀痕、空白與染料沉澱。在顆粒層的上、中、下不同位置點 1–3 處。

【濃染參考怎麼點】
選顏色最深、顆粒細胞最密集的區域；避開染料沉澱、摺疊重疊、刀痕等「假濃染」。同樣在層的不同位置點 1–3 處。

【點錯了怎麼辦】
右鍵單擊：復原目前模式下最後一個點。
「返回修改」：計算後可回到編輯狀態，調整參考點或閾值再算。
參考點變更後必須重新點「計算」。

【仍有濃染沒被標記】
先確認濃染參考點是否選在真正最深、最密集處；可增加 1–2 個濃染參考點；或在「參數」頁把「閾值位置」從 0.5 略微調小（更寬鬆），再重算。調參後請在報告中註明閾值位置。""",
    },
    "en": {
        "menu.help.refs": "Choosing Reference Points", "tb.back_edit": "Back to Edit",
        "param.threshold": "Threshold position (0=light, 1=dark)",
        "param.threshold_note": "0.5 = midpoint; smaller is more permissive (more dark area), larger is stricter (less dark area). Report the value.",
        "status.no_result": "No computed result", "status.back_edit": "Back to editing: adjust references or threshold, then recompute",
        "dlg.ref_help_title": "Choosing Reference Points",
        "res.hint": "If some dark areas are still missed: make sure the dark reference is at the darkest valid region; add 1-2 dark references, or slightly decrease the threshold position (more permissive) and recompute.",
        "ref_help.text": """[Light reference]
Pick the palest, most uniform neuropil inside the layer. Avoid white-matter edges, folds, knife marks, blank areas and dye precipitate. Mark 1-3 points at different positions (upper/middle/lower part of the layer).

[Dark reference]
Pick the darkest, most cell-dense region. Avoid dye precipitate, folded overlaps and knife marks that mimic dark staining. Mark 1-3 points at different positions.

[Fixing mistakes]
Right-click: remove the last point in the current mode.
Back to Edit: after computing, return to editing and adjust references or threshold.
Always recompute after changing references.

[Still missing dark areas]
Check that the dark reference sits at the truly darkest region; add 1-2 dark references; or slightly decrease the threshold position in Parameters, then recompute. Report the threshold position.""",
    },
    "fr": {
        "menu.help.refs": "Choisir les références", "tb.back_edit": "Retour à l'édition",
        "param.threshold": "Position du seuil (0=clair, 1=sombre)",
        "param.threshold_note": "0,5 = milieu ; plus petit = plus permissif (plus d'aire sombre), plus grand = plus strict (moins d'aire sombre). À indiquer dans le rapport.",
        "status.no_result": "Aucun résultat calculé", "status.back_edit": "Retour à l'édition : ajustez les références ou le seuil puis recalculez",
        "dlg.ref_help_title": "Choisir les points de référence",
        "res.hint": "Si des zones sombres restent non marquées : vérifiez que la référence sombre est au point le plus sombre ; ajoutez 1-2 références sombres ou diminuez légèrement la position du seuil (plus permissif) puis recalculez.",
        "ref_help.text": """[Référence claire]
Choisissez le neuropile le plus pâle et le plus uniforme de la couche. Évitez les bords de substance blanche, les plis, les marques de lame, les zones vides et le précipité de colorant. Marquez 1-3 points répartis dans la couche.

[Référence sombre]
Choisissez la zone la plus sombre et la plus dense en cellules. Évitez le précipité, les chevauchements de plis et les marques de lame. Marquez 1-3 points répartis.

[Corriger]
Clic droit : supprime le dernier point du mode courant.
Retour à l'édition : après le calcul, revenez modifier les références ou le seuil.
Recalculez toujours après modification.

[Zones sombres manquantes]
Vérifiez que la référence sombre est au point le plus sombre ; ajoutez 1-2 références sombres ; ou diminuez légèrement la position du seuil, puis recalculez. Indiquez la valeur du seuil.""",
    },
    "ru": {
        "menu.help.refs": "Как выбирать эталоны", "tb.back_edit": "Вернуться к правке",
        "param.threshold": "Положение порога (0=светлый, 1=тёмный)",
        "param.threshold_note": "0,5 = середина; меньше — мягче (больше тёмной площади), больше — строже (меньше тёмной площади). Укажите значение в отчёте.",
        "status.no_result": "Нет результата расчёта", "status.back_edit": "Возврат к правке: измените эталоны или порог и пересчитайте",
        "dlg.ref_help_title": "Как выбирать эталоны",
        "res.hint": "Если часть тёмных участков не отмечена: проверьте, что тёмный эталон стоит в самом тёмном месте; добавьте 1-2 тёмных эталона или немного уменьшите положение порога (мягче) и пересчитайте.",
        "ref_help.text": """[Светлый эталон]
Выберите самый бледный и однородный нейропиль внутри слоя. Избегайте краёв белого вещества, складок, следов ножа, пустот и осадка красителя. Отметьте 1-3 точки в разных частях слоя.

[Тёмный эталон]
Выберите самое тёмное и плотное по клеткам место. Избегайте осадка красителя, наложений складок и следов ножа. Отметьте 1-3 точки в разных частях.

[Если ошиблись]
Правая кнопка — удалить последнюю точку в текущем режиме.
«Вернуться к правке» — после расчёта вернуться и изменить эталоны или порог.
После изменения эталонов обязательно пересчитайте.

[Тёмные участки не отмечены]
Проверьте, что тёмный эталон стоит в самом тёмном месте; добавьте 1-2 тёмных эталона; или немного уменьшите положение порога и пересчитайте. Укажите положение порога в отчёте.""",
    },
    "ja": {
        "menu.help.refs": "基準点の選び方", "tb.back_edit": "編集に戻る",
        "param.threshold": "閾値位置（0=淡、1=濃）",
        "param.threshold_note": "0.5=中点。小さくすると寛容（濃染が増える）、大きくすると厳格（濃染が減る）。報告時に明記してください。",
        "status.no_result": "計算結果がありません", "status.back_edit": "編集に戻りました。基準点や閾値を調整して再計算してください",
        "dlg.ref_help_title": "基準点の選び方",
        "res.hint": "濃染の未検出が残る場合：濃染基準が最も濃い場所にあるか確認し、濃染基準を 1-2 か所追加するか、閾値位置を少し小さくして（寛容）再計算してください。",
        "ref_help.text": """【淡染基準】
層内で最も淡く均一な神経網を選びます。白質の辺縁、切片の折れ、刀痕、空白、色素沈着は避けます。層の上・中・下の異なる位置に 1-3 か所。

【濃染基準】
最も濃く、顆粒細胞が密集する領域を選びます。色素沈着、折れ重なり、刀痕などの「偽の濃染」は避けます。同様に異なる位置に 1-3 か所。

【間違えたとき】
右クリック：現在のモードの最後の点を取り消します。
「編集に戻る」：計算後に編集へ戻り、基準点や閾値を調整できます。
基準点を変えたら必ず再計算してください。

【濃染が未検出のとき】
濃染基準が本当に最も濃い場所にあるか確認し、濃染基準を 1-2 か所追加するか、パラメータの「閾値位置」を少し小さくして再計算します。閾値位置は報告に明記してください。""",
    },
    "ko": {
        "menu.help.refs": "기준점 선택 방법", "tb.back_edit": "편집으로 돌아가기",
        "param.threshold": "임계값 위치(0=연함, 1=진함)",
        "param.threshold_note": "0.5=중점; 작으면 관대(진한 영역 증가), 크면 엄격(진한 영역 감소). 보고서에 값을 명시하세요.",
        "status.no_result": "계산 결과가 없습니다", "status.back_edit": "편집으로 돌아왔습니다. 기준점이나 임계값을 조정한 뒤 다시 계산하세요",
        "dlg.ref_help_title": "기준점 선택 방법",
        "res.hint": "진한 영역이 일부 누락되면: 진한 기준이 가장 진한 곳에 있는지 확인하고, 진한 기준을 1-2곳 추가하거나 임계값 위치를 조금 낮춰(관대) 다시 계산하세요.",
        "ref_help.text": """[연한 기준]
층 내에서 가장 연하고 균일한 신경망을 선택합니다. 백질 가장자리, 절편 주름, 칼자국, 빈 영역, 염료 침전은 피합니다. 층의 위·중간·아래에 1-3곳 표시합니다.

[진한 기준]
가장 진하고 과립세포가 밀집한 영역을 선택합니다. 염료 침전, 겹친 주름, 칼자국 같은 '가짜 진함'은 피합니다. 마찬가지로 여러 위치에 1-3곳 표시합니다.

[잘못 찍었을 때]
오른쪽 클릭: 현재 모드의 마지막 점을 취소합니다.
'편집으로 돌아가기': 계산 후 편집 상태로 돌아가 기준점이나 임계값을 조정합니다.
기준점을 바꾸면 반드시 다시 계산하세요.

[진한 영역이 누락될 때]
진한 기준이 정말 가장 진한 곳에 있는지 확인하고, 진한 기준을 1-2곳 추가하거나 매개변수의 '임계값 위치'를 조금 낮춰 다시 계산하세요. 임계값 위치를 보고서에 명시하세요.""",
    },
}
for _lang, _kv in _EXTRA_EDIT.items():
    T.setdefault(_lang, {}).update(_kv)


# ---------------------------------------------------------------------------
# v1.8 追加：伪影说明与自动剔除开关
# ---------------------------------------------------------------------------
_EXTRA_ARTIFACT = {
    "zh_CN": {
        "menu.help.artifacts": "候选斑块怎么剔除", "param.auto_reject": "自动剔除不合规候选（推荐）",
        "param.auto_reject_note": "默认开：剔除 <12 µm² 的碎屑、贴 ROI 边缘的大斑块、过饱和沉淀、狭长刀痕。",
        "param.show_reject": "显示被剔除的斑块（黄色）", "param.artifact_help": "候选怎么剔除？",
        "dlg.artifact_title": "候选斑块怎么剔除",
        "res.artifact_line": "被剔除候选：{p}%（{n} 个斑块）", "res.reject_state": "自动剔除",
        "res.reject_on": "开", "res.reject_off": "关（保留全部候选）",
        "res.reject_note": "黄色为被剔除的候选：勾选「显示被剔除的斑块」可查看；若像真实细胞，可关闭自动剔除或调低最小面积。",
        "artifact_help.text": """【软件把什么剔除】
过去把这类斑块统称“伪影”；其中可能包含小尼氏体或细胞核，也可能是碎屑、沉淀或刀痕。软件只按规则筛选，不判断生物学身份。
候选深染斑块（阈值 τ 以下的连通域）按四条规则筛选：

1. 面积 < 12 µm²（约 48 像素）
   小于一个完整颗粒细胞胞体。多为碎屑、染料颗粒、切片碎片或噪声。
   单个细胞核若没有胞质，也不构成完整的深染神经元，默认剔除。
   若你的目标包含细胞核计数，请关闭自动剔除或把最小面积调低到 6–8 µm²。

2. 贴 ROI 边界 > 60% 且面积 > 200 µm²
   多为切片折叠、刀痕、组织边缘的挤压带。注意“边界”指 ROI 边界，不是图像边缘。

3. 过饱和（R ≤ 2 的像素 > 50%）
   多为染料沉淀、过染或曝光过度。

4. 长宽比 > 8 且实心度 < 0.5
   多为刀痕、裂隙、毛发、细长条纹。

【为什么默认自动剔除】
这些结构不是神经元，计入会虚增深染面积；剔除后更接近“层内深染神经组织”的量。

【什么时候关闭】
- 目标包含小细胞核或散在暗细胞计数；
- 切片薄，深染细胞被切成小碎片；
- 想看“未剔除”的原始上限，用于敏感性分析。
关闭后伪影记为 0%，结果通常偏高，报告中要注明。

【怎么核对】
结果页给出被剔除比例与斑块数；勾选「显示被剔除的斑块」，黄色即被剔除部分。
若黄色像真实深染细胞，关闭自动剔除或调低最小面积后重算。""",
    },
    "zh_TW": {
        "menu.help.artifacts": "偽影怎麼判定", "param.auto_reject": "自動剔除偽影（建議）",
        "param.auto_reject_note": "預設開：剔除 <12 µm² 的碎屑、貼 ROI 邊緣的大斑塊、過飽和沉澱、狹長刀痕。",
        "param.show_reject": "顯示被剔除的斑塊（黃色）", "param.artifact_help": "偽影怎麼判定？",
        "dlg.artifact_title": "偽影怎麼判定",
        "res.artifact_line": "偽影：{p}%（{n} 個斑塊）", "res.reject_state": "自動剔除",
        "res.reject_on": "開", "res.reject_off": "關（保留全部候選）",
        "res.reject_note": "黃色為被剔除部分：勾選「顯示被剔除的斑塊」可查看；若像真實細胞，可關閉自動剔除或調低最小面積。",
        "artifact_help.text": """【軟體把什麼判為偽影】
候選深染斑塊（閾值 τ 以下的連通域）按四條規則篩選：

1. 面積 < 12 µm²（約 48 像素）
   小於一個完整顆粒細胞胞體。多為碎屑、染料顆粒、切片碎片或雜訊。
   單一細胞核若沒有胞質，也不構成完整的深染神經元，預設剔除。
   若目標包含細胞核計數，請關閉自動剔除或把最小面積調低到 6–8 µm²。

2. 貼 ROI 邊界 > 60% 且面積 > 200 µm²
   多為切片摺疊、刀痕、組織邊緣的擠壓帶。注意「邊界」指 ROI 邊界，不是影像邊緣。

3. 過飽和（R ≤ 2 的像素 > 50%）
   多為染料沉澱、過染或曝光過度。

4. 長寬比 > 8 且實心度 < 0.5
   多為刀痕、裂隙、毛髮、細長條紋。

【為什麼預設自動剔除】
這些結構不是神經元，計入會虛增深染面積；剔除後更接近「層內深染神經組織」的量。

【什麼時候關閉】
- 目標包含小細胞核或散在暗細胞計數；
- 切片薄，深染細胞被切成小碎片；
- 想看「未剔除」的原始上限，用於敏感性分析。
關閉後偽影記為 0%，結果通常偏高，報告中要註明。

【怎麼核對】
結果頁給出被剔除比例與斑塊數；勾選「顯示被剔除的斑塊」，黃色即被剔除部分。
若黃色像真實深染細胞，關閉自動剔除或調低最小面積後重算。""",
    },
    "en": {
        "menu.help.artifacts": "How Candidates Are Rejected", "param.auto_reject": "Auto-reject non-conforming candidates (recommended)",
        "param.auto_reject_note": "On by default: removes specks <12 µm², large border-touching plaques, saturated precipitate and elongated knife marks.",
        "param.show_reject": "Show rejected plaques (yellow)", "param.artifact_help": "How are candidates rejected?",
        "dlg.artifact_title": "How Candidates Are Rejected",
        "res.artifact_line": "Rejected candidates: {p}% ({n} plaques)", "res.reject_state": "Auto-reject",
        "res.reject_on": "on", "res.reject_off": "off (all candidates kept)",
        "res.reject_note": "Yellow shows rejected parts: tick 'Show rejected plaques'. If they look like real cells, turn off auto-reject or lower the minimum area.",
        "artifact_help.text": """[What the software rejects]
Candidate dark plaques (connected components below tau) pass four rules:

1. Area < 12 µm² (~48 px)
   Smaller than a complete granule cell soma. Usually debris, dye particles, section fragments or noise.
   A bare nucleus without cytoplasm is not a complete dark neuron and is rejected by default.
   If you need nuclear counts, turn off auto-reject or lower the minimum area to 6-8 µm².

2. Border fraction > 60% and area > 200 µm²
   Usually folds, knife marks or compressed tissue at the ROI edge. 'Border' means the ROI boundary, not the image edge.

3. Saturated (R <= 2 in > 50% of pixels)
   Usually dye precipitate, overstaining or overexposure.

4. Aspect ratio > 8 and solidity < 0.5
   Usually knife marks, cracks, hairs or thin streaks.

[Why auto-reject by default]
These structures are not neurons; including them inflates the dark area. Rejection brings the value closer to 'dark neural tissue within the layer'.

[When to turn it off]
- Your target includes small nuclei or scattered dark cells;
- Sections are thin and dark cells are cut into small fragments;
- You want the un-rejected upper bound for sensitivity analysis.
With rejection off, artifacts are reported as 0% and values are usually higher; state this in the report.

[How to check]
The results panel reports the rejected fraction and plaque count. Tick 'Show rejected plaques'; yellow marks what was removed.
If yellow looks like real dark cells, turn off auto-reject or lower the minimum area and recompute.""",
    },
    "fr": {
        "menu.help.artifacts": "Comment les candidats sont rejetés", "param.auto_reject": "Rejeter les candidats non conformes (recommandé)",
        "param.auto_reject_note": "Activé par défaut : supprime les débris <12 µm², les gros blocs au bord du ROI, le précipité saturé et les marques de lame allongées.",
        "param.show_reject": "Afficher les blocs rejetés (jaune)", "param.artifact_help": "Comment les candidats sont-ils rejetés ?",
        "dlg.artifact_title": "Comment les candidats sont rejetés",
        "res.artifact_line": "Candidats rejetés : {p}% ({n} blocs)", "res.reject_state": "Rejet automatique",
        "res.reject_on": "activé", "res.reject_off": "désactivé (tous les candidats conservés)",
        "res.reject_note": "Le jaune montre les parties rejetées : cochez « Afficher les blocs rejetés ». Si elles ressemblent à de vraies cellules, désactivez le rejet ou réduisez l'aire minimale.",
        "artifact_help.text": """[Ce que le logiciel rejette]
Les blocs sombres candidats (composantes connexes sous tau) passent quatre règles :

1. Aire < 12 µm² (~48 px)
   Plus petit qu'un soma de cellule granulaire complet. Généralement débris, particules de colorant, fragments ou bruit.
   Un noyau isolé sans cytoplasme n'est pas un neurone sombre complet et est rejeté par défaut.
   Pour compter les noyaux, désactivez le rejet ou abaissez l'aire minimale à 6-8 µm².

2. Bord du ROI > 60 % et aire > 200 µm²
   Généralement plis, marques de lame ou tissu comprimé au bord du ROI (pas le bord de l'image).

3. Saturation (R <= 2 sur > 50 % des pixels)
   Généralement précipité de colorant, surcoloration ou surexposition.

4. Élongation > 8 et solidité < 0,5
   Généralement marques de lame, fissures, poils ou stries fines.

[Pourquoi rejeter par défaut]
Ces structures ne sont pas des neurones ; les inclure gonfle l'aire sombre.

[Quand désactiver]
- Cible incluant noyaux ou cellules sombres dispersées ;
- Coupes fines avec cellules fragmentées ;
- Besoin de la borne supérieure non filtrée pour une analyse de sensibilité.
Sans rejet, les artefacts valent 0 % et les valeurs sont plus élevées ; à indiquer dans le rapport.

[Vérification]
Le panneau de résultats donne la fraction et le nombre de blocs rejetés. Cochez « Afficher les blocs rejetés » ; le jaune montre ce qui a été retiré.""",
    },
    "ru": {
        "menu.help.artifacts": "Как отсеиваются кандидаты", "param.auto_reject": "Автоотсев несоответствующих кандидатов (рекомендуется)",
        "param.auto_reject_note": "Включено: удаляются частицы <12 µm², крупные приграничные бляшки, насыщенный осадок и вытянутые следы ножа.",
        "param.show_reject": "Показывать отсеянные бляшки (жёлтым)", "param.artifact_help": "Как отсеиваются кандидаты?",
        "dlg.artifact_title": "Как отсеиваются кандидаты",
        "res.artifact_line": "Отсеянные кандидаты: {p}% ({n} бляшек)", "res.reject_state": "Автоотсев",
        "res.reject_on": "вкл.", "res.reject_off": "выкл. (все кандидаты сохранены)",
        "res.reject_note": "Жёлтым показаны отсеянные части: включите «Показывать отсеянные бляшки». Если они похожи на реальные клетки, отключите автоотсев или уменьшите минимальную площадь.",
        "artifact_help.text": """[Что отсеивается]
Кандидатные тёмные бляшки (связные компоненты ниже tau) проверяются по четырём правилам:

1. Площадь < 12 µm² (~48 px)
   Меньше тела целой зернистой клетки. Обычно мусор, частицы красителя, фрагменты среза или шум.
   Голое ядро без цитоплазмы не является целым тёмным нейроном и по умолчанию отсеивается.
   Для подсчёта ядер отключите автоотсев или уменьшите минимальную площадь до 6-8 µm².

2. Доля у границы ROI > 60% и площадь > 200 µm²
   Обычно складки, следы ножа или сжатая ткань у края ROI (не края изображения).

3. Насыщение (R <= 2 более чем в 50% пикселей)
   Обычно осадок красителя, перекрашивание или переэкспозиция.

4. Вытянутость > 8 и заполненность < 0,5
   Обычно следы ножа, трещины, волосы или тонкие полосы.

[Почему включено по умолчанию]
Это не нейроны; их включение завышает тёмную площадь.

[Когда отключать]
- Нужны ядра или рассеянные тёмные клетки;
- Тонкие срезы, клетки фрагментированы;
- Нужна верхняя оценка без фильтра для анализа чувствительности.
Без отсева артефакты = 0%, значения обычно выше; укажите это в отчёте.

[Как проверить]
Панель результатов показывает долю и число отсеянных бляшек. Включите «Показывать отсеянные бляшки»; жёлтый — удалённые части.""",
    },
    "ja": {
        "menu.help.artifacts": "候補の除去方法", "param.auto_reject": "基準外の候補を自動除去（推奨）",
        "param.auto_reject_note": "既定でオン：<12 µm² の碎屑、ROI 辺縁の大きな斑塊、飽和した沈着、細長い刀痕を除去します。",
        "param.show_reject": "除去された斑塊を表示（黄色）", "param.artifact_help": "候補はどう除去されますか？",
        "dlg.artifact_title": "候補の除去方法",
        "res.artifact_line": "除去候補：{p}%（{n} 個の斑塊）", "res.reject_state": "自動除去",
        "res.reject_on": "オン", "res.reject_off": "オフ（全候補を保持）",
        "res.reject_note": "黄色が除去部分です。「除去された斑塊を表示」をオンにすると確認できます。実際の細胞に見える場合は自動除去をオフにするか最小面積を下げてください。",
        "artifact_help.text": """【何を偽影とするか】
閾値 tau 以下の候補斑塊（連結成分）を 4 つの規則で判定します。

1. 面積 < 12 µm²（約 48 px）
   顆粒細胞の細胞体より小さい。多くは碎屑、色素粒子、切片片、ノイズ。
   細胞質のない裸の核は完全な濃染ニューロンではないため既定で除去。
   核を数える場合は自動除去をオフにするか、最小面積を 6-8 µm² に下げてください。

2. ROI 辺縁 > 60% かつ面積 > 200 µm²
   切片の折れ、刀痕、ROI 辺縁の圧迫帯。画像の辺縁ではありません。

3. 飽和（R <= 2 の画素が 50% 超）
   色素沈着、過染、露出過多。

4. 長寬比 > 8 かつ充填度 < 0.5
   刀痕、亀裂、毛、細い筋。

【既定で自動除去する理由】
これらはニューロンではなく、含めると濃染面積を過大にします。

【オフにする場合】
- 小さな核や散在する暗細胞を数える；
- 薄い切片で濃染細胞が断片化している；
- 未除去の上限を感度分析に使う。
オフでは偽影 0%、値は高めになります。報告に明記してください。

【確認方法】
結果パネルに除去率と斑塊数が出ます。「除去された斑塊を表示」で黄色を確認できます。""",
    },
    "ko": {
        "menu.help.artifacts": "후보 제거 방법", "param.auto_reject": "기준 외 후보 자동 제거(권장)",
        "param.auto_reject_note": "기본 켜짐: <12 µm² 부스러기, ROI 가장자리의 큰 반점, 포화 침전, 길쭉한 칼자국을 제거합니다.",
        "param.show_reject": "제거된 반점 표시(노란색)", "param.artifact_help": "후보는 어떻게 제거되나요?",
        "dlg.artifact_title": "후보 제거 방법",
        "res.artifact_line": "제거 후보: {p}% ({n}개 반점)", "res.reject_state": "자동 제거",
        "res.reject_on": "켜짐", "res.reject_off": "꺼짐(모든 후보 유지)",
        "res.reject_note": "노란색은 제거된 부분입니다. '제거된 반점 표시'를 켜면 확인할 수 있습니다. 실제 세포처럼 보이면 자동 제거를 끄거나 최소 면적을 낮추세요.",
        "artifact_help.text": """[무엇을 인공물로 보는가]
임계값 tau 이하의 후보 반점(연결 성분)을 네 가지 규칙으로 판정합니다.

1. 면적 < 12 µm²(약 48 px)
   완전한 과립세포 세포체보다 작음. 대부분 부스러기, 염료 입자, 절편 조각, 잡음.
   세포질 없는 핵만으로는 완전한 진한 뉴런이 아니므로 기본 제거.
   핵을 세려면 자동 제거를 끄거나 최소 면적을 6-8 µm²로 낮추세요.

2. ROI 가장자리 비율 > 60% 및 면적 > 200 µm²
   절편 주름, 칼자국, ROI 가장자리의 압박대. 이미지 가장자리가 아닙니다.

3. 포화(R <= 2 화소가 50% 초과)
   염료 침전, 과염색, 과노출.

4. 종횡비 > 8 및 충실도 < 0.5
   칼자국, 균열, 털, 가는 줄무늬.

[기본 자동 제거 이유]
이들은 뉴런이 아니며 포함하면 진한 면적이 과대평가됩니다.

[끌 때]
- 작은 핵이나 산재한 어두운 세포를 세는 경우;
- 얇은 절편으로 세포가 조각난 경우;
- 민감도 분석을 위해 미제거 상한이 필요한 경우.
끄면 인공물 0%, 값은 대체로 높아집니다. 보고서에 명시하세요.

[확인 방법]
결과 패널에 제거 비율과 반점 수가 표시됩니다. '제거된 반점 표시'를 켜면 노란색으로 확인할 수 있습니다.""",
    },
}
for _lang, _kv in _EXTRA_ARTIFACT.items():
    T.setdefault(_lang, {}).update(_kv)


# ---------------------------------------------------------------------------
# v1.9 追加：伪影规则自定义、预设、右键拖动
# ---------------------------------------------------------------------------
_EXTRA_RULES = {
    "zh_CN": {
        "param.reject_rules": "候选剔除规则（可自定义）",
        "param.rej_small": "按面积剔除：最小面积", "param.rej_border": "按贴边剔除：比例 >",
        "param.rej_border_area": "面积 >", "param.rej_sat": "按过饱和剔除：像素比例 >",
        "param.rej_shape": "按狭长剔除：长宽比 >", "param.rej_solidity": "实心度 <",
        "param.preset_default": "恢复推荐值", "param.preset_conservative": "保守（少剔）",
        "status.preset_default": "已恢复推荐伪影规则", "status.preset_conservative": "已应用保守规则（少剔）",
        "artifact_help.custom": "所有规则都可在「输出」页自定义。若黄色像真实尼氏体或细胞核，优先用「保守（少剔）」预设，或把最小面积调到 6–8 µm²；仍被误删就关闭自动剔除。",
        "res.reject_note": "黄色为被剔除的候选：若像真实尼氏体/细胞核，先用「保守（少剔）」或调低最小面积；仍误删就关闭自动剔除。",
    },
    "zh_TW": {
        "param.reject_rules": "偽影規則（可自訂）",
        "param.rej_small": "按面積剔除：最小面積", "param.rej_border": "按貼邊剔除：比例 >",
        "param.rej_border_area": "面積 >", "param.rej_sat": "按過飽和剔除：像素比例 >",
        "param.rej_shape": "按狹長剔除：長寬比 >", "param.rej_solidity": "實心度 <",
        "param.preset_default": "恢復建議值", "param.preset_conservative": "保守（少剔）",
        "status.preset_default": "已恢復建議偽影規則", "status.preset_conservative": "已套用保守規則（少剔）",
        "artifact_help.custom": "所有規則都可在「輸出」頁自訂。若黃色像真實尼氏體或細胞核，優先使用「保守（少剔）」預設，或把最小面積調到 6–8 µm²；仍被誤刪就關閉自動剔除。",
        "res.reject_note": "黃色為被剔除部分：若像真實尼氏體/細胞核，先用「保守（少剔）」或調低最小面積；仍誤刪就關閉自動剔除。",
    },
    "en": {
        "param.reject_rules": "Candidate rejection rules (customisable)",
        "param.rej_small": "Reject by area: min area", "param.rej_border": "Reject at border: fraction >",
        "param.rej_border_area": "area >", "param.rej_sat": "Reject saturated: pixel fraction >",
        "param.rej_shape": "Reject elongated: aspect >", "param.rej_solidity": "solidity <",
        "param.preset_default": "Restore defaults", "param.preset_conservative": "Conservative (reject less)",
        "status.preset_default": "Default artifact rules restored", "status.preset_conservative": "Conservative rules applied (reject less)",
        "artifact_help.custom": "All rules can be customised on the Output tab. If yellow looks like real Nissl bodies or nuclei, try the Conservative preset or lower the minimum area to 6-8 um2; if still wrong, turn off auto-reject.",
        "res.reject_note": "Yellow shows rejected parts: if they look like real Nissl bodies/nuclei, try Conservative or lower the minimum area; if still wrong, turn off auto-reject.",
    },
    "fr": {
        "param.reject_rules": "Règles de rejet des candidats (personnalisables)",
        "param.rej_small": "Rejeter par aire : aire min", "param.rej_border": "Rejeter au bord : fraction >",
        "param.rej_border_area": "aire >", "param.rej_sat": "Rejeter la saturation : fraction de pixels >",
        "param.rej_shape": "Rejeter l'élongation : rapport >", "param.rej_solidity": "solidité <",
        "param.preset_default": "Valeurs par défaut", "param.preset_conservative": "Prudent (rejeter moins)",
        "status.preset_default": "Règles par défaut restaurées", "status.preset_conservative": "Règles prudentes appliquées (rejeter moins)",
        "artifact_help.custom": "Toutes les règles sont personnalisables dans l'onglet Sortie. Si le jaune ressemble à de vrais corps de Nissl ou noyaux, essayez le préréglage Prudent ou abaissez l'aire minimale à 6-8 um2 ; sinon désactivez le rejet automatique.",
        "res.reject_note": "Le jaune montre les parties rejetées : si elles ressemblent à de vrais corps de Nissl/noyaux, essayez Prudent ou réduisez l'aire minimale ; sinon désactivez le rejet.",
    },
    "ru": {
        "param.reject_rules": "Правила отсева кандидатов (настраиваемые)",
        "param.rej_small": "Отсев по площади: мин. площадь", "param.rej_border": "Отсев у границы: доля >",
        "param.rej_border_area": "площадь >", "param.rej_sat": "Отсев насыщения: доля пикселей >",
        "param.rej_shape": "Отсев вытянутых: отношение >", "param.rej_solidity": "заполненность <",
        "param.preset_default": "Вернуть рекомендации", "param.preset_conservative": "Осторожно (меньше отсева)",
        "status.preset_default": "Рекомендуемые правила восстановлены", "status.preset_conservative": "Применены осторожные правила (меньше отсева)",
        "artifact_help.custom": "Все правила настраиваются на вкладке «Вывод». Если жёлтое похоже на реальные тельца Ниссля или ядра, используйте пресет «Осторожно» или уменьшите минимальную площадь до 6-8 um2; если всё равно удаляется, отключите автоотсев.",
        "res.reject_note": "Жёлтым показаны отсеянные части: если они похожи на реальные тельца Ниссля/ядра, используйте «Осторожно» или уменьшите минимальную площадь; иначе отключите автоотсев.",
    },
    "ja": {
        "param.reject_rules": "候補除去ルール（カスタマイズ可）",
        "param.rej_small": "面積で除去：最小面積", "param.rej_border": "辺縁で除去：割合 >",
        "param.rej_border_area": "面積 >", "param.rej_sat": "飽和で除去：画素割合 >",
        "param.rej_shape": "細長で除去：長寬比 >", "param.rej_solidity": "充填度 <",
        "param.preset_default": "推奨値に戻す", "param.preset_conservative": "保守的（除去少なめ）",
        "status.preset_default": "推奨の偽影ルールに戻しました", "status.preset_conservative": "保守的ルールを適用しました（除去少なめ）",
        "artifact_help.custom": "すべてのルールは「出力」タブで変更できます。黄色が実際のニッスル体や核に見える場合は「保守的（除去少なめ）」を試すか、最小面積を 6-8 um2 に下げてください。それでも誤って除去される場合は自動除去をオフにしてください。",
        "res.reject_note": "黄色は除去された部分です。実際のニッスル体/核に見える場合は「保守的」を試すか最小面積を下げ、それでも誤って除去される場合は自動除去をオフにしてください。",
    },
    "ko": {
        "param.reject_rules": "후보 제거 규칙(사용자 설정)",
        "param.rej_small": "면적으로 제거: 최소 면적", "param.rej_border": "가장자리로 제거: 비율 >",
        "param.rej_border_area": "면적 >", "param.rej_sat": "포화로 제거: 화소 비율 >",
        "param.rej_shape": "길쭉함으로 제거: 종횡비 >", "param.rej_solidity": "충실도 <",
        "param.preset_default": "권장값 복원", "param.preset_conservative": "보수적(적게 제거)",
        "status.preset_default": "권장 인공물 규칙으로 복원했습니다", "status.preset_conservative": "보수적 규칙을 적용했습니다(적게 제거)",
        "artifact_help.custom": "모든 규칙은 '출력' 탭에서 변경할 수 있습니다. 노란색이 실제 니슬 소체나 핵처럼 보이면 '보수적(적게 제거)'을 사용하거나 최소 면적을 6-8 um2로 낮추세요. 그래도 잘못 제거되면 자동 제거를 끄세요.",
        "res.reject_note": "노란색은 제거된 부분입니다. 실제 니슬 소체/핵처럼 보이면 '보수적'을 사용하거나 최소 면적을 낮추고, 그래도 잘못 제거되면 자동 제거를 끄세요.",
    },
}
for _lang, _kv in _EXTRA_RULES.items():
    T.setdefault(_lang, {}).update(_kv)


# ---------------------------------------------------------------------------
# v1.10 追加：参考点悬浮提示与更中性的“被剔除候选”措辞
# ---------------------------------------------------------------------------
_EXTRA_TIPS = {
    "zh_CN": {
        "tip.mode_roi": "勾画 ROI：沿颗粒层外缘点击，Enter 闭合；滚轮缩放，右键拖动平移",
        "tip.mode_light": "浅染参考：不需要找最浅的；选层内较浅、均匀的神经毡 1–3 处即可",
        "tip.mode_dark": "深染参考：滚轮放大、右键拖动，尽量圈出染色最深的一部分；若计算后深染面积明显偏多，可少标几个深染点（最少 1 个），直到与肉眼判断大致相符",
        "tip.mode_pan": "浏览：左键拖动或按住右键拖动平移；滚轮缩放",
    },
    "zh_TW": {
        "tip.mode_roi": "描繪 ROI：沿顆粒層外緣點擊，Enter 閉合；滾輪縮放，右鍵拖動平移",
        "tip.mode_light": "淡染參考：不需要找最淡的；選層內較淡、均勻的神經氈 1–3 處即可",
        "tip.mode_dark": "濃染參考：滾輪放大、右鍵拖動，盡量圈出染色最深的一部分；若計算後濃染面積明顯偏多，可少標幾個濃染點（最少 1 個），直到與肉眼判斷大致相符",
        "tip.mode_pan": "瀏覽：左鍵拖動或按住右鍵拖動平移；滾輪縮放",
    },
    "en": {
        "tip.mode_roi": "Draw ROI: click along the granule layer, press Enter to close; wheel to zoom, right-drag to pan",
        "tip.mode_light": "Light reference: no need to find the palest area; mark 1-3 moderately pale, uniform neuropil regions",
        "tip.mode_dark": "Dark reference: zoom in and right-drag, enclose the darkest staining; if the computed dark area is clearly too large, mark fewer dark points (at least 1) until it matches visual judgment",
        "tip.mode_pan": "Browse: drag with the left button or hold the right button to pan; wheel to zoom",
    },
    "fr": {
        "tip.mode_roi": "Tracer la ROI : cliquez le long de la couche, Entrée pour fermer ; molette pour zoomer, glisser au bouton droit pour déplacer",
        "tip.mode_light": "Référence claire : inutile de chercher la zone la plus pâle ; marquez 1-3 zones de neuropile modérément pâles et uniformes",
        "tip.mode_dark": "Référence sombre : zoomez et glissez au bouton droit, encerclez la coloration la plus sombre ; si l'aire sombre calculée est manifestement trop grande, marquez moins de points (au moins 1) jusqu'à concordance visuelle",
        "tip.mode_pan": "Parcourir : glisser au bouton gauche ou maintenir le droit pour déplacer ; molette pour zoomer",
    },
    "ru": {
        "tip.mode_roi": "Обводка ROI: щёлкайте по слою, Enter — замкнуть; колесо — масштаб, правая кнопка — панорама",
        "tip.mode_light": "Светлый эталон: не нужно искать самый бледный участок; отметьте 1-3 умеренно бледных однородных участка нейропиля",
        "tip.mode_dark": "Тёмный эталон: увеличьте и перетаскивайте правой кнопкой, обведите самое тёмное окрашивание; если площадь явно завышена, отметьте меньше точек (минимум 1), пока не совпадёт с визуальной оценкой",
        "tip.mode_pan": "Просмотр: перетаскивание левой кнопкой или удержание правой; колесо — масштаб",
    },
    "ja": {
        "tip.mode_roi": "ROI 描画：層に沿ってクリック、Enter で閉じる。ホイールで拡大、右ドラッグで移動",
        "tip.mode_light": "淡染基準：最も淡い場所を探す必要はありません。層内のやや淡く均一な神経網を 1-3 か所",
        "tip.mode_dark": "濃染基準：拡大して右ドラッグし、最も濃い染色を囲みます。計算後の濃染面積が明らかに多い場合は、濃染点を減らして（最低 1 か所）肉眼評価に近づけてください",
        "tip.mode_pan": "閲覧：左ドラッグまたは右ボタン長押しで移動、ホイールで拡大",
    },
    "ko": {
        "tip.mode_roi": "ROI 그리기: 층을 따라 클릭, Enter로 닫기; 휠 확대, 오른쪽 드래그 이동",
        "tip.mode_light": "연한 기준: 가장 연한 곳을 찾을 필요는 없습니다. 층 내의 비교적 연하고 균일한 신경망 1-3곳",
        "tip.mode_dark": "진한 기준: 확대 후 오른쪽 드래그로 가장 진한 염색을 둘러싸세요. 계산된 진한 면적이明显히 많으면 진한 점을 줄여(최소 1곳) 육안 판단과 맞추세요",
        "tip.mode_pan": "탐색: 왼쪽 드래그 또는 오른쪽 버튼을 누른 채 이동; 휠 확대",
    },
}
for _lang, _kv in _EXTRA_TIPS.items():
    T.setdefault(_lang, {}).update(_kv)


# ---------------------------------------------------------------------------
# v1.11 追加：自动参考点（ROI 内建议浅染 / 深染参考点）
# ---------------------------------------------------------------------------
_EXTRA_AUTOREF = {
    "zh_CN": {
        "tb.suggest_ref": "自动参考点 ▾", "tb.suggest_ref_all": "自动找浅染 + 深染参考点",
        "tb.suggest_ref_dark": "仅自动找深染参考点", "tb.suggest_ref_light": "仅自动找浅染参考点",
        "tb.suggest_ref_undo": "撤销自动参考点",
        "status.suggest_ref_done": "已自动放置参考点：浅染 {l} 处、深染 {d} 处；可右键单击逐个撤销或切换模式后重选",
        "status.suggest_ref_none": "没有可撤销的自动参考点", "status.suggest_ref_undone": "已撤销自动参考点，恢复原参考点",
        "dlg.suggest_ref_title": "自动参考点",
        "dlg.suggest_ref_fail": "未能在 ROI 内找到合适的参考点：请确认 ROI 已闭合且面积足够，或手工点选",
        "dlg.suggest_ref_need_roi": "请先勾画并闭合 ROI，再使用自动参考点",
    },
    "zh_TW": {
        "tb.suggest_ref": "自動參考點 ▾", "tb.suggest_ref_all": "自動找淡染＋濃染參考點",
        "tb.suggest_ref_dark": "僅自動找濃染參考點", "tb.suggest_ref_light": "僅自動找淡染參考點",
        "tb.suggest_ref_undo": "復原自動參考點",
        "status.suggest_ref_done": "已自動放置參考點：淡染 {l} 處、濃染 {d} 處；可右鍵單擊逐個復原或切換模式後重選",
        "status.suggest_ref_none": "沒有可復原的自動參考點", "status.suggest_ref_undone": "已復原自動參考點，恢復原參考點",
        "dlg.suggest_ref_title": "自動參考點",
        "dlg.suggest_ref_fail": "未能在 ROI 內找到合適的參考點：請確認 ROI 已閉合且面積足夠，或手動點選",
        "dlg.suggest_ref_need_roi": "請先描繪並閉合 ROI，再使用自動參考點",
    },
    "en": {
        "tb.suggest_ref": "Auto references ▾", "tb.suggest_ref_all": "Find light + dark references",
        "tb.suggest_ref_dark": "Find dark references only", "tb.suggest_ref_light": "Find light references only",
        "tb.suggest_ref_undo": "Undo auto references",
        "status.suggest_ref_done": "Auto references placed: {l} light, {d} dark; right-click to remove one by one or switch mode to re-pick",
        "status.suggest_ref_none": "No auto references to undo", "status.suggest_ref_undone": "Auto references undone; previous references restored",
        "dlg.suggest_ref_title": "Auto references",
        "dlg.suggest_ref_fail": "Could not find suitable reference points inside the ROI: make sure the ROI is closed and large enough, or pick manually",
        "dlg.suggest_ref_need_roi": "Draw and close the ROI first, then use auto references",
    },
    "fr": {
        "tb.suggest_ref": "Réf. auto ▾", "tb.suggest_ref_all": "Trouver réf. claires + sombres",
        "tb.suggest_ref_dark": "Réf. sombres seulement", "tb.suggest_ref_light": "Réf. claires seulement",
        "tb.suggest_ref_undo": "Annuler réf. auto",
        "status.suggest_ref_done": "Références placées : {l} claires, {d} sombres ; clic droit pour en retirer une par une ou changez de mode",
        "status.suggest_ref_none": "Aucune référence auto à annuler", "status.suggest_ref_undone": "Références auto annulées ; références précédentes restaurées",
        "dlg.suggest_ref_title": "Références automatiques",
        "dlg.suggest_ref_fail": "Aucun point de référence approprié dans le ROI : vérifiez que le ROI est fermé et assez grand, ou marquez manuellement",
        "dlg.suggest_ref_need_roi": "Tracez et fermez d'abord le ROI, puis utilisez les références auto",
    },
    "ru": {
        "tb.suggest_ref": "Авто-эталоны ▾", "tb.suggest_ref_all": "Найти светлый + тёмный эталоны",
        "tb.suggest_ref_dark": "Только тёмный эталон", "tb.suggest_ref_light": "Только светлый эталон",
        "tb.suggest_ref_undo": "Отменить авто-эталоны",
        "status.suggest_ref_done": "Эталоны размещены: светлых {l}, тёмных {d}; правый клик удаляет по одному или смените режим",
        "status.suggest_ref_none": "Нет авто-эталонов для отмены", "status.suggest_ref_undone": "Авто-эталоны отменены; прежние эталоны восстановлены",
        "dlg.suggest_ref_title": "Авто-эталоны",
        "dlg.suggest_ref_fail": "Не удалось найти подходящие эталоны внутри ROI: проверьте, что ROI замкнут и достаточно велик, или отметьте вручную",
        "dlg.suggest_ref_need_roi": "Сначала обведите и замкните ROI, затем используйте авто-эталоны",
    },
    "ja": {
        "tb.suggest_ref": "基準点を自動 ▾", "tb.suggest_ref_all": "淡染＋濃染の基準点を自動検出",
        "tb.suggest_ref_dark": "濃染基準点のみ自動検出", "tb.suggest_ref_light": "淡染基準点のみ自動検出",
        "tb.suggest_ref_undo": "自動基準点を取り消す",
        "status.suggest_ref_done": "基準点を配置しました：淡染 {l} か所、濃染 {d} か所。右クリックで1つずつ削除するか、モードを切り替えて選び直せます",
        "status.suggest_ref_none": "取り消す自動基準点がありません", "status.suggest_ref_undone": "自動基準点を取り消し、元の基準点に戻しました",
        "dlg.suggest_ref_title": "自動基準点",
        "dlg.suggest_ref_fail": "ROI 内に適切な基準点が見つかりませんでした。ROI が閉じて十分な面積があるか確認するか、手動で選んでください",
        "dlg.suggest_ref_need_roi": "先に ROI を描いて閉じてから、自動基準点を使用してください",
    },
    "ko": {
        "tb.suggest_ref": "자동 기준점 ▾", "tb.suggest_ref_all": "연한+진한 기준점 자동 찾기",
        "tb.suggest_ref_dark": "진한 기준점만 자동 찾기", "tb.suggest_ref_light": "연한 기준점만 자동 찾기",
        "tb.suggest_ref_undo": "자동 기준점 취소",
        "status.suggest_ref_done": "기준점 배치: 연한 {l}곳, 진한 {d}곳. 오른쪽 클릭으로 하나씩 삭제하거나 모드를 바꿔 다시 선택하세요",
        "status.suggest_ref_none": "취소할 자동 기준점이 없습니다", "status.suggest_ref_undone": "자동 기준점을 취소하고 이전 기준점으로 복원했습니다",
        "dlg.suggest_ref_title": "자동 기준점",
        "dlg.suggest_ref_fail": "ROI 안에서 적합한 기준점을 찾지 못했습니다. ROI가 닫혀 있고 충분히 큰지 확인하거나 직접 선택하세요",
        "dlg.suggest_ref_need_roi": "먼저 ROI를 그리고 닫은 뒤 자동 기준점을 사용하세요",
    },
}
for _lang, _kv in _EXTRA_AUTOREF.items():
    T.setdefault(_lang, {}).update(_kv)


# ---------------------------------------------------------------------------
# v1.13 追加：清空所有标注（全部图像）
# ---------------------------------------------------------------------------
_EXTRA_CLEARALL = {
    "zh_CN": {
        "menu.edit.clear_all": "清空所有标注（全部图像）…",
        "dlg.clear_all_title": "清空所有标注",
        "dlg.clear_all_confirm": "将清空当前列表中全部 {n} 张图像的 ROI、参考点与已算结果（不可撤销）。确定继续吗？",
        "status.clear_all_done": "已清空全部 {n} 张图像的标注",
        "status.clear_all_none": "没有可清空的标注",
    },
    "zh_TW": {
        "menu.edit.clear_all": "清空所有標註（全部影像）…",
        "dlg.clear_all_title": "清空所有標註",
        "dlg.clear_all_confirm": "將清空目前清單中全部 {n} 張影像的 ROI、參考點與已算結果（不可復原）。確定繼續嗎？",
        "status.clear_all_done": "已清空全部 {n} 張影像的標註",
        "status.clear_all_none": "沒有可清空的標註",
    },
    "en": {
        "menu.edit.clear_all": "Clear all annotations (all images)…",
        "dlg.clear_all_title": "Clear all annotations",
        "dlg.clear_all_confirm": "This will clear the ROI, reference points and computed results of all {n} images in the list (cannot be undone). Continue?",
        "status.clear_all_done": "Cleared annotations for all {n} images",
        "status.clear_all_none": "No annotations to clear",
    },
    "fr": {
        "menu.edit.clear_all": "Effacer toutes les annotations (toutes les images)…",
        "dlg.clear_all_title": "Effacer toutes les annotations",
        "dlg.clear_all_confirm": "Cela effacera le ROI, les points de référence et les résultats calculés des {n} images de la liste (irréversible). Continuer ?",
        "status.clear_all_done": "Annotations effacées pour les {n} images",
        "status.clear_all_none": "Aucune annotation à effacer",
    },
    "ru": {
        "menu.edit.clear_all": "Очистить все аннотации (все изображения)…",
        "dlg.clear_all_title": "Очистить все аннотации",
        "dlg.clear_all_confirm": "Будут удалены ROI, эталонные точки и результаты расчёта всех {n} изображений списка (необратимо). Продолжить?",
        "status.clear_all_done": "Аннотации очищены для всех {n} изображений",
        "status.clear_all_none": "Нет аннотаций для очистки",
    },
    "ja": {
        "menu.edit.clear_all": "すべての注釈をクリア（全画像）…",
        "dlg.clear_all_title": "すべての注釈をクリア",
        "dlg.clear_all_confirm": "一覧にある全 {n} 画像の ROI・基準点・計算結果を消去します（元に戻せません）。続けますか？",
        "status.clear_all_done": "全 {n} 画像の注釈をクリアしました",
        "status.clear_all_none": "クリアする注釈がありません",
    },
    "ko": {
        "menu.edit.clear_all": "모든 주석 지우기(전체 이미지)…",
        "dlg.clear_all_title": "모든 주석 지우기",
        "dlg.clear_all_confirm": "목록의 모든 {n}개 이미지에서 ROI, 기준점, 계산 결과를 지웁니다(되돌릴 수 없음). 계속할까요?",
        "status.clear_all_done": "전체 {n}개 이미지의 주석을 지웠습니다",
        "status.clear_all_none": "지울 주석이 없습니다",
    },
}
for _lang, _kv in _EXTRA_CLEARALL.items():
    T.setdefault(_lang, {}).update(_kv)


# ---------------------------------------------------------------------------
# v1.14 追加：从图中标尺计算比例尺
# ---------------------------------------------------------------------------
_EXTRA_SCALEBAR = {
    "zh_CN": {
        "menu.settings.scalebar": "从图中标尺识别比例尺…", "param.scalebar_btn": "从图中标尺识别比例尺…",
        "dlg.scalebar_title": "从图中标尺计算比例尺",
        "scalebar.hint": "下图为当前图像右下角的放大预览。请按住鼠标左键，沿标尺（白色框或黑条）从一端拖到另一端，再填写/选择标尺上标注的长度。",
        "scalebar.pxlen": "标尺像素长度（px）", "scalebar.known": "标尺实际长度", "scalebar.result": "比例尺",
        "scalebar.apply": "确定并应用", "scalebar.cancel": "取消",
        "scalebar.need_drag": "请先在预览图上沿标尺拖出长度，并填写标尺实际长度",
        "scalebar.done": "已按标尺更新比例尺：{k} µm = {p} px → {u} µm/px",
    },
    "zh_TW": {
        "menu.settings.scalebar": "從圖中標尺識別比例尺…", "param.scalebar_btn": "從圖中標尺識別比例尺…",
        "dlg.scalebar_title": "從圖中標尺計算比例尺",
        "scalebar.hint": "下圖為目前影像右下角的放大預覽。請按住滑鼠左鍵，沿標尺（白色框或黑條）從一端拖到另一端，再填寫/選擇標尺上標註的長度。",
        "scalebar.pxlen": "標尺像素長度（px）", "scalebar.known": "標尺實際長度", "scalebar.result": "比例尺",
        "scalebar.apply": "確定並套用", "scalebar.cancel": "取消",
        "scalebar.need_drag": "請先在預覽圖上沿標尺拖出長度，並填寫標尺實際長度",
        "scalebar.done": "已依標尺更新比例尺：{k} µm = {p} px → {u} µm/px",
    },
    "en": {
        "menu.settings.scalebar": "Scale from image scale bar…", "param.scalebar_btn": "Scale from image scale bar…",
        "dlg.scalebar_title": "Compute scale from the image scale bar",
        "scalebar.hint": "The preview below shows the bottom-right corner of the current image. Drag with the left mouse button along the scale bar (white box or black bar) from one end to the other, then enter/choose the length printed on it.",
        "scalebar.pxlen": "Scale-bar length (px)", "scalebar.known": "Known length", "scalebar.result": "Scale",
        "scalebar.apply": "Apply", "scalebar.cancel": "Cancel",
        "scalebar.need_drag": "Drag along the scale bar in the preview and enter its known length first",
        "scalebar.done": "Scale updated from scale bar: {k} µm = {p} px → {u} µm/px",
    },
    "fr": {
        "menu.settings.scalebar": "Échelle d'après la barre de l'image…", "param.scalebar_btn": "Échelle d'après la barre de l'image…",
        "dlg.scalebar_title": "Calculer l'échelle d'après la barre de l'image",
        "scalebar.hint": "L'aperçu ci-dessous montre le coin inférieur droit de l'image. Glissez avec le bouton gauche le long de la barre d'échelle (cadre blanc ou barre noire) d'un bout à l'autre, puis saisissez la longueur indiquée.",
        "scalebar.pxlen": "Longueur de la barre (px)", "scalebar.known": "Longueur connue", "scalebar.result": "Échelle",
        "scalebar.apply": "Appliquer", "scalebar.cancel": "Annuler",
        "scalebar.need_drag": "Tracez d'abord la barre dans l'aperçu et indiquez sa longueur réelle",
        "scalebar.done": "Échelle mise à jour : {k} µm = {p} px → {u} µm/px",
    },
    "ru": {
        "menu.settings.scalebar": "Масштаб по масштабной линейке…", "param.scalebar_btn": "Масштаб по масштабной линейке…",
        "dlg.scalebar_title": "Расчёт масштаба по масштабной линейке на изображении",
        "scalebar.hint": "Ниже показан увеличенный фрагмент правого нижнего угла изображения. Протяните левой кнопкой мыши вдоль масштабной линейки (белая рамка или чёрная полоса) от одного конца до другого, затем введите указанную на ней длину.",
        "scalebar.pxlen": "Длина линейки (px)", "scalebar.known": "Известная длина", "scalebar.result": "Масштаб",
        "scalebar.apply": "Применить", "scalebar.cancel": "Отмена",
        "scalebar.need_drag": "Сначала протяните вдоль линейки и укажите её реальную длину",
        "scalebar.done": "Масштаб обновлён: {k} µm = {p} px → {u} µm/px",
    },
    "ja": {
        "menu.settings.scalebar": "画像のスケールバーから倍率を計算…", "param.scalebar_btn": "画像のスケールバーから倍率を計算…",
        "dlg.scalebar_title": "画像のスケールバーから倍率を計算",
        "scalebar.hint": "下は現在の画像の右下部分の拡大プレビューです。左ボタンを押したままスケールバー（白枠または黒帯）の一端から他端までドラッグし、書かれている長さを入力/選択してください。",
        "scalebar.pxlen": "スケールバーの長さ（px）", "scalebar.known": "実際の長さ", "scalebar.result": "倍率",
        "scalebar.apply": "適用", "scalebar.cancel": "キャンセル",
        "scalebar.need_drag": "先にプレビュー上でスケールバーをドラッグし、実際の長さを入力してください",
        "scalebar.done": "スケールバーから倍率を更新：{k} µm = {p} px → {u} µm/px",
    },
    "ko": {
        "menu.settings.scalebar": "이미지 스케일 바로 배율 계산…", "param.scalebar_btn": "이미지 스케일 바로 배율 계산…",
        "dlg.scalebar_title": "이미지 스케일 바로 배율 계산",
        "scalebar.hint": "아래는 현재 이미지 오른쪽 아래 부분의 확대 미리보기입니다. 마우스 왼쪽 버튼을 누른 채 스케일 바(흰 상자 또는 검은 막대)의 한쪽 끝에서 다른 쪽 끝까지 드래그한 뒤, 표시된 길이를 입력/선택하세요.",
        "scalebar.pxlen": "스케일 바 길이(px)", "scalebar.known": "실제 길이", "scalebar.result": "배율",
        "scalebar.apply": "적용", "scalebar.cancel": "취소",
        "scalebar.need_drag": "먼저 미리보기에서 스케일 바를 드래그하고 실제 길이를 입력하세요",
        "scalebar.done": "스케일 바로 배율을 갱신했습니다: {k} µm = {p} px → {u} µm/px",
    },
}
for _lang, _kv in _EXTRA_SCALEBAR.items():
    T.setdefault(_lang, {}).update(_kv)


# ---------------------------------------------------------------------------
# v1.18 追加：建议 ROI 候选切换 + 置信度提示；参考点对比度自检
# ---------------------------------------------------------------------------
_EXTRA_V118 = {
    "zh_CN": {
        "tb.suggest_next": "下一个候选 ROI",
        "status.suggest_cand": "建议 ROI 候选 {i}/{n}（{m}）：面积 {a} mm²，带宽 {w} µm，置信度 {c}；可拖动顶点修改，或用菜单切换备选候选",
        "status.suggest_alt": "已切换到备选候选 {i}/{n}（{m}）：面积 {a} mm²，带宽 {w} µm",
        "status.suggest_noalt": "当前没有其他备选候选",
        "dlg.suggest_lowconf": "建议 ROI 的置信度较低（两套密度场给出的轮廓不一致，或形态位于过滤边界），请仔细核对；可用菜单「下一个候选 ROI」切换备选，或拖动顶点/手工重画。",
        "status.suggest_ref_done": "已自动放置参考点：浅染 {l} 处、深染 {d} 处，参考对比度 {c} 灰度；可右键单击逐个撤销或切换模式后重选",
        "dlg.suggest_ref_lowcontrast": "自动参考点的浅/深对比度较低（{c} 灰度，低于 30），阈值中点可能不稳定，请核对浅染与深染参考点是否正确（尤其是过染或极浅的切片）。",
    },
    "zh_TW": {
        "tb.suggest_next": "下一個候選 ROI",
        "status.suggest_cand": "建議 ROI 候選 {i}/{n}（{m}）：面積 {a} mm²，頻寬 {w} µm，置信度 {c}；可拖動頂點修改，或用選單切換備選候選",
        "status.suggest_alt": "已切換到備選候選 {i}/{n}（{m}）：面積 {a} mm²，頻寬 {w} µm",
        "status.suggest_noalt": "目前沒有其他備選候選",
        "dlg.suggest_lowconf": "建議 ROI 的置信度較低（兩套密度場給出的輪廓不一致，或形態位於過濾邊界），請仔細核對；可用選單「下一個候選 ROI」切換備選，或拖動頂點/手動重畫。",
        "status.suggest_ref_done": "已自動放置參考點：淡染 {l} 處、濃染 {d} 處，參考對比度 {c} 灰階；可右鍵單擊逐個復原或切換模式後重選",
        "dlg.suggest_ref_lowcontrast": "自動參考點的淡/濃對比度較低（{c} 灰階，低於 30），閾值中點可能不穩定，請核對淡染與濃染參考點是否正確（尤其是過染或極淺的切片）。",
    },
    "en": {
        "tb.suggest_next": "Next candidate ROI",
        "status.suggest_cand": "Suggested ROI candidate {i}/{n} ({m}): {a} mm², width {w} µm, confidence {c}; drag vertices to edit or switch candidates from the menu",
        "status.suggest_alt": "Switched to candidate {i}/{n} ({m}): {a} mm², width {w} µm",
        "status.suggest_noalt": "No alternative candidates for the current suggestion",
        "dlg.suggest_lowconf": "The suggested ROI has low confidence (the two density fields disagree, or the shape is near the filter boundary). Please check it carefully; use “Next candidate ROI” in the menu to switch alternatives, or edit/redraw.",
        "status.suggest_ref_done": "Auto references placed: {l} light, {d} dark, contrast {c} gray levels; right-click to remove one by one or switch mode to re-pick",
        "dlg.suggest_ref_lowcontrast": "The light/dark contrast of the auto references is low ({c} gray levels, below 30); the threshold midpoint may be unstable — please check the light and dark references (especially over-stained or very pale sections).",
    },
    "fr": {
        "tb.suggest_next": "ROI candidat suivant",
        "status.suggest_cand": "ROI candidat {i}/{n} ({m}) : {a} mm², largeur {w} µm, confiance {c} ; déplacez les sommets ou changez de candidat via le menu",
        "status.suggest_alt": "Candidat {i}/{n} ({m}) sélectionné : {a} mm², largeur {w} µm",
        "status.suggest_noalt": "Aucun autre candidat disponible",
        "dlg.suggest_lowconf": "Le ROI suggéré a une faible confiance (les deux champs de densité ne concordent pas ou la forme est proche du seuil de filtrage). Vérifiez-le ; utilisez « ROI candidat suivant » dans le menu ou ajustez/redessinez.",
        "status.suggest_ref_done": "Références placées : {l} claires, {d} sombres, contraste {c} niveaux de gris ; clic droit pour en retirer une par une ou changez de mode",
        "dlg.suggest_ref_lowcontrast": "Le contraste clair/sombre des références auto est faible ({c} niveaux de gris, < 30) ; le milieu de seuil peut être instable — vérifiez les références (surtout les coupes surcolorées ou très pâles).",
    },
    "ru": {
        "tb.suggest_next": "Следующий кандидат ROI",
        "status.suggest_cand": "Кандидат ROI {i}/{n} ({m}): {a} мм², ширина {w} мкм, уверенность {c}; вершины можно перетаскивать, кандидаты переключаются в меню",
        "status.suggest_alt": "Выбран кандидат {i}/{n} ({m}): {a} мм², ширина {w} мкм",
        "status.suggest_noalt": "Других кандидатов нет",
        "dlg.suggest_lowconf": "У предложенного ROI низкая уверенность (два поля плотности не совпадают или форма у границы фильтра). Проверьте его; переключите кандидатов через «Следующий кандидат ROI» в меню или исправьте/перерисуйте.",
        "status.suggest_ref_done": "Эталоны размещены: светлых {l}, тёмных {d}, контраст {c} градаций; правый клик удаляет по одному или смените режим",
        "dlg.suggest_ref_lowcontrast": "Контраст светлого/тёмного эталонов низкий ({c} градаций, < 30); середина порога может быть нестабильной — проверьте эталоны (особенно перекрашенные или очень бледные срезы).",
    },
    "ja": {
        "tb.suggest_next": "次の候補 ROI",
        "status.suggest_cand": "推奨 ROI 候補 {i}/{n}（{m}）：面積 {a} mm²、幅 {w} µm、信頼度 {c}。頂点をドラッグして調整するか、メニューで候補を切り替え",
        "status.suggest_alt": "候補 {i}/{n}（{m}）に切り替えました：面積 {a} mm²、幅 {w} µm",
        "status.suggest_noalt": "現在、他の候補はありません",
        "dlg.suggest_lowconf": "推奨 ROI の信頼度が低いです（2 つの密度場の輪郭が一致しない、または形状がフィルタ境界付近）。メニューの「次の候補 ROI」で切り替えるか、頂点調整・再描画してください。",
        "status.suggest_ref_done": "基準点を配置しました：淡染 {l} か所、濃染 {d} か所、コントラスト {c} 階調。右クリックで1つずつ削除するか、モードを切り替えて選び直せます",
        "dlg.suggest_ref_lowcontrast": "自動基準点の淡/濃コントラストが低いです（{c} 階調、30 未満）。閾値の中点が不安定になる可能性があります。淡染・濃染基準点を確認してください（特に染色過多や非常に薄い切片）。",
    },
    "ko": {
        "tb.suggest_next": "다음 후보 ROI",
        "status.suggest_cand": "제안 ROI 후보 {i}/{n} ({m}): 면적 {a} mm², 폭 {w} µm, 신뢰도 {c}; 꼭짓점을 드래그하거나 메뉴에서 후보를 전환",
        "status.suggest_alt": "후보 {i}/{n}({m})로 전환: 면적 {a} mm², 폭 {w} µm",
        "status.suggest_noalt": "현재 다른 후보가 없습니다",
        "dlg.suggest_lowconf": "제안 ROI의 신뢰도가 낮습니다(두 밀도장의 윤곽이 일치하지 않거나 형태가 필터 경계 부근). 메뉴의 '다음 후보 ROI'로 전환하거나 꼭짓점을 조정/다시 그리세요.",
        "status.suggest_ref_done": "기준점 배치: 연한 {l}곳, 진한 {d}곳, 대비 {c} 계조. 오른쪽 클릭으로 하나씩 삭제하거나 모드를 바꿔 다시 선택하세요",
        "dlg.suggest_ref_lowcontrast": "자동 기준점의 연/진 대비가 낮습니다({c} 계조, 30 미만). 임계값 중점이 불안정할 수 있으니 연한/진한 기준점을 확인하세요(특히 과염색 또는 매우 옅은 절편).",
    },
}
for _lang, _kv in _EXTRA_V118.items():
    T.setdefault(_lang, {}).update(_kv)


# ---------------------------------------------------------------------------
# v1.19.0 追加：结果页显示 ROI 来源（建议候选 i/n 或手工）
# ---------------------------------------------------------------------------
_EXTRA_V119 = {
    "zh_CN": {"res.roi_src_suggest": "ROI 来源：建议候选 {i}/{n}（{m}，置信度 {c}）",
              "res.roi_src_manual": "ROI 来源：手工（勾画或修改）"},
    "zh_TW": {"res.roi_src_suggest": "ROI 來源：建議候選 {i}/{n}（{m}，置信度 {c}）",
              "res.roi_src_manual": "ROI 來源：手動（描繪或修改）"},
    "en": {"res.roi_src_suggest": "ROI source: suggested candidate {i}/{n} ({m}, confidence {c})",
           "res.roi_src_manual": "ROI source: manual (drawn or edited)"},
    "fr": {"res.roi_src_suggest": "Source du ROI : candidat suggéré {i}/{n} ({m}, confiance {c})",
           "res.roi_src_manual": "Source du ROI : manuel (tracé ou modifié)"},
    "ru": {"res.roi_src_suggest": "Источник ROI: предложенный кандидат {i}/{n} ({m}, уверенность {c})",
           "res.roi_src_manual": "Источник ROI: вручную (нарисован или изменён)"},
    "ja": {"res.roi_src_suggest": "ROI の由来：推奨候補 {i}/{n}（{m}、信頼度 {c}）",
           "res.roi_src_manual": "ROI の由来：手動（描画または編集）"},
    "ko": {"res.roi_src_suggest": "ROI 출처: 제안 후보 {i}/{n} ({m}, 신뢰도 {c})",
           "res.roi_src_manual": "ROI 출처: 수동(직접 그리거나 수정)"},
}
for _lang, _kv in _EXTRA_V119.items():
    T.setdefault(_lang, {}).update(_kv)


# ---------------------------------------------------------------------------
# v1.20.0 追加：建议 ROI 的候选下拉清单
# ---------------------------------------------------------------------------
_EXTRA_V120 = {
    "zh_CN": {"tb.suggest_pick": "选择候选 ROI ▾",
              "tb.suggest_pick_none": "（先生成建议 ROI）",
              "tb.suggest_pick_item": "{mark}{i}/{n}　{m}：宽 {w} µm，面积 {a} mm²"},
    "zh_TW": {"tb.suggest_pick": "選擇候選 ROI ▾",
              "tb.suggest_pick_none": "（先產生建議 ROI）",
              "tb.suggest_pick_item": "{mark}{i}/{n}　{m}：寬 {w} µm，面積 {a} mm²"},
    "en": {"tb.suggest_pick": "Pick candidate ROI ▾",
           "tb.suggest_pick_none": "(generate a suggested ROI first)",
           "tb.suggest_pick_item": "{mark}{i}/{n}  {m}: width {w} µm, area {a} mm²"},
    "fr": {"tb.suggest_pick": "Choisir le ROI candidat ▾",
           "tb.suggest_pick_none": "(générez d'abord un ROI suggéré)",
           "tb.suggest_pick_item": "{mark}{i}/{n}  {m} : largeur {w} µm, aire {a} mm²"},
    "ru": {"tb.suggest_pick": "Выбрать кандидат ROI ▾",
           "tb.suggest_pick_none": "(сначала постройте предложенный ROI)",
           "tb.suggest_pick_item": "{mark}{i}/{n}  {m}: ширина {w} мкм, площадь {a} мм²"},
    "ja": {"tb.suggest_pick": "候補 ROI を選ぶ ▾",
           "tb.suggest_pick_none": "（先に推奨 ROI を生成してください）",
           "tb.suggest_pick_item": "{mark}{i}/{n}　{m}：幅 {w} µm、面積 {a} mm²"},
    "ko": {"tb.suggest_pick": "후보 ROI 선택 ▾",
           "tb.suggest_pick_none": "(먼저 제안 ROI를 생성하세요)",
           "tb.suggest_pick_item": "{mark}{i}/{n}  {m}: 폭 {w} µm, 면적 {a} mm²"},
}
for _lang, _kv in _EXTRA_V120.items():
    T.setdefault(_lang, {}).update(_kv)
