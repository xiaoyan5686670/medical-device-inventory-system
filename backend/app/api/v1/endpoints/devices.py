from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.schemas.device import DeviceCreate, DeviceUpdate, DeviceResponse
from app.services.device_service import DeviceService
from app.core.deps import get_db

router = APIRouter()


@router.get("/", response_model=List[DeviceResponse])
async def list_devices(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """List all medical devices."""
    return DeviceService(db).list_devices(skip=skip, limit=limit)


@router.post("/", response_model=DeviceResponse, status_code=status.HTTP_201_CREATED)
async def create_device(
    device_in: DeviceCreate,
    db: Session = Depends(get_db),
):
    """Register a new medical device."""
    return DeviceService(db).create_device(device_in)


@router.get("/{device_id}", response_model=DeviceResponse)
async def get_device(device_id: int, db: Session = Depends(get_db)):
    """Get a specific medical device by ID."""
    device = DeviceService(db).get_device(device_id)
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    return device


@router.put("/{device_id}", response_model=DeviceResponse)
async def update_device(
    device_id: int,
    device_in: DeviceUpdate,
    db: Session = Depends(get_db),
):
    """Update a medical device."""
    device = DeviceService(db).update_device(device_id, device_in)
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    return device


@router.delete("/{device_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_device(device_id: int, db: Session = Depends(get_db)):
    """Delete a medical device."""
    if not DeviceService(db).delete_device(device_id):
        raise HTTPException(status_code=404, detail="Device not found")
