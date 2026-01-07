# Data Model: Chatroom UI

**Feature**: 001-chatroom-ui
**Date**: 2026-01-07

## Entities

### User

Represents a participant in the chatroom session.

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| `id` | `str` | Unique identifier | UUID format, auto-generated |
| `name` | `str` | Anonymous display name | Format: "{Adjective} {Animal}", immutable after creation |
| `joined_at` | `datetime` | When user joined session | UTC timestamp |

**Invariants**:
- `name` is assigned at creation and cannot be modified (FR-004)
- `name` must be unique within a session (SC-003)

**Example**:
```python
User(
    id="550e8400-e29b-41d4-a716-446655440000",
    name="Swift Penguin",
    joined_at=datetime(2026, 1, 7, 14, 30, 0)
)
```

---

### Message

Represents a communication sent by a user.

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| `id` | `str` | Unique identifier | UUID format, auto-generated |
| `content` | `str` | Message text | Non-empty, whitespace-trimmed |
| `sender_id` | `str` | Reference to User.id | Must exist in session |
| `timestamp` | `datetime` | When message was sent | UTC timestamp |

**Invariants**:
- `content` must not be empty or whitespace-only (FR-011)
- `sender_id` must reference an existing User in the session

**Display Format**:
```
[14:30] Swift Penguin: Hello, world!
```
- Timestamp: HH:MM format, 24-hour (per clarification)
- Sender name followed by colon and space
- Content on same line, wrapping if needed

**Example**:
```python
Message(
    id="660e8400-e29b-41d4-a716-446655440001",
    content="Hello, world!",
    sender_id="550e8400-e29b-41d4-a716-446655440000",
    timestamp=datetime(2026, 1, 7, 14, 30, 45)
)
```

---

### Session

Represents an active chatroom instance. Acts as the root aggregate.

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| `id` | `str` | Unique identifier | UUID format, auto-generated |
| `users` | `list[User]` | Participants | At least 1 (current user) |
| `messages` | `list[Message]` | Message history | Ordered by timestamp ascending |
| `started_at` | `datetime` | Session start time | UTC timestamp |
| `current_user_id` | `str` | Reference to local user | Must be in users list |

**Invariants**:
- `messages` always sorted by timestamp ascending (FR-009)
- `current_user_id` identifies the local user
- Session exists from app launch until close

**Lifecycle**:
1. **Created**: When app launches, session initialized with current user
2. **Active**: Users can send messages, messages accumulate
3. **Terminated**: When app exits (Ctrl+C or `/quit`), session discarded

**Example**:
```python
Session(
    id="770e8400-e29b-41d4-a716-446655440002",
    users=[current_user],
    messages=[],
    started_at=datetime(2026, 1, 7, 14, 30, 0),
    current_user_id=current_user.id
)
```

## Relationships

```
Session (1) ──────── contains ──────── (*) User
    │
    └──────────── contains ──────── (*) Message
                                           │
                                           └── sender_id ──► User
```

- A Session contains zero or more Messages
- A Session contains one or more Users (always includes current user)
- Each Message references exactly one User as sender

## State Transitions

### Session Lifecycle

```
[Not Started] ──launch──► [Active] ──exit──► [Terminated]
```

### Message Lifecycle

```
[Input] ──validate──► [Created] ──store──► [Displayed]
           │
           └─ empty ─► [Rejected]
```

## Validation Rules

| Rule | Entity | Field | Validation |
|------|--------|-------|------------|
| V001 | Message | content | `len(content.strip()) > 0` |
| V002 | User | name | Matches pattern `^[A-Z][a-z]+ [A-Z][a-z]+$` |
| V003 | Session | users | `len(users) >= 1` |
| V004 | Message | sender_id | `sender_id in [u.id for u in session.users]` |
