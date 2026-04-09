from sqlalchemy.orm import Session
from fastapi import HTTPException
from Model.customer import Customer

def get_all(db: Session):
    return db.query(Customer).all()

def get_by_id(db: Session, customer_id: int):
    customer = db.query(Customer).filter(Customer.id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

def create(db: Session, data: dict):
    customer = Customer(**data)
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer

def update(db: Session, customer_id: int, data: dict):
    customer = get_by_id(db, customer_id)
    for key, value in data.items():
        if value is not None:
            setattr(customer, key, value)
    db.commit()
    db.refresh(customer)
    return customer

def delete(db: Session, customer_id: int):
    customer = get_by_id(db, customer_id)
    db.delete(customer)
    db.commit()