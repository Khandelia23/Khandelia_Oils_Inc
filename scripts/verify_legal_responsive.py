import asyncio
import os
import sys
from playwright.async_api import async_playwright

async def verify_legal():
    os.makedirs("screenshots/legal_responsive", exist_ok=True)
    port = 8000
    base_url = f"http://127.0.0.1:{port}"

    viewports = [
        {"name": "mobile_375", "width": 375, "height": 667, "cat": "Mobile"},
        {"name": "mobile_393", "width": 393, "height": 852, "cat": "Mobile"},
        {"name": "tablet_768", "width": 768, "height": 1024, "cat": "Tablet"},
        {"name": "tablet_1024", "width": 1024, "height": 768, "cat": "Tablet"},
        {"name": "laptop_1280", "width": 1280, "height": 800, "cat": "Laptop"},
        {"name": "laptop_1366", "width": 1366, "height": 768, "cat": "Laptop"},
        {"name": "desktop_1440", "width": 1440, "height": 900, "cat": "Desktop"},
    ]
    routes = ["/terms", "/privacy"]

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        all_passed = True

        for vp in viewports:
            w, h, cat = vp["width"], vp["height"], vp["cat"]
            for route in routes:
                page = await browser.new_page(viewport={"width": w, "height": h})
                await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true'); localStorage.setItem('khandelia_cookie_consent', JSON.stringify({essential:true,analytics:false,timestamp:Date.now()}));")
                await page.goto(f"{base_url}{route}", wait_until="networkidle")
                await page.evaluate("() => { const b = document.getElementById('cookie-consent-banner'); if (b) b.style.display = 'none'; }")
                await page.wait_for_timeout(250)

                m = await page.evaluate("""() => {
                    const vw = document.documentElement.clientWidth;
                    const scrollW = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth);
                    const logo = document.querySelector('.brand-logo-img');
                    const lr = logo ? logo.getBoundingClientRect() : null;
                    const logoVisible = logo && lr.width > 50 && lr.height >= 30 && logo.complete && logo.naturalWidth > 0;
                    const metaSep = document.querySelector('.meta-sep');
                    const metaSepHidden = metaSep ? window.getComputedStyle(metaSep).display === 'none' : false;
                    const glanceCols = document.querySelector('.glance-grid') ? window.getComputedStyle(document.querySelector('.glance-grid')).gridTemplateColumns.split(' ').length : 0;
                    const tocCols = document.querySelector('.sidebar-nav') ? window.getComputedStyle(document.querySelector('.sidebar-nav')).gridTemplateColumns.split(' ').length : 0;
                    return {
                        hasHScroll: scrollW > vw,
                        logoVisible,
                        logoW: lr ? Math.round(lr.width) : 0,
                        logoH: lr ? Math.round(lr.height) : 0,
                        metaSepHidden,
                        glanceCols,
                        tocCols
                    };
                }""")

                anchor_ok = True
                if w == 393:
                    await page.screenshot(path=f"screenshots/legal_responsive/{route.strip('/')}_393_top.png")
                    await page.click('.sidebar-nav a[href="#section-3"]')
                    await page.wait_for_timeout(450)
                    sec3_top = await page.evaluate("() => document.getElementById('section-3').getBoundingClientRect().top")
                    anchor_ok = sec3_top >= 58  # Clears 60px-64px sticky header

                if cat == "Mobile":
                    passed = (not m["hasHScroll"]) and m["logoVisible"] and m["metaSepHidden"] and m["glanceCols"] == 2 and m["tocCols"] == 2 and anchor_ok
                elif cat == "Tablet":
                    passed = (not m["hasHScroll"]) and m["logoVisible"] and m["glanceCols"] == 2 and m["tocCols"] == 2
                elif cat == "Laptop":
                    passed = (not m["hasHScroll"]) and m["logoVisible"] and m["glanceCols"] == 2
                else:
                    passed = (not m["hasHScroll"]) and m["logoVisible"]

                if not passed:
                    all_passed = False

                print(f"[{'PASS' if passed else 'FAIL'}] {vp['name']} ({w}x{h}) {route} | HScroll={m['hasHScroll']} | Logo={m['logoW']}x{m['logoH']} ({m['logoVisible']}) | GlanceCols={m['glanceCols']} | TocCols={m['tocCols']} | MetaSepHidden={m['metaSepHidden']} | AnchorOK={anchor_ok}")
                await page.close()

        await browser.close()
        return all_passed

if __name__ == "__main__":
    ok = asyncio.run(verify_legal())
    sys.exit(0 if ok else 1)

