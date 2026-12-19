# -*- coding: utf-8 -*-
# Stamp: JayLi·SHA1988
"""用 playwright 对观察窗截图（file:// 走内嵌真实数据）。"""
import asyncio, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HTML = os.path.join(ROOT, "him-observatory.html")

async def main():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        await page.goto("file:///" + HTML.replace("\\", "/"))
        await page.wait_for_timeout(1200)
        # 停掉定时刷新，展开所有下拉族
        await page.evaluate("window.__t=setInterval(()=>{},999999)")
        await page.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        await page.wait_for_timeout(300)
        # 直接调 send() 注入一条对话（绕过点击命中问题）
        await page.fill("#input", "量子计算最有希望的应用是什么？")
        await page.evaluate("send()")
        await page.wait_for_timeout(600)
        # 用 JS 移除定时器避免截图抖动
        out = os.path.join(HERE, "观察窗_截图.png")
        await page.screenshot(path=out, full_page=True, animations="disabled")
        print("SHOT:", out, os.path.getsize(out), "bytes")
        print("PAGE ERRORS:", errs if errs else "none")
        for sel in ["#cAct2","#cDream2","#cPend2","#connText","#healthBox","#bodyBox","#thread"]:
            txt=(await page.text_content(sel))[:70]
            print(sel,"=>",txt)
        # 布局诊断：send 按钮和 composer 的位置
        diag=await page.evaluate("""()=>{const s=document.querySelector('#send').getBoundingClientRect();
          const c=document.querySelector('.composer').getBoundingClientRect();
          const t=document.querySelector('#thread').getBoundingClientRect();
          return {send:{x:s.x,y:s.y,w:s.width,h:s.height},composer:{y:c.y,h:c.height},thread:{y:t.y,h:t.height}};}""")
        print("LAYOUT:", diag)
        await browser.close()

asyncio.run(main())
