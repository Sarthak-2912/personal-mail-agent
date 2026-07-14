from langflow.custom import Component
from lfx.io import MessageTextInput, Output
from lfx.schema import Message

from services.contact_service import ContactService


class FindContactTool(Component):

    display_name = "Find Contact"
    description = "Find contacts by name or department."
    icon = "Users"
    name = "FindContactTool"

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
            method="find_contact",
            tool_mode=True,
        )
    ]

    def find_contact(self, query: str = "") -> Message:

        service = ContactService()

        try:

            query = query.strip()

            # ----------------------------
            # List all contacts
            # ----------------------------
            if not query:

                contacts = service.list_contacts()

                if not contacts:
                    return Message(text="No contacts found.")

                result = []

                for person in contacts:

                    result.append(
                        f"""Name: {person.name}
Email: {person.email}
Department: {person.department}"""
                    )

                return Message(
                    text="\n\n".join(result)
                )

            # ----------------------------
            # Search by name
            # ----------------------------
            contacts = service.find_contact(query)

            if contacts:

                result = []

                for person in contacts:

                    result.append(
                        f"""Name: {person.name}
Email: {person.email}
Department: {person.department}"""
                    )

                return Message(
                    text="\n\n".join(result)
                )

            # ----------------------------
            # Search by department
            # ----------------------------
            contacts = service.find_department(query)

            if contacts:

                result = []

                for person in contacts:

                    result.append(
                        f"""Name: {person.name}
Email: {person.email}
Department: {person.department}"""
                    )

                return Message(
                    text="\n\n".join(result)
                )

            return Message(
                text="No matching contacts found."
            )

        except Exception as e:

            return Message(
                text=str(e)
            )

        finally:
            service.close()