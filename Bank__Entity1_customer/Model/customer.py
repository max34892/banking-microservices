from sqlalchemy import Column, Integer, String, DateTime, func
from database import Base

class Customer(Base):
    __tablename__ = "customers"

    id         = Column(Integer, primary_key=True, autoincrement=True)
    full_name  = Column(String,  nullable=False)
    phone      = Column(String,  unique=True, nullable=False)
    email      = Column(String,  unique=True, nullable=False)
    address    = Column(String)
    created_at = Column(DateTime, server_default=func.now())