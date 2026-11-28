# Neuro-Symbolic Personal Finance & Card Optimization Agent (`neuro-symbolic-finance-agent`)

> **Status:** Blueprint Ready | **Tech Stack:** Python, Deterministic Rule Engine, LLM Structured Outputs, PostgreSQL, React

## Overview
Hybrid neuro-symbolic engine where LLMs normalize unstructured transactions and merchant categories, while a deterministic symbolic solver computes exact cashbacks, FX fees, and optimal card routing.

## Architecture
```mermaid
flowchart LR
    Tx[Raw Transactions / Statements] --> Neural[LLM Semantic Classifier]
    Neural --> Symbolic[Deterministic Math & Rule Solver]
    Symbolic --> Ledger[(PostgreSQL Ledger)]
    Ledger --> UI[Advisory Dashboard]
```

## Documentation
- [01 - Idea & Vision](docs/01-idea-and-vision.md)
- [02 - Architecture & Specs](docs/02-architecture-and-specs.md)
- [03 - MCP & Agent Tools](docs/03-mcp-and-tools.md)
- [04 - Implementation Plan](docs/04-implementation-plan.md)
- [05 - Benchmarks & CV Impact](docs/05-benchmarks-and-cv.md)
