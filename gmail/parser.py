import base64


class GmailParser:

    @staticmethod
    def get_header(headers, name):

        for header in headers:
            if header["name"].lower() == name.lower():
                return header["value"]

        return ""

    @staticmethod
    def parse_message(message):

        payload = message.get("payload", {})
        headers = payload.get("headers", [])

        return {
            "messageId": message["id"],
            "threadId": message["threadId"],
            "subject": GmailParser.get_header(headers, "Subject"),
            "from": GmailParser.get_header(headers, "From"),
            "to": GmailParser.get_header(headers, "To"),
            "date": GmailParser.get_header(headers, "Date"),
            "snippet": message.get("snippet", ""),
        }

    @staticmethod
    def extract_plain_text(payload):

        if payload.get("mimeType") == "text/plain":

            data = payload.get("body", {}).get("data")

            if data:

                return base64.urlsafe_b64decode(
                    data + "=="
                ).decode(
                    "utf-8",
                    errors="ignore",
                )

        for part in payload.get("parts", []):

            text = GmailParser.extract_plain_text(part)

            if text:
                return text

        return ""