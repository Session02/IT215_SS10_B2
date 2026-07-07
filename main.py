from fastapi import FastAPI, Depends, HTTPException, status
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from model import ProductModel, ProductCreate
from pro_services import create_pro, get_by_id


app = FastAPI()
Base.metadata.create_all(bind= engine)

@app.get("/test_connecttion")
def test_connection(db: Session=Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return {
            "message": "KẾT NỐI THÀNH CÔNG"
        }
    except Exception as e:
        raise HTTPException (
            status_code= status.HTTP_502_BAD_GATEWAY,
            detail= "KHÔNG THỂ KẾT NỐI!"
        )
    
@app.post("/products", status_code= status.HTTP_201_CREATED)
def add_pro(product: ProductCreate, db: Session = Depends(get_db)):
    result = create_pro (db, product)
    return result

@app.get("/products/{id_find}")
def get_order_by_id(id_find: int, db: Session = Depends(get_db)):
    result = get_by_id(db, id_find)
    return result