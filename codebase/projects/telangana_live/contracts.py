from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class GoldRate(BaseModel):
    """Example Runtime Envelope for Gold Rates"""
    date: datetime
    city: str
    price_22k: float = Field(gt=0)
    price_24k: float = Field(gt=0)
    source: str
    ingest_timestamp: datetime = Field(default_factory=datetime.now)

class MetroCrowd(BaseModel):
    """Example Runtime Envelope for Metro Crowd Meter"""
    station: str
    line: str
    crowd_level: int = Field(ge=0, le=100)  # 0-100%
    status: str
    last_updated: datetime
    ingest_timestamp: datetime = Field(default_factory=datetime.now)
