from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.inventory import InventoryItem
from app.schemas.inventory import StockStatus, InventoryItemResponse, InventoryListResponse
from app.services.stock_status import compute_stock_status


def _to_response(item: InventoryItem) -> InventoryItemResponse:
    return InventoryItemResponse(
        item_id=item.item_id,
        sku=item.sku,
        name=item.name,
        category=item.category,
        warehouse=item.warehouse,
        quantity_on_hand=item.quantity_on_hand,
        reorder_threshold=item.reorder_threshold,
        last_updated=item.last_updated,
        stock_status=compute_stock_status(item.quantity_on_hand, item.reorder_threshold),
    )


def list_inventory(
    db: Session,
    search: str | None = None,
    category: str | None = None,
    warehouse: str | None = None,
    stock_status: StockStatus | None = None,
    sort_by: str = "name",
    sort_order: str = "asc",
    page: int = 1,
    page_size: int = 20,
) -> InventoryListResponse:
    query = select(InventoryItem)

    if search:
        pattern = f"%{search}%"
        query = query.where(
            InventoryItem.name.ilike(pattern) | InventoryItem.sku.ilike(pattern)
        )
    if category:
        query = query.where(InventoryItem.category == category)
    if warehouse:
        query = query.where(InventoryItem.warehouse == warehouse)

    # stock status filter — applied in-memory after fetching since it's computed
    # For better performance with large datasets, we filter at DB level
    if stock_status == StockStatus.out_of_stock:
        query = query.where(InventoryItem.quantity_on_hand == 0)
    elif stock_status == StockStatus.low_stock:
        query = query.where(
            InventoryItem.quantity_on_hand > 0,
            InventoryItem.quantity_on_hand <= InventoryItem.reorder_threshold,
        )
    elif stock_status == StockStatus.in_stock:
        query = query.where(InventoryItem.quantity_on_hand > InventoryItem.reorder_threshold)

    # Count total
    count_query = select(func.count()).select_from(query.subquery())
    total = db.execute(count_query).scalar() or 0

    # Sort
    sort_col_map = {
        "name": InventoryItem.name,
        "sku": InventoryItem.sku,
        "category": InventoryItem.category,
        "warehouse": InventoryItem.warehouse,
        "quantity_on_hand": InventoryItem.quantity_on_hand,
        "last_updated": InventoryItem.last_updated,
    }
    sort_col = sort_col_map.get(sort_by, InventoryItem.name)
    if sort_order == "desc":
        sort_col = sort_col.desc()
    query = query.order_by(sort_col)

    # Paginate
    offset = (page - 1) * page_size
    query = query.offset(offset).limit(page_size)

    items = db.execute(query).scalars().all()
    total_pages = max(1, (total + page_size - 1) // page_size)

    return InventoryListResponse(
        items=[_to_response(item) for item in items],
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages,
    )


def get_distinct_categories(db: Session) -> list[str]:
    result = db.execute(
        select(InventoryItem.category).distinct().order_by(InventoryItem.category)
    )
    return [row[0] for row in result]


def get_distinct_warehouses(db: Session) -> list[str]:
    result = db.execute(
        select(InventoryItem.warehouse).distinct().order_by(InventoryItem.warehouse)
    )
    return [row[0] for row in result]


def get_dashboard_data(db: Session) -> list[dict]:
    result = db.execute(
        select(
            InventoryItem.category,
            func.sum(InventoryItem.quantity_on_hand).label("total_quantity"),
            func.count(InventoryItem.item_id).label("item_count"),
        )
        .group_by(InventoryItem.category)
        .order_by(InventoryItem.category)
    )
    return [
        {"category": row.category, "total_quantity": row.total_quantity, "item_count": row.item_count}
        for row in result
    ]
