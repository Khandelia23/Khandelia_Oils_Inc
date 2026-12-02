"""
Khandelia Oils Inc. — Application Configuration
Reads environment variables with fallback defaults.
"""

from typing import List
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    PROJECT_NAME: str = "Khandelia Oils Inc."
    PROJECT_VERSION: str = "1.0.0"
    ENVIRONMENT: str = Field(default="development", description="development | production | staging")
    API_V1_STR: str = "/api/v1"

    # -------------------------------------------------------------------------
    # Contact Automation & Notification Recipients (Testing vs Production)
    # -------------------------------------------------------------------------
    # 1. Owner Notification Recipient (Testing: itchd.kogm@gmail.com | Prod: ryaan@khandelia.ca)
    # NOTE: During testing mode, ryaan@khandelia.ca is strictly NOT emailed.
    OWNER_NOTIFICATION_EMAIL: str = "itchd.kogm@gmail.com"
    NOTIFICATION_EMAIL: str = "itchd.kogm@gmail.com"  # Backwards compatibility

    # 2. User Confirmation Email Routing:
    # When USE_TEST_CONFIRMATION_EMAIL is True, all confirmation emails route to USER_CONFIRMATION_TEST_EMAIL (er.shivamwallu@gmail.com).
    # When set to False, confirmation emails are sent dynamically to the user's submitted email address.
    USE_TEST_CONFIRMATION_EMAIL: bool = True
    USER_CONFIRMATION_TEST_EMAIL: str = "er.shivamwallu@gmail.com"

    # Dual-Account Corporate SMTP Configuration (Automatic Quota Failover)
    SMTP_HOST: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    PRIMARY_SMTP_USER: str = "noreplykogm@gmail.com"
    PRIMARY_SMTP_PASSWORD: str = "eywx ymyd xntx mtrt"
    SECONDARY_SMTP_USER: str = "chd.kogm@gmail.com"
    SECONDARY_SMTP_PASSWORD: str = "piqv wcut yvxj mibn"

    # Google Sheets Webhook Integration
    GOOGLE_SHEETS_WEBHOOK_URL: str = ""

    # Database
    DATABASE_URL: str = Field(
        default="sqlite:///./khandelia.db",
        description="PostgreSQL or SQLite connection string"
    )

    # Security & Rate Limiting
    SECRET_KEY: str = Field(default="khandelia-oils-corporate-secure-key-2026", description="Secret key for security")
    RATE_LIMIT_CONTACT: str = "5/minute"
    CORS_ORIGINS: List[str] = ["*"]

    # Regulatory & Planning Metadata
    FACILITY_TARGET_YEAR: int = 2027
    PLANNING_CAPACITY_TPD: int = 100
    LAST_UPDATED_DATE: str = "November 2026"

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": True,
        "extra": "ignore"
    }


settings = Settings()

