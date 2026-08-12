from database import Base
from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship

class OrderItemModel(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key= True, autoincrement= True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer, nullable= False)
    unit_price = Column(Float, nullable= False)

    order = relationship("OrderModel", back_populates= "items")
    product = relationship("ProductModel")