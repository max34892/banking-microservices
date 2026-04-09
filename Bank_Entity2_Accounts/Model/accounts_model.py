from sqlalchemy import Column, Integer, String, DateTime, func, VARCHAR, BIGINT
from database import Base

class Accounts(Base):
    __tablename__ = "accounts"

    id         = Column(Integer, primary_key=True, index=True, autoincrement=True)
    customer_id  = Column(Integer,  nullable=False)
    account_number = Column(VARCHAR,  unique=True, nullable=False)
    account_type      = Column(VARCHAR, nullable=False)
    balance    = Column(BIGINT,  nullable=True)
    opened_at = Column(DateTime, server_default=func.now())