from typing import Any
from fastapi import FastAPI, HTTPException, status, APIRouter
from scalar_fastapi import get_scalar_api_reference
from pydantic import BaseModel, Field
import httpx


class BaseShipment(BaseModel):
    content: str = Field(max_length=30)
    weight: float = Field(description="Weight of the shipment in kg",lt=25,ge=1,)

class ShipmentRead(BaseShipment):
    pass

class ShipmentCreate(BaseShipment):
    pass


shipments = {
    12701: {"weight": 0.6, "content": "glassware", "status": "placed"},
    12702: {"weight": 2.3, "content": "books", "status": "shipped"},
    12703: {"weight": 1.1, "content": "electronics", "status": "delivered"},
    12704: {"weight": 3.5, "content": "furniture", "status": "in transit"},
    12705: {"weight": 0.9, "content": "clothing", "status": "returned"},
    12706: {"weight": 4.0, "content": "appliances", "status": "processing"},
    12707: {"weight": 1.8, "content": "toys", "status": "placed"},
}

app=FastAPI()

@app.get("/shipment/{id}", response_model=ShipmentRead)
async def get_shipment(id: int):
    if id not in shipments:
        raise HTTPException(status_code=404, detail="Not found")
    return shipments[id]


@app.post('/shipment')
def submit_shipment(shipment: ShipmentCreate) -> dict[str, Any]:
    if not shipments:
        new_id = 1
    else:
        new_id = max(shipments.keys()) + 1
    
    shipments[new_id] = {
        **shipment.model_dump(),
        "status": "placed",
    }
    
    return {"id": new_id}

@app.get("/scalar", include_in_schema=False)
def get_scalar_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title="Scalar API",
    )

@app.get("/weather")
async def get_weather(lat: float, lon: float):
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}&current_weather=true"
    )

    async with httpx.AsyncClient() as client:
        response = await client.get(url)

    if response.status_code != 200:
        raise HTTPException(
            status_code=502,
            detail="Failed to fetch weather data"
        )

    data = response.json()

    return {
        "temperature": data["current_weather"]["temperature"],
        "windspeed": data["current_weather"]["windspeed"]
    }
