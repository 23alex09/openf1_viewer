from sqlalchemy import Column, Integer, DateTime, Index
from .database import Base

#Define SQLAlchemy tables
class CarData(Base):
    __tablename__ = "car_data"
    id = Column(Integer, primary_key=True, autoincrement=True)
    session_key = Column(Integer, nullable=False)
    driver_number = Column(Integer, nullable=False)
    date = Column(DateTime, nullable=False) #format YYYY-MM-DD HH:MM:SS.SSS ISO8601
    speed = Column(Integer)
    throttle = Column(Integer)
    brake = Column(Integer)
    rpm = Column(Integer)
    n_gear = Column(Integer)
    drs = Column(Integer)
    meeting_key = Column(Integer)

    __table_args__ = (
        Index("ix_session_driver_date", "session_key", "driver_number", "date"),
    )
