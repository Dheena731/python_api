from fastapi import FastAPI
from db.database import engine, Base
from routes.routes import router as user_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI + Redis + SQLAlchemy")

app.include_router(user_router)
