from sqlalchemy import Column, Integer, Float, String, DateTime
from .database import Base
from datetime import datetime

class Reading(Base):
    __tablename__ = "readings"
    id = Column(Integer, primary_key=True, index=True)
    device_name = Column(String, nullable=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    temperature = Column(Float, nullable=True)
    humidity = Column(Float, nullable=True)
    ph = Column(Float, nullable=True)
    moisture = Column(Float, nullable=True)
    npk_n = Column(Float, nullable=True)
    npk_p = Column(Float, nullable=True)
    npk_k = Column(Float, nullable=True)
