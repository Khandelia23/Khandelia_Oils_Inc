import asyncio
import os
import sys
from playwright.async_api import async_playwright

async def verify_process():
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

    os.makedirs("screenshots/process_responsive", exist_ok=True)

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
            
            await page.goto("http://127.0.0.1:8089/process", wait_until="networkidle")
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
                const heroBanner = document.querySelector('.process-hero-banner');
                const heroBg = document.querySelector('.process-hero-bg');
                const heroTitle = document.querySelector('.process-hero-title');
                const heroOverlay = document.querySelector('.process-hero-overlay');

                // Intro pillars
                const introPillars = document.querySelector('.expeller-intro-pillars');
                const pillarIcons = Array.from(document.querySelectorAll('.pillar-icon-wrapper'));
                const iconAspects = pillarIcons.map(ic => {
                    const r = ic.getBoundingClientRect();
                    return { w: Math.round(r.width), h: Math.round(r.height), circle: Math.abs(r.width - r.height) <= 1 };
                });

                // Pipeline
                const pipelineLinear = document.querySelector('.process-pipeline-linear');
                const forkConnector = document.querySelector('.process-fork-connector');
                const parallelDivider = document.querySelector('.pipeline-responsive-divider');
                const dividerPill = document.querySelector('.responsive-divider-pill');
                const stackedOutputs = document.querySelector('.process-stacked-outputs');
                const stepNodes = Array.from(document.querySelectorAll('.process-step-node'));
                const stepMediaBoxes = Array.from(document.querySelectorAll('.process-media-box'));
                const streamPills = Array.from(document.querySelectorAll('.stream-corner-pill'));

                // Check divider pill bounding box vs viewport
                let pillOverflows = false;
                if (dividerPill && window.getComputedStyle(parallelDivider).display !== 'none') {
                    const pillRect = dividerPill.getBoundingClientRect();
                    pillOverflows = pillRect.right > clientWidth || pillRect.left < 0;
                }

                // Check stream badges overlap or clip
                let streamPillsClipped = false;
                streamPills.forEach(sp => {
                    const r = sp.getBoundingClientRect();
                    if (r.right > clientWidth || r.left < 0) streamPillsClipped = true;
                });

                // Products
                const productsGrid = document.querySelector('.products-grid-layout');
                const productCards = Array.from(document.querySelectorAll('.product-item-card'));
                const benefitsCard = document.querySelector('.products-benefits-card');
                const benefitsChecklist = document.querySelector('.benefits-checklist');

                // CTA
                const ctaBtn = document.querySelector('.process-cta-section .btn');
                const ctaBtnH = ctaBtn ? ctaBtn.offsetHeight : 0;

                // Footer
                const footer = document.querySelector('.site-footer');
                const footerGrid = document.querySelector('.footer-top-grid');

                const logoRect = brandLogo ? brandLogo.getBoundingClientRect() : null;

                return {
                    scrollWidth,
                    clientWidth,
                    hasHScroll,
                    navLinksWrapped,
                    pillOverflows,
                    streamPillsClipped,
                    iconsCircle: iconAspects.every(ic => ic.circle),
                    iconSizes: iconAspects.map(ic => `${ic.w}x${ic.h}`).join(', '),
                    header: {
                        logoW: logoRect ? Math.round(logoRect.width) : 0,
                        logoH: logoRect ? Math.round(logoRect.height) : 0,
                        toggleVis: mobileToggle ? window.getComputedStyle(mobileToggle).display !== 'none' : false,
                        navVis: desktopNav ? window.getComputedStyle(desktopNav).display !== 'none' : false,
                    },
                    hero: {
                        h: heroBanner ? heroBanner.offsetHeight : 0,
                        titleFont: heroTitle ? window.getComputedStyle(heroTitle).fontSize : '',
                        bgFit: heroBg ? window.getComputedStyle(heroBg).objectFit : '',
                        bgPos: heroBg ? window.getComputedStyle(heroBg).objectPosition : '',
                    },
                    pillars: {
                        display: introPillars ? window.getComputedStyle(introPillars).display : '',
                        gridCols: introPillars ? window.getComputedStyle(introPillars).gridTemplateColumns : '',
                        flexDir: introPillars ? window.getComputedStyle(introPillars).flexDirection : '',
                    },
                    pipeline: {
                        linearDisplay: pipelineLinear ? window.getComputedStyle(pipelineLinear).display : '',
                        linearGridCols: pipelineLinear ? window.getComputedStyle(pipelineLinear).gridTemplateColumns : '',
                        linearFlexDir: pipelineLinear ? window.getComputedStyle(pipelineLinear).flexDirection : '',
                        forkVis: forkConnector ? window.getComputedStyle(forkConnector).display !== 'none' : false,
                        dividerVis: parallelDivider ? window.getComputedStyle(parallelDivider).display !== 'none' : false,
                        stackedGridCols: stackedOutputs ? window.getComputedStyle(stackedOutputs).gridTemplateColumns : '',
                        stackedFlexDir: stackedOutputs ? window.getComputedStyle(stackedOutputs).flexDirection : '',
                    },
                    products: {
                        gridCols: productsGrid ? window.getComputedStyle(productsGrid).gridTemplateColumns : '',
                        benefitsDisplay: benefitsChecklist ? window.getComputedStyle(benefitsChecklist).display : '',
                        benefitsGridCols: benefitsChecklist ? window.getComputedStyle(benefitsChecklist).gridTemplateColumns : '',
                    },
                    cta: {
                        btnH: ctaBtnH,
                        btnW: ctaBtn ? ctaBtn.offsetWidth : 0,
                    },
                    footer: {
                        cols: footerGrid ? window.getComputedStyle(footerGrid).gridTemplateColumns : '',
                        paddingBottom: footer ? window.getComputedStyle(footer).paddingBottom : '',
                    }
                };
            }""")

            h_scroll_ok = not data["hasHScroll"]
            nav_wrapped_ok = not data["navLinksWrapped"]
            icons_circle_ok = data["iconsCircle"]
            pill_overflow_ok = not data["pillOverflows"]
            stream_pills_ok = not data["streamPillsClipped"]
            cta_h_ok = data["cta"]["btnH"] >= 44

            passed = h_scroll_ok and nav_wrapped_ok and icons_circle_ok and pill_overflow_ok and stream_pills_ok and cta_h_ok
            if not passed:
                all_passed = False

            status_icon = "PASS" if passed else "FAIL"
            print(f"[{status_icon}] Viewport {w}x{h} ({cat} - {vp['name']}):")
            print(f"   Scroll: scrollW={data['scrollWidth']}, clientW={data['clientWidth']}, hasHScroll={data['hasHScroll']}")
            print(f"   Header: logo={data['header']['logoW']}x{data['header']['logoH']}px, toggle={data['header']['toggleVis']}, nav={data['header']['navVis']}, navWrapped={data['navLinksWrapped']}")
            print(f"   Hero: h={data['hero']['h']}px, font={data['hero']['titleFont']}, bgPos='{data['hero']['bgPos']}'")
            print(f"   Pillars: display='{data['pillars']['display']}', cols='{data['pillars']['gridCols']}', dir='{data['pillars']['flexDir']}', icons='{data['iconSizes']}', circles={icons_circle_ok}")
            print(f"   Pipeline: linearCols='{data['pipeline']['linearGridCols']}', linearDir='{data['pipeline']['linearFlexDir']}', forkVis={data['pipeline']['forkVis']}, dividerVis={data['pipeline']['dividerVis']}, pillOverflows={data['pillOverflows']}")
            print(f"   Products: gridCols='{data['products']['gridCols']}', benefitsCols='{data['products']['benefitsGridCols']}'")
            print(f"   CTA: btnH={data['cta']['btnH']}px, btnW={data['cta']['btnW']}px")
            print(f"   Footer: cols='{data['footer']['cols']}', paddingBottom={data['footer']['paddingBottom']}")
            print()

            await page.screenshot(path=f"screenshots/process_responsive/{vp['name']}_full.png", full_page=True)

            if w <= 767:
                toggle = await page.query_selector('.mobile-toggle')
                if toggle:
                    await toggle.click()
                    await page.wait_for_timeout(300)
                    drawer_open = await page.evaluate("() => document.querySelector('.mobile-nav-drawer').classList.contains('open') && document.body.classList.contains('nav-drawer-open')")
                    print(f"   Drawer Open Test on {w}px: {drawer_open}")
                    await page.screenshot(path=f"screenshots/process_responsive/{vp['name']}_drawer.png")
                    close_btn = await page.query_selector('.mobile-close-btn')
                    if close_btn:
                        await close_btn.click()
                        await page.wait_for_timeout(200)

            await page.close()

        await browser.close()
        return all_passed

if __name__ == "__main__":
    result = asyncio.run(verify_process())
    if result:
        print("ALL PROCESS VIEWPORT CHECKS PASSED PERFECTLY!")
        sys.exit(0)
    else:
        print("SOME PROCESS CHECKS FAILED!")
        sys.exit(1)

