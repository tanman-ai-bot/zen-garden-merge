from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db

router = APIRouter()

@router.get("/")
async def get_garden(db: AsyncSession = Depends(get_db)):
    return {"message": "Garden endpoint"}

@router.post("/plant")
async def plant_item(item_type: str, x: int, y: int, db: AsyncSession = Depends(get_db)):
    return {"message": "Plant endpoint"}

@router.post("/decorate")
async def place_decoration(decor_type: str, x: int, y: int, db: AsyncSession = Depends(get_db)):
    return {"message": "Decorate endpoint"}
