from fastapi import APIRouter
from pydantic import BaseModel

from services.send_service import SendService

router = APIRouter(
    prefix="/send",
    tags=["Send"]
)


class SendRequest(BaseModel):

    recipient: str

    subject: str

    body: str


@router.post("/")
def send_email(request: SendRequest):

    service = SendService()

    result = service.send(
        request.recipient,
        request.subject,
        request.body,
    )

    return {
        "message": "Email sent successfully.",
        "gmail_id": result["id"],
    }