import base64

from email.mime.text import MIMEText

from google.oauth2.credentials import Credentials

from auth.gmail_service import build_gmail_service

from database import SessionLocal
from database.crud import get_active_gmail_credentials

from services.reply_session import reply_session
from services.email_session import email_session


class ReplySendService:

    def send(self):

        reply = reply_session.get()

        if reply is None:
            raise Exception("No reply draft available.")

        db = SessionLocal()

        try:
            creds = get_active_gmail_credentials(db)
        finally:
            db.close()

        if creds is None:
            raise Exception("No authenticated Gmail user.")

        credentials = Credentials.from_authorized_user_info(creds)

        service = build_gmail_service(credentials)

        message = MIMEText(reply["body"])

        message["to"] = reply["recipient"]

        message["subject"] = reply["subject"]

        message["In-Reply-To"] = reply["message_id"]

        message["References"] = reply["message_id"]

        raw = base64.urlsafe_b64encode(
            message.as_bytes()
        ).decode()

        result = (
            service.users()
            .messages()
            .send(
                userId="me",
                body={
                    "raw": raw,
                    "threadId": reply["thread_id"],
                },
            )
            .execute()
        )

        reply_session.clear()

        return result
    
email_session.clear()