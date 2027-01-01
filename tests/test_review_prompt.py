"""Check the instructions supplied to the review action, excluding YAML comments."""

from pathlib import Path

import yaml

WORKFLOW = Path(__file__).resolve().parents[1] / ".github/workflows/claude-code-review.yml"


def review_prompt():
    steps = yaml.safe_load(WORKFLOW.read_text())["jobs"]["claude-review"]["steps"]
    (review,) = [step for step in steps if step.get("id") == "claude-review"]
    return " ".join(review["with"]["prompt"].split())


def test_review_reads_maintained_guidance():
    prompt = review_prompt()
    assert "Read CLAUDE.md" in prompt
    assert "AGENTS.md" in prompt
    assert "no CLAUDE.md" not in prompt


def test_review_treats_missing_trait_history_as_blocking():
    history = review_prompt().split("**Curation history.**")[1].split("- **Schema conformance")[0]
    assert "scripts/audit_history_records.py" in history
    assert "Missing required history is blocking" in history
    assert "advisory" not in history
    assert "curation_history" in history
    assert "history/" in history
    assert "describes the change" in history
