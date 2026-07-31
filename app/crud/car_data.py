from datetime import datetime
from sqlalchemy.orm import Session
from .. import models

def get_cached(db: Session, driver_number: int, session_key: int):
    return db.query(models.CarData).filter(models.CarData.driver_number == driver_number).filter(models.CarData.session_key == session_key).all()

def exists(db: Session, driver_number: int, session_key: int) -> bool:
    return db.query(models.CarData).filter(
        models.CarData.driver_number == driver_number,
        models.CarData.session_key == session_key,
    ).first() is not None

def bulk_insert(db: Session, rows: list[dict]):
    objects = [
        models.CarData(
            session_key=row["session_key"],
            driver_number=row["driver_number"],
            date=datetime.fromisoformat(row["date"]),
            speed=row["speed"],
            throttle=row["throttle"],
            brake=row["brake"],
            rpm=row["rpm"],
            n_gear=row["n_gear"],
            drs=row["drs"],
            meeting_key=row["meeting_key"],
        )
        for row in rows
    ]
    #bluk save is more efficient than looping and add 1 by 1 all objects
    db.bulk_save_objects(objects)
    db.commit()