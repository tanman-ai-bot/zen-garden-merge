from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db

router = APIRouter()

@router.get("/grid")
async def get_merge_grid(db: AsyncSession = Depends(get_db)):
    return {"message": "Merge grid endpoint"}

@router.post("/merge")
async def merge_items(plant1_id: int, plant2_id: int, db: AsyncSession = Depends(get_db)):
    return {"message": "Merge endpoint"}

@router.post("/spawn")
async def spawn_item(plant_type: str, db: AsyncSession = Depends(get_db)):
    return {"message": "Spawn endpoint"}
