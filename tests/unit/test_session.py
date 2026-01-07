"""Unit tests for Session model."""

from datetime import datetime, timezone

import pytest

from flowstate.models.message import Message
from flowstate.models.session import Session
from flowstate.models.user import User


class TestSession:
    """Test cases for Session dataclass."""

    def test_session_creation_with_all_fields(self) -> None:
        """Test creating a session with all required fields."""
        user = User(
            id="user-001",
            name="Swift Penguin",
            joined_at=datetime(2026, 1, 7, 14, 30, 0, tzinfo=timezone.utc),
        )
        session = Session(
            id="session-001",
            users=[user],
            messages=[],
            started_at=datetime(2026, 1, 7, 14, 30, 0, tzinfo=timezone.utc),
            current_user_id="user-001",
        )

        assert session.id == "session-001"
        assert len(session.users) == 1
        assert session.users[0] == user
        assert session.messages == []
        assert session.current_user_id == "user-001"

    def test_session_get_current_user(self) -> None:
        """Test retrieving the current user from session."""
        user = User(
            id="user-001",
            name="Swift Penguin",
            joined_at=datetime.now(timezone.utc),
        )
        session = Session(
            id="session-001",
            users=[user],
            messages=[],
            started_at=datetime.now(timezone.utc),
            current_user_id="user-001",
        )

        current_user = session.get_current_user()
        assert current_user == user

    def test_session_get_current_user_not_found(self) -> None:
        """Test that None is returned when current user ID doesn't match."""
        user = User(
            id="user-001",
            name="Swift Penguin",
            joined_at=datetime.now(timezone.utc),
        )
        session = Session(
            id="session-001",
            users=[user],
            messages=[],
            started_at=datetime.now(timezone.utc),
            current_user_id="nonexistent-id",
        )

        assert session.get_current_user() is None

    def test_session_add_message(self) -> None:
        """Test adding a message to the session."""
        user = User(
            id="user-001",
            name="Swift Penguin",
            joined_at=datetime.now(timezone.utc),
        )
        session = Session(
            id="session-001",
            users=[user],
            messages=[],
            started_at=datetime.now(timezone.utc),
            current_user_id="user-001",
        )
        message = Message(
            id="msg-001",
            content="Hello",
            sender_id="user-001",
            timestamp=datetime.now(timezone.utc),
        )

        session.add_message(message)

        assert len(session.messages) == 1
        assert session.messages[0] == message

    def test_session_get_user_by_id(self) -> None:
        """Test retrieving a user by ID."""
        user1 = User(
            id="user-001",
            name="Swift Penguin",
            joined_at=datetime.now(timezone.utc),
        )
        user2 = User(
            id="user-002",
            name="Brave Otter",
            joined_at=datetime.now(timezone.utc),
        )
        session = Session(
            id="session-001",
            users=[user1, user2],
            messages=[],
            started_at=datetime.now(timezone.utc),
            current_user_id="user-001",
        )

        assert session.get_user_by_id("user-001") == user1
        assert session.get_user_by_id("user-002") == user2
        assert session.get_user_by_id("nonexistent") is None

    def test_messages_maintain_chronological_order(self) -> None:
        """Test that messages maintain chronological order."""
        user = User(
            id="user-001",
            name="Swift Penguin",
            joined_at=datetime.now(timezone.utc),
        )
        session = Session(
            id="session-001",
            users=[user],
            messages=[],
            started_at=datetime.now(timezone.utc),
            current_user_id="user-001",
        )

        # Add messages in order
        msg1 = Message(
            id="msg-001",
            content="First",
            sender_id="user-001",
            timestamp=datetime(2026, 1, 7, 14, 30, 0, tzinfo=timezone.utc),
        )
        msg2 = Message(
            id="msg-002",
            content="Second",
            sender_id="user-001",
            timestamp=datetime(2026, 1, 7, 14, 31, 0, tzinfo=timezone.utc),
        )
        msg3 = Message(
            id="msg-003",
            content="Third",
            sender_id="user-001",
            timestamp=datetime(2026, 1, 7, 14, 32, 0, tzinfo=timezone.utc),
        )

        session.add_message(msg1)
        session.add_message(msg2)
        session.add_message(msg3)

        # Verify order
        assert session.messages[0].content == "First"
        assert session.messages[1].content == "Second"
        assert session.messages[2].content == "Third"
