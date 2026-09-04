from pydantic import BaseModel, Field
from datetime import datetime

class BaseEnvelope(BaseModel):
    """Generic Base Runtime Envelope"""
    ingest_timestamp: datetime = Field(default_factory=datetime.now)

