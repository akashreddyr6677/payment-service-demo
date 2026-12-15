
from fastapi import FastAPI
import asyncio

app = FastAPI(title="Payment Service")


@app.get("/")
def home():
    return {
        "application": "Payment Service",
        "version": "1.0",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/payment")
async def payment():
    await asyncio.sleep(0.2)

    return {
        "payment_id": "DEMO101",
        "status": "success",
        "amount": 100,
        "currency": "INR"
    }


@app.get("/slow-payment")
async def slow_payment():
    await asyncio.sleep(3)

    return {
        "payment_id": "DEMO102",
        "status": "success",
        "message": "Simulated slow payment"
    }
