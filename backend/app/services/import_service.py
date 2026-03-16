import csv
import io
import uuid
from datetime import datetime

from sqlalchemy.orm import Session

from app.models.inventory import InventoryItem
from app.models.transaction import InventoryTransaction, TransactionType
from app.schemas.transaction import ImportSummary, ImportError as ImportErrorSchema


REQUIRED_COLUMNS = {"sku", "warehouse", "transaction_type", "quantity", "timestamp"}


def process_csv_import(db: Session, file_content: bytes) -> ImportSummary:
    batch_id = str(uuid.uuid4())[:8]
    text = file_content.decode("utf-8")
    reader = csv.DictReader(io.StringIO(text))

    if not reader.fieldnames or not REQUIRED_COLUMNS.issubset(set(reader.fieldnames)):
        missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
        return ImportSummary(
            total_rows=0,
            accepted=0,
            rejected=0,
            errors=[ImportErrorSchema(row=0, message=f"Missing columns: {', '.join(missing)}")],
            batch_id=batch_id,
        )

    errors: list[ImportErrorSchema] = []
    accepted = 0
    rows = list(reader)
    total_rows = len(rows)

    for idx, row in enumerate(rows, start=2):  # row 1 is header
        error = _validate_row(row, idx)
        if error:
            errors.append(error)
            continue

        sku = row["sku"].strip()
        warehouse = row["warehouse"].strip()
        tx_type = row["transaction_type"].strip().lower()
        quantity = int(row["quantity"].strip())
        timestamp = datetime.fromisoformat(row["timestamp"].strip())

        item = db.query(InventoryItem).filter(
            InventoryItem.sku == sku,
        ).first()

        if not item:
            item = InventoryItem(
                sku=sku,
                name=sku,
                category="Uncategorized",
                warehouse=warehouse,
                quantity_on_hand=0,
                reorder_threshold=10,
                last_updated=datetime.utcnow(),
            )
            db.add(item)

        if tx_type == "restock":
            item.quantity_on_hand += quantity
        elif tx_type == "sale":
            if item.quantity_on_hand < quantity:
                errors.append(ImportErrorSchema(
                    row=idx,
                    message=f"Insufficient stock for SKU '{sku}': have {item.quantity_on_hand}, selling {quantity}",
                ))
                continue
            item.quantity_on_hand -= quantity
        elif tx_type == "adjustment":
            item.quantity_on_hand = quantity

        item.last_updated = datetime.utcnow()

        transaction = InventoryTransaction(
            sku=sku,
            warehouse=warehouse,
            transaction_type=TransactionType(tx_type),
            quantity=quantity,
            timestamp=timestamp,
            import_batch_id=batch_id,
        )
        db.add(transaction)
        accepted += 1

    db.commit()

    return ImportSummary(
        total_rows=total_rows,
        accepted=accepted,
        rejected=len(errors),
        errors=errors,
        batch_id=batch_id,
    )


def _validate_row(row: dict, row_num: int) -> ImportErrorSchema | None:
    sku = row.get("sku", "").strip()
    if not sku:
        return ImportErrorSchema(row=row_num, message="SKU is empty")

    tx_type = row.get("transaction_type", "").strip().lower()
    if tx_type not in ("restock", "sale", "adjustment"):
        return ImportErrorSchema(row=row_num, message=f"Invalid transaction_type: '{tx_type}'")

    quantity_str = row.get("quantity", "").strip()
    try:
        quantity = int(quantity_str)
        if quantity <= 0:
            return ImportErrorSchema(row=row_num, message=f"Quantity must be positive, got {quantity}")
    except ValueError:
        return ImportErrorSchema(row=row_num, message=f"Invalid quantity: '{quantity_str}'")

    timestamp_str = row.get("timestamp", "").strip()
    try:
        datetime.fromisoformat(timestamp_str)
    except ValueError:
        return ImportErrorSchema(row=row_num, message=f"Invalid timestamp: '{timestamp_str}'")

    return None
