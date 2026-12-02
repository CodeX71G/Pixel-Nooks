import asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs=[]
        pg=await b.new_page(viewport={'width':1920,'height':950}); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:8800/'); await pg.wait_for_timeout(1500)
        await pg.evaluate("document.querySelectorAll('.rv,.stg').forEach(e=>e.classList.add('in'))"); await pg.wait_for_timeout(800)
        await pg.screenshot(path='/tmp/q_d.png')
        pg=await b.new_page(viewport={'width':390,'height':844}); await pg.goto('http://localhost:8800/'); await pg.wait_for_timeout(1000)
        await pg.evaluate("document.querySelectorAll('.rv,.stg').forEach(e=>e.classList.add('in'))")
        el=await pg.query_selector('.qks'); await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(600); await el.screenshot(path='/tmp/q_m.png')
        print(await pg.evaluate('document.documentElement.scrollWidth'), errs)
        await b.close()
asyncio.run(m())
