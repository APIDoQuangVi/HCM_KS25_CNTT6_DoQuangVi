from sqlalchemy import Column,String, Integer,Float
from database import Base

class Orders(Base) : 
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key = True, autoincrement = True, index= True)
    customer_name = Column(String(50),nullable=False)
    product_code = Column(String(20),nullable=False)
    total_amount = Column(Float, nullable= False)
    status = Column(String, nullable=False)
    
    