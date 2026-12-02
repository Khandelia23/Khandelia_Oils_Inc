import os
from PIL import Image

for f in ['01_home_desktop.png', '02_about_desktop.png', '03_process_desktop.png', '04_journey_desktop.png', '05_contact_desktop.png']:
    p = os.path.join('screenshots', f)
    im = Image.open(p)
    print(f"{f}: {im.size}")
    thumb_name = f.replace(".png", "_thumb.jpg")
    preview = im.resize((800, int(800 * im.height / im.width)), Image.Resampling.LANCZOS)
    preview.save(os.path.join("screenshots", thumb_name), quality=85)
    print(f"Saved {thumb_name}")

