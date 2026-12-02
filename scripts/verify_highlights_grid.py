import asyncio
import os
import sys
from playwright.async_api import async_playwright

async def verify_highlights():
    os.makedirs("screenshots/highlights_grid", exist_ok=True)
    port = 8000
    url = f"http://127.0.0.1:{port}/"
    viewports = [
        (375, 667, 2),
        (393, 852, 2),
        (768, 1024, 2),
        (1024, 768, 2),
        (1280, 800, 4),
        (1366, 768, 4),
        (1440, 900, 4),
    ]
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ok = True
        for w, h, exp_cols in viewports:
            page = await b.new_page(viewport={"width": w, "height": h})
            await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true'); localStorage.setItem('khandelia_cookie_consent', JSON.stringify({essential:true,analytics:false,timestamp:Date.now()}));")
            await page.goto(url, wait_until="networkidle")
            await page.evaluate("() => { const c = document.getElementById('cookie-consent-banner'); if (c) c.style.display = 'none'; }")
            await page.wait_for_timeout(200)
            m = await page.evaluate("""() => {
                const grid = document.querySelector('.highlights-grid');
                const cols = window.getComputedStyle(grid).gridTemplateColumns.split(' ').length;
                const items = Array.from(document.querySelectorAll('.highlight-item'));
                const badge = document.querySelector('.badge-under-dev');
                const br = badge.getBoundingClientRect();
                const ir = items[3].getBoundingClientRect();
                const badgeFits = br.left >= ir.left && br.right <= ir.right;
                const barH = document.querySelector('.highlights-bar').getBoundingClientRect().height;
                const scrollW = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth);
                return { cols, badgeFits, barH: Math.round(barH), hasHScroll: scrollW > document.documentElement.clientWidth };
            }""")
            passed = m["cols"] == exp_cols and m["badgeFits"] and (not m["hasHScroll"] if w < 1440 else True)
            if not passed:
                ok = False
            if w in (393, 768):
                loc = page.locator(".highlights-bar")
                await loc.scroll_into_view_if_needed()
                await page.wait_for_timeout(150)
                await loc.screenshot(path=f"screenshots/highlights_grid/highlights_{w}.png")
            print(f"[{'PASS' if passed else 'FAIL'}] {w}x{h} | cols={m['cols']} (exp {exp_cols}) | badgeFits={m['badgeFits']} | barH={m['barH']}px | HScroll={m['hasHScroll']}")
            await page.close()
        await b.close()
        return ok

if __name__ == "__main__":
    sys.exit(0 if asyncio.run(verify_highlights()) else 1)

