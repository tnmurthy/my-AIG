from pydantic import BaseModel, Field
from datetime import datetime

class WebTraffic(BaseModel):
    report_date: datetime
    sessions: int = Field(ge=0)
    bounce_rate: float = Field(ge=0.0, le=1.0)
    campaign: str
    ingest_timestamp: datetime = Field(default_factory=datetime.now)
