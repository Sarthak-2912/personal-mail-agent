import json

from sqlalchemy.orm import Session

from .models import Contact, GmailSession


# -----------------------------
# Contact CRUD
# -----------------------------

def get_contact_by_name(db: Session, name: str):
    return (
        db.query(Contact)
        .filter(Contact.name.ilike(f"%{name}%"))
        .all()
    )


def get_contacts(db: Session):
    return db.query(Contact).all()


def get_contact_by_department(db: Session, department: str):
    return (
        db.query(Contact)
        .filter(Contact.department.ilike(f"%{department}%"))
        .all()
    )


# -----------------------------
# Gmail Session CRUD
# -----------------------------

def save_gmail_credentials(db: Session, credentials):

    db.query(GmailSession).update(
        {
            GmailSession.is_active: False
        }
    )

    session = GmailSession(
        credentials=credentials.to_json(),
        is_active=True,
    )

    db.add(session)
    db.commit()
    db.refresh(session)

    return session


def get_active_gmail_credentials(db: Session):

    session = (
        db.query(GmailSession)
        .filter(GmailSession.is_active == True)
        .first()
    )

    if session is None:
        return None

    return json.loads(session.credentials)