from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import json

from backend.models.scan_model import ScanRequest
from backend.models.scan import Scan
from backend.database.session import get_db

from backend.workflow.langgraph_workflow import run_scan_workflow

router = APIRouter()


# -------------------------------------------------
# Start Scan
# -------------------------------------------------

@router.post("/scan")
def start_scan(scan: ScanRequest, db: Session = Depends(get_db)):

    print(f"\nTARGET RECEIVED: {scan.target!r}")

    # -----------------------------
    # Run Complete LangGraph Workflow
    # -----------------------------

    result = run_scan_workflow(

        target=str(scan.target),

        attack_type=scan.attack_type

    )

    # -----------------------------
    # Save Scan
    # -----------------------------

    new_scan = Scan(

        target=result["target"],

        attack_type=result["attack_type"],

        attacks="\n".join(result["attacks"]),

        scan_result=json.dumps(

            result["scan_result"],

            indent=2

        ),

        analysis=result["analysis"],

        risk=result["risk"],

        patch=result["patch"],

        status="Completed"

    )

    db.add(new_scan)

    db.commit()

    db.refresh(new_scan)

    # -----------------------------
    # Return Response
    # -----------------------------

    return {

        "scan_id": new_scan.id,

        "target": new_scan.target,

        "attack_type": new_scan.attack_type,

        "attacks": result["attacks"],

        "scan_result": result["scan_result"],

        "analysis": result["analysis"],

        "risk": result["risk"],

        "patch": result["patch"]

    }


# -------------------------------------------------
# Get All Scans
# -------------------------------------------------

@router.get("/scans")
def get_all_scans(db: Session = Depends(get_db)):

    return db.query(Scan).all()


# -------------------------------------------------
# Delete Scan
# -------------------------------------------------

@router.delete("/scan/{scan_id}")
def delete_scan(

    scan_id: int,

    db: Session = Depends(get_db)

):

    scan = db.query(Scan).filter(

        Scan.id == scan_id

    ).first()

    if not scan:

        return {

            "message": "Scan not found."

        }

    db.delete(scan)

    db.commit()

    return {

        "message": "Scan deleted successfully."

    }