import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from app.database import Base, get_db
from app.main import app
from app.models.inventory import InventoryItem
from datetime import datetime

SQLALCHEMY_TEST_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_TEST_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db():
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def client(db):
    def override_get_db():
        try:
            yield db
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def seed_items(db):
    items = [
        InventoryItem(sku="SKU-0001", name="Widget A", category="Electronics", warehouse="Warehouse A", quantity_on_hand=50, reorder_threshold=10, last_updated=datetime.utcnow()),
        InventoryItem(sku="SKU-0002", name="Widget B", category="Electronics", warehouse="Warehouse B", quantity_on_hand=5, reorder_threshold=10, last_updated=datetime.utcnow()),
        InventoryItem(sku="SKU-0003", name="Gadget C", category="Furniture", warehouse="Warehouse A", quantity_on_hand=0, reorder_threshold=10, last_updated=datetime.utcnow()),
        InventoryItem(sku="SKU-0004", name="Tool D", category="Clothing", warehouse="Warehouse C", quantity_on_hand=20, reorder_threshold=15, last_updated=datetime.utcnow()),
        InventoryItem(sku="SKU-0005", name="Part E", category="Furniture", warehouse="Warehouse B", quantity_on_hand=8, reorder_threshold=20, last_updated=datetime.utcnow()),
    ]
    db.add_all(items)
    db.commit()
    return items
