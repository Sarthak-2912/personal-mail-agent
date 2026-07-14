import base64

from email.mime.text import MIMEText
from google.oauth2.credentials import Credentials

from auth.gmail_service import build_gmail_service

from database import SessionLocal
from database.crud import get_active_gmail_credentials


class SendService:

    def send(self):

        db = SessionLocal()

        try:
            creds_data = get_active_gmail_credentials(db)
        finally:
            db.close()

        if creds_data is None:
            raise Exception("No authenticated Gmail user.")

        credentials = Credentials.from_authorized_user_info(creds_data)

        service = build_gmail_service(credentials)

        from services.draft_session import draft_session

        draft = draft_session.get()

        if draft is None:
            raise Exception("No draft available.")

        print("\nSending Draft:")
        print(draft)
        print()

        message = MIMEText(draft["body"])

        message["to"] = draft["recipient"]
        message["subject"] = draft["subject"]

        raw = base64.urlsafe_b64encode(
            message.as_bytes()
        ).decode()

        result = (
            service.users()
            .messages()
            .send(
                userId="me",
                body={
                    "raw": raw
                }
            )
            .execute()
        )

        draft_session.clear()

        return result