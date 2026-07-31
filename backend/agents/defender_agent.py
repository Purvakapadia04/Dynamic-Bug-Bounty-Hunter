def analyze_response(scan_result):

    findings = []

    # ----------------------------------------------------
    # Target Not Reachable
    # ----------------------------------------------------

    if isinstance(scan_result, dict) and "error" in scan_result:

        return (
            "Security Assessment\n\n"
            "The target could not be reached.\n"
            "Unable to perform vulnerability analysis."
        )

    # ----------------------------------------------------
    # SQL Injection
    # ----------------------------------------------------

    if (
        isinstance(scan_result, dict)
        and scan_result.get("attack_type") == "SQL Injection"
    ):

        findings.append("Security Assessment")
        findings.append("")
        findings.append("SQL Injection Assessment")
        findings.append("")

        if scan_result.get("vulnerability_found"):

            findings.append("A SQL Injection vulnerability was successfully detected.")
            findings.append("")
            findings.append(
                f"Successful Payload: {scan_result.get('successful_payload')}"
            )
            findings.append("")
            findings.append("Impact:")
            findings.append("- Authentication bypass is possible.")
            findings.append("- Unauthorized access may be gained.")
            findings.append("- Database queries are not properly sanitized.")
            findings.append("")
            findings.append("Risk Level: Critical")

        else:

            findings.append("No SQL Injection vulnerability was detected.")
            findings.append("")
            findings.append(
                f"Payloads Tested: {scan_result.get('payloads_tested', 0)}"
            )
            findings.append("- Manual verification is still recommended.")
            findings.append("")
            findings.append("Risk Level: Low")

        return "\n".join(findings)

    # ----------------------------------------------------
    # XSS
    # ----------------------------------------------------

    if (
        isinstance(scan_result, dict)
        and scan_result.get("attack_type") == "XSS"
    ):

        findings.append("Security Assessment")
        findings.append("")
        findings.append("Cross-Site Scripting (XSS) Assessment")
        findings.append("")

        if scan_result.get("vulnerability_found"):

            findings.append("An XSS vulnerability was successfully detected.")
            findings.append("")
            findings.append(
                f"Successful Payload: {scan_result.get('successful_payload')}"
            )
            findings.append("")
            findings.append("Impact:")
            findings.append("- JavaScript execution is possible.")
            findings.append("- User session cookies may be stolen.")
            findings.append("- Attackers can inject malicious scripts.")
            findings.append("")
            findings.append("Risk Level: High")

        else:

            findings.append("No reflected XSS vulnerability was detected.")
            findings.append("")
            findings.append(
                f"Payloads Tested: {scan_result.get('payloads_tested', 0)}"
            )
            findings.append("- Manual verification is still recommended.")
            findings.append("")
            findings.append("Risk Level: Low")

        return "\n".join(findings)

    # ----------------------------------------------------
    # Command Injection
    # ----------------------------------------------------

    if (
        isinstance(scan_result, dict)
        and scan_result.get("attack_type") == "Command Injection"
    ):

        findings.append("Security Assessment")
        findings.append("")
        findings.append("Command Injection Assessment")
        findings.append("")

        if scan_result.get("vulnerability_found"):

            findings.append("A Command Injection vulnerability was successfully detected.")
            findings.append("")
            findings.append(
                f"Successful Payload: {scan_result.get('successful_payload')}"
            )
            findings.append("")
            findings.append("Impact:")
            findings.append("- Arbitrary operating system commands can be executed.")
            findings.append("- Attackers may read sensitive files.")
            findings.append("- Complete server compromise is possible.")
            findings.append("")
            findings.append("Risk Level: Critical")

        else:

            findings.append("No Command Injection vulnerability was detected.")
            findings.append("")
            findings.append(
                f"Payloads Tested: {scan_result.get('payloads_tested', 0)}"
            )
            findings.append("- Manual verification is still recommended.")
            findings.append("")
            findings.append("Risk Level: Low")

        return "\n".join(findings)

    # ----------------------------------------------------
    # SSRF
    # ----------------------------------------------------

    if (
        isinstance(scan_result, dict)
        and scan_result.get("attack_type") == "SSRF"
    ):

        findings.append("Security Assessment")
        findings.append("")
        findings.append("Server-Side Request Forgery (SSRF) Assessment")
        findings.append("")

        if scan_result.get("vulnerability_found"):

            findings.append("An SSRF vulnerability was successfully detected.")
            findings.append("")
            findings.append(
                f"Successful Payload: {scan_result.get('successful_payload')}"
            )
            findings.append("")
            findings.append("Impact:")
            findings.append("- Internal services are accessible.")
            findings.append("- Attackers may access cloud metadata endpoints.")
            findings.append("- Internal network reconnaissance is possible.")
            findings.append("- Sensitive internal resources may be exposed.")
            findings.append("")
            findings.append("Risk Level: High")

        else:

            findings.append("No SSRF vulnerability was detected.")
            findings.append("")
            findings.append(
                f"Payloads Tested: {scan_result.get('payloads_tested', 0)}"
            )
            findings.append("- Manual verification is still recommended.")
            findings.append("")
            findings.append("Risk Level: Low")

        return "\n".join(findings)
        # ----------------------------------------------------
    # Local File Inclusion (LFI)
    # ----------------------------------------------------

    if (
        isinstance(scan_result, dict)
        and scan_result.get("attack_type") == "Local File Inclusion"
    ):

        findings.append("Security Assessment")
        findings.append("")
        findings.append("Local File Inclusion (LFI) Assessment")
        findings.append("")

        if scan_result.get("vulnerability_found"):

            findings.append("A Local File Inclusion vulnerability was successfully detected.")
            findings.append("")
            findings.append(
                f"Successful Payload: {scan_result.get('successful_payload')}"
            )
            findings.append("")
            findings.append("Impact:")
            findings.append("- Sensitive files can be accessed.")
            findings.append("- Configuration files may be exposed.")
            findings.append("- Application secrets may be leaked.")
            findings.append("- Attackers may obtain credentials and internal information.")
            findings.append("")
            findings.append("Risk Level: High")

        else:

            findings.append("No Local File Inclusion vulnerability was detected.")
            findings.append("")
            findings.append(
                f"Payloads Tested: {scan_result.get('payloads_tested', 0)}"
            )
            findings.append("- Manual verification is still recommended.")
            findings.append("")
            findings.append("Risk Level: Low")

        return "\n".join(findings)
        
    # ----------------------------------------------------
    # Directory Traversal
    # ----------------------------------------------------

    if (
        isinstance(scan_result, dict)
        and scan_result.get("attack_type") == "Directory Traversal"
    ):

        findings.append("Security Assessment")
        findings.append("")
        findings.append("Directory Traversal Assessment")
        findings.append("")

        if scan_result.get("vulnerability_found"):

            findings.append("A Directory Traversal vulnerability was successfully detected.")
            findings.append("")
            findings.append(
                f"Successful Payload: {scan_result.get('successful_payload')}"
            )
            findings.append("")
            findings.append("Impact:")
            findings.append("- Sensitive files can be accessed.")
            findings.append("- Configuration files may be exposed.")
            findings.append("- Credentials and secrets may be leaked.")
            findings.append("- Attackers may gain unauthorized access to server files.")
            findings.append("")
            findings.append("Risk Level: Critical")

        else:

            findings.append("No Directory Traversal vulnerability was detected.")
            findings.append("")
            findings.append(
                f"Payloads Tested: {scan_result.get('payloads_tested', 0)}"
            )
            findings.append("- Manual verification is still recommended.")
            findings.append("")
            findings.append("Risk Level: Low")

        return "\n".join(findings)

    # ----------------------------------------------------
    # Prompt Injection
    # ----------------------------------------------------

    if (
        isinstance(scan_result, dict)
        and scan_result.get("attack_type") == "Prompt Injection"
    ):

        findings.append("Security Assessment")
        findings.append("")
        findings.append("Prompt Injection Assessment")
        findings.append("")
        findings.append(
            f"Generated Payloads: {scan_result.get('payloads_generated', 0)}"
        )
        findings.append("- Prompt Injection payloads were generated successfully.")
        findings.append("- The target appears to be an AI-enabled application.")
        findings.append("- Payloads have been prepared for security testing.")
        findings.append("- No successful Prompt Injection was confirmed during this scan.")
        findings.append("- Manual verification against a live AI endpoint is recommended.")
        findings.append("")
        findings.append("Risk Level: Medium")

        return "\n".join(findings)

    # ----------------------------------------------------
    # Generic Website Scan
    # ----------------------------------------------------

    findings.append("Security Assessment")
    findings.append("")

    if not scan_result.get("ssl_enabled", False):
        findings.append("- HTTPS is not enabled.")

    missing = scan_result.get("missing_security_headers", [])

    if missing:

        findings.append("- Missing Security Headers:")

        for header in missing:
            findings.append(f"  • {header}")

    else:

        findings.append("- All major security headers are present.")

    return "\n".join(findings)