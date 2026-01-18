from pydantic import BaseModel, Field, validator
import time

class VehicleCreate(BaseModel):
    vehicle_id: str
    model: str
    registration_number: str

class TelemetryData(BaseModel):
    speed: float = Field(..., ge=0, le=120)
    motor_rpm: float
    battery_voltage: float = Field(..., ge=40, le=85)
    battery_current: float = Field(..., ge=-200, le=200)
    soc: float = Field(..., ge=0, le=100)
    motor_temp: float = Field(..., ge=0, le=150)
    battery_temp: float = Field(..., ge=0, le=150)

class TelemetryCreate(BaseModel):
    vehicle_id: str
    timestamp: int
    data: TelemetryData

    @validator("timestamp")
    def check_timestamp(cls, v):
        now = int(time.time() * 1000)
        if v > now + 5 * 60 * 1000:
            raise ValueError("Timestamp cannot be in future")
        return v
