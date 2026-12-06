from typing import List, Optional, Literal
from pydantic import BaseModel, Field


class Task(BaseModel):
    """One section of the blog."""
    id: int
    title: str
    goal: str = Field(
        ...,
        description="One sentence: what the reader should understand after this section.",
    )
    bullets: List[str] = Field(
        ...,
        min_length=3,
        max_length=6,
        description="3 to 6 concrete, non-overlapping subpoints to cover.",
    )
    target_words: int = Field(..., description="Target word count (120 to 550).")
    tags: List[str] = Field(default_factory=list)
    requires_research: bool = False
    requires_citations: bool = False
    requires_code: bool = False


class Plan(BaseModel):
    """The full blog plan made by the orchestrator."""
    blog_title: str
    audience: str
    tone: str
    blog_kind: Literal[
        "explainer", "tutorial", "news_roundup", "comparison", "system_design"
    ] = "explainer"
    constraints: List[str] = Field(default_factory=list)
    tasks: List[Task]


class EvidenceItem(BaseModel):
    """One web source found by Tavily."""
    title: str
    url: str
    published_at: Optional[str] = None
    snippet: Optional[str] = None
    source: Optional[str] = None


class EvidencePack(BaseModel):
    """A list of web sources."""
    evidence: List[EvidenceItem] = Field(default_factory=list)


class RouterDecision(BaseModel):
    """The router's answer: is web research needed?"""
    needs_research: bool
    mode: Literal["closed_book", "hybrid", "open_book"]
    queries: List[str] = Field(default_factory=list)