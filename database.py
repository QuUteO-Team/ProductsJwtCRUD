from typing import Dict, Optional
from models import Product

users: Dict[str, str] = {}
products: Dict[int, Product] = {}
next_id = 1

def db_create_user(username: str, password: str):
    users[username] = password

def db_get_user(username: str) -> Optional[str]:
    return users.get(username)

def db_create_product(product: Product) -> Product:
    global next_id
    products[product.id] = product
    next_id += 1
    return product

def db_get_product(id: int) -> Optional[Product]:
    return products.get(id)

def db_get_all_products() -> list[Product]:
    return list(products.values())

def db_update_product(id: int, product: Product) -> Optional[Product]:
    if id in products:
        products[id] = product
        return product
    return None

def db_delete_product(id: int) -> bool:
    if id in products:
        del products[id]
        return True
    return False

def db_get_next_id() -> int:
    return next_id