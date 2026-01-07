"""Pytest configuration and fixtures for Flowstate tests."""

from typing import TYPE_CHECKING

import pytest

if TYPE_CHECKING:
    from flowstate.models.session import Session
    from flowstate.models.user import User


@pytest.fixture
def sample_user() -> "User":
    """Create a sample user for testing."""
    from datetime import datetime, timezone

    from flowstate.models.user import User

    return User(
        id="test-user-001",
        name="Swift Penguin",
        joined_at=datetime(2026, 1, 7, 14, 30, 0, tzinfo=timezone.utc),
    )


@pytest.fixture
def sample_session(sample_user: "User") -> "Session":
    """Create a sample session for testing."""
    from datetime import datetime, timezone

    from flowstate.models.session import Session

    return Session(
        id="test-session-001",
        users=[sample_user],
        messages=[],
        started_at=datetime(2026, 1, 7, 14, 30, 0, tzinfo=timezone.utc),
        current_user_id=sample_user.id,
    )
