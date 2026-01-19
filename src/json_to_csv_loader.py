import os
import json
import csv
from pathlib import Path
from datetime import datetime

json_base_path = Path("data/raw/telegram_messages")
csv_output_path = Path("data/csv_output")
csv_output_path.mkdir(parents=True, exist_ok=True)
all_records = []
for json_file in json_base_path.rglob("*.json"):
    with open(json_file, "r", encoding="utf-8") as f:
        messages = json.load(f)
        for msg in messages:
            raw_date = msg.get("message_date")
            try:
                parsed_date = datetime.fromisoformat(raw_date).strftime("%Y-%m-%d %H:%M:%S")
            except Exception:
                parsed_date = raw_date

            all_records.append({
                "message_id": msg.get("message_id"),
                "channel_name": msg.get("channel_name"),
                "message_date": parsed_date,
                "message_text": msg.get("message_text"),
                "views": msg.get("views"),
                "forwards": msg.get("forwards"),
                "has_media": msg.get("has_media"),
                "image_path": msg.get("image_path"),
            })
if all_records:
    csv_file = csv_output_path / "telegram_messages.csv"
    with open(csv_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=all_records[0].keys())
        writer.writeheader()
        writer.writerows(all_records)
    print(f"CSV created: {csv_file}, {len(all_records)} records")
else:
    print("No records found to convert.")
