from langflow.custom import Component
from lfx.io import MessageTextInput, Output
from lfx.schema import Message

from services.contact_service import ContactService
from services.draft_service import DraftService


class DraftEmailTool(Component):

    display_name = "Draft Email"

    description = (
        "Compose a NEW email only.\n"
        "Use this tool only when the user wants to start a brand-new email.\n"
        "Examples:\n"
        "- Email Shivani\n"
        "- Draft an email to HR\n"
        "- Send an email to IT\n\n"
        "Never use this tool for replying to an existing email."
    )

    icon = "FileText"

    name = "DraftEmailTool"

    inputs = [
        MessageTextInput(
            name="recipient",
            display_name="Recipient",
            info="Recipient name or email address.",
            tool_mode=True,
        ),
        MessageTextInput(
            name="instruction",
            display_name="Instruction",
            info="What should the email say?",
            tool_mode=True,
        ),
    ]

    outputs = [
        Output(
            name="result",
            display_name="Result",
            method="draft_email",
            tool_mode=True,
        )
    ]

    def draft_email(self) -> Message:

        try:

            recipient = self.recipient.strip()
            instruction = self.instruction.strip()

            print("\n" + "=" * 60)
            print("DRAFT EMAIL TOOL")
            print("Recipient Input :", recipient)
            print("Instruction     :", instruction)
            print("=" * 60)

            contact_service = ContactService()

            try:

                contact = contact_service.find_contact(recipient)

                if contact:

                    recipient_name = contact.name
                    recipient_email = contact.email

                else:

                    recipient_name = recipient
                    recipient_email = recipient

            finally:

                contact_service.close()

            print("Resolved Name  :", recipient_name)
            print("Resolved Email :", recipient_email)

            service = DraftService()

            draft = service.generate(
                recipient_name=recipient_name,
                recipient_email=recipient_email,
                instruction=instruction,
            )

            print("\nDraft generated successfully.\n")

            return Message(text=draft)

        except Exception as e:

            import traceback

            traceback.print_exc()

            return Message(text=str(e))