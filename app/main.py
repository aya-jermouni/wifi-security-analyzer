from fastapi import FastAPI
from app.routers import analyze

app = FastAPI(
    title="WiFi QR Security Analyzer",
    description="API for analyzing QR-based WiFi login portals and detecting phishing threats",
    version="1.0"
)

app.include_router(analyze.router)
@app.get("/")
def root():
    return {"message": "WiFi Security Analysis API running"}