from fastapi import APIRouter, HTTPException

from auth.session import session_manager
from services.inbox_service import InboxService

router = APIRouter(
    prefix="/agent",
    tags=["Agent"]
)


@router.get("/today")
def today():

    session_id = session_manager.get_current_session()

    if session_id is None:
        raise HTTPException(
            status_code=401,
            detail="Please authenticate first."
        )

    service = InboxService(session_id)

    return service.get_today_emails()