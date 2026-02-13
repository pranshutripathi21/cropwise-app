from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from .. import schemas, crud, database

router = APIRouter(prefix="/readings", tags=["readings"])

@router.post("/", response_model=schemas.ReadingOut)
def post_reading(r: schemas.ReadingCreate, db: Session = Depends(database.get_db)):
    return crud.create_reading(db, r)

@router.get("/", response_model=list[schemas.ReadingOut])
def get_readings(limit: int = Query(50, ge=1, le=1000), db: Session = Depends(database.get_db)):
    return crud.list_readings(db, limit=limit)

@router.get("/latest", response_model=schemas.ReadingOut | None)
def get_latest(device_name: str | None = None, db: Session = Depends(database.get_db)):
    return crud.latest_reading(db, device_name)
