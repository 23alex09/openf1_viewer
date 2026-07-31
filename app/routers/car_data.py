from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..schemas import CarDataResponse
from ..crud import car_data as crud
from ..external import open_f1_client

router = APIRouter(prefix="/car_data", tags=["car_data"])

@router.get("", response_model=List[CarDataResponse])
async def car_data(driver_number: int = 55,
    session_key: int = 9159,
    db: Session = Depends(get_db),):
    if not crud.exists(db, driver_number, session_key):
        rows = await open_f1_client.fetch_car_data(driver_number, session_key)
        crud.bulk_insert(db, rows)

    return crud.get_cached(db, driver_number, session_key)
