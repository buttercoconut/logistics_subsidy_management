# app/api/company.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, services
from ..database import get_db

router = APIRouter()

@router.post("/", response_model=schemas.Company)
async def create_company(company_in: schemas.CompanyCreate, db: Session = Depends(get_db)):
    service = services.CompanyService(db)
    return service.create_company(company_in)

@router.get("/{company_id}", response_model=schemas.Company)
async def read_company(company_id: int, db: Session = Depends(get_db)):
    service = services.CompanyService(db)
    db_company = service.get_company(company_id)
    if not db_company:
        raise HTTPException(status_code=404, detail="Company not found")
    return db_company

@router.put("/{company_id}", response_model=schemas.Company)
async def update_company(company_id: int, company_in: schemas.CompanyUpdate, db: Session = Depends(get_db)):
    service = services.CompanyService(db)
    db_company = service.update_company(company_id, company_in)
    if not db_company:
        raise HTTPException(status_code=404, detail="Company not found")
    return db_company

@router.delete("/{company_id}")
async def delete_company(company_id: int, db: Session = Depends(get_db)):
    service = services.CompanyService(db)
    success = service.delete_company(company_id)
    if not success:
        raise HTTPException(status_code=404, detail="Company not found")
    return {"detail": "Company deleted"}
