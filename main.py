from fastapi import FastAPI, Depends, status, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import Base, engine, get_db
from model import CustomerModel, CustomerUpdate, CustomerSchema
from customer_services import create_customer, update_customer

app = FastAPI()
Base.metadata.create_all(bind= engine)

@app.get("/test_connection")
def test_connection(db: Session= Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return {
            "message": "KẾT NỐI THÀNH CÔNG."
        }
    except Exception:
        raise HTTPException (
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="KHÔNG THỂ KẾT NỐI !"
        )
    
@app.post("/customers")
def add_customer(customer: CustomerSchema, db: Session= Depends(get_db)):
    result = create_customer(db, customer)
    return result

@app.put("/customers/{id}")
def customer_update(id: int, customer: CustomerUpdate, db: Session= Depends(get_db)):
    result = update_customer(db, customer, id)
    if not result:
        raise HTTPException (
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "ID KHÔNG TỒN TẠI!"
        )
    return {
        "status_code": status.HTTP_200_OK,
        "message": "CẬP NHẬT THÀNH CÔNG.",
        "data": result
    }