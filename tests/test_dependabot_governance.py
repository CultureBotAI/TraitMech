"""Keep governance updates coordinated and ordinary action updates enabled."""

from fnmatch import fnmatchcase
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_dependabot_leaves_coupled_workflow_to_governance():
    config = yaml.safe_load((ROOT / ".github/dependabot.yml").read_text(encoding="utf-8"))
    updates = [u for u in config["updates"] if u["package-ecosystem"] == "github-actions"]
    assert len(updates) == 1
    update = updates[0]
    assert update["directory"] == "/"
    assert update.get("open-pull-requests-limit", 5) > 0
    excluded = update.get("exclude-paths", [])
    assert ".github/workflows/label-correspondence.yaml" in excluded

    # An ordinary workflow and its third-party action updates must remain eligible.
    ordinary = ".github/workflows/pytest.yaml"
    assert not any(fnmatchcase(ordinary, pattern) for pattern in excluded)
    workflow = yaml.safe_load((ROOT / ordinary).read_text(encoding="utf-8"))
    actions = {
        step["uses"].split("@")[0]
        for job in workflow["jobs"].values()
        for step in job.get("steps", [])
        if "uses" in step
    }
    assert actions
    for rule in update.get("ignore", []):
        assert not any(fnmatchcase(action, rule["dependency-name"]) for action in actions)
