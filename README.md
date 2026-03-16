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

## Architecture Overview

The application follows a layered architecture with clear separation of concerns:

```
Frontend (React + Mantine UI)
    ↕ REST API (JSON)
Backend (FastAPI)
    ├── Routers     → HTTP request handling & validation
    ├── Services    → Business logic (stock status, import processing)
    └── Models      → SQLAlchemy ORM models
         ↕ SQL
Database (PostgreSQL)
```

- **Backend** is structured into `routers/` (API layer), `services/` (business logic), `models/` (ORM), and `schemas/` (Pydantic validation). This separation keeps each layer focused and testable.
- **Frontend** uses a custom `useInventory` hook to encapsulate all data-fetching and filter state, keeping components purely presentational.
- **Server-side pagination, sorting, and filtering** — all heavy lifting is done at the database level via SQLAlchemy queries, so the frontend only receives the data it needs per page.
- **Stock status is computed at query time**, not stored in the database. This avoids data staleness and ensures consistency without needing triggers or background jobs.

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

**Transaction types**:
- `restock` — adds quantity to current stock
- `sale` — subtracts quantity from current stock (rejected if insufficient)
- `adjustment` — sets quantity to the absolute value provided

### Partial Success Strategy

The import uses a **partial success** approach: valid rows are applied and invalid rows are rejected, with a detailed summary returned to the user.

**Why partial success over all-or-nothing?** In an enterprise inventory system, a CSV file may contain hundreds of rows. Rejecting the entire file because of one bad row would be frustrating for users and operationally costly — they would need to fix the error and re-upload the entire file. With partial success, valid transactions are applied immediately while users can review and fix only the rejected rows. The response includes row-level error messages to make correction straightforward.

All valid rows within a single import are committed in one database transaction to ensure consistency. Each import is tagged with a `batch_id` for traceability.

## Stock Status Logic

The stock status is a **computed field** derived from two database columns: `quantity_on_hand` and `reorder_threshold`.

| Status | Condition | Rationale |
|--------|-----------|-----------|
| **Out of Stock** | `quantity_on_hand == 0` | Item is completely unavailable |
| **Low Stock** | `0 < quantity_on_hand <= reorder_threshold` | Stock is at or below the reorder point — action needed |
| **In Stock** | `quantity_on_hand > reorder_threshold` | Sufficient stock above the safety threshold |

**Assumptions:**
- The `reorder_threshold` represents the minimum safe stock level. When stock drops to or below this level, it signals that a reorder should be placed.
- Stock status is not stored in the database — it is computed on every query. This ensures the status is always consistent with the current quantity and threshold values without requiring triggers or sync jobs.
- Each inventory item has its own `reorder_threshold`, allowing different products to have different sensitivity levels (e.g., fast-moving items may have a higher threshold).

## Visualization Approach

The dashboard includes a **bar chart showing quantity distribution and item count by category**, built with **Recharts**.

**Why Recharts?**
- Recharts is built specifically for React with a declarative, component-based API that fits naturally into a React application.
- It uses SVG rendering, which provides crisp visuals at any resolution and performs well for the data volumes typical in an inventory dashboard (tens of categories, not thousands of data points).
- It has a small bundle size compared to alternatives like D3 (which would be overkill for a single chart) and provides built-in responsive container support.
- The bar chart format was chosen because it allows easy visual comparison across categories — users can immediately spot which categories hold the most stock and which may need attention.

## Assumptions & Tradeoffs

- **No authentication** — this is scoped as a single-user internal tool demo. In production, I would add JWT-based auth with role-based access control.
- **SQLite for tests** — tests use an in-memory SQLite database instead of PostgreSQL to avoid external dependencies and enable fast test execution. The tradeoff is that PostgreSQL-specific features (e.g., ENUM types) are tested differently, but for the scope of this project the core logic coverage is sufficient.
- **Sale rejection on insufficient stock** — a sale transaction is rejected if `quantity_on_hand < quantity`. This prevents negative inventory, which is the safer default for a warehouse system.
- **CSV import expects existing SKUs** — the import only processes transactions for SKUs already in the inventory. Creating new items via CSV is not supported, as that would require additional fields (name, category, etc.) not present in the transaction CSV format.
- **Seed data is randomized** — the seed script generates ~50 items with a realistic mix of stock levels across 5 categories and 3 warehouses for demonstration purposes.

## Improvements With More Time

- **CRUD operations** — add create, update, delete for individual inventory items
- **Authentication & authorization** — JWT-based auth with role-based access control
- **WebSocket real-time updates** — push inventory changes to connected clients
- **Export to CSV/Excel** — allow users to download filtered inventory data
- **Import preview** — show a dry-run preview before applying CSV transactions
- **More comprehensive tests** — frontend component tests with React Testing Library, E2E tests with Playwright
- **Production Docker setup** — multi-stage builds, nginx for frontend, health checks
- **Audit log** — full transaction history view with filtering by date range and type
- **Batch undo** — ability to reverse an entire import batch using the batch_id
