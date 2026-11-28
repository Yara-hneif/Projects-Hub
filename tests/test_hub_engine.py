import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from hub_engine import scaffold_project, slugify


def test_slugify():
    assert slugify("Smart K8s Router!") == "smart-k8s-router"


def test_scaffold_project_creates_full_blueprint(tmp_path):
    target = scaffold_project(
        horizon_key="1",
        domain_key="2",
        project_name="Test Telemetry Proxy",
        idea_brief="Low-latency proxy for telemetry streams",
        init_git=False,
        root_dir=tmp_path,
        template_dir=ROOT / "_TEMPLATES" / "project-blueprint",
    )

    assert target.exists()
    assert (target / "README.md").exists()
    assert (target / "docs" / "01-idea-and-vision.md").exists()
    assert (target / "docs" / "02-architecture-and-specs.md").exists()
    assert (target / "docs" / "03-mcp-and-tools.md").exists()
    assert (target / "docs" / "04-implementation-plan.md").exists()
    assert (target / "docs" / "05-benchmarks-and-cv.md").exists()
    assert (target / "mcp-configs" / "mcp.json").exists()
    assert (target / ".kiro" / "hooks" / "auto-spec-architect" / "hook.json").exists()
    assert (target / ".claude" / "agents" / "architect.md").exists()
    assert (target / ".claude" / "agents" / "mcp-engineer.md").exists()
    assert (target / ".claude" / "agents" / "sdd-planner.md").exists()

    bootstrap = json.loads((target / ".kiro" / ".needs_agent_bootstrap").read_text(encoding="utf-8"))
    assert bootstrap["project"] == "test-telemetry-proxy"
    assert bootstrap["domain"] == "Infra-and-Cloud"
    assert bootstrap["idea"] == "Low-latency proxy for telemetry streams"
