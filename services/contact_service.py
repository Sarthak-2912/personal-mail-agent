from database import SessionLocal
from database.crud import (
    get_contact_by_department,
    get_contact_by_name,
    get_contacts,
)


class ContactService:

    def __init__(self):
        self.db = SessionLocal()

    def find_contact(self, name: str):
        return get_contact_by_name(self.db, name)

    def find_department(self, department: str):
        return get_contact_by_department(self.db, department)

    def list_contacts(self):
        return get_contacts(self.db)

    def close(self):
        self.db.close()