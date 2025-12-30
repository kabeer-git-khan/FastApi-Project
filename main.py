from typing import Any
from fastapi import FastAPI, HTTPException

app = FastAPI()

shipments = {
    12701: {"weight": 0.6, "content": "glassware", "status": "placed"},
    12702: {"weight": 2.3, "content": "books", "status": "shipped"},
    12703: {"weight": 1.1, "content": "electronics", "status": "delivered"},
    12704: {"weight": 3.5, "content": "furniture", "status": "in transit"},
    12705: {"weight": 0.9, "content": "clothing", "status": "returned"},
    12706: {"weight": 4.0, "content": "appliances", "status": "processing"},
    12707: {"weight": 1.8, "content": "toys", "status": "placed"},
}

@app.get("/shipment/{id}")
async def get_shipment(id: int) -> dict[str, Any]:
    if id not in shipments:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return shipments[id]
