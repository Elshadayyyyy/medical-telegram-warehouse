from fastapi import FastAPI
from typing import List
from . import database as db
from .schemas import Message, ImageDetection

app = FastAPI(title="Telegram Medical Analytics API")
messages_df = db.load_telegram_messages()
images_df = db.load_image_detections()

@app.get("/api/messages/top-products", response_model=List[str])
def top_products(limit: int = 10):
    from collections import Counter
    all_text = " ".join(messages_df['message_text'].dropna().tolist()).lower()
    words = all_text.split()
    most_common = [w for w, _ in Counter(words).most_common(limit)]
    return most_common

@app.get("/api/channels/{channel_name}/activity")
def channel_activity(channel_name: str):
    df = messages_df[messages_df['channel_name'] == channel_name]
    total_posts = len(df)
    avg_views = df['views'].mean() if not df['views'].isna().all() else 0
    return {"channel_name": channel_name, "total_posts": total_posts, "avg_views": avg_views}

@app.get("/api/search/messages", response_model=List[Message])
def search_messages(query: str, limit: int = 20):
    df = messages_df[messages_df['message_text'].str.contains(query, case=False, na=False)]
    return df.head(limit).to_dict(orient="records")

@app.get("/api/reports/visual-content")
def visual_content_stats():
    image_counts = messages_df.groupby("channel_name")["has_media"].sum().to_dict()
    return image_counts
