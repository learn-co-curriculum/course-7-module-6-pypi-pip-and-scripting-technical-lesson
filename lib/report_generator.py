# lib/report_generator.py
import csv
from datetime import datetime

def generate_csv_report():
    """
    Create a timestamped CSV report in the current working directory.
    Returns the filename (e.g., 'report_YYYYMMDD.csv').
    """
    filename = f"report_{datetime.now().strftime('%Y%m%d')}.csv"
    # newline="" prevents extra blank lines on some platforms when writing CSV
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        # Header
        writer.writerow(["ID", "Status"])
        # Mock data row(s)
        writer.writerow([1, "Complete"])

    print(f"Report saved as {filename}")
    return filename