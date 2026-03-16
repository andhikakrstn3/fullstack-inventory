from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.transaction import ImportSummary
from app.services.import_service import process_csv_import

router = APIRouter()


@router.post("/import", response_model=ImportSummary)
async def import_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    content = await file.read()
    return process_csv_import(db, content)
