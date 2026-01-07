"""Unit tests for MessageService."""

from datetime import datetime, timezone

import pytest

from flowstate.models.message import Message
from flowstate.models.session import Session
from flowstate.models.user import User
from flowstate.services.message_service import (
    InputResult,
    create_message,
    create_session,
    format_message,
    handle_input,
)


class TestCreateMessage:
    """Test cases for create_message function."""

    @pytest.fixture
    def user(self) -> User:
        """Create a test user."""
        return User(
            id="user-001",
            name="Swift Penguin",
            joined_at=datetime.now(timezone.utc),
        )

    @pytest.fixture
    def session(self, user: User) -> Session:
        """Create a test session."""
        return Session(
            id="session-001",
            users=[user],
            messages=[],
            started_at=datetime.now(timezone.utc),
            current_user_id=user.id,
        )

    def test_create_message_valid_content(
        self, user: User, session: Session
    ) -> None:
        """Test creating a message with valid content."""
        message = create_message("Hello, world!", user, session)

        assert message is not None
        assert message.content == "Hello, world!"
        assert message.sender_id == user.id
        assert len(session.messages) == 1

    def test_create_message_empty_returns_none(
        self, user: User, session: Session
    ) -> None:
        """Test that empty content returns None."""
        message = create_message("", user, session)

        assert message is None
        assert len(session.messages) == 0

    def test_create_message_whitespace_only_returns_none(
        self, user: User, session: Session
    ) -> None:
        """Test that whitespace-only content returns None."""
        message = create_message("   ", user, session)

        assert message is None
        assert len(session.messages) == 0

    def test_create_message_strips_whitespace(
        self, user: User, session: Session
    ) -> None:
        """Test that content is trimmed."""
        message = create_message("  Hello  ", user, session)

        assert message is not None
        assert message.content == "Hello"

    def test_create_message_adds_to_session(
        self, user: User, session: Session
    ) -> None:
        """Test that message is added to session."""
        message = create_message("Test", user, session)

        assert message is not None
        assert session.messages[-1] == message


class TestFormatMessage:
    """Test cases for format_message function."""

    def test_format_message_basic(self) -> None:
        """Test basic message formatting."""
        user = User(
            id="user-001",
            name="Swift Penguin",
            joined_at=datetime.now(timezone.utc),
        )
        message = Message(
            id="msg-001",
            content="Hello!",
            sender_id="user-001",
            timestamp=datetime(2026, 1, 7, 14, 30, 0, tzinfo=timezone.utc),
        )

        formatted = format_message(message, [user])

        assert formatted == "[14:30] Swift Penguin: Hello!"

    def test_format_message_unknown_sender(self) -> None:
        """Test formatting when sender not in users list."""
        message = Message(
            id="msg-001",
            content="Hello!",
            sender_id="unknown-id",
            timestamp=datetime(2026, 1, 7, 14, 30, 0, tzinfo=timezone.utc),
        )

        formatted = format_message(message, [])

        assert formatted == "[14:30] Unknown: Hello!"


class TestHandleInput:
    """Test cases for handle_input function."""

    @pytest.fixture
    def session(self) -> Session:
        """Create a test session."""
        user = User(
            id="user-001",
            name="Swift Penguin",
            joined_at=datetime.now(timezone.utc),
        )
        return Session(
            id="session-001",
            users=[user],
            messages=[],
            started_at=datetime.now(timezone.utc),
            current_user_id=user.id,
        )

    def test_handle_input_quit_command(self, session: Session) -> None:
        """Test /quit command detection."""
        result = handle_input("/quit", session)
        assert result == InputResult.QUIT_COMMAND

    def test_handle_input_quit_with_whitespace(self, session: Session) -> None:
        """Test /quit command with surrounding whitespace."""
        result = handle_input("  /quit  ", session)
        assert result == InputResult.QUIT_COMMAND

    def test_handle_input_empty(self, session: Session) -> None:
        """Test empty input handling."""
        result = handle_input("", session)
        assert result == InputResult.EMPTY_INPUT

    def test_handle_input_whitespace_only(self, session: Session) -> None:
        """Test whitespace-only input handling."""
        result = handle_input("   ", session)
        assert result == InputResult.EMPTY_INPUT

    def test_handle_input_message_sent(self, session: Session) -> None:
        """Test regular message input."""
        result = handle_input("Hello!", session)

        assert result == InputResult.MESSAGE_SENT
        assert len(session.messages) == 1
        assert session.messages[0].content == "Hello!"


class TestCreateSession:
    """Test cases for create_session function."""

    def test_create_session_has_user(self) -> None:
        """Test that session is created with a user."""
        session = create_session()

        assert len(session.users) == 1
        assert session.current_user_id == session.users[0].id

    def test_create_session_user_has_name(self) -> None:
        """Test that session user has a generated name."""
        session = create_session()
        user = session.get_current_user()

        assert user is not None
        assert len(user.name) > 0
        assert " " in user.name  # Adjective Animal format

    def test_create_session_no_messages(self) -> None:
        """Test that new session has no messages."""
        session = create_session()

        assert len(session.messages) == 0
