"""Flowstate TUI application."""

from pathlib import Path

from textual.app import App, ComposeResult
from textual.containers import Horizontal

from flowstate.models.session import Session
from flowstate.services.message_service import (
    InputResult,
    create_session,
    handle_input,
)
from flowstate.widgets.input_box import InputBox
from flowstate.widgets.messages_panel import MessagesPanel
from flowstate.widgets.users_panel import UsersPanel


class FlowstateApp(App[None]):
    """A terminal-based chatroom with anonymous animal names.

    Attributes:
        session: The active chatroom session.
    """

    CSS_PATH = Path(__file__).parent / "styles" / "app.tcss"
    TITLE = "Flowstate"

    def __init__(self) -> None:
        """Initialize the application."""
        super().__init__()
        self.session: Session = create_session()

    def compose(self) -> ComposeResult:
        """Create child widgets."""
        current_user = self.session.get_current_user()
        current_user_id = current_user.id if current_user else ""

        yield Horizontal(
            UsersPanel(
                users=self.session.users,
                current_user_id=current_user_id,
                id="users-panel",
            ),
            MessagesPanel(
                messages=self.session.messages,
                users=self.session.users,
                id="messages-panel",
            ),
        )
        yield InputBox(id="input-box")

    def on_mount(self) -> None:
        """Handle mount event."""
        # Focus the input box
        self.query_one(InputBox).focus_input()

    def on_input_box_submitted(self, event: InputBox.Submitted) -> None:
        """Handle message submission from input box.

        Args:
            event: The submission event containing the text.
        """
        result = handle_input(event.text, self.session)

        if result == InputResult.QUIT_COMMAND:
            self.exit()
        elif result == InputResult.MESSAGE_SENT:
            # Update the messages panel with the new message
            messages_panel = self.query_one(MessagesPanel)
            if self.session.messages:
                messages_panel.add_message(self.session.messages[-1])
