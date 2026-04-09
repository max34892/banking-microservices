from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from Service import transaction_service
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/api/transactions", tags=["Transactions"])


class TransactionIn(BaseModel):
    account_id: int
    amount: float
    note: Optional[str] = None


@router.post("/credit")
def credit(data: TransactionIn, db: Session = Depends(get_db)):
    return transaction_service.credit(
        db,
        data.account_id,
        data.amount,
        data.note
    )

@router.get("/all_transactions")
def get_all_transactions(db: Session = Depends(get_db)):
    return transaction_service.get_all(db)

@router.post("/debit")
def debit(data: TransactionIn, db: Session = Depends(get_db)):
    return transaction_service.debit(
        db,
        data.account_id,
        data.amount,
        data.note
    )