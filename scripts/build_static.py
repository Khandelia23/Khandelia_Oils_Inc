"""
Static Site Generator for Khandelia Oils Inc.
Generates static HTML pages in dist/ directory for static hosting / preview.
"""

import os
import sys
import shutil

sys.path.insert(0, os.path.abspath("."))
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)
DIST_DIR = "dist"

os.makedirs(DIST_DIR, exist_ok=True)
os.makedirs(os.path.join(DIST_DIR, "static"), exist_ok=True)

# 1. Copy static assets
shutil.copytree("app/static", os.path.join(DIST_DIR, "static"), dirs_exist_ok=True)
if os.path.exists("app/static/images/favicon.ico"):
    shutil.copy2("app/static/images/favicon.ico", os.path.join(DIST_DIR, "favicon.ico"))

# 2. Render routes
routes = {
    "/": "index.html",
    "/about": "about.html",
    "/process": "process.html",
    "/journey": "journey.html",
    "/contact": "contact.html",
    "/privacy": "privacy.html",
    "/terms": "terms.html",
    "/robots.txt": "robots.txt",
    "/sitemap.xml": "sitemap.xml"
}

for route, filename in routes.items():
    res = client.get(route)
    if res.status_code == 200:
        out_path = os.path.join(DIST_DIR, filename)
        with open(out_path, "wb") as f:
            f.write(res.content)
        print(f"Generated {out_path} ({len(res.content)} bytes)")
    else:
        print(f"FAILED to render {route}: {res.status_code}")

print("Static build completed successfully in dist/")
