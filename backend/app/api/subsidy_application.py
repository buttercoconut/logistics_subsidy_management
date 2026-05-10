# app/api/subsidy_application.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, services
from ..database import get_db

router = APIRouter()

@router.post("/", response_model=schemas.SubsidyApplication)
async def create_application(app_in: schemas.SubsidyApplicationCreate, db: Session = Depends(get_db)):
    service = services.SubsidyApplicationService(db)
    return service.create_application(app_in)

@router.get("/{app_id}", response_model=schemas.SubsidyApplication)
async def read_application(app_id: int, db: Session = Depends(get_db)):
    service = services.SubsidyApplicationService(db)
    db_app = service.get_application(app_id)
    if not db_app:
        raise HTTPException(status_code=404, detail="Application not found")
    return db_app

@router.put("/{app_id}", response_model=schemas.SubsidyApplication)
async def update_application(app_id: int, app_in: schemas.SubsidyApplicationUpdate, db: Session = Depends(get_db)):
    service = services.SubsidyApplicationService(db)
    db_app = service.update_application(app_id, app_in)
    if not db_app:
        raise HTTPException(status_code=404, detail="Application not found")
    return db_app

@router.delete("/{app_id}")
async def delete_application(app_id: int, db: Session = Depends(get_db)):
    service = services.SubsidyApplicationService(db)
    success = service.delete_application(app_id)
    if not success:
        raise HTTPException(status_code=404, detail="Application not found")
    return {"detail": "Application deleted"}
