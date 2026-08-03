from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.pool import NullPool
import os


DATABASE_URL = "postgresql://postgres.ckuvxeauuizitqaqcami:Sumitraut6868@aws-1-ap-northeast-2.pooler.supabase.com:5432/postgres"

engine = create_engine(
    DATABASE_URL,
    poolclass=NullPool
)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


Base = declarative_base()


# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()