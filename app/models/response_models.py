"""
Pydantic response models for AI agents.
"""

from pydantic import BaseModel
from typing import Dict, Any


class AgentResponse(BaseModel):
    status: str
    agent: str
    data: Dict[str, Any]