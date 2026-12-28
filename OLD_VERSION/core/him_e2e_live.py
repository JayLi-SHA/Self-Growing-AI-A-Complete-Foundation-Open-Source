# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""
him_e2e_live.py — 壳 ↔ 本体 全通道真机实测
用真实 HTTP 请求驱动 him_bridge 的全部端点（等效 GUI 点击），
真模型 gemma4:e4b 走 Ollama，每条证据落 JSON。
"""
import json, time, urllib.request, urllib.error, datetime, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTS = os.path.join(ROOT, "reports")
os.makedirs(REPORTS, exist_ok=True)

BASE = "http://127.0.0.1:11436"
RESULTS = []

def get(path, timeout=15):
    with urllib.request.urlopen(BASE + path, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))

def post(path, obj, timeout=120):
    body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(BASE + path, data=body,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))

def rec(name, group, src, ok, detail):
    RESULTS.append({"name": name, "group": group, "src": src,
                    "result": "PASS" if ok else "FAIL", "detail": detail})
    print(("  [PASS] " if ok else "  [FAIL] ") + name + " | " + str(detail)[:90])

def has(d, *path):
    cur = d
    for p in path:
        if not isinstance(cur, dict) or p not in cur:
            return False
        cur = cur[p]
    return True

print("=" * 66)
print("壳↔本体 全通道真机实测 · 真模型 gemma4:e4b · " +
      datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("=" * 66)

# ---- A 基础健康 / 模型发现 ----
print("\n[A] 健康与模型发现")
try:
    h = get("/health")
    rec("health 健康端点", "A", "桥接/health", h.get("ok") is True and h.get("body") == "him_v10", h)
except Exception as e:
    rec("health 健康端点", "A", "桥接/health", False, repr(e))

try:
    m = get("/v1/models")
    ids = [x["id"] for x in m.get("data", [])]
    rec("OpenAI 模型发现", "A", "OpenBuddy provider 发现模型", "him" in ids, ids)
except Exception as e:
    rec("OpenAI 模型发现", "A", "/v1/models", False, repr(e))

# ---- B 对话主通道（真模型）----
print("\n[B] 对话主通道 · 真模型")
tools = [
    {"type": "function", "function": {"name": "技能·读写文件", "description": "读写本地文件",
     "category": "技能", "when_to_use": "需要落盘或读取用户文件时"}},
    {"type": "function", "function": {"name": "专家·法律审查", "description": "审视合同风险",
     "category": "专家", "when_to_use": "涉及条款合规时"}},
    {"type": "function", "function": {"name": "连接器·联网搜索", "description": "实时联网检索",
     "category": "连接器", "when_to_use": "涉及时效信息时"}},
    {"type": "function", "function": {"name": "资料库·知识检索", "description": "搜索资料库",
     "category": "资料库", "when_to_use": "查历史文档时"}},
    {"type": "function", "function": {"name": "工具门·执行门", "description": "物理执行外挂动作",
     "category": "工具门", "when_to_use": "动手前三秒"}},
]
sysmsg = "你是OpenBuddy，必须遵守以下人格设定……（说辞层，应被清空不注入）"
try:
    t0 = time.time()
    chat = post("/v1/chat/completions", {
        "model": "him",
        "messages": [
            {"role": "system", "content": sysmsg},
            {"role": "user", "content": "[[话题:真机实测]]用一句话回答：1+1等于几？"}],
        "tools": tools,
    })
    dt = time.time() - t0
    ans = chat["choices"][0]["message"]["content"]
    him = chat.get("him", {})
    rec("对话应答非空(真模型)", "B", "拍板38 端点指自有后台", bool(ans.strip()), f"{dt:.1f}s 答={ans[:40]}")
    rec("真模型未降级 stub=False", "B", "元格观测", him.get("stub") is False,
        f"cell={him.get('cell')} mode={him.get('cell_mode')}")
    rec("话题由壳传入被解析", "B", "拍板50 话题归壳", him.get("topic") == "真机实测",
        f"topic={him.get('topic')}")
    rec("说辞层未注入(人格清空)", "B", "拍板38 说辞清空", "OpenBuddy" not in ans, f"答中无壳人格={ 'OpenBuddy' not in ans }")
    rec("手通道完整(5类能力)", "B", "拍板37 工具门并联", him.get("hands") == 5,
        f"hands={him.get('hands')}")
except Exception as e:
    rec("对话主通道", "B", "/v1/chat/completions", False, repr(e))

# ---- C 能力目录 / 行为流下拉 ----
print("\n[C] 能力目录与行为流(WorkBuddy式下拉)")
try:
    cap = get("/him/capabilities")
    names = [x.get("name") for x in cap.get("hands", [])]
    has_meta = all(("category" in x and "when_to_use" in x) for x in cap.get("hands", []))
    rec("能力目录带用法元数据", "C", "拍板58 手说明书逐字保真",
        cap.get("count") == 5 and has_meta, f"count={cap.get('count')} 元数据齐={has_meta}")
except Exception as e:
    rec("能力目录", "C", "/him/capabilities", False, repr(e))

try:
    act = get("/him/activity")
    lanes = act.get("by_lane", [])
    evs = act.get("events", [])
    has_labels = any(e.get("label") in ("等待模型响应", "生成中", "深度思考", "运行命令") for e in evs)
    rec("行为流可下拉显示", "C", "清单7 行为事件流",
        "events" in act and isinstance(lanes, list) and len(lanes) >= 1 and has_labels,
        f"lanes={lanes} events={len(evs)} 含动作标签={has_labels}")
except Exception as e:
    rec("行为流", "C", "/him/activity", False, repr(e))

# ---- D 被动叫醒 / 内省 / 分身 ----
print("\n[D] 被动叫醒·内省·分身(三上下文)")
try:
    w = post("/him/wake", {})
    rec("被动GUI强制叫醒", "D", "拍板 身体强制操作", w.get("ok") is True, w)
except Exception as e:
    rec("被动叫醒", "D", "/him/wake", False, repr(e))

try:
    mu = post("/him/muse", {"text": "思考：这次真机实测说明了什么"})
    rec("内省通道(lane=内省)", "D", "三上下文 worksets", mu.get("lane") == "内省", mu)
except Exception as e:
    rec("内省通道", "D", "/him/muse", False, repr(e))

try:
    br = post("/him/branch", {"text": "后台核查模型通路"})
    rec("分身通道(lane=工作)", "D", "拍板52 一股神", br.get("lane") == "工作", br)
except Exception as e:
    rec("分身通道", "D", "/him/branch", False, repr(e))

# ---- E 身体总线 / 生命监测接入点 ----
print("\n[E] 身体总线(PC最小身体 + 生命监测接口)")
try:
    b = get("/him/body")
    dims = b.get("body", {})
    rec("PC最小身体在场维度", "E", "拍板63 缺件也能启动",
        "在场" in dims and len(dims["在场"]) >= 2, f"在场={dims.get('在场')} 缺席={dims.get('缺席')}")
except Exception as e:
    rec("身体维度", "E", "/him/body", False, repr(e))

try:
    tk = post("/him/body", {"action": "tick"})
    rec("采集一拍直连损失面", "E", "拍板61 读数直连不解读", "读数" in tk, tk.get("读数"))
except Exception as e:
    rec("身体tick", "E", "/him/body tick", False, repr(e))

try:
    at = post("/him/body", {"action": "attach", "name": "生命监测模拟", "value": 0.6})
    attached = "生命监测模拟" in at.get("body", {}).get("在场", [])
    rec("生命监测系统接入(扩列)", "E", "拍板99 新器官接入即扩列", attached, at.get("body", {}).get("在场"))
    dt = post("/him/body", {"action": "detach", "name": "生命监测模拟"})
    detached = "生命监测模拟" not in dt.get("body", {}).get("在场", [])
    rec("部件拔除(不预装)", "E", "拍板99 可拔", detached, dt.get("body", {}).get("在场"))
except Exception as e:
    rec("生命监测接入", "E", "/him/body attach", False, repr(e))

# ---- F 内部状态回读 ----
print("\n[F] 内部状态回读(来路/待办/体检)")
try:
    ck = get("/him/checkup")
    rec("本体体检可读", "F", "清单 体检", isinstance(ck, dict) and "LOSS" in ck,
        f"键={list(ck)[:6]}")
except Exception as e:
    rec("体检", "F", "/him/checkup", False, repr(e))

try:
    pd = get("/him/pending")
    rec("全通道待办清单可读", "F", "清单 待办", "signals" in pd, f"signals数={len(pd.get('signals',[]))}")
except Exception as e:
    rec("待办清单", "F", "/him/pending", False, repr(e))

# ---- 汇总 ----
n_pass = sum(1 for r in RESULTS if r["result"] == "PASS")
n_fail = sum(1 for r in RESULTS if r["result"] == "FAIL")
summary = {"PASS": n_pass, "FAIL": n_fail, "TOTAL": len(RESULTS),
           "model": "gemma4:e4b", "at": datetime.datetime.now().isoformat()}
print("\n" + "=" * 66)
print(f"真机实测总判定: {summary}")
print("=" * 66)

out = {"summary": summary, "items": RESULTS}
_ev = os.path.join(REPORTS, "him_e2e_live_report.json")
with open(_ev, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("证据已落: " + _ev)
sys.exit(0 if n_fail == 0 else 1)
