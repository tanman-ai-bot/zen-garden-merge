from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db

router = APIRouter()

@router.get("/friends")
async def get_friends(db: AsyncSession = Depends(get_db)):
    return {"message": "Friends list endpoint"}

@router.post("/friends/add")
async def add_friend(friend_id: int, db: AsyncSession = Depends(get_db)):
    return {"message": "Add friend endpoint"}

@router.get("/gifts")
async def get_gifts(db: AsyncSession = Depends(get_db)):
    return {"message": "Gifts endpoint"}

@router.post("/gifts/send")
async def send_gift(friend_id: int, gift_type: str, db: AsyncSession = Depends(get_db)):
    return {"message": "Send gift endpoint"}

@router.get("/visit/{user_id}")
async def visit_garden(user_id: int, db: AsyncSession = Depends(get_db)):
    return {"message": f"Visit garden {user_id} endpoint"}
