from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.database import init_db
from app.routers import auth, users, garden, merge, social

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    yield
    # Shutdown

app = FastAPI(
    title="Zen Garden API",
    description="Merge & Bloom game backend",
    version="0.1.0",
    lifespan=lifespan
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(garden.router, prefix="/garden", tags=["garden"])
app.include_router(merge.router, prefix="/merge", tags=["merge"])
app.include_router(social.router, prefix="/social", tags=["social"])

@app.get("/health")
async def health_check():
    return {"status": "ok", "version": "0.1.0"}
