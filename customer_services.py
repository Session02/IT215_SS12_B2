from model import CustomerModel, CustomerUpdate, CustomerSchema
from sqlalchemy.orm import Session
from fastapi import status


def create_customer (db: Session, customer: CustomerSchema):
    new_customer = CustomerModel(
        full_name = customer.full_name,
        phone = customer.phone,
        address = customer.address
    )
    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)
    return {
        "status_code": status.HTTP_201_CREATED,
        "message": "THÊM KHÁCH HÀNG MỚI THÀNH CÔNG!",
        "data": new_customer
    }

def update_customer (db: Session, customer: CustomerUpdate, id: int):
    curr_customer = db.query(CustomerModel).filter(CustomerModel.id == id).first()
    if not curr_customer:
        return None
    curr_customer.full_name = customer.full_name
    curr_customer.phone = customer.phone
    curr_customer.address = customer.address
    db.commit()
    db.refresh(curr_customer)
    return curr_customer