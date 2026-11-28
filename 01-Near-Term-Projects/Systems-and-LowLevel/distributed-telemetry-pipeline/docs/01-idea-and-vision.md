# 01. Idea & Vision — Distributed Network Telemetry & Anomaly Pipeline

## 1. Problem Statement
Single-node packet analyzers lack centralized persistence, multi-sensor aggregation, and real-time alerting across distributed hosts.

## 2. Proposed Solution
Extends the C++17 multi-threaded packet capture engine to stream Welford O(1) anomaly events into RabbitMQ/Kafka, consumed by a Spring Boot microservice backed by PostgreSQL.

## 3. Core Tech Stack
- C++17, libpcap, RabbitMQ / Kafka, Java (Spring Boot), PostgreSQL, Docker Compose

## 4. Scope Definition
### In-Scope (MVP)
- [ ] Core end-to-end functional pipeline
- [ ] Automated unit & integration tests
- [ ] Observability & latency/accuracy benchmarks
- [ ] Containerized deployment (`Dockerfile` / `docker-compose.yml`)

### Out-of-Scope (v1)
- Multi-tenant billing or complex frontend styling before core backend benchmarks pass.
