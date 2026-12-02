import asyncio,json,sys
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=await b.new_page(viewport={'width':1920,'height':950})
        await pg.goto('http://localhost:8800/'); await pg.wait_for_timeout(1500)
        r=await pg.evaluate("""()=>{const R=e=>{const x=e.getBoundingClientRect();return [Math.round(x.left),Math.round(x.top),Math.round(x.width),Math.round(x.height)]};
        return {qks:R(document.querySelector('.qks')),cards:[...document.querySelectorAll('.qk')].map(e=>[R(e),...[...e.children].map(R),getComputedStyle(e).padding,getComputedStyle(e.querySelector('b')).fontSize])}}""")
        print(json.dumps(r))
        await pg.screenshot(path=sys.argv[1]); await b.close()
asyncio.run(m())
