import asyncio
import sys
import time
from playwright.async_api import async_playwright

async def verify_perf():
    port = 8000
    base_url = f"http://127.0.0.1:{port}"
    all_passed = True

    async with async_playwright() as p:
        b = await p.chromium.launch()

        # 1. Verify Cache-Control Headers
        ctx = await b.new_context()
        page = await ctx.new_page()
        headers_ok = True
        for path in [
            "/static/images/website_logo.avif",
            "/static/images/hero_video_poster.webp",
            "/static/video/hero_video_mobile.mp4",
            "/static/css/layout.css",
            "/static/js/main.js",
        ]:
            resp = await page.request.get(f"{base_url}{path}")
            cc = resp.headers.get("cache-control", "")
            ok = ("max-age=" in cc) and resp.status == 200
            if not ok:
                headers_ok = False
            print(f"[{'PASS' if ok else 'FAIL'}] Header {path} | status={resp.status} | Cache-Control='{cc}'")
        await ctx.close()
        if not headers_ok:
            all_passed = False

        # 2. Verify Mobile (393x852) serves -mobile.avif/-mobile.webp & fast 4G load
        for route in ["/", "/about", "/process", "/journey", "/contact", "/privacy", "/terms"]:
            page = await b.new_page(viewport={"width": 393, "height": 852})
            await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true'); localStorage.setItem('khandelia_cookie_consent', JSON.stringify({essential:true,analytics:false,timestamp:Date.now()}));")

            # Emulate Fast 4G on Home page to measure hero readiness
            if route == "/":
                cdp = await page.context.new_cdp_session(page)
                await cdp.send("Network.emulateNetworkConditions", {
                    "offline": False,
                    "downloadThroughput": 1.6 * 1024 * 1024 / 8,
                    "uploadThroughput": 750 * 1024 / 8,
                    "latency": 150,
                })

            t0 = time.perf_counter()
            await page.goto(f"{base_url}{route}", wait_until="load")
            dcl_ms = (time.perf_counter() - t0) * 1000
            await page.wait_for_timeout(400)

            res = await page.evaluate("""() => {
                const imgs = Array.from(document.querySelectorAll('img'));
                const eagerImgs = imgs.filter(i => i.loading !== 'lazy' && i.offsetParent !== null);
                const brokenEager = eagerImgs.filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src);
                const mobileSrcCount = imgs.filter(i => (i.currentSrc || '').includes('-mobile.')).length;
                const avifCount = imgs.filter(i => (i.currentSrc || '').endsWith('.avif')).length;
                const video = document.querySelector('#hero-video');
                const videoInfo = video ? {
                    currentSrc: video.currentSrc,
                    poster: video.getAttribute('poster'),
                    readyState: video.readyState
                } : null;
                return { totalImgs: imgs.length, brokenEager, mobileSrcCount, avifCount, videoInfo };
            }""")

            ok = len(res["brokenEager"]) == 0
            if route in ("/", "/about", "/process", "/journey", "/contact"):
                ok = ok and (res["mobileSrcCount"] >= 1 or res["avifCount"] >= 1)
            if route == "/":
                ok = ok and res["videoInfo"] and "hero_video_mobile.mp4" in res["videoInfo"]["currentSrc"]

            if not ok:
                all_passed = False

            print(f"[{'PASS' if ok else 'FAIL'}] 393px {route} | DCL={dcl_ms:.0f}ms | imgs={res['totalImgs']} | mobileVariants={res['mobileSrcCount']} | avif={res['avifCount']} | broken={len(res['brokenEager'])}")
            if res["videoInfo"]:
                print(f"       Video: src='{res['videoInfo']['currentSrc'].split('/')[-1]}' | poster='{res['videoInfo']['poster']}' | readyState={res['videoInfo']['readyState']}")
            await page.close()

        # 3. Verify Desktop (1440x900) selects 1080p video & full-res images
        page = await b.new_page(viewport={"width": 1440, "height": 900})
        await page.add_init_script("sessionStorage.setItem('khandelia_intro_seen', 'true');")
        await page.goto(f"{base_url}/", wait_until="networkidle")
        d_res = await page.evaluate("""() => {
            const v = document.querySelector('#hero-video');
            const imgs = Array.from(document.querySelectorAll('img')).filter(i => i.loading !== 'lazy' && i.offsetParent !== null);
            const broken = imgs.filter(i => !i.complete || i.naturalWidth === 0).length;
            const mobileUsed = imgs.filter(i => (i.currentSrc || '').includes('-mobile.')).length;
            return { videoSrc: v ? v.currentSrc : '', broken, mobileUsed };
        }""")
        d_ok = d_res["broken"] == 0 and d_res["mobileUsed"] == 0 and "1080p" in d_res["videoSrc"]
        if not d_ok:
            all_passed = False
        print(f"[{'PASS' if d_ok else 'FAIL'}] 1440px / | videoSrc='{d_res['videoSrc'].split('/')[-1]}' | mobileUsedOnDesktop={d_res['mobileUsed']} | broken={d_res['broken']}")
        await page.close()

        await b.close()
        return all_passed

if __name__ == "__main__":
    sys.exit(0 if asyncio.run(verify_perf()) else 1)

