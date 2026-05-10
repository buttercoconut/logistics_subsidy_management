# Company service
from .database import get_db
from .models.company import Company

class CompanyService:
    def __init__(self, db):
        self.db = db

    def create_company(self, company_data):
        company = Company(**company_data)
        self.db.add(company)
        self.db.commit()
        self.db.refresh(company)
        return company
