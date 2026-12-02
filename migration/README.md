# Service Extraction Programme

`extraction_plan.yaml` is the single source of truth for the extraction.
Each service entry names its owning team, the branch it should ship from, the
files that must exist before it can be extracted, and any other services it
depends on.

Extraction itself is mechanical: take the service directory from `main`,
re-root it at the branch root, and bring the shared helper tree along.
