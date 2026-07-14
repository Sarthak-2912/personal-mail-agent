from gmail.parser import GmailParser
from gmail.reader import GmailReader


class ThreadService:

    def __init__(self, session_id: str):

        self.reader = GmailReader(session_id)

    def get_thread(self, thread_id: str):

        thread = (
            self.reader.service
            .users()
            .threads()
            .get(
                userId="me",
                id=thread_id
            )
            .execute()
        )

        messages = []

        for msg in thread.get("messages", []):

            parsed = GmailParser.parse_message(msg)

            messages.append(parsed)

        return messages