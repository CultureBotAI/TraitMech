"""Historical inputs for one-time migrations, with separate checks on their successors.

Use the last mainline snapshot before the microbiology graph revisions. The
original tests reconstruct missing edges or replay a fixed set of edits. A
later graph may legitimately replace every node, including its focal node.
Read the pinned tree once from the local Git history already required for
structured reviews. Never load code from the historical revision.
"""

from __future__ import annotations

import io
import subprocess
import zipfile
from collections.abc import Iterable
from functools import cache
from pathlib import Path

import yaml

from scripts.audit_causal_graphs import _components, _topology
from traitmech.validation.write_validated import validate_trait

ROOT = Path(__file__).resolve().parents[1]
REVISION = "664f5de69dcfc2125e84653a9ca1ebd835436b36"


# The September evidence reviews and connectors landed together in #664.
BEFORE_REVIEW = "e3ba85acc72b840cc0d990ba54271ffce7f6e7fb"
BEFORE_PHYSIOLOGY = "f7060de1226f1e95aed4ad454b31a0e0dadc838f"
AFTER_PHYSIOLOGY = "134967a364f7a38693a6f9407db6863975a9861a"


@cache
def historical_bytes(revision: str, path: str) -> bytes:
    """Pin inputs by full commit ID. Cache bytes, never mutable documents."""
    return subprocess.check_output(["git", "show", f"{revision}:{path}"], cwd=ROOT)


def historical_trait(slug: str, revision: str) -> dict:
    return yaml.safe_load(historical_bytes(revision, f"data/traits/{slug}.yaml"))


def before_connector(slug: str) -> dict:
    """A frozen intermediate between the two steps squashed into #664."""
    name = slug.split("/")[-1]
    path = ROOT / "tests" / "fixtures" / f"{name}_before_connect_183.yaml"
    return yaml.safe_load(path.read_bytes())


@cache
def trait_snapshot(revision: str = REVISION) -> dict[str, bytes]:
    repo = subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"], cwd=ROOT, text=True
    ).strip()
    archive = subprocess.check_output(
        ["git", "archive", "--format=zip", revision, "data/traits"],
        cwd=repo,
    )
    with zipfile.ZipFile(io.BytesIO(archive)) as records:
        return {p: records.read(p) for p in records.namelist() if p.endswith(".yaml")}


def check_successor(path: str, before: dict, current: dict) -> None:
    """Later curation must retain the identity, history and graph integrity."""
    assert current["identifier"] == before["identifier"], path
    prior = before.get("curation_history", [])
    events = current["curation_history"]
    assert events[: len(prior)] == prior and len(events) > len(prior), path
    assert not validate_trait(current), path
    if before.get("causal_graphs"):
        assert current.get("causal_graphs"), path
    for graph in current.get("causal_graphs", []):
        nodes, referenced, adjacency = _topology(graph)
        assert nodes == referenced and len(_components(nodes, adjacency)) == 1, path
        assert all(edge.get("evidence") for edge in graph["edges"]), path
        if graph["scope_status"] == "MECHANISTIC":
            assert any(n.get("protein_examples") for n in graph["nodes"]), path


def migration_record(path: str) -> dict:
    """Return an independent document for tests that mutate their input."""
    original = trait_snapshot()[path]
    record = yaml.safe_load(original)
    live = (ROOT / path).read_bytes()
    if original != live:
        check_successor(path, record, yaml.safe_load(live))
    return record


def stage_inputs(directory: Path, paths: Iterable[str]) -> None:
    """Populate a test directory for dry-run replay using the real exclusion list."""
    (directory / "DO_NOT_WORK.md").write_bytes((ROOT / "DO_NOT_WORK.md").read_bytes())
    for path in paths:
        dest = directory / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(trait_snapshot()[path])
