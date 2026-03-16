def test_get_inventory(client, seed_items):
    response = client.get("/api/inventory")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 5
    assert len(data["items"]) == 5
    assert data["page"] == 1


def test_search_by_name(client, seed_items):
    response = client.get("/api/inventory?search=Widget")
    data = response.json()
    assert data["total"] == 2


def test_filter_by_category(client, seed_items):
    response = client.get("/api/inventory?category=Electronics")
    data = response.json()
    assert data["total"] == 2


def test_filter_by_warehouse(client, seed_items):
    response = client.get("/api/inventory?warehouse=Warehouse A")
    data = response.json()
    assert data["total"] == 2


def test_filter_by_stock_status_out_of_stock(client, seed_items):
    response = client.get("/api/inventory?stock_status=Out+of+Stock")
    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["sku"] == "SKU-0003"


def test_filter_by_stock_status_low_stock(client, seed_items):
    response = client.get("/api/inventory?stock_status=Low+Stock")
    data = response.json()
    assert data["total"] == 2  # SKU-0002 (5<=10), SKU-0005 (8<=20)


def test_pagination(client, seed_items):
    response = client.get("/api/inventory?page=1&page_size=2")
    data = response.json()
    assert len(data["items"]) == 2
    assert data["total"] == 5
    assert data["total_pages"] == 3


def test_sort_by_quantity(client, seed_items):
    response = client.get("/api/inventory?sort_by=quantity_on_hand&sort_order=asc")
    data = response.json()
    quantities = [item["quantity_on_hand"] for item in data["items"]]
    assert quantities == sorted(quantities)


def test_get_categories(client, seed_items):
    response = client.get("/api/inventory/categories")
    assert response.status_code == 200
    categories = response.json()
    assert "Electronics" in categories
    assert "Furniture" in categories


def test_get_warehouses(client, seed_items):
    response = client.get("/api/inventory/warehouses")
    assert response.status_code == 200
    warehouses = response.json()
    assert "Warehouse A" in warehouses


def test_dashboard(client, seed_items):
    response = client.get("/api/inventory/dashboard")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    assert "category" in data[0]
    assert "total_quantity" in data[0]
