from sqlalchemy.orm import Session
from typing import List, Optional
from app.db import models
from app.models import schemas


class ProductService:
    @staticmethod
    def get_products(
        db: Session, skip: int = 0, limit: int = 100
    ) -> List[models.Product]:
        return db.query(models.Product).offset(skip).limit(limit).all()

    @staticmethod
    def get_product(db: Session, product_id: int) -> Optional[models.Product]:
        return db.query(models.Product).filter(models.Product.id == product_id).first()

    @staticmethod
    def create_product(db: Session, product: schemas.ProductCreate) -> models.Product:
        db_product = models.Product(
            name=product.name,
            price=product.price,
            description=product.description,
            marketplace=product.marketplace,
        )
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def update_product(
        db: Session, product_id: int, product_update: schemas.ProductCreate
    ) -> Optional[models.Product]:
        db_product = (
            db.query(models.Product).filter(models.Product.id == product_id).first()
        )
        if db_product:
            for field, value in product_update.dict().items():
                setattr(db_product, field, value)
            db.commit()
            db.refresh(db_product)
        return db_product

    @staticmethod
    def delete_product(db: Session, product_id: int) -> bool:
        db_product = (
            db.query(models.Product).filter(models.Product.id == product_id).first()
        )
        if db_product:
            db.delete(db_product)
            db.commit()
            return True
        return False
