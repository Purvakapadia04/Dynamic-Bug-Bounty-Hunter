from fastapi import APIRouter

from backend.workflow.langgraph_workflow import workflow

router = APIRouter()


@router.get("/langgraph-test")
def test_langgraph():

    result = workflow.invoke(
        {
            "target": "https://www.google.com",
            "attack_type": "SQL Injection",
            "attacks": "",
            "scan_result": {},
            "analysis": "",
            "risk": "",
            "patch": ""
        }
    )

    return result