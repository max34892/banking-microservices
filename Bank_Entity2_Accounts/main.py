from fastapi import FastAPI
from database import Base, engine
from Controller.accounts_controller import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Accounts API")
app.include_router(router)