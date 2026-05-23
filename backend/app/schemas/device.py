from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from app.models.device import DeviceCategory, DeviceStatus


class DeviceBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    model_number: str = Field(..., min_length=1, max_length=100)
    serial_number: Optional[str] = None
    manufacturer: str = Field(..., min_length=1, max_length=255)
    category: DeviceCategory = DeviceCategory.OTHER
    status: DeviceStatus = DeviceStatus.ACTIVE
    description: Optional[str] = None
    unit_price: Optional[float] = Field(None, ge=0)
    quantity: int = Field(0, ge=0)
    min_stock_level: int = Field(5, ge=0)
    location: Optional[str] = None
    purchase_date: Optional[datetime] = None
    expiry_date: Optional[datetime] = None


class DeviceCreate(DeviceBase):
    pass


class DeviceUpdate(BaseModel):
    name: Optional[str] = None
    status: Optional[DeviceStatus] = None
    description: Optional[str] = None
    unit_price: Optional[float] = None
    quantity: Optional[int] = None
    min_stock_level: Optional[int] = None
    location: Optional[str] = None
    expiry_date: Optional[datetime] = None


class DeviceResponse(DeviceBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
