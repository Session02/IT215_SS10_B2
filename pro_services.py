from model import ProductCreate, ProductModel
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

def create_pro(db: Session, product: ProductCreate):
    existing_sku = db.query(ProductModel).filter(ProductModel.sku == product.sku).first()
    if existing_sku:
        raise HTTPException (
            status_code= status.HTTP_400_BAD_REQUEST,
            detail= "SKU ĐÃ TỒN TẠI!"
        )

    try:
        new_product = ProductModel(
            sku= product.sku,
            name= product.name,
            price= product.price
        )
        db.add(new_product)
        db.commit()
        db.refresh(new_product)
        return {
            "status_code": status.HTTP_201_CREATED,
            "message": "THÊM THÀNH CÔNG!"
        }
    except Exception as e:
        db.rollback()
        raise HTTPException (
            status_code= status.HTTP_400_BAD_REQUEST,
            detail= {
                "message": "KHÔNG THỂ THÊM SẢN PHẨM MỚI!"
            }
        )
    
def get_by_id (db: Session, id_find: int):
    curr_order = db.query(ProductModel).filter(ProductModel.id == id_find).first()
    if not curr_order:
        raise HTTPException (
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "KHÔNG TÌM THẤY!"
        )
    result_data = curr_order.__dict__.copy()
    result_data.pop('_sa_instance_state', None)
    return {
        "status_code":status.HTTP_200_OK,
        "message": "TÌM THẤY",
        "data": result_data
    }