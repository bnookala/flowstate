"""Users panel widget displaying chatroom participants."""

from typing import Any

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Label, Static

from flowstate.models.user import User


class UsersPanel(Static):
    """Widget displaying the list of users in the chatroom.

    Attributes:
        users: List of users in the session.
        current_user_id: ID of the local user (for highlighting).
    """

    DEFAULT_CSS = """
    UsersPanel {
        width: 100%;
        height: 100%;
        border: solid green;
        padding: 1;
    }

    UsersPanel .title {
        text-style: bold;
        color: $accent;
        margin-bottom: 1;
    }

    UsersPanel .user-name {
        padding-left: 1;
    }

    UsersPanel .current-user {
        color: $success;
        text-style: bold;
    }
    """

    def __init__(
        self,
        users: list[User] | None = None,
        current_user_id: str = "",
        **kwargs: Any,
    ) -> None:
        """Initialize the users panel.

        Args:
            users: List of users to display.
            current_user_id: ID of the current user.
            **kwargs: Additional arguments for Static.
        """
        super().__init__(**kwargs)
        self.users: list[User] = users or []
        self.current_user_id = current_user_id

    def compose(self) -> ComposeResult:
        """Create child widgets."""
        yield Label("Users", classes="title")
        yield Vertical(id="user-list")

    def on_mount(self) -> None:
        """Handle mount event to populate user list."""
        self._refresh_users()

    def _refresh_users(self) -> None:
        """Refresh the displayed user list."""
        user_list = self.query_one("#user-list", Vertical)
        user_list.remove_children()

        for user in self.users:
            classes = "user-name"
            if user.id == self.current_user_id:
                classes += " current-user"
            user_list.mount(Label(f"• {user.name}", classes=classes))

    def update_users(self, users: list[User], current_user_id: str) -> None:
        """Update the users list.

        Args:
            users: New list of users.
            current_user_id: ID of the current user.
        """
        self.users = users
        self.current_user_id = current_user_id
        self._refresh_users()

    def get_users_text(self) -> str:
        """Return a string representation of the users for testing.

        Returns:
            String containing all user names.
        """
        return " ".join(user.name for user in self.users)
