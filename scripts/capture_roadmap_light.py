from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={'width': 1440, 'height': 900})
    page.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    
    # Hide cookie banner
    page.evaluate('''() => {
        const cookie = document.querySelector('#cookie-banner');
        if (cookie) cookie.style.display = 'none';
        const header = document.querySelector('.site-header');
        if (header) header.style.display = 'none';
    }''')
    
    # Scroll to the junction between facility section and roadmap section
    facility = page.locator('.section-facility-showcase')
    roadmap = page.locator('.section-roadmap-showcase')
    
    # Roadmap full section screenshot
    roadmap.scroll_into_view_if_needed()
    page.wait_for_timeout(400)
    roadmap.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\roadmap_light_theme_1440.png')
    
    # Contrast transition screenshot showing facility ending and roadmap beginning
    page.evaluate('''() => {
        const el = document.querySelector('.section-roadmap-showcase');
        window.scrollTo(0, el.offsetTop - 300);
    }''')
    page.wait_for_timeout(400)
    page.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\contrast_transition_1440.png')
    
    # Mobile 390
    page_m = browser.new_page(viewport={'width': 390, 'height': 844})
    page_m.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    page_m.evaluate('''() => {
        const cookie = document.querySelector('#cookie-banner');
        if (cookie) cookie.style.display = 'none';
    }''')
    roadmap_m = page_m.locator('.section-roadmap-showcase')
    roadmap_m.scroll_into_view_if_needed()
    page_m.wait_for_timeout(400)
    roadmap_m.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\roadmap_light_theme_390.png')

    browser.close()
    print("Verification screenshots captured!")

