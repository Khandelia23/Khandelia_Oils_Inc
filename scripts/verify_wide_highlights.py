import asyncio
from playwright.async_api import async_playwright

async def verify():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        
        # 1. Desktop Full HD Viewport (1920px)
        page_1920 = await browser.new_page(viewport={'width': 1920, 'height': 1080})
        await page_1920.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page_1920.wait_for_timeout(1000)
        
        bar_1920 = page_1920.locator('.highlights-bar').first
        await bar_1920.screenshot(path='screenshots/verify_wide_1920.png')
        
        # Context screenshot (Hero bottom + Highlights Bar + Facility Top)
        await page_1920.screenshot(
            path='screenshots/verify_wide_1920_context.png',
            clip={'x': 0, 'y': 550, 'width': 1920, 'height': 480}
        )
        await page_1920.close()
        
        # 2. Desktop Standard Viewport (1440px)
        page_1440 = await browser.new_page(viewport={'width': 1440, 'height': 900})
        await page_1440.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page_1440.wait_for_timeout(500)
        bar_1440 = page_1440.locator('.highlights-bar').first
        await bar_1440.screenshot(path='screenshots/verify_wide_1440.png')
        await page_1440.close()

        # 3. Tablet Viewport (768px)
        page_tab = await browser.new_page(viewport={'width': 768, 'height': 1024})
        await page_tab.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page_tab.wait_for_timeout(500)
        bar_tab = page_tab.locator('.highlights-bar').first
        await bar_tab.screenshot(path='screenshots/verify_wide_tablet.png')
        await page_tab.close()

        # 4. Mobile Viewport (390px)
        page_mob = await browser.new_page(viewport={'width': 390, 'height': 844})
        await page_mob.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page_mob.wait_for_timeout(500)
        bar_mob = page_mob.locator('.highlights-bar').first
        await bar_mob.screenshot(path='screenshots/verify_wide_mobile.png')
        await page_mob.close()

        await browser.close()
        
    print('Screenshots captured successfully!')

asyncio.run(verify())

