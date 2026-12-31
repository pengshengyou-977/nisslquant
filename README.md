# NisslQuant

**尼氏染色深染面积半自动化定量工具**  
Semi-automated quantification of dark-stained area in Nissl-stained sections

NisslQuant 用"同片双参考光密度标定 + 两参考中点阈值 + 多尺度密度分解"测量尼氏染色切片中的深染面积比，
并给出逐张的 95% 置信区间、阈值敏感性区间与质控分级。它面向海马齿状回颗粒层这类分层结构，
也可用于其他单色碱性染料切片。

> 本仓库只包含代码与一张**合成**演示图像，不包含任何真实动物实验数据。

---

## 为什么需要它

尼氏染色的"深染"是一个连续、边界模糊、随染色批次变化的表观量，而且它的来源本身是混合的：
正常尼氏体密集区、取材/固定造成的暗神经元伪影、切片折叠与染料沉淀都能表现为深染，
真正的尼氏体溶解反而是变浅。因此"深染面积"没有独立的金标准。

更麻烦的是阈值。我们在 49 张海马齿状回切片、同一组 ROI 上比较了 11 种阈值策略：
深染面积比的中位数从 5.0% 到 93.5%，同一张图的跨方法极差中位 88.8 个百分点，
组间比较的 P 值从 0.001 到 0.371，效应方向甚至翻转。

所以 NisslQuant 不承诺"更准"，它做三件事：把阈值定义写清楚、把阈值移动的影响量化出来、
把每一步留下可复核的记录。

## 方法要点

1. **两点光密度标定**  
   `OD = −lg[(I−b)/(I₀−b)]`，`u = (OD−OD_L)/(OD_D−OD_L)`  
   u=0 对应浅染参考，u=1 对应深染参考。比值形式吸收曝光的整体缩放。

2. **多尺度密度分解**  
   `u_s = G_σ × u`，`u_f = u − u_s`  
   u_s 为弥漫染色，u_f 为相对于局部背景的深斑。

3. **两参考中点阈值**  
   `τ = L − f·(L − D)`，L 与 D 为浅染、深染参考区的中位强度，f 为阈值位置（默认 0.5，即中点）。  
   f 可在 0–1 之间调整；软件同时输出 f=0.4/0.5/0.6 三个位置的结果，作为阈值敏感性区间。
   阈值位置是深染面积比的主要不确定性来源，软件不隐藏这一点。

4. **候选斑块剔除与不确定度**  
   连通域面积、贴边比例、过饱和比例、长宽比/实心度四条规则剔除不合规候选斑块（界面称“被剔除的候选斑块”），
   四条规则可分别开关、阈值可编辑，并提供“恢复推荐值”与“保守（少剔）”两套预设；
   对象级 bootstrap 给出 95% 置信区间（保留斑块少于 30 个时改用像素级重采样）；
   参考对比度、双峰系数、置信区间宽度等指标输出四级质控分级。
   注意：阈值位置 f **调小更宽松（深染更多），调大更严格（深染更少）**。

## 近期更新（v1.5.0 → v1.20.0）

完整记录见 [CHANGELOG.md](CHANGELOG.md)。主要新增：

- **v1.5** 建议 ROI（可编辑的自动候选轮廓）、顶点拖动/删除、撤销建议
- **v1.6** 步骤指引与缺步提示、输出目录设置、逐张保存 results.csv / annotations / overlays / masks
- **v1.7** 返回修改、参考点选取说明、阈值位置参数说明
- **v1.8** 自动剔除开关、黄色显示被剔除的候选斑块、输出标签页
- **v1.9** 四条剔除规则可分别开关与改阈值、默认/保守预设、右键拖动平移
- **v1.10.0** 参考点悬浮提示、“伪影”统一改称“被剔除的候选斑块”
- **v1.10.1** 修正界面帮助中阈值位置调大/调小方向写反、不确定度与导出方法摘要描述（仅文字修正，计算不变）
- **v1.10.2** 结果页长文本自动换行，提示文字不再被截断（计算不变）
- **v1.11.0** 工具栏新增「自动参考点 ▾」：在闭合 ROI 内自动建议浅染/深染参考点各至多 3 处（可按浅+深、仅深染、仅浅染生成并撤销）
- **v1.12.0** 自动深染点改为“局部深染斑块核心法”（15×15 参考块须完全落在深染区内）；建议 ROI 面积占比 <13% 时弹窗警示（49 张验证中 Dice<0.6 的 10 张全部被标出）
- **v1.13.0** 编辑 → 清空所有标注（全部图像）：一键清空列表中全部图像的 ROI、参考点与已算结果（带确认）
- **v1.14.0** 从图中标尺识别比例尺：放大右下角预览，沿标尺拖线并填写标注长度即可自动算出比例尺
- **v1.15.0** 建议 ROI 改为尺度自适应多阈值候选 + 物理厚度先验（平均宽度≈58 µm 选带）：40× 人工 25 张 Dice 中位 0.816→0.935，20× 49 张 0.871→0.883；自动深染参考点按“刻意取最深”口径允许 R≤2 的极深像素（本地更新，未推送）
- **v1.16.0** 建议 ROI 过染兜底：Otsu 深染像素占全图 >1/3 时改用暗度 1−R/255 的密度图（阈值名以 D- 开头），修复 2-A80（0.436→0.848）；40× 人工 25 张 25/25 ≥0.8，20× 49 张 49/49 ≥0.8（本地更新，未推送）
- **v1.17.0** 自动参考点调整：浅染目标 60→50 百分位；深染点改为全局最深核心 + 80 px 间距（不再分带）；排除图像边缘参考块。40× 人工 25 张阈值中点差 +5.6→0.0 灰度（平均绝对差 4.8，最大 13.2）（本地更新，未推送）
- **v1.18.0** 建议 ROI 双密度场候选 + top-3 备选候选（「下一个候选 ROI」循环切换）+ 置信度/低置信提示；自动参考点新增参考对比度诊断（<30 灰度提示）；选中 Dice 与 v1.17 一致，25 张中 8 张、20× 49 张中 8 张有备选更优
- **v1.19.0** 候选来源可追溯：选中候选序号/阈值名/置信度写入结果页、results.csv（roi_source 等 5 列）与工程 roi_info，手工修改记 manual；命令行 --auto 与 job auto 全自动路径固定候选 1/3（不切换、低置信仅标记）
- **v1.20.0** 「建议 ROI ▾」新增候选下拉清单「选择候选 ROI ▾」：列出 3 个候选的阈值名、宽度与面积（● 为当前），可直接点选

