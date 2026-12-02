# Khandelia Oils Inc. — Corporate Web Platform

[![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12%20%7C%203.14-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.141+-009688.svg)](https://fastapi.tiangolo.com/)
[![WCAG](https://img.shields.io/badge/Accessibility-WCAG%202.2%20AA-success.svg)](https://www.w3.org/WAI/standards-guidelines/wcag/)
[![Privacy](https://img.shields.io/badge/Compliance-DPDP%202023%20%7C%20Alberta%20PIPA-green.svg)](https://khandelia.ca/privacy)

A modern, high-performance, and future-ready enterprise website engineered for **Khandelia Oils Inc.**, a Canadian oilseed processing company developing plans for an Alberta-based mechanical-expeller canola facility.

---

## 1. Project Overview & Governance

Khandelia Oils Inc. is establishing an Alberta-based facility focused on mechanical expeller pressing of Canadian-grown canola seed into high-grade canola oil and nutrient-dense canola meal.

### Key Planning Assumptions
- **Facility Concept:** Continuous mechanical expeller pressing (100% solvent-free; zero hexane extraction).
- **Planning Capacity:** Approximately 100 tonnes of seed per day (planning assumption subject to final engineering and statutory approvals).
- **Target Startup Year:** **2027** (*explicitly a planning target, not a contractual or operational commitment*).
- **Primary Domain:** `khandelia.ca`
- **Primary Working Contact:** `ryaan@khandelia.ca`
- **Official Social Channel:** Instagram [`@khandeliaoils`](https://www.instagram.com/khandeliaoils)

---

## 2. Design System & Brand Identity

The website follows an international editorial design aesthetic crafted specifically for the intersection of Canadian agriculture and industrial engineering.

### Brand Color Palette
- **Forest Green (`#174D35`):** Primary corporate brand color, signaling environmental stewardship, agriculture, and longevity.
- **Canola Gold (`#E9B832`):** Vibrant accent inspired by blooming prairie canola fields and cold-pressed golden oil.
- **Warm White (`#F5F2E8`):** Organic linen background creating natural warmth, contrast, and high readability.
- **Deep Pine Charcoal (`#17231C`):** High-contrast text color exceeding WCAG 2.2 AA standards (ratio > 11:1).
- **Pure White (`#FFFFFF`):** Crisp surface highlight for cards, forms, and elevation accents.

### Typography
- **Headings:** `Playfair Display` (editorial serif with refined ligatures and authoritative corporate presence).
- **Body & UI:** `Plus Jakarta Sans` (clean, humanist geometric sans-serif engineered for high legibility across mobile and 4K displays).

---

## 3. Website Structure & Pages

1. **Home (`/`):**
   - Editorial hero with responsive picture tag: *"From Seed to Oil."*
   - Key highlights ribbon (Canadian Grown, Mechanically Pressed, High-Quality Canola Oil, Alberta Processing Facility Under Development).
   - Facility showcase with authentic conceptual rendering and required statutory planning disclosure.
   - Three strategic pillars (Alberta Focused, Quality & Value, Long-Term Vision).
   - The Mechanical Advantage overview and roadmap summary.

2. **About Us (`/about`):**
   - Company story, mission, and long-term vision.
   - Three core development themes.
   - Alberta Agricultural Corridor interactive map and infrastructure rationale (highways 16 & 2, CN/CP rail corridors, livestock feed hubs).

3. **Our Process (`/process`):**
   - Factual breakdown of mechanical continuous screw expeller pressing.
   - 5-stage sequential process: Seed Reception & Cleaning &rarr; Conditioning &rarr; Mechanical Pressing &rarr; **Parallel Output Streams** (Oil Clarification & Micro-Filtration vs. Canola Meal Granulation).
   - Technical comparison table: Mechanical Expeller vs. Chemical Hexane Solvent extraction.

4. **Our Journey (`/journey`):**
   - Transparent development roadmap with interactive status filter (All, Underway, In Progress, Planned, Future).
   - Factual milestone tracking with "Last Updated: November 2026" notice and explicit 2027 target disclosure.
   - Conceptual architectural rendering showcase with disclaimer.
   - *"The Road Ahead"* strategic outlook.

5. **Contact (`/contact`):**
   - Verified contact information (`ryaan@khandelia.ca`).
   - Accessible inquiry form with category selection (General, Grower Partnerships, Commercial Offtake, Supply & Equipment, Investment, Media).
   - Multi-layer spam defense: hidden honeypot field, human interaction timing verification, and client-side sanitization.
   - Instant live feedback, accessible status announcements, and automatic email dispatch simulation.

6. **Privacy Notice (`/privacy`):**
   - Privacy-by-design disclosure adhering to India's DPDP Act 2023 and Alberta's Personal Information Protection Act (PIPA) / PIPEDA.
   - Data minimization, retention limits, access/rectification/erasure rights, and privacy officer contact.

7. **Terms of Use & Disclaimers (`/terms`):**
   - Forward-looking statements disclosure, intellectual property rights, and conceptual rendering notices.

---

## 4. Technical Architecture

```
Website/
├── app/
│   ├── main.py                  # FastAPI application, security headers, page routes
│   ├── config.py                # Pydantic v2 BaseSettings configuration (.env)
│   ├── api/
│   │   └── v1/
│   │       ├── router.py        # API v1 aggregator
│   │       ├── contact.py       # REST endpoint for inquiries (honeypot, DB, alerts)
│   │       ├── milestones.py    # Structured milestone roadmap data endpoint
│   │       └── health.py        # Health diagnostics endpoint
│   ├── models/
│   │   └── contact.py           # Pydantic v2 schemas and SQLAlchemy DB models
│   ├── database/
│   │   └── session.py           # Database engine (SQLite dev fallback, PostgreSQL ready)
│   ├── services/
│   │   └── email_service.py     # Email notification service
│   ├── templates/               # Semantic HTML5 Jinja2 templates
│   │   ├── base.html            # Shared layout, header, footer, consent banner
│   │   ├── index.html           # Home page
│   │   ├── about.html           # About Us
│   │   ├── process.html         # Our Process
│   │   ├── journey.html         # Our Journey
│   │   ├── contact.html         # Contact Us
│   │   ├── privacy.html         # Privacy Policy (DPDP & Alberta PIPA)
│   │   └── terms.html           # Legal Terms & Disclaimers
│   └── static/
│       ├── css/
│       │   ├── design-system.css# Design tokens, variables, typography
│       │   ├── layout.css       # Header, navigation, footer, grid
│       │   ├── components.css   # Buttons, cards, process flow, forms, banners
│       │   └── pages.css        # Page-specific editorial styles & comparison table
│       ├── js/
│       │   ├── main.js          # Mobile drawer, scroll elevation, reveal animations
│       │   ├── forms.js         # Accessible validation, spam defense, AJAX submit
│       │   ├── consent.js       # Cookie & privacy consent banner (DPDP/PIPA)
│       │   └── timeline.js      # Milestone filtering & roadmap interactivity
│       └── images/              # High-res WebP/PNG assets, master logos
├── dist/                        # Pre-compiled static HTML bundle (Netlify/Vercel ready)
├── tests/
│   └── test_app.py              # Pytest automated test suite (15/15 tests passing)
├── scripts/
│   ├── build_static.py          # Static site generator freezing templates to dist/
│   ├── capture_screenshots.py   # Automated Playwright desktop & mobile screenshot QA
│   └── prepare_logo.py          # Official logo processing and asset pipeline
├── Dockerfile                   # Production container definition
├── docker-compose.yml           # Multi-service stack with PostgreSQL
├── requirements.txt             # Python dependencies
├── .env.example                 # Documented environment variables
└── README.md
```

---

## 5. Security & Privacy Implementations

- **OWASP Secure HTTP Headers:**
  - `Content-Security-Policy`: Restricts resource execution to verified origins and Google Fonts.
  - `X-Frame-Options: DENY`: Full protection against clickjacking.
  - `X-Content-Type-Options: nosniff`: Prevents MIME-sniffing exploits.
  - `Strict-Transport-Security`: Enforces SSL/TLS with subdomains.
  - `Referrer-Policy: strict-origin-when-cross-origin`.
  - `Permissions-Policy`: Restricts camera, microphone, and geolocation hardware access.
- **Spam Defense:**
  - Hidden honeypot form field (`website_url`).
  - Submission timestamp validation (rejects automated bot posts submitted faster than 1.5s).
- **Data Protection:**
  - Database parameterized queries via SQLAlchemy (immune to SQL injection).
  - Pydantic v2 strict type validation and HTML escaping against XSS.
  - Privacy preference storage with granular Essential vs Analytics options.

---

## 6. Installation & Local Development

### Prerequisites
- Python 3.11+ (tested on Python 3.11, 3.12, 3.14)
- Pip

### Setup Steps
```bash
# 1. Clone repository and navigate to project root
cd Website

# 2. Create virtual environment
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Copy environment variables
cp .env.example .env

# 5. Run automated test suite
python -m pytest -v tests/test_app.py

# 6. Start development server
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```
Open your browser at `http://127.0.0.1:8000`.

---

## 7. Deployment Instructions

### Option A: Docker / Container Deployment (Recommended for Full-Stack)
```bash
docker-compose up --build -d
```
Starts the FastAPI application on port 8000 linked with a healthy PostgreSQL 16 database.

### Option B: Static Hosting (Netlify, Vercel, AWS S3, Cloudflare Pages)
Run the static generator:
```bash
python scripts/build_static.py
```
Deploy the generated `dist/` directory directly to your static hosting provider. The contact form can submit to your deployed FastAPI backend at `/api/v1/contact`.

---

## 8. Verified Maintenance & Updates

- **Updating Project Milestones:** Edit `app/api/v1/milestones.py` or `app/templates/journey.html` and update `LAST_UPDATED_DATE` in `app/config.py`.
- **Contact Routing:** Inquiries are routed to `NOTIFICATION_EMAIL` defined in `.env` (default: `ryaan@khandelia.ca`).
- **Database Inspection:** Inquiries are persisted in `contact_inquiries` table with timestamps, IP address audit logs, and inquiry categories.

