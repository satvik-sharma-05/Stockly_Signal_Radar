"""
Pydantic models for Signal Radar
"""
from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime
from enum import Enum


class MatchType(str, Enum):
    DIRECT = "direct"
    INDIRECT = "indirect"


class SignalStrength(str, Enum):
    VERY_HIGH = "Very high"
    HIGH = "High"
    MEDIUM_HIGH = "Medium-high"
    CONDITIONAL = "Conditional"
    LOW = "Low"


class Tier(str, Enum):
    HOT = "Hot"
    WARM = "Warm"
    WATCH = "Watch"


class ScanRequest(BaseModel):
    query: str = "material planner manufacturing"
    location: str = "United States"
    max_results: int = 50
    sources: List[str] = ["jobs", "sec"]


class Signal(BaseModel):
    signal_id: str
    name: str
    strength: SignalStrength
    weight: float
    keywords: List[str]
    stockly_modules: List[str]


class SignalMatch(BaseModel):
    company: str
    domain: Optional[str]
    signal_id: str
    signal_name: str
    strength: SignalStrength
    match_type: MatchType
    evidence_quote: str
    source_type: str
    source_url: str
    published_at: Optional[str]
    confidence: float
    reason: str
    stockly_alignment: List[str]


class CompanyResult(BaseModel):
    rank: int
    company: str
    domain: Optional[str]
    location: Optional[str]
    score: float
    tier: Tier
    num_signals: int
    top_signals: List[str]
    matched_modules: List[str]
    date_last_seen: str
    signals: List[SignalMatch] = []


class RunLog(BaseModel):
    timestamp: datetime
    sources_hit: List[str]
    documents_fetched: int
    matches_found: int
    errors: int
    llm_tokens_used: int
    estimated_cost: float


class Document(BaseModel):
    id: str
    source: str
    source_url: str
    title: str
    content: str
    company_name: Optional[str]
    location: Optional[str]
    published_at: Optional[str]
    metadata: Dict = {}
