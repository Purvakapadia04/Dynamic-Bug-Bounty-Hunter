from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.database.session import get_db
from backend.models.scan import Scan

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


def format_scan(scan):
    return {
        "id": scan.id,
        "target": scan.target,
        "attack_type": scan.attack_type,
        "risk": scan.risk.split("\n")[0],
        "status": scan.status,
        "created_at": scan.created_at
    }


@router.get("/stats")
def get_dashboard_stats(db: Session = Depends(get_db)):

    total_scans = db.query(Scan).count()

    critical = db.query(Scan).filter(Scan.risk.contains("Critical")).count()
    high = db.query(Scan).filter(Scan.risk.contains("High")).count()
    medium = db.query(Scan).filter(Scan.risk.contains("Medium")).count()
    low = db.query(Scan).filter(Scan.risk.contains("Low")).count()

    return {
        "total_scans": total_scans,
        "critical": critical,
        "high": high,
        "medium": medium,
        "low": low
    }


@router.get("/recent")
def get_recent_scans(db: Session = Depends(get_db)):

    scans = (
        db.query(Scan)
        .order_by(Scan.created_at.desc())
        .limit(5)
        .all()
    )

    return [format_scan(scan) for scan in scans]


@router.get("/search")
def search_scans(target: str, db: Session = Depends(get_db)):

    scans = (
        db.query(Scan)
        .filter(Scan.target.contains(target))
        .all()
    )

    return [format_scan(scan) for scan in scans]


@router.get("/filter")
def filter_scans(risk: str, db: Session = Depends(get_db)):

    scans = (
        db.query(Scan)
        .filter(Scan.risk.contains(risk))
        .all()
    )

    return [format_scan(scan) for scan in scans]