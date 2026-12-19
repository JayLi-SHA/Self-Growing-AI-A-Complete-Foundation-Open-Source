# -*- coding: utf-8 -*-
"""
him_bridge.py — OpenBuddy 壳 → 「他」本体 适配层（原型）

三层分界（严格按大纲）：
  【本体】him_v10.py  = 被动系统，锁死本地，自带权重/账本/原始流/LOSS/通道。
  【壳】  OpenBuddy   = 对讲机 + 显示皮肤，只负责对话窗与状态下拉。
  【桥】  本文件      = 纯搬运：把壳的对话转成 His.speak()，把行为流回写给壳显示。
                        不含任何行为判断（无 IF-FOR 决策规则）。

用法：
  1) 启动：python him_bridge.py --port 11436
  2) OpenBuddy 设置 → 模型 → 自定义 provider：
       Base URL = http://127.0.0.1:11436/v1
       API Key  = 任意（本地不校验）
       模型ID   = him（任意）
  3) 壳的对话走 /v1/chat/completions → Him.speak()；
     壳的"他在干嘛"状态走 GET /him/activity（读 ActivityStream）。

壳双层处理(大纲拍板37/38)：
  · 说辞层清空——壳的 system 人格设定一律不注入他，防"泡在壳的说辞里"。
  · 工具门并联——壳发来的 tools(name/description) 作为"手的说明书"带标签
    摆到他面前(GET /him/capabilities 可查)，他用不用某只手归他自己。
  · 端点指向自有后台——本桥即"自有后台服务"，本体 him_v10.py 锁死其后。

零第三方依赖：只用 Python 标准库 http.server。
"""
import os, sys, json, time, uuid, argparse, tempfile, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import him_v10 as H

# ---- 本体实例（进程内单例，账本/记忆/行为流都在它里面）----
# 元格=壳给的"可切换模型"通道，三选一，均为可拔插肌肉，绝非零体本身：
#   默认离线(安全) / --ollama <model> 本地 Ollama / --cloud-* 云元格。
# 本体 him_v10.py 锁死其后，元格只供语义理解，不碰账本/原始流/LOSS/通道。
# 注意本地端点写 127.0.0.1 而非 localhost(本机 IPv6 解析会静默降级 Stub)。
_WORKDIR = os.environ.get("HIM_BRIDGE_DATA", tempfile.mkdtemp(prefix="him_bridge_"))
_BRIDGE_LOCK = threading.Lock()

def _make_him(ollama="", cloud_endpoint="", cloud_key="", cloud_model=""):
    if cloud_endpoint and cloud_model:
        # 云肌肉：endpoint 需为完整 /v1/chat/completions；key 只从参数(环境变量)来，不落盘。
        return H.Him(directory=_WORKDIR, seed=7, cell_mode="cloud",
                     cfg={"endpoint": cloud_endpoint, "api_key": cloud_key, "model": cloud_model})
    if ollama:
        return H.Him(directory=_WORKDIR, seed=7, cell_mode="local",
                     cfg={"model": ollama, "base": "http://127.0.0.1:11434"})
    return H.Him(directory=_WORKDIR, seed=7)

HIM = None   # 在 main() 里按参数实例化
_SEQ = 0
_LAST_HANDS = []   # 最近一次壳传来的工具能力目录（纯搬运缓存，供 GUI 显示）


def _last_user(messages):
    """纯搬运：取最后一条 user 文本（OpenAI messages 格式）。"""
    text = ""
    for m in messages or []:
        if isinstance(m, dict) and m.get("role") == "user":
            c = m.get("content")
            if isinstance(c, str):
                text = c
            elif isinstance(c, list):  # 多模态 content 块
                text = " ".join(b.get("text", "") for b in c if isinstance(b, dict))
    return text.strip()


def _topic_from(messages):
    """话题由壳/上游传入（拍板50：边界归他/壳，代码不判定话题）。
    约定：user 消息里若含 [[话题:xxx]] 前缀则取之，否则用桥接默认话题。"""
    text = _last_user(messages)
    if text.startswith("[[话题:"):
        end = text.find("]]")
        if end > 0:
            return text[4:end].lstrip(":"), text[end + 2:].strip()
    return "桥接会话", text


def _hands_from(req):
    """拍板37/38 工具执行门保留并联：把壳发来的 tools 能力说明书原样搬来给他。

    手 = 技能/专家/连接器/资料库/工具门等一切外挂执行器。逐字保真归手(拍板58)：
    name/description/何时用/类别/参数 全搬，让他知道"这只手什么时候用、怎么用"——
    否则他只会看到手、不会用壳。只搬能力元数据，不取壳的人格说辞(说辞层清空)。
    纯搬运，不排序、不判断——用不用归他自己(【长】，课程⑫)。
    """
    hands = []
    for t in req.get("tools", []) or []:
        if not isinstance(t, dict):
            continue
        fn = t.get("function", t)          # OpenAI tools 格式：{type,function:{name,description}}
        if not (isinstance(fn, dict) and fn.get("name")):
            continue
        hand = {"name": fn.get("name"), "description": fn.get("description", "")}
        # 能力用法元数据：壳可能在 function 内、也可能在 tool 外层给出
        for key in ("when_to_use", "whenToUse", "category", "用法", "说明",
                    "parameters", "inputSchema"):
            v = fn.get(key, t.get(key))
            if v is not None:
                hand[key] = v
        hands.append(hand)
    return hands


