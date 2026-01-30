from pydantic import BaseModel
from typing import List, Optional

class KeywordData(BaseModel):
    keyword: str
    search_volume: str
    competition: str
    relevance: int

class HashtagData(BaseModel):
    tag: str
    post_count: str

class SEORequest(BaseModel):
    content: str

class SEOResponse(BaseModel):
    core_keywords: List[KeywordData]
    related_phrases: List[str]
    viral_hashtags: List[HashtagData]
    strategy_tips: List[str]
    target_audience: str
    error: Optional[str] = None
