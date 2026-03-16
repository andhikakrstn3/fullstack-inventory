from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import inventory, import_csv, dashboard

app = FastAPI(title=settings.APP_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(inventory.router, prefix="/api/inventory", tags=["inventory"])
app.include_router(import_csv.router, prefix="/api/inventory", tags=["import"])
app.include_router(dashboard.router, prefix="/api/inventory", tags=["dashboard"])


@app.get("/api/health")
def health_check():
    return {"status": "ok"}
