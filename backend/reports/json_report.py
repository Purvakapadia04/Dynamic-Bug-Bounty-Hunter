def generate_json_report(scans):

    report = []

    for scan in scans:
        report.append({
            "id": scan.id,
            "target": scan.target,
            "attack_type": scan.attack_type,
            "risk": scan.risk.split("\n")[0],
            "status": scan.status,
            "created_at": scan.created_at
        })

    return report