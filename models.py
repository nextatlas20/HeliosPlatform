"""Identity domain models."""

from dataclasses import dataclass, field


@dataclass
class User:
    user_id: str
    email: str
    scopes: list[str] = field(default_factory=list)


@dataclass
class Session:
    session_id: str
    user_id: str
    scopes: list[str] = field(default_factory=list)
