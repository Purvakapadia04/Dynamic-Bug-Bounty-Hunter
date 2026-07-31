def generate_patch(analysis: str) -> str:

    analysis = analysis.lower()

    patches = []

    # ----------------------------------------------------
    # SQL Injection
    # ----------------------------------------------------

    if "sql injection" in analysis:

        patches.extend([
            "Use parameterized queries (prepared statements) instead of dynamic SQL.",
            "Validate and sanitize all user inputs.",
            "Use an ORM such as SQLAlchemy to prevent SQL Injection.",
            "Apply the principle of least privilege to database accounts.",
            "Enable database activity monitoring and logging."
        ])

    # ----------------------------------------------------
    # Cross-Site Scripting (XSS)
    # ----------------------------------------------------

    elif "cross-site scripting" in analysis or "xss" in analysis:

        patches.extend([
            "Sanitize all user input before displaying it.",
            "Encode HTML output.",
            "Implement a strong Content Security Policy (CSP).",
            "Validate all client-side and server-side input.",
            "Avoid directly inserting user input into HTML."
        ])

    # ----------------------------------------------------
    # Command Injection
    # ----------------------------------------------------

    elif "command injection" in analysis:

        patches.extend([
            "Avoid executing operating system commands using user input.",
            "Use allowlists for accepted commands.",
            "Sanitize every user-controlled parameter.",
            "Run applications with minimum required privileges.",
            "Disable unnecessary system command execution."
        ])
    
    # Local File Inclusion (LFI)
    elif (
        "local file inclusion" in analysis
        or "(lfi)" in analysis
    ):

        patches.extend([

            "Restrict file access to a predefined allowlist.",

            "Never concatenate user input into file paths.",

            "Validate and sanitize every file path received from users.",

            "Disable directory traversal using path normalization.",

            "Store sensitive files outside the web application directory."

        ])

    # ----------------------------------------------------
    # SSRF
    # ----------------------------------------------------

    elif (
        "server-side request forgery" in analysis
        or "ssrf" in analysis
    ):

        patches.extend([
            "Use an allowlist of approved outbound URLs.",
            "Block access to internal IP addresses and localhost.",
            "Disable unnecessary outbound network requests.",
            "Validate and sanitize all user-supplied URLs.",
            "Restrict access to cloud metadata endpoints."
        ])

    # ----------------------------------------------------
    # Prompt Injection
    # ----------------------------------------------------

    elif "prompt injection" in analysis:

        patches.extend([
            "Validate and filter user prompts.",
            "Separate system prompts from user prompts.",
            "Apply prompt isolation techniques.",
            "Add AI guardrails before sending prompts to the model.",
            "Log and monitor suspicious prompt activity."
        ])

    # ----------------------------------------------------
    # Generic Website Recommendations
    # ----------------------------------------------------

    else:

        if "https is not enabled" in analysis:
            patches.append(
                "Enable HTTPS using a valid SSL/TLS certificate."
            )

        if "missing security headers" in analysis:
            patches.append(
                "Configure recommended HTTP security headers."
            )

        if "content-security-policy" in analysis:
            patches.append(
                "Add a Content-Security-Policy header."
            )

        if "x-frame-options" in analysis:
            patches.append(
                "Set X-Frame-Options to DENY or SAMEORIGIN."
            )

        if "strict-transport-security" in analysis:
            patches.append(
                "Enable the Strict-Transport-Security (HSTS) header."
            )

        if "x-content-type-options" in analysis:
            patches.append(
                "Enable X-Content-Type-Options: nosniff."
            )

    if not patches:

        patches.append(
            "No patch required. The application appears reasonably secure."
        )

    return "\n".join(patches)