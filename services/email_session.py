class EmailSession:

    def __init__(self):

        self.current_email = None

    def save(self, email: dict):

        self.current_email = email

        print("\n========== CURRENT EMAIL ==========")
        print(self.current_email)
        print("===================================\n")

    def get(self):

        return self.current_email

    def clear(self):

        self.current_email = None


email_session = EmailSession()