"""Exercise the review workflow's actual verifier without contacting GitHub."""

import json
import sys
from pathlib import Path

import pytest
import yaml

WORKFLOW = Path(__file__).resolve().parents[1] / ".github/workflows/claude-code-review.yml"
PR = "repos/owner/example/pulls/42"
APP = "reviewer[bot]"


@pytest.mark.parametrize(("change", "current_head", "expected"), [
    (None, "head", 1),
    ({"id": 1}, "head", 1),
    ({"user": {"login": "someone"}}, "head", 1),
    ({"commit_id": "old"}, "head", 1),
    ({"state": "COMMENTED"}, "head", 1),
    ({}, "new", 1),
    ({}, "head", 0),
    ({"state": "CHANGES_REQUESTED"}, "head", 0),
])
def test_success_requires_a_new_reviewer_verdict(tmp_path, monkeypatch, change, current_head, expected):
    steps = yaml.safe_load(WORKFLOW.read_text())["jobs"]["claude-review"]["steps"]
    step = next(s for s in steps if s["name"] == "Verify the review agent actually ran")
    script = step["run"].split("<<'PY'\n", 1)[1].rsplit("\nPY", 1)[0]
    log = tmp_path / "execution.json"
    log.write_text(json.dumps({"type": "result", "is_error": False, "num_turns": 54}))
    monkeypatch.setattr(sys, "argv", ["-", str(log)])
    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/example")
    monkeypatch.setenv("PR_NUMBER", "42")
    monkeypatch.setenv("REVIEWER", APP)
    monkeypatch.setenv("REVIEW_HEAD", "head")
    monkeypatch.setenv("PRIOR_REVIEWS", "[1]")
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)

    verdict = {"id": 2, "user": {"login": APP}, "state": "APPROVED", "commit_id": "head"}

    def fake_gh(command, **kwargs):
        if command == ["gh", "api", PR, "--jq", ".head.sha"]:
            return current_head
        assert command == ["gh", "api", f"{PR}/reviews?per_page=100", "--paginate", "--slurp"]
        return json.dumps([[], [] if change is None else [verdict | change]])

    monkeypatch.setattr("subprocess.check_output", fake_gh)
    with pytest.raises(SystemExit) as outcome:
        exec(script, {})
    assert outcome.value.code == expected
