from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Enum
from sqlalchemy.sql import func
import enum

from app.core.database import Base


class DeviceCategory(str, enum.Enum):
    DIAGNOSTIC = "diagnostic"
    THERAPEUTIC = "therapeutic"
    MONITORING = "monitoring"
    SURGICAL = "surgical"
    OTHER = "other"


class DeviceStatus(str, enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    MAINTENANCE = "maintenance"
    RETIRED = "retired"


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    model_number = Column(String(100), nullable=False, unique=True)
    serial_number = Column(String(100), unique=True)
    manufacturer = Column(String(255), nullable=False)
    category = Column(Enum(DeviceCategory), default=DeviceCategory.OTHER)
    status = Column(Enum(DeviceStatus), default=DeviceStatus.ACTIVE)
    description = Column(Text)
    unit_price = Column(Float)
    quantity = Column(Integer, default=0)
    min_stock_level = Column(Integer, default=5)
    location = Column(String(255))
    purchase_date = Column(DateTime)
    expiry_date = Column(DateTime)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