详细图文操作见 [docs/使用说明.md](docs/使用说明.md)（用户指南，含 15 张界面截图）。

## 界面语言

界面支持 **简体中文、繁體中文、English、Français、Русский、日本語、한국어** 七种语言。
在「设置 → 语言」菜单或右侧「参数」页的「界面语言」下拉框中切换，立即生效；
选择会保存到用户目录的 `.nisslquant_params.json`，下次启动自动恢复。

## QuPath 互操作

QuPath 负责全切片浏览与标注，NisslQuant 负责参考区校准、阈值敏感性与不确定度：

**方式一：一键脚本（推荐）**：在 QuPath 中画好 ROI 与 `Light reference` / `Dark reference` 点，运行

```bash
QuPath script qupath/NisslQuant_quantify.groovy --args "D:/NisslQuant/NisslQuant.exe"
```

脚本调用 `NisslQuant.exe --job … --out …`，把 DAF、95%CI、阈值与敏感性写回 ROI 的 measurements。

**方式二：GeoJSON 往返**：

1. 在 QuPath 中画一个分类为 `ROI` 的多边形，以及分类为 `Light reference` / `Dark reference` 的点；
2. 运行 `qupath/export_annotations.groovy` 导出 GeoJSON；
3. 在 NisslQuant 中打开同一张图像，`文件 → 导入标注 GeoJSON…`，然后计算；
4. `文件 → 导出标注 GeoJSON…` 会把 DAF、95%CI、阈值与敏感性写回，供 QuPath 读取。

详见 `qupath/README_QuPath模块.md`。NisslQuant 不采用 QuPath 默认 Otsu：同法验证显示，同一中点阈值下两套实现 r=0.99998、MAE 0.046 个百分点。

## 安装

需要 Python 3.10+。

```bash
git clone https://github.com/pengshengyou-977/nisslquant.git
cd nisslquant
pip install -r requirements.txt
```

