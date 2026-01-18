from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database import get_db
from models import Vehicle
from schemas import VehicleCreate
#vehicle endpoint
router = APIRouter(prefix="/api/v1/vehicles", tags=["Vehicles"])

@router.post("")
async def create_vehicle(v: VehicleCreate, db: AsyncSession = Depends(get_db)):
    vehicle = Vehicle(**v.dict())
    db.add(vehicle)
    await db.commit()
    return {"status": "created"}

@router.get("")
async def list_vehicles(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(Vehicle))
    return res.scalars().all()

@router.get("/{id}")
async def get_vehicle(id: str, db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(Vehicle).where(Vehicle.vehicle_id == id))
    v = res.scalar_one_or_none()
    if not v:
        raise HTTPException(404, "Vehicle not found")
    return v
