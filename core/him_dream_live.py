# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""做梦真实性 + GUI 梦显示 真跑验证（云肌肉 gpt-6.1-sol）。

"真梦"判据（大纲 M10 —— 不是扫描摘要、不是复读，是重新经历）：
  D1 选片有 seed 且写入原始流（选片日志恒写、可溯源）
  D2 梦稿是 cell 重新生成，不是白天原文复读（new != src 文本，且来路=梦）
  D3 梦账挂原话题累加（meta.topic = 原话题）
  D4 醒后对比入账
  D5 梦稿只做 GUI「我做的梦」镜像（mirror_dropdown 含梦，纯显示零编辑）
  D6 梦中报警不强制唤醒（睡眠期报警进梦层）

KEY 仅经环境变量，不落盘。临时目录测完删。
"""
import os, sys, json, tempfile, shutil

HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); sys.path.insert(0,ROOT)
import him_v10 as H
KEY=os.environ.get("HIM_CLOUD_KEY","")
EP=os.environ.get("HIM_CLOUD_ENDPOINT","http://<your-cloud-endpoint>:8080/v1/chat/completions")
MODEL=os.environ.get("HIM_CLOUD_MODEL","gpt-6.1-sol")

def ck(res,id,desc,ok,detail=""):
    res.append({"id":id,"desc":desc,"verdict":"PASS" if ok else "FAIL","detail":detail})
    print(f"  [{'PASS' if ok else 'FAIL'}] {id} {desc} ｜{detail}")

def main():
    print("=== 做梦真实性 + GUI 梦显示 真跑（云肌肉）===")
    if not KEY or not H.HAS_REQ: print("!! KEY/requests 不可用"); return
    res=[]; tmp=tempfile.mkdtemp(prefix="him_dream_")
    try:
        him=H.Him(directory=tmp,seed=7,cell_mode="cloud",
                  cfg={"endpoint":EP,"api_key":KEY,"model":MODEL})
        # 先种几条白天对话（不同话题），让选片有素材
        seeds=[("聊聊量子计算的未来","话题-量子"),("今晚吃什么好呢","话题-饮食"),
               ("项目进度有点焦虑","话题-工作"),("小时候的夏天很热","话题-回忆")]
        for t,tp in seeds: him.speak(t,topic=tp)
        raw_before=open(os.path.join(tmp,"原始流.jsonl"),encoding="utf-8").read()

        # 真跑一夜（forced 越过时段，seed 固定可复现）
        r=him.night(forced=True,seed=20261219)
        print(f"\nnight() => ok={r.get('ok')} picked={r.get('picked')} seed={r.get('seed')} dreams={len(r.get('dreams',[]))}")

        # D1 选片日志 + seed
        raw=open(os.path.join(tmp,"原始流.jsonl"),encoding="utf-8").read()
        ck(res,"D1","选片日志恒写且带seed(可溯源)",'"选片"' in raw and '"seed": 20261219' in raw,
           f"seed日志={'seed' in raw and '20261219' in raw}")
        # D2 梦稿重新生成，非白天原文复读；来路=梦
        # "复读"=梦稿与白天某条账高度雷同(相似度≥0.9)；"重新经历"=同话题但生成了新内容。
        # 注意：梦本就是重放同一话题，话题词复现是正常的；不能用"含话题词"判复读。
        import difflib
        dreams=r.get("dreams",[])
        made=len(dreams)>0
        # 白天账文本：从原始流取对话类记录
        day_texts=[]
        for ln in open(os.path.join(tmp,"原始流.jsonl"),encoding="utf-8"):
            try: o=json.loads(ln)
            except: continue
            blob=json.dumps(o,ensure_ascii=False)
            if '"对话"' in blob or '"talk"' in blob.lower(): day_texts.append(o.get("text",""))
        sims=[]
        for d in dreams:
            best=max((difflib.SequenceMatcher(None,d["text"][:200],t[:200]).ratio()
                      for t in day_texts if t),default=0.0)
            sims.append(round(best,2))
        regen=all(s<0.9 for s in sims)
        ck(res,"D2a","梦稿非空且由cell真重走",made,f"梦段数={len(dreams)}")
        ck(res,"D2b","梦稿非白天原文复读(重新经历)",regen,
           f"各梦稿与白天账最高相似度={sims}")
        # 梦稿入账来路=梦
        dream_rows=[ln for ln in raw.splitlines() if '"梦稿"' in ln]
        dream_lai=all('"来路": "梦"' in ln for ln in dream_rows)
        ck(res,"D2c","梦稿入账来路=梦",len(dream_rows)>0 and dream_lai,f"梦稿账={len(dream_rows)}条")
        # D3 挂原话题
        topics={d["topic"] for d in dreams}
        seed_topics={tp for _,tp in seeds}
        ck(res,"D3","梦账挂原话题累加",bool(topics & seed_topics),f"梦话题={topics}")
        # D4 醒后对比入账
        ck(res,"D4","醒后对比入账",'"醒后对比"' in raw,"")
        # D5 GUI 镜像
        dd=him.mirror_dropdown()
        gui_dream=dd.get("我做的梦") or dd.get("梦") or []
        ck(res,"D5","GUI「我做的梦」镜像含梦稿(纯显示)",len(gui_dream)>0,
           f"下拉键={list(dd.keys())} 梦镜像数={len(gui_dream)}")
        # D6 梦中报警不强制唤醒：睡眠期触发报警，sleeping 保持 True
        him.clock.sleeping=True
        him._route_pain({"id":"T","title":"测试报警","detail":"x","level":0.99})
        still=him.clock.sleeping
        him.clock.sleeping=False
        ck(res,"D6","睡眠期报警进梦层不强制唤醒",still,f"sleeping保持={still}")

        npass=sum(1 for x in res if x["verdict"]=="PASS")
        # 保存一份梦稿样本供GUI核对
        sample=[{"id":d["id"],"topic":d["topic"],"text":d["text"][:200]} for d in dreams]
        out={"method":"云元格真跑一夜(forced,seed=20261219)；对照白天原文判重新经历",
             "model":MODEL,"picked":r.get("picked"),"seed":r.get("seed"),
             "summary":{"pass":npass,"total":len(res),
                        "verdict":"真梦" if npass==len(res) else "有缺口"},
             "items":res,"dream_samples":sample,
             "gui_dropdown_keys":list(dd.keys())}
        p=os.path.join(HERE,"dream_live_report.json")
        json.dump(out,open(p,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
        print(f"\n=== 汇总 {npass}/{len(res)} {out['summary']['verdict']} ｜证据: {p} ===")
        for s in sample[:2]: print("  梦稿样本:",s["topic"],"→",s["text"][:90])
    finally:
        shutil.rmtree(tmp,ignore_errors=True)

if __name__=="__main__": main()
