"""Unit tests for UsersPanel widget."""

from datetime import datetime, timezone

import pytest

from flowstate.models.user import User
from flowstate.widgets.users_panel import UsersPanel


class TestUsersPanel:
    """Test cases for UsersPanel widget."""

    def test_users_panel_creation(self) -> None:
        """Test creating a UsersPanel widget."""
        users = [
            User(
                id="user-001",
                name="Swift Penguin",
                joined_at=datetime.now(timezone.utc),
            )
        ]
        panel = UsersPanel(users=users, current_user_id="user-001")
        assert panel is not None

    def test_users_panel_stores_users(self) -> None:
        """Test that UsersPanel stores the users list."""
        users = [
            User(
                id="user-001",
                name="Swift Penguin",
                joined_at=datetime.now(timezone.utc),
            ),
            User(
                id="user-002",
                name="Brave Otter",
                joined_at=datetime.now(timezone.utc),
            ),
        ]
        panel = UsersPanel(users=users, current_user_id="user-001")
        assert panel.users == users

    def test_users_panel_identifies_current_user(self) -> None:
        """Test that UsersPanel knows the current user ID."""
        users = [
            User(
                id="user-001",
                name="Swift Penguin",
                joined_at=datetime.now(timezone.utc),
            )
        ]
        panel = UsersPanel(users=users, current_user_id="user-001")
        assert panel.current_user_id == "user-001"
