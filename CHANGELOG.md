# Changelog

## [1.4.0] - 2026-12-15

### 新增

- **编程接口**：`nisslquant.api.quantify()` 与 `quantify_job()`，返回 JSON 可序列化的完整结果
- **无界面 job 模式**：`NisslQuant.exe --job job.json --out result.json`
- **本地 HTTP API**：`NisslQuant.exe --serve --port 8765`，`POST /quantify`、`GET /health`
- **QuPath 一键脚本** `qupath/NisslQuant_quantify.groovy`：读取选中 ROI 与参考点，调用 NisslQuant，把 DAF、CI、阈值与敏感性写回 measurements


## [1.3.0] - 2026-12-15

### 新增

- **按住对比按钮**：定量完成后，按住工具栏「按住看原图」，临时隐藏深染/局灶掩膜，只显示原图与 ROI；松开恢复叠加图
- **GeoJSON 互操作**：`文件 → 导入标注 GeoJSON…` / `导出标注 GeoJSON…`，与 QuPath 的 GeoJSON 坐标与分类兼容
- 导出 GeoJSON 时携带 `daf_pct`、`ci_low`、`ci_high`、`tau_int`、`tau_u`、`daf_tau_low/mid/high` 等测量值
- `qupath/` 目录：QuPath 导出脚本 `export_annotations.groovy` 与互操作说明

### 说明

QuPath 负责全切片浏览与标注，NisslQuant 负责参考区校准、阈值敏感性、逐图不确定度与尼氏专用质控。
NisslQuant 不采用 QuPath 默认 Otsu；同法验证见 `12_QuPath验证/`。


## [1.2.0] - 2026-12-13

### 新增

- 界面语言设置：简体中文、繁體中文、English、Français、Русский、日本語、한국어 七种语言
- 可在「设置 → 语言」菜单或「参数」页的「界面语言」下拉框切换，切换后立即生效
- 语言选择保存到用户目录 `.nisslquant_params.json`，下次启动自动恢复
- 英文、法文、俄文、日文、韩文界面使用对应系统字体（Segoe UI / Yu Gothic UI / Malgun Gothic 等）

### 变更

- 使用说明、方法学说明、关于对话框随界面语言切换
- 质控提示按质控代码本地化，不再只显示中文
- 画布空状态提示随语言切换

### 打包

- 在干净的 Python 环境中重新打包，Windows 单文件由 304 MB 降至 76 MB
- 发布包 `NisslQuant_v1.2.0_win64.zip` 内置更新后的快速使用说明

## [1.1.0] - 2026-11-13

### 变更

- 分割阈值由“浅参考零分布 + 单侧错误率 α”改为**两参考中点** `τ=(L+D)/2`，并新增 `threshold_frac` 参数（0–1，默认 0.5）
- 修复参考对比度低时阈值 `u>1`（比深染参考本身还暗）导致几乎零检出的问题（49 张中 5 张）
- 敏感性输出改为阈值位置 0.4 / 0.5 / 0.6；局灶分量仍使用错误率阈值
- 图形界面与 CSV 同步输出 `threshold_int`（强度阈值）

### 说明

方法学比较（49 张 × 11 种阈值策略）显示深染面积比中位数 5.0%–93.5%，同一张图跨方法极差中位 88.8 个百分点，
组间推断 P 从 0.001 到 0.371。阈值依赖无法被消除，只能被量化与披露。

## [1.0.0] - 2026-11-12

首个公开版本。

### 功能

- 双参考光密度两点标定（u = (OD−OD_L)/(OD_D−OD_L)）
- 高斯多尺度密度分解（u_s / u_f）
- 浅参考区稳健零分布与单侧错误率阈值（τ = μ₀ + z(1−α)·σ₀）
- 整体与局灶双尺度分割
- 连通域伪影剔除（面积 / 贴边 / 过饱和 / 狭长）
- 对象级 bootstrap 95% 置信区间
- 五项质控指标与四级可信度
- Tkinter 图形界面、批处理、盲法代号
- 命令行模式与 HTML 报告

### 验证

- 49 张 20× 小鼠海马齿状回切片
- 参考点 ±15 px 抖动：DAF 变异系数 0（常规流程 55.0%）
- α 0.005–0.02：相对变化 30.6%（常规流程阈值 ±20 灰度 132.8%）
- 与常规流程相关 0.801，Bland–Altman 偏倚 −4.18 个百分点
