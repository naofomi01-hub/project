from fastapi import FastAPI
from .database import Base, engine
from .routers import tasks

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Service API")

app.include_router(tasks.router)
