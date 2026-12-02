from playwright.sync_api import sync_playwright
from PIL import Image

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={'width': 1440, 'height': 880})
    page.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    
    # Hide cookie banner for clean view
    page.evaluate('''() => {
        const cookie = document.querySelector('#cookie-banner');
        if (cookie) cookie.style.display = 'none';
    }''')
    page.wait_for_timeout(500)
    
    # Full desktop screenshot
    page.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\executive_hero_1440.png')
    
    # Crop hero-content
    elem = page.locator('.hero-content')
    elem.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\executive_hero_crop.png')

    # Mobile 390
    page_m = browser.new_page(viewport={'width': 390, 'height': 844})
    page_m.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    page_m.evaluate('''() => {
        const cookie = document.querySelector('#cookie-banner');
        if (cookie) cookie.style.display = 'none';
    }''')
    page_m.wait_for_timeout(500)
    page_m.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\executive_hero_390.png')

    browser.close()
    print("Screenshots captured!")

# Create Side-by-Side Comparison
before_path = r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\.user_uploaded\media_1794824221307_583cfbfa.jpg'
after_path = r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\executive_hero_crop.png'

im_b = Image.open(before_path).convert('RGB')
im_a = Image.open(after_path).convert('RGB')

target_w = 1000
h_b = int(im_b.height * (target_w / im_b.width))
h_a = int(im_a.height * (target_w / im_a.width))

im_b_res = im_b.resize((target_w, h_b), Image.Resampling.LANCZOS)
im_a_res = im_a.resize((target_w, h_a), Image.Resampling.LANCZOS)

comp = Image.new('RGB', (target_w, h_b + h_a + 40), (10, 36, 24))
comp.paste(im_b_res, (0, 0))
comp.paste(im_a_res, (0, h_b + 40))

comp_path = r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\executive_hero_comparison.jpg'
comp.save(comp_path, quality=92)
print("Saved comparison image:", comp_path)
