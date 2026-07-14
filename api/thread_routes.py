from fastapi import APIRouter, HTTPException

from auth.session import session_manager
from services.thread_service import ThreadService

router = APIRouter(
    prefix="/thread",
    tags=["Thread"]
)


@router.get("/{thread_id}")
def read_thread(thread_id: str):

    session_id = session_manager.get_current_session()

    if session_id is None:
        raise HTTPException(
            status_code=401,
            detail="Authenticate first."
        )

    service = ThreadService(session_id)

    return service.get_thread(thread_id)