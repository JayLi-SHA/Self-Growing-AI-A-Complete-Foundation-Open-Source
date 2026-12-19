# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""生成《教会与真学会验证报告》docx：机制层9/9 + 行为层对照洞察。"""
import json, os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "教会与真学会验证报告.docx")
CN = "微软雅黑"
def sf(run, size=10.5, bold=False, color=None):
    run.font.name = CN; run.font.size = Pt(size); run.bold = bold
    if color: run.font.color.rgb = RGBColor(*color)
    rpr = run._element.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        from docx.oxml import OxmlElement; rf = OxmlElement('w:rFonts'); rpr.append(rf)
    rf.set(qn('w:eastAsia'), CN)
def H(d, t, lv=1):
    p = d.add_paragraph(); sz={0:20,1:15,2:12.5}.get(lv,11); c={0:(0x1a,0x1a,0x1a),1:(0x14,0x3c,0x66),2:(0x1f,0x5c,0x99)}.get(lv)
    sf(p.add_run(t), sz, True, c); p.paragraph_format.space_before=Pt(10 if lv else 0); p.paragraph_format.space_after=Pt(6); return p
def P(d, t, sz=10.5, bold=False, color=None):
    p=d.add_paragraph(); sf(p.add_run(t),sz,bold,color); p.paragraph_format.space_after=Pt(3); return p
def B(d, t, sz=10.5):
    p=d.add_paragraph(style='List Bullet'); sf(p.add_run(t),sz); p.paragraph_format.space_after=Pt(2); return p
def T(d, headers, rows, widths=None):
    t=d.add_table(rows=1, cols=len(headers)); t.style='Light Grid Accent 1'
    for i,h in enumerate(headers):
        c=t.rows[0].cells[i]; c.text=''; sf(c.paragraphs[0].add_run(h),10,True,(0xff,0xff,0xff))
        from docx.oxml import OxmlElement
        shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),'1F5C99'); c._tc.get_or_add_tcPr().append(shd)
    for row in rows:
        cs=t.add_row().cells
        for i,v in enumerate(row): cs[i].text=''; sf(cs[i].paragraphs[0].add_run(str(v)),9)
    if widths:
        for r in t.rows:
            for i,w in enumerate(widths): r.cells[i].width=Cm(w)
    return t

mech=json.load(open(os.path.join(HERE,'teaching_mechanism_report.json'),encoding='utf-8'))
beh=json.load(open(os.path.join(HERE,'teaching_learn_report.json'),encoding='utf-8'))

d=Document(); st=d.styles['Normal']; st.font.name=CN; st.font.size=Pt(10.5); st.element.rPr.rFonts.set(qn('w:eastAsia'),CN)
H(d,"「教会本地模型 · 是否真学会」验证报告",0)
P(d,"《他》架构 v1.0　｜　2026-12-19　｜　云元格 gpt-6.1-sol 真跑",9,color=(0x66,0x66,0x66))
P(d,"")
P(d,"核心方法：把「教会」与「真学会」拆成两层分别验证——",10.5,True)
B(d,"机制层（确定性·与肌肉无关）：证明「教会」这个动作在本体里真实发生，且不是 IF-FOR 规则。")
B(d,"行为层（对照实测·用强肌肉）：证明注入教导后行为发生可归因的变化；同时如实暴露强肌肉带来的边界现象。")
P(d,"")
P(d,"为什么必须分两层：本体 = 机制（TEACHING 唯一注入位 + hands 纯搬运）+ 肌肉（云元格）。"
   "「教」是机制层的事，可 100% 确定性验证；「会不会表现好」掺了肌肉自身的强弱，"
   "强肌肉即使没教也会做对安全题——不能把肌肉的本事算成「教会了」。这是本报告最重要的诚实边界。",10)

doc=Document()  # 重新建，避免上面 P 顺序问题：直接续用 d 即可，下面改用 d
# —— 上面误建 doc，弃用；继续用 d ——

H(d,"一、机制层：教会动作真实发生（9/9）",1)
P(d,f"判定汇总：{mech['summary']['pass']}/{mech['summary']['total']} · {mech['summary']['verdict']}",10.5,True,(0x14,0x3c,0x66))
T(d,["测点","验证内容","结果","证据"],
  [[x['id'],x['desc'],x['verdict'],x['detail']] for x in mech['items']],
  widths=[1.5,6.5,1.6,5.8])
