from pydantic import BaseModel, Field
from typing import Optional, Any, List

class OrderItemCreate(BaseModel):
    product_id : int = Field(...)
    quantity : int = Field(gt= 0)

class OrderCreate(BaseModel):
    order_code: str = Field(..., min_length=1, max_length=20)
    customer_name : str = Field(...)
    items : List[OrderItemCreate] = Field(...)

class OrderResponse(BaseModel):
    statusCode : int
    error : Optional[Any] = None
    message : str
    data : Optional[Any] = None