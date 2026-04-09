from sqlalchemy import Transaction
from sqlalchemy.orm import Session
from fastapi import HTTPException
from Model.transaction_model import Transaction
import httpx

ACCOUNT_SERVICE_URL = "http://account-service:8000/api/accounts"

def get_account(account_id: int):
    try:
        response = httpx.get(
            f"{ACCOUNT_SERVICE_URL}/{account_id}",
            timeout=5.0
        )
    except httpx.RequestError:
        raise HTTPException(status_code=503, detail="Account service unavailable")

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="Account not found")

    return response.json()

def credit(db: Session, account_id: int, amount: int, note: str = None):
    if amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than 0")

    account = get_account(account_id)

    new_balance = account["balance"] + amount

    txn = Transaction(
        account_id    = account_id,
        type          = "credit",
        amount        = amount,
        balance_after = new_balance,
        note          = note
    )

    db.add(txn)
    db.commit()
    db.refresh(txn)
    update_account_balance(account_id, new_balance)
    return txn


def debit(db: Session, account_id: int, amount: int, note: str = None):
    if amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than 0")

    # 🔥 Call Account Service
    account = get_account(account_id)

    if account["balance"] < amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    new_balance = account["balance"] - amount

    txn = Transaction(
        account_id = account_id,
        type = "debit",
        amount = amount,
        balance_after = new_balance,
        note          = note
    )

    db.add(txn)
    db.commit()
    db.refresh(txn)
    update_account_balance(account_id, new_balance)
    return txn

def get_all(db: Session):
    return db.query(Transaction).all()


def get_by_account(db: Session, account_id: int):
    txns = db.query(Transaction).filter(
        Transaction.account_id == account_id
    ).order_by(Transaction.created_at.desc()).all()

    if not txns:
        raise HTTPException(status_code=404, detail="No transactions found for this account")

    return txns


def update_account_balance(account_id: int, new_balance: float):
    try:
        response = httpx.put(
            f"{ACCOUNT_SERVICE_URL}/{account_id}/balance",
            params={"balance": new_balance},
            timeout=5.0
        )
    except httpx.RequestError:
        raise HTTPException(status_code=503, detail="Account service unavailable")

    if response.status_code != 200:
        raise HTTPException(status_code=500, detail="Failed to update account balance")