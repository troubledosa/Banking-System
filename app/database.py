import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase


DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://banking_user:banking_password@localhost:5432/banking"
)

engine = create_engine(DATABASE_URL)

Sessionlocal = sessionmaker(
    bind=engine
)


class Base(DeclarativeBase):
    pass