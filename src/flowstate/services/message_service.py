"""Message service for handling chat operations."""

import uuid
from datetime import datetime, timezone
from enum import Enum

from flowstate.models.message import Message
from flowstate.models.session import Session
from flowstate.models.user import User
from flowstate.services.name_generator import generate_name


class InputResult(Enum):
    """Result of processing user input."""

    MESSAGE_SENT = "message_sent"
    QUIT_COMMAND = "quit_command"
    EMPTY_INPUT = "empty_input"


def create_session() -> Session:
    """Create a new chatroom session with a generated user.

    Returns:
        A new Session with one user (the current user) and no messages.
    """
    now = datetime.now(timezone.utc)

    # Generate user with anonymous name
    user = User(
        id=str(uuid.uuid4()),
        name=generate_name(),
        joined_at=now,
    )

    # Create session
    session = Session(
        id=str(uuid.uuid4()),
        users=[user],
        messages=[],
        started_at=now,
        current_user_id=user.id,
    )

    return session


def create_message(content: str, sender: User, session: Session) -> Message | None:
    """Create a message and add it to the session.

    Args:
        content: Raw message text from input.
        sender: User sending the message.
        session: Active session to store message in.

    Returns:
        Created Message if valid, None if rejected (empty content).
    """
    # Validate content
    if not content.strip():
        return None

    # Create message
    message = Message(
        id=str(uuid.uuid4()),
        content=content.strip(),
        sender_id=sender.id,
        timestamp=datetime.now(timezone.utc),
    )

    # Add to session
    session.add_message(message)

    return message


def format_message(message: Message, users: list[User]) -> str:
    """Format a message for display.

    Args:
        message: Message to format.
        users: List of users to resolve sender name.

    Returns:
        Formatted string like "[14:30] Swift Penguin: Hello!"
    """
    timestamp = message.timestamp.strftime("%H:%M")

    # Find sender name
    sender_name = "Unknown"
    for user in users:
        if user.id == message.sender_id:
            sender_name = user.name
            break

    return f"[{timestamp}] {sender_name}: {message.content}"


def handle_input(text: str, session: Session) -> InputResult:
    """Process input text and take appropriate action.

    Args:
        text: Raw input from input box.
        session: Active session.

    Returns:
        Result indicating what action was taken.
    """
    stripped = text.strip()

    if stripped == "/quit":
        return InputResult.QUIT_COMMAND

    if not stripped:
        return InputResult.EMPTY_INPUT

    # Get current user and create message
    current_user = session.get_current_user()
    if current_user:
        create_message(stripped, current_user, session)

    return InputResult.MESSAGE_SENT
