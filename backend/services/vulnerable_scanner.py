import requests


def scan_login(payloads):

    url = "http://127.0.0.1:8001/login"

    results = []

    successful_payload = None
    vulnerability_found = False

    for payload in payloads:

        payload = payload.strip()

        if not payload:
            continue

        # Remove numbering like "1.", "2.", etc.
        if "." in payload:
            payload = payload.split(".", 1)[1].strip()

        data = {
            "username": payload,
            "password": "anything"
        }

        try:

            response = requests.post(
                url,
                data=data,
                timeout=10
            )

            try:
                response_json = response.json()
            except Exception:
                response_json = {
                    "message": response.text
                }

            attack_success = (
                response_json.get("vulnerability") is not None
            )

            result = {

                "payload": payload,

                "status_code": response.status_code,

                "response": response_json,

                "success": attack_success

            }

            results.append(result)

            if attack_success and not vulnerability_found:

                vulnerability_found = True

                successful_payload = payload

                # Stop testing once vulnerability is confirmed
                break

        except Exception as e:

            results.append({

                "payload": payload,

                "error": str(e),

                "success": False

            })

    return {

        "vulnerability_found": vulnerability_found,

        "successful_payload": successful_payload,

        "total_payloads_tested": len(results),

        "results": results

    }