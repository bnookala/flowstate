"""Messages panel widget displaying chat history."""

from typing import Any

from textual.app import ComposeResult
from textual.containers import VerticalScroll
from textual.widgets import Label, Static

from flowstate.models.message import Message
from flowstate.models.user import User


class MessagesPanel(Static):
    """Widget displaying the message history in the chatroom.

    Attributes:
        messages: List of messages to display.
        users: List of users for name resolution.
    """

    DEFAULT_CSS = """
    MessagesPanel {
        width: 100%;
        height: 100%;
        border: solid blue;
        padding: 1;
    }

    MessagesPanel .title {
        text-style: bold;
        color: $accent;
        margin-bottom: 1;
    }

    MessagesPanel #message-list {
        height: 1fr;
    }

    MessagesPanel .message {
        margin-bottom: 0;
    }

    MessagesPanel .timestamp {
        color: $text-muted;
    }

    MessagesPanel .sender {
        color: $primary;
        text-style: bold;
    }
    """

    def __init__(
        self,
        messages: list[Message] | None = None,
        users: list[User] | None = None,
        **kwargs: Any,
    ) -> None:
        """Initialize the messages panel.

        Args:
            messages: List of messages to display.
            users: List of users for sender name resolution.
            **kwargs: Additional arguments for Static.
        """
        super().__init__(**kwargs)
        self.messages: list[Message] = messages or []
        self.users: list[User] = users or []

    def compose(self) -> ComposeResult:
        """Create child widgets."""
        yield Label("Messages", classes="title")
        yield VerticalScroll(id="message-list")

    def _get_sender_name(self, sender_id: str) -> str:
        """Get the sender's name from their ID.

        Args:
            sender_id: The sender's user ID.

        Returns:
            The sender's name, or "Unknown" if not found.
        """
        for user in self.users:
            if user.id == sender_id:
                return user.name
        return "Unknown"

    def _format_message(self, message: Message) -> str:
        """Format a message for display.

        Args:
            message: The message to format.

        Returns:
            Formatted string like "[14:30] Swift Penguin: Hello!"
        """
        timestamp = message.timestamp.strftime("%H:%M")
        sender_name = self._get_sender_name(message.sender_id)
        return f"[{timestamp}] {sender_name}: {message.content}"

    def _refresh_messages(self) -> None:
        """Refresh the displayed message list."""
        message_list = self.query_one("#message-list", VerticalScroll)
        message_list.remove_children()

        for message in self.messages:
            formatted = self._format_message(message)
            message_list.mount(Label(formatted, classes="message"))

    def add_message(self, message: Message) -> None:
        """Add a new message to the display.

        Args:
            message: The message to add.
        """
        self.messages.append(message)
        message_list = self.query_one("#message-list", VerticalScroll)
        formatted = self._format_message(message)
        message_list.mount(Label(formatted, classes="message"))
        # Auto-scroll to bottom
        message_list.scroll_end(animate=False)

    def update_messages(self, messages: list[Message], users: list[User]) -> None:
        """Update the messages and users lists.

        Args:
            messages: New list of messages.
            users: New list of users.
        """
        self.messages = messages
        self.users = users
        self._refresh_messages()
