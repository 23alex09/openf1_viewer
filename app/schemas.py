from datetime import datetime
from pydantic import BaseModel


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