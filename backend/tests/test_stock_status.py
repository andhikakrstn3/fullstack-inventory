from app.services.stock_status import compute_stock_status
from app.schemas.inventory import StockStatus


def test_out_of_stock():
    assert compute_stock_status(0, 10) == StockStatus.out_of_stock


def test_low_stock_at_threshold():
    assert compute_stock_status(10, 10) == StockStatus.low_stock


def test_low_stock_below_threshold():
    assert compute_stock_status(3, 10) == StockStatus.low_stock


def test_in_stock():
    assert compute_stock_status(50, 10) == StockStatus.in_stock


def test_in_stock_just_above_threshold():
    assert compute_stock_status(11, 10) == StockStatus.in_stock


def test_out_of_stock_zero_threshold():
    assert compute_stock_status(0, 0) == StockStatus.out_of_stock
