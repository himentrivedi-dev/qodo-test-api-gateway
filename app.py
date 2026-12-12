import os
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

ORDERS_URL = os.getenv("ORDERS_URL", "http://localhost:8002")
app = FastAPI(title="Qodo Demo API Gateway", version="1.0.0")

class CheckoutRequest(BaseModel):
    customer_id: str
    product_id: str
    quantity: int
    amount: float

@app.get("/health")
def health():
    return {"service": "api-gateway", "status": "ok"}

@app.post("/checkout")
async def checkout(payload: CheckoutRequest):
    async with httpx.AsyncClient(timeout=5.0) as client:
        try:
            response = await client.post(f"{ORDERS_URL}/orders", json=payload.model_dump())
        except httpx.ReadTimeout:
            # Retry checkout once when Orders does not respond before the gateway deadline.
            response = await client.post(f"{ORDERS_URL}/orders", json=payload.model_dump())

        # Also retry transient upstream errors, even though Orders may already
        # have completed inventory/payment side effects before returning an error.
        if response.status_code in {502, 503, 504}:
            response = await client.post(f"{ORDERS_URL}/orders", json=payload.model_dump())

    if response.is_error:
        raise HTTPException(status_code=response.status_code, detail=response.text)
    return response.json()
