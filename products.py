from typing import List
from fastapi import APIRouter, HTTPException
from datetime import datetime, timezone
from models import Product, ProductCreate, ProductUpdate
from database import (
    db_get_product, db_get_all_products, db_delete_product,
    db_create_product, db_update_product, db_get_next_id
)

router = APIRouter(prefix="/products", tags=["products"])

@router.get("", response_model=List[Product])
def list_products():
    return db_get_all_products()


@router.get("/{id}", response_model=Product)
def get_product_by_id(id: int):
    product = db_get_product(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.post("", response_model=Product, status_code=201)
def create_product(product: ProductCreate):
    now = datetime.now(timezone.utc).isoformat()
    new_product = Product(
        id=db_get_next_id(),
        name=product.name,
        price=product.price,
        stock=product.stock,
        updated_at=now
    )
    return db_create_product(new_product)


@router.put("/{id}", response_model=Product)
def update_product_full(id: int, product_data: ProductCreate):
    existing = db_get_product(id)
    if not existing:
        raise HTTPException(status_code=404, detail="Product not found")

    now = datetime.now(timezone.utc).isoformat()
    updated = Product(
        id=id,
        name=product_data.name,
        price=product_data.price,
        stock=product_data.stock,
        updated_at=now
    )
    return db_update_product(id, updated)


@router.patch("/{id}", response_model=Product)
def patch_product(id: int, updates: ProductUpdate):
    product = db_get_product(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if updates.name is not None:
        product.name = updates.name
    if updates.price is not None:
        product.price = updates.price
    if updates.stock is not None:
        product.stock = updates.stock

    product.updated_at = datetime.now(timezone.utc).isoformat()
    db_update_product(id, product)
    return product


@router.delete("/{id}", status_code=204)
def delete_product_by_id(id: int):
    if not db_delete_product(id):
        raise HTTPException(status_code=404, detail="Product not found")
    return None