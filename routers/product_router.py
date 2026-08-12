from fastapi import APIRouter, Depends, Response, status
from fastapi.encoders import jsonable_encoder
from schemas import product
from services import product_service
from sqlalchemy.orm import Session
from database import get_db
from typing import List


router = APIRouter(prefix="/products", tags=["Products"])


@router.get("", status_code= 200)
def get_products(
    db: Session = Depends(get_db),
    category_id: int = None,
    search: str = None,
    page: int = 1,
    limit: int = 10,
):
    db_products, total = product_service.get_products(db, category_id, search, page, limit)
    data = {
        "item" : jsonable_encoder(db_products),
        "total" : total,
        "page" : page,
        "limit" : limit
    }

    return product.ProductResponse(
        statusCode= 200, 
        error= None,
        message= "Lấy danh sách sản phẩm thành công",
        data= data
    )

@router.post("", status_code=201)
def create_product_endpoint(product_in: product.ProductCreate, response: Response, db: Session = Depends(get_db)):
    result, error = product_service.create_product(db, product_in)
    if error == "DUPLICATE_CODE":
        response.status_code = status.HTTP_400_BAD_REQUEST
        return product.ProductResponse(
            statusCode=400,
            error="Product code already exists",
            message="Mã sản phẩm đã tồn tại",
            data=None
        )
    if error == "CATEGORY_NOT_FOUND":
        response.status_code = status.HTTP_404_NOT_FOUND
        return product.ProductResponse(
            statusCode=404,
            error="Category not found",
            message="Không tìm thấy danh mục",
            data=None
        )

    response.status_code = status.HTTP_201_CREATED
    return product.ProductResponse(
        statusCode=201,
        error=None,
        message="Thêm sản phẩm thành công",
        data=jsonable_encoder(result)
    )

@router.put("/{id}")
def update_product_endpoint(
    id: int,
    product_in: product.ProductUpdate,
    response: Response,
    db: Session = Depends(get_db)
):
    result, error = product_service.update_product(db, id, product_in)
    if error == "PRODUCT_NOT_FOUND":
        response.status_code = status.HTTP_404_NOT_FOUND
        return product.ProductResponse(
            statusCode=404,
            error="Product not found",
            message="Không tìm thấy sản phẩm",
            data=None
        )
    
    response.status_code = status.HTTP_200_OK
    return product.ProductResponse(
        statusCode=200,
        error=None,
        message="Cập nhật sản phẩm thành công",
        data=jsonable_encoder(result)
    )

@router.delete("/categories/{id}")
def delete_category(id : int, response: Response, db : Session = Depends(get_db)):
    db_category, error = product_service.delete_category(id, db)

    if error == "CATEGORY_NOT_FOUND":
        response.status_code = status.HTTP_404_NOT_FOUND
        return product.ProductResponse(
            statusCode= 400,
            error= "NOT FOUND",
            message= f"Không tìm thấy danh mục với ID: {id}",
            data= None
        )

    if error == "CAN_NOT_DELETE":
        response.status_code = status.HTTP_400_BAD_REQUEST
        return product.ProductResponse(
            statusCode= 400,
            error= "Bad Request",
            message= "Không thể xóa danh mục này vì vẫn còn sản phẩm thuộc danh mục!",
            data= None
        )

    response.status_code = status.HTTP_200_OK
    return product.ProductResponse(
        statusCode= 200,
        error= None,
        message= "Xóa danh mục thành công!",
        data= {
            "id" : db_category
        }
    )