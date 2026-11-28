# Autonomous SRE & Kubernetes Incident Response Agent (`autonomous-sre-agent`)

> **Status:** Blueprint Ready | **Tech Stack:** Python, MCP Servers, Kubernetes API, Docker, Structured LLM Outputs, Pytest

## Overview
An MCP-driven SRE agent that inspects failing Kubernetes pods, gathers logs and cluster events via read-only MCP tools, performs structured Root Cause Analysis (RCA), and opens a verified GitHub PR with manifest fixes.

## Architecture
```mermaid
flowchart LR
    Alert[K8s Pod Crash / Alert] --> Agent[SRE Agent Orchestrator]
    Agent --> K8sMCP[Kubernetes MCP Server]
    Agent --> GHMCP[GitHub MCP Server]
    Agent --> RCA[Structured RCA Report & Patch]
    RCA --> PR[Automated GitHub Pull Request]
```

## Documentation
- [01 - Idea & Vision](docs/01-idea-and-vision.md)
- [02 - Architecture & Specs](docs/02-architecture-and-specs.md)
- [03 - MCP & Agent Tools](docs/03-mcp-and-tools.md)
- [04 - Implementation Plan](docs/04-implementation-plan.md)
- [05 - Benchmarks & CV Impact](docs/05-benchmarks-and-cv.md)
