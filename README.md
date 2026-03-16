# Inventory Management System

Full-stack inventory management application built with FastAPI, React, and PostgreSQL.

## Tech Stack

- **Backend**: FastAPI (Python 3.11), SQLAlchemy, Alembic
- **Frontend**: React 18, TypeScript, Mantine UI, Recharts
- **Database**: PostgreSQL 15
- **Infrastructure**: Docker Compose

## Quick Start (Docker)

```bash
docker-compose up --build
```

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

The database is automatically migrated and seeded with ~50 sample items on first run.

## Manual Setup

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Set DATABASE_URL env var pointing to your PostgreSQL
export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/inventory

alembic upgrade head
python -m app.seed
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Running Tests

```bash
# Via Docker
docker-compose exec backend pytest

# Locally
cd backend
pytest
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/inventory` | List items (search, filter, sort, paginate) |
| GET | `/api/inventory/categories` | Get distinct categories |
| GET | `/api/inventory/warehouses` | Get distinct warehouses |
| POST | `/api/inventory/import` | Bulk CSV import |
| GET | `/api/inventory/dashboard` | Aggregated chart data |

### Query Parameters for GET /api/inventory

- `search` — filter by name or SKU (partial match)
- `category` — filter by category
- `warehouse` — filter by warehouse
- `stock_status` — filter by In Stock / Low Stock / Out of Stock
- `sort_by` — column to sort (name, sku, category, warehouse, quantity_on_hand, last_updated)
- `sort_order` — asc or desc
- `page` — page number (default: 1)
- `page_size` — items per page (default: 20, max: 100)

## CSV Import Format

```csv
sku,warehouse,transaction_type,quantity,timestamp
SKU-0001,Warehouse A,restock,50,2024-01-15T10:00:00
SKU-0002,Warehouse B,sale,5,2024-01-15T11:00:00
SKU-0003,Warehouse A,adjustment,100,2024-01-15T12:00:00
```

**Transaction types**: restock (add), sale (subtract), adjustment (set absolute value)

Partial success: valid rows are applied, invalid rows are rejected with error details.

## Architecture

- **Stock status** is computed at query time, not stored in DB
- **CSV import** uses partial success approach — valid rows get applied even if other rows fail
- **Pagination** and **sorting** are handled server-side for performance
- **Filters** (category, warehouse, stock status) use DB-level queries

## Assumptions & Tradeoffs

- Stock status is derived from `quantity_on_hand` vs `reorder_threshold` — no separate status column
- CSV import validates row-by-row; all valid rows in a batch are committed together
- Sale transactions are rejected if insufficient stock
- No authentication — this is a single-user demo
- SQLite used for tests to avoid PostgreSQL dependency in CI

## Improvements With More Time

- Add CRUD operations (create, update, delete individual items)
- Authentication & authorization
- WebSocket for real-time inventory updates
- Export to CSV/Excel
- More granular error handling and retry logic for imports
- E2E tests with Playwright
- Production Dockerfile with multi-stage builds
