from sqlalchemy import create_engine, String, Column, Integer
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config import settings

engine = create_engine(
    settings.SQLITE_URL,
    connect_args={
        "check_same_thread": False,
    }
)

Base = declarative_base()