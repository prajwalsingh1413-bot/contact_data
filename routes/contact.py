from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from schemas.contact import ContactCreate, ContactResponse
from controllers.contact import (
    get_contacts,
    create_contact,
    get_contact,
    update_contact,
    delete_contact
)
from middlewares.auth import get_current_user
from models.user import User
from typing import List

router = APIRouter()

@router.get("/", response_model=List[ContactResponse])
async def get_contacts_route(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await get_contacts(db, current_user)

@router.post("/", response_model=ContactResponse, status_code=201)
async def create_contact_route(
    contact: ContactCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await create_contact(contact, db, current_user)

@router.get("/{contact_id}", response_model=ContactResponse)
async def get_contact_route(
    contact_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await get_contact(contact_id, db, current_user)

@router.put("/{contact_id}", response_model=ContactResponse)
async def update_contact_route(
    contact_id: str,
    contact: ContactCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await update_contact(contact_id, contact, db, current_user)

@router.delete("/{contact_id}")
async def delete_contact_route(
    contact_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return await delete_contact(contact_id, db, current_user)
