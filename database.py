from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from config import DATABASE_URL

engine = create_engine(
    DATABASE_URL,
    echo=True,           # Set False in production
    pool_size=10,
    max_overflow=20
)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()