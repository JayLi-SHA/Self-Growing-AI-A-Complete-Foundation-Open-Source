# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""生成 全通道真机实测报告.docx，沿用项目样式。"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
REPORTS = os.path.join(ROOT, "reports")
os.makedirs(DOCS, exist_ok=True)
os.makedirs(REPORTS, exist_ok=True)
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

REPORT = os.path.join(REPORTS, "him_e2e_live_report.json")
OUT = os.path.join(DOCS, "全通道真机实测报告.docx")
d = json.load(open(REPORT, encoding="utf-8"))
doc = Document()

st = doc.styles["Normal"]
st.font.name = "Microsoft YaHei"
st.font.size = Pt(10.5)

def h1(t):
    p = doc.add_heading(t, level=1)
    return p

def h2(t):
    return doc.add_heading(t, level=2)

def para(t, bold=False, size=10.5):
    p = doc.add_paragraph()
    r = p.add_run(t)
    r.bold = bold
    r.font.size = Pt(size)
    return p

def table(headers, rows):
    tb = doc.add_table(rows=1, cols=len(headers))
    tb.style = "Light Grid Accent 1"
    for i, hd in enumerate(headers):
        tb.rows[0].cells[i].text = hd
    for row in rows:
        cells = tb.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = str(v)
    return tb

# 封面
t = doc.add_heading("他 Him · 全通道真机实测报告", level=0)
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sr = sub.add_run("OpenBuddy 壳 ↔ 本体桥接 · 真模型 gemma4:e4b · " + d["summary"]["at"][:19])
sr.font.size = Pt(9)
sr.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

h1("一、判定")
s = d["summary"]
para(f"PASS {s['PASS']} / FAIL {s['FAIL']} / 共 {s['TOTAL']} 项。真模型 gemma4:e4b（非 Stub）。",
     bold=True, size=12)
para("实测方式：用真实 HTTP 请求驱动 him_bridge 的全部端点（等效 GUI 点击），"
     "这是壳与本体的真实通信协议；对话通道走本地 Ollama 真模型。"
     "GUI 外壳仅为显示皮肤，负责对话窗与状态下拉。")

h1("二、桥接端点清单")
para("以下端点用于连接外壳、模型与生命监测。")
table(["外部接入", "桥接端点", "用途"],
      [
       ["外壳·对话", "POST /v1/chat/completions", "对话入口"],
       ["外壳工具能力", "tools[] → GET /him/capabilities", "能力目录"],
       ["本地模型", "--ollama", "本地模型接入"],
       ["生命监测(未来)", "POST /him/body", "身体读数接入"],
      ])

h1("三、18 项实测明细")
groups = {}
for it in d["items"]:
    groups.setdefault(it["group"], []).append(it)
gname = {"A": "A 健康与模型发现", "B": "B 对话主通道(真模型)", "C": "C 能力目录与行为流",
         "D": "D 被动叫醒/内省/分身", "E": "E 身体总线/生命监测接口", "F": "F 内部状态回读"}
for g in sorted(groups):
    h2(gname.get(g, g))
    rows = []
    for it in groups[g]:
        det = str(it["detail"])
        rows.append([it["name"], it["result"], det[:60]])
    table(["实测项", "结果", "证据"], rows)

h1("四、排查记录（按用户判据：碰到问题先怀疑代码写错）")
para("首跑 17/18，唯一 FAIL 是『行为流可下拉显示』——实测脚本把 by_lane 假设成 dict，"
     "而 ActivityStream.lanes() 实际返回 lane 名 list（实测值 ['内省','对话','工作']，行为流完全正常）。"
     "属测试脚本断言写错，非本体破环、非架构问题。修正断言后 18/18 全绿。")
para("另：Ollama 曾用 localhost 触发 IPv6 静默降级，桥接已统一 127.0.0.1；"
     "CUDA v13/RTX5060Ti 下 llama-server exit 5，启动器统一 CPU 模式（CUDA_VISIBLE_DEVICES=-1）。")

h1("五、一键启动与 GUI 配置")
para("桌面快捷方式：启动他.lnk / START-HIM.bat / AI 文件夹内 启动他.bat。")
para("OpenBuddy 配置：设置→模型→自定义 provider：Base URL=http://127.0.0.1:11436/v1，"
     "API Key=任意，模型ID=him。详见《壳接入配置说明.md》。")
para("GUI 构建状态：pnpm install 因 npmjs.org 的 expo/react-native 移动依赖 ECONNRESET 反复重试失败；"
     "已切国内镜像重试。若 GUI 仍不可构建，不影响本体桥接层的全通道实测（二者协议一致）。",
     bold=True)

h1("六、边界（按用户裁定不纳入本轮）")
para("L3 训练口缓开；完整生命监测系统未接(POST /him/body 接口就绪)；模型切换口保留。")

doc.save(OUT)
print("已生成:", OUT)
