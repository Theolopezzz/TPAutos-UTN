from sqlmodel import create_engine, Session
from fastapi import Depends
from contextlib import contextmanager
from dotenv import load_dotenv
import os


load_dotenv()


DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://usuario:password@localhost:5432/autos_db")


engine = create_engine(DATABASE_URL, echo=True)  

def get_session():
    """Dependency para FastAPI que devuelve una sesión"""
    with Session(engine) as session:
        yield session

def create_tables():
    """Crear tablas en la base de datos"""
    from models import Auto, Venta
    from sqlmodel import SQLModel

    SQLModel.metadata.create_all(engine)