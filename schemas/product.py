from pydantic import BaseModel, Field
from typing import Optional, Any

class ProductCreate(BaseModel):
    product_code : str = Field(..., min_length= 4, max_length= 10)
    name : str = Field(..., min_length= 2, max_length= 100)
    price : float = Field(..., gt= 0)
    stock_quantity : int = Field(..., ge= 0)
    category_id : int = Field(...)

class ProductUpdate(BaseModel):
    price : Optional[float] = None
    stock_quantity : Optional[int] = None

class ProductResponse(BaseModel):
    statusCode : int
    error : Optional[Any] = None
    message : str
    data : Optional[Any] = None