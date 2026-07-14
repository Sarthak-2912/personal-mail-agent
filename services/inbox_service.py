from gmail.parser import GmailParser
from gmail.reader import GmailReader


class InboxService:

    def __init__(self):

        self.reader = GmailReader()

    def get_today_emails(self):

        messages = self.reader.list_today_emails()

        results = []

        for message in messages:

            full = self.reader.get_message(message["id"])

            parsed = GmailParser.parse_message(full)

            results.append(parsed)

        return results