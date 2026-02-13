from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ReadingCreate(BaseModel):
    device_name: Optional[str] = None
    temperature: Optional[float] = None
    humidity: Optional[float] = None
    ph: Optional[float] = None
    moisture: Optional[float] = None
    npk_n: Optional[float] = None
    npk_p: Optional[float] = None
    npk_k: Optional[float] = None

class ReadingOut(ReadingCreate):
    id: int
    timestamp: datetime

    class Config:
        orm_mode = True
