from datetime import datetime
from enum import Enum

from pydantic import BaseModel


class StockStatus(str, Enum):
    in_stock = "In Stock"
    low_stock = "Low Stock"
    out_of_stock = "Out of Stock"


class InventoryItemResponse(BaseModel):
    item_id: int
    sku: str
    name: str
    category: str
    warehouse: str
    quantity_on_hand: int
    reorder_threshold: int
    last_updated: datetime
    stock_status: StockStatus

    model_config = {"from_attributes": True}


class InventoryListResponse(BaseModel):
    items: list[InventoryItemResponse]
    total: int
    page: int
    page_size: int
    total_pages: int
