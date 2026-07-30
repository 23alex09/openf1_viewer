from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

app = FastAPI()

# class Item(BaseModel):
#     text: str #Sin un valor por defecto pasa a ser required
#     is_done: bool = False

# items = []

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

@app.get("/car_data")
async def car_data():
    api_url = "https://api.openf1.org/v1/car_data?driver_number=55&session_key=latest"
    async with httpx.AsyncClient() as client:
        response = await client.get(api_url)
        car_info = response.json()
        return car_info