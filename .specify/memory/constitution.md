<!--
SYNC IMPACT REPORT
==================
Version change: N/A → 1.0.0 (Initial ratification)

Added sections:
- Core Principles (3 principles)
  - I. Simplicity First
  - II. Test-Driven Development
  - III. Type Safety & Documentation
- Development Standards
- Quality Gates
- Governance

Templates requiring updates:
- .specify/templates/plan-template.md: ✅ Compatible (Constitution Check section exists)
- .specify/templates/spec-template.md: ✅ Compatible (Requirements and Success Criteria align)
- .specify/templates/tasks-template.md: ✅ Compatible (Test-first workflow supported)

Follow-up TODOs: None
-->

# Flowstate Constitution

## Core Principles

### I. Simplicity First

All implementation decisions MUST favor the simplest solution that meets current requirements.

- **YAGNI (You Aren't Gonna Need It)**: Do not implement features, abstractions, or
  infrastructure for hypothetical future needs
- **Minimal Complexity**: Choose straightforward approaches over clever ones; three similar
  lines of code are better than a premature abstraction
- **Current Problems Only**: Solve the problem at hand; do not design for imagined scale or
  requirements that do not exist today
- **No Speculative Generalization**: Avoid adding configuration, feature flags, or extension
  points unless explicitly required by current use cases

**Rationale**: Premature optimization and over-engineering create maintenance burden and
obscure intent. Simple code is easier to understand, test, modify, and debug.

### II. Test-Driven Development

All features MUST be developed using strict TDD methodology.

- **Tests Before Implementation**: Write failing tests that define expected behavior before
  writing any implementation code
- **Red-Green-Refactor Cycle**: (1) Write a failing test, (2) Write minimal code to pass,
  (3) Refactor while keeping tests green
- **No Untested Code Paths**: Every code path that can be tested MUST have test coverage
- **Tests Define Behavior**: Tests serve as executable specification; if behavior is not
  tested, it is not guaranteed

**Rationale**: TDD ensures code correctness from the start, creates living documentation,
enables safe refactoring, and prevents regression. Writing tests first forces clear thinking
about requirements and interface design.

### III. Type Safety & Documentation

All code MUST use comprehensive type hints and all public interfaces MUST be documented.

- **Full Type Coverage**: Every function parameter, return value, and class attribute MUST
  have explicit type annotations
- **Strict Type Checking**: Code MUST pass mypy or pyright in strict mode with no errors
  or suppressions without justification
- **Public API Documentation**: All public functions, classes, and modules MUST have
  docstrings explaining purpose, parameters, return values, and exceptions
- **Self-Documenting Code**: Prefer clear naming over comments; use comments only for
  non-obvious rationale

**Rationale**: Type hints catch errors at development time, enable IDE support, and serve
as machine-verified documentation. Explicit documentation ensures maintainability and
onboarding efficiency.

## Development Standards

This section defines the technical standards that support the core principles.

- **Python Version**: Python 3.12+ (as specified in pyproject.toml)
- **CLI Interface**: All user-facing functionality MUST be accessible via command-line
  interface with clear help text and error messages
- **Error Handling**: Errors MUST be surfaced clearly to users with actionable messages;
  internal errors MUST be logged with context
- **Dependencies**: Minimize external dependencies; each dependency MUST be justified by
  significant value over implementing in-house

## Quality Gates

All code changes MUST pass these gates before merge:

1. **Type Check Gate**: `mypy --strict` or equivalent MUST pass with zero errors
2. **Test Gate**: All tests MUST pass; new code MUST include tests written before
   implementation
3. **Coverage Gate**: Test coverage MUST not decrease; critical paths MUST have coverage
4. **Documentation Gate**: Public APIs MUST have docstrings; CLI commands MUST have
   help text

## Governance

This constitution is the authoritative source for project development standards and
practices.

### Amendment Procedure

1. Proposed amendments MUST be documented with rationale
2. Amendments MUST be reviewed for impact on existing code and workflows
3. Breaking changes to principles require MAJOR version bump
4. New principles or significant expansions require MINOR version bump
5. Clarifications and typo fixes require PATCH version bump

### Compliance

- All pull requests MUST verify compliance with these principles
- Deviations MUST be explicitly justified in code comments or PR description
- Unjustified violations are grounds for PR rejection

### Versioning Policy

This constitution follows semantic versioning:
- **MAJOR**: Incompatible changes to principles (removal, redefinition)
- **MINOR**: New principles or materially expanded guidance
- **PATCH**: Clarifications, wording improvements, non-semantic changes

**Version**: 1.0.0 | **Ratified**: 2026-01-07 | **Last Amended**: 2026-01-07
