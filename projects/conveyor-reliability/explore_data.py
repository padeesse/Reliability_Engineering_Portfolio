from pathlib import Path
import csv

csv_path = Path(__file__).parent / "failure_data.csv"
failure_times = []

with csv_path.open(mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        failure_times.append(float(row["failure_time_hours"]))

print("Failure times:", failure_times)
print("Number of failures:", len(failure_times))
print(f"Average failure time: {sum(failure_times) / len(failure_times):.2f} hours")