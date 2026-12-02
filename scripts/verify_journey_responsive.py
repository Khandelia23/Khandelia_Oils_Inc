import asyncio
import os
import sys
from playwright.async_api import async_playwright

async def verify_journey():
    viewports = [
        {"name": "mobile_320", "width": 320, "height": 600, "category": "Mobile"},
        {"name": "mobile_375", "width": 375, "height": 667, "category": "Mobile"},
        {"name": "mobile_430", "width": 430, "height": 932, "category": "Mobile"},
        {"name": "tablet_768", "width": 768, "height": 1024, "category": "Tablet"},
        {"name": "tablet_1024", "width": 1024, "height": 768, "category": "Tablet"},
        {"name": "laptop_1280", "width": 1280, "height": 800, "category": "Laptop"},
        {"name": "laptop_1366", "width": 1366, "height": 768, "category": "Laptop"},
        {"name": "desktop_1440", "width": 1440, "height": 900, "category": "Desktop"},
        {"name": "desktop_1920", "width": 1920, "height": 1080, "category": "Desktop"},
    ]

    os.makedirs("screenshots/journey_responsive", exist_ok=True)

    port = 8000
    url = f"http://127.0.0.1:{port}/journey"

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        all_passed = True

        for vp in viewports:
            w = vp["width"]
            h = vp["height"]
            cat = vp["category"]
            page = await browser.new_page(viewport={"width": w, "height": h})
            
            # Dismiss splash screen directly by setting sessionStorage
            await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true');")
            
            await page.goto(url, wait_until="networkidle")
            await page.wait_for_timeout(300)

            # Evaluate layout metrics
            data = await page.evaluate("""() => {
                const docEl = document.documentElement;
                const body = document.body;
                const scrollWidth = Math.max(docEl.scrollWidth, body.scrollWidth);
                const clientWidth = docEl.clientWidth;
                const hasHScroll = scrollWidth > clientWidth;

                // Header
                const brandLogo = document.querySelector('.brand-logo-img');
                const mobileToggle = document.querySelector('.mobile-toggle');
                const desktopNav = document.querySelector('.desktop-nav');
                const headerCta = document.querySelector('.header-cta-btn');
                const navLinks = Array.from(document.querySelectorAll('.desktop-nav .nav-link'));

                let navLinksWrapped = false;
                if (desktopNav && window.getComputedStyle(desktopNav).display !== 'none') {
                    const firstTop = navLinks.length ? navLinks[0].getBoundingClientRect().top : 0;
                    navLinksWrapped = navLinks.some(l => Math.abs(l.getBoundingClientRect().top - firstTop) > 6);
                }

                // Hero
                const heroBanner = document.querySelector('.journey-hero-banner');
                const heroBg = document.querySelector('.journey-hero-bg');
                const heroTitle = document.querySelector('.journey-hero-title');
                const heroOverlay = document.querySelector('.journey-hero-overlay');

                // Building section
                const buildingSection = document.querySelector('.journey-intro-section');
                const buildingGrid = document.querySelector('.building-grid-layout');
                const fieldCard = document.querySelector('.journey-media-placeholder-card');
                const watermarkPill = document.querySelector('.placeholder-watermark-pill');
                
                let pillOverflows = false;
                if (watermarkPill) {
                    const pr = watermarkPill.getBoundingClientRect();
                    pillOverflows = pr.right > clientWidth || pr.left < 0;
                }

                // Timeline
                const timelineSection = document.querySelector('.journey-timeline-section');
                const metaStrip = document.querySelector('.timeline-meta-policy-strip');
                let metaStripOverflows = false;
                if (metaStrip) {
                    const mr = metaStrip.getBoundingClientRect();
                    metaStripOverflows = mr.right > clientWidth + 1 || mr.left < 0;
                }

                const timelineWrapper = document.querySelector('.timeline-horizontal-wrapper');
                const trackLine = document.querySelector('.timeline-track-line');
                const milestoneNodes = Array.from(document.querySelectorAll('.timeline-node-item'));
                const statusBadges = Array.from(document.querySelectorAll('.node-status-badge'));

                let nodesClipped = false;
                milestoneNodes.forEach(n => {
                    const nr = n.getBoundingClientRect();
                    if (nr.right > clientWidth + 1 || nr.left < -1) nodesClipped = true;
                });

                // Road Ahead
                const roadAheadSection = document.querySelector('.road-ahead-section');
                const roadAheadCard = document.querySelector('.road-ahead-card');
                const facilityMedia = document.querySelector('.facility-placeholder-box');
                const roadAheadBtn = document.querySelector('.road-ahead-actions .btn-gold');
                let roadBtnRect = roadAheadBtn ? roadAheadBtn.getBoundingClientRect() : null;

                // Footer & Back to top
                const bttBtn = document.querySelector('.back-to-top-btn');
                const footer = document.querySelector('.site-footer');
                const footerPadBottom = footer ? parseFloat(window.getComputedStyle(footer).paddingBottom) : 0;

                return {
                    scrollWidth,
                    clientWidth,
                    hasHScroll,
                    logoHeight: brandLogo ? brandLogo.getBoundingClientRect().height : 0,
                    navLinksWrapped,
                    fieldCardAspect: fieldCard ? (fieldCard.getBoundingClientRect().width / (fieldCard.getBoundingClientRect().height || 1)) : 0,
                    pillOverflows,
                    metaStripOverflows,
                    milestoneCount: milestoneNodes.length,
                    nodesClipped,
                    facilityAspect: facilityMedia ? (facilityMedia.getBoundingClientRect().width / (facilityMedia.getBoundingClientRect().height || 1)) : 0,
                    roadBtnHeight: roadBtnRect ? roadBtnRect.height : 0,
                    roadBtnWidth: roadBtnRect ? roadBtnRect.width : 0,
                    footerPadBottom
                };
            }""")

            # Mobile drawer test on mobile viewport
            drawer_locked = True
            if w <= 767:
                # Click hamburger toggle
                toggle = await page.query_selector(".mobile-toggle")
                if toggle:
                    await toggle.click()
                    await page.wait_for_timeout(300)
                    drawer_locked = await page.evaluate("""() => {
                        const htmlLocked = document.documentElement.classList.contains('nav-drawer-open');
                        const bodyLocked = document.body.classList.contains('nav-drawer-open');
                        const drawer = document.querySelector('.mobile-nav-drawer');
                        const drawerOpen = drawer && drawer.classList.contains('open');
                        return htmlLocked && bodyLocked && drawerOpen;
                    }""")
                    # Close drawer with mobile-close-btn
                    close_btn = await page.query_selector('.mobile-close-btn')
                    if close_btn:
                        await close_btn.click()
                        await page.wait_for_timeout(200)

            # Screenshot
            screenshot_path = f"screenshots/journey_responsive/{vp['name']}.png"
            await page.screenshot(path=screenshot_path, full_page=True)

            # Verify assertions
            hscroll_ok = not data["hasHScroll"]
            logo_ok = (data["logoHeight"] <= 45) if w <= 767 else True
            nav_ok = not data["navLinksWrapped"]
            pill_ok = not data["pillOverflows"]
            meta_ok = not data["metaStripOverflows"]
            nodes_ok = not data["nodesClipped"] and data["milestoneCount"] == 7
            road_btn_ok = data["roadBtnHeight"] >= 40
            field_aspect_ok = 1.4 <= data["fieldCardAspect"] <= 1.8
            facility_aspect_ok = 1.5 <= data["facilityAspect"] <= 2.0

            passed = (hscroll_ok and logo_ok and nav_ok and pill_ok and meta_ok and
                      nodes_ok and road_btn_ok and field_aspect_ok and facility_aspect_ok and drawer_locked)

            status = "PASS" if passed else "FAIL"
            if not passed:
                all_passed = False

            print(f"[{status}] {vp['name']} ({w}x{h}) - {cat}")
            print(f"       H-Scroll: {data['scrollWidth']}px / {data['clientWidth']}px (OK: {hscroll_ok})")
            print(f"       Logo Height: {data['logoHeight']:.1f}px (OK: {logo_ok})")
            print(f"       Nav Links Wrapped: {data['navLinksWrapped']} (OK: {nav_ok})")
            print(f"       Pill in Viewport: {not data['pillOverflows']} (OK: {pill_ok})")
            print(f"       Meta Strip in Viewport: {not data['metaStripOverflows']} (OK: {meta_ok})")
            print(f"       7 Milestones Clipped: {data['nodesClipped']} (OK: {nodes_ok})")
            print(f"       Road Ahead CTA Height: {data['roadBtnHeight']:.1f}px (OK: {road_btn_ok})")
            print(f"       Field Card Aspect: {data['fieldCardAspect']:.2f} (OK: {field_aspect_ok})")
            print(f"       Facility Aspect: {data['facilityAspect']:.2f} (OK: {facility_aspect_ok})")
            if w <= 767:
                print(f"       Drawer Scroll Lock: {drawer_locked}")

            await page.close()

        await browser.close()
        print(f"\\nOVERALL RESULT: {'ALL PASSED' if all_passed else 'SOME FAILED'}")
        return all_passed

if __name__ == "__main__":
    res = asyncio.run(verify_journey())
    sys.exit(0 if res else 1)
