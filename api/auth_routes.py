from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import RedirectResponse

from database import SessionLocal
from database.crud import save_gmail_credentials

from auth.gmail_service import build_gmail_service
from auth.oauth import create_oauth_flow
from auth.session import session_manager

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.get("/login")
def login():

    flow = create_oauth_flow()

    authorization_url, state = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true",
        prompt="consent",
    )

    session_manager.create_oauth_session(state, flow)

    return RedirectResponse(authorization_url)


@router.get("/callback")
async def callback(request: Request):

    state = request.query_params.get("state")

    flow = session_manager.get_oauth_flow(state)

    if flow is None:
        raise HTTPException(
            status_code=400,
            detail="Invalid OAuth session"
        )

    flow.fetch_token(
        authorization_response=str(request.url)
    )

    credentials = flow.credentials

    # -----------------------------------------
    # Save Gmail credentials to the database
    # -----------------------------------------
    db = SessionLocal()

    try:
        save_gmail_credentials(db, credentials)
    finally:
        db.close()

    # OAuth session is no longer needed
    session_manager.remove_oauth_session(state)

    # Build Gmail service using fresh credentials
    service = build_gmail_service(credentials)

    profile = (
        service.users()
        .getProfile(userId="me")
        .execute()
    )

    print("=" * 50)
    print("LOGIN SUCCESS")
    print("Authenticated Gmail:", profile["emailAddress"])
    print("Credentials saved to database.")
    print("=" * 50)

    return {
        "message": "Authentication successful",
        "email_address": profile["emailAddress"],
        "messages_total": profile["messagesTotal"],
        "threads_total": profile["threadsTotal"],
    }