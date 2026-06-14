from pydantic import BaseModel

class ContactCreate(BaseModel):
    name: str
    email: str
    phone: str

class ContactResponse(BaseModel):
    id: str
    name: str
    email: str
    phone: str
    user_id: str

    class Config:
        from_attributes = True
