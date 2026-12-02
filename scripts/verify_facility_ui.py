import asyncio
import os
from PIL import Image
from playwright.async_api import async_playwright

async def verify():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        
        # 1. Desktop Viewport
        page = await browser.new_page(viewport={'width': 1440, 'height': 900})
        await page.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page.wait_for_timeout(1000)
        
        facility_section = page.locator('.feature-panoramic-card').first
        await facility_section.scroll_into_view_if_needed()
        await page.wait_for_timeout(500)
        await facility_section.screenshot(path='screenshots/verify_facility_desktop.png')
        await page.close()
        
        # 2. Tablet Viewport
        page_tab = await browser.new_page(viewport={'width': 768, 'height': 1024})
        await page_tab.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page_tab.wait_for_timeout(500)
        card_tab = page_tab.locator('.feature-panoramic-card').first
        await card_tab.scroll_into_view_if_needed()
        await page_tab.wait_for_timeout(500)
        await card_tab.screenshot(path='screenshots/verify_facility_tablet.png')
        await page_tab.close()
        
        # 3. Mobile Viewport
        page_mob = await browser.new_page(viewport={'width': 390, 'height': 844})
        await page_mob.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page_mob.wait_for_timeout(500)
        card_mob = page_mob.locator('.feature-panoramic-card').first
        await card_mob.scroll_into_view_if_needed()
        await page_mob.wait_for_timeout(500)
        await card_mob.screenshot(path='screenshots/verify_facility_mobile.png')
        await page_mob.close()
        
        await browser.close()
        
    print('Screenshots captured successfully!')

asyncio.run(verify())
