import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        errs=[]
        for w,h,tag in [(1440,900,'d'),(390,844,'m')]:
            pg=await b.new_page(viewport={'width':w,'height':h})
            pg.on('pageerror',lambda e:errs.append(str(e)))
            for url,name in [('http://localhost:8800/','home'),('http://localhost:8800/blog/','blog')]:
                await pg.goto(url); await pg.wait_for_timeout(800)
                await pg.evaluate("document.querySelectorAll('.rv,.stg').forEach(e=>e.classList.add('in'))")
                el=await pg.query_selector('.bgrid')
                await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(600)
                await el.screenshot(path=f'/tmp/b_{name}_{tag}.png')
                sw=await pg.evaluate('document.documentElement.scrollWidth')
                print(name,tag,sw)
            # related on a post
            await pg.goto('http://localhost:8800/blog/'); 
            href=await pg.eval_on_selector('.bcard','e=>e.href'); await pg.goto(href); await pg.wait_for_timeout(600)
            await pg.evaluate("document.querySelectorAll('.rv,.stg').forEach(e=>e.classList.add('in'))")
            el=await pg.query_selector('.bgrid')
            if el: await el.scroll_into_view_if_needed(); await el.screenshot(path=f'/tmp/b_post_{tag}.png')
            print('post',tag,await pg.evaluate('document.documentElement.scrollWidth'))
        print('errs',errs)
        await b.close()
asyncio.run(main())
