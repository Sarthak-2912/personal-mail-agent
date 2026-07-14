from langflow.custom import Component
from lfx.io import Output
from langchain_core.tools import StructuredTool

from auth.session import session_manager
from services.thread_service import ThreadService


class ReadThreadTool(Component):

    display_name = "Read Thread"

    description = "Read an entire Gmail conversation."

    icon = "MessageSquare"

    name = "ReadThreadTool"

    outputs = [
        Output(
            name="tools",
            display_name="Tools",
            method="build_tool",
        )
    ]

    def read_thread(self, thread_id: str) -> str:

        session_id = session_manager.get_current_session()

        if session_id is None:
            return "No authenticated Gmail user."

        service = ThreadService(session_id)

        thread = service.get_thread(thread_id)

        if not thread:
            return "Thread not found."

        result = []

        for email in thread:

            result.append(
                f"""
From: {email.get("from")}
Subject: {email.get("subject")}
Date: {email.get("date")}

Snippet:
{email.get("snippet")}
"""
            )

        return "\n\n".join(result)

    def build_tool(self):

        return StructuredTool.from_function(
            func=self.read_thread,
            name="read_thread",
            description="Read a Gmail conversation using a thread ID."
        )