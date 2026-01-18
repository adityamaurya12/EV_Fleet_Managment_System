from alert_rules import ALERT_RULES
from models import Alert
from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession
import datetime

async def run_alert_engine(db: AsyncSession, vehicle_id: str, data: dict):
    alerts_created = []

    for name, rule in ALERT_RULES:
        result = rule(data)
        if not result:
            continue

        message, severity = result

        check = await db.execute(
            select(Alert).where(
                and_(
                    Alert.vehicle_id == vehicle_id,
                    Alert.alert_type == name,
                    Alert.resolved_at.is_(None)   # only active alerts
                )
            )
        )

        if check.scalar_one_or_none():
            continue

        # create new alert
        alert = Alert(
            vehicle_id=vehicle_id,
            alert_type=name,
            severity=severity,
            message=message,
        )

        db.add(alert)
        await db.commit()
        await db.refresh(alert)

        print(" ALERT CREATED:", alert.alert_id)
        alerts_created.append(alert)

    return alerts_created
