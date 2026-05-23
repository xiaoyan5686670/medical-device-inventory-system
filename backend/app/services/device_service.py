from typing import List, Optional
from sqlalchemy.orm import Session

from app.models.device import Device
from app.schemas.device import DeviceCreate, DeviceUpdate


class DeviceService:
    def __init__(self, db: Session):
        self.db = db

    def list_devices(self, skip: int = 0, limit: int = 100) -> List[Device]:
        return self.db.query(Device).offset(skip).limit(limit).all()

    def get_device(self, device_id: int) -> Optional[Device]:
        return self.db.query(Device).filter(Device.id == device_id).first()

    def create_device(self, device_in: DeviceCreate) -> Device:
        device = Device(**device_in.model_dump())
        self.db.add(device)
        self.db.commit()
        self.db.refresh(device)
        return device

    def update_device(self, device_id: int, device_in: DeviceUpdate) -> Optional[Device]:
        device = self.get_device(device_id)
        if not device:
            return None
        update_data = device_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(device, field, value)
        self.db.commit()
        self.db.refresh(device)
        return device

    def delete_device(self, device_id: int) -> bool:
        device = self.get_device(device_id)
        if not device:
            return False
        self.db.delete(device)
        self.db.commit()
        return True
