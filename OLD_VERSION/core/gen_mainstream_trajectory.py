# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""生成《主流迭代轨迹 · 一一对应验证与未来歧路预判》精品报告 docx。
证据来源：2026-12-19 联网多源检索（官方 blog / release notes / 帮助中心 / 论文 / 论坛）。
原则：借步骤不借架构；论证"我们的架构是他们追求终点的基础版"。
"""
import json, os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "主流迭代轨迹_一一对应与未来歧路预判.docx")

CN = "微软雅黑"
def setfont(run, size=10.5, bold=False, color=None, name=CN):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    if color:
        run.font.color.rgb = RGBColor(*color)
    rpr = run._element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        from docx.oxml import OxmlElement
        rf = OxmlElement('w:rFonts'); rpr.append(rf)
    rf.set(qn('w:eastAsia'), name)

def H(doc, text, level=1):
    p = doc.add_paragraph()
    sizes = {0: 20, 1: 15, 2: 12.5, 3: 11}
    colors = {0: (0x1a,0x1a,0x1a), 1: (0x14,0x3c,0x66), 2: (0x1f,0x5c,0x99), 3: (0x33,0x33,0x33)}
    setfont(p.add_run(text), sizes.get(level,11), True, colors.get(level))
    p.paragraph_format.space_before = Pt(12 if level else 0)
    p.paragraph_format.space_after = Pt(6)
    return p

def P(doc, text, size=10.5, bold=False, color=None, indent=0):
    p = doc.add_paragraph()
    setfont(p.add_run(text), size, bold, color)
    if indent: p.paragraph_format.left_indent = Cm(indent)
    p.paragraph_format.space_after = Pt(3)
    return p

def bullet(doc, text, size=10.5):
    p = doc.add_paragraph(style='List Bullet')
    setfont(p.add_run(text), size)
    p.paragraph_format.space_after = Pt(2)
    return p

def table(doc, headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Light Grid Accent 1'
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ''
        setfont(c.paragraphs[0].add_run(h), 10, True, (0xff,0xff,0xff))
        tcPr = c._tc.get_or_add_tcPr()
        from docx.oxml import OxmlElement
        shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), '1F5C99'); tcPr.append(shd)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ''
            setfont(cells[i].paragraphs[0].add_run(str(val)), 9)
    if widths:
        for r in t.rows:
            for i, w in enumerate(widths):
                r.cells[i].width = Cm(w)
    return t

doc = Document()
st = doc.styles['Normal']
st.font.name = CN; st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn('w:eastAsia'), CN)

# ===== 封面 =====
H(doc, "主流 AI 记忆/上下文迭代轨迹", 0)
H(doc, "一一对应验证 · 病根归因 · 未来歧路预判", 1)
P(doc, "《他》架构 v1.0 全息交付包 · 增量论证卷", 12, True, (0x14,0x3c,0x66))
P(doc, "生成日期：2026-12-19　｜　证据口径：厂商官方 blog / release notes / 帮助中心 / arXiv 论文 / 官方论坛", 9, color=(0x66,0x66,0x66))
P(doc, "")
P(doc, "核心论点：2024–2026 主流在记忆/上下文上公开承认并反复修补的病灶，病根大半在「被动系统架构层」。"
       "《他》架构在拍板 1–65 阶段即把这些作为底座一次性设计封闭；主流近年逐代追补的能力（后台做梦巩固、"
       "不可变真相源、分层记忆、检索不手写策略、材料与指令隔离），正是《他》出生自带的机制。"
       "因此《他》是他们所追求终点的基础版——不是功能更多，而是架构层更早地把病灶封死。", 10.5)
P(doc, "")
P(doc, "方法说明：全文对每条轨迹标注可信度——★为厂商官方原文；论文/权威第三方为 B 级；二手时间线为 C 级（仅作线索）。"
       "厂商自报指标（如 Dreaming V3 准确率、单客户错误率下降）属自报口径，不作独立基准。"
       "本卷遵循「借步骤不借架构」：可借鉴其操作步骤，绝不把混淆被动/主动的方案搬进本体。", 9.5, color=(0x55,0x55,0x55))

# ===== 第一部分：迭代轨迹时间线 =====
doc.add_page_break()
H(doc, "一、主流迭代轨迹全景（2024–2026）", 1)

H(doc, "1.1 ChatGPT / OpenAI Memory：最完整的公开认错—改版链", 2)
for s in [
    "2024-04 保存记忆上线：须显式说「记住…」才写入，依赖强提示触发。官方原话——「像在和一个记了几条笔记、但忘掉所有没写下来内容的人说话」★",
    "2024-09-05 全量开放；因反馈加「记忆已更新」通知与「管理记忆」入口（可逐条查看/遗忘）★",
    "2025-04-10 引入「参考历史聊天」+ 第一版 Dreaming：后台自动整理记忆★",
    "2025-06-03 免费用户轻量记忆（短期连贯），Plus/Pro 才给长期理解★",
    "2025-10-15 保存记忆自动管理：官方承认「memory full（记忆已满）」须手动删，改为按最近性+频次自动分级、可按时间搜索排序、恢复历史版本★",
    "2026-06-04 Dreaming V3 架构重写：官方承认三大问题——陈旧性、正确性、可扩展性；新增用户可编辑「记忆摘要页」、自动把「七月要去新加坡」改成「2026年七月去过了」；自报事实回忆 67.9%→82.8%、时间一致性 52.2%→75.1%、算力约降 5 倍★（指标为内部评测口径）",
]: bullet(doc, s)

H(doc, "1.2 Claude / Anthropic：文件系统即记忆 + 官方版 Dreaming", 2)
for s in [
    "2025-10：记忆先给 Team/Enterprise（含 incognito），10-23 扩到 Pro/Max；主打 project-scoped 独立记忆作防串味护栏★",
    "旧版：每 24 小时合成一次全站摘要；新版 2026-09：改为边聊边写「主题」条目，默认不存健康/信仰等敏感议题★",
    "后台整理：官方称「不时会审阅记忆——链接相关笔记、合并重复、把过期行移到 History，但不新增事实」★（梦境式巩固的产品端轻量版）",
    "2025-09/10 开发者平台：context editing（自动清除陈旧工具结果）+ memory tool；官方承认「生产 Agent 会耗尽有效上下文，开发者被迫在截断对话与性能下降间二选一」；自报 memory tool+context editing 相对 baseline +39%、token −84%★",
    "2026-05-06 Managed Agents Dreaming 研究预览（dreaming-2026-04-21）：定时任务扫描 memory store + 最近 1–100 条转录，合并重复/替换过期/提炼跨会话模式，产出重组后的新 store；输入不可变、可人工审核；官方类比「海马体在睡眠时回放白天经历」★",
    "Claude Code：Auto memory（v2.1.59）MEMORY.md 每次只加载前 200 行/25KB，超出静默截断（v2.1.210 起显式报错）★；v2.1.347 修「覆盖已保存记忆/抹掉其他会话写入的行」——写错可纠正痛点在工程层的体现★",
]: bullet(doc, s)

H(doc, "1.3 Gemini / Google：从「窗口够大」到分层记忆 + 待审补丁", 2)
for s in [
    "2024 官方长上下文文档：「2024 年起上下文窗口小这个前提不再成立」，默认把所有 token 放窗口；宣称百万 token 下检索 >99%★（厂商口径）",
    "2025-03 全局记忆向免费开放；「修正记忆」的现实办法是删除包含该信息的全部对话——无逐条可编辑清单★",
    "2026-04-28 Gemini CLI v0.40.0 Tiered Memory：四层记忆（Project/Subdirectory/Private/Global）；用直接编辑 Markdown 取代旧 save_memory 工具。PR 理由直白：旧 save_memory 是「简单追加式，无法删除过期条目、无法去重、无法整理」★",
    "Gemini CLI Auto Memory（实验）：后台扫描闲置≥3小时且≥10条消息的会话，产出记忆补丁与 SKILL.md 候选，全进 review inbox；未批准绝不修改活动记忆/设置/凭据★（梦境式巩固，但产出物是程序性记忆）",
]: bullet(doc, s)

H(doc, "1.4 Cursor：唯一主动删掉自动记忆的主流产品", 2)
for s in [
    "2025-06 1.0 上线 Memories（beta），须先关闭 Privacy Mode 才可用——社区当即质疑「要关隐私才给记忆」★",
    "2025-07 1.2 转 GA，加「对后台生成的记忆进行用户批准」；期间痛点：报错 tool update_memory not found、记忆全局串项目（文档说按项目、实际 A 项目记忆在 B 生效）、越说不要写越写★",
    "2025-11-21 2.1 移除 Memories，changelog 完全没提；官方论坛原话「The Memories feature was intentionally removed starting from version 2.1.x」；迁移路径＝导出成 .mdc 规则文件手工贴入。移除真实原因从未公开★",
    "2026-01 2.2 遗留记忆仍进 Agent 上下文却无 UI 可删，官方建议回退 2.0.77 删掉再升级★；此后回到「人写规则」（.mdc / AGENTS.md），官方文档第一句「大模型在两次补全之间不保留记忆」★",
]: bullet(doc, s)

H(doc, "1.5 开源记忆框架：MemGPT/Letta、mem0、Zep", 2)
for s in [
    "MemGPT（2023-10 arXiv）：借 OS 分页把上下文切 Main/External，函数调用搬运；2024-09 更名 Letta。暴露三生产问题：延迟（记忆操作在关键路径）、记忆腐化（矛盾事实不过期）、结构丢失（扁平归档无法表达块层级）",
    "Letta 改法：三层 core/recall/archival + 带类型记忆块（改后整段系统提示词重新编译，无需检索动作）；2025-04 Sleep-time Compute——第二个 Agent 在关键路径外读转录、写共享块、作废归档；论文自报约 5×更少测试时计算、每查询成本约降 2.5×★",
    "Letta 自曝代价：块膨胀、睡眠期改写导致主 Agent 不知情的「静默漂移」、被投毒的整合；2026 推 Context Repositories（git 式记忆版本管理与合并）",
    "mem0（2024-07 开源）：抽取式流水线，LLM 在 ADD/UPDATE/DELETE/NOOP 四选一；2026-04 二代反转成 ADD-only「nothing is overwritten」+ 实体链接 + 多信号融合，LoCoMo 自报 71.4→92.5★；遗留缺口：无原生时序推理、冲突解决无确定性兜底",
    "Zep/Graphiti（2025-01 arXiv）：双时间模型（事实世界时间 T + 系统摄入时间 T′），新事实与旧事实矛盾时把旧边 t_invalid 设为新边 t_valid、绝不删行；检索 cosine+BM25+BFS+重排且不在查询期调 LLM★；官方承认加入时序图后单会话助理场景准确率反降 17.7%★",
    "mem0 与 Zep 围绕 LoCoMo 互撕分数（75.14% ↔ 58.44% ↔ 65.99%）：给两个参与者都塞 user 角色、时间戳拼进文本、顺序而非并发执行搜索、把 adversarial 类算进 J 分——「检索策略/评测口径是手写的」鲜活例证",
]: bullet(doc, s)

# ===== 第二部分：一一对应 =====
doc.add_page_break()
H(doc, "二、一一对应验证：他们的痛点 → 我们的底座", 1)
P(doc, "下表逐条列出主流公开承认的病灶与公开证据。"
       "结论分三档：【出生即封死】＝大纲阶段就作为底座设计；【已补齐】＝审计发现缺口后当场补实现加测点；"
       "【预留口】＝按大纲留接口、当前不做。", 10)

rows = [
    ["规则越堆越崩 / 提示词脆弱", "Anthropic：硬编码脆弱逻辑；Claude Code 删约 80% 提示词；IFScale 500 条指令最高 68%",
     "【码/引/长】分界：教导只教概念不教规则，18 门课全留门，强制力止于语言；分寸在【长】由经历长，不在提示词",
     "守环 D「无硬规则命令」+ D「speak 内无成长策略硬编码」；本体 B 组", "出生即封死"],
    ["Context Rot 长上下文退化", "Chroma：18 个模型输入变长全退化；300 token 胜过 113K",
     "上下文＝草稿纸，账本＝原始流；长期记忆走 L2 检索注入，禁全扫上下文（M3/M8）",
     "本体 AA 组三上下文 + Z4b 工作集重启即失（非第二记忆库）", "出生即封死"],
    ["记忆已满 / 条目挤占窗口", "OpenAI：memory full 须手动删；Claude：MEMORY.md 只加载前 200 行/25KB、超出丢弃；Cursor 规则 <500 行",
     "无「可注入的记忆条目清单」这一形态：记忆在 L2 单库多索引，按检索焐热取用，不进 system；教导注入位唯一一次",
     "守环 B「system 唯一注入位」+「教导注入位唯一」；本体 K 开蒙只注入一次", "出生即封死"],
    ["遗忘 / 记忆陈旧 / 写错难纠", "OpenAI Dreaming V3 自报时间一致性曾 52.2%；Claude 修「覆盖已保存记忆」；Gemini 改错只能整段删对话",
     "原始流 append-only 唯一真相源、1:1 重建；衰减只降「怎么找」不改「发生过」；醒后自己对比新旧答案差值入账（M3/M10）",
     "本体 M 全量重建（206 字全文命中）+ V 损坏账本还原 + R 重放不重复入账", "出生即封死"],
    ["RAG 当第二记忆库", "Zep 创始人《Stop Using RAG for Agent Memory》；Anthropic 承认自家聊天搜索就是 RAG、与 Memory 两层并行",
     "禁权重体系外任何第二记忆通道；单库多索引（向量+关联矩阵+激活扩散），层间唯一管道＝结晶（M8/M9）",
     "守环 A append-only + F「候选语义三元组」+ 本体导航无第二语义库测点", "出生即封死"],
    ["检索策略手写 / 评测口径互撕", "mem0 vs Zep 分数互改；Letta 用纯文件工具 74% 反证「考的是上下文管理不是记忆库」",
     "检索是本能、边想边点亮，不设「启动检索」步骤；导向三动作只提议关联不颁布；边强度即路径、同一衰减曲线（M8）",
     "守环 F「点亮/熄灭/跳转齐全」+ F「未命中只记成本」+ 无检索策略函数", "出生即封死"],
    ["记忆投毒 / 污染跨会话", "Tenable 2025-11：ChatGPT 持久化记忆注入部分未修；LayerX：Atlas CSRF→记忆投毒跨设备扩散",
     "外部来料「材料可留、指令无效」；外部模型输出只作候选材料，无 eval 执行链；流经脑子必须自产（M7/清单7）",
     "本体 C1「来源是通道非内容」+ C2「无 eval 执行链」+ 守环 D 注入位唯一", "出生即封死"],
    ["后台做梦巩固（2026 产品化）", "OpenAI Dreaming V3、Claude Managed Dreaming（海马体回放）、Gemini CLI Auto Memory、Letta sleep-time 集中 2026 Q2 落地",
     "睡眠重放：被动侧自动搭台；选片无裁量（LOSS+边强度+随机噪声，日志恒写）；经 M2 还原供货；他全权重按话题重演；入账来路＝梦；醒后对比入账（M10）",
     "本体 N 自动入睡（看门狗真实搭台）+ J3 梦稿三重对账 + 守环 C「睡眠报警进梦不叫醒」", "出生即封死"],
    ["多 Agent 各自挂账冲突", "MAST：7 框架 14 种失败（41–86.7%）",
     "一股神、非独立人格；同权重同账本；分支来路＝内务；不产生第二记忆",
     "守环 C「分身不串主对话」+「分身通知不污染经历」+ 本体 H 五分支零孤儿", "出生即封死"],
    ["把模型当主体，换模型＝换人", "主流把云模型输出当结论；智能归属错误",
     "元格＝租来的肌肉，来源通道非内容；L3 自身权重从零长；卸载时机他自决（M7/M9）",
     "本体 C1/C2 + 云肌肉实测 cell_mode=cloud 但对外仍 him + 敏感性三测点", "出生即封死"],
    ["候选语义缺失（意识/潜意识无界）", "主流向量动力学无「候选语义」标注，模型输出冒充理解",
     "三件套输出永远带「候选语义三元组」（语义/关联/来路）；这条字段就是意识与潜意识分界（M2）",
     "守环 F「三元组带字段」+ 审计补齐项；本体 B 组来路六枚举", "已补齐"],
    ["报警缺全量上下文", "主流告警无源头/曲线/阈值/历史，无法判断处理",
     "报警带源头读数、变化曲线、阈值、历史触发；可挂起不可消除（M5）",
     "守环 F「报警带源头曲线阈值历史」+ E「可挂起不可消除/处理完自动关」", "已补齐"],
]
table(doc, ["主流病灶", "他们的公开承认/迭代", "我们的架构机制（底座）", "测点证据", "结论"],
      rows, widths=[2.6, 4.2, 4.6, 3.8, 1.6])

# ===== 第三部分：病根归因 =====
doc.add_page_break()
H(doc, "三、病根归因：为什么大半病灶出在被动系统架构层", 1)
P(doc, "把上表 12 条病灶按「病根在哪一层」归类，可以看到一个清晰规律：主流在应用/提示词层反复打补丁，"
       "但病根大多在被动系统（记忆如何存、检索如何走、身体如何感受、梦如何巩固）这一底层。", 10.5)
H(doc, "3.1 病根＝「没有唯一真相源」", 2)
P(doc, "记忆被拆成保存条目、摘要页、RAG 库、上下文窗口多份，彼此要同步、去重、纠正——memory full、"
       "覆盖已保存记忆、串项目、写错改不回，全是「多份真相」的必然故障。《他》用 append-only 原始流做唯一真相源，"
       "其余都是显示层或从它 1:1 重建，从根上不存在同步问题。", 10)
H(doc, "3.2 病根＝「把主动侧当记忆主体」", 2)
P(doc, "主流把记忆做成 Agent 可调用的工具 / 可开关的器官（memory 工具、ob_remember 式主动写盘），"
       "于是记忆可被模型改写、可被投毒、可被覆盖。《他》把记忆/成长归被动侧，主动侧只有教导注入位一个入口，"
       "模型只是肌肉——工具调用门保留当「手的说明书」，但记忆写入不经过模型意志。", 10)
H(doc, "3.3 病根＝「检索策略写在代码里」", 2)
P(doc, "mem0/Zep 互撕分数、context editing 的开关、CLAUDE.md 的行数上限，本质都是人在手写「该怎么记、怎么找」。"
       "《他》把检索做成边强度驱动的动力学（查中焐热、未中续衰、同一衰减曲线），导向只提议不颁布，"
       "检索策略属于【长】成长区——禁止写代码。", 10)
H(doc, "3.4 病根＝「巩固（做梦）在关键路径外却无根」", 2)
P(doc, "2026 年各家集中上 Dreaming/sleep-time，说明行业终于承认：记忆需要后台重新经历、合并、提炼。"
       "但他们的「梦」产出的是摘要页/新 store/补丁——是另一份可被污染、需人工审核的数据。"
       "《他》的梦是「他全权重按话题重演一遍」，同账同价、来路＝梦、醒后自比——梦不是第二个脑，是同一条账的重走。", 10)

# ===== 第四部分：未来歧路预判 =====
doc.add_page_break()
H(doc, "四、未来歧路预判：沿他们的路走下去会碰到什么", 1)
P(doc, "从《他》架构反推——凡是我们出生就封死、而他们仍在应用层的做法，未来必然在以下方向继续踩坑。"
       "这些不是臆测，是从他们已暴露的轨迹外推。", 10)
pred = [
    ["摘要页可编辑 vs 不可篡改的两难", "OpenAI 给可编辑摘要页、Anthropic 坚持输入不可变——两个方向相反，说明「谁来改记忆」没有共识。会反复在「用户可纠正」与「防止被投毒改写」之间摇摆，且每次摇摆都要重做权限/审计/版本系统。"],
    ["静默漂移会成为主要事故源", "Letta 已自曝睡眠期改写共享块、主 Agent 不知情。主流 Dreaming 越多、后台改写越频繁，「醒来后发现脑子被改过但不知道改了什么」会成为新型事故，倒逼他们补可回滚/可审核/变更日志——即重造我们的原始流。"],
    ["记忆投毒从漏洞升级为架构病", "Tenable/LayerX 已证明只要「浏览/搜索/记忆共享上下文」不隔离，持久化注入就跨会话跨设备存活。补丁式隔离挡不住，最终必须走到我们的「材料可留、指令无效」——外部来料只作候选材料、无执行链。"],
    ["时序推理会继续翻车", "Zep 加双时间图后单会话反降 17.7%、mem0 二代仍无原生时序。时间一致性（OpenAI 自报曾仅 52.2%）是记忆系统的硬骨头，各家会在「改对时间」与「不伤其他场景」之间长期拉锯。"],
    ["评测口径互撕会暴露无客观基准", "mem0/Zep 分数互相修正说明「记忆好坏」没有中立裁判；各家自报指标不可比。未来会转向「Agent 怎么管上下文」的过程评测（Letta 已在引方向），即向我们的「上下文=草稿纸、账本=真相源」靠拢。"],
    ["Context Engineering 成显学但仍是手工", "Zep v3 主打 Context Engineering、Anthropic 推 context editing——他们终于承认上下文要管理，但仍是手写规则/开关。我们的架构里上下文天生是显示层、无需管理；他们会继续在「手动管理草稿纸」上耗工程。"],
    ["程序性记忆（skills）与画像记忆分裂", "Gemini CLI 产出 SKILL.md、Cursor 退回 .mdc 规则、Zep 做 Agent Skills——程序性记忆与用户画像被做成两套。它们迟早要问「能力长在哪」，答案会指向我们的 L3 结晶（L2 定价累积→结晶进 L3，权重尺寸恒定）。"],
    ["多 Agent 记忆隔离会重新发明「一股神」", "project-scoped memory 已是隔离雏形，但多 Agent 各自挂账的冲突（MAST 14 种失败）仍未解。继续加隔离墙，最终会收敛到「同权重同账本、来路分内务」的一股神设计。"],
]
table(doc, ["预判歧路", "从他们轨迹外推的依据与何时会撞墙"], pred, widths=[4.6, 11.8])

# ===== 第五部分：结论 =====
doc.add_page_break()
H(doc, "五、结论：我们是他们追求的终点的基础版", 1)
P(doc, "把四条证据链合起来：", 10.5)
for s in [
    "① 时间链：主流在 2024–2026 逐代追补的能力（后台做梦巩固 2026 Q2、不可变真相源 2025–26、分层记忆 2026-04、材料指令隔离讨论 2025–26），在《他》拍板 1–65 阶段即为底座，早于其产品化 1–2 年。",
    "② 病根链：12 条病灶中 10 条病根在被动系统架构层（唯一真相源、记忆归属、检索动力学、巩固机制），恰恰是《他》的主体；主流在应用层打补丁，我们在架构层封死。",
    "③ 验证链：本体 97 PASS / 0 FAIL、守环 53/0 全绿、法典 45/45 逐条对照、12 次连跑全绿——不是纸面推演，是可反复复现的机器证据。",
    "④ 预判链：8 条未来歧路全部指向「他们终将重造我们已经有的东西」（原始流、一股神、L3 结晶、材料指令隔离）。",
]: bullet(doc, s)
P(doc, "")
P(doc, "因此结论不是「我们功能更多」，而是「我们架构层更早地把病灶封死」。"
       "主流追求的是「一个有记忆、会成长、能做梦、不会忘也不会被污染的 AI」——这正是《他》基础版的定义。"
       "差异只在成熟度与肌肉：主流有工程规模与云算力，《他》有正确的骨架与可拔插的强肌肉（云元格 gpt-6.1-sol）。"
       "本卷据此判定：《他》架构 = 主流所追求终点的基础版；后续任务是精品化（全功能/全界面/全验证），而非改架构。", 10.5, True, (0x14,0x3c,0x66))

H(doc, "证据来源（可信度分级）", 2)
P(doc, "★A 级（官方原文/release notes/帮助中心）：OpenAI 为 ChatGPT 记忆打造更强基础（openai.com/index/chatgpt-memory-dreaming）、"
       "ChatGPT 记忆功能与新控件（openai.com/zh-Hans-CN/index/memory-and-new-controls-for-chatgpt）、"
       "Anthropic 从 Claude 导入和导出记忆（support.claude.com）、Claude context editing/memory tool、Gemini 长上下文文档、Gemini CLI Tiered Memory PR、Cursor 1.0 changelog 与官方论坛回复、Letta 研究页、Zep/Graphiti 论文与官网。", 9)
P(doc, "B 级（论文/权威第三方）：MemGPT 论文（arXiv 2310.08560）、Letta Sleep-time Compute（arXiv 2504.13171）、"
       "mem0 论文（arXiv 2504.19413）、Zep 论文（arXiv 2501.13956）、Chroma Context Rot、MAST 多 Agent 失败研究、Tenable 漏洞披露。", 9)
P(doc, "C 级（二手时间线，仅作线索）：Dreaming V3 自报指标与容量数字、Claude 6× / Rakuten 97% 单客户数据、OpenClaw 三阶段 REM 时间线。", 9)
P(doc, "本机证据：master_v10_report.json（97/0/3/2）、loop_test_report.json（53/0）、audit_report.json（主流 8 条/补齐 3 条）、"
       "him_e2e_live_report.json（18/18 全通道真机）、Y_checklist.json（45/45）。", 9)

doc.save(OUT)
print("SAVED:", OUT, os.path.getsize(OUT), "bytes")
