from fastapi import FastAPI
from app.routes import sites, esg, underwriting

app = FastAPI(title="SolarOS Tenant Isolated API")

app.include_router(sites.router, prefix="/sites", tags=["Sites"])
app.include_router(esg.router, prefix="/esg", tags=["ESG"])
app.include_router(underwriting.router, prefix="/underwriting", tags=["Underwriting"])

@app.get("/health")
def health():
    return {"status": "ok"}
