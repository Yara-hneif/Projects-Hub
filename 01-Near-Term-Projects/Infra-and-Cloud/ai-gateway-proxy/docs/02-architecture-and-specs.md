# 02. Architecture & Technical Specifications — Self-Hosted AI Gateway & Observability Proxy

## 1. System Architecture Diagram
```mermaid
flowchart LR
    App[Client Application] --> Proxy[AI Gateway Proxy - FastAPI]
    Proxy --> Cache[(Redis Semantic Cache)]
    Proxy -->|Primary| OpenAI[OpenAI / Gemini API]
    Proxy -->|Fallback| Ollama[Local Ollama / Secondary Provider]
    Proxy --> Metrics[Prometheus & Grafana]
```

## 2. Primary Stack
- **Technologies:** Python (FastAPI), Redis, Docker, Prometheus, Grafana, OpenAI/Gemini/Ollama APIs

## 3. Reliability & Observability
- Health check endpoints (`/healthz`, `/readyz`).
- Structured JSON logging with correlation IDs.
- Graceful timeout, retry, and fallback handling.
