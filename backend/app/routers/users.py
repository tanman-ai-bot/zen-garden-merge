from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db

router = APIRouter()

@router.get("/me")
async def get_profile(db: AsyncSession = Depends(get_db)):
    return {"message": "Profile endpoint"}

@router.get("/{user_id}")
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    return {"message": f"User {user_id} endpoint"}
