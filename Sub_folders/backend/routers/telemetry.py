from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database import get_db
from models import Telemetry, Vehicle
from schemas import TelemetryCreate
from websocket_manager import manager
from alert_engine import run_alert_engine
#telemetry endpoint
router = APIRouter(prefix="/api/v1/telemetry", tags=["Telemetry"])


@router.post("/")
async def ingest(payload: TelemetryCreate, db: AsyncSession = Depends(get_db)):

    result = await db.execute(
        select(Vehicle).where(Vehicle.vehicle_id == payload.vehicle_id)
    )
    vehicle = result.scalar_one_or_none()

    if not vehicle:
        raise HTTPException(status_code=400, detail="Vehicle not registered")

    telemetry = Telemetry(
        vehicle_id=payload.vehicle_id,
        timestamp=payload.timestamp,
        data=payload.data.dict(),
    )

    db.add(telemetry)
    await db.commit()

    alerts = await run_alert_engine(
        db,
        payload.vehicle_id,
        payload.data.dict()
    )

    #  BROADCAST TELEMETRY
    await manager.broadcast_telemetry({
        "event": "telemetry_update",
        "vehicle_id": payload.vehicle_id,
        "data": payload.data.dict(),
        "timestamp": payload.timestamp,
    })

    #  BROADCAST ALERTS
    for alert in alerts:
        await manager.broadcast_alert({
            "event": "new_alert",
            "alert": {
                "alert_id": alert.alert_id,
                "vehicle_id": alert.vehicle_id,
                "severity": alert.severity,
                "message": alert.message,
            }
        })

    return {
        "status": "success",
        "message": "Telemetry ingested",
        "alerts_generated": len(alerts),
    }
