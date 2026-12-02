import asyncio
from playwright.async_api import async_playwright

async def test_expanded_highlights():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1440, 'height': 900})
        await page.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        
        await page.evaluate("""() => {
            const bar = document.querySelector('.highlights-bar');
            bar.style.padding = '1.6rem 0';
            
            const grid = document.querySelector('.highlights-grid');
            grid.style.gap = '1.5rem';
            grid.style.padding = '0';
            
            const items = document.querySelectorAll('.highlight-item');
            items.forEach((item, idx) => {
                item.style.padding = '0.5rem 1rem';
                item.style.gap = '1.15rem';
            });
            
            const wraps = document.querySelectorAll('.highlight-icon-wrap');
            wraps.forEach(wrap => {
                wrap.style.width = '62px';
                wrap.style.height = '62px';
                wrap.style.minWidth = '62px';
                wrap.style.backgroundColor = 'transparent';
                wrap.style.border = 'none';
                wrap.style.boxShadow = 'none';
            });
            
            const imgs = document.querySelectorAll('.highlight-icon-img');
            imgs.forEach(img => {
                img.style.filter = 'drop-shadow(0 2px 5px rgba(23, 77, 53, 0.14))';
            });
            
            const titles = document.querySelectorAll('.highlight-title');
            titles.forEach(t => {
                t.style.fontSize = '1.02rem';
            });
            
            const subs = document.querySelectorAll('.highlight-subtitle');
            subs.forEach(s => {
                s.style.fontSize = '0.85rem';
                s.style.marginTop = '3px';
            });
        }""")
        
        await page.wait_for_timeout(300)
        bar = page.locator('.highlights-bar').first
        await bar.screenshot(path='screenshots/verify_expanded_highlights.png')
        
        # Context screenshot
        await page.screenshot(
            path='screenshots/verify_expanded_context.png',
            clip={'x': 0, 'y': 500, 'width': 1440, 'height': 420}
        )
        await page.close()
        await browser.close()
    print('Captured verify_expanded_highlights.png')

asyncio.run(test_expanded_highlights())

