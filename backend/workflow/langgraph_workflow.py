from typing import TypedDict

from langgraph.graph import StateGraph, END

# -------------------------
# AI Agents
# -------------------------

from backend.agents.attacker_agent import generate_attacks
from backend.agents.defender_agent import analyze_response
from backend.agents.risk_analyzer import analyze_risk
from backend.agents.patch_generator import generate_patch

# -------------------------
# Scanners
# -------------------------

from backend.services.scanner_service import scan_target
from backend.services.vulnerable_scanner import scan_login
from backend.services.xss_scanner import scan_xss
from backend.services.prompt_injection_scanner import scan_prompt_injection
from backend.services.command_injection_scanner import scan_command_injection
from backend.services.ssrf_scanner import scan_ssrf
from backend.services.lfi_scanner import scan_lfi
from backend.services.directory_traversal_scanner import scan_directory_traversal


class WorkflowState(TypedDict):

    target: str

    attack_type: str

    attacks: list          # Payload list used by scanners

    attacks_text: str      # Original payload text for database/dashboard

    scan_result: dict

    analysis: str

    risk: str

    patch: str


# --------------------------------------------------
# Attacker Agent
# --------------------------------------------------

def attacker_node(state: WorkflowState):

    print("\nRunning Attacker Agent...")

    attacks = generate_attacks(state["attack_type"])

    if isinstance(attacks, str):

        payload_list = []

        for line in attacks.splitlines():

            line = line.strip()

            if line:

                payload_list.append(line)

        state["attacks_text"] = attacks

    else:

        payload_list = attacks

        state["attacks_text"] = "\n".join(attacks)

    state["attacks"] = payload_list

    return state

# --------------------------------------------------
# Scanner Agent
# --------------------------------------------------

def scanner_node(state: WorkflowState):

    print("\nRunning Scanner Agent...")

    attack = state["attack_type"]

    target = state["target"]

    payloads = state["attacks"]

    # SQL Injection
    if (
        attack == "SQL Injection"
        and target == "http://127.0.0.1:8001/login"
    ):

        result = scan_login(payloads)

    # XSS
    elif (
        attack == "XSS"
        and target == "http://127.0.0.1:8001/comment"
    ):

        result = scan_xss(payloads)

    # Prompt Injection
    elif attack == "Prompt Injection":

        result = scan_prompt_injection(payloads)

    # Command Injection
    elif (
        attack == "Command Injection"
        and target == "http://127.0.0.1:8001/ping"
    ):

        result = scan_command_injection(payloads)

    # SSRF
    elif (
        attack == "SSRF"
        and target == "http://127.0.0.1:8001/fetch"
    ):

        result = scan_ssrf(payloads)

    # Local File Inclusion
    elif (
        attack == "Local File Inclusion"
        and target == "http://127.0.0.1:8001/read"
    ):

        result = scan_lfi(payloads)

    # Directory Traversal
    elif (
        attack == "Directory Traversal"
        and target == "http://127.0.0.1:8001/read"
    ):

        result = scan_directory_traversal(payloads)

    # Generic Scan / Fuzzing
    else:

        result = scan_target(target)

        state["scan_result"] = result

    return state


# --------------------------------------------------
# Defender Agent
# --------------------------------------------------

def defender_node(state: WorkflowState):

    print("\nRunning Defender Agent...")

    state["analysis"] = analyze_response(

        state["scan_result"]

    )

    return state


# --------------------------------------------------
# Risk Analyzer
# --------------------------------------------------

def risk_node(state: WorkflowState):

    print("\nRunning Risk Analyzer...")

    attack = state["attack_type"]

    if attack in [

        "SQL Injection",

        "Command Injection",

        "Directory Traversal"

    ]:

        state["risk"] = "Critical"

    elif attack in [

        "XSS",

        "SSRF",

        "Local File Inclusion"

    ]:

        state["risk"] = "High"

    elif attack == "Prompt Injection":

        state["risk"] = "Medium"

    elif attack == "Fuzzing":

        state["risk"] = "Low"

    else:

        state["risk"] = analyze_risk(

            state["analysis"]

        )

    return state


# --------------------------------------------------
# Patch Generator
# --------------------------------------------------

def patch_node(state: WorkflowState):

    print("\nRunning Patch Generator...")

    state["patch"] = generate_patch(

        state["analysis"]

    )

    return state


# --------------------------------------------------
# LangGraph
# --------------------------------------------------

graph = StateGraph(WorkflowState)

graph.add_node(

    "attacker",

    attacker_node

)

graph.add_node(

    "scanner",

    scanner_node

)

graph.add_node(

    "defender",

    defender_node

)

graph.add_node(

    "risk",

    risk_node

)

graph.add_node(

    "patch",

    patch_node

)

graph.set_entry_point("attacker")

graph.add_edge(

    "attacker",

    "scanner"

)

graph.add_edge(

    "scanner",

    "defender"

)

graph.add_edge(

    "defender",

    "risk"

)

graph.add_edge(

    "risk",

    "patch"

)

graph.add_edge(

    "patch",

    END

)

workflow = graph.compile()


def run_scan_workflow(target: str, attack_type: str):

    initial_state = {

        "target": target,

        "attack_type": attack_type,

        "attacks": [],

        "attacks_text": "",

        "scan_result": {},

        "analysis": "",

        "risk": "",

        "patch": ""

    }

    return workflow.invoke(initial_state)