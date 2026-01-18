from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database import get_db
from models import Alert
import datetime

router = APIRouter(prefix="/api/v1/alerts", tags=["Alerts"])


@router.get("/")
async def list_alerts(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Alert).where(Alert.resolved_at.is_(None))
    )
    return result.scalars().all()


@router.get("/{id}")
async def get_alert(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Alert).where(Alert.alert_id == id)
    )
    alert = result.scalar_one_or_none()

    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")

    return alert


@router.post("/{id}/acknowledge")
async def acknowledge_alert(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Alert).where(Alert.alert_id == id)
    )
    alert = result.scalar_one_or_none()

    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")

    alert.acknowledged_at = datetime.datetime.utcnow()
    await db.commit()
    await db.refresh(alert)

    return {
        "status": "acknowledged",
        "alert_id": alert.alert_id
    }


@router.post("/{id}/resolve")
async def resolve_alert(id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Alert).where(Alert.alert_id == id)
    )
    alert = result.scalar_one_or_none()

    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")

    alert.resolved_at = datetime.datetime.utcnow()
    await db.commit()
    await db.refresh(alert)

    return {
        "status": "resolved",
        "alert_id": alert.alert_id
    }
