import asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); d=await b.new_page(viewport={'width':1440,'height':900})
        await d.goto('http://localhost:8800/'); await d.evaluate("document.querySelector('.story .chat').scrollIntoView({block:'center'})"); await d.wait_for_timeout(1500)
        r=await d.evaluate("""(()=>{const c=document.querySelector('.story .chat'),a=document.querySelector('.story article.panel');
        const cs=[...c.children], last=cs[cs.length-1]; const lm=last.lastElementChild||last;
        const cb=c.getBoundingClientRect(), lb=lm.getBoundingClientRect();
        const ab=a.getBoundingClientRect(), g=a.querySelector('.rgrid').getBoundingClientRect(), f=a.lastElementChild.getBoundingClientRect();
        return {chatH:Math.round(cb.height), chatEmptyBelowLastMsg:Math.round(cb.bottom-lb.bottom), reportH:Math.round(ab.height), reportGapAboveFooter:Math.round(f.top-g.bottom)}})()""")
        print(r); await d.screenshot(path='/home/claude/v4/eq2.png'); await b.close()
asyncio.run(m())
