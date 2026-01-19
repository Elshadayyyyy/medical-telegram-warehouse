import os
import json
import logging
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from telethon import TelegramClient
load_dotenv()
api_id = int(os.getenv("TELEGRAM_API_ID"))
api_hash = os.getenv("TELEGRAM_API_HASH")
Path("logs").mkdir(exist_ok=True)
logging.basicConfig(
    filename="logs/scraper.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
client = TelegramClient("session", api_id, api_hash)
CHANNELS = {
    "tikvahpharma": "https://t.me/tikvahpharma",
    "chemed": "https://t.me/CheMed123",
    "lobelia_cosmetics": "https://t.me/lobelia4cosmetics",
}
async def scrape_channel(channel_name, channel_url, limit=200):
    logging.info(f"Start scraping {channel_name} at {datetime.utcnow().isoformat()}")
    messages_data = []
    async for message in client.iter_messages(channel_url, limit=limit):
        data = {
            "message_id": message.id,
            "channel_name": channel_name,
            "message_date": message.date.isoformat() if message.date else None,
            "message_text": message.text,
            "views": message.views,
            "forwards": message.forwards,
            "has_media": bool(message.media),
        }
        if message.photo:
            image_dir = Path(f"data/raw/images/{channel_name}")
            image_dir.mkdir(parents=True, exist_ok=True)
            image_path = image_dir / f"{message.id}.jpg"
            await message.download_media(file=image_path)
            data["image_path"] = str(image_path)
            logging.info(f"Downloaded image for message {message.id} from {channel_name}")
        else:
            data["image_path"] = None
        messages_data.append(data)
        logging.info(f"Scraped message {message.id} from {channel_name}")
    logging.info(f"Finished scraping {channel_name}, {len(messages_data)} messages saved")
    return messages_data
async def main():
    today = datetime.utcnow().strftime("%Y-%m-%d")
    base_path = Path(f"data/raw/telegram_messages/{today}")
    base_path.mkdir(parents=True, exist_ok=True)
    for name, url in CHANNELS.items():
        try:
            data = await scrape_channel(name, url)
            file_path = base_path / f"{name}.json"
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            logging.info(f"Saved {len(data)} messages for {name} to {file_path}")
        except Exception as e:
            logging.error(f"Error scraping {name}: {e}")
with client:
    client.loop.run_until_complete(main())
