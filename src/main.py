from fastapi import FastAPI
from src import user,auth
from contextlib import asynccontextmanager
from db.models import create_tables

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield
version = "v1"

app = FastAPI(
    version= version,
    lifespan=lifespan
)

app.include_router(user.route, prefix= f"/users/{version}",tags=["Users"])     
app.include_router(auth.route, prefix= f"/auth",tags=["Users"])     