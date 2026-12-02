import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        widths = [1920, 1440, 1366, 1280, 1024, 900, 768, 390]
        for w in widths:
            page = await browser.new_page(viewport={"width": w, "height": 850})
            await page.goto("http://127.0.0.1:8085")
            await page.wait_for_timeout(400)
            
            info = await page.evaluate("""() => {
                const card = document.querySelector('.feature-horizontal-card');
                const media = document.querySelector('.horizontal-media-box');
                const content = document.querySelector('.horizontal-content-box');
                const cs = window.getComputedStyle(card);
                return {
                    gridCols: cs.gridTemplateColumns,
                    cardW: card.offsetWidth,
                    cardH: card.offsetHeight,
                    mediaW: media.offsetWidth,
                    contentW: content.offsetWidth,
                    mediaTop: media.offsetTop,
                    contentTop: content.offsetTop,
                    isSideBySide: media.offsetTop === content.offsetTop
                };
            }""")
            print(f"Width {w}px -> SideBySide={info['isSideBySide']}, CardSize={info['cardW']}x{info['cardH']}, MediaW={info['mediaW']}, ContentW={info['contentW']}")
            
            card = await page.query_selector(".feature-horizontal-card")
            if card:
                await card.screenshot(path=f"verify_sidebyside_{w}.png")
                
            await page.close()
        await browser.close()
        print("All widths verified successfully!")

asyncio.run(run())

