"""Message model representing a chat message."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Message:
    """Represents a communication sent by a user.

    Attributes:
        id: Unique identifier (UUID format).
        content: Message text content.
        sender_id: Reference to the User who sent this message.
        timestamp: UTC timestamp when message was sent.
    """

    id: str
    content: str
    sender_id: str
    timestamp: datetime
