# 03. MCP Servers & Agentic Tooling — {{PROJECT_NAME}}

## 1. Configured MCP Servers
- `github`: Repository management, PR creation, issue tracking.
- `filesystem`: Scoped workspace read/write access.

## 2. Custom MCP Tools Exposed (If Applicable)
| Tool Name | Input Schema | Output Schema | Side Effects / Guardrails |
| :--- | :--- | :--- | :--- |
| `example_tool` | `{ "query": "string" }` | `{ "result": "object" }` | Read-only |

## 3. System Prompts & Guardrails
- Structured output enforcement (JSON Schema / Pydantic).
- Human-in-the-loop approval requirements for mutating actions.
