"""
Khandelia Oils Inc. — Enterprise Website Application
FastAPI, REST APIs, Security Middleware & Semantic HTML5 Templates
"""

import os
from contextlib import asynccontextmanager
from datetime import datetime, timezone
from fastapi import FastAPI, Request, Response, status
from fastapi.responses import HTMLResponse, PlainTextResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from app.config import settings
from app.database.session import init_db
from app.api.v1.router import api_v1_router


# Lifespan Context Manager
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize database on startup
    init_db()
    yield


# 1. Initialize FastAPI Application
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.PROJECT_VERSION,
    description="Corporate web platform for Khandelia Oils Inc. — Canadian Canola Processing.",
    docs_url="/api/docs" if settings.ENVIRONMENT == "development" else None,
    redoc_url="/api/redoc" if settings.ENVIRONMENT == "development" else None,
    lifespan=lifespan,
)


# 2. Security Headers Middleware (OWASP Compliant)
class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        path = request.url.path
        if path.startswith("/static/css/") or path.startswith("/static/js/"):
            response.headers["Cache-Control"] = "public, max-age=31536000, immutable"
        elif path.startswith("/static/images/") or path.startswith("/static/video/"):
            response.headers["Cache-Control"] = "public, max-age=2592000, stale-while-revalidate=86400"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        
        # Content Security Policy (allows Google Fonts, local media, and strict self origins)
        csp = (
            "default-src 'self'; "
            "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
            "font-src 'self' https://fonts.gstatic.com data:; "
            "img-src 'self' data: https:; "
            "media-src 'self' data: blob:; "
            "script-src 'self' 'unsafe-inline'; "
            "connect-src 'self'; "
            "frame-ancestors 'none';"
        )
        response.headers["Content-Security-Policy"] = csp
        return response


app.add_middleware(SecurityHeadersMiddleware)

# 3. CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

# 4. Mount Static Assets & Templates
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
templates = Jinja2Templates(directory=TEMPLATES_DIR)

# 5. Include API v1 Endpoints
app.include_router(api_v1_router, prefix=settings.API_V1_STR)


# 6. Frontend Page Routes
@app.get("/", response_class=HTMLResponse)
def page_home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"active_page": "home"}
    )


@app.get("/about", response_class=HTMLResponse)
def page_about(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="about.html",
        context={"active_page": "about"}
    )


@app.get("/process", response_class=HTMLResponse)
def page_process(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="process.html",
        context={"active_page": "process"}
    )


@app.get("/journey", response_class=HTMLResponse)
def page_journey(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="journey.html",
        context={"active_page": "journey"}
    )


@app.get("/contact", response_class=HTMLResponse)
def page_contact(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="contact.html",
        context={"active_page": "contact"}
    )


@app.get("/privacy", response_class=HTMLResponse)
def page_privacy(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="privacy.html",
        context={"active_page": "privacy"}
    )


@app.get("/terms", response_class=HTMLResponse)
def page_terms(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="terms.html",
        context={"active_page": "terms"}
    )


# 7. SEO: favicon.ico, robots.txt and sitemap.xml
@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    favicon_path = os.path.join(STATIC_DIR, "images", "favicon.ico")
    if os.path.exists(favicon_path):
        return FileResponse(favicon_path, media_type="image/x-icon")
    return Response(status_code=404)


@app.get("/robots.txt", response_class=PlainTextResponse)
def robots_txt():
    content = """User-agent: *
Allow: /
Disallow: /api/
Disallow: /static/private/

Sitemap: https://khandelia.ca/sitemap.xml
"""
    return PlainTextResponse(content, media_type="text/plain")


@app.get("/sitemap.xml")
def sitemap_xml():
    now_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    xml_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://khandelia.ca/</loc>
    <lastmod>{now_date}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>https://khandelia.ca/about</loc>
    <lastmod>{now_date}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://khandelia.ca/process</loc>
    <lastmod>{now_date}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.9</priority>
  </url>
  <url>
    <loc>https://khandelia.ca/journey</loc>
    <lastmod>{now_date}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>
  <url>
    <loc>https://khandelia.ca/contact</loc>
    <lastmod>{now_date}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
  <url>
    <loc>https://khandelia.ca/privacy</loc>
    <lastmod>{now_date}</lastmod>
    <changefreq>yearly</changefreq>
    <priority>0.3</priority>
  </url>
  <url>
    <loc>https://khandelia.ca/terms</loc>
    <lastmod>{now_date}</lastmod>
    <changefreq>yearly</changefreq>
    <priority>0.3</priority>
  </url>
</urlset>"""
    return Response(content=xml_content, media_type="application/xml")


# 8. Custom Error Pages
@app.exception_handler(404)
def not_found_handler(request: Request, exc):
    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8">
      <title>Page Not Found — Khandelia Oils Inc.</title>
      <link rel="stylesheet" href="/static/css/design-system.css">
      <link rel="stylesheet" href="/static/css/layout.css">
    </head>
    <body style="display: flex; align-items: center; justify-content: center; min-height: 100vh; text-align: center; background: var(--color-warm-white); padding: 2rem;">
      <div style="max-width: 500px; background: white; padding: 3rem; border-radius: 12px; box-shadow: var(--shadow-md); border: 1px solid var(--color-border);">
        <img src="/static/images/logo_transparent.png" alt="Khandelia Oils" style="height: 48px; margin-bottom: 1.5rem;">
        <h1 style="font-family: var(--font-serif); color: var(--color-forest); margin-bottom: 1rem;">Page Not Found</h1>
        <p style="color: var(--color-charcoal-700); margin-bottom: 2rem;">The page you are looking for does not exist or has been moved.</p>
        <a href="/" class="btn btn-primary" style="display: inline-block;">Return to Home</a>
      </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html, status_code=status.HTTP_404_NOT_FOUND)
