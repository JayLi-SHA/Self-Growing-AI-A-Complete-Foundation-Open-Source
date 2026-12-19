# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""桥接层极限压测：高并发/畸形/超大body/端点轰炸。
离线元格(stub)起真实 HTTP 服务，不烧 KEY。检查不崩、不串账、错误可恢复。
"""
import sys, os, json, time, tempfile, threading, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from http.server import ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = tempfile.mkdtemp(prefix="him_stress_bridge_")
os.environ["HIM_BRIDGE_DATA"] = DATA
sys.path.insert(0, ROOT)
import him_v10 as H
import him_bridge as B

B.HIM = H.Him(directory=DATA, seed=7)   # offline stub
srv = ThreadingHTTPServer(("127.0.0.1", 0), B.Handler)
PORT = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{PORT}"
print("BRIDGE STRESS =", BASE, "| DATA =", DATA, "\n")

RES = []
def ck(cid, desc, ok, detail=""):
    RES.append({"id": cid, "desc": desc, "verdict": "PASS" if ok else "FAIL", "detail": detail})
    print(f"[{('PASS' if ok else 'FAIL'):4}] {cid} {desc} :: {detail}")

def post(path, obj, raw=None, timeout=30):
    body = raw if raw is not None else json.dumps(obj, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(BASE + path, data=body,
                                 headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, str(e)

def get(path, timeout=30):
    try:
        with urllib.request.urlopen(BASE + path, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "ignore")
    except Exception as e:
        return -1, str(e)

CHAT = {"model": "him", "messages": [{"role": "user", "content": "高并发测试问题"}]}

# C1 高并发 chat 60并发×3轮
def one(i):
    m = {"model": "him", "messages": [{"role": "user", "content": f"并发{i}话题"}]}
    return post("/v1/chat/completions", m)
t0 = time.time()
with ThreadPoolExecutor(max_workers=60) as ex:
    futs = [ex.submit(one, i) for i in range(180)]
    results = [f.result() for f in as_completed(futs)]
t1 = time.time()
codes = [c for c, _ in results]
ok200 = codes.count(200)
ck("C1", "180并发chat全部200", ok200 == 180,
   f"耗时{t1-t0:.1f}s 200数={ok200} 其他={sorted(set(codes)-{200})}")

# C2 畸形JSON → 400 不崩
st, bd = post("/v1/chat/completions", None, raw=b"{bad json!!!")
ck("C2", "畸形JSON返回400不崩", st == 400, f"status={st} body={bd[:60]}")

# C3 空messages / 缺字段
for label, payload in [("空messages", {"model": "him", "messages": []}),
                       ("无messages", {"model": "him"}),
                       ("messages非list", {"model": "him", "messages": "not-a-list"}),
                       ("content非str", {"model": "him", "messages": [{"role": "user", "content": 12345}]})]:
    st, bd = post("/v1/chat/completions", payload)
    ck(f"C3-{label}", f"畸形请求[{label}]不崩", st == 200, f"status={st} body={bd[:60]}")

# C4 超大body (8MB text)
big = "x" * (8 * 1024 * 1024)
t0 = time.time()
st, bd = post("/v1/chat/completions", {"model": "him", "messages": [{"role": "user", "content": big}]}, timeout=60)
t1 = time.time()
ck("C4", "8MB超大body不崩", st in (200, 400, 413), f"status={st} 耗时{t1-t0:.1f}s body={bd[:50]}")

# C5 tools畸形（_hands_from防护）
for label, tools in [("tools非list", {"tools": "bad"}),
                     ("tool非dict", {"tools": [1, 2, "x"]}),
                     ("function畸形", {"tools": [{"type": "function", "function": None}]})]:
    p = {"model": "him", "messages": CHAT["messages"], **tools}
    st, bd = post("/v1/chat/completions", p)
    ck(f"C5-{label}", f"tools畸形[{label}]不崩", st == 200, f"status={st}")

# C6 GET端点并发轰炸
paths = ["/health", "/v1/models", "/him/activity", "/him/dreams", "/him/checkup",
         "/him/pending", "/him/capabilities", "/him/body"]
def gp(i): return get(paths[i % len(paths)])
with ThreadPoolExecutor(max_workers=40) as ex:
    gres = [f.result() for f in as_completed([ex.submit(gp, i) for i in range(320)])]
gcodes = [c for c, _ in gres]
ck("C6", "320并发GET全200", gcodes.count(200) == 320,
   f"200数={gcodes.count(200)} 其他={sorted(set(gcodes)-{200})[:5]}")

# C7 CORS预检 OPTIONS
import http.client
conn = http.client.HTTPConnection("127.0.0.1", PORT, timeout=10)
conn.request("OPTIONS", "/v1/chat/completions")
resp = conn.getresponse(); ost = resp.status; oac = resp.getheader("Access-Control-Allow-Origin"); conn.close()
ck("C7", "CORS预检返回204+允许跨域", ost == 204 and oac == "*", f"status={ost} ACAO={oac}")

# C8 混合端点并发（chat+sleep+muse+branch+body 同时打）——验证锁与防重入
def mix(i):
    p = i % 5
    if p == 0: return post("/v1/chat/completions", CHAT)
    if p == 1: return post("/him/sleep", {"forced": True})
    if p == 2: return post("/him/muse", {"text": f"内省{i}"})
    if p == 3: return post("/him/branch", {"text": f"分神{i}"})
    return post("/him/body", {"action": "tick"})
with ThreadPoolExecutor(max_workers=30) as ex:
    mres = [f.result() for f in as_completed([ex.submit(mix, i) for i in range(150)])]
mcodes = [c for c, _ in mres]
ck("C8", "150混合并发不崩", all(c == 200 for c in mcodes),
   f"200数={mcodes.count(200)}/150 其他={sorted(set(mcodes)-{200})[:5]}")

# C9 账本完整性：并发后原始流无撕裂、行数合理
recs = B.HIM.stream.read_all()
torn = sum(1 for r in recs if not isinstance(r, dict))
ck("C9", "并发后账本无撕裂", torn == 0 and len(recs) > 180,
   f"总行数={len(recs)} 损坏={torn}")

# C10 桥接存活（压测后仍健康）
st, bd = get("/health")
ck("C10", "压测后桥接仍健康", st == 200 and '"ok": true' in bd, f"status={st}")

srv.shutdown()
p = sum(1 for r in RES if r["verdict"] == "PASS")
f = sum(1 for r in RES if r["verdict"] == "FAIL")
print(f"\n=== 汇总 PASS={p} FAIL={f} ===")
json.dump({"items": RES, "pass": p, "fail": f},
          open(os.path.join(HERE, "stress_bridge_report.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
