# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""通过桥接真实端点造数据并抓取所有 him 端点响应，存成 GUI 可消费的样本 JSON。"""
import json, time, urllib.request, os

BASE="http://127.0.0.1:11436"
HERE=os.path.dirname(os.path.abspath(__file__))
SAMPLE=os.path.join(HERE,"him_gui_sample.json")

def get(p):
    try:
        with urllib.request.urlopen(BASE+p,timeout=20) as r: return json.loads(r.read())
    except Exception as e: return {"error":str(e)}
def post(p,obj):
    try:
        data=json.dumps(obj).encode()
        req=urllib.request.Request(BASE+p,data=data,headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req,timeout=90) as r: return json.loads(r.read())
    except Exception as e: return {"error":str(e)}

def main():
    feed={"ts":time.strftime("%Y-%m-%d %H:%M:%S"),"base":BASE}
    # 1) 先聊几句，造对话账与行为流
    msgs=[{"role":"user","content":"用中文一句话说说量子计算最有希望的应用"}]
    chat=post("/v1/chat/completions",{"model":"him","messages":msgs,"max_tokens":200})
    feed["chat"]={
        "answer":chat.get("choices",[{}])[0].get("message",{}).get("content",""),
        "him":chat.get("him",{}),
    }
    print("chat.him =", json.dumps(feed["chat"]["him"],ensure_ascii=False)[:400])
    # 2) 开一场梦（走桥接 /him/muse 或 wake 入口）——先看有哪些 POST 端点
    for p,obj in [("/him/muse",{"topic":"量子计算","thought":"再想想它的实用门槛"}),
                  ("/him/branch",{"task":"查一下最新的量子纠错进展"})]:
        feed[p.strip("/")]=post(p,obj)
        print(p,"=>",json.dumps(feed[p.strip("/")],ensure_ascii=False)[:200])
    # 3) 抓所有只读 him 端点（延时一点让行为流稳定）
    time.sleep(1)
    for p in ["/health","/v1/models","/him/activity","/him/pending","/him/capabilities","/him/body"]:
        feed[p.strip("/").replace("/","_")]=get(p)
        print(p,"=>",json.dumps(feed[p.strip("/").replace("/","_")],ensure_ascii=False)[:180])
    json.dump(feed,open(SAMPLE,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
    print("\nSAVED:",SAMPLE,os.path.getsize(SAMPLE),"bytes")

if __name__=="__main__": main()
