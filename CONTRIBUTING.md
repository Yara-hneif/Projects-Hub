# Contributing to Projects-Hub

Thank you for contributing to **Projects-Hub**!

## Adding a New Domain Blueprint
1. Scaffold a new project using `python3 scripts/hub_engine.py`.
2. Ensure all 5 standardized documents in `docs/` and `mcp-configs/mcp.json` are valid and contain no hardcoded secrets.
3. Run `pytest` to verify that all JSON schemas, template placeholders, and CLI workflows pass CI checks.
4. Submit a Pull Request with a clear summary of the architectural pattern added.
