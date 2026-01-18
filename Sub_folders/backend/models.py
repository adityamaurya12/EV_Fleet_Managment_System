from sqlalchemy import Column, String, BigInteger, TIMESTAMP, DateTime,Integer ,Text, JSON, ForeignKey
from sqlalchemy.sql import func
from database import Base

class Vehicle(Base):
    __tablename__ = "vehicles"
    vehicle_id = Column(String(50), primary_key=True)
    model = Column(String(100))
    registration_number = Column(String(20))
    status = Column(String(20), default="active")
    created_at = Column(TIMESTAMP, server_default=func.now())
    last_seen = Column(TIMESTAMP)

class Telemetry(Base):
    __tablename__ = "telemetry"
    id = Column(BigInteger, primary_key=True, index=True, autoincrement=True)
    vehicle_id = Column(String(50), ForeignKey("vehicles.vehicle_id"))
    timestamp = Column(BigInteger, nullable=False)
    data = Column(JSON, nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())

class Alert(Base):
    __tablename__ = "alerts"

    alert_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True,
        index=True
    )

    vehicle_id = Column(
        String(50),
        ForeignKey("vehicles.vehicle_id"),
        nullable=False
    )

    alert_type = Column(String(50), nullable=False)
    severity = Column(String(20), nullable=False)
    message = Column(String(255), nullable=False)

    created_at = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )

    acknowledged_at = Column(DateTime, nullable=True)
    resolved_at = Column(DateTime, nullable=True)
