"""Search indexer entry points."""


def index_document(doc_id: str, text: str) -> dict:
    tokens = [t.lower() for t in text.split() if t]
    return {"doc_id": doc_id, "tokens": tokens}
