from datetime import datetime

from google.oauth2.credentials import Credentials

from auth.gmail_service import build_gmail_service

from database import SessionLocal
from database.crud import get_active_gmail_credentials


class GmailReader:

    def __init__(self, session_id: str | None = None):

        db = SessionLocal()

        try:

            creds_data = get_active_gmail_credentials(db)

        finally:
            db.close()

        if creds_data is None:
            raise ValueError("No authenticated Gmail user.")

        credentials = Credentials.from_authorized_user_info(creds_data)

        self.service = build_gmail_service(credentials)

    def get_profile(self):
        return (
            self.service
            .users()
            .getProfile(userId="me")
            .execute()
        )

    def list_today_emails(self, max_results: int = 10):

        today = datetime.now().strftime("%Y/%m/%d")

        response = (
            self.service
            .users()
            .messages()
            .list(
                userId="me",
                q=f"after:{today}",
                maxResults=max_results
            )
            .execute()
        )

        return response.get("messages", [])
    
    def search_messages(
        self,
        query: str,
        max_results: int = 10,
    ):

        response = (
            self.service
            .users()
            .messages()
            .list(
                userId="me",
                q=query,
                maxResults=max_results,
            )
            .execute()
        )

        return response.get("messages", [])
    
    def get_message(self, message_id: str):

        message = (
            self.service
            .users()
            .messages()
            .get(
                userId="me",
                id=message_id,
                format="metadata"
            )
            .execute()
        )

        return message