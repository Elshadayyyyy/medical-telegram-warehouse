from ultralytics import YOLO
import os
import json

IMAGE_DIR = "data/raw/images"
MODEL_PATH = "yolov8n.pt"
OUTPUT_FILE = "data/processed/image_detections.json"
os.makedirs("data/processed", exist_ok=True)

model = YOLO(MODEL_PATH)
all_results = []
for root, dirs, files in os.walk(IMAGE_DIR):
    for file in files:
        if file.lower().endswith((".jpg", ".png", ".jpeg")):
            path = os.path.join(root, file)
            print(f"Detecting: {path}")
            results = model(path)[0]
            detections = []
            for box in results.boxes:
                detections.append({
                    "class": results.names[int(box.cls[0])],
                    "confidence": float(box.conf[0])
                })
            all_results.append({
                "image_path": path,
                "detections": detections
            })

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(all_results, f, indent=2)
print("Detection saved to data/processed/image_detections.json")
