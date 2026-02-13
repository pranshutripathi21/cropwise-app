from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from .. import crud, database

router = APIRouter(prefix="/stats", tags=["stats"])

@router.get("/overview")
def overview(db: Session = Depends(database.get_db)):
    return crud.aggregate_overview(db)

@router.get("/timeseries/{field}")
def timeseries(field: str, limit: int = Query(30, ge=1, le=365), db: Session = Depends(database.get_db)):
    return crud.timeseries(db, field, limit=limit)
