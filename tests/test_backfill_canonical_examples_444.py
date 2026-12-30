"""Regression tests for the final canonical-example queue migration (#444)."""

from __future__ import annotations

import hashlib
import json
import sys
from functools import partial
from pathlib import Path

import pytest
import yaml

from tests.graph_migration_snapshot import historical_bytes, historical_trait, trait_snapshot

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import backfill_canonical_examples_444 as migration  # noqa: E402
import repair_legacy_canonical_citations_1626 as citation_repair  # noqa: E402


# #597 landed the 89-record backfill. The later #444 replay guard also
# recognizes reviewed successors, including the Dec 17 cell-width review.
BEFORE = "12603d53107eed59e4ba8f905e2bda30cafb8af6"
AFTER = "385a0648c6402e9442c5d848fcacfdc4e6f0f223"
REVIEWED = "c5d66c8022dc721c4d01e7e2db402fb654f3045f"


def _stage_corpus(root, revision, monkeypatch):
    # Use the full historical corpus so the queue can detect unexpected rows.
    for relative, content in trait_snapshot(revision).items():
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
    monkeypatch.setattr(migration, "REPO_ROOT", root)
    monkeypatch.setattr(
        migration, "build_queue",
        partial(migration.build_queue, source=root / "data/traits", research_dir=root / "research"),
    )


@pytest.fixture
def reviewed(tmp_path, monkeypatch):
    _stage_corpus(tmp_path, REVIEWED, monkeypatch)
    for slug in migration.TRANCHE.keys() | migration.DEFERRED.keys():
        doc = historical_trait(slug, REVIEWED)
        day = doc["curation_history"][-1]["timestamp"][:10]
        name = f"research/{Path(slug).name}-causal-sources-{day}.json"
        ledger = [{**migration.SOURCES[k], "note": note} for k, note in migration.TRANCHE.get(slug, [])]
        if doc.get("canonical_examples", []) == ledger or slug == "environment/halophily_preference":
            continue
        manifest = historical_bytes(REVIEWED, name)
        for rel in [name, *json.loads(manifest)["history_records"]]:
            target = tmp_path / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(historical_bytes(REVIEWED, rel))
    return tmp_path


def _trait(slug: str) -> dict:
    return yaml.safe_load((ROOT / "data" / "traits" / f"{slug}.yaml").read_text())


def test_ledger_covers_the_exact_89_record_baseline() -> None:
    migration.validate_ledger()
    assert len(migration.TRANCHE) == 85
    assert len(migration.DEFERRED) == 4
    assert len(set(migration.TRANCHE) | set(migration.DEFERRED)) == 89


def test_all_populated_records_match_the_source_ledger(reviewed) -> None:
    for slug, rows in migration.TRANCHE.items():
        expected = [
            {**migration.SOURCES[source_key], "note": note}
            for source_key, note in rows
        ]
        doc = historical_trait(slug, REVIEWED)
        # Preserve the frozen migration ledger while requiring its exact reviewed successor.
        if slug == "environment/halophily_preference":
            spec = citation_repair.SPECS[slug]
            assert expected.count(spec["before"]) == 1
            review = citation_repair.REVIEW_SPECS[spec["identity"]["identifier"]]
            expected[expected.index(spec["before"])] = review["after_examples"][1]
            assert citation_repair.event(spec["changes"]) in doc["curation_history"]
            assert citation_repair.event(
                review["changes"], action=citation_repair.REVIEW_ACTION,
                timestamp=citation_repair.REVIEW_TIMESTAMP,
            ) in doc["curation_history"]
        if doc["canonical_examples"] != expected:
            path = reviewed / "data" / "traits" / f"{slug}.yaml"
            assert migration.is_causal_successor(slug, path, doc), slug
        assert any(
            event["action"] == migration.ADD_ACTION and "issue #444" in event["changes"]
            for event in doc["curation_history"]
        ), slug


def test_the_four_reviewed_evidence_gaps_leave_the_live_queue(reviewed) -> None:
    assert migration.expected_queue() == set()
    for slug in migration.DEFERRED:
        doc = historical_trait(slug, REVIEWED)
        if doc.get("canonical_examples"):
            path = reviewed / "data" / "traits" / f"{slug}.yaml"
            assert migration.is_causal_successor(slug, path, doc), slug
        assert any(
            event["action"] == migration.DEFER_ACTION
            and "No paid research was used" in event["changes"]
            for event in doc["curation_history"]
        ), slug


def test_migration_is_idempotent_after_application(tmp_path, monkeypatch) -> None:
    _stage_corpus(tmp_path, BEFORE, monkeypatch)
    planned = migration.TRANCHE.keys() | migration.DEFERRED.keys()
    assert migration.expected_queue() == planned
    assert migration.apply(write=True) == 0
    applied = {}
    for slug in planned:
        path = tmp_path / "data/traits" / f"{slug}.yaml"
        applied[path] = path.read_bytes()
        assert yaml.safe_load(applied[path]) == historical_trait(slug, AFTER), slug
    assert migration.expected_queue() == set()
    assert migration.apply(write=False) == 0
    assert migration.apply(write=True) == 0
    for path, original in applied.items():
        assert path.read_bytes() == original, path


