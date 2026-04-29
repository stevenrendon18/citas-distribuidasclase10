from sqlalchemy import create_engine, Column, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./citas.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

class Cita(Base):
    __tablename__ = "citas"

    horario = Column(String, primary_key=True, index=True)
    nombre = Column(String)

# Crear tabla
Base.metadata.create_all(bind=engine)