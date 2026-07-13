from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

DATABASE_URL = "mysql+pymysql://root:12032007@localhost:3306/order_db"

engine = create_engine(DATABASE_URL) 

Base = declarative_base()

LocalSession = sessionmaker(
    autocommit = False,
    autoflush = False,
    bind = engine
)

def get_db() :
    try:
        db = LocalSession()
        yield db
    finally:
        db.close()
