from langflow.custom import Component
from lfx.io import MessageTextInput, Output
from lfx.schema import Message

from services.search_service import SearchService


class SearchEmailsTool(Component):

    display_name = "Search Emails"
    description = "Search Gmail emails using keywords."
    icon = "Search"
    name = "SearchEmailsTool"

    inputs = [
        MessageTextInput(
            name="query",
            display_name="Search Query",
            tool_mode=True,
        )
    ]

    outputs = [
        Output(
            name="result",
            display_name="Result",
            method="search_emails",
            tool_mode=True,
        )
    ]

    def search_emails(self, query: str = "") -> Message:

        try:
            service = SearchService()

            emails = service.search(query)

            if not emails:
                return Message(text="No matching emails found.")

            output = []

            for email in emails:
                output.append(
                    f"""From: {email.get("from")}
Subject: {email.get("subject")}
Date: {email.get("date")}

Snippet:
{email.get("snippet")}
"""
                )

            return Message(text="\n\n".join(output))

        except Exception as e:
            return Message(text=str(e))