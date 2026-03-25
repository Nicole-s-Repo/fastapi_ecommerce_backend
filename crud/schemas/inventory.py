from pydantic import BaseModel, ConfigDict

from common.types import TzDateTime


class InventoryBase(BaseModel):
    quantity: int


class InventoryCreate(InventoryBase):
    product_id: int


class InventoryUpdate(InventoryBase):
    ...


class InventoryInDBBase(InventoryCreate):
    id: int
    created_at: TzDateTime
    updated_at: TzDateTime

    model_config = ConfigDict(from_attributes=True)


class Inventory(InventoryInDBBase):
    ...
