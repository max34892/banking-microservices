from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from Service.accounts_service import get_by_id
from database import get_db
from Service import accounts_service
from pydantic import BaseModel


router = APIRouter(prefix="/api/accounts", tags=["Accounts"])


class AccountIn(BaseModel):
    account_number: int
    account_type: str
    balance: float
    customer_id: int


# --- Routes ---
@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return accounts_service.get_all(db)


@router.post("/", status_code=201)
def create(data: AccountIn, db: Session = Depends(get_db)):
    return accounts_service.create(db, data.model_dump())


@router.get("/{account_id}")
def get_account(account_id: int, db: Session = Depends(get_db)):
    return accounts_service.get_by_id(db, account_id)

@router.get("/{account_id}/details")
def get_account_details(account_id: int, db: Session = Depends(get_db)):
    return accounts_service.get_account_with_customer(db, account_id)

@router.put("/{account_id}/balance")
def update_balance(account_id: int, balance: float, db: Session = Depends(get_db)):
    account = get_by_id(db, account_id)
    account.balance = balance
    db.commit()
    db.refresh(account)
    return account