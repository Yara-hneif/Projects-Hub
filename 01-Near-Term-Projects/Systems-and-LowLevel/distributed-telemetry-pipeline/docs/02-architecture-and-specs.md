# 02. Architecture & Technical Specifications — Distributed Network Telemetry & Anomaly Pipeline

## 1. System Architecture Diagram
```mermaid
flowchart LR
    NIC[Network Interface] --> CPP[C++17 Capture & Welford Engine]
    CPP --> Broker[RabbitMQ / Kafka Broker]
    Broker --> SB[Spring Boot Telemetry Consumer]
    SB --> DB[(PostgreSQL Time-Series)]
```

## 2. Primary Stack
- **Technologies:** C++17, libpcap, RabbitMQ / Kafka, Java (Spring Boot), PostgreSQL, Docker Compose

## 3. Reliability & Observability
- Health check endpoints (`/healthz`, `/readyz`).
- Structured JSON logging with correlation IDs.
- Graceful timeout, retry, and fallback handling.
