import httpx


BASE_URL = "https://api.openf1.org/v1"

async def fetch_car_data(driver_number:int=55, session_key:int=9159) -> list[dict]:
    params =  {"driver_number": driver_number, "session_key": session_key}
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.get(f"{BASE_URL}/car_data", params=params)
        response.raise_for_status()
        return response.json()        