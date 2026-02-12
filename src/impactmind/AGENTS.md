# ImpactMind Source Code Context

This directory contains the core logic for ImpactMind.

## Key Modules
- `app/`: Contains the main `MemoryService` and configuration settings.
- `database/`: Implements storage backends for metadata and vector search.
- `llm/`: Wrappers for different LLM providers (OpenAI, Grok, OpenRouter, etc.).
- `prompts/`: System prompts for memory extraction and retrieval.
- `workflow/`: Workflow engine for processing memory tasks.

## Guidelines
- Always maintain the `impactmind` package structure.
- Ensure type hints are used throughout (enforced by `mypy`).
- Follow the architectural patterns established in `service.py`.
