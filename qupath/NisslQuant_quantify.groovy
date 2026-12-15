/**
 * 在 QuPath 中一键调用 NisslQuant。
 *
 * 前提：
 * - 已画一个区域 Annotation 作为 ROI（分类名任意，建议 "ROI"）
 * - 已画点 Annotation 作为参考区：分类名含 "Light"/"浅" 与 "Dark"/"深"
 * - NisslQuant.exe 的路径通过脚本参数传入：
 *     QuPath script NisslQuant_quantify.groovy --args "D:/NisslQuant/NisslQuant.exe"
 *
 * 脚本会：
 * 1. 取 ROI 多边形与两类参考点，写临时 job.json；
 * 2. 调用 NisslQuant.exe --job ... --out ...；
 * 3. 把 DAF、95%CI、阈值与敏感性写回 ROI 的 measurements；
 * 4. 在日志里打印结果。
 */
import java.util.Locale

def exePath = (args != null && args.length > 0) ? args[0] : "NisslQuant.exe"
def exe = new File(exePath)
if (!exe.exists() && !exePath.equals("NisslQuant.exe")) {
    println "NisslQuant executable not found: " + exePath
    return
}

def anns = getAnnotationObjects()
def roiObj = anns.find { it.getROI() != null && it.getROI().isArea() }
def lightObjs = anns.findAll {
    it.getROI() != null && it.getROI().isPoint() &&
    (it.getPathClass()?.getName()?.toLowerCase()?.contains("light") ||
     it.getPathClass()?.getName()?.contains("浅"))
}
def darkObjs = anns.findAll {
    it.getROI() != null && it.getROI().isPoint() &&
    (it.getPathClass()?.getName()?.toLowerCase()?.contains("dark") ||
     it.getPathClass()?.getName()?.contains("深"))
}
if (roiObj == null) { println "No area annotation (ROI) found."; return }
if (lightObjs.isEmpty() || darkObjs.isEmpty()) {
    println "Need at least one Light reference and one Dark reference point annotation."
    return
}

def imagePath = getCurrentServer().getMetadata().getPath()
def code = getProjectEntry()?.getImageName() ?: new File(imagePath).getName()

def esc = { s -> s.replace("\\", "\\\\").replace("\"", "\\\"") }
def num = { v -> String.format(Locale.US, "%.4f", v as double) }

def pts = roiObj.getROI().getPolygonPoints()
def sb = new StringBuilder()
sb.append("{\"image\":\"").append(esc(imagePath)).append("\",")
sb.append("\"code\":\"").append(esc(code)).append("\",")
sb.append("\"polygon\":[")
for (int i = 0; i < pts.x.size(); i++) {
    if (i > 0) sb.append(",")
    sb.append("[").append(num(pts.x[i])).append(",").append(num(pts.y[i])).append("]")
}
sb.append("],\"light_pts\":[")
lightObjs.eachWithIndex { o, i ->
    if (i > 0) sb.append(",")
    sb.append("[").append(num(o.getROI().getCentroidX())).append(",")
      .append(num(o.getROI().getCentroidY())).append("]")
}
sb.append("],\"dark_pts\":[")
darkObjs.eachWithIndex { o, i ->
    if (i > 0) sb.append(",")
    sb.append("[").append(num(o.getROI().getCentroidX())).append(",")
      .append(num(o.getROI().getCentroidY())).append("]")
}
sb.append("],\"params\":{}}")

def job = File.createTempFile("nisslquant_job", ".json")
job.write(sb.toString(), "UTF-8")
def out = new File(job.getParentFile(), job.getName().replace(".json", ".result.json"))

def pb = new ProcessBuilder(exePath, "--job", job.getAbsolutePath(), "--out", out.getAbsolutePath())
pb.redirectErrorStream(true)
def t0 = System.currentTimeMillis()
def proc = pb.start()
def log = proc.getInputStream().getText("UTF-8")
int exit = proc.waitFor()
long ms = System.currentTimeMillis() - t0

if (!out.exists()) {
    println "NisslQuant failed (exit " + exit + "): " + log
    return
}
def txt = out.getText("UTF-8")

def grab = { pattern ->
    def m = (txt =~ pattern)
    return m.find() ? (m.group(1) as double) : Double.NaN
}
def daf = grab(/"daf_pct":\s*([0-9.]+)/)
def ciLow = grab(/"ci_low":\s*([0-9.]+)/)
def ciHigh = grab(/"ci_high":\s*([0-9.]+)/)
def tau = grab(/"tau_int":\s*([0-9.]+)/)
def sLow = grab(/"daf_tau_low":\s*([0-9.]+)/)
def sMid = grab(/"daf_tau_mid":\s*([0-9.]+)/)
def sHigh = grab(/"daf_tau_high":\s*([0-9.]+)/)
def grade = (txt =~ /"qc_grade":\s*"([^"]*)"/).with { it.find() ? it.group(1) : "" }

def ml = roiObj.getMeasurementList()
def put = { key, value ->
    try { ml.put(key, value as double) }
    catch (MissingMethodException e) { ml.putMeasurement(key, value as double) }
}
put("NisslQuant DAF%", daf)
put("NisslQuant CI low", ciLow)
put("NisslQuant CI high", ciHigh)
put("NisslQuant tau R", tau)
put("NisslQuant DAF low", sLow)
put("NisslQuant DAF mid", sMid)
put("NisslQuant DAF high", sHigh)
ml.close()
fireHierarchyUpdate()

println String.format(Locale.US,
    "NisslQuant: DAF=%.2f%% (95%%CI %.2f-%.2f), tau=%.1f, sensitivity %.2f/%.2f/%.2f, QC=%s, %d ms",
    daf, ciLow, ciHigh, tau, sLow, sMid, sHigh, grade, ms)
