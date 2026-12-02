from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={'width': 1440, 'height': 950})
    page.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    
    # Hide cookie banner & header
    page.evaluate('''() => {
        const cookie = document.querySelector('#cookie-banner');
        if (cookie) cookie.style.display = 'none';
        const header = document.querySelector('.site-header');
        if (header) header.style.display = 'none';
    }''')
    
    roadmap = page.locator('.section-roadmap-showcase')
    roadmap.scroll_into_view_if_needed()
    page.wait_for_timeout(400)
    roadmap.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\prominent_images_roadmap_1440.png')
    
    # Hover over card 1 to capture hover state
    card1 = page.locator('.roadmap-milestone-card[data-step="1"]')
    card1.hover()
    page.wait_for_timeout(300)
    roadmap.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\hover_card1_1440.png')

    browser.close()
    print("Prominent image screenshots captured!")

