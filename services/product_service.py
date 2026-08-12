from sqlalchemy.orm import Session, joinedload
from models.category import CategoryModel
from models.product import ProductModel

def get_products(
    db: Session,
    category_id: int = None,
    search: str = None,
    page: int = 1,
    limit: int = 10,
):
    query = db.query(ProductModel).options(joinedload(ProductModel.category))
    if category_id is not None:
        query = query.filter(ProductModel.category_id == category_id)
    if search:
        query = query.filter(ProductModel.name.ilike(f"%{search}%"))
    total = query.count()
    products = query.offset((page - 1) * limit).limit(limit).all()
    return products, total


def create_product(db: Session, product_data):
    existing = (
        db.query(ProductModel)
        .filter(ProductModel.product_code == product_data.product_code)
        .first()
    )
    if existing:
        return None, "DUPLICATE_CODE"

    category = (
        db.query(CategoryModel)
        .filter(CategoryModel.id == product_data.category_id)
        .first()
    )
    if not category:
        return None, "CATEGORY_NOT_FOUND"

    product = ProductModel(**product_data.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product, None


def update_product(db: Session, product_id, product_data):
    product = db.query(ProductModel).filter(ProductModel.id == product_id).first()
    if not product:
        return None, "PRODUCT_NOT_FOUND"

    update_data = product_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)
    return product, None

def delete_category(category_id : int, db : Session):
    category_check = db.query(CategoryModel).filter(CategoryModel.id == category_id).first()

    if not category_check:
        return None, "CATEGORY_NOT_FOUND"

    if category_check.products and len(category_check.products) > 0:
        return None, "CAN_NOT_DELETE"

    db.delete(category_check)
    db.commit()

    return category_id, None