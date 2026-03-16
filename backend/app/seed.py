"""Seed script to populate inventory with sample data."""
import random
from datetime import datetime

from sqlalchemy.orm import Session

from app.database import SessionLocal, engine
from app.database import Base
from app.models.inventory import InventoryItem

CATEGORIES = ["Electronics", "Furniture", "Clothing", "Food & Beverage", "Office Supplies"]
WAREHOUSES = ["Warehouse A", "Warehouse B", "Warehouse C"]

PRODUCTS = {
    "Electronics": [
        "Wireless Mouse", "Mechanical Keyboard", "USB-C Hub", "Webcam HD",
        "Bluetooth Speaker", "Power Bank 10000mAh", "HDMI Cable 2m",
        "Laptop Stand", "Monitor Arm", "Wireless Charger",
    ],
    "Furniture": [
        "Office Chair", "Standing Desk", "Bookshelf", "Filing Cabinet",
        "Meeting Table", "Desk Lamp", "Whiteboard 120x90",
        "Ergonomic Footrest", "Storage Locker", "Reception Desk",
    ],
    "Clothing": [
        "Safety Vest", "Work Boots", "Lab Coat", "Polo Shirt Company",
        "Winter Jacket", "Safety Helmet", "Gloves Pair",
        "Apron Industrial", "Rain Coat", "Dust Mask Pack",
    ],
    "Food & Beverage": [
        "Coffee Beans 1kg", "Green Tea Box", "Mineral Water Case",
        "Sugar 2kg", "Creamer Pack", "Instant Noodle Box",
        "Biscuit Tin", "Energy Drink Case", "Milk UHT Case", "Snack Mix Box",
    ],
    "Office Supplies": [
        "A4 Paper Ream", "Ballpoint Pen Box", "Stapler Heavy Duty",
        "Binder Clip Set", "Sticky Notes Pack", "Whiteboard Marker Set",
        "Envelope A4 Pack", "Scissors", "Tape Dispenser", "Calculator",
    ],
}


def seed_data():
    Base.metadata.create_all(bind=engine)
    db: Session = SessionLocal()

    existing = db.query(InventoryItem).count()
    if existing > 0:
        print(f"Database already has {existing} items, skipping seed.")
        db.close()
        return

    items = []
    sku_counter = 1

    for category, products in PRODUCTS.items():
        for product_name in products:
            warehouse = random.choice(WAREHOUSES)
            threshold = random.choice([5, 10, 15, 20])

            # Mix of stock levels
            rand = random.random()
            if rand < 0.15:
                qty = 0  # out of stock
            elif rand < 0.35:
                qty = random.randint(1, threshold)  # low stock
            else:
                qty = random.randint(threshold + 1, threshold + 100)  # in stock

            item = InventoryItem(
                sku=f"SKU-{sku_counter:04d}",
                name=product_name,
                category=category,
                warehouse=warehouse,
                quantity_on_hand=qty,
                reorder_threshold=threshold,
                last_updated=datetime.utcnow(),
            )
            items.append(item)
            sku_counter += 1

    db.add_all(items)
    db.commit()
    print(f"Seeded {len(items)} inventory items.")
    db.close()


if __name__ == "__main__":
    seed_data()
