import asyncio
from playwright.async_api import async_playwright

async def render_prototypes():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1440, 'height': 900})
        await page.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        
        # PROTOTYPE 1: Side-by-side where Image has object-fit: contain so 100% of the image is shown
        await page.evaluate("""() => {
            const grid = document.querySelector('.feature-split-grid');
            grid.style.display = 'grid';
            grid.style.gridTemplateColumns = '1.35fr 0.85fr';
            grid.style.alignItems = 'stretch';
            grid.style.backgroundColor = '#174D35';
            
            const media = document.querySelector('.feature-media-box');
            media.style.width = '100%';
            media.style.height = '100%';
            media.style.backgroundColor = '#174D35';
            media.style.display = 'flex';
            media.style.alignItems = 'center';
            media.style.justifyContent = 'center';
            media.style.padding = '1.5rem';
            
            const pic = media.querySelector('picture');
            if (pic) {
                pic.style.width = '100%';
                pic.style.height = 'auto';
            }
            
            const img = document.querySelector('.feature-media-img');
            img.style.width = '100%';
            img.style.height = 'auto';
            img.style.minHeight = 'auto';
            img.style.objectFit = 'contain';
            img.style.borderRadius = '12px';
            img.style.boxShadow = '0 8px 24px rgba(0,0,0,0.2)';
            
            const content = document.querySelector('.feature-content-box');
            content.style.padding = '2.5rem 2rem';
        }""")
        card1 = page.locator('.feature-split-grid').first
        await card1.screenshot(path='screenshots/proto1_split_contain.png')
        
        # PROTOTYPE 2: Panoramic Editorial Showcase (Full 1851x850 image uncropped across full width, with editorial content directly below)
        await page.evaluate("""() => {
            const grid = document.querySelector('.feature-split-grid');
            grid.style.display = 'flex';
            grid.style.flexDirection = 'column';
            grid.style.borderRadius = '16px';
            grid.style.overflow = 'hidden';
            grid.style.backgroundColor = 'var(--color-forest)';
            
            const media = document.querySelector('.feature-media-box');
            media.style.width = '100%';
            media.style.height = 'auto';
            media.style.aspectRatio = '1851 / 850';
            media.style.padding = '0';
            
            const pic = media.querySelector('picture');
            if (pic) {
                pic.style.width = '100%';
                pic.style.height = '100%';
            }
            
            const img = document.querySelector('.feature-media-img');
            img.style.width = '100%';
            img.style.height = '100%';
            img.style.minHeight = 'auto';
            img.style.objectFit = 'cover';
            img.style.objectPosition = 'center';
            img.style.borderRadius = '0';
            img.style.boxShadow = 'none';
            
            const content = document.querySelector('.feature-content-box');
            content.style.display = 'grid';
            content.style.gridTemplateColumns = '1.1fr 1fr';
            content.style.gap = '2.5rem';
            content.style.padding = '2.5rem 3rem';
            content.style.alignItems = 'center';
            content.innerHTML = `
              <div>
                <span class="eyebrow" style="color: var(--color-gold);">Facility Vision</span>
                <h2 id="facility-heading" style="color: var(--color-pure-white); margin-bottom: 1rem; font-size: 1.85rem;">Building Alberta’s Next Canola Processing Facility</h2>
                <div class="gold-divider" style="margin-bottom: 0;"></div>
              </div>
              <div>
                <p style="color: rgba(245, 242, 232, 0.95); font-size: 1rem; line-height: 1.6; margin-bottom: 0.75rem;">
                  Khandelia Oils Inc. is developing a modern oilseed processing facility in Alberta to produce high-quality, expeller-pressed canola oil and canola meal, supporting Canadian farmers and global markets.
                </p>
                <p style="color: rgba(245, 242, 232, 0.82); font-size: 0.875rem; line-height: 1.55; margin-bottom: 1.25rem;">
                  Our facility engineering focuses on high-efficiency mechanical expelling — extracting natural oil and nutrient-dense meal without chemical solvent extraction.
                </p>
                <a href="/about" class="btn btn-outline-white">
                  <span>About Us</span>
                  <svg class="arrow-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg>
                </a>
              </div>
            `;
        }""")
        card2 = page.locator('.feature-split-grid').first
        await card2.screenshot(path='screenshots/proto2_panoramic_showcase.png')

        await browser.close()
    print('Prototypes rendered successfully!')

asyncio.run(render_prototypes())

