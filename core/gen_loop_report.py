# -*- coding: utf-8 -*-
"""生成《守环测试报告》——对齐颗粒度后的终点框架验证。"""
import json, os
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn

def cn(run, size=10, bold=False, color=None, name="微软雅黑"):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    if bold: run.font.bold = True
    if color: run.font.color.rgb = RGBColor(*color)

def setup(doc):
    st = doc.styles["Normal"]
    st.font.name = "微软雅黑"; st.font.size = Pt(10)
    st._element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")

def p(doc, text, size=10, bold=False, color=None, after=5):
    par = doc.add_paragraph()
    cn(par.add_run(text), size=size, bold=bold, color=color)
    par.paragraph_format.space_after = Pt(after)
    return par

def heading(doc, text, lvl=1):
    doc.add_heading(text, level=lvl)

def table(doc, headers, rows):
    t = doc.add_table(rows=1, cols=len(headers)); t.style = "Light Grid Accent 1"
    for c, h in zip(t.rows[0].cells, headers):
        c.text = ""; cn(c.paragraphs[0].add_run(h), size=9, bold=True)
    for row in rows:
        cells = t.add_row().cells
        for cell, v in zip(cells, row):
            cell.text = ""; cn(cell.paragraphs[0].add_run(str(v)), size=9)
    return t

base = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(base, "loop_test_report.json"), encoding="utf-8"))
s = data["summary"]

d = Document(); setup(d)
par = d.add_paragraph(); par.style = d.styles["Title"]
cn(par.add_run("守环测试报告 · 终点框架"), size=20, bold=True)
p(d, "「他」架构 · 对齐颗粒度后重排 · 认知闭环证伪检查 · 2026-12-19", size=9, color=(110,110,110))
p(d, "框架定死·部件可迭代·PC最小身体·双成长轴。测试性质从「功能点计数」升级为「终点框架守环 + 双成长轴机制」；"
     "每条测点带大纲出处，随跑随改即作废。", size=9, color=(90,90,90), after=10)

heading(d, "一、总判定", 1)
p(d, f"PASS={s['PASS']}  FAIL={s['FAIL']}  NOTE={s['NOTE']}  ｜{s['verdict']}", bold=True)
p(d, "本体全量回归 him_v10_test_master.py：97 PASS / 0 FAIL / 3 LOCAL / 2 NOTE（全绿）。"
     "真模型端到端：CellOllama、stub=False、hands=1、回答为真 token。三文件语法 AST 校验通过。", size=9)

heading(d, "二、为什么要重排测试", 1)
p(d, "对齐颗粒度后确认：认知闭环只是对「AI 到底是什么」的认知闭环；架构从第一天起就是闭环的，是认知的落地。"
     "终点可被前置预判——起点（被动为体/主动长出/记录无裁量/决策不写码/代价进损失面）已把终点锁死。")
p(d, "因此测试不再是数功能点，而是证伪这个闭环：任何机制只要偏离唯一终点（记忆外挂 wiki、决策写码、回写原始流、"
     "关掉后台本体），就是在破环。守环测试按此组织为五组。")

heading(d, "三、五组测点与大纲出处", 1)
table(d, ["组", "主题", "测点数", "核心出处"],
      [["A", "守环不变量", "7", "清单3/4·拍板3/4/58·清单12·本质区别8"],
       ["B", "13器官规格·四色标签", "19", "清单1-13·拍板59·本质区别14/18"],
       ["C", "三身同台复杂同步", "9", "拍板47/52/53/56/60"],
       ["D", "教导留门", "4", "拍板59·本质区别14·通则一"],
       ["E", "双成长轴·身体接口", "11", "拍板7/36/38/61/63/99·清单1"]])

heading(d, "四、本轮改造：生命监测系统接入接口（被动成长轴留口）", 1)
p(d, "边界（作者裁定）：目前只有 PC，无钱造机器人身体部件；能力不够处留接口，那是功能层的事，届时接入生命监测系统即可。框架不换。")
p(d, "落地（本体 him_v10.py 新增 BodyBus，属【码】被动机制，不碰【长】）：", bold=True)
p(d, "1. 部件注册制：PC 最小身体装 负载/内存 两个在场部件；温度/电量读不到即自动缺席，不报错不写账——印证拍板63「硬件上限非必要部件，缺了也能启动」。")
p(d, "2. 读数直连：tick() 把部件读数只做量纲归一后 set_state 直连损失面，不做语义解读；该不该痛由 Loss 物理阈值终审（拍板61）。")
p(d, "3. 扩列即扩维：attach_external(name, reader) 接新部件即扩一列维度（身体长一块，矩阵扩一维·拍板99）；detach 可拔除。")
p(d, "4. 恒运行留口：start_loop() 提供并行连续自动同步，由壳/桥接决定何时开，不在本体擅自启动。")
p(d, "桥接层 him_bridge.py 新增 GET/POST /him/body：查维度、采集一拍、接入/拔除部件——未来生命监测系统的接入点，框架不变。")

heading(d, "五、真跑逐条结果", 1)
groups = {}
for it in data["items"]:
    groups.setdefault(it["group"], []).append(it)
for g in ["A", "B", "C", "D", "E"]:
    heading(d, f"{g} 组", 2)
    rows = [[i["name"], i["大纲出处"], i["result"]] for i in groups.get(g, [])]
    table(d, ["测点", "大纲出处", "结果"], rows)

heading(d, "六、边界与未决", 1)
p(d, "1. L3 自身权重（阶段9 MoE持续训练）为缓开留口，属主动成长轴的后续迭代，不在本轮守环范围——守环测的是「框架守没守住」，不是「训练有没有跑完」。")
p(d, "2. 机器人身体部件/生命监测系统当前未接（无硬件），接口已就绪；接入即扩列，不改框架。")
p(d, "3. 元格卸载门留着（拍板55），分歧率进 GUI 体检表走人工观察，不设代码判据。")
p(d, "4. 机器证据：loop_test_report.json（50测点逐条） + master_v10_report.json（97项全量回归）。", size=9, color=(90,90,90))

out = "C:/Users/Administrator/Desktop/AI/守环测试报告_终点框架.docx"
d.save(out)
print("SAVED", out)
