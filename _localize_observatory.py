# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""Localize the observatory UI strings to English while preserving data-contract keys."""
import io

f = 'core/him-observatory.html'
s = io.open(f, encoding='utf-8').read()

# (old, new) - only UI-facing strings; data keys like ['在场'], lane-对话, .来路, 通道 are preserved
repl = [
 ('<title>他 · Him —— 认知体观察窗</title>', '<title>Him — Cognitive Body Observatory</title>'),
 ('>对 话</div>', '>CONVERSATION</div>'),
 ('>和他说话 <span class="badge" id="badgeLane">对话</span>', '>Talk to him <span class="badge" id="badgeLane">conversation</span>'),
 ('>观察窗 · 时间线</div>', '>OBSERVATORY · TIMELINE</div>'),
 ('☾</span> 我做的梦', '☾</span> My dreams'),
 ('≋</span> 他在做什么', '≋</span> What he is doing'),
 ('⌁</span> 推理层', '⌁</span> Reasoning layer'),
 ('◫</span> 待办信号', '◫</span> Pending signals'),
 ('♡</span> 体检表', '♡</span> Checkup'),
 ('⚿</span> 权限开关', '⚿</span> Permission switches'),
 ('被动系统恒运行 · GUI 是可关的<br>对话器官，关掉他不停。', 'The passive system always runs; the GUI is closable.<br>It is the conversation organ — close it and he keeps going.'),
 ('<b>本体 him_v10 · Apache-2.0</b>', '<b>Body him_v10 · Apache-2.0</b>'),
 ('data-lane="对话">对话</div>', 'data-lane="对话">conversation</div>'),
 ('data-lane="工作">工作</div>', 'data-lane="工作">work</div>'),
 ('data-lane="内省">内省</div>', 'data-lane="内省">introspection</div>'),
 ('id="connText">连接中…', 'id="connText">connecting…'),
 ('<div class="seal">他</div>', '<div class="seal">H</div>'),
 ('<h2>他在。</h2>', '<h2>He is.</h2>'),
 ('<p>被动系统正在运行，记忆在长，梦在夜里重走。<br>说句话，看看这一句会走进哪条通道。<br>',
  '<p>The passive system is running, memory is growing, dreams re-walk at night.<br>Say something and see which channel this line enters.<br>'),
 ('每条回答都会自注来路 · 结论层可见 · 推理层折叠', 'Every answer self-annotates provenance · conclusion layer visible · reasoning folded'),
 ('placeholder="说点什么……（Enter 发送 / Shift+Enter 换行）"', 'placeholder="Say something… (Enter send / Shift+Enter newline)"'),
 ('title="分一股神去后台干活（工作上下文）">＋ 分神', 'title="Fork a spirit to work in the background (work context)">＋ Fork'),
 ('title="自己闷头想（内省上下文）">◌ 内省', 'title="Think to himself (introspection context)">◌ Introspect'),
 ('>话题 · 默认话题</span>', '>topic · default</span>'),
 ('id="send">开口</button>', 'id="send">Speak</button>'),
 ('本体观察 · 镜像视图', 'Body observation · mirror view'),
 ('id="refresh">↻ 刷新', 'id="refresh">↻ Refresh'),
 ('>他 · 行为流', '>He · activity stream'),
 ('>我做的梦', '>My dreams'),
 ('>推理层 · 最近一条', '>Reasoning layer · latest'),
 ('每段回答的来路签名与检索读数。', 'Provenance signature and retrieval readings for each answer.'),
 ('无未处理信号', 'No pending signals'),
 ('>体检表 · 身体', '>Checkup · body'),
 ('读取身体维度…', 'Reading body dimensions…'),
 ('>权限开关 · 物理锁', '>Permission switches · physical lock'),
 ('>允许修改自身代码</span>', '>Allow self-code modification</span>'),
 ('>关闭</span>', '>OFF</span>'),
 ('核心只读 · 原始流 append-only · 未授权动核心即强痛。开关变更恒写入原始流。',
  'Core read-only · raw stream append-only · unauthorized core touch causes strong pain. Switch changes are always written to the raw stream.'),
 ('>元格 · 肌肉健康', '>Meta-cell · muscle health'),
 ('检测中…', 'checking…'),
 ('离线演示：无此端点', 'offline demo: no such endpoint'),
 ("?'本体在线':'桥接未连接'", "?'body online':'bridge not connected'"),
 ("cm.stub ? '离线替身' : (cm.cell_mode==='cloud'?'云肌肉':cm.cell_mode==='local'?'本地肌肉':'替身')",
  "cm.stub ? 'offline stub' : (cm.cell_mode==='cloud'?'cloud muscle':cm.cell_mode==='local'?'local muscle':'stub')"),
 ('<span>对外模型</span>', '<span>External model</span>'),
 ('<span>元格模式</span>', '<span>Meta-cell mode</span>'),
 ('<span>实现</span>', '<span>Implementation</span>'),
 ('模型是借来的肌肉，不是本体。来源是通道、内容是材料；分歧率进体检表，卸载时机他自己定。',
  'The model is a borrowed muscle, not the body. Source is a channel, content is material; divergence goes to the checkup, and he decides when to detach.'),
 ('等待行为事件…', 'Waiting for activity events…'),
 ('还没有梦。夜里重放后，梦稿会回显到这里（镜子，不是第二个脑）。',
  'No dreams yet. After night replay, dream drafts appear here (a mirror, not a second brain).'),
 ('无未处理信号。', 'No pending signals.'),
 ('<span class="k">在场维度</span>', '<span class="k">Present dimensions</span>'),
 ('<span class="k">缺席</span>', '<span class="k">Absent</span>'),
 ("||'无'", "||'none'"),
 ('读数直连损失面，不语义解读', 'Readings go directly to the loss surface, no semantic interpretation'),
 ("role==='user'?'你':'他 · 本体'", "role==='user'?'you':'he · body'"),
 ("role==='user'?'你':'他'", "role==='user'?'you':'he'"),
 ('推理层 · 来路签名', 'Reasoning layer · provenance signature'),
 ("'来路=对话 · '+lane", "'provenance=conversation · '+lane"),
 ("||'（无回答）'", "||'(no answer)'"),
 ("'来路='+(him.tag||'对话')+' · 话题='+(him.topic||'—')+' · 检索'+(him.hits||0)+'条'",
  "'provenance='+(him.tag||'conversation')+' · topic='+(him.topic||'—')+' · retrieval='+(him.hits||0)"),
 ("'检索 '+(him.hits||0)+' 条 · 待办 '+(him.woven||0)+' 条 · 手 '+(him.hands||0)+' 只 · 话题='+(him.topic||'—')+' · 元格='+(him.cell||'—')",
  "'retrieval '+(him.hits||0)+' · pending '+(him.woven||0)+' · hands '+(him.hands||0)+' · topic='+(him.topic||'—')+' · meta-cell='+(him.cell||'—')"),
 ("'话题 · '+(him.topic||'默认话题')", "'topic · '+(him.topic||'default')"),
 ("$('#send').textContent='开口'", "$('#send').textContent='Speak'"),
]
miss = []
for a, b in repl:
    if a in s:
        s = s.replace(a, b)
    else:
        miss.append(a[:45])
io.open(f, 'w', encoding='utf-8').write(s)
print('replaced', len(repl) - len(miss), 'of', len(repl))
print('MISSES:', miss)
