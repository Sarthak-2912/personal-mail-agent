from fastapi import APIRouter
from pydantic import BaseModel

from services.draft_service import DraftService

router = APIRouter(
    prefix="/draft",
    tags=["Draft"],
)


class DraftRequest(BaseModel):

    recipient: str

    instruction: str


@router.post("/")
def create_draft(request: DraftRequest):

    service = DraftService()

    return {
        "draft": service.generate(
            request.recipient,
            request.instruction,
        )
    }