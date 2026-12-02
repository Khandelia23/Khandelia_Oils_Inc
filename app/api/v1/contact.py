"""
API v1 — Contact & Inquiry Endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, Request, status, BackgroundTasks
from sqlalchemy.orm import Session
from app.config import settings
from app.database.session import get_db
from app.models.contact import (
    ContactInquiryCreate,
    ContactInquiryDB,
    ContactInquiryResponse,
    ApiResponse,
    InquiryType
)
from app.services.email_service import EmailService
from app.services.sheets_service import SheetsService

router = APIRouter(prefix="/contact", tags=["Contact & Inquiries"])


def _dispatch_inquiry_tasks(inquiry: ContactInquiryDB):
    """Executes corporate email notification, user confirmation, and Google Sheets sync in background."""
    # 1. Owner Notification Email (Testing: itchd.kogm@gmail.com | Production: ryaan@khandelia.ca)
    try:
        EmailService.notify_owner_new_inquiry(inquiry)
    except Exception as err:
        print(f"[ERROR in EmailService Owner Notification]: {err}")

    # 2. User Confirmation Email (Testing: khandelia@yopmail.com | Production: inquiry.email)
    try:
        EmailService.send_user_confirmation(inquiry)
    except Exception as err:
        print(f"[ERROR in EmailService User Confirmation]: {err}")

    # 3. Google Sheets Synchronization
    try:
        SheetsService.sync_inquiry(inquiry)
    except Exception as err:
        print(f"[ERROR in SheetsService]: {err}")


@router.get("/categories", response_model=ApiResponse)
def get_inquiry_categories():
    """Returns list of allowed inquiry categories."""
    categories = [e.value for e in InquiryType]
    return ApiResponse(
        success=True,
        message="Inquiry categories retrieved successfully",
        data={"categories": categories}
    )


@router.post("", response_model=ApiResponse, status_code=status.HTTP_201_CREATED)
def submit_contact_inquiry(
    inquiry: ContactInquiryCreate,
    request: Request,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """
    Submits a new business inquiry.
    Includes honeypot spam protection, input sanitization, database persistence,
    and automatic dual-account SMTP email notification + Google Sheets synchronization.
    """
    # 1. Anti-spam honeypot check
    if inquiry.honeypot and inquiry.honeypot.strip():
        # Silently reject spam bot
        return ApiResponse(
            success=False,
            message="Invalid submission detected."
        )

    # 2. Extract client metadata for audit and privacy logging
    client_ip = request.client.host if request.client else "unknown"
    user_agent = request.headers.get("user-agent", "unknown")[:300]
    
    # 3. Create database record
    db_inquiry = ContactInquiryDB(
        full_name=inquiry.full_name.strip(),
        email=str(inquiry.email).lower().strip(),
        inquiry_type=inquiry.inquiry_type.strip(),
        message=inquiry.message.strip(),
        ip_address=client_ip,
        user_agent=user_agent
    )

    db.add(db_inquiry)
    db.commit()
    db.refresh(db_inquiry)

    # 4. Dispatch notification and Google Sheets sync in background
    background_tasks.add_task(_dispatch_inquiry_tasks, db_inquiry)

    return ApiResponse(
        success=True,
        message="Thank you for reaching out to Khandelia Oils Inc. Your inquiry has been received, and our team will get in touch shortly.",
        data={"inquiry_id": db_inquiry.id, "created_at": db_inquiry.created_at.isoformat()}
    )
