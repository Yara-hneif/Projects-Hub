# 02. Architecture & Technical Specifications — Autonomous SRE & Kubernetes Incident Response Agent

## 1. System Architecture Diagram
```mermaid
flowchart LR
    Alert[K8s Pod Crash / Alert] --> Agent[SRE Agent Orchestrator]
    Agent --> K8sMCP[Kubernetes MCP Server]
    Agent --> GHMCP[GitHub MCP Server]
    Agent --> RCA[Structured RCA Report & Patch]
    RCA --> PR[Automated GitHub Pull Request]
```

## 2. Primary Stack
- **Technologies:** Python, MCP Servers, Kubernetes API, Docker, Structured LLM Outputs, Pytest

## 3. Reliability & Observability
- Health check endpoints (`/healthz`, `/readyz`).
- Structured JSON logging with correlation IDs.
- Graceful timeout, retry, and fallback handling.
