from pydantic import BaseModel


class ImportError(BaseModel):
    row: int
    message: str


class ImportSummary(BaseModel):
    total_rows: int
    accepted: int
    rejected: int
    errors: list[ImportError]
    batch_id: str
