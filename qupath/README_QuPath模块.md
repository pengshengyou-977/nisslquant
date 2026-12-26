# NisslQuant × QuPath 互操作模块

这个目录放的是 QuPath 侧的桥接脚本。目标不是让 NisslQuant 取代 QuPath，而是让 QuPath 负责
全切片浏览与标注，NisslQuant 负责“可复核的尼氏深染定量”。

## 零、一键脚本（推荐）

1. 按下面“一”的约定画好 ROI 与参考点；
2. 在 QuPath 中运行：
   `QuPath script NisslQuant_quantify.groovy --args "D:/NisslQuant/NisslQuant.exe"`
3. 脚本会调用 NisslQuant，把 DAF、95%CI、阈值与敏感性写回 ROI 的 measurements。

下面的 GeoJSON 往返方式适合需要留档或批量处理的场景。

## 一、在 QuPath 里标注

1. 打开图像；
2. 沿颗粒层画一个 **Annotation**，把分类名设为 `ROI`；
3. 用 **Point** 标注浅染参考区 1–3 处，分类名设为 `Light reference`；
4. 用 **Point** 标注深染参考区 1–3 处，分类名设为 `Dark reference`；
5. 选中这些对象（或不选，脚本会导出全部 Annotation）。

分类名可以在 QuPath 的 “Set classification” 里新建；名称不必完全一致，
NisslQuant 只识别包含 `light` / `dark`（或“浅”“深”）的分类名。

## 二、导出 GeoJSON

在 QuPath 中运行：

```groovy
QuPath script export_annotations.groovy --args "D:/out/S001.geojson"
```

不指定路径时，会写在图像同目录，文件名加 `_annotations.geojson`。

## 三、导入 NisslQuant 计算

1. 在 NisslQuant 中打开**同一张原始图像**；
2. 菜单 `文件 → 导入标注 GeoJSON…`，选择上一步的文件；
3. ROI 与参考点会自动还原；
4. 点「计算」，得到 DAF、95%CI、阈值敏感性与质控；
5. 需要回传时，`文件 → 导出标注 GeoJSON…`，文件中会带上 `daf_pct`、`ci_low`、`ci_high`、
   `tau_int`、`tau_u`、`daf_tau_low/mid/high` 等测量值。

## 四、坐标约定

- GeoJSON 使用**图像像素坐标**，与 QuPath 的 GeoJSON 导出一致；
- 多边形首尾自动闭合；Point 直接作为参考点；
- NisslQuant 导出时写入 `image`、`code`、`measurements` 字段；QuPath 会忽略不认识的字段，
  几何与分类仍可正常读取。

## 五、适用边界

- 本模块只传递**几何与测量值**，不传递 QuPath 的像素分类器或对象层级；
- QuPath 的 Otsu、像素分类器结果不会自动变成 NisslQuant 的阈值；NisslQuant 仍按
  两参考中点计算，这是它的方法学立场；
- 若 QuPath 图像经过旋转/翻转，请确保 NisslQuant 打开的是同一方向的原图。

## 六、为什么这样分工

QuPath 的强项是 WSI、标注与浏览；NisslQuant 的强项是参考区校准、阈值敏感性、逐图不确定度
与尼氏专用质控。把两者接起来，用户可以在熟悉的 QuPath 界面里标注，把“怎么定阈、怎么报不确定度”
交给 NisslQuant，避免直接使用 QuPath 默认 Otsu 造成的严重高估。
