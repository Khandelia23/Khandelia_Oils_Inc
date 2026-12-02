import asyncio
from playwright.async_api import async_playwright

async def verify():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        
        # 1. Desktop Viewport (1440px)
        page_d = await browser.new_page(viewport={'width': 1440, 'height': 900})
        await page_d.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page_d.wait_for_timeout(1000)
        
        bar_d = page_d.locator('.highlights-bar').first
        await bar_d.screenshot(path='screenshots/verify_highlights_cream_desktop.png')
        
        # Context screenshot (Hero bottom + Highlights Bar + Facility Top)
        await page_d.screenshot(
            path='screenshots/verify_highlights_cream_context.png',
            clip={'x': 0, 'y': 500, 'width': 1440, 'height': 420}
        )
        await page_d.close()
        
        # 2. Tablet Viewport (768px)
        page_t = await browser.new_page(viewport={'width': 768, 'height': 1024})
        await page_t.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page_t.wait_for_timeout(500)
        bar_t = page_t.locator('.highlights-bar').first
        await bar_t.screenshot(path='screenshots/verify_highlights_cream_tablet.png')
        await page_t.close()

        # 3. Mobile Viewport (390px)
        page_m = await browser.new_page(viewport={'width': 390, 'height': 844})
        await page_m.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page_m.wait_for_timeout(500)
        bar_m = page_m.locator('.highlights-bar').first
        await bar_m.screenshot(path='screenshots/verify_highlights_cream_mobile.png')
        await page_m.close()

        await browser.close()
        
    print('Screenshots captured successfully!')

asyncio.run(verify())

