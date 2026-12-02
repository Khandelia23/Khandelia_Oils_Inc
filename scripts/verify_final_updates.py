import asyncio
import os
import sys
from playwright.async_api import async_playwright

async def verify_all():
    os.makedirs("screenshots/final_check", exist_ok=True)
    port = 8000
    base_url = f"http://127.0.0.1:{port}"
    all_passed = True

    async with async_playwright() as p:
        b = await p.chromium.launch()

        # 1. Verify Pause Motion completely removed across all viewports
        for w, h in [(393, 852), (768, 1024), (1280, 800), (1440, 900), (1920, 1080)]:
            page = await b.new_page(viewport={"width": w, "height": h})
            await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true');")
            await page.goto(f"{base_url}/", wait_until="load")
            await page.wait_for_timeout(200)
            has_pause = await page.evaluate("() => !!(document.getElementById('video-toggle-btn') || document.querySelector('.hero-video-controls'))")
            c_pad = await page.evaluate("() => window.getComputedStyle(document.querySelector('.container-wide')).paddingLeft")
            ok = (not has_pause)
            if not ok:
                all_passed = False
            print(f"[{'PASS' if ok else 'FAIL'}] {w}x{h} / | PauseBtnExists={has_pause} | ContainerPadLeft={c_pad}")
            await page.close()

        # 2. Verify About Us Slide 2 new pouring bottle image at 1440x900
        page = await b.new_page(viewport={"width": 1440, "height": 900})
        await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true');")
        await page.goto(f"{base_url}/about", wait_until="networkidle")
        await page.click('.dot-btn[data-slide="1"]')
        await page.wait_for_timeout(500)
        s2 = await page.evaluate("""() => {
            const img = document.querySelector('.story-carousel-slide[data-index="1"] img');
            return {
                complete: img.complete,
                naturalW: img.naturalWidth,
                naturalH: img.naturalHeight,
                src: img.currentSrc.split('/').pop()
            };
        }""")
        s2_ok = s2["complete"] and s2["naturalW"] >= 2000
        if not s2_ok:
            all_passed = False
        await page.locator('.story-carousel').scroll_into_view_if_needed()
        await page.wait_for_timeout(150)
        await page.locator('.story-carousel').screenshot(path="screenshots/final_check/about_slide2_1440.png")
        print(f"[{'PASS' if s2_ok else 'FAIL'}] 1440x900 /about Slide 2 | {s2['naturalW']}x{s2['naturalH']} | src='{s2['src']}'")
        await page.close()

        # 3. Verify wide Desktop layout (1920x1080) across all 7 pages
        page = await b.new_page(viewport={"width": 1920, "height": 1080})
        await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true');")
        for route in ["/", "/about", "/process", "/journey", "/contact", "/privacy", "/terms"]:
            await page.goto(f"{base_url}{route}", wait_until="load")
            await page.wait_for_timeout(150)
            w_info = await page.evaluate("""() => {
                const c = document.querySelector('main .container-wide');
                const r = c.getBoundingClientRect();
                const cs = window.getComputedStyle(c);
                const innerW = r.width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
                return { boxW: Math.round(r.width), padL: cs.paddingLeft, innerW: Math.round(innerW) };
            }""")
            w_ok = w_info["innerW"] >= 1800
            if not w_ok:
                all_passed = False
            print(f"[{'PASS' if w_ok else 'FAIL'}] 1920x1080 {route} | innerContentW={w_info['innerW']}px | sideMargin={w_info['padL']}")
        await page.close()

        await b.close()
        return all_passed

if __name__ == "__main__":
    sys.exit(0 if asyncio.run(verify_all()) else 1)

