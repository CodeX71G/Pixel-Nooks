import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1440,'height':900}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8800/'); await pg.wait_for_timeout(2500); await pg.screenshot(path='c5_home.png')
        await pg.evaluate("document.getElementById('pn-console').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(1500); await pg.screenshot(path='c5_con.png')
        await pg.evaluate("document.getElementById('pn-pt').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(4500); await pg.screenshot(path='c5_cta.png')
        await pg.goto('http://localhost:8800/services/server-management/'); await pg.wait_for_timeout(3000); await pg.screenshot(path='c5_svc.png')
        pg2=await b.new_page(viewport={'width':390,'height':844}); await pg2.goto('http://localhost:8800/'); await pg2.wait_for_timeout(1500); await pg2.click('.pn-mt'); await pg2.wait_for_timeout(300); await pg2.screenshot(path='c5_mob.png')
        print(errs); await b.close()
asyncio.run(main())
