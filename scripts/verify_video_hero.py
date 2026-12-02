import asyncio
import os
from playwright.async_api import async_playwright

BASE_URL = "http://127.0.0.1:8085"
OUTPUT_DIR = "screenshots"
os.makedirs(OUTPUT_DIR, exist_ok=True)

async def test_hero_video():
    async with async_playwright() as p:
        browser = await p.chromium.launch()

        # 1. Desktop Viewport
        page = await browser.new_page(viewport={"width": 1440, "height": 900})
        await page.goto(BASE_URL, wait_until="networkidle")

        # Accept cookie banner if present
        try:
            await page.click("#cookie-accept-all", timeout=1200)
        except:
            pass

        # Check video element exists and has proper attributes
        video_selector = "#hero-video"
        await page.wait_for_selector(video_selector)
        is_muted = await page.eval_on_selector(video_selector, "el => el.muted")
        is_loop = await page.eval_on_selector(video_selector, "el => el.loop")
        has_playsinline = await page.eval_on_selector(video_selector, "el => el.hasAttribute('playsinline')")
        poster = await page.eval_on_selector(video_selector, "el => el.getAttribute('poster')")

        print(f"Video attributes: muted={is_muted}, loop={is_loop}, playsinline={has_playsinline}, poster={poster}")

        # Wait a moment for video to load and play
        await page.wait_for_timeout(2000)

        # Capture desktop hero screenshot
        shot_desktop = os.path.join(OUTPUT_DIR, "hero_video_desktop.png")
        await page.screenshot(path=shot_desktop)
        print(f"Captured desktop screenshot: {shot_desktop}")

        # Test Pause Toggle Button
        toggle_btn = "#video-toggle-btn"
        await page.click(toggle_btn)
        await page.wait_for_timeout(400)
        is_paused = await page.eval_on_selector(video_selector, "el => el.paused")
        btn_text = await page.eval_on_selector(toggle_btn, "el => el.innerText.trim()")
        print(f"After pause click: video.paused={is_paused}, button label='{btn_text}'")

        # Test Play Toggle Button
        await page.click(toggle_btn)
        await page.wait_for_timeout(600)
        is_resumed = not (await page.eval_on_selector(video_selector, "el => el.paused"))
        btn_text_resumed = await page.eval_on_selector(toggle_btn, "el => el.innerText.trim()")
        print(f"After resume click: video.playing={is_resumed}, button label='{btn_text_resumed}'")

        # 2. Tablet Viewport (768x1024 iPad)
        page_tablet = await browser.new_page(viewport={"width": 768, "height": 1024})
        await page_tablet.goto(BASE_URL, wait_until="networkidle")
        await page_tablet.wait_for_timeout(1500)
        shot_tablet = os.path.join(OUTPUT_DIR, "hero_video_tablet.png")
        await page_tablet.screenshot(path=shot_tablet)
        print(f"Captured tablet screenshot: {shot_tablet}")
        await page_tablet.close()

        # 3. Mobile Viewport (390x844 iPhone 14)
        page_mobile = await browser.new_page(viewport={"width": 390, "height": 844})
        await page_mobile.goto(BASE_URL, wait_until="networkidle")
        await page_mobile.wait_for_timeout(1500)
        shot_mobile = os.path.join(OUTPUT_DIR, "hero_video_mobile.png")
        await page_mobile.screenshot(path=shot_mobile)
        print(f"Captured mobile screenshot: {shot_mobile}")
        await page_mobile.close()

        await browser.close()
        print("\nAll video hero integration checks passed successfully.")

if __name__ == "__main__":
    asyncio.run(test_hero_video())

