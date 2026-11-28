# Automated RAG Evaluation & CI Quality Gate (`automated-rag-eval-pipeline`)

> **Status:** Blueprint Ready | **Tech Stack:** Python, Pytest, pgvector / Qdrant, GitHub Actions, OpenTelemetry

## Overview
An automated benchmarking harness that generates synthetic QA pairs from source corpora, evaluates Context Precision, Faithfulness, and P95 retrieval latency, and fails CI builds on regression.

## Architecture
```mermaid
flowchart LR
    Docs[Source Documents] --> Synth[Synthetic QA Generator]
    Synth --> Eval[RAG Evaluation Harness]
    Eval --> Metrics[Precision / Faithfulness / Latency]
    Metrics --> Gate{CI Quality Gate}
    Gate -->|Pass| Merge[Allow PR Merge]
    Gate -->|Fail| Block[Block Regression]
```

## Documentation
- [01 - Idea & Vision](docs/01-idea-and-vision.md)
- [02 - Architecture & Specs](docs/02-architecture-and-specs.md)
- [03 - MCP & Agent Tools](docs/03-mcp-and-tools.md)
- [04 - Implementation Plan](docs/04-implementation-plan.md)
- [05 - Benchmarks & CV Impact](docs/05-benchmarks-and-cv.md)
