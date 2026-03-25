from datetime import datetime
from pydantic import BaseModel, field_validator, ValidationInfo
from enum import StrEnum


class Buckets(StrEnum):
    daily = "daily"
    weekly = "weekly"
    monthly = "monthly"
    yearly = "yearly"


class GetSalesDataRequest(BaseModel):
    start_date: datetime
    end_date: datetime
    include_sales_items: bool = True
    buckets: Buckets | None = None
    product_ids: list[int] = []
    category_ids: list[int] = []

    @field_validator("end_date")
    @classmethod
    def end_date_must_be_greater_than_start_date(
        cls, v: datetime, info: ValidationInfo
    ) -> datetime:
        if "start_date" in info.data and v < info.data["start_date"]:
            raise ValueError("end_date must be greater than start_date")
        return v

    @field_validator("category_ids")
    @classmethod
    def product_ids_or_category_ids_but_not_both(
        cls, v: list[int], info: ValidationInfo
    ) -> list[int]:
        product_ids = info.data.get("product_ids")
        if v and product_ids:
            raise ValueError("product_ids or category_ids but not both")
        return v


class GetSalesDataResponse(BaseModel):
    ...
