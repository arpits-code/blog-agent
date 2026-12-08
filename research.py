from typing import List

from langchain_tavily import TavilySearch

from schemas import EvidenceItem
from state import State

MAX_EVIDENCE = 15  # keep the prompts for the next nodes small


def _tavily_search(query: str, max_results: int = 5) -> List[dict]:
    """Search one query and return a clean list of dicts."""
    tool = TavilySearch(max_results=max_results)
    response = tool.invoke({"query": query})

    results = response.get("results", []) if isinstance(response, dict) else response

    normalized: List[dict] = []
    for r in results or []:
        normalized.append(
            {
                "title": r.get("title") or "",
                "url": r.get("url") or "",
                "snippet": (r.get("content") or r.get("snippet") or "")[:300],
                "published_at": r.get("published_date") or r.get("published_at"),
                "source": r.get("source"),
            }
        )
    return normalized


def research_node(state: State) -> dict:
    queries = state.get("queries", []) or []

    raw_results: List[dict] = []
    for q in queries:
        try:
            raw_results.extend(_tavily_search(q, max_results=5))
        except Exception as e:
            print(f"Search failed for '{q}': {e}")  # one bad query must not stop the run

    # deduplicate by URL, skip items without a URL
    dedup = {}
    for r in raw_results:
        url = r["url"]
        if url and url not in dedup:
            dedup[url] = EvidenceItem(**r)

    evidence = list(dedup.values())[:MAX_EVIDENCE]
    return {"evidence": evidence}