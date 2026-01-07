"""Unit tests for Message model."""

from datetime import datetime, timezone

import pytest

from flowstate.models.message import Message


class TestMessage:
    """Test cases for Message dataclass."""

    def test_message_creation_with_all_fields(self) -> None:
        """Test creating a message with all required fields."""
        message = Message(
            id="msg-001",
            content="Hello, world!",
            sender_id="user-001",
            timestamp=datetime(2026, 1, 7, 14, 30, 45, tzinfo=timezone.utc),
        )

        assert message.id == "msg-001"
        assert message.content == "Hello, world!"
        assert message.sender_id == "user-001"
        assert message.timestamp == datetime(2026, 1, 7, 14, 30, 45, tzinfo=timezone.utc)

    def test_message_content_preserved(self) -> None:
        """Test that message content is stored as-is."""
        content = "  Message with spaces  "
        message = Message(
            id="msg-001",
            content=content,
            sender_id="user-001",
            timestamp=datetime.now(timezone.utc),
        )
        assert message.content == content

    def test_message_is_frozen_dataclass(self) -> None:
        """Test that message attributes cannot be modified after creation."""
        message = Message(
            id="msg-001",
            content="Hello",
            sender_id="user-001",
            timestamp=datetime.now(timezone.utc),
        )

        with pytest.raises(AttributeError):
            message.content = "New content"  # type: ignore[misc]

    def test_message_equality(self) -> None:
        """Test that messages with same fields are equal."""
        timestamp = datetime(2026, 1, 7, 14, 30, 45, tzinfo=timezone.utc)
        msg1 = Message(
            id="msg-001", content="Hello", sender_id="user-001", timestamp=timestamp
        )
        msg2 = Message(
            id="msg-001", content="Hello", sender_id="user-001", timestamp=timestamp
        )

        assert msg1 == msg2

    def test_message_different_ids_not_equal(self) -> None:
        """Test that messages with different IDs are not equal."""
        timestamp = datetime.now(timezone.utc)
        msg1 = Message(
            id="msg-001", content="Hello", sender_id="user-001", timestamp=timestamp
        )
        msg2 = Message(
            id="msg-002", content="Hello", sender_id="user-001", timestamp=timestamp
        )

        assert msg1 != msg2
