# Tasks: Chatroom UI

**Input**: Design documents from `/specs/001-chatroom-ui/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/internal-api.md, research.md, quickstart.md

**Tests**: Included per constitution (TDD required - Principle II)

**Organization**: Tasks grouped by user story for independent implementation and testing

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: US1, US2, US3 (maps to user stories from spec.md)
- Paths use single project structure: `src/flowstate/`, `tests/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure per plan.md in src/flowstate/ with models/, services/, widgets/, styles/ subdirectories
- [x] T002 Update pyproject.toml with Textual dependency and dev dependencies (pytest, pytest-asyncio, mypy)
- [x] T003 [P] Create src/flowstate/__init__.py with package metadata and version
- [x] T004 [P] Create tests/__init__.py and tests/conftest.py with pytest fixtures for Textual testing
- [x] T005 [P] Configure mypy.ini or pyproject.toml [tool.mypy] section for strict type checking

**Checkpoint**: Project structure ready, dependencies installable via `pip install -e ".[dev]"`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core models and services that ALL user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Tests for Foundational

- [x] T006 [P] Create unit test for User model in tests/unit/test_user.py with dataclass validation tests
- [x] T007 [P] Create unit test for Message model in tests/unit/test_message.py with content validation tests
- [x] T008 [P] Create unit test for Session model in tests/unit/test_session.py with user/message container tests
- [x] T009 [P] Create unit test for NameGenerator in tests/unit/test_name_generator.py with uniqueness and format tests

### Implementation for Foundational

- [x] T010 [P] Create User dataclass model in src/flowstate/models/user.py with id, name, joined_at fields
- [x] T011 [P] Create Message dataclass model in src/flowstate/models/message.py with id, content, sender_id, timestamp fields
- [x] T012 [P] Create Session dataclass model in src/flowstate/models/session.py with id, users, messages, started_at, current_user_id fields
- [x] T013 Create src/flowstate/models/__init__.py exporting User, Message, Session
- [x] T014 Implement NameGenerator service in src/flowstate/services/name_generator.py with generate_name() function and adjective/animal word lists
- [x] T015 Create src/flowstate/services/__init__.py exporting service functions

**Checkpoint**: Foundation ready - all models pass tests, name generator produces valid names

---

## Phase 3: User Story 1 - Launch Chatroom Window (Priority: P1) 🎯 MVP

**Goal**: User launches app and sees three-pane TUI with their anonymous name displayed

**Independent Test**: Run `python -m flowstate`, verify window appears with users panel (showing generated name), messages panel (empty), and input box

### Tests for User Story 1

- [x] T016 [P] [US1] Create integration test for app launch in tests/integration/test_app.py using Textual pilot to verify three-pane layout renders
- [x] T017 [P] [US1] Create unit test for UsersPanel widget in tests/unit/test_users_panel.py verifying user list display
- [x] T018 [P] [US1] Create unit test for create_session() in tests/unit/test_session.py verifying session initialization with generated user

### Implementation for User Story 1

- [x] T019 [P] [US1] Create UsersPanel widget in src/flowstate/widgets/users_panel.py displaying list of users with current user highlighted
- [x] T020 [P] [US1] Create MessagesPanel widget in src/flowstate/widgets/messages_panel.py with empty scrollable container
- [x] T021 [P] [US1] Create InputBox widget in src/flowstate/widgets/input_box.py with text input field
- [x] T022 [US1] Create src/flowstate/widgets/__init__.py exporting UsersPanel, MessagesPanel, InputBox
- [x] T023 [US1] Create Textual CSS styles in src/flowstate/styles/app.tcss defining three-pane layout (users 20% left, messages 80% right, input bottom)
- [x] T024 [US1] Implement create_session() function in src/flowstate/services/message_service.py creating session with generated user
- [x] T025 [US1] Create FlowstateApp class in src/flowstate/app.py composing widgets into three-pane layout with session initialization
- [x] T026 [US1] Create entry point in src/flowstate/__main__.py that instantiates and runs FlowstateApp

**Checkpoint**: User Story 1 complete - app launches with visible three-pane layout and generated username

---

## Phase 4: User Story 2 - Send a Message (Priority: P2)

**Goal**: User types message, presses Enter, message appears in messages panel with name and timestamp

**Independent Test**: Type "Hello" in input box, press Enter, verify message appears as "[HH:MM] Username: Hello" and input clears

### Tests for User Story 2

- [x] T027 [P] [US2] Create unit test for MessageService.create_message() in tests/unit/test_message_service.py verifying message creation and empty rejection
- [x] T028 [P] [US2] Create unit test for MessageService.format_message() in tests/unit/test_message_service.py verifying HH:MM timestamp format
- [x] T029 [P] [US2] Create unit test for handle_input() in tests/unit/test_message_service.py verifying /quit detection and empty input handling
- [x] T030 [US2] Create integration test for message sending in tests/integration/test_app.py using pilot to type and submit message

### Implementation for User Story 2

