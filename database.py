from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = "mysql+pymysql://root:01012007@localhost:3306/ecommerce_db"

engine = create_engine(DATABASE_URL)

class Base(DeclarativeBase):
    pass

LocalSession = sessionmaker(
    autocommit= False,
    autoflush= False,
    bind= engine
)

def get_db():
    try:
        db = LocalSession()
        yield db
    finally:
        db.close()