# Low-Latency Remote Compute Pool & Thin-Client OS Terminal (`cloud-thin-client-terminal`)

> **Status:** Blueprint Ready | **Tech Stack:** C++ / Rust, WebRTC / QUIC, Linux (Minimal Kernel), Docker / KVM, WireGuard

## Overview
A minimal local boot terminal streaming display, audio, and USB peripherals over QUIC/WebRTC to a dynamically provisioned home or cloud compute pool.

## Architecture
```mermaid
flowchart LR
    Thin[Lightweight Thin-Client Terminal] <-->|QUIC / WireGuard Tunnel| Pool[Home / Cloud Compute Pool]
    Pool --> VM[Container / GPU Workstation Session]
```

## Documentation
- [01 - Idea & Vision](docs/01-idea-and-vision.md)
- [02 - Architecture & Specs](docs/02-architecture-and-specs.md)
- [03 - MCP & Agent Tools](docs/03-mcp-and-tools.md)
- [04 - Implementation Plan](docs/04-implementation-plan.md)
- [05 - Benchmarks & CV Impact](docs/05-benchmarks-and-cv.md)
