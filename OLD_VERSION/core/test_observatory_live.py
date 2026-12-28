# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""观察窗真机验证（http 连线模式）：CORS/真实端点/真对话/截图。"""
import asyncio, os
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"观察窗_真机连线.png")
URL="http://127.0.0.1:11437/"

async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch()
        pg=await b.new_page(viewport={"width":1440,"height":920})
        errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
        await pg.goto(URL,wait_until="networkidle")
        await pg.wait_for_timeout(1500)
        # IS_FILE 应为 false（真连线）
        isfile=await pg.evaluate("IS_FILE")
        conn=await pg.text_content("#connText")
        # 现场触发一场真梦（验证 /him/sleep + 梦下拉），需先有对话账
        await pg.fill("#input","记忆和遗忘是什么关系？")
        await pg.evaluate("send()")
        await pg.wait_for_timeout(2500)
        await pg.evaluate("""async()=>{await fetch(BASE+'/him/sleep',{method:'POST',headers:{'Content-Type':'application/json'},body:'{}'});}""")
        await pg.wait_for_timeout(4000)
        await pg.evaluate("refreshAll()")
        await pg.wait_for_timeout(1000)
        cact=await pg.text_content("#cAct2"); cdream=await pg.text_content("#cDream2")
        cp=await pg.text_content("#cPend2")
        print("IS_FILE=",isfile," conn=",conn," 行为=",cact," 梦=",cdream," 待办=",cp)
        # 真发一条对话（走云元格）
        await pg.fill("#input","用一句话说明你和云端模型的关系")
        await pg.evaluate("send()")
        await pg.wait_for_timeout(4000)
        # 检查最后一条 him 回答
        last=await pg.evaluate("""()=>{const ms=document.querySelectorAll('.msg.him .bubble');
          return ms.length?ms[ms.length-1].textContent.slice(0,120):'(none)';}""")
        print("真实回答 =>",last)
        src=await pg.evaluate("""()=>{const ms=document.querySelectorAll('.msg.him .src');
          return ms.length?ms[ms.length-1].textContent:'(none)';}""")
        print("来路签名 =>",src)
        await pg.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        await pg.screenshot(path=OUT,full_page=True,animations="disabled")
        print("SHOT:",OUT,os.path.getsize(OUT),"bytes")
        print("PAGE ERRORS:",errs if errs else "none")
        await b.close()

asyncio.run(main())