- [x] T031 [US2] Implement create_message() function in src/flowstate/services/message_service.py with content validation and timestamp
- [x] T032 [US2] Implement format_message() function in src/flowstate/services/message_service.py with [HH:MM] Name: content format
- [x] T033 [US2] Implement handle_input() function in src/flowstate/services/message_service.py with /quit command detection
- [x] T034 [US2] Update InputBox widget in src/flowstate/widgets/input_box.py to emit submitted text on Enter and clear input
- [x] T035 [US2] Update MessagesPanel widget in src/flowstate/widgets/messages_panel.py to display formatted messages
- [x] T036 [US2] Wire input submission to message creation in src/flowstate/app.py connecting InputBox events to session updates

**Checkpoint**: User Story 2 complete - messages can be sent and appear with correct formatting

---

## Phase 5: User Story 3 - View Message History (Priority: P3)

**Goal**: Messages display in chronological order with scrolling support and auto-scroll on new messages

**Independent Test**: Send 20+ messages, verify oldest at top, scrolling works, new messages appear at bottom

### Tests for User Story 3

- [x] T037 [P] [US3] Create unit test for message ordering in tests/unit/test_session.py verifying chronological sort
- [x] T038 [US3] Create integration test for scrolling in tests/integration/test_app.py verifying scroll behavior with many messages

### Implementation for User Story 3

- [x] T039 [US3] Update MessagesPanel widget in src/flowstate/widgets/messages_panel.py to use Textual ScrollableContainer
- [x] T040 [US3] Implement auto-scroll logic in src/flowstate/widgets/messages_panel.py to scroll to bottom on new message when already at bottom
- [x] T041 [US3] Ensure messages list maintains chronological order in src/flowstate/models/session.py (add_message method if needed)

**Checkpoint**: User Story 3 complete - full message history with scrolling works

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Edge cases, exit handling, and final quality checks

- [x] T042 Implement graceful exit on Ctrl+C in src/flowstate/app.py using Textual's exit handling
- [x] T043 Implement /quit command handling in src/flowstate/app.py calling app.exit()
- [x] T044 Handle terminal resize in src/flowstate/styles/app.tcss ensuring responsive layout
- [x] T045 Add docstrings to all public functions and classes per constitution Principle III
- [x] T046 Run mypy --strict and fix any type errors across all source files
- [x] T047 Run full test suite with pytest and verify all tests pass
- [x] T048 Validate against quickstart.md test scenarios manually

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 1 (Setup) → Phase 2 (Foundational) → Phase 3-5 (User Stories) → Phase 6 (Polish)
                                          ↓
                              [US1 → US2 → US3 sequential]
                              or [US1, US2, US3 parallel if staffed]
```

### User Story Dependencies

- **US1 (Launch Window)**: Depends on Phase 2 - No dependencies on other stories
- **US2 (Send Message)**: Depends on US1 (needs window and input box) - Builds on US1 widgets
- **US3 (View History)**: Depends on US2 (needs messages to exist) - Extends US2 functionality

### Within Each User Story

1. Tests MUST be written and FAIL before implementation (TDD per constitution)
2. Models → Services → Widgets → App integration
3. Verify story works independently before moving to next

### Parallel Opportunities

**Phase 1** (can run in parallel):
- T003, T004, T005

**Phase 2** (can run in parallel):
- T006, T007, T008, T009 (all tests)
- T010, T011, T012 (all models)

**Phase 3 - US1** (can run in parallel):
- T016, T017, T018 (all tests)
- T019, T020, T021 (all widgets)

**Phase 4 - US2** (can run in parallel):
- T027, T028, T029 (tests)

**Phase 5 - US3** (can run in parallel):
- T037 (test)

---

## Parallel Example: Phase 2 Foundation

```bash
# Launch all foundation tests in parallel:
Task: "Create unit test for User model in tests/unit/test_user.py"
Task: "Create unit test for Message model in tests/unit/test_message.py"
Task: "Create unit test for Session model in tests/unit/test_session.py"
Task: "Create unit test for NameGenerator in tests/unit/test_name_generator.py"

# Launch all models in parallel:
Task: "Create User dataclass model in src/flowstate/models/user.py"
Task: "Create Message dataclass model in src/flowstate/models/message.py"
Task: "Create Session dataclass model in src/flowstate/models/session.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T005)
2. Complete Phase 2: Foundational (T006-T015)
3. Complete Phase 3: User Story 1 (T016-T026)
4. **STOP and VALIDATE**: Run app, verify three-pane layout with generated name
5. MVP complete - can demo basic window

### Incremental Delivery

1. Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → **MVP: Window launches with name**
3. Add User Story 2 → Test independently → **Can send messages**
4. Add User Story 3 → Test independently → **Full chat experience with history**
5. Polish → Production-ready quality

---

## Notes

- All tasks follow TDD: write failing test → implement → refactor
- [P] tasks = different files, safe to parallelize
- [US#] labels map to spec.md user stories
- Commit after each task or logical group
- Run `mypy --strict` and `pytest` frequently
- Reference contracts/internal-api.md for function signatures
- Reference data-model.md for entity field definitions
