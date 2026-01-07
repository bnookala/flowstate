# Internal API Contracts: Chatroom UI

**Feature**: 001-chatroom-ui
**Date**: 2026-01-07

This document defines the internal service interfaces. Since this is a local-only TUI application (no HTTP/REST), contracts are defined as Python function signatures with behavior specifications.

## NameGenerator Service

### `generate_name() -> str`

Generates a unique anonymous name for a user.

**Signature**:
```python
def generate_name(existing_names: set[str] | None = None) -> str:
    """
    Generate a unique anonymous name in format "{Adjective} {Animal}".

    Args:
        existing_names: Set of names already in use (for uniqueness check)

    Returns:
        A unique name like "Swift Penguin"

    Raises:
        RuntimeError: If all name combinations exhausted (unlikely)
    """
```

**Contract**:
- MUST return string matching pattern `^[A-Z][a-z]+ [A-Z][a-z]+$`
- MUST NOT return a name in `existing_names` if provided
- MUST be deterministic given same random seed (for testing)

**Examples**:
```python
generate_name()  # → "Swift Penguin"
generate_name({"Swift Penguin"})  # → "Brave Otter" (different)
```

---

## MessageService

### `create_message(content: str, sender: User, session: Session) -> Message | None`

Creates and stores a new message.

**Signature**:
```python
def create_message(
    content: str,
    sender: User,
    session: Session
) -> Message | None:
    """
    Create a message and add it to the session.

    Args:
        content: Raw message text from input
        sender: User sending the message
        session: Active session to store message in

    Returns:
        Created Message if valid, None if rejected (empty content)
    """
```

**Contract**:
- MUST return `None` if `content.strip()` is empty (FR-011)
- MUST create Message with current UTC timestamp
- MUST append Message to `session.messages`
- MUST maintain chronological order in `session.messages`

**Examples**:
```python
create_message("Hello!", user, session)  # → Message(...)
create_message("   ", user, session)     # → None (whitespace only)
create_message("", user, session)        # → None (empty)
```

---

### `format_message(message: Message, users: list[User]) -> str`

Formats a message for display.

**Signature**:
```python
def format_message(message: Message, users: list[User]) -> str:
    """
    Format a message for display in the messages panel.

    Args:
        message: Message to format
        users: List of users to resolve sender name

    Returns:
        Formatted string like "[14:30] Swift Penguin: Hello!"
    """
```

**Contract**:
- MUST format timestamp as HH:MM (24-hour)
- MUST include sender's name (not ID)
- MUST handle message content as-is (no truncation)

**Format**: `[HH:MM] {sender_name}: {content}`

---

## Session Management

### `create_session() -> Session`

Initializes a new chatroom session.

**Signature**:
```python
def create_session() -> Session:
    """
    Create a new session with a generated current user.

    Returns:
        New Session with one user (current user) and no messages
    """
```

**Contract**:
- MUST create a User with generated anonymous name
- MUST add user to session's users list
- MUST set `current_user_id` to created user's ID
- MUST set `started_at` to current UTC time

---

### `handle_input(text: str, session: Session) -> InputResult`

Processes user input from the input box.

**Signature**:
```python
class InputResult(Enum):
    MESSAGE_SENT = "message_sent"
    QUIT_COMMAND = "quit_command"
    EMPTY_INPUT = "empty_input"

def handle_input(text: str, session: Session) -> InputResult:
    """
    Process input text and take appropriate action.

    Args:
        text: Raw input from input box
        session: Active session

    Returns:
        Result indicating what action was taken
    """
```

**Contract**:
- If `text.strip() == "/quit"` → return `QUIT_COMMAND`
- If `text.strip() == ""` → return `EMPTY_INPUT`
- Otherwise → create message, return `MESSAGE_SENT`

---

## Widget Contracts

### UsersPanel

**Responsibilities**:
- Display list of users in session
- Highlight current user (optional visual distinction)
- Update when users list changes

**Input**: `list[User]`, `current_user_id: str`
**Output**: Rendered user list in left pane

---

### MessagesPanel

**Responsibilities**:
- Display messages in chronological order
- Support scrolling when content exceeds viewport
- Auto-scroll to bottom on new message (when already at bottom)

**Input**: `list[Message]`, `list[User]` (for name resolution)
**Output**: Rendered message list in right pane

---

### InputBox

**Responsibilities**:
- Accept text input from user
- Submit on Enter key
- Clear after submission
- Emit input text to parent for handling

**Input**: Focus state
**Output**: Text string on submission
