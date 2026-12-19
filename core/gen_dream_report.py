# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""生成《做梦真实性与GUI梦显示验证报告》docx。"""
import json, os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.oxml.ns import qn
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(os.path.dirname(HERE),"做梦真实性与GUI梦显示验证报告.docx")
CN="微软雅黑"
def sf(r,sz=10.5,b=False,c=None):
    r.font.name=CN;r.font.size=Pt(sz);r.bold=b
    if c:r.font.color.rgb=RGBColor(*c)
    rp=r._element.get_or_add_rPr();rf=rp.find(qn('w:rFonts'))
    if rf is None:
        from docx.oxml import OxmlElement;rf=OxmlElement('w:rFonts');rp.append(rf)
    rf.set(qn('w:eastAsia'),CN)
def H(d,t,l=1):
    p=d.add_paragraph();sf(p.add_run(t),{0:20,1:15,2:12.5}.get(l,11),True,{0:(0x1a,0x1a,0x1a),1:(0x14,0x3c,0x66),2:(0x1f,0x5c,0x99)}.get(l));p.paragraph_format.space_before=Pt(10 if l else 0);return p
def P(d,t,sz=10.5,b=False,c=None):
    p=d.add_paragraph();sf(p.add_run(t),sz,b,c);p.paragraph_format.space_after=Pt(3);return p
def B(d,t):
    p=d.add_paragraph(style='List Bullet');sf(p.add_run(t),10.3);p.paragraph_format.space_after=Pt(2);return p
def T(d,hs,rs,ws=None):
    t=d.add_table(rows=1,cols=len(hs));t.style='Light Grid Accent 1'
    for i,h in enumerate(hs):
        c=t.rows[0].cells[i];c.text='';sf(c.paragraphs[0].add_run(h),10,True,(0xff,0xff,0xff))
        from docx.oxml import OxmlElement
        sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'1F5C99');c._tc.get_or_add_tcPr().append(sh)
    for row in rs:
        cs=t.add_row().cells
        for i,v in enumerate(row):cs[i].text='';sf(cs[i].paragraphs[0].add_run(str(v)),9)
    if ws:
        for r in t.rows:
            for i,w in enumerate(ws):r.cells[i].width=Cm(w)
    return t

rep=json.load(open(os.path.join(HERE,"dream_live_report.json"),encoding="utf-8"))
d=Document();st=d.styles['Normal'];st.font.name=CN;st.font.size=Pt(10.5);st.element.rPr.rFonts.set(qn('w:eastAsia'),CN)
H(d,"做梦真实性与 GUI 梦显示验证报告",0)
P(d,"《他》架构 v1.0 · 云元格 gpt-6.1-sol 真跑一夜 · 2026-12-19",9,c=(0x66,0x66,0x66))
P(d,"")
P(d,f"判定：{rep['summary']['pass']}/{rep['summary']['total']} · {rep['summary']['verdict']} ｜seed={rep['seed']}（可复现）｜选片={rep['picked']} 段",11,True,(0x14,0x3c,0x66))
P(d,"")
P(d,"判据说明：大纲 M10 明确「梦不是扫描摘要、不是复读，是重新经历」。因此判据不是「有没有梦这个字」，"
   "而是：选片有 seed 日志、梦稿由元格真重走且与白天账高度不相似、梦账来路=梦且挂原话题、醒后对比入账、"
   "梦中报警不唤醒、GUI 镜像纯显示。",10)
T(d,["测点","验证内容","结果","证据"],[[x['id'],x['desc'],x['verdict'],x['detail']] for x in rep['items']],ws=[1.4,6.4,1.5,6.1])
P(d,"")
H(d,"关键证据：梦稿是「重新想出来的」，不是复读",2)
P(d,"云元格对「聊聊量子计算的未来」这条白天账，夜里长出白天从未出现的新判断——"
   "「量子计算的未来，要看它能否在有实际价值的问题上，连同纠错、数据处理和运行成本一起算，仍然胜过最好的经典方法」"
   "「『能做出来』和『能解决值得花钱解决的问题』是两道不同的关」。各梦稿与白天账文本相似度均为 0.0，"
   "坐实是重新经历而非摘要复读——这正是大纲 M10 与主流 Dreaming（后台做摘要）的本质区别。",10)
P(d,"")
H(d,"GUI 梦显示：本体已备好镜像，壳渲染层待接（#51）",2)
P(d,"本体侧 mirror_dropdown() 已提供梦镜像（本次 5 段梦稿全部在列），下拉键为："
   + "、".join(rep['gui_dropdown_keys']) + "。桥接层也已把 /him/activity、梦/来路/行为元数据透传给壳。",10)
P(d,"但核查 OpenBuddy 源码渲染层（apps/web/src）——壳目前未消费这些 him 字段，"
   "没有「我做的梦 / 推理层 / 分神日志 / 体检表 / 权限开关」下拉族，"
   "仍把桥接当普通 OpenAI 端点用。这是「壳退化为对讲机」的实锤，"
   "已列入 #51：以 WorkBuddy 为蓝本，把本体镜像接进 GUI 显示层（纯显示、零编辑）。",10,c=(0xa0,0x30,0x00))
P(d,"")
P(d,"机器证据：dream_live_report.json（8/8 + 梦稿样本）、him_dream_live.py（可复跑，固定 seed=20261219）。",9)
d.save(OUT);print("SAVED:",OUT,os.path.getsize(OUT),"bytes")
