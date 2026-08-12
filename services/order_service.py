from datetime import datetime
from sqlalchemy.orm import Session, joinedload
from models.order import OrderModel
from models.order_item import OrderItemModel
from models.product import ProductModel

def create_order(db: Session, order_data):
    requested = {}
    for item in order_data.items:
        requested[item.product_id] = requested.get(item.product_id, 0) + item.quantity

    try:
        product_ids = list(requested.keys())
        products = db.query(ProductModel).filter(
            ProductModel.id.in_(product_ids)
        ).with_for_update().all()

        product_map = {product.id: product for product in products}

        if len(product_map) != len(product_ids):
            missing_ids = [product_id for product_id in product_ids if product_id not in product_map]
            db.rollback()
            return None, f"Không tìm thấy sản phẩm có ID: {missing_ids}"

        total_amount = 0.0
        for product_id, quantity in requested.items():
            product = product_map[product_id]
            if product.stock_quantity < quantity:
                db.rollback()
                return None, f"Out of Stock: {product.name}, tồn kho còn {product.stock_quantity}, cần {quantity}"
            total_amount += product.price * quantity

        order_code = order_data.order_code.strip()
        existing_order = db.query(OrderModel).filter(OrderModel.order_code == order_code).first()
        if existing_order:
            db.rollback()
            return None, f"Mã đơn hàng '{order_code}' đã tồn tại"

        order = OrderModel(
            order_code=order_code,
            customer_name=order_data.customer_name,
            total_amount=total_amount,
            status="COMPLETED",
            created_at=datetime.now()
        )
        db.add(order)
        db.flush()

        for product_id, quantity in requested.items():
            product = product_map[product_id]
            item = OrderItemModel(
                order_id=order.id,
                product_id=product.id,
                quantity=quantity,
                unit_price=product.price
            )
            product.stock_quantity -= quantity
            db.add(item)

        db.commit()
        db.refresh(order)
        return order, None
    except Exception:
        db.rollback()
        raise

def get_order_detail(db: Session, order_id):
    return db.query(OrderModel).options(
        joinedload(OrderModel.items).joinedload(OrderItemModel.product)
    ).filter(OrderModel.id == order_id).first()