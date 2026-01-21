from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Message(BaseModel):
    message_id: int
    channel_name: str
    message_date: datetime
    message_text: str
    views: Optional[int]
    forwards: Optional[int]
    has_media: Optional[bool]
    image_path: Optional[str]

class ImageDetection(BaseModel):
    image_path: str
    class_name: str
    confidence: float
