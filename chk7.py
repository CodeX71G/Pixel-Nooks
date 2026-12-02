import asyncio
from playwright.async_api import async_playwright
post=open('/tmp/postpath').read().strip()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for theme in ['dark','light']:
            ctx=await b.new_context(viewport={'width':1440,'height':900}); pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
            await pg.goto('http://localhost:8800/'); await pg.evaluate(f"localStorage.setItem('pixelnooks-theme','{theme}')"); await pg.reload(); await pg.wait_for_timeout(2500)
            await pg.screenshot(path=f'e_{theme}_hero.png')
            await pg.evaluate("document.querySelector('.story .rv').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(1700); await pg.screenshot(path=f'e_{theme}_story.png')
            await pg.evaluate("document.querySelector('#pn-console').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(900); await pg.screenshot(path=f'e_{theme}_con.png')
            await pg.evaluate("document.querySelector('#plans').scrollIntoView({block:'start'})"); await pg.wait_for_timeout(900); await pg.screenshot(path=f'e_{theme}_plans.png')
            await pg.evaluate("document.querySelector('.tgrid').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(1000); await pg.hover('.tcard'); await pg.wait_for_timeout(700); await pg.screenshot(path=f'e_{theme}_team.png')
            await pg.evaluate("document.querySelector('.bgrid').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(1000); await pg.hover('.bcard'); await pg.wait_for_timeout(700); await pg.screenshot(path=f'e_{theme}_blog.png')
            await pg.evaluate("document.getElementById('pn-pt').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(5200); await pg.screenshot(path=f'e_{theme}_cta.png')
            await pg.goto('http://localhost:8800/contact-us/'); await pg.wait_for_timeout(900); await pg.screenshot(path=f'e_{theme}_contact.png')
            await pg.goto('http://localhost:8800/services/'); await pg.wait_for_timeout(1200); await pg.screenshot(path=f'e_{theme}_svcs.png')
            await pg.goto('http://localhost:8800'+post); await pg.wait_for_timeout(900); await pg.screenshot(path=f'e_{theme}_post.png')
            print(theme, errs); await ctx.close()
        await b.close()
asyncio.run(main())
