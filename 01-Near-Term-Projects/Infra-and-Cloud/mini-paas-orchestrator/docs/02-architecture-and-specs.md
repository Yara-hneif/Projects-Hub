# 02. Architecture & Technical Specifications — Mini-PaaS Container Build & Kubernetes Deployment Orchestrator

## 1. System Architecture Diagram
```mermaid
flowchart LR
    GH[GitHub Push Webhook] --> Control[Spring Boot Control Plane]
    Control --> Build[Container Image Builder]
    Build --> K8s[Kubernetes Cluster API]
    K8s --> Health{Health Check}
    Health -->|Healthy| Live[Route Traffic]
    Health -->|Unhealthy| Rollback[Auto-Rollback]
```

## 2. Primary Stack
- **Technologies:** Java (Spring Boot), Kubernetes API, Docker, GitHub Webhooks, PostgreSQL

## 3. Reliability & Observability
- Health check endpoints (`/healthz`, `/readyz`).
- Structured JSON logging with correlation IDs.
- Graceful timeout, retry, and fallback handling.
