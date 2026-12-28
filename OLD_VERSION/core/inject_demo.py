# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""把真实抓取的样本内嵌进观察窗HTML，使 file:// 离线预览也能显示真数据。"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
p = os.path.join(ROOT, "him-observatory.html")
s = open(p, encoding="utf-8").read()
demo = open(os.path.join(HERE, "_demo_embed.json"), encoding="utf-8").read()

inject = 'const DEMO = ' + demo + ';\nconst IS_FILE = location.protocol === "file:";\n'
s = s.replace('const BASE = location.protocol', inject + 'const BASE = location.protocol', 1)

old = '''async function api(path, opt){
  try{
    const r = await fetch(BASE+path, opt);
    return await r.json();
  }catch(e){ return {__err:String(e)}; }
}'''
new = '''async function api(path, opt){
  if(IS_FILE){
    const map={"/health":DEMO.health,"/v1/models":DEMO.models,"/him/activity":DEMO.activity,
      "/him/dreams":{dreams:DEMO.dreams,count:DEMO.dreams.length},"/him/pending":DEMO.pending,
      "/him/capabilities":{hands:[],count:0},"/him/body":DEMO.body,"/him/checkup":DEMO.checkup};
    if(path in map) return map[path];
    return {__err:"离线演示：无此端点"};
  }
  try{
    const r = await fetch(BASE+path, opt);
    return await r.json();
  }catch(e){ return {__err:String(e)}; }
}'''
assert old in s, "api func not found"
s = s.replace(old, new, 1)

old2 = """  const r=await api('/v1/chat/completions',{method:'POST',headers:{'Content-Type':'application/json'},
    body:JSON.stringify({model:'him',messages:[{role:'user',content:text}]})});"""
new2 = """  let r;
  if(IS_FILE){
    const c=DEMO.chats[window.__demoIdx=(window.__demoIdx||0)%DEMO.chats.length]; window.__demoIdx++;
    r={choices:[{message:{content:c.answer}}],him:c.him};
  }else{
    r=await api('/v1/chat/completions',{method:'POST',headers:{'Content-Type':'application/json'},
      body:JSON.stringify({model:'him',messages:[{role:'user',content:text}]})});
  }"""
assert old2 in s, "send func not found"
s = s.replace(old2, new2, 1)

open(p, "w", encoding="utf-8").write(s)
print("injected ok, size =", len(s))
