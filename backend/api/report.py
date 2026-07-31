from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.scan import Scan
from backend.reports.json_report import generate_json_report
from backend.reports.csv_report import generate_csv_report
from backend.reports.pdf_report import generate_pdf_report

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/")
def report_home():
    return {
        "message": "Report API is working!"
    }


@router.get("/json")
def get_json_report(db: Session = Depends(get_db)):

    scans = db.query(Scan).all()

    return generate_json_report(scans)


@router.get("/csv")
def get_csv_report(db: Session = Depends(get_db)):

    scans = db.query(Scan).all()

    filename = "scan_report.csv"

    generate_csv_report(scans, filename)

    return FileResponse(
        path=filename,
        filename=filename,
        media_type="text/csv"
    )


@router.get("/pdf/{scan_id}")
def get_pdf_report(scan_id: int, db: Session = Depends(get_db)):

    scan = db.query(Scan).filter(Scan.id == scan_id).first()

    if not scan:
        return {"message": "Scan not found"}

    filename = "scan_report.pdf"

    generate_pdf_report([scan], filename)

    return FileResponse(
        path=filename,
        filename=filename,
        media_type="application/pdf"
    )