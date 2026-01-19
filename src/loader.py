import os
import json
from pathlib import Path
import psycopg2
from psycopg2.extras import execute_values
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
DB_HOST = "db.caatdrkrmnaonvnstwyh.supabase.co"
DB_PORT = 5432
DB_NAME = "postgres"
DB_USER = "postgres"
DB_PASSWORD = os.getenv("SUPABASE_DATABASE_URL_PASSWORD") 
try:
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        sslmode="require" 
    )
    cursor = conn.cursor()
    print("Connected to Supabase Postgres!")
except Exception as e:
    print(f"Failed to connect to database: {e}")
    exit(1)
today = datetime.utcnow().strftime("%Y-%m-%d")
json_base_path = Path(f"data/raw/telegram_messages/{today}")
if not json_base_path.exists():
    print(f"Path {json_base_path} does not exist!")
    exit(1)
for json_file in json_base_path.glob("*.json"):
    channel_name = json_file.stem
    with open(json_file, "r", encoding="utf-8") as f:
        messages = json.load(f)
        for msg in messages:
            try:
                cursor.execute("""
                    INSERT INTO raw_telegram_messages (
                        message_id,
                        channel_name,
                        message_date,
                        message_text,
                        views,
                        forwards,
                        has_media,
                        image_path
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    ON CONFLICT (message_id) DO NOTHING;
                """, (
                    msg.get("message_id"),
                    msg.get("channel_name", channel_name),
                    msg.get("message_date"),
                    msg.get("message_text"),
                    msg.get("views", 0),
                    msg.get("forwards", 0),
                    msg.get("has_media", False),
                    msg.get("image_path")
                ))
            except Exception as e:
                print(f"Error inserting message {msg.get('message_id')}: {e}")
conn.commit()
cursor.close()
conn.close()
print("All messages loaded into raw_telegram_messages!")
