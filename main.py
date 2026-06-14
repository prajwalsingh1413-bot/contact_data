from fastapi import FastAPI, HTTPException
from routes.contact import router as contact_router
from routes.user import router as user_router
from middlewares.error_handler import http_exception_handler, generic_exception_handler    
from database import engine, Base
import models.contact
import models.user

app = FastAPI()

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

app.include_router(contact_router, prefix="/api/contacts", tags=["Contacts"])
app.include_router(user_router, prefix="/api/users", tags=["Users"])

@app.get("/")
def index():
    return {"message": "Hello, World!"}