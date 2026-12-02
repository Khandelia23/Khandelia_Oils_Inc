import glob
import os
import re

imgs = set()
for p in glob.glob("app/templates/*.html") + glob.glob("app/static/css/*.css"):
    txt = open(p, encoding="utf-8").read()
    for m in re.findall(r"/static/images/[A-Za-z0-9_./@-]+", txt):
        imgs.add(m.replace("/static/images/", "app/static/images/"))

total_kb = 0
for f in sorted(imgs):
    sz = os.path.getsize(f) / 1024 if os.path.exists(f) else -1
    if sz > 0:
        total_kb += sz
    print(f"{sz:8.1f} KB  {f}")
print(f"TOTAL REFERENCED IMAGES: {total_kb/1024:.2f} MB across {len(imgs)} files")

