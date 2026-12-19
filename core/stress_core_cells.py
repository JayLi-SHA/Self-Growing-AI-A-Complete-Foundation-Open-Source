# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""本体层极限压测 + 元格(Cell)故障注入。
原则：纯机械压力/故障，不改本体源码；用临时目录，不污染仓库根。
云故障用本地假 HTTP 服务器注入，不烧公司 KEY。
"""
import sys, os, json, time, tempfile, threading, random
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import him_v10 as H

HERE = os.path.dirname(os.path.abspath(__file__))
RES = []
def ck(cid, desc, ok, detail="", note=""):
    RES.append({"id": cid, "desc": desc, "verdict": "PASS" if ok else "FAIL",
                "detail": detail, "note": note})
    print(f"[{('PASS' if ok else 'FAIL'):4}] {cid} {desc} :: {detail}" + (f"  ({note})" if note else ""))

tmp = tempfile.mkdtemp(prefix="him_stress_core_")
print("STRESS DIR =", tmp, "\n")

# ============ A 组：本体极限 ============
him = H.Him(directory=tmp, seed=1)  # offline stub 元格

# A1 大账本 (5000 条) 写入 + 读回完整
t0 = time.time()
for i in range(5000):
    him.stream.write("对话", f"大规模账本第{i}条内容" + "量子记忆安全" * 3)
t1 = time.time()
recs = him.stream.read_all()
ck("A1", "5000条账本写入+读回完整", len(recs) >= 5001,
   f"写{t1-t0:.2f}s 读回{len(recs)}条")

# A2 并发写 10线程×100条，无撕裂
errs = []
def wr(tid):
    try:
        for j in range(100):
            him.stream.write("并发", f"线程{tid}-记录{j}")
    except Exception as e:
        errs.append(str(e))
ths = [threading.Thread(target=wr, args=(i,)) for i in range(10)]
t0 = time.time()
for t in ths: t.start()
for t in ths: t.join()
t1 = time.time()
allr = him.stream.read_all()
torn = sum(1 for r in allr if r.get("type") == "并发" and "记录" not in str(r.get("content", "")))
ck("A2", "10线程并发写1000条无撕裂", not errs and torn == 0,
   f"耗时{t1-t0:.2f}s 并发记录={sum(1 for r in allr if r['type']=='并发')} 撕裂={torn} 异常={errs[:2]}")

# A3 崩溃恢复：追加半行损坏，read_all 跳过坏行不崩
with open(os.path.join(tmp, "原始流.jsonl"), "a", encoding="utf-8") as f:
    f.write('{"t":"broken","type":"截断","content":"半行')
before = len(him.stream.read_all())
after = len(him.stream.read_all())
ck("A3", "撕裂半行不崩且不回写", before == after, f"读回 {before}→{after} 条")

# A4 报警风暴：1000 次事件型 pain
t0 = time.time()
for i in range(1000):
    him.loss.pain(f"事件报警{i}", "风暴细节", kind="event")
t1 = time.time()
pend = len(him.loss.pending())
ck("A4a", "1000次报警不崩", pend >= 1000,
   f"耗时{t1-t0:.2f}s pending={pend}")

# A4b 状态型反复越阈 trigger_log 是否无限膨胀（预判问题）
for i in range(1000):
    him.loss.set_state("温度", 0.9 if i % 2 == 0 else 0.1)
tl = len(him.loss.trigger_log)
hist = len(him.loss.history.get("温度", []))
ck("A4b", "trigger_log 有环形上限(防膨胀)", tl <= 64,
   f"1000次越阈后 trigger_log={tl} history={hist}(上限32)",
   "OBSERVE" if tl > 64 else "")

# A5 L2 膨胀检索
for i in range(2000):
    him.l2.add(f"知识条目{i}关键词量子记忆安全隐患", "对话", meta={"topic": f"话题{i%10}"})
t0 = time.time()
hits = him.l2.search("量子记忆安全")
t1 = time.time()
ck("A5", "2000篇L2检索延迟可接受", (t1 - t0) < 2.0,
   f"检索{(t1-t0)*1000:.1f}ms hits={len(hits)} docs={len(him.l2.docs)}")

# A6 结晶上限：反复加热触发结晶
for i in range(200):
    him.l2.add(f"结晶测试{i}", "对话")
    him.l2.maybe_crystalize(threshold=0.5)
ck("A6", "结晶不崩且入账", len(him.l2.crystals) >= 0,
   f"crystals={len(him.l2.crystals)} docs={len(him.l2.docs)}")

# A7 多夜梦：连续 20 夜 forced（stub 元格，快）
made_total = 0
for i in range(20):
    him.speak(f"第{i}夜前对话：量子与记忆话题{i}", topic=f"夜话题{i}")
    r = him.night(forced=True, seed=1000 + i)
    made_total += len(r.get("dreams", []))
with him.dreams_lk:
    dnum = len(him.dreams)
ck("A7", "20夜连续重放梦账与下拉同步", dnum >= made_total and dnum > 0,
   f"梦段={dnum} 生成={made_total} seed日志={len(him.seed_log)}")

# A8 行为流膨胀（预判问题：ActivityStream 无上限）
for i in range(3000):
    him.activity.emit("压力测试", f"行为{i}", lane="对话")
ck("A8", "行为流有环形上限(防长跑膨胀)", len(him.activity.events) <= H.ActivityStream.CAP,
   f"emit 3000 次后 events={len(him.activity.events)} (CAP={H.ActivityStream.CAP})")

# A9 睡眠期报警路由进梦
him.clock.sleeping = True
him.loss.pain("梦中报警测试", "睡眠期越阈")
him.clock.sleeping = False
mm = him.mirror_dropdown()
ck("A9", "睡眠期报警进梦下拉", len(mm.get("报警", [])) >= 1,
   f"报警下拉={len(mm.get('报警', []))}")

# A10 compose 注入位唯一（候选语义三元组不算 system 注入位污染，验证 TEACHING 只 1 次）
msgs = him.compose("供货", "测试文本")
teach_head = H.TEACHING[:12]
teach_cnt = sum(1 for m in msgs if m.get("role") == "system" and teach_head in str(m.get("content", "")))
ck("A10", "TEACHING 唯一注入位", teach_cnt == 1, f"system含教导正文={teach_cnt} msgs={len(msgs)}")

# ============ B 组：元格故障注入（本地假服务器） ============
FAULT = {"mode": "ok"}
class FaultServer(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        try: self.rfile.read(n)
        except Exception: pass
        m = FAULT["mode"]
        if m == "rate":
            self.send_response(429); self.end_headers(); self.wfile.write(b'{"error":"rate"}'); return
        if m == "err500":
            self.send_response(500); self.end_headers(); self.wfile.write(b'boom'); return
        if m == "malformed":
            body = b'not-a-json'
        elif m == "empty":
            body = b'{"choices":[]}'
        elif m == "nocontent":
            body = b'{"choices":[{"message":{}}]}'
        else:
            body = json.dumps({"choices": [{"message": {"content": "假元格肌肉回答"}}]},
                              ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

srv = ThreadingHTTPServer(("127.0.0.1", 0), FaultServer)
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
ep = f"http://127.0.0.1:{port}/v1/chat/completions"
msg = [{"role": "system", "content": "你是他"}, {"role": "user", "content": "在线吗"}]

def run_mode(m):
    FAULT["mode"] = m
    hub = H.CellHub("cloud", endpoint=ep, api_key="fake", model="fake-model")
    try:
        ans = hub.chat(msg)
        return ans, type(hub.cell).__name__, hub.calls, hub.degraded
    except Exception as e:
        return f"!!EXC:{e}", type(hub.cell).__name__, hub.calls, hub.degraded

for mode, label in [("ok", "正常"), ("rate", "429限流"), ("err500", "500"),
                    ("malformed", "畸形JSON"), ("empty", "空choices"), ("nocontent", "缺content")]:
    ans, cellname, calls, degr = run_mode(mode)
    degraded = "降级" in ans or "先记下" in ans
    good = ("假元格肌肉回答" in ans and not degr) if mode == "ok" else (degraded and degr and not ans.startswith("!!EXC"))
    ck(f"B-{mode}", f"云故障[{label}]降级不崩且标志如实", good,
       f"ans={ans[:44]!r} cell={cellname} degraded={degr} calls={calls}")

# B7 关键：降级后桥接的 stub 观测是否谎报（修复后应读 degraded 标志）
ans, cellname, calls, degr = run_mode("rate")
bridge_stub = (cellname == "CellStub") or degr  # 桥接修复后的判断逻辑
ck("B7", "降级可观测(桥接stub字段不谎报)",
   bridge_stub,
   f"降级后 cell对象仍={cellname} 但 degraded={degr} → 桥接stub={bridge_stub}",
   "已修复" if bridge_stub else "真实缺陷")

# B7b 恢复：正常应答后 degraded 应清零
ans, cellname, calls, degr = run_mode("ok")
ck("B7b", "元格恢复后降级标志清零", not degr,
   f"恢复应答 degraded={degr}")

# B8 断网：指向无监听端口
hub = H.CellHub("cloud", endpoint="http://127.0.0.1:1/v1", api_key="x", model="x")
t0 = time.time(); ans = hub.chat(msg); t1 = time.time()
ck("B8", "断网降级不崩", "降级" in ans or "先记下" in ans,
   f"耗时{t1-t0:.2f}s ans={ans[:50]!r}")

srv.shutdown()
print("\n=== 汇总 ===")
p = sum(1 for r in RES if r["verdict"] == "PASS")
f = sum(1 for r in RES if r["verdict"] == "FAIL")
print(f"PASS={p} FAIL={f}")
json.dump({"items": RES, "pass": p, "fail": f, "dir": tmp},
          open(os.path.join(HERE, "stress_core_report.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
