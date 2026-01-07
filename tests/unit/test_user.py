"""Unit tests for User model."""

from datetime import datetime, timezone

import pytest

from flowstate.models.user import User


class TestUser:
    """Test cases for User dataclass."""

    def test_user_creation_with_all_fields(self) -> None:
        """Test creating a user with all required fields."""
        user = User(
            id="test-id-001",
            name="Swift Penguin",
            joined_at=datetime(2026, 1, 7, 14, 30, 0, tzinfo=timezone.utc),
        )

        assert user.id == "test-id-001"
        assert user.name == "Swift Penguin"
        assert user.joined_at == datetime(2026, 1, 7, 14, 30, 0, tzinfo=timezone.utc)

    def test_user_name_format_valid(self) -> None:
        """Test that valid names are accepted."""
        user = User(
            id="test-id",
            name="Brave Otter",
            joined_at=datetime.now(timezone.utc),
        )
        assert user.name == "Brave Otter"

    def test_user_is_frozen_dataclass(self) -> None:
        """Test that user attributes cannot be modified after creation."""
        user = User(
            id="test-id",
            name="Swift Penguin",
            joined_at=datetime.now(timezone.utc),
        )

        with pytest.raises(AttributeError):
            user.name = "New Name"  # type: ignore[misc]

    def test_user_equality(self) -> None:
        """Test that users with same fields are equal."""
        timestamp = datetime(2026, 1, 7, 14, 30, 0, tzinfo=timezone.utc)
        user1 = User(id="test-id", name="Swift Penguin", joined_at=timestamp)
        user2 = User(id="test-id", name="Swift Penguin", joined_at=timestamp)

        assert user1 == user2

    def test_user_different_ids_not_equal(self) -> None:
        """Test that users with different IDs are not equal."""
        timestamp = datetime.now(timezone.utc)
        user1 = User(id="id-1", name="Swift Penguin", joined_at=timestamp)
        user2 = User(id="id-2", name="Swift Penguin", joined_at=timestamp)

        assert user1 != user2
