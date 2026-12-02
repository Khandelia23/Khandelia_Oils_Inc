from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    
    # 1440 Desktop
    page = browser.new_page(viewport={'width': 1440, 'height': 1200})
    page.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    
    # Temporarily hide fixed overlays for clean element screenshots
    page.evaluate("""() => {
        const header = document.querySelector('.site-header');
        if (header) header.style.display = 'none';
        const cookie = document.querySelector('#cookie-banner');
        if (cookie) cookie.style.display = 'none';
    }""")
    
    elem = page.locator('.section-roadmap-showcase')
    elem.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\unique_roadmap_1440.png')
    
    # 1920 Full HD
    page_1920 = browser.new_page(viewport={'width': 1920, 'height': 1200})
    page_1920.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    page_1920.evaluate("""() => {
        const header = document.querySelector('.site-header');
        if (header) header.style.display = 'none';
        const cookie = document.querySelector('#cookie-banner');
        if (cookie) cookie.style.display = 'none';
    }""")
    elem_1920 = page_1920.locator('.section-roadmap-showcase')
    elem_1920.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\unique_roadmap_1920.png')

    # 1024 Tablet
    page_1024 = browser.new_page(viewport={'width': 1024, 'height': 1200})
    page_1024.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    page_1024.evaluate("""() => {
        const header = document.querySelector('.site-header');
        if (header) header.style.display = 'none';
        const cookie = document.querySelector('#cookie-banner');
        if (cookie) cookie.style.display = 'none';
    }""")
    elem_1024 = page_1024.locator('.section-roadmap-showcase')
    elem_1024.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\unique_roadmap_1024.png')

    # 390 Mobile
    page_390 = browser.new_page(viewport={'width': 390, 'height': 1200})
    page_390.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    page_390.evaluate("""() => {
        const header = document.querySelector('.site-header');
        if (header) header.style.display = 'none';
        const cookie = document.querySelector('#cookie-banner');
        if (cookie) cookie.style.display = 'none';
    }""")
    elem_390 = page_390.locator('.section-roadmap-showcase')
    elem_390.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\unique_roadmap_390.png')

    # Also capture full viewport in-context at 1440
    page_ctx = browser.new_page(viewport={'width': 1440, 'height': 960})
    page_ctx.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    page_ctx.locator('.section-roadmap-showcase').scroll_into_view_if_needed()
    page_ctx.evaluate("window.scrollBy(0, -90)")
    page_ctx.wait_for_timeout(300)
    page_ctx.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\unique_viewport_1440.png')

    browser.close()
    print("All clean screenshots captured successfully!")
