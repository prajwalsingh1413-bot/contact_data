  from fastapi import HTTPException, status                                                  
  from sqlalchemy.ext.asyncio import AsyncSession
  from sqlalchemy.future import select
  from models.contact import Contact
  from schemas.contact import ContactCreate

  async def get_contacts(db: AsyncSession):
      result = await db.execute(select(Contact))
      contacts = result.scalars().all()
      return contacts
# - select(Contact) — builds the SQL query: SELECT * FROM contacts
 # - await db.execute(...) — sends query to PostgreSQL and waits for response
#  - result.scalars().all() — extracts the actual list of Contact objects from the result     

  async def create_contact(contact: ContactCreate, db: AsyncSession):
      new_contact = Contact(
          name=contact.name,
          email=contact.email,
          phone=contact.phone
      )
      db.add(new_contact)
      await db.commit()
      await db.refresh(new_contact)
      return new_contact

  async def get_contact(contact_id: str, db: AsyncSession):
      result = await db.execute(select(Contact).where(Contact.id == contact_id))
      contact = result.scalars().first()
      if not contact:
          raise HTTPException(
              status_code=status.HTTP_404_NOT_FOUND,
              detail=f"Contact with id {contact_id} not found"
          )
      return contact

  async def update_contact(contact_id: str, contact: ContactCreate, db: AsyncSession):       
      result = await db.execute(select(Contact).where(Contact.id == contact_id))
      existing_contact = result.scalars().first()
      if not existing_contact:
          raise HTTPException(
              status_code=status.HTTP_404_NOT_FOUND,
              detail=f"Contact with id {contact_id} not found"
          )
      existing_contact.name = contact.name
      existing_contact.email = contact.email
      existing_contact.phone = contact.phone
      await db.commit()
      await db.refresh(existing_contact)
      return existing_contact

  async def delete_contact(contact_id: str, db: AsyncSession):
      result = await db.execute(select(Contact).where(Contact.id == contact_id))
      contact = result.scalars().first()
      if not contact:
          raise HTTPException(
              status_code=status.HTTP_404_NOT_FOUND,
              detail=f"Contact with id {contact_id} not found"
          )
      await db.delete(contact)
      await db.commit()
      return {"message": f"Contact {contact_id} deleted"}
