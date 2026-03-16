from app.services.import_service import _validate_row


def test_valid_row():
    row = {"sku": "SKU-0001", "warehouse": "WH-A", "transaction_type": "restock", "quantity": "10", "timestamp": "2024-01-15T10:00:00"}
    assert _validate_row(row, 2) is None


def test_empty_sku():
    row = {"sku": "", "warehouse": "WH-A", "transaction_type": "restock", "quantity": "10", "timestamp": "2024-01-15T10:00:00"}
    err = _validate_row(row, 2)
    assert err is not None
    assert "SKU is empty" in err.message


def test_invalid_transaction_type():
    row = {"sku": "SKU-0001", "warehouse": "WH-A", "transaction_type": "invalid", "quantity": "10", "timestamp": "2024-01-15T10:00:00"}
    err = _validate_row(row, 2)
    assert err is not None
    assert "Invalid transaction_type" in err.message


def test_negative_quantity():
    row = {"sku": "SKU-0001", "warehouse": "WH-A", "transaction_type": "restock", "quantity": "-5", "timestamp": "2024-01-15T10:00:00"}
    err = _validate_row(row, 2)
    assert err is not None
    assert "positive" in err.message


def test_non_numeric_quantity():
    row = {"sku": "SKU-0001", "warehouse": "WH-A", "transaction_type": "restock", "quantity": "abc", "timestamp": "2024-01-15T10:00:00"}
    err = _validate_row(row, 2)
    assert err is not None
    assert "Invalid quantity" in err.message


def test_invalid_timestamp():
    row = {"sku": "SKU-0001", "warehouse": "WH-A", "transaction_type": "restock", "quantity": "10", "timestamp": "not-a-date"}
    err = _validate_row(row, 2)
    assert err is not None
    assert "Invalid timestamp" in err.message


def test_zero_quantity():
    row = {"sku": "SKU-0001", "warehouse": "WH-A", "transaction_type": "restock", "quantity": "0", "timestamp": "2024-01-15T10:00:00"}
    err = _validate_row(row, 2)
    assert err is not None
    assert "positive" in err.message
