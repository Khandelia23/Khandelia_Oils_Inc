import asyncio
from playwright.async_api import async_playwright

async def capture():
    async with async_playwright() as p:
        browser = await p.chromium.launch()

        # Desktop 1440px
        p_d = await browser.new_page(viewport={"width": 1440, "height": 1200}, device_scale_factor=2)
        await p_d.goto("http://127.0.0.1:8085/", wait_until="networkidle")
        await p_d.evaluate("""
            const cookie = document.getElementById("cookie-consent-banner");
            if (cookie) cookie.remove();
            const header = document.querySelector(".site-header");
            if (header) header.style.position = "static";
        """)
        footer_d = p_d.locator("footer.site-footer")
        await footer_d.scroll_into_view_if_needed()
        await p_d.wait_for_timeout(300)
        await footer_d.screenshot(path="C:/Users/Shivam AI/.gemini/antigravity/brain/d835d498-7f5f-4283-8519-cbc4687d9d29/footer_desktop_clean.png")

        # Tablet 1024px
        p_t = await browser.new_page(viewport={"width": 1024, "height": 1400}, device_scale_factor=2)
        await p_t.goto("http://127.0.0.1:8085/", wait_until="networkidle")
        await p_t.evaluate("""
            const cookie = document.getElementById("cookie-consent-banner");
            if (cookie) cookie.remove();
            const header = document.querySelector(".site-header");
            if (header) header.style.position = "static";
        """)
        footer_t = p_t.locator("footer.site-footer")
        await footer_t.scroll_into_view_if_needed()
        await p_t.wait_for_timeout(300)
        await footer_t.screenshot(path="C:/Users/Shivam AI/.gemini/antigravity/brain/d835d498-7f5f-4283-8519-cbc4687d9d29/footer_tablet_clean.png")

        # Mobile 390px
        p_m = await browser.new_page(viewport={"width": 390, "height": 1800}, device_scale_factor=2)
        await p_m.goto("http://127.0.0.1:8085/", wait_until="networkidle")
        await p_m.evaluate("""
            const cookie = document.getElementById("cookie-consent-banner");
            if (cookie) cookie.remove();
            const header = document.querySelector(".site-header");
            if (header) header.style.position = "static";
        """)
        footer_m = p_m.locator("footer.site-footer")
        await footer_m.scroll_into_view_if_needed()
        await p_m.wait_for_timeout(300)
        await footer_m.screenshot(path="C:/Users/Shivam AI/.gemini/antigravity/brain/d835d498-7f5f-4283-8519-cbc4687d9d29/footer_mobile_clean.png")

        await browser.close()
        print("Clean screenshots saved!")

asyncio.run(capture())

