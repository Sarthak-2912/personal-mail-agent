from gmail.reader import GmailReader
from gmail.parser import GmailParser
from services.email_session import email_session


class SearchService:

    def __init__(self):

        self.reader = GmailReader()

    def search(
        self,
        query: str,
    ):

        messages = self.reader.search_messages(query)

        results = []

        for message in messages:

            full = self.reader.get_message(
                message["id"]
            )

            parsed = GmailParser.parse_message(
                full
            )

            parsed["body"] = GmailParser.extract_plain_text(
                full["payload"]
            )

            email_session.save(parsed)

            results.append(parsed)

        return results