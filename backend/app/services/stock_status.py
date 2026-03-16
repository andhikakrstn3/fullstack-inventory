from app.schemas.inventory import StockStatus


def compute_stock_status(quantity_on_hand: int, reorder_threshold: int) -> StockStatus:
    if quantity_on_hand == 0:
        return StockStatus.out_of_stock
    if quantity_on_hand <= reorder_threshold:
        return StockStatus.low_stock
    return StockStatus.in_stock
