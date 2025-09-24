# src/models.py
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, create_engine
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from datetime import datetime

# Base class for ORM models
Base = declarative_base()

# -----------------------
# Product Table
# -----------------------
class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    stock_qty = Column(Integer, default=0)


# -----------------------
# Invoice Table
# -----------------------
class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime, default=datetime.now)
    total_amount = Column(Float, nullable=False)

    # One invoice can have many invoice items
    items = relationship("InvoiceItem", back_populates="invoice", cascade="all, delete-orphan")


# -----------------------
# Invoice Item Table
# -----------------------
class InvoiceItem(Base):
    __tablename__ = "invoice_items"

    id = Column(Integer, primary_key=True, index=True)
    invoice_id = Column(Integer, ForeignKey("invoices.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)  # Price for this line item

    invoice = relationship("Invoice", back_populates="items")
    product = relationship("Product")


# -----------------------
# Settings Table
# -----------------------
class Settings(Base):
    __tablename__ = "settings"

    id = Column(Integer, primary_key=True, index=True)
    store_name = Column(String)
    gst_percent = Column(Float, default=0.0)
    address = Column(String)


# -----------------------
# Database Setup
# -----------------------
DATABASE_URL = "sqlite:///billing.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Needed for SQLite in multithread apps
)

# Create all tables if they don't exist
Base.metadata.create_all(engine)

# Session maker for database transactions
SessionLocal = sessionmaker(bind=engine)
