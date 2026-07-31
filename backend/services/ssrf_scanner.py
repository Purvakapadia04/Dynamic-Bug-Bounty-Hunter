import requests


def scan_ssrf(payloads):

    url = "http://127.0.0.1:8001/fetch"

    results = []

    vulnerability_found = False
    successful_payload = None

    for payload in payloads:

        payload = payload.strip()

        if not payload:
            continue

        # Remove numbering (1. 2. ...)
        if "." in payload:
            payload = payload.split(".", 1)[1].strip()

        # Remove Markdown backticks
        payload = payload.replace("`", "").strip()

        try:

            response = requests.get(

                url,

                params={

                    "url": payload

                },

                timeout=10

            )

            response_json = response.json()

            content = response_json.get("content", "")

            print("--------------------------------")
            print("Payload :", payload)
            print("Status  :", response.status_code)
            print("Response:")
            print(content)
            print("--------------------------------")

            internal_access = (

                "Running" in content
                or "Welcome to the Vulnerable Demo Application" in content

            )

            results.append({

                "payload": payload,

                "status_code": response.status_code,

                "internal_access": internal_access

            })

            if internal_access and not vulnerability_found:

                vulnerability_found = True
                successful_payload = payload

        except Exception as e:

            results.append({

                "payload": payload,

                "error": str(e)

            })

    return {

        "attack_type": "SSRF",

        "vulnerability_found": vulnerability_found,

        "successful_payload": successful_payload,

        "payloads_tested": len(results),

        "results": results

    }