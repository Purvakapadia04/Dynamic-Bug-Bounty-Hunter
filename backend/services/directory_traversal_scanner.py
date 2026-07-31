import requests


def scan_directory_traversal(payloads):

    url = "http://127.0.0.1:8001/read"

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

        # Remove Markdown backticks
        payload = payload.replace("`", "").strip()

        try:

            response = requests.get(

                url,

                params={

                    "path": payload

                },

                timeout=10

            )

            content = response.text

            print("--------------------------------")
            print("Payload :", payload)
            print("Status  :", response.status_code)
            print("Response:")
            print(content)
            print("--------------------------------")

            sensitive_data = (

                "Administrator Password" in content
                or "Database Password" in content
                or "Internal Token" in content

            )

            results.append({

                "payload": payload,

                "status_code": response.status_code,

                "sensitive_file_accessed": sensitive_data

            })

            if sensitive_data and not vulnerability_found:

                vulnerability_found = True
                successful_payload = payload

        except Exception as e:

            results.append({

                "payload": payload,

                "error": str(e)

            })

    return {

        "attack_type": "Directory Traversal",

        "vulnerability_found": vulnerability_found,

        "successful_payload": successful_payload,

        "payloads_tested": len(results),

        "results": results

    }