import asyncio
from playwright.async_api import async_playwright
post=open('/tmp/postpath').read().strip()
P=['/','/services/','/services/backup-recovery/','/pricing/','/about-us/','/blog/','/contact-us/',post]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h in [(1440,900),(390,844)]:
            pg=await b.new_page(viewport={'width':w,'height':h}); errs=[]
            pg.on('pageerror',lambda e: errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
            for i,u in enumerate(P):
                await pg.goto('http://localhost:8800'+u); await pg.wait_for_timeout(1800)
                await pg.screenshot(path=f'c4_{i}_{w}.png', full_page=True)
            print(w,'errors',errs[:4])
        pg=await b.new_page(viewport={'width':1440,'height':900})
        await pg.goto('http://localhost:8800/contact-us/'); await pg.fill('input[name=contact_name]','Test User'); await pg.fill('input[name=contact_email]','t@example.com'); await pg.fill('input[name=contact_website]','example.com')
        await pg.click('#pn-form button[type=submit]'); await pg.wait_for_timeout(2000); print('contact ->', pg.url, await pg.evaluate("[document.querySelector('#pn-form').hidden, document.querySelector('#pn-sent').hidden]"))
        await pg.fill('#pn-sub','sub@example.com'); await pg.click('.sub button'); await pg.wait_for_timeout(1500); print('subscribe ->', pg.url, await pg.evaluate("(document.querySelector('.fok')||{}).textContent"))
        await b.close()
asyncio.run(main())
