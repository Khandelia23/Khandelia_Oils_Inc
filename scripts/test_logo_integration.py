import asyncio
from playwright.async_api import async_playwright

async def test_logo_integration():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1440, 'height': 900})
        await page.goto('http://127.0.0.1:8085/', wait_until='domcontentloaded')
        
        # Test A: 4 items (using logo 1, 2, 3, 4)
        await page.evaluate("""() => {
            const bar = document.querySelector('.highlights-grid');
            bar.innerHTML = `
              <!-- Highlight 1: Canadian Grown -->
              <div class="highlight-item">
                <div class="highlight-icon-wrap">
                  <picture>
                    <source type="image/avif" srcset="/static/images/icons/canadian-grown-canola-agriculture.avif">
                    <source type="image/webp" srcset="/static/images/icons/canadian-grown-canola-agriculture.webp">
                    <img src="/static/images/icons/canadian-grown-canola-agriculture.png" 
                         alt="Canadian-grown canola agriculture with yellow canola flowers and Canadian maple leaf illustration." 
                         width="44" height="44" loading="lazy" decoding="async">
                  </picture>
                </div>
                <div class="highlight-text">
                  <div class="highlight-title">Canadian Grown</div>
                  <div class="highlight-subtitle">Locally sourced canola seed</div>
                </div>
              </div>

              <!-- Highlight 2: Mechanically Pressed -->
              <div class="highlight-item">
                <div class="highlight-icon-wrap">
                  <picture>
                    <source type="image/avif" srcset="/static/images/icons/mechanical-canola-expeller-pressing.avif">
                    <source type="image/webp" srcset="/static/images/icons/mechanical-canola-expeller-pressing.webp">
                    <img src="/static/images/icons/mechanical-canola-expeller-pressing.png" 
                         alt="Mechanical expeller pressing equipment for planned canola seed oil processing." 
                         width="44" height="44" loading="lazy" decoding="async">
                  </picture>
                </div>
                <div class="highlight-text">
                  <div class="highlight-title">Mechanically Pressed</div>
                  <div class="highlight-subtitle">Pure continuous expeller tech</div>
                </div>
              </div>

              <!-- Highlight 3: High-Quality Canola Oil -->
              <div class="highlight-item">
                <div class="highlight-icon-wrap">
                  <picture>
                    <source type="image/avif" srcset="/static/images/icons/canola-oil-product-quality.avif">
                    <source type="image/webp" srcset="/static/images/icons/canola-oil-product-quality.webp">
                    <img src="/static/images/icons/canola-oil-product-quality.png" 
                         alt="Golden canola oil bottle with canola flowers and seeds in a vintage illustration." 
                         width="44" height="44" loading="lazy" decoding="async">
                  </picture>
                </div>
                <div class="highlight-text">
                  <div class="highlight-title">High-Quality Canola Oil</div>
                  <div class="highlight-subtitle">Food, culinary & industrial uses</div>
                </div>
              </div>

              <!-- Highlight 4: Alberta Processing Facility -->
              <div class="highlight-item">
                <div class="highlight-icon-wrap">
                  <picture>
                    <source type="image/avif" srcset="/static/images/icons/alberta-canola-processing-facility.avif">
                    <source type="image/webp" srcset="/static/images/icons/alberta-canola-processing-facility.webp">
                    <img src="/static/images/icons/alberta-canola-processing-facility.png" 
                         alt="Conceptual illustration of a proposed Alberta canola processing facility with industrial silos and equipment." 
                         width="44" height="44" loading="lazy" decoding="async">
                  </picture>
                </div>
                <div class="highlight-text">
                  <div class="highlight-title">Alberta Processing Facility</div>
                  <div class="highlight-subtitle"><span class="badge-under-dev">Under Development</span></div>
                </div>
              </div>
            `;
            
            // Ensure img inside icon wrap fills container nicely
            const style = document.createElement('style');
            style.textContent = `
              .highlight-icon-wrap picture,
              .highlight-icon-wrap img {
                width: 100%;
                height: 100%;
                object-fit: cover;
                display: block;
                border-radius: 7px;
              }
            `;
            document.head.appendChild(style);
        }""")
        
        await page.wait_for_timeout(300)
        bar4 = page.locator('.highlights-bar').first
        await bar4.screenshot(path='screenshots/verify_logos_4items.png')

        # Test B: 5 items (including 5. Under Development as its own dedicated highlight card)
        await page.evaluate("""() => {
            const bar = document.querySelector('.highlights-grid');
            bar.style.gridTemplateColumns = 'repeat(5, minmax(0, 1fr))';
            bar.innerHTML = `
              <!-- Highlight 1: Canadian Grown -->
              <div class="highlight-item">
                <div class="highlight-icon-wrap">
                  <picture>
                    <source type="image/avif" srcset="/static/images/icons/canadian-grown-canola-agriculture.avif">
                    <source type="image/webp" srcset="/static/images/icons/canadian-grown-canola-agriculture.webp">
                    <img src="/static/images/icons/canadian-grown-canola-agriculture.png" 
                         alt="Canadian-grown canola agriculture with yellow canola flowers and Canadian maple leaf illustration." 
                         width="44" height="44" loading="lazy" decoding="async">
                  </picture>
                </div>
                <div class="highlight-text">
                  <div class="highlight-title">Canadian Grown</div>
                  <div class="highlight-subtitle">Locally sourced seed</div>
                </div>
              </div>

              <!-- Highlight 2: Mechanically Pressed -->
              <div class="highlight-item">
                <div class="highlight-icon-wrap">
                  <picture>
                    <source type="image/avif" srcset="/static/images/icons/mechanical-canola-expeller-pressing.avif">
                    <source type="image/webp" srcset="/static/images/icons/mechanical-canola-expeller-pressing.webp">
                    <img src="/static/images/icons/mechanical-canola-expeller-pressing.png" 
                         alt="Mechanical expeller pressing equipment for planned canola seed oil processing." 
                         width="44" height="44" loading="lazy" decoding="async">
                  </picture>
                </div>
                <div class="highlight-text">
                  <div class="highlight-title">Mechanically Pressed</div>
                  <div class="highlight-subtitle">Expeller technology</div>
                </div>
              </div>

              <!-- Highlight 3: High-Quality Canola Oil -->
              <div class="highlight-item">
                <div class="highlight-icon-wrap">
                  <picture>
                    <source type="image/avif" srcset="/static/images/icons/canola-oil-product-quality.avif">
                    <source type="image/webp" srcset="/static/images/icons/canola-oil-product-quality.webp">
                    <img src="/static/images/icons/canola-oil-product-quality.png" 
                         alt="Golden canola oil bottle with canola flowers and seeds in a vintage illustration." 
                         width="44" height="44" loading="lazy" decoding="async">
                  </picture>
                </div>
                <div class="highlight-text">
                  <div class="highlight-title">High-Quality Oil</div>
                  <div class="highlight-subtitle">Culinary & industrial</div>
                </div>
              </div>

              <!-- Highlight 4: Alberta Processing Facility -->
              <div class="highlight-item">
                <div class="highlight-icon-wrap">
                  <picture>
                    <source type="image/avif" srcset="/static/images/icons/alberta-canola-processing-facility.avif">
                    <source type="image/webp" srcset="/static/images/icons/alberta-canola-processing-facility.webp">
                    <img src="/static/images/icons/alberta-canola-processing-facility.png" 
                         alt="Conceptual illustration of a proposed Alberta canola processing facility with industrial silos and equipment." 
                         width="44" height="44" loading="lazy" decoding="async">
                  </picture>
                </div>
                <div class="highlight-text">
                  <div class="highlight-title">Alberta Facility</div>
                  <div class="highlight-subtitle">Planned processing hub</div>
                </div>
              </div>

              <!-- Highlight 5: Under Development -->
              <div class="highlight-item">
                <div class="highlight-icon-wrap">
                  <picture>
                    <source type="image/avif" srcset="/static/images/icons/canola-processing-facility-under-development.avif">
                    <source type="image/webp" srcset="/static/images/icons/canola-processing-facility-under-development.webp">
                    <img src="/static/images/icons/canola-processing-facility-under-development.png" 
                         alt="Conceptual illustration of an Alberta canola processing facility under development with construction equipment." 
                         width="44" height="44" loading="lazy" decoding="async">
                  </picture>
                </div>
                <div class="highlight-text">
                  <div class="highlight-title">Under Development</div>
                  <div class="highlight-subtitle"><span class="badge-under-dev">Target 2027</span></div>
                </div>
              </div>
            `;
        }""")
        
        await page.wait_for_timeout(300)
        bar5 = page.locator('.highlights-bar').first
        await bar5.screenshot(path='screenshots/verify_logos_5items.png')

        await browser.close()
    print('Rendered both 4-item and 5-item logo options!')

asyncio.run(test_logo_integration())

