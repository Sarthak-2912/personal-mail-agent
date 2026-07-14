import secrets


class SessionManager:

    def __init__(self):
        self.oauth_sessions = {}
        self.user_sessions = {}
        self.current_session = None

    # -------------------------
    # OAuth
    # -------------------------

    def create_oauth_session(self, state, flow):
        self.oauth_sessions[state] = flow

    def get_oauth_flow(self, state):
        return self.oauth_sessions.get(state)

    def remove_oauth_session(self, state):
        self.oauth_sessions.pop(state, None)

    # -------------------------
    # User
    # -------------------------

    def create_user_session(self, credentials):

        session_id = secrets.token_urlsafe(32)

        self.user_sessions[session_id] = credentials

        self.current_session = session_id

        return session_id

    def get_credentials(self, session_id=None):

        if session_id is None:
            session_id = self.current_session

        return self.user_sessions.get(session_id)

    def get_current_session(self):
        return self.current_session

    def logout(self):

        if self.current_session:

            self.user_sessions.pop(
                self.current_session,
                None
            )

            self.current_session = None


session_manager = SessionManager()