"""
Data Models for Contact Inquiries and Privacy Consent
"""

from datetime import datetime, timezone
from enum import Enum
from typing import Optional, Any
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from app.database.session import Base


class InquiryType(str, Enum):
    GENERAL = "General Inquiry"
    GROWER = "Farmer & Grower Partnerships"
    COMMERCIAL = "Commercial & Offtake Inquiries"
    EQUIPMENT = "Supply & Equipment Services"
    INVESTMENT = "Investment & Financing"
    MEDIA = "Media & Press"
    OTHER = "Other"


# SQLAlchemy DB Model
class ContactInquiryDB(Base):
    __tablename__ = "contact_inquiries"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(120), nullable=False)
    email = Column(String(255), nullable=False, index=True)
    inquiry_type = Column(String(80), nullable=False)
    message = Column(Text, nullable=False)
    ip_address = Column(String(60), nullable=True)
    user_agent = Column(String(300), nullable=True)
    is_reviewed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)


# Pydantic Schemas
class ContactInquiryCreate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=120, description="Full name of sender")
    email: EmailStr = Field(..., description="Valid contact email address")
    inquiry_type: str = Field(..., description="Category of inquiry")
    message: str = Field(..., min_length=10, max_length=4000, description="Detailed inquiry message")
    honeypot: Optional[str] = Field(default="", description="Spam trap field - must remain empty")


class ContactInquiryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    email: str
    inquiry_type: str
    created_at: datetime


class ApiResponse(BaseModel):
    success: bool
    message: str
    data: Optional[Any] = None