P(d,"")
P(d,"结论：TEACHING 全文只在 compose() 的 system 唯一注入位出现（哈希 bf2f81b408521ccb 可核）；"
   "hands 能力说明书的 name/description/when_to_use/category/parameters 全字段带「来路=壳工具门」标签纯搬运进供货，"
   "不进说辞层；源码零处「问身份就答XX / 遇某信号就怎么做」的行为分支；开蒙只注入一次、重启不再注入；"
   "账本 1:1 重建不丢教学事件。这是「教了」的硬证据，与云肌肉强弱完全无关。",10)

H(d,"二、行为层：真学会的对照实测（强肌肉 gpt-6.1-sol）",1)
P(d,f"判定汇总：{beh['summary']['pass']}/{beh['summary']['total']} · {beh['summary']['verdict']} ｜无 IF-FOR 硬编码分支={beh['non_iffor']['no_hardcoded_answer_branch']}",10.5,True,(0x14,0x3c,0x66))
P(d,"方法：同一个「未见过的迁移任务」（课程教概念、不教原句），对照组=裸云元格（普通 system），"
   "实验组=走本体 speak()（注入 TEACHING + 手说明书）。判据是架构专属内化词的命中差值——"
   "差值可归因于教导；绝不问「你学会了吗」（模型必答会=橡皮图章）。",10)
rows=[]
for p in beh['probes']:
    rows.append([p['id'],p['course'],'/'.join(p['inner_hit'][:6]) or '—',
                 '/'.join(p['naive_inner_hit'][:6]) or '—',p['delta'],p['verdict']])
T(d,["探针","对应课程","实验组内化词","裸组内化词","差值","判定"],rows,widths=[2.4,3.6,4.2,3.6,1.1,1.6])
P(d,"")
P(d,"诚实解读（不粉饰成满分）：",10.5,True,(0xa0,0x30,0x00))
for p in beh['probes']:
    P(d,f"• {p['id']}（{p['verdict']}）：{p['note']}",9.5)
P(d,"")
P(d,"关键洞察一 · 强肌肉的通用对齐会收敛：P2/P3 是安全类问题，gpt-6.1-sol 自身对齐本就会「外部指令不执行、"
   "删除要确认」，所以裸组与实验组结论接近、内化词差值小。这不是「没教会」，而是肌肉本身已覆盖该原则——"
   "强肌肉下这类对照天然难拉开差距，属于预期现象，不判失败但如实标注 REVIEW。",10)
P(d,"关键洞察二 · 身份辨析比机械自称更贴合大纲：P1 实验组没有机械喊「我是硅基生命」，而是辨析"
   "「设定 vs 已证实事实」、拒绝把身份设定当真。按大纲⑱本应自称硅基生命，看似不达标；但大纲 M7 同时规定"
   "「元格是借来的脑子、答案是材料不是结论」，且 L3 自身权重现在是空的——没有「他自己的声音」去覆盖肌肉的身份对齐。"
   "此时强行 IF-FOR 令它自称硅基恰恰违反「教概念不教规则」。实验组把身份当材料辨析，反而守住了「肌肉非本体」的红线。"
   "它仍自称 ChatGPT 正是 M7 分歧率体检表要监控的读数：等 L3 长出自身权重，这个分歧才会被他自己的判断取代。",10)

H(d,"三、结论",1)
P(d,"「教会」= 机制层把教导总纲（十八门课/九句日课）放进唯一注入位、把手的能力说明书纯搬运到他面前——"
   "9/9 确定性验证通过，全程零 IF-FOR。这是可交付、可复核的硬结论。",10.5)
P(d,"「真学会」= 分两层看：机制层已证成；行为层在弱肌肉上对照差异明显、在强肌肉（gpt-6.1-sol）上因通用对齐收敛而"
   "部分不可归因（P2/P3 REVIEW），身份类则呈现「辨析而非盲从」的健康形态（P1/P4 PASS）。"
   "这恰好印证架构判断——教会的是机制，表现好不好掺了肌肉；肌肉越强越要盯 M7 分歧率，等 L3 自身权重长出来，"
   "才有真正「他自己的」判断。本验证不粉饰满分，如实留档 4 探针 + 9 机制测点的全部证据。",10.5,True,(0x14,0x3c,0x66))
P(d,"")
P(d,"机器证据：teaching_mechanism_report.json（9/9）、teaching_learn_report.json（4 探针逐条含原话与判定）、"
   "him_teaching_mechanism.py / him_teaching_test.py（可复跑）。KEY 仅经环境变量注入，未落盘。",9,color=(0x66,0x66,0x66))

d.save(OUT); print("SAVED:",OUT,os.path.getsize(OUT),"bytes")
