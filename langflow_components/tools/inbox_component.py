from lfx.custom import Component
from lfx.io import MessageTextInput, Output
from lfx.schema import Message

from services.inbox_service import InboxService
from langchain_core.tools import StructuredTool


class InboxComponent(Component):
    display_name = "Inbox Reader"
    description = "Reads today's emails from Gmail."
    icon = "Mail"
    name = "InboxReader"

    inputs = [
        MessageTextInput(
            name="session_id",
            display_name="Session ID",
            required=True,
            info="Session ID returned after Google OAuth."
        )
    ]

    outputs = [
        Output(
            name="result",
            display_name="Result",
            method="build_output",
        )
    ]

    def build_output(self) -> Message:

        service = InboxService(self.session_id)

        emails = service.get_today_emails()

        if not emails:
            return Message(text="No emails found.")

        lines = []

        for i, email in enumerate(emails, start=1):

            lines.append(
                f"""Email {i}

From: {email.get("from", "")}
Subject: {email.get("subject", "")}
Date: {email.get("date", "")}

Snippet:
{email.get("snippet", "")}
"""
            )

        result = "\n\n".join(lines)

        self.status = result

        return Message(text=result)