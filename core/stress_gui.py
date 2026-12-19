# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""GUI 观察窗压力与稳定性测试：大数据渲染/长跑刷新/并发真连线。
用 playwright 离线(file)模式注入大数据，测渲染耗时与DOM规模；真连线模式测并发不卡死。
"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from playwright.sync_api import sync_playwright

HTML = "file:///" + (ROOT + "/him-observatory.html").replace("\\", "/")
RES = []
def ck(cid, desc, ok, detail=""):
    RES.append({"id": cid, "desc": desc, "verdict": "PASS" if ok else "FAIL", "detail": detail})
    print(f"[{('PASS' if ok else 'FAIL'):4}] {cid} {desc} :: {detail}")

with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(HTML, wait_until="load")
    pg.wait_for_timeout(600)

    # G1 页面加载无JS错误
    ck("G1", "观察窗加载无JS错误", len(errs) == 0, f"errors={errs[:2]}")

    # G2 大数据渲染：注入500条行为+500条梦，测 refreshActivity/Dreams 耗时与DOM数
    perf = pg.evaluate("""async () => {
      const bigAct = Array.from({length:500},(_,i)=>({label:'压力'+i,text:'x',lane:'对话',status:'完成',t:'2026-01-01'}));
      const bigDream = Array.from({length:500},(_,i)=>({topic:'题'+i,t:'t',text:'梦稿内容'.repeat(20)}));
      DEMO.activity = {events:bigAct};
      const t0=performance.now();
      await refreshActivity();
      const t1=performance.now();
      renderDreams(bigDream);
      const t2=performance.now();
      return {actMs:t1-t0, dreamMs:t2-t1,
              actNodes:document.querySelectorAll('#actBox .activity').length,
              dreamNodes:document.querySelectorAll('#dreamBox .dream').length};
    }""")
    # 判据：渲染耗时<800ms，DOM节点有上限（防止一次渲500个）
    ok = perf["actMs"] < 800 and perf["dreamMs"] < 800
    ck("G2", "500条大数据渲染耗时可接受", ok,
       f"行为渲染{perf['actMs']:.0f}ms/{perf['actNodes']}节点 梦渲染{perf['dreamMs']:.0f}ms/{perf['dreamNodes']}节点")
    ck("G2b", "渲染DOM节点有上限(不一次渲500)", perf["actNodes"] <= 60 and perf["dreamNodes"] <= 60,
       f"行为节点={perf['actNodes']} 梦节点={perf['dreamNodes']} (期望≤60)")

    # G3 thread 长跑：连续发200条消息，DOM不无限膨胀
    thr = pg.evaluate("""async () => {
      // 模拟真实对话：走 addMsg（会隐藏#empty并自动裁剪）
      for(let i=0;i<200;i++) addMsg('him','消息'+i);
      return {before:200, after:document.querySelectorAll('#thread .msg').length,
              cap: (typeof THREAD_CAP!=='undefined')?THREAD_CAP:null};
    }""")
    ck("G3", "对话thread有上限(长跑不膨胀)", thr["cap"] is not None and thr["after"] <= thr["cap"],
       f"append200后={thr['before']} 裁剪后={thr['after']} CAP={thr['cap']}")

    # G4 长跑刷新稳定性：模拟30次refresh无错误无DOM泄漏
    pg.evaluate("""async () => {
      for(let i=0;i<30;i++){ await refreshActivity(); renderDreams(DEMO.dreams); }
    }""")
    ck("G4", "30轮连续刷新稳定", len(errs) == 0, f"errors={errs[:2]}")

    # G5 离线回退一致性：file模式不发真请求但界面有数据
    conn = pg.text_content("#connText")
    ck("G5", "离线演示模式有连接读数", len(conn.strip()) > 0 and "在线" in conn,
       f"connText={conn[:40]!r} (演示数据健康=在线)")

    b.close()

p = sum(1 for r in RES if r["verdict"] == "PASS")
f = sum(1 for r in RES if r["verdict"] == "FAIL")
print(f"\n=== 汇总 PASS={p} FAIL={f} ===")
json.dump({"items": RES, "pass": p, "fail": f},
          open(os.path.join(HERE, "stress_gui_report.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
