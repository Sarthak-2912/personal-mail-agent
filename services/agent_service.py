from services.inbox_service import InboxService


class AgentService:

    def __init__(self, session_id: str):

        self.session_id = session_id
        self.inbox_service = InboxService(session_id)

    def get_today_emails(self):

        return self.inbox_service.get_today_emails()