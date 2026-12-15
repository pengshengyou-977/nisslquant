/**
 * 把 QuPath 中的 ROI 与参考点导出为 GeoJSON，供 NisslQuant 导入。
 *
 * 用法（QuPath 0.7+）：
 *   QuPath script export_annotations.groovy --args "D:/out/S001.geojson"
 *
 * 约定：
 * - ROI 多边形：任意 Annotation，建议分类名设为 "ROI"
 * - 浅染参考点：Point Annotation，分类名设为 "Light reference"
 * - 深染参考点：Point Annotation，分类名设为 "Dark reference"
 *
 * 若未指定输出路径，则写在图像同目录、文件名后加 "_annotations.geojson"。
 */
import qupath.lib.io.PathIO

def outPath
if (args != null && args.length > 0) {
    outPath = args[0]
} else {
    def path = getCurrentServer().getMetadata().getPath()
    outPath = path.replaceAll(/(?i)\.(tif|tiff|jpg|jpeg|png|svs|ndpi)$/, "") + "_annotations.geojson"
}

def objs = getSelectedObjects()
if (objs == null || objs.isEmpty()) {
    objs = getAllObjects().findAll { it.isAnnotation() }
}
if (objs == null || objs.isEmpty()) {
    println "No annotations found. Draw an ROI and reference points first."
    return
}

PathIO.writeObjectsToGeoJson(objs, outPath)
println "Exported " + objs.size() + " annotations to " + outPath
