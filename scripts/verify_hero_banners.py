import asyncio
import os
import sys
from playwright.async_api import async_playwright

async def verify_banners():
    os.makedirs("screenshots/hero_banners", exist_ok=True)
    port = 8000
    base_url = f"http://127.0.0.1:{port}"

    pages = [
        {"route": "/about", "banner": ".about-hero-banner", "overlay": ".about-hero-overlay", "name": "about"},
        {"route": "/process", "banner": ".process-hero-banner", "overlay": ".process-hero-overlay", "name": "process"},
        {"route": "/journey", "banner": ".journey-hero-banner", "overlay": ".journey-hero-overlay", "name": "journey"},
        {"route": "/contact", "banner": ".contact-hero-banner", "overlay": ".contact-hero-overlay", "name": "contact"},
        {"route": "/privacy", "banner": ".privacy-hero-banner", "overlay": None, "name": "privacy"},
        {"route": "/terms", "banner": ".terms-hero-banner", "overlay": None, "name": "terms"},
    ]
    viewports = [
        (375, 667), (393, 852),
        (768, 1024), (1024, 768),
        (1280, 800), (1366, 768),
        (1440, 900)
    ]

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        all_passed = True

        for w, h in viewports:
            for item in pages:
                page = await browser.new_page(viewport={"width": w, "height": h})
                await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true'); localStorage.setItem('khandelia_cookie_consent', JSON.stringify({essential:true,analytics:false,timestamp:Date.now()}));")
                await page.goto(f"{base_url}{item['route']}", wait_until="networkidle")
                await page.evaluate("() => { const b = document.getElementById('cookie-consent-banner'); if (b) b.style.display = 'none'; }")
                await page.wait_for_timeout(150)

                res = await page.evaluate("""(sel) => {
                    const vw = document.documentElement.clientWidth;
                    const scrollW = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth);
                    const banner = document.querySelector(sel.banner);
                    const target = sel.overlay ? document.querySelector(sel.overlay) : banner;
                    const bgImg = window.getComputedStyle(target).backgroundImage;
                    const isDirectional = bgImg.includes('75deg') || bgImg.includes('90deg');
                    const br = banner.getBoundingClientRect();
                    return {
                        hasHScroll: scrollW > vw,
                        isDirectional,
                        bannerH: Math.round(br.height)
                    };
                }""", {"banner": item["banner"], "overlay": item["overlay"]})

                passed = (not res["hasHScroll"]) and res["isDirectional"] and res["bannerH"] >= 200
                if not passed:
                    all_passed = False

                if w == 393:
                    await page.locator(item["banner"]).screenshot(path=f"screenshots/hero_banners/{item['name']}_393.png")

                print(f"[{'PASS' if passed else 'FAIL'}] {w}x{h} {item['route']} | directional={res['isDirectional']} | H={res['bannerH']}px | HScroll={res['hasHScroll']}")
                await page.close()

        await browser.close()
        return all_passed

if __name__ == "__main__":
    ok = asyncio.run(verify_banners())
    sys.exit(0 if ok else 1)

