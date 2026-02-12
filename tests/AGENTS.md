# ImpactMind Tests Context

This directory contains the test suite for ImpactMind.

## Test Structure
- Unit tests for various components (database, LLM, utils).
- Integration tests for third-party services (e.g., `integrations/test_langgraph.py`).
- Functional tests like `test_inmemory.py` and `test_sqlite.py`.

## Guidelines for Agents
- Always run tests before submitting changes (`make test`).
- Ensure new features have adequate test coverage.
- Tests should use the `impactmind` package and mock external API calls where appropriate.
