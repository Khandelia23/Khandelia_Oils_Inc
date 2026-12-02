import asyncio
import os
import sys
from playwright.async_api import async_playwright

async def verify_mobile_hero():
    os.makedirs("screenshots/mobile_hero", exist_ok=True)
    port = 8000
    url = f"http://127.0.0.1:{port}/"

    viewports = [
        {"name": "mobile_320", "width": 320, "height": 600, "is_mobile": True},
        {"name": "mobile_375", "width": 375, "height": 667, "is_mobile": True},
        {"name": "mobile_393", "width": 393, "height": 852, "is_mobile": True},
        {"name": "tablet_768", "width": 768, "height": 1024, "is_mobile": False},
        {"name": "desktop_1440", "width": 1440, "height": 900, "is_mobile": False},
    ]

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        all_passed = True

        for vp in viewports:
            w, h = vp["width"], vp["height"]
            page = await browser.new_page(viewport={"width": w, "height": h})
            await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true'); localStorage.setItem('khandelia_cookie_consent', JSON.stringify({essential:true,analytics:false,timestamp:Date.now()}));")
            await page.goto(url, wait_until="networkidle")
            await page.evaluate("() => { const b = document.getElementById('cookie-consent-banner'); if (b) b.style.display = 'none'; }")
            await page.wait_for_timeout(300)

            metrics = await page.evaluate("""() => {
                const vw = document.documentElement.clientWidth;
                const vh = window.innerHeight;
                const scrollW = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth);
                const hero = document.querySelector('.editorial-hero');
                const hr = hero.getBoundingClientRect();
                const highlights = document.querySelector('.highlights-bar');
                const hlr = highlights.getBoundingClientRect();
                const content = document.querySelector('.hero-content');
                const cr = content.getBoundingClientRect();
                const pauseBtn = document.querySelector('#video-toggle-btn');
                const pauseVisible = pauseBtn ? window.getComputedStyle(pauseBtn).display !== 'none' : false;
                const actions = Array.from(document.querySelectorAll('.hero-actions .btn'));
                const btnHeights = actions.map(b => b.getBoundingClientRect().height);
                return {
                    hasHScroll: scrollW > vw,
                    vh,
                    heroTop: hr.top,
                    heroBottom: hr.bottom,
                    heroHeight: hr.height,
                    highlightsTop: hlr.top,
                    contentTop: cr.top,
                    contentBottom: cr.bottom,
                    pauseVisible,
                    btnHeights
                };
            }""")

            if vp["is_mobile"]:
                fills_screen = metrics["heroBottom"] >= metrics["vh"] - 2
                below_fold = metrics["highlightsTop"] >= metrics["vh"] - 2
                pause_hidden = not metrics["pauseVisible"]
                bottom_anchored = metrics["contentTop"] > (metrics["heroTop"] + metrics["heroHeight"] * 0.25)
                btns_ok = all(bh >= 44 for bh in metrics["btnHeights"])
                passed = (not metrics["hasHScroll"]) and fills_screen and below_fold and pause_hidden and bottom_anchored and btns_ok
                if w in (375, 393):
                    await page.screenshot(path=f"screenshots/mobile_hero/{vp['name']}.png", full_page=False)
            else:
                passed = (not metrics["hasHScroll"]) and metrics["pauseVisible"]

            if not passed:
                all_passed = False

            print(f"[{'PASS' if passed else 'FAIL'}] {vp['name']} ({w}x{h}) | HScroll={metrics['hasHScroll']} | HeroBottom={metrics['heroBottom']:.0f}/{metrics['vh']} | HighlightsTop={metrics['highlightsTop']:.0f} | ContentTop={metrics['contentTop']:.0f} | PauseVisible={metrics['pauseVisible']}")
            await page.close()

        await browser.close()
        return all_passed

if __name__ == "__main__":
    res = asyncio.run(verify_mobile_hero())
    sys.exit(0 if res else 1)

