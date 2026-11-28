# 01. Idea & Vision — Low-Latency Remote Compute Pool & Thin-Client OS Terminal

## 1. Problem Statement
Heavy local compute hardware increases laptop weight, heat, and cost, while traditional remote desktop protocols suffer from high latency and poor peripheral passthrough.

## 2. Proposed Solution
A minimal local boot terminal streaming display, audio, and USB peripherals over QUIC/WebRTC to a dynamically provisioned home or cloud compute pool.

## 3. Core Tech Stack
- C++ / Rust, WebRTC / QUIC, Linux (Minimal Kernel), Docker / KVM, WireGuard

## 4. Scope Definition
### In-Scope (MVP)
- [ ] Core end-to-end functional pipeline
- [ ] Automated unit & integration tests
- [ ] Observability & latency/accuracy benchmarks
- [ ] Containerized deployment (`Dockerfile` / `docker-compose.yml`)

### Out-of-Scope (v1)
- Multi-tenant billing or complex frontend styling before core backend benchmarks pass.
