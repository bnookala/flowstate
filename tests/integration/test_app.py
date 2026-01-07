"""Integration tests for Flowstate application."""

import pytest

from flowstate.app import FlowstateApp
from flowstate.widgets.input_box import InputBox
from flowstate.widgets.messages_panel import MessagesPanel
from flowstate.widgets.users_panel import UsersPanel


class TestAppLaunch:
    """Test cases for application launch (User Story 1)."""

    @pytest.mark.asyncio
    async def test_app_has_three_pane_layout(self) -> None:
        """Test that the app displays three-pane layout on launch."""
        app = FlowstateApp()
        async with app.run_test() as pilot:
            # Verify all three panels are present
            users_panel = pilot.app.query_one(UsersPanel)
            messages_panel = pilot.app.query_one(MessagesPanel)
            input_box = pilot.app.query_one(InputBox)

            assert users_panel is not None
            assert messages_panel is not None
            assert input_box is not None

    @pytest.mark.asyncio
    async def test_app_has_session_with_user(self) -> None:
        """Test that app initializes with a session containing current user."""
        app = FlowstateApp()
        async with app.run_test() as pilot:
            assert pilot.app.session is not None
            assert len(pilot.app.session.users) >= 1
            assert pilot.app.session.current_user_id != ""

    @pytest.mark.asyncio
    async def test_app_displays_generated_username(self) -> None:
        """Test that the users panel displays the generated username."""
        app = FlowstateApp()
        async with app.run_test() as pilot:
            users_panel = pilot.app.query_one(UsersPanel)
            current_user = pilot.app.session.get_current_user()

            assert current_user is not None
            # The user's name should be displayed in the panel
            assert current_user.name in users_panel.get_users_text()


class TestSendMessage:
    """Test cases for sending messages (User Story 2)."""

    @pytest.mark.asyncio
    async def test_send_message_appears_in_session(self) -> None:
        """Test that typing and submitting adds message to session."""
        app = FlowstateApp()
        async with app.run_test() as pilot:
            # Type a message and press Enter
            await pilot.press("H", "e", "l", "l", "o")
            await pilot.press("enter")

            # Check message was added to session
            assert len(pilot.app.session.messages) == 1
            assert pilot.app.session.messages[0].content == "Hello"

    @pytest.mark.asyncio
    async def test_send_message_clears_input(self) -> None:
        """Test that input is cleared after sending."""
        app = FlowstateApp()
        async with app.run_test() as pilot:
            from textual.widgets import Input

            # Type and send
            await pilot.press("T", "e", "s", "t")
            await pilot.press("enter")

            # Input should be cleared
            input_widget = pilot.app.query_one("#message-input", Input)
            assert input_widget.value == ""

    @pytest.mark.asyncio
    async def test_empty_message_not_sent(self) -> None:
        """Test that empty messages are not sent."""
        app = FlowstateApp()
        async with app.run_test() as pilot:
            # Just press Enter without typing
            await pilot.press("enter")

            # No message should be added
            assert len(pilot.app.session.messages) == 0


class TestMessageHistory:
    """Test cases for message history (User Story 3)."""

    @pytest.mark.asyncio
    async def test_multiple_messages_in_order(self) -> None:
        """Test that multiple messages are stored in order."""
        app = FlowstateApp()
        async with app.run_test() as pilot:
            # Send multiple messages
            await pilot.press(*"First")
            await pilot.press("enter")
            await pilot.press(*"Second")
            await pilot.press("enter")
            await pilot.press(*"Third")
            await pilot.press("enter")

            # Verify order
            assert len(pilot.app.session.messages) == 3
            assert pilot.app.session.messages[0].content == "First"
            assert pilot.app.session.messages[1].content == "Second"
            assert pilot.app.session.messages[2].content == "Third"

    @pytest.mark.asyncio
    async def test_messages_panel_shows_messages(self) -> None:
        """Test that messages appear in the messages panel."""
        app = FlowstateApp()
        async with app.run_test() as pilot:
            # Send a message
            await pilot.press(*"Hello")
            await pilot.press("enter")

            # The messages panel should have the message
            messages_panel = pilot.app.query_one(MessagesPanel)
            assert len(messages_panel.messages) == 1
