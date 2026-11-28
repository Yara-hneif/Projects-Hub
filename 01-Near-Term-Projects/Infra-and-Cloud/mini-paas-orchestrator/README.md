# Mini-PaaS Container Build & Kubernetes Deployment Orchestrator (`mini-paas-orchestrator`)

> **Status:** Blueprint Ready | **Tech Stack:** Java (Spring Boot), Kubernetes API, Docker, GitHub Webhooks, PostgreSQL

## Overview
A lightweight deployment control plane triggered by GitHub webhooks that builds container images, applies Kubernetes manifests, monitors readiness probes, and triggers automatic rollback on failure.

## Architecture
```mermaid
flowchart LR
    GH[GitHub Push Webhook] --> Control[Spring Boot Control Plane]
    Control --> Build[Container Image Builder]
    Build --> K8s[Kubernetes Cluster API]
    K8s --> Health{Health Check}
    Health -->|Healthy| Live[Route Traffic]
    Health -->|Unhealthy| Rollback[Auto-Rollback]
```

## Documentation
- [01 - Idea & Vision](docs/01-idea-and-vision.md)
- [02 - Architecture & Specs](docs/02-architecture-and-specs.md)
- [03 - MCP & Agent Tools](docs/03-mcp-and-tools.md)
- [04 - Implementation Plan](docs/04-implementation-plan.md)
- [05 - Benchmarks & CV Impact](docs/05-benchmarks-and-cv.md)
