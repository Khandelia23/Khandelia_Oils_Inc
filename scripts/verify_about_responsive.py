import asyncio
import os
import sys
from playwright.async_api import async_playwright

async def verify_viewports():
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

    os.makedirs("screenshots/about_responsive", exist_ok=True)

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        all_passed = True

        for vp in viewports:
            w = vp["width"]
            h = vp["height"]
            cat = vp["category"]
            page = await browser.new_page(viewport={"width": w, "height": h})
            
            # Dismiss splash screen directly by setting sessionStorage before navigation
            await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true');")
            
            await page.goto("http://127.0.0.1:8088/about", wait_until="networkidle")
            await page.wait_for_timeout(300)

            # Evaluate layout metrics
            data = await page.evaluate("""() => {
                const docEl = document.documentElement;
                const body = document.body;
                const scrollWidth = Math.max(docEl.scrollWidth, body.scrollWidth);
                const clientWidth = docEl.clientWidth;
                const hasHScroll = scrollWidth > clientWidth;

                // Header elements
                const header = document.querySelector('.site-header');
                const brandLogo = document.querySelector('.brand-logo-img');
                const mobileToggle = document.querySelector('.mobile-toggle');
                const desktopNav = document.querySelector('.desktop-nav');
                const headerCta = document.querySelector('.header-cta-btn');
                const navLinks = Array.from(document.querySelectorAll('.desktop-nav .nav-link'));

                // Hero elements
                const heroBanner = document.querySelector('.about-hero-banner');
                const heroBg = document.querySelector('.about-hero-bg');
                const heroTitle = document.querySelector('.about-hero-title');
                const heroDivider = document.querySelector('.about-hero-divider');
                const heroSub = document.querySelector('.about-hero-sub');

                // Story elements
                const storySec = document.querySelector('.about-story-section');
                const storyGrid = document.querySelector('.about-story-grid');
                const pillars = Array.from(document.querySelectorAll('.story-pillar-item'));
                const pillarIcons = Array.from(document.querySelectorAll('.story-pillar-icon'));
                const journeyBtn = document.querySelector('.btn-story-journey');

                // Carousel elements
                const carousel = document.querySelector('.story-carousel');
                const conceptTag = document.querySelector('.carousel-concept-tag');
                const prevBtn = document.getElementById('carouselPrev');
                const nextBtn = document.getElementById('carouselNext');
                const captionSubtext = document.querySelector('.carousel-caption-subtext');
                const captionSvg = captionSubtext ? captionSubtext.querySelector('svg') : null;

                // Footer elements
                const footer = document.querySelector('.site-footer');
                const footerGrid = document.querySelector('.footer-top-grid');
                const footerDisclaimer = document.querySelector('.footer-disclaimer-box');
                const backToTop = document.getElementById('back-to-top');

                // Check carousel badge bounding client rect vs carousel
                const carouselRect = carousel ? carousel.getBoundingClientRect() : null;
                const badgeRect = conceptTag ? conceptTag.getBoundingClientRect() : null;
                const badgeOverflows = carouselRect && badgeRect ? (badgeRect.right > carouselRect.right || badgeRect.left < carouselRect.left) : false;

                // Check nav items collision / wrapping
                let navLinksWrapped = false;
                if (desktopNav && window.getComputedStyle(desktopNav).display !== 'none') {
                    const firstTop = navLinks.length ? navLinks[0].getBoundingClientRect().top : 0;
                    navLinksWrapped = navLinks.some(l => Math.abs(l.getBoundingClientRect().top - firstTop) > 6);
                }

                // Check pillar icon squashing
                const iconAspects = pillarIcons.map(ic => {
                    const r = ic.getBoundingClientRect();
                    return { w: Math.round(r.width), h: Math.round(r.height), square: Math.abs(r.width - r.height) <= 1 };
                });

                // Check footer columns
                const footerGridCols = footerGrid ? window.getComputedStyle(footerGrid).gridTemplateColumns : '';

                // Header computed styles
                const logoRect = brandLogo ? brandLogo.getBoundingClientRect() : null;
                const toggleRect = mobileToggle ? mobileToggle.getBoundingClientRect() : null;

                return {
                    scrollWidth,
                    clientWidth,
                    hasHScroll,
                    badgeOverflows,
                    navLinksWrapped,
                    iconAspects,
                    footerGridCols,
                    header: {
                        logoH: logoRect ? logoRect.height : 0,
                        logoW: logoRect ? logoRect.width : 0,
                        toggleVisible: mobileToggle ? window.getComputedStyle(mobileToggle).display !== 'none' : false,
                        desktopNavVisible: desktopNav ? window.getComputedStyle(desktopNav).display !== 'none' : false,
                        ctaVisible: headerCta ? window.getComputedStyle(headerCta).display !== 'none' : false,
                    },
                    hero: {
                        height: heroBanner ? heroBanner.offsetHeight : 0,
                        bgObjectFit: heroBg ? window.getComputedStyle(heroBg).objectFit : '',
                        bgObjectPosition: heroBg ? window.getComputedStyle(heroBg).objectPosition : '',
                        titleFontSize: heroTitle ? window.getComputedStyle(heroTitle).fontSize : '',
                        dividerWidth: heroDivider ? heroDivider.offsetWidth : 0,
                    },
                    story: {
                        gridCols: storyGrid ? window.getComputedStyle(storyGrid).gridTemplateColumns : '',
                        journeyBtnH: journeyBtn ? journeyBtn.offsetHeight : 0,
                    },
                    carousel: {
                        w: carouselRect ? carouselRect.width : 0,
                        h: carouselRect ? carouselRect.height : 0,
                        aspectRatio: carouselRect ? (carouselRect.width / carouselRect.height).toFixed(2) : 0,
                        prevBtnW: prevBtn ? prevBtn.offsetWidth : 0,
                        prevBtnH: prevBtn ? prevBtn.offsetHeight : 0,
                        prevBtnVisible: prevBtn ? window.getComputedStyle(prevBtn).opacity !== '0' : false,
                        captionAlign: captionSubtext ? window.getComputedStyle(captionSubtext).alignItems : '',
                    },
                    footer: {
                        paddingBottom: footer ? window.getComputedStyle(footer).paddingBottom : '',
                    }
                };
            }""")

            # Validation assertions
            h_scroll_ok = not data["hasHScroll"]
            badge_ok = not data["badgeOverflows"]
            nav_wrapped_ok = not data["navLinksWrapped"]
            icons_square_ok = all(ic["square"] for ic in data["iconAspects"])
            journey_h_ok = data["story"]["journeyBtnH"] >= 44

            passed = h_scroll_ok and badge_ok and nav_wrapped_ok and icons_square_ok and journey_h_ok
            if not passed:
                all_passed = False

            status_icon = "PASS" if passed else "FAIL"
            print(f"[{status_icon}] Viewport {w}x{h} ({cat} - {vp['name']}):")
            print(f"   Scroll: scrollW={data['scrollWidth']}, clientW={data['clientWidth']}, hasHScroll={data['hasHScroll']}")
            print(f"   Header: logo={data['header']['logoW']:.0f}x{data['header']['logoH']:.0f}px, toggleVis={data['header']['toggleVisible']}, desktopNavVis={data['header']['desktopNavVisible']}, navWrapped={data['navLinksWrapped']}")
            print(f"   Hero: h={data['hero']['height']}px, titleFont={data['hero']['titleFontSize']}, bgFit={data['hero']['bgObjectFit']}, bgPos={data['hero']['bgObjectPosition']}")
            print(f"   Carousel: size={data['carousel']['w']:.0f}x{data['carousel']['h']:.0f} (ratio {data['carousel']['aspectRatio']}), badgeOverflows={data['badgeOverflows']}, btnSize={data['carousel']['prevBtnW']}x{data['carousel']['prevBtnH']}")
            print(f"   Story: journeyBtnH={data['story']['journeyBtnH']}px, iconsSquare={icons_square_ok}")
            print(f"   Footer: cols='{data['footerGridCols']}', paddingBottom={data['footer']['paddingBottom']}")
            print()

            # Take screenshot of full page and key sections
            await page.screenshot(path=f"screenshots/about_responsive/{vp['name']}_full.png", full_page=True)

            # Test mobile drawer open on mobile viewports
            if w <= 767:
                toggle = await page.query_selector('.mobile-toggle')
                if toggle:
                    await toggle.click()
                    await page.wait_for_timeout(300)
                    drawer_open = await page.evaluate("() => document.querySelector('.mobile-nav-drawer').classList.contains('open') && document.body.classList.contains('nav-drawer-open')")
                    print(f"   Drawer Open Test on {w}px: {drawer_open}")
                    await page.screenshot(path=f"screenshots/about_responsive/{vp['name']}_drawer.png")
                    # Close drawer
                    close_btn = await page.query_selector('.mobile-close-btn')
                    if close_btn:
                        await close_btn.click()
                        await page.wait_for_timeout(200)

            await page.close()

        await browser.close()
        return all_passed

if __name__ == "__main__":
    result = asyncio.run(verify_viewports())
    if result:
        print("ALL VIEWPORT CHECKS PASSED PERFECTLY!")
        sys.exit(0)
    else:
        print("SOME CHECKS FAILED!")
        sys.exit(1)

