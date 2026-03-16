from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.inventory import StockStatus, InventoryListResponse
from app.services.inventory import list_inventory, get_distinct_categories, get_distinct_warehouses

router = APIRouter()


@router.get("", response_model=InventoryListResponse)
def get_inventory(
    search: str | None = Query(None),
    category: str | None = Query(None),
    warehouse: str | None = Query(None),
    stock_status: StockStatus | None = Query(None),
    sort_by: str = Query("name"),
    sort_order: str = Query("asc"),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    return list_inventory(
        db,
        search=search,
        category=category,
        warehouse=warehouse,
        stock_status=stock_status,
        sort_by=sort_by,
        sort_order=sort_order,
        page=page,
        page_size=page_size,
    )


@router.get("/categories", response_model=list[str])
def get_categories(db: Session = Depends(get_db)):
    return get_distinct_categories(db)


@router.get("/warehouses", response_model=list[str])
def get_warehouses(db: Session = Depends(get_db)):
    return get_distinct_warehouses(db)
