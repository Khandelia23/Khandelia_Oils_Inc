import asyncio
import os
import sys
from playwright.async_api import async_playwright

async def verify_mobile_nav_footer():
    mobile_viewports = [
        {"name": "mobile_320", "width": 320, "height": 600},
        {"name": "mobile_375", "width": 375, "height": 667},
        {"name": "mobile_393", "width": 393, "height": 852},
        {"name": "mobile_430", "width": 430, "height": 932},
    ]
    desktop_tablet_viewports = [
        {"name": "tablet_768", "width": 768, "height": 1024},
        {"name": "desktop_1440", "width": 1440, "height": 900},
    ]
    routes = ["/", "/about", "/process", "/journey", "/contact"]
    port = 8000
    base_url = f"http://127.0.0.1:{port}"

    os.makedirs("screenshots/mobile_nav_footer", exist_ok=True)

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        all_passed = True

        # 1. Test Mobile Viewports across ALL routes
        for vp in mobile_viewports:
            w, h = vp["width"], vp["height"]
            for route in routes:
                page = await browser.new_page(viewport={"width": w, "height": h})
                await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true'); localStorage.setItem('khandelia_cookie_consent', JSON.stringify({essential:true,analytics:false,timestamp:Date.now()}));")
                await page.goto(f"{base_url}{route}", wait_until="networkidle")
                await page.evaluate("() => { const b = document.getElementById('cookie-consent-banner'); if (b) b.style.display = 'none'; }")
                await page.wait_for_timeout(200)

                metrics = await page.evaluate("""() => {
                    const docEl = document.documentElement;
                    const body = document.body;
                    const scrollWidth = Math.max(docEl.scrollWidth, body.scrollWidth);
                    const clientWidth = docEl.clientWidth;
                    const hasHScroll = scrollWidth > clientWidth;

                    // Navbar
                    const navContainer = document.querySelector('.nav-container');
                    const navHeight = navContainer ? navContainer.getBoundingClientRect().height : 0;
                    const logoImg = document.querySelector('.brand-logo-img');
                    const logoHeight = logoImg ? logoImg.getBoundingClientRect().height : 0;
                    const toggleBtn = document.querySelector('.mobile-toggle');
                    const toggleRect = toggleBtn ? toggleBtn.getBoundingClientRect() : null;
                    const boxEl = document.querySelector('.hamburger-box');
                    const boxRect = boxEl ? boxEl.getBoundingClientRect() : null;
                    const innerEl = document.querySelector('.hamburger-inner');
                    const innerRect = innerEl ? innerEl.getBoundingClientRect() : null;
                    const beforeLeft = innerEl ? window.getComputedStyle(innerEl, '::before').left : '';
                    const afterLeft = innerEl ? window.getComputedStyle(innerEl, '::after').left : '';
                    const hamburgerCentered = (toggleRect && boxRect && innerRect) ? (
                        boxRect.left >= toggleRect.left && boxRect.right <= toggleRect.right &&
                        boxRect.top >= toggleRect.top && boxRect.bottom <= toggleRect.bottom &&
                        Math.abs((boxRect.left - toggleRect.left) - (toggleRect.right - boxRect.right)) <= 1.5 &&
                        Math.abs(innerRect.left - boxRect.left) <= 1.0 &&
                        beforeLeft === '0px' && afterLeft === '0px'
                    ) : false;

                    // Footer
                    const footer = document.querySelector('.site-footer');
                    const footerHeight = footer ? footer.getBoundingClientRect().height : 0;
                    const footerStyle = footer ? window.getComputedStyle(footer) : null;
                    const footerPadTop = footerStyle ? parseFloat(footerStyle.paddingTop) : 0;
                    const footerPadBottom = footerStyle ? parseFloat(footerStyle.paddingBottom) : 0;
                    const footerLogo = document.querySelector('.footer-logo-img');
                    const footerLogoH = footerLogo ? footerLogo.getBoundingClientRect().height : 0;

                    // 2-col Navigation + Focus
                    const navCol = document.querySelector('.footer-nav-col');
                    const focusCol = document.querySelector('.footer-focus-col');
                    const navTop = navCol ? navCol.getBoundingClientRect().top : 0;
                    const focusTop = focusCol ? focusCol.getBoundingClientRect().top : 0;
                    const colsSideBySide = Math.abs(navTop - focusTop) < 10;

                    // Legal links horizontal wrap
                    const legalLinks = Array.from(document.querySelectorAll('.footer-bottom-links a'));
                    const legalFlexDir = document.querySelector('.footer-bottom-links') ? window.getComputedStyle(document.querySelector('.footer-bottom-links')).flexDirection : '';

                    // Back to top button
                    const btt = document.querySelector('#back-to-top');
                    const bttRect = btt ? btt.getBoundingClientRect() : null;

                    return {
                        scrollWidth, clientWidth, hasHScroll,
                        navHeight, logoHeight,
                        toggleW: toggleRect ? toggleRect.width : 0,
                        toggleH: toggleRect ? toggleRect.height : 0,
                        hamburgerCentered,
                        footerHeight, footerPadTop, footerPadBottom, footerLogoH,
                        colsSideBySide,
                        legalFlexDir,
                        bttW: bttRect ? bttRect.width : 0,
                        bttH: bttRect ? bttRect.height : 0,
                    };
                }""")

                # Test drawer open, scroll lock, active item, CTA button, and close on backdrop
                drawer_ok = True
                if route == "/" or (w == 375 and route == "/about"):
                    if w == 375 and route == "/":
                        await page.locator(".site-header").screenshot(path="screenshots/mobile_nav_footer/navbar_closed_375.png")
                    toggle = await page.query_selector(".mobile-toggle")
                    await toggle.click()
                    await page.wait_for_timeout(300)
                    drawer_check = await page.evaluate("""() => {
                        const drawer = document.querySelector('#mobile-nav-drawer');
                        const open = drawer && drawer.classList.contains('open');
                        const content = document.querySelector('.mobile-nav-content');
                        const contentRect = content ? content.getBoundingClientRect() : null;
                        const slidesFromLeft = contentRect && Math.abs(contentRect.left) <= 1 && contentRect.right < window.innerWidth;
                        const locked = document.body.classList.contains('nav-drawer-open') && document.documentElement.classList.contains('nav-drawer-open');
                        const cta = document.querySelector('.mobile-cta-btn');
                        const ctaRect = cta ? cta.getBoundingClientRect() : null;
                        const items = Array.from(document.querySelectorAll('.mobile-nav-item'));
                        const minTapOk = items.every(i => i.getBoundingClientRect().height >= 44);
                        const btn = document.querySelector('.mobile-toggle');
                        const inner = document.querySelector('.hamburger-inner');
                        const br = btn ? btn.getBoundingClientRect() : null;
                        const ir = inner ? inner.getBoundingClientRect() : null;
                        const xCentered = (br && ir) ? (
                            btn.classList.contains('is-active') &&
                            btn.getAttribute('aria-expanded') === 'true' &&
                            window.getComputedStyle(inner, '::before').opacity === '0' &&
                            ir.left >= br.left && ir.right <= br.right && ir.top >= br.top && ir.bottom <= br.bottom
                        ) : false;
                        return { open, slidesFromLeft, locked, ctaH: ctaRect ? ctaRect.height : 0, minTapOk, xCentered };
                    }""")
                    if w in (375, 393) and route == "/":
                        await page.screenshot(path=f"screenshots/mobile_nav_footer/{vp['name']}_drawer.png")
                    backdrop = await page.query_selector(".mobile-nav-backdrop")
                    if backdrop:
                        await backdrop.click(position={"x": w - 10, "y": 100})
                        await page.wait_for_timeout(350)
                    closed_ok = await page.evaluate("() => !document.querySelector('#mobile-nav-drawer').classList.contains('open') && !document.body.classList.contains('nav-drawer-open')")
                    drawer_ok = drawer_check["open"] and drawer_check["slidesFromLeft"] and drawer_check["locked"] and drawer_check["ctaH"] >= 44 and drawer_check["minTapOk"] and drawer_check["xCentered"] and closed_ok

                # Screenshot footer on home & contact at 375px & 320px
                if route in ["/", "/contact"] and w in [320, 375, 430]:
                    footer_el = page.locator("footer.site-footer")
                    await footer_el.scroll_into_view_if_needed()
                    await page.wait_for_timeout(150)
                    await footer_el.screenshot(path=f"screenshots/mobile_nav_footer/{vp['name']}_{route.strip('/') or 'home'}_footer.png")

                hscroll_ok = not metrics["hasHScroll"]
                nav_ok = 58 <= metrics["navHeight"] <= 66 and metrics["logoHeight"] <= 40.5
                toggle_ok = 40 <= metrics["toggleW"] <= 44 and 40 <= metrics["toggleH"] <= 44 and metrics["hamburgerCentered"]
                footer_ok = (metrics["footerPadTop"] == 24 and metrics["footerPadBottom"] == 64 and
                             metrics["footerLogoH"] <= 34 and metrics["colsSideBySide"] and
                             metrics["legalFlexDir"] == "row")
                btt_ok = metrics["bttW"] == 40 and metrics["bttH"] == 40

                passed = hscroll_ok and nav_ok and toggle_ok and footer_ok and btt_ok and drawer_ok
                if not passed:
                    all_passed = False

                status = "PASS" if passed else "FAIL"
                print(f"[{status}] {vp['name']} ({w}x{h}) route='{route}' | HScroll={metrics['hasHScroll']} | NavH={metrics['navHeight']}px | LogoH={metrics['logoHeight']:.1f}px | Toggle={metrics['toggleW']}x{metrics['toggleH']} | FooterH={metrics['footerHeight']:.0f}px | SideBySide={metrics['colsSideBySide']} | LegalDir={metrics['legalFlexDir']} | Drawer={drawer_ok}")

                await page.close()

        # 2. Verify Tablet (>= 768px) and Desktop (>= 1440px) are UNTOUCHED
        for vp in desktop_tablet_viewports:
            w, h = vp["width"], vp["height"]
            page = await browser.new_page(viewport={"width": w, "height": h})
            await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true');")
            await page.goto(f"{base_url}/", wait_until="networkidle")
            await page.wait_for_timeout(200)
            dt_metrics = await page.evaluate("""() => {
                const navContainer = document.querySelector('.nav-container');
                const navH = navContainer ? navContainer.getBoundingClientRect().height : 0;
                const desktopNav = document.querySelector('.desktop-nav');
                const desktopNavVisible = desktopNav && window.getComputedStyle(desktopNav).display !== 'none';
                const footerGrid = document.querySelector('.footer-top-grid');
                const footerCols = footerGrid ? window.getComputedStyle(footerGrid).gridTemplateColumns : '';
                return { navH, desktopNavVisible, footerCols };
            }""")
            dt_ok = dt_metrics["desktopNavVisible"] and dt_metrics["navH"] >= 70
            if not dt_ok:
                all_passed = False
            print(f"[{'PASS' if dt_ok else 'FAIL'}] {vp['name']} ({w}x{h}) | DesktopNavVisible={dt_metrics['desktopNavVisible']} | NavH={dt_metrics['navH']}px | FooterCols='{dt_metrics['footerCols']}'")
            await page.close()

        await browser.close()
        print(f"\nOVERALL RESULT: {'ALL PASSED' if all_passed else 'SOME FAILED'}")
        return all_passed

if __name__ == "__main__":
    res = asyncio.run(verify_mobile_nav_footer())
    sys.exit(0 if res else 1)

