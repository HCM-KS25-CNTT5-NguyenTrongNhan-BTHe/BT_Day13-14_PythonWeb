from fastapi import APIRouter, Depends, Response, status
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session
from database import get_db
from schemas import order
from schemas.order import OrderCreate
from services.order_service import create_order, get_order_detail

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.post("/", status_code=201)
def create_order_endpoint(order_in: OrderCreate, response: Response, db: Session = Depends(get_db)):
    result, error = create_order(db, order_in)
    if error:
        response.status_code = status.HTTP_400_BAD_REQUEST
        return order.OrderResponse(
            statusCode=400,
            error=error,
            message="Tạo đơn hàng thất bại",
            data=None
        )
    data = jsonable_encoder(result)
    data["items"] = [
        {
            "id": item.id,
            "product_id": item.product_id,
            "product_name": item.product.name,
            "quantity": item.quantity,
            "unit_price": item.unit_price
        }
        for item in result.items
    ]
    response.status_code = status.HTTP_201_CREATED
    return order.OrderResponse(
        statusCode=201,
        error=None,
        message="Tạo đơn hàng thành công",
        data=data
    )

@router.get("/{id}")
def get_order_endpoint(id: int, response: Response,db: Session = Depends(get_db)):
    db_order = get_order_detail(db, id)
    if not db_order:
        response.status_code = status.HTTP_404_NOT_FOUND
        return order.OrderResponse(
            statusCode=404,
            error="Order not found",
            message="Không tìm thấy đơn hàng",
            data=None
        )

    data = {
        "id": db_order.id,
        "order_code": db_order.order_code,
        "customer_name": db_order.customer_name,
        "total_amount": db_order.total_amount,
        "status": db_order.status,
        "created_at": db_order.created_at,
        "items": [
            {
                "id": item.id,
                "product_id": item.product_id,
                "product_name": item.product.name,
                "quantity": item.quantity,
                "unit_price": item.unit_price
            }
            for item in db_order.items
        ]
    }

    response.status_code = status.HTTP_200_OK
    return order.OrderResponse(
        statusCode= 200,
        error= None,
        message= "Lấy chi tiết đơn hàng thành công",
        data= data
    )