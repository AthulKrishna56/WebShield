from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import database
import scanner
import report_gen

app = FastAPI(title="CyberGuard API")
database.init_db()


class ScanRequest(BaseModel):
    url: str
    authorized: bool


@app.post("/scan")
def create_scan(req: ScanRequest):
    if not req.authorized:
        raise HTTPException(
            status_code=400,
            detail="You must confirm authorization to assess this target.",
        )
    result = scanner.run_safe_scan(req.url)
    scan_id = database.save_scan(
        result["target_url"], result["overall_score"], result["findings"]
    )
    return {"scan_id": scan_id, **result}


@app.get("/history")
def list_history():
    return database.get_history()


@app.get("/scan/{scan_id}")
def get_scan(scan_id: int):
    scan = database.get_scan_by_id(scan_id)
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found.")
    return scan


@app.get("/report/{scan_id}")
def download_report(scan_id: int):
    scan = database.get_scan_by_id(scan_id)
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found.")
    pdf_buffer = report_gen.generate_pdf_report(scan)
    return StreamingResponse(
        pdf_buffer,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=cyberguard_report_{scan_id}.pdf"},
    )