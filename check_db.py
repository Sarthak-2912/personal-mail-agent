from database import SessionLocal
from database.models import Contact

db = SessionLocal()

contacts = db.query(Contact).all()

print(f"Total contacts: {len(contacts)}")

for contact in contacts:
    print(contact.id, contact.name, contact.email)

db.close()