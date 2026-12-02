import asyncio
from playwright.async_api import async_playwright

async def test_super_expanded():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        
        # Test on 1920px (Desktop Full HD - typical user screen like in screenshot)
        page = await browser.new_page(viewport={'width': 1920, 'height': 1080})
        await page.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        
        await page.evaluate("""() => {
            const bar = document.querySelector('.highlights-bar');
            bar.style.padding = '2.25rem 0';
            
            const cont = bar.querySelector('.container');
            cont.style.maxWidth = '1600px';
            cont.style.width = '94%';
            cont.style.padding = '0 1rem';
            
            const grid = document.querySelector('.highlights-grid');
            grid.style.display = 'grid';
            grid.style.gridTemplateColumns = 'repeat(4, minmax(0, 1fr))';
            grid.style.gap = '3rem';
            grid.style.alignItems = 'center';
            grid.style.justifyContent = 'space-between';
            
            const items = document.querySelectorAll('.highlight-item');
            items.forEach((item, idx) => {
                item.style.padding = '0.5rem 1rem';
                item.style.gap = '1.35rem';
                item.style.justifyContent = 'flex-start';
            });
            
            const wraps = document.querySelectorAll('.highlight-icon-wrap');
            wraps.forEach(wrap => {
                wrap.style.width = '80px';
                wrap.style.height = '80px';
                wrap.style.minWidth = '80px';
                wrap.style.backgroundColor = 'transparent';
                wrap.style.border = 'none';
                wrap.style.boxShadow = 'none';
            });
            
            const imgs = document.querySelectorAll('.highlight-icon-img');
            imgs.forEach(img => {
                img.style.filter = 'drop-shadow(0 3px 8px rgba(23, 77, 53, 0.15))';
            });
            
            const titles = document.querySelectorAll('.highlight-title');
            titles.forEach(t => {
                t.style.fontSize = '1.1rem';
                t.style.fontWeight = '700';
            });
            
            const subs = document.querySelectorAll('.highlight-subtitle');
            subs.forEach(s => {
                s.style.fontSize = '0.88rem';
                s.style.marginTop = '4px';
            });
        }""")
        
        await page.wait_for_timeout(300)
        bar = page.locator('.highlights-bar').first
        await bar.screenshot(path='screenshots/verify_1920_large.png')
        
        # Also test on standard 1440px
        page_1440 = await browser.new_page(viewport={'width': 1440, 'height': 900})
        await page_1440.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        # Apply same
        await page_1440.evaluate("""() => {
            const bar = document.querySelector('.highlights-bar');
            bar.style.padding = '2rem 0';
            
            const cont = bar.querySelector('.container');
            cont.style.maxWidth = '1380px';
            cont.style.width = '95%';
            cont.style.padding = '0 1rem';
            
            const grid = document.querySelector('.highlights-grid');
            grid.style.display = 'grid';
            grid.style.gridTemplateColumns = 'repeat(4, minmax(0, 1fr))';
            grid.style.gap = '2.25rem';
            grid.style.alignItems = 'center';
            
            const items = document.querySelectorAll('.highlight-item');
            items.forEach((item, idx) => {
                item.style.padding = '0.5rem 0.75rem';
                item.style.gap = '1.25rem';
            });
            
            const wraps = document.querySelectorAll('.highlight-icon-wrap');
            wraps.forEach(wrap => {
                wrap.style.width = '78px';
                wrap.style.height = '78px';
                wrap.style.minWidth = '78px';
                wrap.style.backgroundColor = 'transparent';
                wrap.style.border = 'none';
                wrap.style.boxShadow = 'none';
            });
            
            const imgs = document.querySelectorAll('.highlight-icon-img');
            imgs.forEach(img => {
                img.style.filter = 'drop-shadow(0 3px 8px rgba(23, 77, 53, 0.15))';
            });
            
            const titles = document.querySelectorAll('.highlight-title');
            titles.forEach(t => {
                t.style.fontSize = '1.08rem';
            });
            
            const subs = document.querySelectorAll('.highlight-subtitle');
            subs.forEach(s => {
                s.style.fontSize = '0.88rem';
                s.style.marginTop = '4px';
            });
        }""")
        bar_1440 = page_1440.locator('.highlights-bar').first
        await bar_1440.screenshot(path='screenshots/verify_1440_large.png')
        await page_1440.close()
        
        await page.close()
        await browser.close()
    print('Rendered test screenshots')

asyncio.run(test_super_expanded())

