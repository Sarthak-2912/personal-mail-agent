from langflow.custom import Component
from lfx.io import MessageTextInput, Output
from lfx.schema import Message

from services.send_service import SendService


class SendEmailTool(Component):

    display_name = "Send Email"

    description = (
        "Send the previously drafted email after explicit user confirmation."
    )

    icon = "Send"

    name = "SendEmailTool"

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
            method="send_email",
            tool_mode=True,
        )
    ]

    def send_email(
        self,
        confirmation: str = "",
    ) -> Message:

        try:

            service = SendService()

            result = service.send()

            return Message(
                text=(
                    f"✅ Email sent successfully.\n\n"
                    f"Message ID: {result['id']}"
                )
            )

        except Exception as e:

            return Message(text=str(e))