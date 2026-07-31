import csv


def generate_csv_report(scans, filename):

    with open(filename, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "ID",
            "Target",
            "Attack Type",
            "Risk",
            "Status",
            "Created At"
        ])

        for scan in scans:
            writer.writerow([
                scan.id,
                scan.target,
                scan.attack_type,
                scan.risk.split("\n")[0],
                scan.status,
                scan.created_at.strftime("%Y-%m-%d %H:%M:%S")
            ])