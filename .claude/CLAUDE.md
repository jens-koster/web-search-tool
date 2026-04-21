# web-search-tool

## Purpose

A local Python service that takes a user query, searches the web, extracts focused context, and returns it for use with a paid LLM. Designed to front-load the token-expensive browsing step using cheap/local models.

## Pipeline

1. **Planner** (`planner.py`) — sends query to LLM, returns search terms or URLs
2. **Search** (`search.py`) — resolves search terms to URLs via DuckDuckGo
3. **Fetcher** (`fetcher.py`) — fetches raw HTML from URLs
4. **Converter** (`converter.py`) — strips HTML to clean markdown (preserves headings/paragraphs, removes nav/footer/scripts)
5. **Extractor** (`extractor.py`) — uses local LLM to extract relevant context from markdown
6. **Pipeline** (`pipeline.py`) — orchestrates steps 1–5, returns focused context string

## Design Decisions

- **No Dify** — pure Python service; simpler, easier to test, fits the single-user use case
- **Local models via Ollama** for browsing/extraction (steps 1–5) to keep costs down; paid LLM API used only for the final answer (caller's responsibility)
- **llama3.1** used for both planner and extractor during development; swap via `model` parameter
- **DuckDuckGo** (`duckduckgo-search`) for search — no API key required; SearXNG is the self-hosted alternative if needed
- **markdownify** for HTML conversion — preserves document structure (ATX headings, lists) without tag noise
- **Caller handles final LLM call** — pipeline returns context string only; the paid LLM query is outside this service's scope

## Stack

- Python, uv, ruff, pytest
- Ollama (local, llama3.1)
- httpx, duckduckgo-search, markdownify, beautifulsoup4

## Environment

- Self-hosted on Ubuntu, Intel NUC 15, 32GB RAM
- Single user
