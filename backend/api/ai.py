from fastapi import APIRouter, Query
from backend.agents.attacker_agent import generate_attacks

router = APIRouter()


@router.get("/generate-attacks")
def generate_attack(attack_type: str = Query(..., description="Enter attack type")):

    attacks = generate_attacks(attack_type)

    return {
        "attack_type": attack_type,
        "attacks": attacks
    }