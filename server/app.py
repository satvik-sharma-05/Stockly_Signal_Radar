"""
Stockly Signal Radar - Main FastAPI Application
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

from core.scanner import SignalScanner
from core.models import ScanRequest, CompanyResult, RunLog
from api.sales_handoff import SalesHandoff

app = FastAPI(title="Stockly Signal Radar", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize scanner and sales handoff
scanner = SignalScanner()
sales_handoff = SalesHandoff()


@app.get("/")
async def root():
    return {"message": "Stockly Signal Radar API", "status": "running"}


@app.post("/api/scan")
async def start_scan(request: ScanRequest):
    """Start a new signal scan"""
    try:
        result = await scanner.run_scan(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/companies")
async def list_companies(tier: Optional[str] = None, limit: int = 100):
    """Get ranked company list"""
    try:
        companies = await scanner.get_companies(tier=tier, limit=limit)
        return {"companies": companies, "total": len(companies)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/companies/{domain}")
async def get_company_signals(domain: str):
    """Get detailed signals for a specific company"""
    try:
        company = await scanner.get_company_detail(domain)
        if not company:
            raise HTTPException(status_code=404, detail="Company not found")
        return company
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/export/csv")
async def export_csv():
    """Export results as CSV"""
    try:
        csv_data = await scanner.export_csv()
        return {"csv": csv_data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/logs")
async def get_logs():
    """Get run logs"""
    try:
        logs = await scanner.get_run_logs()
        return {"logs": logs}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/stats")
async def get_stats():
    """Get scanning statistics"""
    try:
        stats = await scanner.get_stats()
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/companies/{domain}/handoff")
async def get_sales_handoff(domain: str):
    """Get sales handoff information for a company"""
    try:
        company = await scanner.get_company_detail(domain)
        if not company:
            raise HTTPException(status_code=404, detail="Company not found")
        
        handoff = sales_handoff.generate_handoff(company)
        return handoff
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/export/json")
async def export_json():
    """Export results as JSON"""
    try:
        companies = await scanner.get_companies()
        return {"companies": [c.dict() for c in companies]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/lookup")
async def single_company_lookup(domain: str):
    """Single company lookup mode"""
    try:
        # This would need implementation to fetch just one company's data
        result = await scanner.get_company_detail(domain)
        if not result:
            return {"message": f"No signals found for {domain}"}
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
