# Distributed Network Telemetry & Anomaly Pipeline (`distributed-telemetry-pipeline`)

> **Status:** Blueprint Ready | **Tech Stack:** C++17, libpcap, RabbitMQ / Kafka, Java (Spring Boot), PostgreSQL, Docker Compose

## Overview
Extends the C++17 multi-threaded packet capture engine to stream Welford O(1) anomaly events into RabbitMQ/Kafka, consumed by a Spring Boot microservice backed by PostgreSQL.

## Architecture
```mermaid
flowchart LR
    NIC[Network Interface] --> CPP[C++17 Capture & Welford Engine]
    CPP --> Broker[RabbitMQ / Kafka Broker]
    Broker --> SB[Spring Boot Telemetry Consumer]
    SB --> DB[(PostgreSQL Time-Series)]
```

## Documentation
- [01 - Idea & Vision](docs/01-idea-and-vision.md)
- [02 - Architecture & Specs](docs/02-architecture-and-specs.md)
- [03 - MCP & Agent Tools](docs/03-mcp-and-tools.md)
- [04 - Implementation Plan](docs/04-implementation-plan.md)
- [05 - Benchmarks & CV Impact](docs/05-benchmarks-and-cv.md)
