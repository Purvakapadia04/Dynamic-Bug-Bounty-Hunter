from fastapi import APIRouter, Query
from backend.services.scanner_service import scan_target

router = APIRouter()


@router.get("/scan-target")
def scan(url: str = Query(..., description="Enter target URL")):

    result = scan_target(url)

    return result