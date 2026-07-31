import time
import requests


def scan_target(url: str):

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 "
            "(KHTML, like Gecko) "
            "Chrome/138.0 Safari/537.36"
        )
    }

    try:

        start = time.time()

        response = requests.get(
    url,
    headers=headers,
    timeout=10,
    allow_redirects=True
)

        end = time.time()

        response_time = round(end - start, 2)

        security_headers = [
            "Content-Security-Policy",
            "X-Frame-Options",
            "X-Content-Type-Options",
            "Strict-Transport-Security",
            "Referrer-Policy",
            "Permissions-Policy"
        ]

        missing_headers = []

        for header in security_headers:

            if header not in response.headers:

                missing_headers.append(header)

        return {

            "status_code": response.status_code,

            "response_time": f"{response_time} sec",

            "server": response.headers.get(
                "Server",
                "Unknown"
            ),

            "content_type": response.headers.get(
                "Content-Type",
                "Unknown"
            ),
            "ssl_enabled": url.startswith("https://"),

"ssl_status": (
    "Secure (HTTPS)"
    if url.startswith("https://")
    else "Not Secure (HTTP)"
),
"redirected": response.history != [],

"final_url": response.url,
            "missing_security_headers": missing_headers,

            "response_length": len(response.text),

            "content": response.text[:500]

        }

    except Exception as e:

        return {

            "error": str(e)

        }