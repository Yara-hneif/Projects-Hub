# 03. MCP Servers & Agentic Tooling — Mini-PaaS Container Build & Kubernetes Deployment Orchestrator

## 1. Project MCP Configuration (`mcp-configs/mcp.json`)
This project uses scoped MCP servers so AI coding agents (`Kiro` / `Claude Code`) can inspect code, run tests, and interact with infrastructure safely.

## 2. Guardrails & Execution Policy
- All infrastructure inspection tools default to read-only permissions.
- Any state-mutating operation requires explicit schema validation and human review.
