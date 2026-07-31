from fastapi import FastAPI
from .database import Base, engine
from .routers import car_data

Base.metadata.create_all(bind=engine)

app = FastAPI()
#include routers in app
app.include_router(car_data.router)

@app.get("/")
def root():
    return {"Hello": "World"}