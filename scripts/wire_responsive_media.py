import glob
import os
import re

def wire_templates():
    templates = glob.glob("app/templates/*.html")
    for path in templates:
        txt = open(path, encoding="utf-8").read()
        orig = txt

        # 1. Add mobile AVIF + WebP <source> inside <picture> blocks when -mobile files exist
        def add_mobile_sources(match):
            block = match.group(0)
            if 'media="(max-width: 767px)"' in block:
                return block
            # Find the base image path from srcset or src
            m = re.search(r'/static/images/([A-Za-z0-9_./@-]+)\.(?:avif|webp|png|jpg)', block)
            if not m:
                return block
            base = m.group(1)
            mob_avif = f"app/static/images/{base}-mobile.avif"
            mob_webp = f"app/static/images/{base}-mobile.webp"
            if not (os.path.exists(mob_avif) and os.path.exists(mob_webp)):
                return block
            # Detect indentation of first <source> or <img>
            ind_m = re.search(r'\n([ \t]+)<(?:source|img)\b', block)
            ind = ind_m.group(1) if ind_m else "      "
            mob_sources = (
                f'\n{ind}<source media="(max-width: 767px)" type="image/avif" srcset="/static/images/{base}-mobile.avif">'
                f'\n{ind}<source media="(max-width: 767px)" type="image/webp" srcset="/static/images/{base}-mobile.webp">'
            )
            return re.sub(r'(<picture[^>]*>)', r'\1' + mob_sources, block, count=1)

        txt = re.sub(r'<picture\b[^>]*>.*?</picture>', add_mobile_sources, txt, flags=re.DOTALL)

        # 2. Specific below-the-fold lazy loading upgrades
        if path.endswith("index.html"):
            txt = txt.replace('media="(max-width: 640px)"', 'media="(max-width: 767px)"')
            txt = txt.replace(
                'class="facility-fullscreen-img" \n             width="1619"',
                'class="facility-fullscreen-img" \n             width="1619"'
            )
            # Make facility-fullscreen-img lazy (it is below the 100svh hero)
            txt = re.sub(
                r'(class="facility-fullscreen-img"[^>]*?)loading="eager"\s*fetchpriority="high"',
                r'\1loading="lazy"',
                txt,
                flags=re.DOTALL
            )
        elif path.endswith("about.html"):
            # Carousel slides 2 & 3 + story field images are below the hero
            txt = re.sub(
                r'(<div class="story-carousel-slide" data-index="[12]">.*?)loading="eager"',
                r'\1loading="lazy"',
                txt,
                flags=re.DOTALL
            )
        elif path.endswith("process.html"):
            # Process steps 1-6 and product images are below the hero
            txt = re.sub(
                r'(class="(?:process-stage-img|product-showcase-img)"[^>]*?)loading="eager"',
                r'\1loading="lazy"',
                txt,
                flags=re.DOTALL
            )
        elif path.endswith("journey.html"):
            # Journey field & facility images are below the hero
            txt = re.sub(
                r'(class="(?:journey-field-img|facility-photo-img)"[^>]*?)loading="eager"',
                r'\1loading="lazy"',
                txt,
                flags=re.DOTALL
            )
        elif path.endswith("privacy.html"):
            txt = txt.replace(
                "@media (max-width: 767px) {\n  .privacy-hero-banner {\n    padding: 40px 0 28px;\n    background-image: linear-gradient(75deg, rgba(10, 28, 18, 0.84) 0%, rgba(10, 28, 18, 0.56) 50%, rgba(10, 28, 18, 0.14) 80%, rgba(10, 28, 18, 0.04) 100%),\n                      url('/static/images/privacy-banner-canola-stewardship-alberta-clean.webp');",
                "@media (max-width: 767px) {\n  .privacy-hero-banner {\n    padding: 40px 0 28px;\n    background-image: linear-gradient(75deg, rgba(10, 28, 18, 0.84) 0%, rgba(10, 28, 18, 0.56) 50%, rgba(10, 28, 18, 0.14) 80%, rgba(10, 28, 18, 0.04) 100%),\n                      url('/static/images/privacy-banner-canola-stewardship-alberta-clean-mobile.webp');"
            )
        elif path.endswith("terms.html"):
            txt = txt.replace(
                "@media (max-width: 767px) {\n  .terms-hero-banner {\n    padding: 40px 0 28px;\n    background-image: linear-gradient(75deg, rgba(10, 28, 18, 0.84) 0%, rgba(10, 28, 18, 0.56) 50%, rgba(10, 28, 18, 0.14) 80%, rgba(10, 28, 18, 0.04) 100%),\n                      url('/static/images/terms-banner-alberta-prairie-horizon-clean.webp');",
                "@media (max-width: 767px) {\n  .terms-hero-banner {\n    padding: 40px 0 28px;\n    background-image: linear-gradient(75deg, rgba(10, 28, 18, 0.84) 0%, rgba(10, 28, 18, 0.56) 50%, rgba(10, 28, 18, 0.14) 80%, rgba(10, 28, 18, 0.04) 100%),\n                      url('/static/images/terms-banner-alberta-prairie-horizon-clean-mobile.webp');"
            )

        if txt != orig:
            with open(path, "w", encoding="utf-8") as f:
                f.write(txt)
            print(f"[UPDATED] {path}")

if __name__ == "__main__":
    wire_templates()

