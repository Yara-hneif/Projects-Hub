Bootstrap the newly scaffolded project by running the 3 specialized sub-agents in sequence with isolated context:
1. Invoke `@architect` to generate vision, Mermaid architecture, and technical design.
2. Invoke `@mcp-engineer` to configure scoped MCP servers and security guardrails.
3. Invoke `@sdd-planner` to generate atomic SDD tasks, test criteria, and CV benchmarks.
4. Delete `.kiro/.needs_agent_bootstrap` once all files are updated.
