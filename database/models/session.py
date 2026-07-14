from sqlalchemy import Column, Integer, Text, Boolean

from database import Base


class GmailSession(Base):
    __tablename__ = "gmail_sessions"

    id = Column(Integer, primary_key=True, index=True)

    credentials = Column(Text, nullable=False)

    is_active = Column(Boolean, default=True)