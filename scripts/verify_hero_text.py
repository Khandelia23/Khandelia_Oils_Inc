from playwright.sync_api import sync_playwright
from PIL import Image

with sync_playwright() as p:
    browser = p.chromium.launch()
    
    # 1440 Desktop
    page = browser.new_page(viewport={'width': 1440, 'height': 900})
    page.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    page.wait_for_timeout(400)
    page.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\hero_text_1440.png')
    
    # Hero element crop at 1440
    elem = page.locator('.hero-content')
    elem.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\hero_content_crop.png')
    
    # 1920 Full HD
    page_1920 = browser.new_page(viewport={'width': 1920, 'height': 1080})
    page_1920.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    page_1920.wait_for_timeout(400)
    page_1920.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\hero_text_1920.png')
    
    # 1024 Tablet
    page_1024 = browser.new_page(viewport={'width': 1024, 'height': 800})
    page_1024.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    page_1024.wait_for_timeout(400)
    page_1024.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\hero_text_1024.png')

    # 390 Mobile
    page_390 = browser.new_page(viewport={'width': 390, 'height': 844})
    page_390.goto('http://127.0.0.1:8085/', wait_until='networkidle')
    page_390.wait_for_timeout(400)
    page_390.screenshot(path=r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\hero_text_390.png')
    
    browser.close()
    print("Screenshots captured!")

# Create Side-by-Side Comparison with User Uploaded Image
before_path = r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\.user_uploaded\media_1794824029366_92bd76b4.jpg'
after_path = r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\hero_content_crop.png'

im_before = Image.open(before_path).convert('RGB')
im_after = Image.open(after_path).convert('RGB')

target_w = 980
h_before = int(im_before.height * (target_w / im_before.width))
h_after = int(im_after.height * (target_w / im_after.width))

im_b_res = im_before.resize((target_w, h_before), Image.Resampling.LANCZOS)
im_a_res = im_after.resize((target_w, h_after), Image.Resampling.LANCZOS)

comp = Image.new('RGB', (target_w, h_before + h_after + 30), (10, 36, 24))
comp.paste(im_b_res, (0, 0))
comp.paste(im_a_res, (0, h_before + 30))

comp_path = r'C:\Users\Shivam AI\.gemini\antigravity\brain\d835d498-7f5f-4283-8519-cbc4687d9d29\hero_text_comparison.jpg'
comp.save(comp_path, quality=92)
print("Saved comparison:", comp_path)
