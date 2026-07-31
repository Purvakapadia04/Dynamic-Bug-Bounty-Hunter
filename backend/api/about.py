from fastapi import APIRouter

router = APIRouter()

@router.get("/about")
def about():
    return {
        "project": "Dynamic Bug Bounty Hunter",
        "version": "1.0.0",
        "developer": "Purva"
    }