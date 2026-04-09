import uvicorn
from fastapi import FastAPI
from database import Base, engine
from Controller.customer_controller import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Customer Service")
app.include_router(router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8001, reload=True)