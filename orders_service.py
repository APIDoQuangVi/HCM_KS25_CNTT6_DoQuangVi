from sqlalchemy.orm import Session
from fastapi import HTTPException
from models import Orders
from sqlalchemy import asc, desc


# Hiển thị tất cả đơn hàng
def get_all_orders(db: Session):
    return db.query(Orders).all()


# Tìm theo ID
def get_order_by_id(order_id: int, db: Session):
    order = db.query(Orders).filter(
        Orders.id == order_id
    ).first()

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order


# Thêm đơn hàng
def create_order(data, db: Session):
    new_order = Orders(
        customer_name=data.customer_name,
        product_code=data.product_code,
        total_amount=data.total_amount,
        status=data.status
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return new_order


# Xóa đơn hàng
def delete_order(order_id: int, db: Session):
    order = db.query(Orders).filter(
        Orders.id == order_id
    ).first()

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    db.delete(order)
    db.commit()

    return {"message": "Delete successfully"}

def sort_orders(sort_by: str, db: Session):
    if sort_by.lower() == "asc":
        return db.query(Orders).order_by(
            asc(Orders.total_amount)
        ).all()

    elif sort_by.lower() == "desc":
        return db.query(Orders).order_by(
            desc(Orders.total_amount)
        ).all()

    else:
        raise HTTPException(
            status_code=400,
            detail=""
        )