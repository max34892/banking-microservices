from fastapi import FastAPI
from database import Base, engine
from Controllers.transaction_controller import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Transaction Service")
app.include_router(router)