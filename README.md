# Projects-Hub: Hybrid Zero-Token & Agentic SDD Workspace

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-green.svg)](https://www.python.org/)
[![Spec-Driven Development](https://img.shields.io/badge/Methodology-Spec--Driven%20Development-purple.svg)]()
[![MCP Ready](https://img.shields.io/badge/Protocol-MCP%20Ready-orange.svg)]()

**Projects-Hub** is an open-source, token-efficient **Spec-Driven Development (SDD)** and **Agentic Engineering** workspace framework. It separates deterministic local scaffolding (**Zero-Token Automation**) from specialized AI architectural reasoning (**Context-Isolated Sub-Agents** for **Kiro** and **Claude Code**).

---

## Why Projects-Hub? (The Engineering Problem)
Most AI-assisted coding workflows burn thousands of tokens on repetitive boilerplate setup, pollute agent context windows with unrelated files, and jump straight into code without architectural specs, failure-mode analysis, or MCP guardrails.

**Projects-Hub solves this via a 2-Layer Hybrid Architecture:**
1. **Layer 1 — Deterministic Local Engine (`0 Tokens`):** A zero-dependency Python CLI (`hub_engine.py`) and Bash runner that classify projects by execution horizon & engineering domain, clone standardized blueprints, inject metadata, initialize Git, and trigger IDE hooks locally in milliseconds.
2. **Layer 2 — Context-Isolated Specialized Sub-Agents:** Pre-configured **Kiro Agent Hooks** and **Claude Code Sub-Agents** (`@architect`, `@mcp-engineer`, `@sdd-planner`) that read *only* scoped files to generate Mermaid architectures, MCP tool configurations, atomic task breakdowns, and CV-ready benchmarks—reducing token overhead by up to **70%**.

---

## System Architecture

```mermaid
flowchart TD
    User([Engineer / Idea]) --> CLI[Layer 1: hub_engine.py - 0 Tokens]
    CLI --> Scaffold[Clone Blueprint & Inject Metadata]
    CLI --> GitInit[git init & Hook Trigger Flag]
    GitInit --> Hook{IDE / CLI Agent Trigger}
    
    Hook -->|Kiro IDE| KiroHook[.kiro/hooks/auto-spec-architect]
    Hook -->|Claude Code| ClaudeAgents[.claude/agents/ Sub-Agents]
    
    KiroHook & ClaudeAgents --> A1[1. Principal Architect Agent]
    A1 --> A2[2. MCP & Infra Engineer Agent]
    A2 --> A3[3. SDD Tech Lead & Planner Agent]
    
    A3 --> Ready([Production-Ready Spec & Tasks])
```

---

## Repository Structure

```text
Projects-Hub/
├── .github/workflows/ci.yml        # Automated CI validation for templates, JSON schemas & CLI tests
├── scripts/
│   ├── hub_engine.py               # Zero-token interactive & CLI scaffolder
│   └── new-project.sh              # Fast non-interactive Bash wrapper
├── tests/
│   └── test_hub_engine.py          # Pytest suite verifying scaffolding & schema integrity
├── _TEMPLATES/
│   └── project-blueprint/          # Standardized template inherited by all new projects
│       ├── .claude/agents/         # Context-isolated Claude Code sub-agents
│       ├── .kiro/
│       │   ├── hooks/              # Automated Kiro fileCreated bootstrap hooks
│       │   ├── specs/              # SDD requirements, design, and atomic tasks
│       │   └── steering/           # Persistent product, tech, and structure rules
│       ├── docs/                   # 5-stage standardized engineering documentation
│       └── mcp-configs/mcp.json    # Scoped Model Context Protocol server configuration
├── 01-Near-Term-Projects/          # High-impact portfolio & engineering projects (1–3 months)
│   ├── AI-and-Agents/
│   ├── Infra-and-Cloud/
│   ├── Systems-and-LowLevel/
│   └── FullStack-and-SaaS/
└── 02-Long-Term-Projects/           # Commercial SaaS, research & edge/hardware systems (6+ months)
    ├── AI-and-Agents/
    ├── Infra-and-Cloud/
    ├── Hardware-and-Edge/
    └── FullStack-and-SaaS/
```

---

## Quick Start

### 1. Clone & Verify
```bash
git clone https://github.com/Yara-hneif/Projects-Hub.git
cd Projects-Hub
pytest
```

### 2. Scaffold a New Project (Zero Tokens)
Run the interactive CLI:
```bash
python3 scripts/hub_engine.py
```
Or pass flags directly for one-line automation:
```bash
python3 scripts/hub_engine.py --horizon 1 --domain 2 --name smart-k8s-router --idea "Latency-aware Kubernetes ingress router with Prometheus metrics"
```

### 3. Trigger Specialized AI Agents
- **In Kiro IDE:** Open the newly created project folder. The `.kiro/hooks/auto-spec-architect` hook automatically detects `.kiro/.needs_agent_bootstrap` and populates all architectural specs, Mermaid diagrams, MCP configs, and test tasks.
- **In Claude Code:** Open the project directory and run `/bootstrap-project` (or invoke `@architect`, `@mcp-engineer`, `@sdd-planner` individually).

---

## Included Reference Blueprints
This repository ships with 7 pre-architected engineering blueprints across Infrastructure, AI Agents, and Low-Level Systems:
- **Near-Term:** `ai-gateway-proxy`, `mini-paas-orchestrator`, `autonomous-sre-agent`, `automated-rag-eval-pipeline`, `distributed-telemetry-pipeline`
- **Long-Term:** `neuro-symbolic-finance-agent`, `cloud-thin-client-terminal`

---

## License
Distributed under the MIT License. See `LICENSE` for more information.
