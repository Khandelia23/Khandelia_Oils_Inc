import asyncio
from playwright.async_api import async_playwright

async def test_full_panoramic_responsive():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        
        # Test 1: Desktop (1440px)
        page_d = await browser.new_page(viewport={'width': 1440, 'height': 900})
        await page_d.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page_d.evaluate("""() => {
            const grid = document.querySelector('.feature-split-grid');
            grid.className = 'feature-panoramic-card';
            grid.innerHTML = `
              <div class="panoramic-media-box">
                <picture>
                  <source type="image/avif" srcset="/static/images/facility_concept.avif 1x, /static/images/facility_concept@2x.avif 2x">
                  <source type="image/webp" srcset="/static/images/facility_concept.webp 1x, /static/images/facility_concept@2x.webp 2x">
                  <img src="/static/images/facility_concept.jpg"
                       srcset="/static/images/facility_concept.jpg 1x, /static/images/facility_concept@2x.jpg 2x"
                       alt="Conceptual architectural rendering of Khandelia Oils Inc. canola processing facility in Alberta"
                       class="panoramic-media-img"
                       width="1851"
                       height="850"
                       loading="lazy"
                       decoding="async">
                </picture>
              </div>
              <div class="panoramic-content-box bg-forest">
                <div class="panoramic-title-col">
                  <span class="eyebrow" style="color: var(--color-gold);">Facility Vision</span>
                  <h2 id="facility-heading" style="color: var(--color-pure-white); margin-bottom: 1rem; font-size: 1.85rem; line-height: 1.25;">Building Alberta’s Next Canola Processing Facility</h2>
                  <div class="gold-divider" style="margin-bottom: 0;"></div>
                </div>
                <div class="panoramic-body-col">
                  <p style="color: rgba(245, 242, 232, 0.95); font-size: 1rem; line-height: 1.6; margin-bottom: 0.85rem;">
                    Khandelia Oils Inc. is developing a modern oilseed processing facility in Alberta to produce high-quality, expeller-pressed canola oil and canola meal, supporting Canadian farmers and global markets.
                  </p>
                  <p style="color: rgba(245, 242, 232, 0.82); font-size: 0.875rem; line-height: 1.55; margin-bottom: 1.35rem;">
                    Our facility engineering focuses on high-efficiency mechanical expelling — extracting natural oil and nutrient-dense meal without chemical solvent extraction.
                  </p>
                  <a href="/about" class="btn btn-outline-white">
                    <span>About Us</span>
                    <svg class="arrow-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="5" y1="12" x2="19" y2="12"></line><polyline points="12 5 19 12 12 19"></polyline></svg>
                  </a>
                </div>
              </div>
            `;
            
            // Add styles
            const style = document.createElement('style');
            style.textContent = `
              .feature-panoramic-card {
                border-radius: var(--radius-lg);
                overflow: hidden;
                box-shadow: var(--shadow-lg);
                background-color: var(--color-forest);
                border: 1px solid var(--color-border);
                display: flex;
                flex-direction: column;
              }
              .panoramic-media-box {
                width: 100%;
                aspect-ratio: 1851 / 850;
                overflow: hidden;
                background-color: #e5ece8;
              }
              .panoramic-media-box picture {
                display: block;
                width: 100%;
                height: 100%;
              }
              .panoramic-media-img {
                width: 100%;
                height: 100%;
                object-fit: cover;
                object-position: center;
                display: block;
              }
              .panoramic-content-box {
                display: grid;
                grid-template-columns: 1.15fr 1fr;
                gap: 2.5rem;
                padding: 2.5rem 3rem;
                align-items: center;
              }
              @media (max-width: 900px) {
                .panoramic-content-box {
                  grid-template-columns: 1fr;
                  gap: 1.5rem;
                  padding: 2rem 1.75rem;
                }
              }
            `;
            document.head.appendChild(style);
        }""")
        
        card_d = page_d.locator('.feature-panoramic-card').first
        await card_d.screenshot(path='screenshots/full_panoramic_desktop.png')
        await page_d.close()

        # Test 2: Tablet (768px)
        page_t = await browser.new_page(viewport={'width': 768, 'height': 1024})
        await page_t.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        # inject same script
        await page_t.evaluate(page_d_script := """() => {
            const grid = document.querySelector('.feature-split-grid');
            grid.className = 'feature-panoramic-card';
            grid.innerHTML = `
              <div class="panoramic-media-box">
                <picture>
                  <source type="image/avif" srcset="/static/images/facility_concept.avif 1x, /static/images/facility_concept@2x.avif 2x">
                  <source type="image/webp" srcset="/static/images/facility_concept.webp 1x, /static/images/facility_concept@2x.webp 2x">
                  <img src="/static/images/facility_concept.jpg"
                       srcset="/static/images/facility_concept.jpg 1x, /static/images/facility_concept@2x.jpg 2x"
                       alt="Conceptual architectural rendering of Khandelia Oils Inc. canola processing facility in Alberta"
                       class="panoramic-media-img"
                       width="1851"
                       height="850"
                       loading="lazy"
                       decoding="async">
                </picture>
              </div>
              <div class="panoramic-content-box bg-forest">
                <div class="panoramic-title-col">
                  <span class="eyebrow" style="color: var(--color-gold);">Facility Vision</span>
                  <h2 id="facility-heading" style="color: var(--color-pure-white); margin-bottom: 1rem; font-size: 1.65rem; line-height: 1.25;">Building Alberta’s Next Canola Processing Facility</h2>
                  <div class="gold-divider" style="margin-bottom: 0;"></div>
                </div>
                <div class="panoramic-body-col">
                  <p style="color: rgba(245, 242, 232, 0.95); font-size: 0.95rem; line-height: 1.6; margin-bottom: 0.75rem;">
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
              </div>
            `;
            
            const style = document.createElement('style');
            style.textContent = `
              .feature-panoramic-card {
                border-radius: var(--radius-lg);
                overflow: hidden;
                box-shadow: var(--shadow-lg);
                background-color: var(--color-forest);
                border: 1px solid var(--color-border);
                display: flex;
                flex-direction: column;
              }
              .panoramic-media-box {
                width: 100%;
                aspect-ratio: 1851 / 850;
                overflow: hidden;
                background-color: #e5ece8;
              }
              .panoramic-media-box picture {
                display: block;
                width: 100%;
                height: 100%;
              }
              .panoramic-media-img {
                width: 100%;
                height: 100%;
                object-fit: cover;
                object-position: center;
                display: block;
              }
              .panoramic-content-box {
                display: grid;
                grid-template-columns: 1fr;
                gap: 1.5rem;
                padding: 2rem 1.75rem;
              }
            `;
            document.head.appendChild(style);
        }""")
        card_t = page_t.locator('.feature-panoramic-card').first
        await card_t.screenshot(path='screenshots/full_panoramic_tablet.png')
        await page_t.close()

        # Test 3: Mobile (390px)
        page_m = await browser.new_page(viewport={'width': 390, 'height': 844})
        await page_m.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        await page_m.evaluate(page_d_script)
        card_m = page_m.locator('.feature-panoramic-card').first
        await card_m.screenshot(path='screenshots/full_panoramic_mobile.png')
        await page_m.close()

        await browser.close()
    print('Captured responsive panoramic card screenshots!')

asyncio.run(test_full_panoramic_responsive())

