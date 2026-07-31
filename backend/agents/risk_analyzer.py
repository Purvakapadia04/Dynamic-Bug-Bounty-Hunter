def analyze_risk(analysis: str) -> str:

    score = 0

    analysis = analysis.lower()

    # Critical Findings
    if "remote code execution" in analysis:
        score += 10

    if "command injection" in analysis:
        score += 10

    if "database exposure" in analysis:
        score += 10

    if "authentication bypass" in analysis:
        score += 10

    # High Findings
    if "xss" in analysis:
        score += 6

    if "cross site scripting" in analysis:
        score += 6

    if "prompt injection" in analysis:
        score += 6

    if "server information exposed" in analysis:
        score += 4

    # Medium Findings
    if "https is not enabled" in analysis:
        score += 3

    if "missing important security headers" in analysis:
        score += 3

    if "redirect" in analysis:
        score += 1

    # Final Decision
    if score >= 10:

        return (
            "Critical\n"
            "Multiple severe security vulnerabilities detected that could lead to complete system compromise."
        )

    elif score >= 6:

        return (
            "High\n"
            "High-impact vulnerabilities detected that require immediate attention."
        )

    elif score >= 3:

        return (
            "Medium\n"
            "Moderate security weaknesses were identified. Improvements are recommended."
        )

    else:

        return (
            "Low\n"
            "Only minor security issues were detected. Overall security posture is acceptable."
        )