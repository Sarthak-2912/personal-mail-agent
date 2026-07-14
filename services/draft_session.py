class DraftSession:

    def __init__(self):
        self.current_draft = None

    def save(
        self,
        recipient: str,
        subject: str,
        body: str,
    ):

        self.current_draft = {
            "recipient": recipient,
            "subject": subject,
            "body": body,
        }

        print("\n========== DRAFT SAVED ==========")
        print(self.current_draft)
        print("=================================\n")

    def get(self):

        print("\n========== DRAFT LOADED ==========")
        print(self.current_draft)
        print("==================================\n")

        return self.current_draft

    def clear(self):

        self.current_draft = None


draft_session = DraftSession()