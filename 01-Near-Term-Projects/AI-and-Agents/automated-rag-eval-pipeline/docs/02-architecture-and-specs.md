# 02. Architecture & Technical Specifications — Automated RAG Evaluation & CI Quality Gate

## 1. System Architecture Diagram
```mermaid
flowchart LR
    Docs[Source Documents] --> Synth[Synthetic QA Generator]
    Synth --> Eval[RAG Evaluation Harness]
    Eval --> Metrics[Precision / Faithfulness / Latency]
    Metrics --> Gate{CI Quality Gate}
    Gate -->|Pass| Merge[Allow PR Merge]
    Gate -->|Fail| Block[Block Regression]
```

## 2. Primary Stack
- **Technologies:** Python, Pytest, pgvector / Qdrant, GitHub Actions, OpenTelemetry

## 3. Reliability & Observability
- Health check endpoints (`/healthz`, `/readyz`).
- Structured JSON logging with correlation IDs.
- Graceful timeout, retry, and fallback handling.
