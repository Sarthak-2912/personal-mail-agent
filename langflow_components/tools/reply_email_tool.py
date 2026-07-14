from langflow.custom import Component
from lfx.io import MessageTextInput, Output
from lfx.schema import Message

from services.reply_send_service import ReplySendService


class ReplyEmailTool(Component):

    display_name = "Reply Email"

    description = (
        "Send the previously drafted reply."
    )

    icon = "Reply"

    name = "ReplyEmailTool"

    inputs = [
        MessageTextInput(
            name="confirmation",
            display_name="Confirmation",
            tool_mode=True,
        )
    ]

    outputs = [
        Output(
            name="result",
            display_name="Result",
            method="reply_email",
            tool_mode=True,
        )
    ]

    def reply_email(self) -> Message:

        try:

            service = ReplySendService()

            result = service.send()

            return Message(
                text=(
                    f"✅ Reply sent successfully.\n\n"
                    f"Message ID: {result['id']}"
                )
            )

        except Exception as e:

            return Message(text=str(e))