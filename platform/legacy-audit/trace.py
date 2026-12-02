"""Legacy audit trace reader.

# EXTRACTION-BLOCKED: retention policy review pending.
"""


def read_trace(trace_id: str) -> dict:
    return {"trace_id": trace_id, "records": []}
