from fastapi import FastAPI, Depends
from database import engine, Base,get_db
from sqlalchemy.orm import Session
from models import Orders
from schemas import OrderRequestDTO
from orders_service import get_all_orders,get_order_by_id,create_order,delete_order
from service import sort_orders


app = FastAPI(
    title="Orders Manager System"
)

Base.metadata.create_all(bind=engine)



@app.get("/orders")
def get_orders(db: Session = Depends(get_db)):
    return get_all_orders(db)


@app.get("/orders")
def get_orders(db: Session = Depends(get_db)):
    return get_all_orders(db)

@app.delete("/orders/{order_id}")
def remove_order(order_id: int, db: Session = Depends(get_db)):
    return delete_order(order_id, db)


@app.get("/orders/sort/{sort_by}")
def sort(sort_by: str, db: Session = Depends(get_db)):
    return sort_orders(sort_by, db)