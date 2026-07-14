from fastapi import APIRouter, HTTPException

from services.agent_service import AgentService

router = APIRouter(
    prefix="/gmail",
    tags=["Gmail"]
)


@router.get("/today")
def today(session_id: str):

    try:

        agent = AgentService(session_id)

        emails = agent.get_today_emails()

        return {
            "count": len(emails),
            "emails": emails
        }

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )