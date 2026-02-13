from sqlalchemy.orm import Session
from . import models, schemas
from sqlalchemy import func

def create_reading(db: Session, r: schemas.ReadingCreate):
    db_r = models.Reading(**r.dict())
    db.add(db_r)
    db.commit()
    db.refresh(db_r)
    return db_r

def list_readings(db: Session, limit: int = 100):
    return db.query(models.Reading).order_by(models.Reading.timestamp.desc()).limit(limit).all()

def latest_reading(db: Session, device_name: str | None = None):
    q = db.query(models.Reading)
    if device_name:
        q = q.filter(models.Reading.device_name == device_name)
    return q.order_by(models.Reading.timestamp.desc()).first()

def aggregate_overview(db: Session):
    q = db.query(
        func.count(models.Reading.id).label("count"),
        func.avg(models.Reading.temperature).label("avg_temp"),
        func.avg(models.Reading.humidity).label("avg_hum"),
        func.avg(models.Reading.ph).label("avg_ph"),
        func.avg(models.Reading.moisture).label("avg_moist")
    ).one()
    return {
        "count": int(q.count or 0),
        "avg_temp": float(q.avg_temp or 0),
        "avg_hum": float(q.avg_hum or 0),
        "avg_ph": float(q.avg_ph or 0),
        "avg_moist": float(q.avg_moist or 0),
        # demo-friendly fields:
        "total_fields": 4,
        "alerts": 1,
        "recommendations": 2
    }

def timeseries(db: Session, field: str, limit: int = 30):
    if not hasattr(models.Reading, field):
        return []
    q = db.query(models.Reading.timestamp, getattr(models.Reading, field)).order_by(models.Reading.timestamp.desc()).limit(limit).all()
    return [{"timestamp": r[0].isoformat(), "value": r[1]} for r in reversed(q)]
