from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.api.endpoints import auth, ws, health
from app.core.database import engine, Base

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Логика при старте
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Логика при выключении (если нужна)

app = FastAPI(title="Scalable API", lifespan=lifespan)

app.include_router(health.router, tags=["health"])
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(ws.router, tags=["websocket"])
