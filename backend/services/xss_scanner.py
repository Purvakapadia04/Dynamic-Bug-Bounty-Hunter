import requests


def scan_xss(payloads):

    url = "http://127.0.0.1:8001/comment"

    results = []

    vulnerability_found = False
    successful_payload = None

    for payload in payloads:

        payload = payload.strip()

        if not payload:
            continue

        # Remove numbering like "1."
        if "." in payload:
            payload = payload.split(".", 1)[1].strip()

        try:

            response = requests.get(
                url,
                params={"comment": payload},
                timeout=10
            )

            print("\n--------------------------------")
            print("Payload :", payload)
            print("Status  :", response.status_code)
            print("Response:")
            print(response.text)
            print("--------------------------------\n")

            reflected = payload in response.text

            results.append({
                "payload": payload,
                "status_code": response.status_code,
                "reflected": reflected
            })

            if reflected and not vulnerability_found:

                vulnerability_found = True
                successful_payload = payload

        except Exception as e:

            results.append({
                "payload": payload,
                "error": str(e)
            })

    return {
        "attack_type": "XSS",
        "vulnerability_found": vulnerability_found,
        "successful_payload": successful_payload,
        "payloads_tested": len(results),
        "results": results
    }