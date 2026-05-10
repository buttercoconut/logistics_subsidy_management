# app/main.py
from fastapi import FastAPI
from .api import company, subsidy_application, review, payment

app = FastAPI(title="Logistics Subsidy Management API")

app.include_router(company.router, prefix="/companies", tags=["companies"])
app.include_router(subsidy_application.router, prefix="/applications", tags=["applications"])
app.include_router(review.router, prefix="/reviews", tags=["reviews"])
app.include_router(payment.router, prefix="/payments", tags=["payments"])

@app.get("/")
async def root():
    return {"message": "Welcome to Logistics Subsidy Management API"}
