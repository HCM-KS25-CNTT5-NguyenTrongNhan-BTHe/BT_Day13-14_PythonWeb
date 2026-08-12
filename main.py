from fastapi import FastAPI
from database import Base, engine
from routers import order_router, product_router
from models.category import CategoryModel
from models.order import OrderModel
from models.order_item import OrderItemModel
from models.product import ProductModel

app = FastAPI()

Base.metadata.create_all(bind= engine)

app.include_router(product_router.router)
app.include_router(order_router.router)

@app.get("/")
def root():
    return {
        "message": "API is running"
    }