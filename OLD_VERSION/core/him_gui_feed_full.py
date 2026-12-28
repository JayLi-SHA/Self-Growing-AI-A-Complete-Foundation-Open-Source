# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""完整GUI真机数据：对话造账→睡一觉造真梦→抓全端点→存样本。"""
import json,time,urllib.request,os
BASE="http://127.0.0.1:11436"; HERE=os.path.dirname(os.path.abspath(__file__))
SAMPLE=os.path.join(HERE,"him_gui_sample.json")
def get(p):
    try:
        with urllib.request.urlopen(BASE+p,timeout=30) as r:return json.loads(r.read())
    except Exception as e:return {"__err":str(e)}
def post(p,obj,t=120):
    try:
        req=urllib.request.Request(BASE+p,data=json.dumps(obj).encode(),headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req,timeout=t) as r:return json.loads(r.read())
    except Exception as e:return {"__err":str(e)}

def main():
    feed={"ts":time.strftime("%Y-%m-%d %H:%M:%S"),"base":BASE}
    # 1) 多条不同话题对话，造账本
    qlist=["量子计算最有希望的应用是什么？","项目进度有点焦虑，怎么办？","推荐一本关于记忆的书"]
    chats=[]
    for q in qlist:
        r=post("/v1/chat/completions",{"model":"him","messages":[{"role":"user","content":q}],"max_tokens":180})
        him=r.get("him",{})
        chats.append({"q":q,"answer":(r.get("choices",[{}])[0].get("message",{}).get("content","")),"him":him})
        print("chat:",q[:20],"=> him.tag=",him.get("tag"),"cell=",him.get("cell"))
    feed["chats"]=chats
    # 2) 触发真梦（家长按“睡”）
    print("\n触发 /him/sleep（真跑夜环，云元格重演）...")
    sl=post("/him/sleep",{},t=180)
    feed["sleep"]=sl
    print("sleep =>",json.dumps(sl,ensure_ascii=False))
    # 3) 抓全端点
    time.sleep(1)
    for p in ["/health","/v1/models","/him/activity","/him/dreams","/him/pending",
              "/him/capabilities","/him/body","/him/checkup"]:
        k=p.strip("/").replace("/","_")
        feed[k]=get(p)
        v=feed[k]
        print(p,"=>",("dreams="+str(v.get("count")) if k=="him_dreams" else
                       "events="+str(len(v.get("events",[]))) if k=="him_activity" else
                       json.dumps(v,ensure_ascii=False)[:120]))
    json.dump(feed,open(SAMPLE,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
    print("\nSAVED:",SAMPLE,os.path.getsize(SAMPLE),"bytes")
    return feed

if __name__=="__main__":main()
