import asyncio
from playwright.async_api import async_playwright

async def capture():
    async with async_playwright() as p:
        browser = await p.chromium.launch()

        # 1. Desktop Header (1440px)
        page = await browser.new_page(viewport={"width": 1440, "height": 800}, device_scale_factor=2)
        await page.goto("http://127.0.0.1:8085/", wait_until="networkidle")
        header = page.locator("header.site-header")
        await header.screenshot(path="C:/Users/Shivam AI/.gemini/antigravity/brain/d835d498-7f5f-4283-8519-cbc4687d9d29/verify_new_header_desktop.png")
        print("Captured verify_new_header_desktop.png")

        # 2. Mobile Header (390px)
        page_m = await browser.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        await page_m.goto("http://127.0.0.1:8085/", wait_until="networkidle")
        header_m = page_m.locator("header.site-header")
        await header_m.screenshot(path="C:/Users/Shivam AI/.gemini/antigravity/brain/d835d498-7f5f-4283-8519-cbc4687d9d29/verify_new_header_mobile.png")
        print("Captured verify_new_header_mobile.png")

        # 3. About Page Bottles
        page_a = await browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
        await page_a.goto("http://127.0.0.1:8085/about", wait_until="networkidle")
        await page_a.evaluate("const c = document.getElementById('cookie-consent-banner'); if (c) c.remove();")
        story = page_a.locator("section[aria-labelledby='story-heading']")
        await story.scroll_into_view_if_needed()
        await story.screenshot(path="C:/Users/Shivam AI/.gemini/antigravity/brain/d835d498-7f5f-4283-8519-cbc4687d9d29/verify_about_bottles.png")
        print("Captured verify_about_bottles.png")

        # 4. Process Page Bottles
        page_pr = await browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
        await page_pr.goto("http://127.0.0.1:8085/process", wait_until="networkidle")
        await page_pr.evaluate("const c = document.getElementById('cookie-consent-banner'); if (c) c.remove();")
        products = page_pr.locator("#products")
        await products.scroll_into_view_if_needed()
        await products.screenshot(path="C:/Users/Shivam AI/.gemini/antigravity/brain/d835d498-7f5f-4283-8519-cbc4687d9d29/verify_process_bottles.png")
        print("Captured verify_process_bottles.png")

        await browser.close()
        print("All verification screenshots captured!")

asyncio.run(capture())

