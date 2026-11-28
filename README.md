# Projects-Hub: Zero-Token & Agentic Spec-Driven Workspace

[![CI Validation](https://github.com/Yara-hneif/Projects-Hub/actions/workflows/ci.yml/badge.svg)](https://github.com/Yara-hneif/Projects-Hub/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-green.svg)](https://www.python.org/)
[![Spec-Driven Development](https://img.shields.io/badge/Methodology-Spec--Driven%20Development-purple.svg)]()
[![MCP Ready](https://img.shields.io/badge/Protocol-MCP%20Ready-orange.svg)]()

**Projects-Hub** is an open-source, token-efficient **Spec-Driven Development (SDD)** and **Agentic Engineering** workspace framework. It decouples deterministic local scaffolding (**0-Token Automation**) from context-isolated AI architectural reasoning (**Specialized Sub-Agents** for **Kiro** and **Claude Code**).

> **Want your own private workspace?** Click **[Use this template](https://github.com/Yara-hneif/Projects-Hub/generate)** at the top right of this repository to spin up a private copy for your personal or commercial projects in seconds.

---

## Why Projects-Hub? (Token Economy & Context Isolation)

| Workflow Step | Traditional AI Coding | Projects-Hub Hybrid Engine | Token Savings |
| :--- | :--- | :--- | :--- |
| Folder taxonomy & blueprint setup | Prompting LLM to generate boilerplate | `hub_engine.py` deterministic CLI | **100% (0 Tokens)** |
| Git initialization & hook wiring | Manual CLI commands or agent tool calls | Automated local Python subprocess | **100% (0 Tokens)** |
| System architecture & Mermaid diagrams | Single bloated chat with full repo context | `@architect` reading 3 scoped files | **~65% reduction** |
| MCP server selection & security rules | Generic copy-paste configs | `@mcp-engineer` with read-only guardrails | **~70% reduction** |
| Atomic tasks & `pytest`/`ctest` criteria | Unstructured TODO lists | `@sdd-planner` generating verifiable specs | **~65% reduction** |

---

## Hybrid Architecture

```mermaid
flowchart TD
    User([Developer / Idea]) --> CLI[Layer 1: hub_engine.py - 0 Tokens]
    CLI --> Scaffold[Clone Blueprint & Inject Metadata]
    CLI --> GitInit[git init & Hook Trigger Flag]
    GitInit --> Hook{IDE / CLI Agent Trigger}
    
    Hook -->|Kiro IDE| KiroHook[.kiro/hooks/auto-spec-architect]
    Hook -->|Claude Code| ClaudeAgents[.claude/agents/ Sub-Agents]
    
    KiroHook & ClaudeAgents --> A1[1. @architect: Vision, Mermaid & Failure Modes]
    A1 --> A2[2. @mcp-engineer: Scoped MCP & Guardrails]
    A2 --> A3[3. @sdd-planner: Atomic Tasks, Tests & Benchmarks]
    
    A3 --> Ready([Spec-Complete & Ready for Implementation])
```

---

## Quick Start

### Option A: Use as Your Personal Workspace Template (Recommended)
1. Click **Use this template** -> **Create a new repository** (choose **Private** for your personal projects).
2. Clone your new repository and run:
   ```bash
   python3 scripts/hub_engine.py
   ```

### Option B: Install CLI Locally (`uv` or `pip`)
```bash
git clone https://github.com/Yara-hneif/Projects-Hub.git
cd Projects-Hub
pip install -e .
projects-hub --horizon 1 --domain 2 --name smart-k8s-router --idea "Latency-aware Kubernetes ingress router"
```

### Triggering the Specialized AI Agents
* **In Kiro IDE:** Open the newly generated project folder. `.kiro/hooks/auto-spec-architect/hook.json` automatically detects `.kiro/.needs_agent_bootstrap` and executes the 3-stage specification pipeline.
* **In Claude Code:** Navigate into the project directory and run `/bootstrap-project` (or invoke `@architect`, `@mcp-engineer`, and `@sdd-planner` individually).

---

## Included Reference Examples
Two complete reference blueprints are included out of the box to demonstrate the SDD documentation standard:
* **Near-Term (`01-Near-Term-Projects`):** [`Infra-and-Cloud/ai-gateway-proxy`](01-Near-Term-Projects/Infra-and-Cloud/ai-gateway-proxy)
* **Long-Term (`02-Long-Term-Projects`):** [`Hardware-and-Edge/cloud-thin-client-terminal`](02-Long-Term-Projects/Hardware-and-Edge/cloud-thin-client-terminal)

---

## Roadmap
- [x] Zero-token deterministic CLI scaffolder (`hub_engine.py`)
- [x] Context-isolated Claude Code sub-agents & Kiro `fileCreated` hooks
- [x] GitHub Actions CI for JSON schema & `pytest` validation
- [ ] Optional `--github-private` flag via `gh` CLI integration
- [ ] Community domain blueprints (`Rust`, `Data-Engineering`, `DevSecOps`)

---

## Contributing & License
Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.  
Distributed under the **MIT License** — see [LICENSE](LICENSE).