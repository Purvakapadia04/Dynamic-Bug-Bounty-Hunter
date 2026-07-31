def calculate_dashboard_stats(scans):

    total = len(scans)
    critical = sum(1 for scan in scans if "Critical" in scan.risk)
    high = sum(1 for scan in scans if "High" in scan.risk)
    medium = sum(1 for scan in scans if "Medium" in scan.risk)
    low = sum(1 for scan in scans if "Low" in scan.risk)

    return {
        "total": total,
        "critical": critical,
        "high": high,
        "medium": medium,
        "low": low
    }