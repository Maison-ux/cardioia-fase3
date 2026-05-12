from sqlalchemy import Column, Integer, Float, String, DateTime
from datetime import datetime

from mqtt_api.database import Base

# =========================================
# TABELA SENSOR DATA
# =========================================

class SensorData(Base):

    __tablename__ = "sensor_data"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    temperatura = Column(Float)

    umidade = Column(Float)

    bpm = Column(Integer)

    status = Column(String)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )