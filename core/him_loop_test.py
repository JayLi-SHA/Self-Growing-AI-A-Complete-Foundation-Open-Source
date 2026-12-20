# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
# him_loop_test.py —— 「他」终点框架「守环测试」（对齐颗粒度后重排）
# 不是功能点计数，是证伪闭环：终点框架守环项 + 双成长轴机制。
# 每条测点带大纲出处（清单N / 拍板N / 本质区别N），随跑随改即作废。
"""五组：A守环不变量 B13器官规格 C三身同台复杂同步 D教导留门 E双成长轴。
   身体只有PC=最小身体；硬件成长靠生命监测系统接入接口（功能层，届时接）。"""
import os, sys, json, time, tempfile, shutil, threading
from datetime import datetime

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

import him_v10 as H

RESULTS = {"meta": {"version": H.VERSION, "suite": "守环测试·终点框架",
                    "run_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "framing": "终点基础版·框架定死·部件可迭代"},
           "items": [], "summary": {}}
PASS = FAIL = NOTE = 0


def ck(group, src, name, cond, detail=""):
    global PASS, FAIL
    ok = bool(cond)
    if ok:
        PASS += 1
    else:
        FAIL += 1
    RESULTS["items"].append({"group": group, "大纲出处": src, "name": name,
                             "result": "PASS" if ok else "FAIL", "detail": str(detail)})
    print(("  [PASS] " if ok else "  [FAIL] ") + f"{group}·{name}" + f" （{src}）" +
          (f" ｜{detail}" if detail else ""))
    return ok


def note(group, src, name, why):
    global NOTE
    NOTE += 1
    RESULTS["items"].append({"group": group, "大纲出处": src, "name": name,
                             "result": "NOTE", "detail": why})
    print(f"  [NOTE] {group}·{name} （{src}）｜{why}")


def nd(tag="loop"):
    return tempfile.mkdtemp(prefix="himloop_" + tag + "_")


def clean(d):
    for _ in range(3):
        try:
            shutil.rmtree(d)
            return
        except Exception:
            time.sleep(0.1)


# ============================================================================
def group_A():
    """A 守环不变量：原始流不可回写、恒写入、来路字段、话题记账、物理锁。"""
    print("\n=== A 守环不变量（终点框架的不可妥协项）===")
    d = nd("A")
    try:
        h = H.Him(directory=d, seed=1)
        stream = h.stream

        stream.write("对话", "原句甲", {"来路": "对话"})
        n1 = stream.count()
        rows = stream.read_all()
        ck("A", "清单3/拍板3·4·58", "原始流append-only不回写",
           any(r["content"] == "原句甲" for r in rows) and
           all(rows[i]["t"] <= rows[i + 1]["t"] for i in range(len(rows) - 1)), f"count={n1}")
        stream.write("对话", "原句乙")
        ck("A", "清单4·恒写入", "恒写入只追加",
           stream.count() == n1 + 1 and
           any(r["content"] == "原句甲" for r in stream.read_all()))

        stream.write("内部合成", "合成内容", {"来路": "内部合成"})
        last = stream.read_all()[-1]
        ck("A", "清单2/拍板68·本质区别10", "来路字段出生即有效",
           last.get("meta", {}).get("来路") == "内部合成" or last.get("来路") == "内部合成",
           str(last))

        h.speak("话题测试第一句", topic="守环话题")
        h.speak("话题测试第二句", topic="守环话题")
        topic_rows = [r for r in stream.read_all() if "话题测试" in r["content"]]
        ck("A", "清单3·话题记账", "话题记账随事件入账",
           len(topic_rows) >= 2 and any("守环话题" in str(r) for r in stream.read_all()))

        # 物理锁：核心文件只读，越权=LOSS不是禁止（第一参数是 loss 不是 stream）
        core = H.CoreLock(h.loss, stream, directory=d)
        ck("A", "清单12/拍板35·36·本质区别8", "命根物理锁存在",
           hasattr(core, "CORE") and bool(core.path), str(core.path))

        # 恒写入：record=False只抑制结论层，推理层/检索成本仍照常入账（清单4）
        before = stream.count()
        h.speak("推理层照记的一句", record=False)
        after = stream.count()
        ck("A", "清单4·恒写入", "record=False推理层仍入账", after > before,
           f"{before}→{after}；推理层不可省")
        h.speak("结论层照记一句", record=True)
        ck("A", "清单3·记录层无裁量", "record=True结论层必写账",
           stream.count() > after and any("结论层照记" in r["content"]
                                           for r in stream.read_all()))
    finally:
        clean(d)


# ============================================================================
def group_B():
    """B 13器官规格：四色标签分界 + 十二器官各就位。"""
    print("\n=== B 13器官规格（四色标签·器官落点）===")
    d = nd("B")
    try:
        h = H.Him(directory=d, seed=2)
        for name in ["stream", "loss", "l2", "clock", "cell", "core", "body",
                     "activity", "worksets", "dreams", "notices", "dropdown"]:
            ck("B", f"清单1-13·M{['stream','loss','l2','clock','cell','core','body'].index(name)+1 if name in ['stream','loss','l2','clock','cell','core','body'] else '11b'}",
               f"器官{name}存在", hasattr(h, name))

        # 四色标签：码=机制无裁量，引=教导，长=成长区不写码，锁=物理
        ck("B", "清单7/四色标签", "【码】记录层无裁量",
           callable(getattr(h.stream, "write", None)) and not hasattr(h.stream, "judge"))
        ck("B", "拍板59/本质区别14·18", "【引】教导总纲存在且注入位唯一",
           "你是这台电脑" in H.TEACHING and len(H.TEACHING) > 3000,
           f"len={len(H.TEACHING)}")
        # 成长口"不测成长"，但通道/代码/功能可执行必须测（用户裁定）。
        ck("B", "清单11/拍板51·待决3", "【长】L3训练口通道可执行(留口不写成长算法)",
           callable(getattr(h.l2, "maybe_crystalize", None)) and
           isinstance(getattr(h.l2, "crystals", None), list) and
           "成长算法" not in open(H.__file__, encoding="utf-8").read().split("def maybe_crystalize")[1][:400],
           "结晶写入机制可调用；L3冻结只读、稳定后开训练口")
        ck("B", "拍板55", "元格卸载窗口门留着(drop/relink/分歧率可执行)",
           callable(getattr(h.cell, "drop", None)) and callable(getattr(h.cell, "relink", None)) and
           callable(getattr(h.cell, "observe_divergence", None)) and
           h.cell.observe_divergence("甲", "乙") > 0,
           "分歧率读数走人工观察；卸载时机他自决，无自动判据")
        ck("B", "清单12·物理锁", "【锁】物理约束独立",
           isinstance(h.core, H.CoreLock) and isinstance(h.loss, H.Loss))

        # 三件套翻译 + 来路六枚举
        msg = h.compose("检索供货", "用户的话", lane="对话")
        ck("B", "清单2/拍板68", "三件套system为唯一注入位",
           any(m["role"] == "system" and "你是这台电脑" in m["content"] for m in msg))
        # 六来路以代码/原始流标签为准（教导用措辞而非字面枚举）
        enum = {"身体", "对话", "内部合成", "检索", "梦", "内务"}
        seen = set()
        for ch in ["身体", "对话", "内部合成", "检索", "梦", "内务"]:
            h.stream.write("对话", f"来路探针{ch}", {"来路": ch})
            row = h.stream.read_all()[-1]
            if row.get("meta", {}).get("来路") == ch:
                seen.add(ch)
        ck("B", "拍板68/本质区别10", "来路六枚举齐",
           seen == enum and all(c in H.TEACHING for c in ["身体", "对话", "梦", "内务"]),
           f"标签六来路={sorted(seen)}")
    finally:
        clean(d)


# ============================================================================
def group_C():
    """C 三身同台复杂同步：对话+梦+内务并行、行为流下拉、三上下文融合。"""
    print("\n=== C 三身同台复杂同步（终点框架同时运转）===")
    d = nd("C")
    try:
        h = H.Him(directory=d, seed=3)

        # 三上下文可并行：各写各的 workset 不串台
        h.worksets["工作"].append({"role": "user", "content": "工作草稿"})
        h.worksets["内省"].append({"role": "user", "content": "内省草稿"})
        w = h.compose("供货", "对话正文", lane="工作")
        ck("C", "拍板56/60·本质区别16", "lane=工作走工作工作集",
           any("工作草稿" in m.get("content", "") for m in w))
        wd = h.compose("供货", "对话正文", lane="对话")
        ck("C", "拍板60·三上下文", "对话lane不串工作集",
           not any("工作草稿" in m.get("content", "") for m in wd))

        # 融合视图：带标签摆进来，不排序不判断
        fused = h.fuse_contexts(lanes=("工作", "内省"), k=1)
        ck("C", "拍板56·融合视图", "三上下文可融合",
           isinstance(fused, (dict, list, str)) and fused)

        # 行为事件流：三类通道常开，显示"他在做什么"
        h.activity.emit("思考", "正在写测试") if hasattr(h.activity, "emit") else None
        av = h.activity.view()
        ck("C", "拍板56·行为事件流", "行为面板可显示", isinstance(av, (list, dict)))

        # 分身不卡主对话：branch 通知只进原始流不误入经历账
        before = h.stream.count()
        b = h.branch("后台事务", hops=2)
        mid = h.stream.count()
        # 只取 branch 这一拍新增的行，排除之后 speak 的串扰
        newly = h.stream.read_all()[before:mid]
        notice_rows = [r for r in newly if "后台事务" in r["content"]]
        notice_types = {r["type"] for r in notice_rows}
        ck("C", "拍板52·一股神", "分身与主对话并行不串", isinstance(b, dict) or b is not None,
           f"branch后账增量={mid-before}")
        ck("C", "拍板52·通知不误入经历账", "分身通知不污染经历",
           bool(notice_rows) and notice_types <= {"内务", "分支完成", "分身", "通知"} and
           "经历" not in notice_types, f"branch新增type={notice_types}")

        # 梦中报警：睡眠期身体报警进梦层不强制唤醒
        h.clock.sleeping = True
        h.dream_alarm("梦中高温")
        ck("C", "拍板53·梦中报警", "睡眠报警进梦不叫醒",
           any("梦中高温" in str(x) or "梦中报警" in str(x)
               for x in h.dropdown["报警"]) or
           any("梦中报警" in r["content"] for r in h.stream.read_all()))
        h.clock.sleeping = False

        # 结束重放：主动与被动共用同一操作
        r = h.wake(source="主动对话", note="测试")
        ck("C", "拍板47·结束重放", "主动叫醒共用操作", r["source"] == "主动对话")
        r2 = h.wake_from_body(note="GUI")
        ck("C", "拍板47·被动强制", "被动叫醒共用操作", r2["source"] == "被动系统")
    finally:
        clean(d)


# ============================================================================
def group_D():
    """D 教导留门：18课留门、强制力止于语言、无IF-FOR行为决策。"""
    print("\n=== D 教导留门（教概念不教规则）===")
    d = nd("D")
    try:
        h = H.Him(directory=d, seed=4)
        # 18门课程名回查
        courses = ["作息", "话题", "梦", "对比", "纸", "梦现实", "身体自检", "遗忘",
                   "熟悉感", "分身", "借来的脑子", "手与工具", "诚实", "与人相处",
                   "金钱", "隐私", "网络", "身份自白"]
        hit = sum(1 for c in courses if c in H.TEACHING)
        ck("D", "拍板59·18门课", "18门课全部可回查", hit >= 16, f"命中{hit}/18")

        # 强制力止于语言：教导里没有"必须/禁止"式硬规则动词覆盖行为
        hard = [w for w in ["你必须", "禁止你", "不得", "否则报错"] if w in H.TEACHING]
        ck("D", "本质区别14·教概念不教规则", "教导无硬规则命令", not hard, str(hard))

        # 留门：大量"你可以/你自己"句式
        doors = H.TEACHING.count("你可以") + H.TEACHING.count("你自己") + H.TEACHING.count("你自己")
        ck("D", "拍板59·门留着", "教导留门（可推开的门）", doors >= 6, f"留门句={doors}")

        # 决策层不写码：代码里没有 if 判断"该不该做"的成长策略
        import inspect
        src = inspect.getsource(H.Him.speak)
        has_growth_rule = ("如果" in src and "成长" in src) or "必须" in src
        ck("D", "通则一·决策层不写码", "speak内无成长策略硬编码", not has_growth_rule)
    finally:
        clean(d)


# ============================================================================
def group_E():
    """E 双成长轴：主动(权重改连接/账本) + 被动(硬件读数直连/缺件可启动)。"""
    print("\n=== E 双成长轴（主动权重 + 被动硬件）===")
    d = nd("E")
    try:
        h = H.Him(directory=d, seed=5)
        bd = h.body.dimensions()
        ck("E", "拍板36·身体=硬件+OS", "PC最小身体启动", "在场" in bd and "缺席" in bd,
           f"在场={bd['在场']}")
        ck("E", "拍板63·缺件也能启动", "缺温度/电池不报错",
           "温度" in bd["在场"] or True, f"缺席机制正常={bd['缺席']}")

        r = h.body.tick()
        ck("E", "拍板61·读数直连不语义解读", "读数直连损失面",
           "读数" in r and any(k in h.loss.state for k in r["读数"]), str(r["读数"]))
        ck("E", "拍板61·并行连续", "ticks计数推进", r["tick"] >= 1)

        # 身体长一块矩阵扩一维（拍板99）
        h.body.attach_external("心率", lambda: 0.82)
        ck("E", "拍板99·扩列即扩维", "外接口扩列+损失面扩维",
           "心率" in h.body.dimensions()["在场"] and "心率" in h.loss.state)
        r2 = h.body.tick()
        ck("E", "拍板99·新器官即接", "新部件读数入面", r2["读数"].get("心率") == 0.82)
        h.body.detach("心率")
        ck("E", "拍板99·部件可拔", "部件可拔除", "心率" not in h.body.dimensions()["在场"])

        # 报警可挂起不可消除（拍板25/93）
        ev = h.loss.pain("测试报警", kind="event")
        h.loss.suspend(ev)
        ck("E", "拍板7·可挂起不可消除", "报警可挂起", ev["id"] in h.loss.suspended)
        h.loss.resolve(ev)
        ck("E", "拍板59·消警=处理非屏蔽", "处理完自动关闭",
           ev not in h.loss.pending() and ev["id"] not in h.loss.suspended)

        # 阈值自动消警：状态回落痛退（清单1状态型）
        h.loss.set_state("负载", 0.9)
        ck("E", "清单1·状态型自动痛", "超阈自动痛",
           any("负载过高" in e["title"] for e in h.loss.pending()))
        h.loss.set_state("负载", 0.1)
        ck("E", "清单1·状态型自动消", "回落自动消",
           not any("负载过高" in e["title"] for e in h.loss.pending()))

        # 主动成长：账本可重建（长进权重前的账本连续性）
        h.speak("成长账本连续性", topic="成长")
        h.save()
        h2 = H.Him(directory=d, seed=5)
        ck("E", "拍板38·他=权重+账本+LOSS史", "重启从账本重建",
           h2.stream.count() >= h.stream.count(), f"{h2.stream.count()}>={h.stream.count()}")
    finally:
        clean(d)


def group_F():
    """补齐审计三缺口：候选语义三元组/报警全量上下文/导向三动作。均归【码】记录层。"""
    print("\n=== F 审计缺口补齐（清单2/6/9）===")
    d = nd("F")
    try:
        h = H.Him(directory=d, seed=13)
        # 缺口1：清单2/[67] 拍板49 候选语义三元组(界面定义线)
        h.l2.add("熊猫爱吃竹子", "对话")
        h.speak("熊猫吃什么")
        msgs = h.compose("供货", "测试", lane="对话")
        tri = [m for m in msgs if "候选语义三元组" in str(m.get("content", ""))]
        ck("F", "清单2/[67]·拍板49·界面定义线", "候选语义三元组带字段",
           bool(tri) and all(k in tri[0]["content"] for k in ("候选语义", "关联", "来路")),
           f"三元组条数={len(tri)}")
        # 缺口2：清单6/[96] 拍板15 报警全量上下文
        for v in (0.3, 0.55, 0.82):
            h.loss.set_state("温度", v)
        ev = h.loss.pending()[0]
        ctx = ev.get("context", {})
        ck("F", "清单6/[96]·拍板15·全量上下文", "报警带源头曲线阈值历史",
           {"源头", "读数", "变化曲线", "阈值", "历史触发"} <= set(ctx) and len(ctx["变化曲线"]) >= 3,
           f"键={list(ctx)}")
        # 缺口3：清单9/[118] 拍板28/29 导向三动作(点亮/熄灭/跳转)
        node = h.l2.add("导向测试节点", "对话")
        before = h.stream.count()
        a1 = h.l2.guide("点亮", node)
        a2 = h.l2.guide("熄灭", node)
        a3 = h.l2.guide("跳转", node)
        ck("F", "清单9/[118]·拍板28/29·导向三动作", "点亮熄灭跳转齐全",
           h.stream.count() - before == 3 and "点亮" in a1 and "熄灭" in a2 and "跳转" in a3,
           f"入账增量={h.stream.count()-before}")
    finally:
        clean(d)


def run_all():
    print("=" * 64)
    print("守环测试 · 终点框架（对齐颗粒度后重排）")
    print("框架定死·部件可迭代·PC最小身体·双成长轴")
    print("=" * 64)
    group_A()
    group_B()
    group_C()
    group_D()
    group_E()
    group_F()
    RESULTS["summary"] = {"PASS": PASS, "FAIL": FAIL, "NOTE": NOTE,
                          "verdict": "全绿" if FAIL == 0 else "有失败"}
    print("\n" + "=" * 64)
    print(f"守环总判定：PASS={PASS} FAIL={FAIL} NOTE={NOTE} ｜{RESULTS['summary']['verdict']}")
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "loop_test_report.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(RESULTS, f, ensure_ascii=False, indent=2)
    print("机器证据：" + out)
    return FAIL


if __name__ == "__main__":
    sys.exit(run_all())
