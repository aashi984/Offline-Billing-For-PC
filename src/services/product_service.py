# src/services/product_service.py
from ..models import Product

def create_product(session, data):
    product = Product(
        sku=data["sku"],
        name=data["name"],
        price=data["price"],
        stock=data["stock"]
    )
    session.add(product)
    session.commit()

def get_all_products(session):
    return session.query(Product).all()