def _activity_events():
    """把本体的行为流搬成壳可直接显示的事件（对齐 OpenBuddy agent:// 风格）。"""
    out = []
    for e in HIM.activity.view():
        out.append({
            "type": "agent_activity",
            "label": e.get("label"),      # 等待模型响应/生成中/深度思考/运行命令
            "lane": e.get("lane"),        # 对话/工作/内省/梦
            "status": e.get("status"),
            "t": e.get("t"),
        })
    return out


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        # GUI 观察窗/任意本地前端跨源读取 him 端点（纯本地回环，只读+对话）。
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        # CORS 预检：直接回 204，允许本地 GUI 观察窗跨源访问桥接。
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.end_headers()

    def log_message(self, fmt, *args):
        pass  # 静默，避免刷屏

    def do_GET(self):
        global _SEQ
        p = self.path.split("?")[0]
        if p in ("/v1/models",):
            return self._send(200, {
                "object": "list",
                "data": [{"id": "him", "object": "model", "owned_by": "him-local"}],
            })
        if p == "/him/activity":
            return self._send(200, {"events": _activity_events(),
                                    "by_lane": HIM.activity.lanes()})
        if p == "/him/dreams":
            # GUI「我做的梦」镜像(大纲M11)：梦稿只回显，不编辑、不是第二个脑。
            # 经本体 mirror_dropdown() 的显示镜像读出，桥接层零加工。
            mm = HIM.mirror_dropdown()
            dreams = mm.get("梦", [])
            return self._send(200, {"dreams": dreams, "count": len(dreams)})
        if p == "/him/checkup":
            return self._send(200, HIM.checkup())
        if p == "/him/pending":
            return self._send(200, {"signals": HIM.pending_signals()})
        if p == "/him/capabilities":
            # 壳的工具能力目录(技能/专家/连接器/资料库)：由壳在对话请求里带上，
            # 桥接层纯搬运缓存下来，供 GUI 显示"他有哪些手"(拍板37 工具门保留并联)。
            return self._send(200, {"hands": _LAST_HANDS, "count": len(_LAST_HANDS)})
        if p == "/him/body":
            # 身体总线(清单1/拍板61/99)：PC最小身体的在场/缺席维度表。
            # 未来生命监测系统/机器人部件经 POST /him/body 接入，框架不变。
            return self._send(200, {"body": HIM.body.dimensions(),
                                    "last_tick": HIM.body.ticks})
        if p == "/health":
            return self._send(200, {"ok": True, "body": "him_v10", "dir": _WORKDIR})
        return self._send(404, {"error": "not found"})

    def do_POST(self):
        global _SEQ, _LAST_HANDS
        p = self.path.split("?")[0]
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length) if length else b"{}"
        try:
            req = json.loads(raw or b"{}")
        except Exception:
            return self._send(400, {"error": "bad json"})

        if p == "/him/body":
            # 生命监测系统接入点(拍板99 新器官接入即扩列)：
            #   {"action":"tick"}                      采集一拍，读数直连损失面
            #   {"action":"attach","name":"心率","value":0.82}  接一个固定值部件
            #   {"action":"detach","name":"心率"}       拔除部件
            # 只做机械接入，不判断该不该接——归造物主/功能层。
            action = req.get("action", "tick")
            if action == "tick":
                return self._send(200, HIM.body.tick())
            if action == "attach":
                name = str(req.get("name", "")).strip()
                val = req.get("value")
                if not name or val is None:
                    return self._send(400, {"error": "attach 需 name 与 value"})
                try:
                    f = float(val)
                    HIM.body.attach_external(name, lambda f=f: f)
                except Exception as e:
                    return self._send(400, {"error": f"bad value: {e}"})
                return self._send(200, {"attached": name, "body": HIM.body.dimensions()})
            if action == "detach":
                name = str(req.get("name", "")).strip()
                return self._send(200, {"detached": HIM.body.detach(name),
                                        "body": HIM.body.dimensions()})
            return self._send(400, {"error": "unknown action"})

        if p in ("/v1/chat/completions", "/chat/completions"):
            messages = req.get("messages", [])
            topic, text = _topic_from(messages)
            hands = _hands_from(req)              # 壳的工具能力说明书→他的"手"(说辞已清空)
            if hands:
                _LAST_HANDS = hands
            with _BRIDGE_LOCK:
                out = HIM.speak(text, topic=topic, hands=hands)
            answer = out.get("raw", "")
            rid = "chatcmpl-" + uuid.uuid4().hex[:12]
            _SEQ += 1
            resp = {
                "id": rid, "object": "chat.completion", "created": int(time.time()),
                "model": req.get("model", "him"),
                "choices": [{
                    "index": 0,
                    "message": {"role": "assistant", "content": answer},
                    "finish_reason": "stop",
                }],
                "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},
                # 扩展位：把本体的来路/检索/行为读数带回壳，供状态区显示（不影响 OpenAI 客户端）
                "him": {
                    "tag": out.get("tag"), "topic": out.get("topic"),
                    "hits": out.get("hits"), "woven": len(out.get("woven", [])),
                    "hands": out.get("hands", 0),      # 本轮摆到他面前的"手"数量
                    # 元格健康观测（纯读状态，不改本体）：壳侧能看出真模型是否降级成离线替身。
                    # 真跑发现缺口补录：之前 stub 状态只在 speak 内部，壳看不到 → 这里带出。
                    "cell_mode": getattr(HIM.cell, "mode", None),
                    "cell": type(getattr(HIM.cell, "cell", None)).__name__,
                    # stub 观测：类型判断 OR 降级标志(崩溃降级时 cell 对象不变，只靠类型会谎报在线)
                    "stub": (type(getattr(HIM.cell, "cell", None)).__name__ == "CellStub"
                             or bool(getattr(HIM.cell, "degraded", False))),
                    "degraded": bool(getattr(HIM.cell, "degraded", False)),
                    "fallbacks": getattr(HIM.cell, "fallbacks", 0),
                    "activity": _activity_events()[-6:],
                },
            }
            return self._send(200, resp)

        if p == "/him/wake":
            # 被动 GUI「叫醒」按钮 → 身体的强制操作（拍板：记身体信号）
            r = HIM.wake_from_body()
            return self._send(200, {"ok": True, "wake": r})
        if p == "/him/sleep":
            # 被动 GUI「睡」按钮（大纲M11）：家长对被动系统的指令，forced 越过时段。
            # 不经过元格、不写进教导、不算他的账——只是搭台让身体开始重放。
            r = HIM.night(forced=True)
            return self._send(200, {"ok": bool(r.get("ok")), "picked": r.get("picked", 0),
                                    "dreams": len(r.get("dreams", [])), "seed": r.get("seed")})
        if p == "/him/muse":
            text = req.get("text", "")
            HIM.muse(text)
            return self._send(200, {"ok": True, "lane": "内省"})
        if p == "/him/branch":
            text = req.get("text", "")
            HIM.branch(text)
            return self._send(200, {"ok": True, "lane": "工作"})
        return self._send(404, {"error": "not found"})


