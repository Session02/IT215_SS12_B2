from database import Base
from sqlalchemy import Column, Integer, String
from pydantic import BaseModel

class CustomerModel(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True, autoincrement= True)
    full_name = Column(String(255), nullable=False)
    phone = Column(String(20), nullable=False)
    address = Column(String(255), nullable=False)

class CustomerSchema(BaseModel):
    full_name: str
    phone: str
    address: str

class CustomerUpdate(BaseModel):
    full_name: str
    phone: str
    address: str
