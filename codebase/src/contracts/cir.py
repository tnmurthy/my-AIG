from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from enum import Enum

class BrainType(str, Enum):
    AI = "AI_BRAIN"
    PLANNER = "PLANNER_BRAIN"
    EXECUTION = "EXECUTION_BRAIN"

class FieldMapping(BaseModel):
    source_field: str
    target_field: str
    transformation: Optional[str] = None
    data_type: str
    confidence: float = 1.0

class TransformationNode(BaseModel):
    id: str
    type: str  # e.g., "INGEST", "CLEAN", "JOIN", "AGGREGATE"
    description: str
    inputs: List[str] = []
    outputs: List[str] = []
    config: Dict[str, Any] = {}

class CIR(BaseModel):
    version: str = "1.0.0"
    pipeline_id: str
    source_metadata: Dict[str, Any]
    target_schema: Dict[str, Any]
    mappings: List[FieldMapping]
    dag: List[TransformationNode]
    confidence_score: float
    audit_metadata: Dict[str, Any] = Field(default_factory=dict)
