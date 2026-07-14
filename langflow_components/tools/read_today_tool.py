from langflow.custom import Component
from lfx.io import Output
from lfx.schema import Message

from services.inbox_service import InboxService


class ReadTodayEmails(Component):

    display_name = "Read Today's Emails"
    description = "Read today's Gmail emails."
    icon = "Mail"
    name = "ReadTodayEmails"

    outputs = [
        Output(
            name="result",
            display_name="Result",
            method="read_today_emails",
            tool_mode=True,
        )
    ]

    def read_today_emails(self) -> Message:

        try:
            service = InboxService()

            emails = service.get_today_emails()

            if not emails:
                return Message(text="No emails found today.")

            result = []

            for email in emails:
                result.append(
                    f"""From: {email.get("from")}
Subject: {email.get("subject")}
Date: {email.get("date")}

Snippet:
{email.get("snippet")}
"""
                )

            return Message(
                text="\n\n".join(result)
            )

        except Exception as e:
            return Message(text=str(e))