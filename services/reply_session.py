class ReplySession:

    def __init__(self):

        self.current_reply = None

    def save(
        self,
        recipient,
        thread_id,
        message_id,
        subject,
        body,
    ):

        self.current_reply = {
            "recipient": recipient,
            "thread_id": thread_id,
            "message_id": message_id,
            "subject": subject,
            "body": body,
        }

        print("\n========== REPLY SAVED ==========")
        print(self.current_reply)
        print("=================================\n")

    def get(self):

        print("\n========== REPLY LOADED ==========")
        print(self.current_reply)
        print("==================================\n")

        return self.current_reply

    def clear(self):

        self.current_reply = None


reply_session = ReplySession()