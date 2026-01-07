# Feature Specification: Chatroom UI

**Feature Branch**: `001-chatroom-ui`
**Created**: 2026-01-07
**Status**: Draft
**Input**: User description: "CLI chatroom window with users pane, message input, and messages display using anonymous animal names"

## Clarifications

### Session 2026-01-07

- Q: Window technology type (GUI vs TUI vs Web)? → A: Terminal UI (TUI) - runs inside the terminal with keyboard navigation
- Q: Application exit method? → A: Ctrl+C or `/quit` command - standard terminal exit conventions
- Q: Timestamp display format? → A: Time only (HH:MM) - hours and minutes, 24-hour format

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Launch Chatroom Window (Priority: P1)

A user launches Flowstate from the command line and is presented with a chatroom window. The window displays three distinct areas: a users panel on the left showing who is present, a messages area on the right showing the conversation, and a message input box at the bottom for composing messages. Upon launch, the user is automatically assigned a unique anonymous name combining an adjective and an animal (e.g., "Clever Fox", "Swift Penguin").

**Why this priority**: This is the foundational interaction - without a visible window and user identity, no other features can function. This establishes the core product experience.

**Independent Test**: Can be fully tested by running the CLI command and verifying the window appears with all three UI sections visible and a generated username displayed.

**Acceptance Scenarios**:

1. **Given** the user has Flowstate installed, **When** they run the launch command, **Then** a window opens displaying the three-pane layout (users left, messages right, input bottom)
2. **Given** the window has launched, **When** the user views the users panel, **Then** they see their automatically assigned anonymous animal name
3. **Given** the window has launched, **When** the user views the interface, **Then** all three sections are clearly delineated and visible

---

### User Story 2 - Send a Message (Priority: P2)

A user types a message in the input box and submits it. The message immediately appears in the messages area, attributed to their anonymous animal name with a timestamp. The input box clears after successful submission, ready for the next message.

**Why this priority**: Sending messages is the core interaction of a chatroom. Once the window exists (P1), users need to be able to communicate.

**Independent Test**: Can be fully tested by typing text in the input box, pressing the send action, and verifying the message appears in the messages area with correct attribution.

**Acceptance Scenarios**:

1. **Given** the chatroom window is open, **When** the user types text in the input box and presses Enter (or clicks Send), **Then** the message appears in the messages area
2. **Given** a message has been sent, **When** viewing the messages area, **Then** the message shows the sender's animal name and timestamp
3. **Given** a message has been sent successfully, **When** viewing the input box, **Then** it is cleared and ready for new input

---

### User Story 3 - View Message History (Priority: P3)

A user can see all messages sent during the current session in chronological order. New messages appear at the bottom of the messages area. If messages exceed the visible area, the user can scroll to view earlier messages.

**Why this priority**: Once messages can be sent (P2), users need to read the conversation history to follow the discussion.

**Independent Test**: Can be fully tested by sending multiple messages and verifying they appear in order, with scrolling available when content exceeds the visible area.

**Acceptance Scenarios**:

1. **Given** multiple messages have been sent, **When** viewing the messages area, **Then** messages appear in chronological order (oldest at top, newest at bottom)
2. **Given** more messages exist than fit in the visible area, **When** the user scrolls, **Then** they can view earlier messages
3. **Given** a new message is sent, **When** the messages area is scrolled to the bottom, **Then** the new message is visible without manual scrolling

---

### Edge Cases

- What happens when a user tries to send an empty message? The system should ignore empty submissions and keep the input box focused.
- What happens when the terminal is resized? The three-pane layout should adapt proportionally while maintaining usability.
- What happens when a message is very long? The message should wrap within the messages area rather than being truncated.
- What happens when the user tries to change their assigned animal name? The system should not provide any mechanism to change the name - it is permanently assigned for the session.
- What happens when the user exits? The application should terminate immediately without confirmation; all messages are discarded as per in-memory storage assumption.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST render a terminal-based UI (TUI) when launched from the command line
- **FR-002**: System MUST display a three-pane layout: users panel (left), messages panel (right), input box (bottom)
- **FR-003**: System MUST automatically generate a unique anonymous name for each user combining an adjective and an animal (e.g., "Brave Otter", "Quiet Hawk")
- **FR-004**: System MUST NOT allow users to modify their assigned anonymous name
- **FR-005**: System MUST allow users to type messages in the input box
- **FR-006**: System MUST submit messages when the user presses Enter or activates a send action
- **FR-007**: System MUST display sent messages in the messages panel with sender name and timestamp (HH:MM format, 24-hour)
- **FR-008**: System MUST clear the input box after successful message submission
- **FR-009**: System MUST display messages in chronological order (oldest to newest, top to bottom)
- **FR-010**: System MUST support scrolling in the messages panel when content exceeds visible area
- **FR-011**: System MUST ignore empty message submissions (whitespace-only counts as empty)
- **FR-012**: System MUST show the current user in the users panel
- **FR-013**: System MUST exit gracefully when user presses Ctrl+C or types `/quit` command

### Key Entities

- **User**: Represents a participant in the chatroom; has a system-generated anonymous name (adjective + animal combination), is unique within a session
- **Message**: Represents a communication sent by a user; has content text, sender reference, and timestamp; belongs to the current session
- **Session**: Represents an active chatroom instance; contains users and messages; exists from window launch until close

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can launch the chatroom window and see all three UI sections within 3 seconds of running the command
- **SC-002**: Users can send a message and see it appear in the messages area within 500 milliseconds of submission
- **SC-003**: 100% of users receive a unique anonymous animal name upon joining (no duplicates within a session)
- **SC-004**: Users can successfully send and view at least 100 messages in a single session without degradation
- **SC-005**: New users can understand the interface and send their first message within 30 seconds without instructions

## Assumptions

- The chatroom operates in local/single-user mode for this initial version (no network connectivity or multi-user synchronization required)
- Messages are stored only in memory for the current session (no persistence between sessions)
- The anonymous name pool contains sufficient adjective-animal combinations to avoid duplicates in typical usage
- The application uses terminal-based UI (TUI) rendering within the user's terminal emulator
- Window close action terminates the session and discards all messages
