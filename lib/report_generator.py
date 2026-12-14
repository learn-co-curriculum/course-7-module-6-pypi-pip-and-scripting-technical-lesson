# TODO: This function should generate a CSV report named "report_YYYYMMDD.csv"
# It should contain a header row ["ID", "Status"]
# It should include at least one row of mock data

import csv
from datetime import date


def generate_csv_report():
    """Generate a CSV report and write mock content."""
    filename = f"report_{date.today():%Y%m%d}.csv"
    with open(filename, "w", newline="", encoding="utf-8") as report_file:
        writer = csv.writer(report_file)
        writer.writerow(["ID", "Status"])
        writer.writerow(["1", "Complete"])
