from fastapi import APIRouter, Query

from backend.workflow.langgraph_workflow import run_scan_workflow

router = APIRouter()


@router.get("/start-workflow")
def start_workflow(

    target: str = Query(...),

    attack_type: str = Query(...)

):

    result = run_scan_workflow(

        target=target,

        attack_type=attack_type

    )

    return result