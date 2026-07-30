from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Index, DateTime
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from datetime import datetime
from typing import List
import httpx

app = FastAPI()

#Database setup
DATABASE_URL = "sqlite:///./openf1_cache.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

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

    __table_arg__ = (
        Index("ix_session_driver_date", "session_key", "driver_number", "date")
    )

#Build the db and table
Base.metadata.create_all(bind=engine)

#Dependency funtion to get a db session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#Pydantic Models for and Response Data

class CarDataResponse(BaseModel):
    session_key : int
    driver_number : int
    date : datetime
    speed : int
    throttle : int
    brake : int
    rpm : int
    n_gear : int
    drs : int
    meeting_key : int 


@app.get("/")
def root():
    return {"Hello" : "World"}

# @app.post("/items")
# def create_item(item: Item): #Sera un json en el payload de request
#     items.append(item)
#     return items

# @app.get("/items", response_model=list[Item])
# def list_items(limit: int = 10):#Esto es un query parameter, es un parametro que ponemos en la url
#     return items[0:limit]

# @app.get("/items/{item_id}", response_model=Item)
# def get_item(item_id: int) -> Item:
#     if item_id < len(items):
#         return items[item_id]
#     else: 
#         raise HTTPException(status_code=404, detail=f"Item {item_id} not found")

@app.get("/car_data", response_model=List[CarDataResponse])
async def car_data(driver_number:int=55, session_key:int=9159, db: Session = Depends(get_db)):

    db_car_data = db.query(CarData).filter(CarData.driver_number == driver_number).filter(CarData.session_key == session_key).first()

    if db_car_data is None:
        # api_url = "https://api.openf1.org/v1/car_data?driver_number=55&session_key=latest"
        params = {"driver_number": driver_number, "session_key": session_key}
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get("https://api.openf1.org/v1/car_data", params=params)
            # response = await client.get(api_url)
            car_info = response.json()

        for row in car_info:
            db.add(CarData(
                session_key = row["session_key"],
                driver_number = row["driver_number"],
                date = datetime.fromisoformat(row["date"]),
                speed = row["speed"],
                throttle = row["throttle"],
                brake = row["brake"],
                rpm = row["rpm"],
                n_gear = row["n_gear"],
                drs = row["drs"],
                meeting_key  = row["meeting_key"]
            ))         
        db.commit()
    db_car_data = db.query(CarData).filter(
        CarData.driver_number == driver_number,
        CarData.session_key == session_key
    ).all()
    return db_car_data
