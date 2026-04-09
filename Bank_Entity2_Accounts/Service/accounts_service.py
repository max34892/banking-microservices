from sqlalchemy.orm import Session
from fastapi import HTTPException
from Model.accounts_model import Accounts
import httpx
from fastapi import HTTPException


CUSTOMER_SERVICE_URL = "http://customer-service:8000/api/customers"

def get_account_with_customer(db, account_id: int):
    account = get_by_id(db, account_id)

    try:
        response = httpx.get(
            f"{CUSTOMER_SERVICE_URL}/{account.customer_id}",
            timeout=5.0
        )
    except httpx.RequestError:
        raise HTTPException(status_code=503, detail="Customer service unavailable")

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="Customer not found")

    customer_data = response.json()

    return {
        "account": account,
        "customer": customer_data
    }


def get_all(db: Session):
    return db.query(Accounts).all()


def get_by_id(db: Session, account_id: int):
    account = db.query(Accounts).filter(Accounts.id == account_id).one_or_none()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")
    return account


def create(db: Session, data: dict):
    account = Accounts(**data)
    db.add(account)
    db.commit()
    db.refresh(account)
    return account


def update(db: Session, account_id: int, data: dict):
    account = get_by_id(db, account_id)
    for key, value in data.items():
        if value is not None:
            setattr(account, key, value)
    db.commit()
    db.refresh(account)
    return account


def delete(db: Session, account_id: int):
    account = get_by_id(db, account_id)
    db.delete(account)
    db.commit()