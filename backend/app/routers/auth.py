from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.models import User

router = APIRouter()

@router.post("/register")
async def register(username: str, email: str, password: str, db: AsyncSession = Depends(get_db)):
    # TODO: Implement registration
    return {"message": "Registration endpoint"}

@router.post("/login")
async def login(email: str, password: str, db: AsyncSession = Depends(get_db)):
    # TODO: Implement login with JWT
    return {"message": "Login endpoint"}
