from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="AKP-ADH API",
    description="AKP Autonomous Development Hub",
    version="0.1.0"
)

@app.get("/")
async def root():
    return {
        "application": "AKP-ADH",
        "status": "running",
        "version": "0.1.0"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "service": "api",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
