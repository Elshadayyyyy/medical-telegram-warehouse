import json
import csv

INPUT = "data/processed/image_detections.json"
OUTPUT = "data/processed/image_detections.csv"
with open(INPUT, "r", encoding="utf-8") as f:
    data = json.load(f)
with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["image_path", "class", "confidence"])
    for row in data:
        for det in row["detections"]:
            writer.writerow([row["image_path"], det["class"], det["confidence"]])
print("CSV created:", OUTPUT)