def test_reviewed_successors_preserve_dry_run_idempotence(reviewed):
    assert migration.apply(write=False) == 0


@pytest.mark.parametrize("drift", [None, "target", "other_example", "identity", "history"])
def test_reviewed_citation_successor_replay_is_exact(tmp_path, monkeypatch, drift):
    slug = "environment/halophily_preference"
    doc = _trait(slug)
    if drift == "target":
        doc["canonical_examples"][1]["note"] = "Unreviewed claim"
    elif drift == "other_example":
        doc["canonical_examples"][0]["reference"] = "PMID:1"
    elif drift == "identity":
        doc["definition"] = "Different scope"
    elif drift == "history":
        doc["curation_history"] = [
            row for row in doc["curation_history"] if row["action"] != citation_repair.REVIEW_ACTION
        ]
    path = tmp_path / "data/traits" / f"{slug}.yaml"
    path.parent.mkdir(parents=True)
    path.write_text(yaml.safe_dump(doc, sort_keys=False))
    before = path.read_bytes()
    monkeypatch.setattr(migration, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(migration, "TRANCHE", {slug: migration.TRANCHE[slug]})
    monkeypatch.setattr(migration, "DEFERRED", {})
    monkeypatch.setattr(migration, "validate_ledger", lambda: None)
    monkeypatch.setattr(migration, "expected_queue", set)

    def unexpected_write(*_args):
        pytest.fail("reviewed successor must never be rewritten by the old migration")

    monkeypatch.setattr(migration, "_write", unexpected_write)
    if drift:
        with pytest.raises(ValueError):
            migration.apply(write=True)
    else:
        assert migration.apply(write=True) == 0
    assert path.read_bytes() == before


@pytest.mark.parametrize(
    "drift", [None, "note", "identifier", "history", "manifest", "source", "sections", "target"]
)
@pytest.mark.parametrize(
    "slug",
    [
        "morphology/cell_width_small",
        "environment/temperature_delta_very_low",
        "environment/temperature_delta_low",
    ],
)
def test_causal_successor_is_an_exact_no_op(tmp_path, monkeypatch, drift, slug):
    doc = historical_trait(slug, REVIEWED)
    record = Path("data/traits") / f"{slug}.yaml"
    path = tmp_path / record
    path.parent.mkdir(parents=True)
    path.write_bytes(historical_bytes(REVIEWED, str(record)))
    day = doc["curation_history"][-1]["timestamp"][:10]
    source = Path("research") / f"{path.stem}-causal-sources-{day}.json"
    manifest = json.loads(historical_bytes(REVIEWED, str(source)))
    history = Path(manifest["history_records"][0])
    change = yaml.safe_load(historical_bytes(REVIEWED, str(history)))
    if drift == "note":
        doc["canonical_examples"][0]["note"] = "Unsupported change"
    elif drift == "identifier":
        doc["identifier"] = "METPO:1000887"
    elif drift == "history":
        doc["curation_history"].pop()
    elif drift == "manifest":
        manifest["targets"][0]["sha256"] = "0" * 64
    elif drift == "source":
        manifest["sources"] = []
    elif drift == "target":
        change["target"]["path"] = "data/traits/morphology/cell_length_small.yaml"
    elif drift == "sections":
        change["events"][0]["sections"].remove("canonical_examples")
    if drift in {"note", "identifier", "history"}:
        path.write_text(yaml.safe_dump(doc, sort_keys=False))
    (tmp_path / source).parent.mkdir()
    (tmp_path / source).write_text(json.dumps(manifest))
    (tmp_path / history).parent.mkdir(parents=True)
    (tmp_path / history).write_text(yaml.safe_dump(change))
    monkeypatch.setattr(migration, "REPO_ROOT", tmp_path)
    deferred = slug in migration.DEFERRED
    original = {} if deferred else {slug: migration.TRANCHE[slug]}
    gaps = {slug: migration.DEFERRED[slug]} if deferred else {}
    monkeypatch.setattr(migration, "TRANCHE", original)
    monkeypatch.setattr(migration, "DEFERRED", gaps)
    monkeypatch.setattr(migration, "validate_ledger", lambda: None)
    monkeypatch.setattr(migration, "expected_queue", set)
    monkeypatch.setattr(migration, "_write", lambda *_: pytest.fail("unexpected replay write"))
    before = path.read_bytes()
    if drift:
        error = "deferred record unexpectedly has examples" if deferred else "gained examples"
        with pytest.raises(ValueError, match=error):
            migration.apply(write=True)
    else:
        assert migration.apply(write=True) == 0
    assert path.read_bytes() == before


def test_later_reviews_only_filter_the_historical_queue(monkeypatch):
    current = [
        {"category": "other", "slug": slug, "action": migration.ADD_ACTION}
        for slug in ("indole_test", "fried_egg_shaped_colony", "new_example_gap")
    ]
    monkeypatch.setattr(migration, "build_queue", lambda: (current, {}))
    assert migration.expected_queue() == {"other/new_example_gap"}
    assert len(current) == 3
    assert migration.POST_444_CANONICAL_EXAMPLE_QUEUE.isdisjoint(
        set(migration.TRANCHE) | set(migration.DEFERRED)
    )


# Later source inventories have distinct names and record either the full
# example list, a count, or a delta. Name each follow-up explicitly. Graph-only
# edits must reproduce the examples from the preceding verified review.
LENGTH_REVIEW = "e5e17b2f4b10f885d0a0052d23feb588e0bb683f"
WIDTH_REVIEW = "c1ad1b36aaf23c2f9bd34859a55ec6aa33c797c9"
GRAM_REVIEW = "d4f04aecfb8050c380ed72c1d585627e8f8bdef7"
GRAPH_ONLY = {
    "morphology/cell_length_large": ("division", LENGTH_REVIEW),
    "morphology/cell_length_medium": ("birth", LENGTH_REVIEW),
    "morphology/cell_length_small": ("birth", LENGTH_REVIEW),
    "morphology/cell_width_large": ("bulge", WIDTH_REVIEW),
    "morphology/cell_width_medium": ("maintenance", WIDTH_REVIEW),
    "morphology/gram_stain": ("marker", GRAM_REVIEW),
}
EXAMPLE_EDITS = {
    "ecology/habitat_association": ("distribution", ["NCBITaxon:335992"]),
    "environment/oxygen_preference": ("formate", ["NCBITaxon:562", "NCBITaxon:83333", "NCBITaxon:190387"]),
    "environment/slightly_halophilic": ("growth", ["NCBITaxon:1431282", "NCBITaxon:587739", "NCBITaxon:200904"]),
    "morphology/cell_width_small": ("media", ["NCBITaxon:596154", "NCBITaxon:565050"]),
}


def _check_follow_up(slug, path, doc, tmp_path):
    examples = doc["canonical_examples"]
    if slug in GRAPH_ONLY:
        topic, revision = GRAPH_ONLY[slug]
        prior = historical_trait(slug, revision)
        prior_file = tmp_path / path.name
        prior_file.write_bytes(historical_bytes(revision, f"data/traits/{slug}.yaml"))
        assert migration.is_causal_successor(slug, prior_file, prior), slug
        assert examples == prior["canonical_examples"], slug
    else:
        topic, taxa = EXAMPLE_EDITS[slug]
        assert [example["taxon_id"] for example in examples] == taxa, slug

    last = doc["curation_history"][-1]
    name = f"{path.stem}-{topic}-sources-{last['timestamp'][:10]}.json"
    manifest = json.loads((ROOT / "research" / name).read_bytes())
    relative = f"data/traits/{slug}.yaml"
    assert manifest["targets"] == [{
        "identifier": doc["identifier"], "path": relative,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }], slug
    sources = {row["identifier"].lower() for row in manifest["sources"]}
    assert all(ex["reference"].lower() in sources for ex in examples), slug
    if "canonical_examples" in manifest:
        assert manifest["canonical_examples"] in (examples, len(examples))
    if "canonical_examples_added" in manifest:
        assert manifest["canonical_examples_added"] == (1 if slug in EXAMPLE_EDITS else 0)
    history, = manifest["history_records"]
    assert Path(history).parent == Path("history/records") / path.stem
    record = yaml.safe_load((ROOT / history).read_bytes())
    assert record["target"] == {"kind": "record", "slug": path.stem, "path": relative}
    assert any(
        event["type"] == "EDIT" and event["outcome"] == "changed"
        and ("canonical_examples" in event["sections"]) == (slug in EXAMPLE_EDITS)
        and name in event["details"] and last["changes"] in event["details"]
        for event in record["events"]
    ), slug


def test_current_examples_keep_the_ledger_or_a_verified_successor(tmp_path):
    for slug in sorted(migration.TRANCHE.keys() | migration.DEFERRED.keys()):
        path = ROOT / "data/traits" / f"{slug}.yaml"
        doc = _trait(slug)
        prior = historical_trait(slug, REVIEWED)
        assert doc["identifier"] == prior["identifier"], slug
        history = prior["curation_history"]
        assert doc["curation_history"][:len(history)] == history, slug
        if slug in GRAPH_ONLY or slug in EXAMPLE_EDITS:
            _check_follow_up(slug, path, doc, tmp_path)
        elif slug == "environment/halophily_preference":
            assert doc["canonical_examples"] == prior["canonical_examples"]
        elif doc.get("canonical_examples") != historical_trait(slug, AFTER).get("canonical_examples"):
            assert migration.is_causal_successor(slug, path, doc), slug
        else:
            assert doc.get("canonical_examples") == prior.get("canonical_examples"), slug


def test_current_queue_keeps_new_gaps_separate_from_the_89_records():
    new_gaps = {"ecology/commensalism", "genomics/druantia_type_iv_system"}
    assert migration.expected_queue() == new_gaps
    assert new_gaps.isdisjoint(migration.TRANCHE.keys() | migration.DEFERRED.keys())
    for slug in new_gaps:
        assert not _trait(slug).get("canonical_examples")
