from database import Base, Contact, SessionLocal, engine

Base.metadata.create_all(bind=engine)

db = SessionLocal()

contacts = [
    Contact(
        name="Karambir Singh",
        email="singhkarambir095@gmail.com",
        department="IT",
        designation="Software Engineer",
    ),
    Contact(
        name="Yohance",
        email="yohancemodi@gmail.com",
        department="HR",
        designation="HR Manager",
    ),
    Contact(
        name="Shivani",
        email="shivirawat1028@gmail.com",
        department="Finance",
        designation="Financial Analyst",
    ),
    Contact(
        name="Karambir ",
        email="karambirsingh9456@gmail.com",
        department="Sales",
        designation="Sales Executive",
    ),
    Contact(
        name="Sarthak Bhardwaj",
        email="sarthakbhardwaj2912@gmail.com",
        department="Engineering",
        designation="AI Engineer",
    ),
]

for contact in contacts:
    exists = (
        db.query(Contact)
        .filter(Contact.email == contact.email)
        .first()
    )

    if not exists:
        db.add(contact)

db.commit()
db.close()

print("Database seeded successfully.")