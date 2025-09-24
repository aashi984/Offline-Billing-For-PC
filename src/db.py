# src/db.py
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Path to the database file
DB_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'billing.db')

# Make sure the folder exists
os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)

DB_URI = f"sqlite:///{DB_FILE}"

# allow multiple threads in GUI
engine = create_engine(DB_URI, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()
