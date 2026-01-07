# Quickstart: Chatroom UI

**Feature**: 001-chatroom-ui
**Date**: 2026-01-07

## Prerequisites

- Python 3.12+
- Terminal emulator with Unicode support (macOS Terminal, iTerm2, Windows Terminal, etc.)

## Installation

```bash
# Install via uvx (recommended for end users)
uvx flowstate

# Or install in development mode
git clone <repo>
cd flowstate
pip install -e ".[dev]"
```

## Running the Application

```bash
# Via uvx
uvx flowstate

# Via Python module
python -m flowstate

# Via installed command
flowstate
```

## Expected Behavior

### On Launch

1. Terminal clears and displays the TUI interface
2. Three-pane layout appears:
   - **Left**: Users panel showing your anonymous name (e.g., "Swift Penguin")
   - **Right**: Messages panel (empty initially)
   - **Bottom**: Input box with cursor focused
3. Launch completes within 3 seconds

### Sending a Message

1. Type your message in the input box
2. Press Enter to send
3. Message appears in the messages panel:
   ```
   [14:30] Swift Penguin: Hello, world!
   ```
4. Input box clears, ready for next message

### Exiting

- Press `Ctrl+C` to exit immediately
- Or type `/quit` and press Enter

## Test Scenarios

### Scenario 1: Launch and Verify Layout (US1)

**Steps**:
1. Run `uvx flowstate`
2. Observe the interface

**Expected**:
- [ ] Window launches within 3 seconds
- [ ] Left pane shows "Users" header with your name
- [ ] Right pane shows "Messages" header (empty)
- [ ] Bottom shows input box with cursor

**Verify Name Format**:
- [ ] Name matches pattern: `{Adjective} {Animal}`
- [ ] Both words are capitalized
- [ ] Examples: "Swift Penguin", "Brave Otter", "Clever Fox"

---

### Scenario 2: Send a Message (US2)

**Steps**:
1. Type "Hello, world!" in input box
2. Press Enter

**Expected**:
- [ ] Message appears in messages panel
- [ ] Format: `[HH:MM] YourName: Hello, world!`
- [ ] Timestamp is current time in 24-hour format
- [ ] Input box is cleared
- [ ] Cursor remains in input box

---

### Scenario 3: Empty Message Rejected (Edge Case)

**Steps**:
1. Press Enter with empty input box
2. Type only spaces, press Enter

**Expected**:
- [ ] No message appears in messages panel
- [ ] Input box remains focused
- [ ] No error message displayed

---

### Scenario 4: Message History with Scrolling (US3)

**Steps**:
1. Send 20+ messages (more than fit in viewport)
2. Scroll up in messages panel

**Expected**:
- [ ] All messages visible via scrolling
- [ ] Messages in chronological order (oldest at top)
- [ ] New messages appear at bottom
- [ ] If scrolled to bottom, new messages auto-visible

---

### Scenario 5: Long Message Wrapping (Edge Case)

**Steps**:
1. Type a message longer than the panel width
2. Press Enter

**Expected**:
- [ ] Message wraps to multiple lines
- [ ] No horizontal scrolling required
- [ ] Timestamp and name on first line

---

### Scenario 6: Exit via Ctrl+C (Edge Case)

**Steps**:
1. Press Ctrl+C

**Expected**:
- [ ] Application exits immediately
- [ ] No confirmation prompt
- [ ] Terminal returns to normal state

---

### Scenario 7: Exit via /quit Command (Edge Case)

**Steps**:
1. Type `/quit` in input box
2. Press Enter

**Expected**:
- [ ] Application exits immediately
- [ ] No confirmation prompt
- [ ] Terminal returns to normal state

---

### Scenario 8: Terminal Resize (Edge Case)

**Steps**:
1. Resize terminal window while app is running

**Expected**:
- [ ] Layout adapts to new size
- [ ] All three panes remain visible
- [ ] No crashes or visual artifacts
- [ ] Content reflows appropriately

---

## Performance Validation

### SC-001: Launch Time
- [ ] Measure time from command to UI visible
- [ ] Must be < 3 seconds

### SC-002: Message Display Latency
- [ ] Send message, observe appearance
- [ ] Must appear within 500ms

### SC-004: Message Volume
- [ ] Send 100+ messages in one session
- [ ] No performance degradation
- [ ] Scrolling remains smooth

## Troubleshooting

| Issue | Cause | Solution |
|-------|-------|----------|
| Garbled display | Terminal doesn't support Unicode | Use modern terminal (Windows Terminal, iTerm2) |
| Colors missing | Terminal lacks color support | Set `TERM=xterm-256color` |
| Crash on resize | Edge case bug | Report issue with terminal info |
