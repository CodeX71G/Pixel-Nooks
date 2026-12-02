import asyncio,sys
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); errs=[]
        for w,h,t in [(1440,900,'d'),(390,844,'m')]:
            pg=await b.new_page(viewport={'width':w,'height':h}); pg.on('pageerror',lambda e:errs.append(str(e)))
            for u in ['services','pricing','about-us']:
                await pg.goto(f'http://localhost:8800/{u}/'); await pg.wait_for_timeout(900)
                await pg.evaluate("document.querySelectorAll('.rv,.stg,.proc').forEach(e=>e.classList.add('in'))"); await pg.wait_for_timeout(700)
                await pg.screenshot(path=f'/tmp/p_{u}_{t}.png',full_page=True)
                print(u,t,await pg.evaluate('document.documentElement.scrollWidth'))
        print(errs); await b.close()
asyncio.run(m())
