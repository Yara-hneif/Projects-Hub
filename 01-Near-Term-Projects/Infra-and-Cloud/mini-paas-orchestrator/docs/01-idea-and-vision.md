# 01. Idea & Vision — Mini-PaaS Container Build & Kubernetes Deployment Orchestrator

## 1. Problem Statement
Deploying microservices consistently with automated builds, health verification, and safe rollbacks requires complex glue code across CI and cluster orchestrators.

## 2. Proposed Solution
A lightweight deployment control plane triggered by GitHub webhooks that builds container images, applies Kubernetes manifests, monitors readiness probes, and triggers automatic rollback on failure.

## 3. Core Tech Stack
- Java (Spring Boot), Kubernetes API, Docker, GitHub Webhooks, PostgreSQL

## 4. Scope Definition
### In-Scope (MVP)
- [ ] Core end-to-end functional pipeline
- [ ] Automated unit & integration tests
- [ ] Observability & latency/accuracy benchmarks
- [ ] Containerized deployment (`Dockerfile` / `docker-compose.yml`)

### Out-of-Scope (v1)
- Multi-tenant billing or complex frontend styling before core backend benchmarks pass.
