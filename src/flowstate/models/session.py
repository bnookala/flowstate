"""Session model representing an active chatroom instance."""

from dataclasses import dataclass, field
from datetime import datetime

from flowstate.models.message import Message
from flowstate.models.user import User


@dataclass
class Session:
    """Represents an active chatroom instance.

    Acts as the root aggregate containing users and messages.

    Attributes:
        id: Unique identifier (UUID format).
        users: List of participants in the session.
        messages: Message history, ordered by timestamp ascending.
        started_at: UTC timestamp when session was created.
        current_user_id: ID of the local user.
    """

    id: str
    users: list[User] = field(default_factory=list)
    messages: list[Message] = field(default_factory=list)
    started_at: datetime = field(default_factory=datetime.now)
    current_user_id: str = ""

    def get_current_user(self) -> User | None:
        """Get the current local user.

        Returns:
            The User object for the current user, or None if not found.
        """
        return self.get_user_by_id(self.current_user_id)

    def get_user_by_id(self, user_id: str) -> User | None:
        """Find a user by their ID.

        Args:
            user_id: The ID of the user to find.

        Returns:
            The User object if found, None otherwise.
        """
        for user in self.users:
            if user.id == user_id:
                return user
        return None

    def add_message(self, message: Message) -> None:
        """Add a message to the session.

        Messages are stored in chronological order.

        Args:
            message: The message to add.
        """
        self.messages.append(message)
