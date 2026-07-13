from pydantic import BaseModel


class OrderRequestDTO(BaseModel):
    customer_name: str
    product_code: str
    total_amount: float
    status: str