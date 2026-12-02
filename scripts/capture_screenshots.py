"""
Visual Quality Assurance & Screenshot Capture Script
Captures full-page screenshots of all 5 pages at desktop and mobile resolutions.
"""

import os
import asyncio
from playwright.async_api import async_playwright

PAGES = [
    {"name": "01_home", "path": "/"},
    {"name": "02_about", "path": "/about"},
    {"name": "03_process", "path": "/process"},
    {"name": "04_journey", "path": "/journey"},
    {"name": "05_contact", "path": "/contact"},
    {"name": "06_privacy", "path": "/privacy"},
    {"name": "07_terms", "path": "/terms"}
]

BASE_URL = "http://127.0.0.1:8085"
OUTPUT_DIR = "screenshots"


async def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    async with async_playwright() as p:
        browser = await p.chromium.launch()

        # 1. Desktop Viewport (1440x900)
        context_desktop = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await context_desktop.new_page()

        for item in PAGES:
            url = f"{BASE_URL}{item['path']}"
            await page.goto(url, wait_until="networkidle")
            # Dismiss cookie banner for clean visual capture
            try:
                await page.click("#cookie-accept-all", timeout=1000)
            except:
                pass
            await page.wait_for_timeout(300)
            shot_path = os.path.join(OUTPUT_DIR, f"{item['name']}_desktop.png")
            await page.screenshot(path=shot_path, full_page=True)
            print(f"[Desktop Captured]: {shot_path}")

        await context_desktop.close()

        # 2. Mobile Viewport (iPhone 14 / 390x844)
        context_mobile = await browser.new_context(
            viewport={"width": 390, "height": 844},
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1"
        )
        page_m = await context_mobile.new_page()

        for item in PAGES:
            url = f"{BASE_URL}{item['path']}"
            await page_m.goto(url, wait_until="networkidle")
            shot_path = os.path.join(OUTPUT_DIR, f"{item['name']}_mobile.png")
            await page_m.screenshot(path=shot_path, full_page=True)
            print(f"[Mobile Captured]: {shot_path}")

        # 3. Test Form Interaction on Contact Page
        print("\n--- Testing Contact Form Interaction ---")
        await page_m.goto(f"{BASE_URL}/contact", wait_until="networkidle")
        await page_m.fill("#full_name", "Canadian Prairie Grower")
        await page_m.fill("#email", "grower@albertafarms.ca")
        await page_m.select_option("#inquiry_type", "Farmer & Grower Partnerships")
        await page_m.fill("#message", "We harvest canola in Strathcona County and would like to discuss supply delivery schedules.")
        await page_m.wait_for_timeout(1600) # exceed time check
        await page_m.click("#contact-form button[type='submit']")
        await page_m.wait_for_selector("#form-alert.success", timeout=5000)
        success_text = await page_m.inner_text("#form-alert.success")
        print(f"Success Alert Text: '{success_text}'")

        await context_mobile.close()
        await browser.close()
        print("\nAll screenshot tests and live interactions completed successfully.")

if __name__ == "__main__":
    asyncio.run(main())

