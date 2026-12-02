"""Ranking heuristics for search results."""


def rank(query: str, hits: list[dict]) -> list[dict]:
    query_terms = set(query.lower().split())
    return sorted(
        hits,
        key=lambda h: len(query_terms.intersection(h.get("tokens", []))),
        reverse=True,
    )
