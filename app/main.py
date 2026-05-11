from fastapi import FastAPI

from app import routers, upload_routers, search_router
from app.database import engine
from app.database import Base
from app.routers import get_db

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Social Feed Microservice"
)

app.include_router(routers.router)
app.include_router(upload_routers.router)
app.include_router(search_router.router)