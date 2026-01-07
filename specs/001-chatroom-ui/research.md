# Research: Chatroom UI

**Feature**: 001-chatroom-ui
**Date**: 2026-01-07

## Decision Log

### 1. TUI Framework Selection

**Decision**: Textual

**Rationale**:
- Modern async-powered framework built on Rich
- 5-10x faster rendering than legacy curses (achieves 60+ FPS)
- Built-in widget library: buttons, inputs, containers, scrollable views
- CSS-like styling via `.tcss` files for layout and theming
- Excellent testing support via `textual.pilot` for automated UI testing
- Active development with 250k+ PyPI downloads in Q1 2025
- Cross-platform: works on macOS, Linux, Windows Terminal

**Alternatives Considered**:

| Library | Rejected Because |
|---------|------------------|
| curses | Low-level, requires significant boilerplate, 20 FPS vs Textual's 120 FPS |
| urwid | Memory issues at scale (OOM at 5k widgets), less modern API |
| Rich alone | No interactive widgets, only formatting/output |
| prompt_toolkit | Primarily for prompts/REPLs, not full TUI layouts |

**Sources**:
- [Real Python - Python Textual](https://realpython.com/python-textual/)
- [10 Best Python TUI Libraries for 2025](https://medium.com/towards-data-engineering/10-best-python-text-user-interface-tui-libraries-for-2025-79f83b6ea16e)

### 2. Testing Strategy

**Decision**: pytest + pytest-asyncio + textual.pilot

**Rationale**:
- Textual apps are async; pytest-asyncio provides async test support
- Textual's `pilot` module enables programmatic UI interaction testing
- Aligns with constitution's TDD requirement
- Can simulate keypresses, clicks, and verify widget states

**Pattern**:
```python
async def test_app_launches():
    async with App().run_test() as pilot:
        assert pilot.app.query_one(UsersPanel) is not None
```

### 3. Anonymous Name Generation

**Decision**: Hardcoded adjective + animal word lists

**Rationale**:
- Simplicity First: No external API calls or dependencies
- 50 adjectives × 50 animals = 2,500 unique combinations
- Sufficient for single-user local mode (only 1 user per session)
- Future multi-user mode can expand lists or add collision handling

**Word List Strategy**:
- Adjectives: personality traits (Clever, Swift, Brave, Quiet, etc.)
- Animals: recognizable species (Fox, Owl, Bear, Penguin, etc.)
- Format: `{Adjective} {Animal}` (e.g., "Swift Penguin")

### 4. Message Storage

**Decision**: In-memory list within Session dataclass

**Rationale**:
- Spec explicitly states no persistence required
- Simple `list[Message]` is sufficient
- No database, no file I/O, no serialization needed
- Meets SC-004: 100+ messages without degradation

**Implementation**:
```python
@dataclass
class Session:
    messages: list[Message] = field(default_factory=list)
    users: list[User] = field(default_factory=list)
```

### 5. Layout Architecture

**Decision**: Textual's Horizontal/Vertical containers with CSS grid

**Rationale**:
- Textual provides `Container`, `Horizontal`, `Vertical` primitives
- CSS-like layout via `.tcss` files
- Responsive to terminal resize events
- Three-pane layout maps directly to spec requirements

**Layout Structure**:
```
┌────────────────────────────────────────┐
│  Horizontal Container                  │
│ ┌──────────┬─────────────────────────┐ │
│ │  Users   │      Messages           │ │
│ │  Panel   │      Panel              │ │
│ │  (20%)   │      (80%)              │ │
│ │          │                         │ │
│ └──────────┴─────────────────────────┘ │
│ ┌────────────────────────────────────┐ │
│ │         Input Box                  │ │
│ └────────────────────────────────────┘ │
└────────────────────────────────────────┘
```

### 6. Exit Handling

**Decision**: Textual's built-in signal handling + `/quit` command

**Rationale**:
- Textual handles Ctrl+C gracefully by default
- Custom `/quit` command via input parsing
- No confirmation dialog per spec edge case

**Implementation**:
- Textual's `App.exit()` method for clean shutdown
- Input box checks for `/quit` prefix before sending as message

## Open Questions (Resolved)

All questions resolved during clarification phase:
- Window technology → TUI (Textual)
- Exit method → Ctrl+C or `/quit`
- Timestamp format → HH:MM (24-hour)

## Dependencies

```toml
[project.dependencies]
textual = ">=0.50.0"

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-asyncio>=0.23.0",
    "mypy>=1.8.0",
]
```

## Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Textual API changes | Low | Medium | Pin to specific version range |
| Terminal compatibility | Low | Low | Textual handles most terminals; document unsupported ones |
| Performance with many messages | Low | Low | Textual's virtual scrolling handles large lists |
