import csv
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent

config = {}

for line in (ROOT / "config/robot.conf").read_text(
    encoding="utf-8"
).splitlines():
    line = line.strip()

    if not line or line.startswith("#"):
        continue

    key, value = line.split("=", 1)
    config[key.strip()] = value.strip()

robot = os.environ.get(
    "ROBOT_NAME",
    config.get("ROBOT_NAME", "robot01"),
)

threshold = float(config["WARNING_DISTANCE_M"])
interval = config["SENSOR_INTERVAL_SEC"]

print(
    f"CONFIG robot={robot} "
    f"warning_distance_m={threshold} "
    f"sensor_interval_sec={interval}"
)

sample_count = 0
warn_count = 0

with (ROOT / "data/sensor_data.csv").open(
    encoding="utf-8", newline=""
) as file:
    for row in csv.DictReader(file):
        distance = float(row["distance_m"])
        warning = distance < threshold

        sample_count += 1
        if warning:
            warn_count += 1

        level = "WARN" if warning else "INFO"

        print(
            f"{level} timestamp={row['timestamp']} "
            f"distance_m={distance:.2f}"
        )

print(f"SUMMARY samples={sample_count} warnings={warn_count}")
