from pydantic import BaseModel, ConfigDict, Field
from decimal import Decimal


class SaleItemBase(BaseModel):
    sale_id: int
    product_id: int
    quantity: int
    price_per_unit: Decimal = Field(..., decimal_places=2)


class SaleItemCreate(SaleItemBase):
    ...


class SaleItemUpdate(SaleItemBase):
    ...


class SaleItemInDB(SaleItemBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


class SaleItem(SaleItemInDB):
    ...
