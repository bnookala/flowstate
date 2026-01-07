"""Input box widget for composing messages."""

from textual.app import ComposeResult
from textual.message import Message as TextualMessage
from textual.widgets import Input, Static


class InputBox(Static):
    """Widget for typing and submitting messages.

    Emits a Submitted message when the user presses Enter.
    """

    DEFAULT_CSS = """
    InputBox {
        width: 100%;
        height: auto;
        border: solid yellow;
        padding: 1;
    }

    InputBox Input {
        width: 100%;
    }
    """

    class Submitted(TextualMessage):
        """Message sent when user submits input.

        Attributes:
            text: The submitted text.
        """

        def __init__(self, text: str) -> None:
            """Initialize the message.

            Args:
                text: The submitted text.
            """
            self.text = text
            super().__init__()

    def compose(self) -> ComposeResult:
        """Create child widgets."""
        yield Input(placeholder="Type a message...", id="message-input")

    def on_input_submitted(self, event: Input.Submitted) -> None:
        """Handle input submission.

        Args:
            event: The submission event.
        """
        text = event.value.strip()
        event.input.value = ""  # Clear the input

        if text:
            self.post_message(self.Submitted(text))

    def focus_input(self) -> None:
        """Focus the input field."""
        self.query_one("#message-input", Input).focus()
