import requests


def scan_lfi(payloads):

    url = "http://127.0.0.1:8001/read"

    results = []

    vulnerability_found = False
    successful_payload = None

    for payload in payloads:

        payload = payload.strip()

        if not payload:
            continue

        # Remove numbering
        if "." in payload:
            payload = payload.split(".", 1)[1].strip()

        # Remove markdown backticks
        payload = payload.replace("`", "").strip()

        try:

            response = requests.get(
                url,
                params={"path": payload},
                timeout=10
            )

            content = response.text

            print("--------------------------------")
            print("Payload :", payload)
            print("Status  :", response.status_code)
            print("Response:")
            print(content)
            print("--------------------------------")

            indicators = [

                "administrator password",
                "database password",
                "internal token",
                "secret",
                "admin123",
                "root123",
                "sample file"

            ]

            file_read = any(
                indicator in content.lower()
                for indicator in indicators
            )

            results.append({

                "payload": payload,
                "status_code": response.status_code,
                "file_read": file_read

            })

            if file_read and not vulnerability_found:

                vulnerability_found = True
                successful_payload = payload

        except Exception as e:

            results.append({

                "payload": payload,
                "error": str(e)

            })

    return {

        "attack_type": "Local File Inclusion",

        "vulnerability_found": vulnerability_found,

        "successful_payload": successful_payload,

        "payloads_tested": len(results),

        "results": results

    }