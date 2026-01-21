from ultralytics import YOLO
import os
import psycopg2
import json

model = YOLO("yolov8n.pt")
IMAGE_DIR = "data/raw/images"
conn = psycopg2.connect(
    host="...",
    dbname="...",
    user="...",
    password="..."
)
cur = conn.cursor()
for root, _, files in os.walk(IMAGE_DIR):
    for file in files:
        if file.endswith(".jpg"):
            path = os.path.join(root, file)
            results = model(path)
            detections = []
            for r in results:
                for box in r.boxes:
                    detections.append({
                        "class": r.names[int(box.cls)],
                        "confidence": float(box.conf)
                    })
            cur.execute("""
                INSERT INTO raw.image_detections (image_path, detections)
                VALUES (%s, %s)
            """, (path, json.dumps(detections)))
conn.commit()
cur.close()
conn.close()
