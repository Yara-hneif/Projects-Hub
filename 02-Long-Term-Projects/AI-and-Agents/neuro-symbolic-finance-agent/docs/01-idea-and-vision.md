# 01. Idea & Vision — Neuro-Symbolic Personal Finance & Card Optimization Agent

## 1. Problem Statement
Pure LLM financial assistants hallucinate arithmetic and violate strict card reward rules, while rigid rule engines fail to parse messy merchant descriptions.

## 2. Proposed Solution
Hybrid neuro-symbolic engine where LLMs normalize unstructured transactions and merchant categories, while a deterministic symbolic solver computes exact cashbacks, FX fees, and optimal card routing.

## 3. Core Tech Stack
- Python, Deterministic Rule Engine, LLM Structured Outputs, PostgreSQL, React

## 4. Scope Definition
### In-Scope (MVP)
- [ ] Core end-to-end functional pipeline
- [ ] Automated unit & integration tests
- [ ] Observability & latency/accuracy benchmarks
- [ ] Containerized deployment (`Dockerfile` / `docker-compose.yml`)

### Out-of-Scope (v1)
- Multi-tenant billing or complex frontend styling before core backend benchmarks pass.