def main():
    global HIM
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=11436)
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--ollama", default="", metavar="MODEL",
                    help="接本地 Ollama 模型(如 gemma4:e4b)；不填则离线替身，安全默认")
    ap.add_argument("--cloud-endpoint", default=os.environ.get("HIM_CLOUD_ENDPOINT", ""),
                    help="云元格完整端点(如 http://host/v1/chat/completions)；也可用环境变量 HIM_CLOUD_ENDPOINT")
    ap.add_argument("--cloud-key", default=os.environ.get("HIM_CLOUD_KEY", ""),
                    help="云元格 API Key；强烈建议走环境变量 HIM_CLOUD_KEY，勿写入命令行历史")
    ap.add_argument("--cloud-model", default=os.environ.get("HIM_CLOUD_MODEL", ""),
                    help="云元格模型名(如 gpt-6.1-sol)；也可用环境变量 HIM_CLOUD_MODEL")
    args = ap.parse_args()
    HIM = _make_him(args.ollama, args.cloud_endpoint, args.cloud_key, args.cloud_model)
    if args.cloud_endpoint and args.cloud_model:
        mode = f"云元格肌肉/{args.cloud_model}（可拔插·非本体）"
    elif args.ollama:
        mode = f"本地Ollama肌肉/{args.ollama}（可拔插·非本体）"
    else:
        mode = "离线替身(安全默认)"
    print(f"[him_bridge] 本体目录: {_WORKDIR}")
    print(f"[him_bridge] 元格: {mode}")
    print(f"[him_bridge] 监听 http://{args.host}:{args.port}/v1  (OpenAI 兼容)")
    print(f"[him_bridge] OpenBuddy Base URL 填: http://127.0.0.1:{args.port}/v1")
    print(f"[him_bridge] 行为流: GET /him/activity  |  叫醒: POST /him/wake  |  能力: GET /him/capabilities")
    ThreadingHTTPServer((args.host, args.port), Handler).serve_forever()


if __name__ == "__main__":
    main()
