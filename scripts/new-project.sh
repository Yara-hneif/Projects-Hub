#!/bin/bash
# Non-interactive wrapper around hub_engine.py
# Usage: ./scripts/new-project.sh <1|2> <1-5> <project-name> "One-line idea"
set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
python3 "$SCRIPT_DIR/hub_engine.py" --horizon "$1" --domain "$2" --name "$3" --idea "${4:-}"
