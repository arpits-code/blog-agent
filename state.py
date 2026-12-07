import operator
from typing import TypedDict, List, Optional, Annotated

from schemas import EvidenceItem, Plan


class State(TypedDict):
    topic: str

    # routing and research
    mode: str
    needs_research: bool
    queries: List[str]
    evidence: List[EvidenceItem]
    plan: Optional[Plan]

    # workers
    sections: Annotated[List[tuple[int, str]], operator.add]  # (task_id, section_text)
    final: str