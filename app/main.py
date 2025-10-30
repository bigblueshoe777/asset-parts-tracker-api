from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, List, Optional
from uuid import uuid4

app = FastAPI(title="Asset & Parts Tracker API (MVP)")

class Asset(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    name: str
    vendor: Optional[str] = None
    serial: Optional[str] = None
    calibration_due_days: Optional[int] = None

# In-memory store
DB: Dict[str, Asset] = {}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/assets", response_model=Asset, status_code=201)
def create_asset(asset: Asset):
    DB[asset.id] = asset
    return asset

@app.get("/assets", response_model=List[Asset])
def list_assets():
    return list(DB.values())

@app.get("/assets/{asset_id}", response_model=Asset)
def get_asset(asset_id: str):
    asset = DB.get(asset_id)
    if not asset:
        raise HTTPException(status_code=404, detail="Not found")
    return asset

@app.delete("/assets/{asset_id}", status_code=204)
def delete_asset(asset_id: str):
    if asset_id in DB:
        del DB[asset_id]
        return
    raise HTTPException(status_code=404, detail="Not found")
