# Self-Hosted AI Gateway & Observability Proxy (`ai-gateway-proxy`)

> **Status:** Blueprint Ready | **Tech Stack:** Python (FastAPI), Redis, Docker, Prometheus, Grafana, OpenAI/Gemini/Ollama APIs

## Overview
High-performance reverse proxy standing between client apps and LLM providers, providing semantic caching via Redis, token-bucket rate limiting, automatic provider fallback, and Prometheus metrics.

## Architecture
```mermaid
flowchart LR
    App[Client Application] --> Proxy[AI Gateway Proxy - FastAPI]
    Proxy --> Cache[(Redis Semantic Cache)]
    Proxy -->|Primary| OpenAI[OpenAI / Gemini API]
    Proxy -->|Fallback| Ollama[Local Ollama / Secondary Provider]
    Proxy --> Metrics[Prometheus & Grafana]
```

## Documentation
- [01 - Idea & Vision](docs/01-idea-and-vision.md)
- [02 - Architecture & Specs](docs/02-architecture-and-specs.md)
- [03 - MCP & Agent Tools](docs/03-mcp-and-tools.md)
- [04 - Implementation Plan](docs/04-implementation-plan.md)
- [05 - Benchmarks & CV Impact](docs/05-benchmarks-and-cv.md)
