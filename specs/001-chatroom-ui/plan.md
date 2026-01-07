# Implementation Plan: Chatroom UI

**Branch**: `001-chatroom-ui` | **Date**: 2026-01-07 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-chatroom-ui/spec.md`

## Summary

Build a terminal-based chatroom UI using Python and the Textual TUI framework. The application displays a three-pane layout (users panel, messages panel, input box) and assigns anonymous animal names to users. This foundational version operates in local/single-user mode with in-memory message storage.

## Technical Context

**Language/Version**: Python 3.12+ (per pyproject.toml and constitution)
**Primary Dependencies**: Textual (TUI framework), Rich (terminal rendering - Textual dependency)
**Storage**: In-memory only (no persistence required per spec assumptions)
**Testing**: pytest with pytest-asyncio (Textual is async-based)
**Target Platform**: Cross-platform terminal emulators (macOS, Linux, Windows Terminal)
**Project Type**: Single project (CLI tool distributed via uvx)
**Performance Goals**: Window launch <3s, message display <500ms (per SC-001, SC-002)
**Constraints**: 100+ messages without degradation (SC-004)
**Scale/Scope**: Single-user local mode, session-based

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Evidence |
|-----------|--------|----------|
| **I. Simplicity First** | PASS | Single dependency (Textual), no database, no networking, no config files |
| **II. Test-Driven Development** | PASS | pytest + pytest-asyncio for TDD; Textual provides pilot testing utilities |
| **III. Type Safety & Documentation** | PASS | Full type hints required; mypy strict mode; docstrings on public APIs |

**Quality Gates**:
- Type Check: mypy --strict
- Test Gate: pytest with TDD workflow
- Coverage Gate: Critical paths covered
- Documentation Gate: CLI help text via Textual/argparse

## Project Structure

### Documentation (this feature)

```text
specs/001-chatroom-ui/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (internal API contracts)
└── tasks.md             # Phase 2 output (/speckit.tasks command)
```

### Source Code (repository root)

```text
src/
├── flowstate/
│   ├── __init__.py
│   ├── __main__.py      # Entry point for `python -m flowstate`
│   ├── app.py           # Textual App class
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py      # User entity
│   │   ├── message.py   # Message entity
│   │   └── session.py   # Session state container
│   ├── services/
│   │   ├── __init__.py
│   │   ├── name_generator.py  # Anonymous name generation
│   │   └── message_service.py # Message handling
│   ├── widgets/
│   │   ├── __init__.py
│   │   ├── users_panel.py     # Left pane: user list
│   │   ├── messages_panel.py  # Right pane: message history
│   │   └── input_box.py       # Bottom: message input
│   └── styles/
│       └── app.tcss     # Textual CSS styling

tests/
├── __init__.py
├── conftest.py          # pytest fixtures
├── unit/
│   ├── __init__.py
│   ├── test_user.py
│   ├── test_message.py
│   ├── test_name_generator.py
│   └── test_message_service.py
└── integration/
    ├── __init__.py
    └── test_app.py      # Textual pilot tests
```

**Structure Decision**: Single project structure. The application is a standalone CLI tool with no web or mobile components. All code lives under `src/flowstate/` with corresponding tests in `tests/`.

## Complexity Tracking

> No violations. Design follows Simplicity First principle.

| Aspect | Decision | Rationale |
|--------|----------|-----------|
| TUI Framework | Textual | Modern async API, built-in widgets, CSS styling, excellent testing support |
| State Management | Simple dataclasses | No Redux/state machine needed for single-user local mode |
| Name Generation | Hardcoded word lists | Sufficient for local mode; no external API calls |
