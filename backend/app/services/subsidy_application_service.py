# services/subsidy_application_service.py
from sqlalchemy.orm import Session
from .. import models, schemas
from fastapi import Depends

class SubsidyApplicationService:
    def __init__(self, db: Session = Depends(lambda: None)):
        self.db = db

    def create_application(self, app_in: schemas.SubsidyApplicationCreate) -> models.SubsidyApplication:
        db_app = models.SubsidyApplication(**app_in.dict())
        self.db.add(db_app)
        self.db.commit()
        self.db.refresh(db_app)
        return db_app

    def get_application(self, app_id: int) -> models.SubsidyApplication | None:
        return self.db.query(models.SubsidyApplication).filter(models.SubsidyApplication.id == app_id).first()

    def update_application(self, app_id: int, app_in: schemas.SubsidyApplicationUpdate) -> models.SubsidyApplication | None:
        db_app = self.get_application(app_id)
        if not db_app:
            return None
        for var, value in vars(app_in).items():
            if value is not None:
                setattr(db_app, var, value)
        self.db.commit()
        self.db.refresh(db_app)
        return db_app

    def delete_application(self, app_id: int) -> bool:
        db_app = self.get_application(app_id)
        if not db_app:
            return False
        self.db.delete(db_app)
        self.db.commit()
        return True
