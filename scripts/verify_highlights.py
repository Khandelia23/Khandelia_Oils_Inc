import asyncio
import os
from playwright.async_api import async_playwright

async def verify():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        
        # 1. Desktop Viewport
        page = await browser.new_page(viewport={'width': 1440, 'height': 900})
        await page.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page.wait_for_timeout(1500)
        
        # Highlights bar element screenshot
        bar = page.locator('.highlights-bar')
        await bar.screenshot(path='screenshots/verify_highlights_desktop.png')
        
        # Mid-page context screenshot (hero bottom + highlights + facility top)
        await page.screenshot(
            path='screenshots/verify_highlights_context_desktop.png',
            clip={'x': 0, 'y': 480, 'width': 1440, 'height': 420}
        )
        await page.close()
        
        # 2. Tablet Viewport
        page_tab = await browser.new_page(viewport={'width': 768, 'height': 1024})
        await page_tab.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page_tab.wait_for_timeout(1000)
        bar_tab = page_tab.locator('.highlights-bar')
        await bar_tab.screenshot(path='screenshots/verify_highlights_tablet.png')
        await page_tab.close()
        
        # 3. Mobile Viewport
        page_mob = await browser.new_page(viewport={'width': 390, 'height': 844})
        await page_mob.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page_mob.wait_for_timeout(1000)
        bar_mob = page_mob.locator('.highlights-bar')
        await bar_mob.screenshot(path='screenshots/verify_highlights_mobile.png')
        await page_mob.close()
        
        await browser.close()
    print('Screenshots captured successfully!')

asyncio.run(verify())
