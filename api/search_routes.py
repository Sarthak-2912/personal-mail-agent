from fastapi import APIRouter, Query, HTTPException

from auth.session import session_manager
from services.search_service import SearchService

router = APIRouter(
    prefix="/search",
    tags=["Search"]
)


@router.get("/emails")
def search_emails(query: str = Query(...)):

    session_id = session_manager.get_current_session()

    if session_id is None:
        raise HTTPException(
            status_code=401,
            detail="Authenticate first."
        )

    service = SearchService(session_id)

    return service.search(query)