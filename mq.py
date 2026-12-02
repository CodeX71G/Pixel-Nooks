import asyncio,sys
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w in [1024,1280,1440]:
            pg=await b.new_page(viewport={'width':w,'height':900})
            await pg.goto('http://localhost:8800/'); await pg.wait_for_timeout(1200)
            r=await pg.evaluate("""()=>{const q=document.querySelector('.qks'),h=document.querySelector('.hero'),c=q.parentElement;const R=e=>{const x=e.getBoundingClientRect();return [Math.round(x.left),Math.round(x.right),Math.round(x.top),Math.round(x.bottom)]};return {qks:R(q),parent:R(c),pcls:c.className,hero:R(h),cards:[...q.children].map(R),hcols:[...h.querySelectorAll(':scope *')].filter(e=>e.querySelector&&e.querySelector('h1')&&e!==h).slice(-1).map(R)}}""")
            print(w,r)
            await pg.screenshot(path=f'/tmp/q{w}.png')
        await b.close()
asyncio.run(m())
