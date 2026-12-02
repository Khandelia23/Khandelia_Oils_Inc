"""
Comprehensive Test Suite for Khandelia Oils Inc. Corporate Platform
Tests HTML routes, REST API v1 endpoints, anti-spam, and security headers.
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database.session import init_db

client = TestClient(app)


@pytest.fixture(scope="session", autouse=True)
def setup_test_db():
    init_db()


# 1. Page Route Tests
def test_home_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "From Seed to Oil." in response.text
    assert "Khandelia Oils Inc." in response.text
    assert "NEW_logo.png" in response.text
    assert "Mechanical Expeller Pressing" in response.text
    # Check security headers
    assert response.headers.get("X-Frame-Options") == "DENY"
    assert response.headers.get("X-Content-Type-Options") == "nosniff"


def test_about_page():
    response = client.get("/about")
    assert response.status_code == 200
    assert "About Us" in response.text
    assert "A Canadian oilseed processing company with a long-term vision for Alberta." in response.text
    assert "Alberta Focused" in response.text
    assert "Quality &amp; Value" in response.text or "Quality & Value" in response.text
    assert "Long-Term Vision" in response.text


def test_process_page():
    response = client.get("/process")
    assert response.status_code == 200
    assert "Our Process" in response.text
    assert "Mechanical Expeller Pressing" in response.text
    assert "Solvent-Free Process" in response.text
    assert "Oil Filtration" in response.text
    assert "Meal Handling" in response.text
    # Verify parallel stream note
    assert "parallel outputs from pressing" in response.text


def test_journey_page():
    response = client.get("/journey")
    assert response.status_code == 200
    assert "Our Journey" in response.text
    assert "November 2026" in response.text
    assert "Targeting 2027" in response.text
    assert "Conceptual Rendering" in response.text
    assert "Business Planning &amp; Economic Feasibility" in response.text or "Business Planning" in response.text


def test_contact_page():
    response = client.get("/contact")
    assert response.status_code == 200
    assert "Contact Us" in response.text
    assert "ryaan@khandelia.ca" in response.text
    assert "website_url" in response.text  # Honeypot field exists
    assert "Send Message" in response.text


def test_privacy_page():
    response = client.get("/privacy")
    assert response.status_code == 200
    assert "Privacy Policy" in response.text
    assert "Alberta PIPA" in response.text
    assert "PIPEDA" in response.text
    assert "CASL" in response.text
    assert "Data Minimization" in response.text


def test_terms_page():
    response = client.get("/terms")
    assert response.status_code == 200
    assert "Terms of Use" in response.text
    assert "Forward-Looking" in response.text
    assert "100 tonnes per day" in response.text
    assert "Informational Purpose" in response.text
    assert "Conceptual Renderings" in response.text
    assert "Intellectual Property Rights" in response.text
    assert "Acceptable Use" in response.text
    assert "Limitation of Liability" in response.text
    assert "Governing Law" in response.text
    assert "Inquiries &amp; Legal Notices" in response.text or "Inquiries & Legal Notices" in response.text
    assert "ryaan@khandelia.ca" in response.text
    assert "sidebar-sticky-box" in response.text


# 2. SEO Tests
def test_robots_txt():
    response = client.get("/robots.txt")
    assert response.status_code == 200
    assert "User-agent: *" in response.text
    assert "Sitemap: https://khandelia.ca/sitemap.xml" in response.text


def test_sitemap_xml():
    response = client.get("/sitemap.xml")
    assert response.status_code == 200
    assert "https://khandelia.ca/" in response.text
    assert "https://khandelia.ca/about" in response.text
    assert "https://khandelia.ca/process" in response.text
    assert "https://khandelia.ca/journey" in response.text
    assert "https://khandelia.ca/contact" in response.text


# 3. API v1 Tests
def test_api_health():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "Khandelia Oils Inc."


def test_api_milestones():
    response = client.get("/api/v1/milestones")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert len(data["data"]["milestones"]) == 7
    assert data["data"]["target_year"] == 2027
    assert data["data"]["last_updated"] == "November 2026"


def test_api_contact_categories():
    response = client.get("/api/v1/contact/categories")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    categories = data["data"]["categories"]
    assert "General Inquiry" in categories
    assert "Farmer & Grower Partnerships" in categories


def test_api_contact_submission_success():
    payload = {
        "full_name": "Test Agricultural Partner",
        "email": "partner@albertacanola.example",
        "inquiry_type": "Farmer & Grower Partnerships",
        "message": "We operate a 5,000-acre canola farm near Edmonton and would like to learn about harvest delivery schedules.",
        "honeypot": ""
    }
    response = client.post("/api/v1/contact", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["success"] is True
    assert "inquiry_id" in data["data"]


def test_api_contact_honeypot_bot_rejection():
    payload = {
        "full_name": "Spam Bot 3000",
        "email": "spambot@darkweb.example",
        "inquiry_type": "General Inquiry",
        "message": "Click here to buy automated SEO rankings immediately.",
        "honeypot": "https://malicious-spam-link.example"
    }
    response = client.post("/api/v1/contact", json=payload)
    data = response.json()
    # Honeypot silently trapped
    assert data["success"] is False


def test_api_contact_validation_failure():
    # Invalid email
    payload = {
        "full_name": "John Doe",
        "email": "not-an-email",
        "inquiry_type": "General Inquiry",
        "message": "This is a test message with sufficient characters."
    }
    response = client.post("/api/v1/contact", json=payload)
    assert response.status_code == 422

