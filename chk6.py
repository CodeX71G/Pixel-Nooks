import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1440,'height':900}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8800/'); await pg.wait_for_timeout(800)
        await pg.evaluate("document.querySelector('.story .rv').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(1800); await pg.screenshot(path='d_story.png')
        await pg.evaluate("document.querySelector('.tgrid').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(600); await pg.hover('.tcard'); await pg.wait_for_timeout(800); await pg.screenshot(path='d_team.png')
        await pg.evaluate("document.querySelector('.bgrid').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(500); await pg.hover('.bcard'); await pg.wait_for_timeout(900); await pg.screenshot(path='d_blog.png')
        await pg.evaluate("document.querySelector('.acc').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(500); await pg.hover('.acc .ico'); await pg.wait_for_timeout(800); await pg.screenshot(path='d_acc.png')
        await pg.goto('http://localhost:8800/services/'); await pg.wait_for_timeout(800); await pg.hover('.svc'); await pg.wait_for_timeout(700); await pg.screenshot(path='d_svc.png')
        await pg.goto('http://localhost:8800/contact-us/'); await pg.wait_for_timeout(800); await pg.screenshot(path='d_con.png')
        await pg.goto('http://localhost:8800/contact-us/?contact=success'); await pg.wait_for_timeout(1500); await pg.screenshot(path='d_ok.png', clip={'x':700,'y':80,'width':740,'height':500})
        await pg.goto('http://localhost:8800/blog/'); await pg.wait_for_timeout(800); await pg.screenshot(path='d_blogp.png')
        m=await b.new_page(viewport={'width':390,'height':844}); await m.goto('http://localhost:8800/contact-us/'); await m.wait_for_timeout(800); await m.screenshot(path='d_mcon.png', full_page=True)
        await m.goto('http://localhost:8800/'); await m.evaluate("document.querySelector('.tgrid').scrollIntoView({block:'start'})"); await m.wait_for_timeout(600); await m.screenshot(path='d_mteam.png')
        print(errs); await b.close()
asyncio.run(main())
