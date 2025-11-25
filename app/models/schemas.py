from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


# Product schemas
class ProductBase(BaseModel):
    name: str
    price: float
    description: Optional[str] = None
    marketplace: str


class ProductCreate(ProductBase):
    pass


class Product(ProductBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Analytics schemas
class AnalyticsRequest(BaseModel):
    product_ids: List[int]
    date_range: Optional[str] = "7d"


class SalesAnalytics(BaseModel):
    product_id: int
    total_sales: float
    units_sold: int
    period: str
