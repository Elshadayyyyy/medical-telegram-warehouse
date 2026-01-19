from telethon import TelegramClient
from dotenv import load_dotenv
import os

load_dotenv()

api_id = int(os.getenv("TELEGRAM_API_ID"))
api_hash = os.getenv("TELEGRAM_API_HASH")

client = TelegramClient("session", api_id, api_hash)

async def main():
    me = await client.get_me()
    print("Logged in as:", me.username or me.first_name)

with client:
    client.loop.run_until_complete(main())
