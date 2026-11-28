# 02. Architecture & Technical Specifications — Neuro-Symbolic Personal Finance & Card Optimization Agent

## 1. System Architecture Diagram
```mermaid
flowchart LR
    Tx[Raw Transactions / Statements] --> Neural[LLM Semantic Classifier]
    Neural --> Symbolic[Deterministic Math & Rule Solver]
    Symbolic --> Ledger[(PostgreSQL Ledger)]
    Ledger --> UI[Advisory Dashboard]
```

## 2. Primary Stack
- **Technologies:** Python, Deterministic Rule Engine, LLM Structured Outputs, PostgreSQL, React

## 3. Reliability & Observability
- Health check endpoints (`/healthz`, `/readyz`).
- Structured JSON logging with correlation IDs.
- Graceful timeout, retry, and fallback handling.
