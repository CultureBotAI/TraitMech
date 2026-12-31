"""Historical inputs for one-time migrations, with separate checks on their successors.

The manifest pins data from the pre-migration trees, intermediate reviews,
and the last mainline snapshot before the microbiology graph revisions.
The archive contains only data, so a shallow checkout or a squash does not
need the original commits. Never extract files to the working tree.
"""

from __future__ import annotations

import csv
import hashlib
import tarfile
from collections.abc import Iterable
from functools import cache
from pathlib import Path

import yaml

from scripts.audit_causal_graphs import _components, _topology
from traitmech.validation.write_validated import validate_trait

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests/fixtures/migrations"
REVISION = "664f5de69dcfc2125e84653a9ca1ebd835436b36"


# The September evidence reviews and connectors landed together in #664.
BEFORE_REVIEW = "e3ba85acc72b840cc0d990ba54271ffce7f6e7fb"
BEFORE_PHYSIOLOGY = "f7060de1226f1e95aed4ad454b31a0e0dadc838f"
AFTER_PHYSIOLOGY = "134967a364f7a38693a6f9407db6863975a9861a"


@cache
def _inputs() -> dict[str, dict[str, bytes]]:
    """Verify every archive entry against the adjacent manifest before use."""
    snapshots: dict[str, dict[str, bytes]] = {}
    with (
        (FIXTURES / "manifest.tsv").open(encoding="utf-8", newline="") as manifest,
        tarfile.open(FIXTURES / "inputs.tar.xz", "r|xz") as bundle,
    ):
        rows = csv.DictReader(manifest, delimiter="\t")
        for row, member in zip(rows, bundle, strict=True):
            revision, path = row["commit"], row["path"]
            assert member.isfile() and member.name == f"{revision}/{path}", member.name
            assert path.startswith(("data/traits/", "research/", "history/records/"))
            assert ".." not in Path(path).parts
            snapshot = snapshots.setdefault(revision, {})
            assert path not in snapshot, member.name
            stream = bundle.extractfile(member)
            assert stream is not None
            data = stream.read()
            assert hashlib.sha256(data).hexdigest() == row["sha256"], member.name
            snapshot[path] = data
    return snapshots


def historical_bytes(revision: str, path: str) -> bytes:
    """Return immutable bytes. Each YAML parse creates an independent document."""
    return _inputs()[revision][path]


def historical_trait(slug: str, revision: str) -> dict:
    return yaml.safe_load(historical_bytes(revision, f"data/traits/{slug}.yaml"))


def before_connector(slug: str) -> dict:
    """A frozen intermediate between the two steps squashed into #664."""
    name = slug.split("/")[-1]
    path = ROOT / "tests" / "fixtures" / f"{name}_before_connect_183.yaml"
    return yaml.safe_load(path.read_bytes())


@cache
def trait_snapshot(revision: str = REVISION) -> dict[str, bytes]:
    return {
        path: data for path, data in _inputs()[revision].items()
        if path.startswith("data/traits/") and path.endswith(".yaml")
    }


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
