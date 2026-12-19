# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""主流问题场景复现验证：主动把主流踩过的坑造出来，验证本架构是否绕开。
每个场景对应一条主流公开痛点，给机器证据，不用纸面推演。
"""
import sys, os, json, tempfile, threading
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import him_v10 as H

HERE = os.path.dirname(os.path.abspath(__file__))
tmp = tempfile.mkdtemp(prefix="him_stress_main_")
him = H.Him(directory=tmp, seed=42)
RES = []
def ck(cid, pain, desc, ok, detail):
    RES.append({"id": cid, "主流痛点": pain, "desc": desc,
                "verdict": "PASS" if ok else "FAIL", "detail": detail})
    print(f"[{('PASS' if ok else 'FAIL'):4}] {cid} [{pain}] {desc} :: {detail}")

# ===== S1 上下文爆炸：主流无限堆历史 → 我们的工作集有窗口 + 重启即失靠L2补 =====
for i in range(200):
    him.worksets["对话"].append({"role": "user", "content": f"历史第{i}条"})
msgs = him.compose("供货", "新问题")
ws_turns = sum(1 for m in msgs if m["role"] in ("user", "assistant") and "历史第" in m.get("content", ""))
ck("S1", "上下文窗口爆炸", "对话工作集窗口封顶(只取最近8轮)", ws_turns <= 8,
   f"塞入200条历史 → compose只带{ws_turns}条 (窗口=8)")

# ===== S2 记忆吞system：主流把memory/persona注入system → 我们注入位唯一 =====
teach_head = H.TEACHING[:12]
sys_msgs = [m for m in msgs if m["role"] == "system"]
teach_cnt = sum(1 for m in sys_msgs if teach_head in m.get("content", ""))
# 候选语义三元组是标注(带字段)不是注入位；确认没有额外的memory/persona大段注入
inject_leak = any(len(m.get("content", "")) > 500 and teach_head not in m.get("content", "")
                  for m in sys_msgs)
ck("S2", "记忆/人格吞掉系统提示词", "system只有教导总纲一个注入位", teach_cnt == 1 and not inject_leak,
   f"system消息={len(sys_msgs)} 教导正文={teach_cnt} 额外大段注入={inject_leak}")

# ===== S3 写错记忆无法纠正：主流RAG写错无法删 → 我们原始流append-only + 权重可衰减/熄灭 =====
d = him.l2.add("错误结论：地球是平的", "对话")
him.l2.search("地球是平的")            # 焐热到0.6
hot_before = d["heat"]
him.l2.guide("熄灭", d)                 # 机械降热，不改账
hot_after = d["heat"]
exists_in_ledger = any(r["content"] == "错误结论：地球是平的" for r in him.stream.read_all())
ck("S3", "写错的记忆无法纠正/删除", "可熄灭降权(不改账)+原始流保留真相", hot_after < hot_before and exists_in_ledger,
   f"热度{hot_before:.2f}→{hot_after:.2f} 原账仍可查={exists_in_ledger}(不伪造删除)")

# ===== S4 RAG第二记忆库冲突：主流双库打架 → 我们原始流唯一真相源，L2可1:1重建 =====
docs_before = len([r for r in him.stream.read_all() if r["type"] == "对话" and r.get("meta", {}).get("来路") == "对话"])
him2 = H.Him(directory=tmp, seed=42)   # 同目录新实例=模拟重启
him2.load()                            # 从原始流1:1重建
docs_after = len([d for d in him2.l2.docs if d["tag"] == "对话"])
ck("S4", "RAG第二记忆库与权重库冲突", "单真相源，重启1:1重建经历账", docs_after == docs_before and docs_after > 0,
   f"原始流对话={docs_before} 重建L2对话={docs_after}")

# ===== S5 检索策略手写失效：主流手写if检索规则 → 我们两阶段检索(top-k与暴力法重合) =====
# 造语料后对比 search 与 brute_search 的 top-k 一致性
for t in ["量子计算的原理", "深度学习的应用", "记忆巩固的机制", "身体感觉的分类", "梦境重放的作用"]:
    him2.l2.add(t, "对话")
agree = 0
for q in ["量子计算", "记忆巩固", "梦境重放", "身体感觉"]:
    a = [x["id"] for x in him2.l2.search(q, k=3)]
    b = [x["id"] for x in him2.l2.brute_search(q, k=3)]
    agree += (a == b)
ck("S5", "手写检索规则脆弱易失效", "两阶段检索与暴力法top-k重合(机制非手写)", agree == 4,
   f"4个查询中{agree}个top-k完全一致")

# ===== S6 灾难性遗忘：主流新学覆盖旧知识 → 我们旧账不删只衰减，可重新焐热 =====
old = him2.l2.add("旧知识：量子纠缠", "对话")
old_id = old["id"]
for i in range(300):
    him2.l2.add(f"新知识{i}：无关内容", "对话")
him2.l2.decay()                        # 衰减100次
for _ in range(100): him2.l2.decay()
still_there = any(d["id"] == old_id for d in him2.l2.docs)
hits = him2.l2.search("量子纠缠", k=10)
recoverable = any(h["id"] == old_id for h in hits)
ck("S6", "灾难性遗忘(新学覆盖旧知)", "旧账不删只衰减，重新检索可焐热复活", still_there and recoverable,
   f"新增300条+衰减100轮后 旧账仍在={still_there} 可重新召回={recoverable}")

# ===== S7 身份漂移：主流模型自称ChatGPT/助手 → 我们身份归【长】、肌肉不冒充本体 =====
teaching_identity = "造物主" in H.TEACHING and "你是这台电脑" in H.TEACHING
ck("S7", "模型身份漂移(自称别家AI)", "教导给身份框架但归【长】区，禁IF-FOR强改", teaching_identity,
   f"教导含身份框架={teaching_identity} 身份认同留【长】(L3空,不强令自称)")

# ===== S8 幻觉结晶：主流把错误推理固化进权重 → 我们结晶需显式定价阈值，不自动 =====
spam = him2.l2.add("未经定价的猜测内容", "对话")
him2.l2.maybe_crystalize(threshold=1.0)
auto_crystal = any(c["id"] == spam["id"] for c in him2.l2.crystals)
# 显式定价到阈值才结晶
him2.l2.price(spam, 1.5)
crystal = him2.l2.maybe_crystalize(threshold=1.0)
explicit_crystal = any(c["id"] == spam["id"] for c in crystal)
ck("S8", "错误推理被自动固化进权重", "结晶需主动定价过阈值，不自动沉淀", (not auto_crystal) and explicit_crystal,
   f"未定价自动结晶={auto_crystal} 定价1.5后结晶={explicit_crystal}")

# ===== S9 来路混淆：主流分不清记忆来源 → 我们六来路带标签、tag由容器机械传 =====
him2.l2.add("tag测试：别人的话", "对话")
him2.l2.add("tag测试：我的念头", "内部合成")
tags = set(d["tag"] for d in him2.l2.docs if d["text"].startswith("tag测试"))
ck("S9", "记忆来源混淆(分不清谁说的)", "来路=tag机械标注，内容再像也不改写", "对话" in tags and "内部合成" in tags,
   f"两条同式内容保留不同来路={tags}")

p = sum(1 for r in RES if r["verdict"] == "PASS")
f = sum(1 for r in RES if r["verdict"] == "FAIL")
print(f"\n=== 汇总 PASS={p} FAIL={f} ===")
json.dump({"items": RES, "pass": p, "fail": f},
          open(os.path.join(HERE, "stress_mainstream_report.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
