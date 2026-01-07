"""User model representing a chatroom participant."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class User:
    """Represents a participant in the chatroom session.

    Attributes:
        id: Unique identifier (UUID format).
        name: Anonymous display name in format "Adjective Animal".
        joined_at: UTC timestamp when user joined the session.
    """

    id: str
    name: str
    joined_at: datetime
