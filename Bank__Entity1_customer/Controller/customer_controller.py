from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from Service import customer_service
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/api/customers", tags=["Customers"])

# --- Schemas ---
class CustomerIn(BaseModel):
    full_name: str
    phone:     str
    email:     str
    address:   Optional[str] = None

class CustomerUpdate(BaseModel):
    full_name: Optional[str] = None
    phone:     Optional[str] = None
    email:     Optional[str] = None
    address:   Optional[str] = None

# --- Routes ---
@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return customer_service.get_all(db)

@router.get("/{customer_id}")
def get_one(customer_id: int, db: Session = Depends(get_db)):
    return customer_service.get_by_id(db, customer_id)

@router.post("/", status_code=201)
def create(data: CustomerIn, db: Session = Depends(get_db)):
    return customer_service.create(db, data.model_dump())

@router.put("/{customer_id}")
def update(customer_id: int, data: CustomerUpdate, db: Session = Depends(get_db)):
    return customer_service.update(db, customer_id, data.model_dump())

@router.delete("/{customer_id}", status_code=204)
def delete(customer_id: int, db: Session = Depends(get_db)):
    customer_service.delete(db, customer_id)