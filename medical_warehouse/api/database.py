import pandas as pd
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2] 
TELEGRAM_CSV = BASE_DIR / "data" / "csv_output" / "telegram_messages.csv"
IMAGE_CSV = BASE_DIR / "data" / "processed" / "image_detections.csv"

def load_telegram_messages():
    if not TELEGRAM_CSV.exists():
        raise FileNotFoundError(f"CSV not found at {TELEGRAM_CSV}")
    df = pd.read_csv(TELEGRAM_CSV)
    df['message_date'] = pd.to_datetime(df['message_date'])
    return df

def load_image_detections():
    if not IMAGE_CSV.exists():
        raise FileNotFoundError(f"CSV not found at {IMAGE_CSV}")
    df = pd.read_csv(IMAGE_CSV)
    return df
