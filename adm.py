import asyncio
from playwright.async_api import async_playwright
pages=['pixelnooks-settings','pixelnooks-verification','pixelnooks-reviews','pixelnooks-team','pixelnooks-content','pixelnooks-subscribers','pixelnooks-messages','pixelnooks-services','pixelnooks-pricing','pixelnooks-maintenance','pixelnooks-social']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=await b.new_page()
        await pg.goto('http://localhost:8800/wp-login.php'); await pg.fill('#user_login','admin'); await pg.fill('#user_pass','adminpass123'); await pg.click('#wp-submit'); await pg.wait_for_timeout(1500)
        for s in pages:
            r=await pg.goto('http://localhost:8800/wp-admin/admin.php?page='+s); t=await pg.content()
            bad=[x for x in ['Fatal error','Warning</b>','Notice</b>','Deprecated</b>'] if x in t and 'wordpress.org' not in t[t.find(x):t.find(x)+400]]
            print(s, r.status, bad, (await pg.locator('h1').first.text_content() or '').strip()[:40])
        await b.close()
asyncio.run(main())
