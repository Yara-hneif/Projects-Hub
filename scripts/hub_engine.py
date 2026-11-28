#!/usr/bin/env python3
"""
Projects-Hub Zero-Token Scaffolder Engine (hub_engine.py)
Deterministically scaffolds project structures, injects metadata, initializes Git,
and prepares Kiro/Claude Code agent bootstrap triggers with zero LLM token usage.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "_TEMPLATES" / "project-blueprint"

HORIZONS = {
    "1": "01-Near-Term-Projects",
    "2": "02-Long-Term-Projects",
}

DOMAINS = {
    "1": "AI-and-Agents",
    "2": "Infra-and-Cloud",
    "3": "Systems-and-LowLevel",
    "4": "FullStack-and-SaaS",
    "5": "Hardware-and-Edge",
}


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", text.strip().lower()).strip("-")
    return slug or "untitled-project"


def scaffold_project(
    horizon_key: str,
    domain_key: str,
    project_name: str,
    idea_brief: str,
    init_git: bool = True,
    root_dir: Path = ROOT,
    template_dir: Path = TEMPLATE,
) -> Path:
    horizon = HORIZONS.get(horizon_key, horizon_key)
    if horizon not in HORIZONS.values():
        raise ValueError(f"Invalid horizon: {horizon_key}")

    domain = DOMAINS.get(domain_key, domain_key)
    if domain not in DOMAINS.values():
        raise ValueError(f"Invalid domain: {domain_key}")

    slug = slugify(project_name)
    target = root_dir / horizon / domain / slug

    if target.exists():
        raise FileExistsError(f"Target project directory already exists: {target}")

    shutil.copytree(template_dir, target)

    created_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    replacements = {
        "{{PROJECT_NAME}}": slug,
        "{{IDEA_BRIEF}}": idea_brief or "End-to-end engineering system.",
        "{{DOMAIN}}": domain,
        "{{HORIZON}}": horizon,
        "{{CREATED_DATE}}": created_date,
    }

    for file_path in target.rglob("*"):
        if file_path.is_file() and file_path.suffix in {".md", ".json", ".yml", ".yaml"}:
            content = file_path.read_text(encoding="utf-8")
            for key, val in replacements.items():
                content = content.replace(key, val)
            file_path.write_text(content, encoding="utf-8")

    # Write trigger payload for Kiro Hook & Claude Code Sub-Agents
    bootstrap_file = target / ".kiro" / ".needs_agent_bootstrap"
    bootstrap_file.parent.mkdir(parents=True, exist_ok=True)
    bootstrap_file.write_text(
        json.dumps(
            {
                "project": slug,
                "domain": domain,
                "horizon": horizon,
                "idea": idea_brief,
                "created_at": created_date,
                "status": "pending_agent_spec_generation",
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    if init_git:
        subprocess.run(["git", "init", "-q"], cwd=target, check=False)

    return target


def main():
    parser = argparse.ArgumentParser(description="Projects-Hub Zero-Token Scaffolder")
    parser.add_argument("--horizon", help="1=Near-Term, 2=Long-Term")
    parser.add_argument("--domain", help="1=AI, 2=Infra, 3=Systems, 4=FullStack, 5=Hardware")
    parser.add_argument("--name", help="Project slug (e.g., smart-k8s-router)")
    parser.add_argument("--idea", default="", help="One-line project idea summary")
    parser.add_argument("--no-git", action="store_true", help="Skip git init")
    args = parser.parse_args()

    print("=== Projects-Hub Zero-Token Scaffolder ===")

    horizon = args.horizon or input("Horizon (1=Near-Term, 2=Long-Term) [1]: ").strip() or "1"

    if not args.domain:
        print("Domains:")
        for k, v in DOMAINS.items():
            print(f"  {k}. {v}")
    domain = args.domain or input("Select Domain [1-5] [2]: ").strip() or "2"

    name = args.name or input("Project slug (e.g., smart-k8s-router): ").strip()
    if not name:
        print("Error: Project name is required.", file=sys.stderr)
        sys.exit(1)

    idea = args.idea or input("One-line idea summary: ").strip()

    try:
        target = scaffold_project(
            horizon_key=horizon,
            domain_key=domain,
            project_name=name,
            idea_brief=idea,
            init_git=not args.no_git,
        )
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    print(f"\n[OK] Zero-token setup complete at: {target}")
    print("Next step: Open folder in Kiro (auto-triggers hook) or run Claude Code '/bootstrap-project'.")


if __name__ == "__main__":
    main()
