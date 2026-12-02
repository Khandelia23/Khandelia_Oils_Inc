import asyncio
import os
import sys
from playwright.async_api import async_playwright

async def verify_captions():
    os.makedirs("screenshots/mobile_captions", exist_ok=True)
    port = 8000
    base_url = f"http://127.0.0.1:{port}"

    checks = [
        {"route": "/", "img": ".facility-fullscreen-img", "badge": ".facility-render-notice", "name": "home_facility"},
        {"route": "/about", "img": ".story-carousel-track", "badge": ".carousel-concept-tag", "name": "about_carousel"},
        {"route": "/process", "img": ".node-oil .process-stage-img", "badge": ".node-oil .stream-corner-pill", "name": "process_oil"},
        {"route": "/process", "img": ".node-meal .process-stage-img", "badge": ".node-meal .stream-corner-pill", "name": "process_meal"},
        {"route": "/journey", "img": ".journey-field-img", "badge": ".placeholder-watermark-pill", "name": "journey_field"},
    ]

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        all_passed = True

        # 1. Mobile (375px & 393px): Badge MUST be below image (zero overlap)
        for w, h in [(375, 667), (393, 852)]:
            for item in checks:
                page = await browser.new_page(viewport={"width": w, "height": h})
                await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true'); localStorage.setItem('khandelia_cookie_consent', JSON.stringify({essential:true,analytics:false,timestamp:Date.now()}));")
                await page.goto(f"{base_url}{item['route']}", wait_until="networkidle")
                await page.evaluate("() => { const b = document.getElementById('cookie-consent-banner'); if (b) b.style.display = 'none'; }")
                await page.wait_for_timeout(250)

                res = await page.evaluate("""(sel) => {
                    const img = document.querySelector(sel.img);
                    const badge = document.querySelector(sel.badge);
                    const ir = img.getBoundingClientRect();
                    const br = badge.getBoundingClientRect();
                    const pos = window.getComputedStyle(badge).position;
                    const scrollW = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth);
                    const vw = document.documentElement.clientWidth;
                    return {
                        pos,
                        belowImage: br.top >= ir.bottom - 1,
                        imgBottom: Math.round(ir.bottom),
                        badgeTop: Math.round(br.top),
                        hasHScroll: scrollW > vw
                    };
                }""", {"img": item["img"], "badge": item["badge"]})

                passed = res["pos"] == "static" and res["belowImage"] and not res["hasHScroll"]
                if not passed:
                    all_passed = False

                if w == 393:
                    loc = page.locator(item["badge"]).first
                    await loc.scroll_into_view_if_needed()
                    await page.wait_for_timeout(150)
                    await page.screenshot(path=f"screenshots/mobile_captions/{item['name']}_393.png")

                print(f"[{'PASS' if passed else 'FAIL'}] {w}px {item['name']} | pos={res['pos']} | belowImage={res['belowImage']} (imgBot={res['imgBottom']}, badgeTop={res['badgeTop']}) | HScroll={res['hasHScroll']}")
                await page.close()

        # 2. Tablet (768px) & Desktop (1440px): Badges remain position: absolute (untouched)
        for w, h in [(768, 1024), (1440, 900)]:
            for item in checks:
                page = await browser.new_page(viewport={"width": w, "height": h})
                await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true');")
                await page.goto(f"{base_url}{item['route']}", wait_until="networkidle")
                await page.wait_for_timeout(200)
                pos = await page.evaluate("(s) => window.getComputedStyle(document.querySelector(s)).position", item["badge"])
                passed = pos == "absolute"
                if not passed:
                    all_passed = False
                print(f"[{'PASS' if passed else 'FAIL'}] {w}px {item['name']} | pos={pos} (expected absolute)")
                await page.close()

        await browser.close()
        return all_passed

if __name__ == "__main__":
    ok = asyncio.run(verify_captions())
    sys.exit(0 if ok else 1)

