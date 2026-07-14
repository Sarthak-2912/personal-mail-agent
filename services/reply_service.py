from services.email_session import email_session

from gmail.reader import GmailReader
from gmail.parser import GmailParser


class ReplyService:

    def __init__(self):

        self.reader = GmailReader()

    def get_current_email(self):

        return email_session.get()

    def find_latest_email(self, sender):

        messages = self.reader.search_messages(
            f"from:{sender}",
            max_results=1,
        )

        if not messages:
            return None

        message = self.reader.get_message(
            messages[0]["id"]
        )

        parsed = GmailParser.parse_message(
            message
        )

        parsed["body"] = GmailParser.extract_plain_text(
            message["payload"]
        )

        parsed["threadId"] = message["threadId"]

        parsed["messageId"] = message["id"]

        return parsed