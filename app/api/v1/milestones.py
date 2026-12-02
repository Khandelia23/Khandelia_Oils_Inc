"""
API v1 — Project Milestones & Journey Roadmap Endpoints
"""

from fastapi import APIRouter
from app.config import settings
from app.models.contact import ApiResponse

router = APIRouter(prefix="/milestones", tags=["Project Roadmap"])


@router.get("", response_model=ApiResponse)
def get_project_milestones():
    """
    Returns authentic project development milestones for the Alberta canola processing facility.
    Note: Milestones are actively verified. 2027 is a target year, not a commitment.
    """
    milestones = [
        {
            "id": 1,
            "title": "Business Planning & Economic Feasibility",
            "status": "underway",
            "status_label": "Underway",
            "description": "Comprehensive market analysis, operational modeling, feedstock sourcing strategy, and mechanical expelling economic feasibility.",
            "target": "2026",
            "verified": True
        },
        {
            "id": 2,
            "title": "Corporate Incorporation",
            "status": "completed",
            "status_label": "Completed (November 11, 2026)",
            "description": "Formal corporate structuring and federal/provincial entity registration under Khandelia Oils Inc. successfully completed on November 11, 2026.",
            "target": "Nov 2026",
            "verified": True
        },
        {
            "id": 3,
            "title": "Land Acquisition & Industrial Site Evaluation",
            "status": "in-progress",
            "status_label": "In Progress",
            "description": "Site assessment, land acquisition evaluation in the Fulton Industrial corridor, utility capacity verification, and commercial purchase discussions.",
            "target": "2026 / 2027",
            "verified": False
        },
        {
            "id": 4,
            "title": "Due Diligence, Environmental & Municipal Approvals",
            "status": "planned",
            "status_label": "Planned / Upcoming",
            "description": "Detailed environmental impact assessments, zoning verification, municipal development permits, and statutory compliance reviews.",
            "target": "Planned",
            "verified": False
        },
        {
            "id": 5,
            "title": "Facility Engineering & Architectural Design",
            "status": "future",
            "status_label": "Future",
            "description": "Civil, structural, and mechanical engineering for the ~100 TPD expeller press layout, seed handling, and storage systems.",
            "target": "Future",
            "verified": False
        },
        {
            "id": 6,
            "title": "Equipment Procurement & Mechanical Installation",
            "status": "future",
            "status_label": "Future",
            "description": "Delivery and assembly of heavy-duty continuous mechanical expeller presses, thermal conditioning units, and micro-filtration lines.",
            "target": "Future",
            "verified": False
        },
        {
            "id": 7,
            "title": "Commissioning & Commercial Production",
            "status": "future",
            "status_label": "Targeting 2027",
            "description": "Operational dry and wet testing, cold runs, and commercial startup targeting 2027, subject to engineering, permitting, and financing milestones.",
            "target": "2027 Target",
            "verified": False
        }
    ]

    return ApiResponse(
        success=True,
        message="Milestones roadmap retrieved successfully",
        data={
            "facility_location": "Alberta, Canada (Under Development)",
            "planning_capacity": f"~{settings.PLANNING_CAPACITY_TPD} tonnes per day (planning assumption)",
            "target_year": settings.FACILITY_TARGET_YEAR,
            "last_updated": settings.LAST_UPDATED_DATE,
            "regulatory_note": "The Alberta facility is currently under development. 2027 is a target, not a confirmed production commitment. Checkmarks and claims are strictly documented upon legal closing and statutory receipt.",
            "milestones": milestones
        }
    )

