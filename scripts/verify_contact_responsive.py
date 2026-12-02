import asyncio
import os
import sys
from playwright.async_api import async_playwright

async def verify_contact():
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

    os.makedirs("screenshots/contact_responsive", exist_ok=True)

    port = 8000
    url = f"http://127.0.0.1:{port}/contact"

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
                const desktopNav = document.querySelector('.desktop-nav');
                const navLinks = Array.from(document.querySelectorAll('.desktop-nav .nav-link'));

                let navLinksWrapped = false;
                if (desktopNav && window.getComputedStyle(desktopNav).display !== 'none') {
                    const firstTop = navLinks.length ? navLinks[0].getBoundingClientRect().top : 0;
                    navLinksWrapped = navLinks.some(l => Math.abs(l.getBoundingClientRect().top - firstTop) > 6);
                }

                // Hero
                const heroBanner = document.querySelector('.contact-hero-banner');
                const heroBg = document.querySelector('.contact-hero-bg');
                const heroTitle = document.querySelector('.contact-hero-title');
                const heroSection = document.querySelector('.contact-main-section');
                const sectionPadTop = heroSection ? parseFloat(window.getComputedStyle(heroSection).paddingTop) : 0;

                // Contact grid
                const contactGrid = document.querySelector('.contact-grid');
                const gridComputed = contactGrid ? window.getComputedStyle(contactGrid) : null;
                const gridCols = gridComputed ? gridComputed.gridTemplateColumns : '';
                const gridFlexDir = gridComputed ? gridComputed.flexDirection : '';
                const gridDisplay = gridComputed ? gridComputed.display : '';

                // Info panel
                const infoPanel = document.querySelector('.contact-info-panel');
                const infoPad = infoPanel ? window.getComputedStyle(infoPanel).padding : '';
                const emailLink = document.querySelector('.contact-detail-text a[href^="mailto"]');
                const instaLink = document.querySelector('.contact-detail-text a[href*="instagram"]');
                const emailRect = emailLink ? emailLink.getBoundingClientRect() : null;
                const instaRect = instaLink ? instaLink.getBoundingClientRect() : null;

                let linkOverflows = false;
                if (emailRect && (emailRect.right > clientWidth + 1 || emailRect.left < 0)) linkOverflows = true;
                if (instaRect && (instaRect.right > clientWidth + 1 || instaRect.left < 0)) linkOverflows = true;

                // Notice callout
                const noticeBox = document.querySelector('.regulatory-callout');
                let noticeOverflows = false;
                if (noticeBox) {
                    const nr = noticeBox.getBoundingClientRect();
                    if (nr.right > clientWidth + 1 || nr.left < 0) noticeOverflows = true;
                }

                // Form panel
                const formPanel = document.querySelector('.contact-form-panel');
                const formPad = formPanel ? window.getComputedStyle(formPanel).padding : '';
                const nameInput = document.querySelector('#full_name');
                const emailInput = document.querySelector('#email');
                const selectInput = document.querySelector('#inquiry_type');
                const textareaInput = document.querySelector('#message');
                const submitBtn = document.querySelector('.contact-submit-btn');

                const nameFontSize = nameInput ? parseFloat(window.getComputedStyle(nameInput).fontSize) : 0;
                const selectFontSize = selectInput ? parseFloat(window.getComputedStyle(selectInput).fontSize) : 0;
                const textareaFontSize = textareaInput ? parseFloat(window.getComputedStyle(textareaInput).fontSize) : 0;

                const nameRect = nameInput ? nameInput.getBoundingClientRect() : null;
                const selectRect = selectInput ? selectInput.getBoundingClientRect() : null;
                const textareaRect = textareaInput ? textareaInput.getBoundingClientRect() : null;
                const btnRect = submitBtn ? submitBtn.getBoundingClientRect() : null;

                let formFieldOverflows = false;
                [nameRect, selectRect, textareaRect, btnRect].forEach(r => {
                    if (r && (r.right > clientWidth + 1 || r.left < 0)) formFieldOverflows = true;
                });

                // Row-2 arrangement (stacked on mobile, side-by-side on tablet/desktop)
                const formRow2 = document.querySelector('.form-row-2');
                const row2Cols = formRow2 ? window.getComputedStyle(formRow2).gridTemplateColumns : '';

                // Footer
                const footer = document.querySelector('.site-footer');
                const footerPadBottom = footer ? parseFloat(window.getComputedStyle(footer).paddingBottom) : 0;

                return {
                    scrollWidth,
                    clientWidth,
                    hasHScroll,
                    logoHeight: brandLogo ? brandLogo.getBoundingClientRect().height : 0,
                    navLinksWrapped,
                    sectionPadTop,
                    gridCols,
                    gridFlexDir,
                    gridDisplay,
                    infoPad,
                    formPad,
                    linkOverflows,
                    noticeOverflows,
                    formFieldOverflows,
                    emailHeight: emailRect ? emailRect.height : 0,
                    instaHeight: instaRect ? instaRect.height : 0,
                    nameFontSize,
                    selectFontSize,
                    textareaFontSize,
                    textareaMinHeight: textareaRect ? textareaRect.height : 0,
                    btnHeight: btnRect ? btnRect.height : 0,
                    btnWidth: btnRect ? btnRect.width : 0,
                    row2Cols,
                    footerPadBottom
                };
            }""")

            # Mobile drawer test on mobile viewport
            drawer_locked = True
            if w <= 767:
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
                    close_btn = await page.query_selector('.mobile-close-btn')
                    if close_btn:
                        await close_btn.click()
                        await page.wait_for_timeout(200)

            # Test Form interaction & validation message display
            if w <= 767:
                # Trigger form submission to test inline error alert display
                submit_btn = await page.query_selector(".contact-submit-btn")
                if submit_btn:
                    await submit_btn.click()
                    await page.wait_for_timeout(200)
                    alert_data = await page.evaluate("""() => {
                        const alertBox = document.querySelector('#form-alert');
                        const isVisible = alertBox && window.getComputedStyle(alertBox).display !== 'none';
                        const rect = alertBox ? alertBox.getBoundingClientRect() : null;
                        const docW = document.documentElement.clientWidth;
                        const overflow = rect ? (rect.right > docW || rect.left < 0) : false;
                        return { isVisible, overflow };
                    }""")
                    if alert_data["isVisible"] and not alert_data["overflow"]:
                        form_alert_ok = True
                    else:
                        form_alert_ok = False
            else:
                form_alert_ok = True

            # Screenshot
            screenshot_path = f"screenshots/contact_responsive/{vp['name']}.png"
            await page.screenshot(path=screenshot_path, full_page=True)

            # Verify assertions
            hscroll_ok = not data["hasHScroll"]
            logo_ok = (data["logoHeight"] <= 45) if w <= 767 else True
            nav_ok = not data["navLinksWrapped"]
            if w <= 1366:
                links_ok = not data["linkOverflows"] and data["emailHeight"] >= 40 and data["instaHeight"] >= 40
            else:
                links_ok = not data["linkOverflows"]
            notice_ok = not data["noticeOverflows"]
            fields_ok = not data["formFieldOverflows"]
            btn_h_ok = data["btnHeight"] >= 44
            
            # Mobile-specific assertions
            if w <= 767:
                section_pad_ok = data["sectionPadTop"] <= 40  # Whitespace reduced
                font_zoom_ok = data["nameFontSize"] >= 16 and data["selectFontSize"] >= 16 and data["textareaFontSize"] >= 16
            else:
                section_pad_ok = True
                font_zoom_ok = True

            passed = (hscroll_ok and logo_ok and nav_ok and links_ok and notice_ok and
                      fields_ok and btn_h_ok and section_pad_ok and font_zoom_ok and
                      drawer_locked and form_alert_ok)

            status = "PASS" if passed else "FAIL"
            if not passed:
                all_passed = False

            print(f"[{status}] {vp['name']} ({w}x{h}) - {cat}")
            print(f"       H-Scroll: {data['scrollWidth']}px / {data['clientWidth']}px (OK: {hscroll_ok})")
            print(f"       Logo Height: {data['logoHeight']:.1f}px (OK: {logo_ok})")
            print(f"       Nav Links Wrapped: {data['navLinksWrapped']} (OK: {nav_ok})")
            print(f"       Section Pad Top: {data['sectionPadTop']}px (OK: {section_pad_ok})")
            print(f"       Interactive Links Tap H: email={data['emailHeight']:.1f}px, insta={data['instaHeight']:.1f}px (OK: {links_ok})")
            print(f"       Notice Box in Viewport: {not data['noticeOverflows']} (OK: {notice_ok})")
            print(f"       Form Inputs in Viewport: {not data['formFieldOverflows']} (OK: {fields_ok})")
            print(f"       Input Font Sizing (iOS Zoom Safe >= 16px): {data['nameFontSize']}px (OK: {font_zoom_ok})")
            print(f"       Submit Btn Height: {data['btnHeight']:.1f}px (OK: {btn_h_ok})")
            if w <= 767:
                print(f"       Drawer Scroll Lock: {drawer_locked}")
                print(f"       Form Alert Error Display: {form_alert_ok}")

            await page.close()

        await browser.close()
        print(f"\\nOVERALL RESULT: {'ALL PASSED' if all_passed else 'SOME FAILED'}")
        return all_passed

if __name__ == "__main__":
    res = asyncio.run(verify_contact())
    sys.exit(0 if res else 1)
