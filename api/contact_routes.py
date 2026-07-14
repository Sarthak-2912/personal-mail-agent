from fastapi import APIRouter, HTTPException, Query

from services.contact_service import ContactService

router = APIRouter(
    prefix="/contacts",
    tags=["Contacts"]
)


@router.get("/search")
def search_contact(
    query: str = Query(...)
):

    service = ContactService()

    try:

        contact = service.find_contact(query)

        if contact:
            return {
                "type": "person",
                "name": contact.name,
                "email": contact.email,
                "department": contact.department,
            }

        contacts = service.find_department(query)

        if contacts:

            return {
                "type": "department",
                "contacts": [
                    {
                        "name": person.name,
                        "email": person.email,
                        "department": person.department,
                    }
                    for person in contacts
                ],
            }

        raise HTTPException(
            status_code=404,
            detail="Contact not found.",
        )

    finally:
        service.close()