不装 Python 也可以：直接下载 [Windows 版压缩包](https://github.com/pengshengyou-977/nisslquant/raw/main/dist/NisslQuant_v1.20.0_win64.zip)（约 80 MB，解压即用，免安装；内含 exe、使用说明 PDF 与配图）。

## 快速开始

### 图形界面

```bash
python main.py
```

1. `文件 → 打开文件夹`，载入图像；先在「参数」页核对比例尺；
2. 「① 勾画 ROI」沿颗粒层外缘逐点单击，点回起点或按 Enter 闭合（也可用「建议 ROI ▾」生成可编辑的候选轮廓）；
3. 「② 浅染参考」在层内较浅、均匀的神经毡处点 1–3 下；
4. 「③ 深染参考」在层内最深、细胞最密集处点 1–3 下；
5. 点「计算」，查看叠加图、「结果」与「质控」；需要调整时点「返回修改」；
6. 「保存并下一张」写入 results.csv、标注 JSON、叠加图与掩膜；全部完成后导出 CSV 与 HTML 报告。

更细致的分步图文说明（含参数详解、结果解读、常见问题、报告规范）见 [docs/使用说明.md](docs/使用说明.md)。

![界面](docs/screenshot.png)

### 演示数据（合成图像）

```bash
python examples/make_demo.py          # 生成 demo_nissl.png 与 demo_points.json
python examples/run_demo.py           # 跑一遍并输出指标与叠加图
```

### 命令行批处理

```bash
python main.py --cli --project batch.nqproj --out results.csv --report
```

可选参数：`--alpha 0.01`、`--sigma 35`、`--um 0.4975`。

## 输出指标

| 指标 | 含义 |
|---|---|
| `daf_pct` | 深染面积比（候选斑块剔除后），主指标 |
| `daf_raw_pct` | 剔除前的阈值面积比 |
| `dark_mm2` | 绝对深染面积 |
| `focal_pct` | 局灶深染比（u_f 超阈面积占比） |
| `mean_u` / `diffuse_u` / `excess_load` | 连续指标，不依赖硬阈值 |
| `ci_low` / `ci_high` | 对象级 bootstrap 95% 置信区间 |
| `qc_grade` / `qc_flags` | 优 / 良 / 可疑 / 不合格，及具体告警 |

## 方法学验证

在 49 张 20× 小鼠海马齿状回切片上（与论文《尼氏染色深染面积定量软件 NisslQuant 的研制与验证》一致）：

| 验证项目 | 样本 | 结果 |
|---|---|---|
| 阈值算法敏感性（11 种策略，同一 ROI，无后处理） | 49 张 | DAF 中位 5.0%～93.5% |
| 同一张切片跨算法极差 | 49 张 | 中位 88.8（范围 50.6～96.9）个百分点 |
| 固定中点阈值、仅改变剔除规则（4 组） | 49 张 | DAF 中位 10.1% → 17.4% |
| 与人工整体估计的比较 | 15 张 × 3 名评分者 | ICC(2,1)=0.84；中点+3×3 开运算 MAE 3.4 个百分点（r=0.87）；两参考中点 5.8（r=0.82） |
| 与 QuPath 同阈值重算（两套实现） | 49 张 | Pearson r=0.99998，MAE 0.046 个百分点 |
| 建议 ROI 轮廓（v1.16） | 49 张 20× / 25 张 40× | Dice 中位 0.897（全部 ≥0.8）/ 0.935（全部 ≥0.8） |
| 自动参考点（v1.17） | 40× 人工 25 张 | 阈值中点差 0.0 灰度（平均绝对差 4.8，最大 13.2） |
| 单张处理时间 | 49 张 | 约 1 s |

**重要**：这些数字说明本工具并没有"消除"阈值依赖——它把阈值依赖量化并披露出来。
完整的方法学比较与验证见论文（见下方引用）。

## 已知局限

- 深染面积是**面积积分**，不等于深染细胞计数；
- 深染成分不唯一（正常尼氏体密集区、皱缩的暗神经元、切片折叠、染料沉淀均可表现为深染）；
- 参考区仍由人工点选，若把深染区误标为浅染参考，中点阈值会随之偏移，质控只能部分识别；
- 本工具给出的是相对量，不能把某个百分比当作"正常上限"。

## 仓库结构

```
nisslquant/          核心算法包
  calibration.py     光密度、两点标定、零分布
  segmentation.py    ROI、连通域、候选斑块剔除
  metrics.py         指标与 bootstrap
  quality.py         质控规则
  pipeline.py        单张分析流水线
  autoroi.py         建议 ROI（尺度自适应多阈值密度带 + 厚度先验）
  autoref.py         自动参考点建议（浅染 / 深染斑块核心）
  api.py             Python 接口 quantify() / quantify_job()
  cli.py             命令行批处理、job JSON、本地 HTTP 服务
  geojson.py         QuPath GeoJSON 导入/导出
  session.py         工程文件 .nqproj
  report.py          CSV / HTML 报告
  i18n.py            七种界面语言
  gui/               Tkinter 界面
qupath/              QuPath 桥接脚本（一键脚本 + GeoJSON）
docs/                使用说明、方法说明、文件格式、配图
examples/            合成演示
tests/               单元测试
```

## 测试

```bash
python -m unittest discover -s tests -v
```

## 引用

论文正在投稿。接收后请引用：

> 彭圣佑, 唐志. 尼氏染色深染面积定量软件 NisslQuant 的研制与验证[J]. （拟投《解剖学杂志》，投稿中）

仓库本身可引用 `CITATION.cff`。

## 致谢

感谢唐志教授（广东医科大学公共卫生学院）在课题设计与组织学切片方面给予的指导与支持。
软件由彭圣佑独立开发，著作权归彭圣佑所有。

## 许可

MIT License，见 [LICENSE](LICENSE)。

## 数据可用性

仓库不包含真实动物图像。`examples/demo_nissl.png` 由 `examples/make_demo.py` 程序化合成，
不含任何实验数据。原始图像与逐张结果的可用性以论文的数据可用性声明为准。

---

## English

NisslQuant quantifies the dark-stained area fraction in Nissl-stained histological sections using
dual-reference optical-density calibration, multi-scale density decomposition, and a reference-anchored
midpoint threshold. The threshold is placed at the midpoint between the light and dark reference regions,
so that it can be checked against two histological landmarks; the tool also reports a threshold-position
sensitivity range (0.4/0.5/0.6), a 95% confidence interval and a four-level quality grade for every image.

Install with `pip install -r requirements.txt`, run `python main.py` for the GUI, or download the standalone
Windows package `dist/NisslQuant_v1.20.0_win64.zip`. A synthetic demo is provided under `examples/`.
A detailed Chinese user guide (with screenshots) is in `docs/使用说明.md`; a full changelog is in `CHANGELOG.md`.

Licensed under MIT. The repository contains no animal data.
