from fastapi import FastAPI
from .database import engine, Base
from .api.routes import router

app = FastAPI(title="Model Registry Service")

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)

app.include_router(router)

@app.get("/")
def root():
    return {"message": "Model Registry Service Is Running"}
