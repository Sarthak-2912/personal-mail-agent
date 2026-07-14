from langflow.custom import Component
from lfx.io import MessageTextInput, Output
from lfx.schema import Message

from services.reply_service import ReplyService
from services.reply_draft_service import ReplyDraftService


class ReplyDraftTool(Component):

    display_name = "Draft Reply"

    description = (
        "Reply to the currently opened email.\n"
        "Use this whenever the user says:\n"
        "- reply\n"
        "- reply to this email\n"
        "- reply to this mail\n"
        "- respond\n"
        "- answer this email\n\n"
        "This tool ONLY replies to the currently opened email.\n"
        "The user must have opened an email first."
    )

    icon = "Reply"

    name = "ReplyDraftTool"

    inputs = [
        MessageTextInput(
            name="instruction",
            display_name="Instruction",
            info="What should the reply say?",
            tool_mode=True,
        ),
    ]

    outputs = [
        Output(
            name="result",
            display_name="Result",
            method="draft_reply",
            tool_mode=True,
        )
    ]

    def draft_reply(self) -> Message:

        try:

            instruction = self.instruction.strip()

            reply_service = ReplyService()

            email = reply_service.get_current_email()

            if email is None:

                return Message(
                    text=(
                        "No email is currently open.\n\n"
                        "Please open an email first before asking me to reply."
                    )
                )

            print("\n" + "=" * 60)
            print("REPLY DRAFT TOOL")
            print("Current Email:")
            print(email)
            print("Instruction:", instruction)
            print("=" * 60)

            draft_service = ReplyDraftService()

            draft = draft_service.generate(
                email=email,
                instruction=instruction,
            )

            return Message(text=draft)

        except Exception as e:

            import traceback

            traceback.print_exc()

            return Message(text=str(e))