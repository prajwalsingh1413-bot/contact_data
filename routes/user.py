from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from schemas.user import UserRegister, UserLogin, UserResponse
from controllers.user import register_user, login_user, current_user

router = APIRouter()

@router.post("/register", response_model=UserResponse, status_code=201)
async def register(user: UserRegister, db: AsyncSession = Depends(get_db)):
    return await register_user(user, db)

@router.post("/login")
async def login(user: UserLogin, db: AsyncSession = Depends(get_db)):
    return await login_user(user, db)

@router.get("/me", response_model=UserResponse)
async def me(db: AsyncSession = Depends(get_db)):
    return await current_user(db)