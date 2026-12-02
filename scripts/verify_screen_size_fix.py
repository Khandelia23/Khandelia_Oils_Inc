import asyncio
from playwright.async_api import async_playwright

VIEWPORTS = [
    {"name": "desktop_1920", "width": 1920, "height": 1080},
    {"name": "laptop_1440", "width": 1440, "height": 900},
    {"name": "tablet_1024", "width": 1024, "height": 768},
    {"name": "mobile_390", "width": 390, "height": 844},
]

ARTIFACT_DIR = r"C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for vp in VIEWPORTS:
            page = await browser.new_page(viewport={"width": vp["width"], "height": vp["height"]})
            await page.goto("http://127.0.0.1:8085/", wait_until="networkidle")
            
            # Viewport screenshot centered on facility showcase
            facility_elem = page.locator(".section-facility-showcase")
            if await facility_elem.count() > 0:
                await facility_elem.scroll_into_view_if_needed()
                await page.wait_for_timeout(300)
                await page.screenshot(path=f"{ARTIFACT_DIR}/screen_fix_{vp['name']}_viewport.png")
                await facility_elem.screenshot(path=f"{ARTIFACT_DIR}/screen_fix_{vp['name']}_card.png")
            
            # Full page screenshot to confirm sections 4 & 5 removal
            await page.screenshot(path=f"{ARTIFACT_DIR}/screen_fix_{vp['name']}_fullpage.png", full_page=True)
            await page.close()
        await browser.close()
    print("Screenshots captured successfully!")

if __name__ == "__main__":
    asyncio.run(main())
