"""Regression tests for the ring_shaped review in issue #183."""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest
import yaml

from tests.graph_migration_snapshot import migration_record

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from review_ring_shaped_graph_183 import (  # noqa: E402
    ACTION,
    BACTOFILIN_LMDC_MODULE_NODE,
    EDGE_REPLACEMENTS,
    NODE_REPLACEMENTS,
    SLUG,
    _edge_key,
    transform,
)


def _current() -> dict:
    path = ROOT / "data" / "traits" / f"{SLUG}.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _before() -> dict:
    doc = migration_record(f"data/traits/{SLUG}.yaml")
    graph = doc["causal_graphs"][0]
    after_nodes_by_id = {
        replacement["after"]["node_id"]: replacement["before"] for replacement in NODE_REPLACEMENTS
    }
    after_edges_by_key = {
        _edge_key(replacement["after"]): replacement["before"] for replacement in EDGE_REPLACEMENTS
    }

    graph["nodes"] = [
        copy.deepcopy(after_nodes_by_id.get(node["node_id"], node)) for node in graph["nodes"]
    ]
    graph["edges"] = [
        copy.deepcopy(after_edges_by_key.get(_edge_key(edge), edge)) for edge in graph["edges"]
    ]
    return doc


def _transform_from_before() -> dict:
    doc = _before()

    assert transform(SLUG, doc)
    return doc


def _has_curation_event(doc: dict, action: str) -> bool:
    return any(event.get("action") == action for event in doc["curation_history"])


def test_review_adds_snippets_and_grounds_ring_shaped_edges():
    doc = _transform_from_before()
    graph = doc["causal_graphs"][0]
    nodes = {node["node_id"]: node for node in graph["nodes"]}
    by_key = {_edge_key(edge): edge for edge in graph["edges"]}
    changed_keys = {
        _edge_key(replacement["before"])
        for replacement in EDGE_REPLACEMENTS
        if _edge_key(replacement["before"]) != _edge_key(replacement["after"])
    }

    assert _has_curation_event(doc, ACTION)
    assert nodes["bactofilin_lmdc_module"] == BACTOFILIN_LMDC_MODULE_NODE
    assert changed_keys.isdisjoint(by_key)

    for replacement in EDGE_REPLACEMENTS:
        expected = replacement["after"]
        assert by_key[_edge_key(expected)] == expected
        assert all(item.get("reference") and item.get("snippet") for item in expected["evidence"])
        assert all("..." not in item["snippet"] for item in expected["evidence"])


def test_repaired_record_is_exactly_idempotent():
    doc = _transform_from_before()
    before = copy.deepcopy(doc)

    assert not transform(SLUG, doc)
    assert doc == before


def test_refuses_source_edge_drift_before_migration():
    doc = _before()
    graph = doc["causal_graphs"][0]
    key = _edge_key(EDGE_REPLACEMENTS[0]["before"])
    next(edge for edge in graph["edges"] if _edge_key(edge) == key)["description"] = "drift"

    with pytest.raises(ValueError, match="source edge drifted"):
        transform(SLUG, doc)


def test_refuses_migrated_edge_drift_after_migration():
    doc = _transform_from_before()
    graph = doc["causal_graphs"][0]
    key = _edge_key(EDGE_REPLACEMENTS[0]["after"])
    next(edge for edge in graph["edges"] if _edge_key(edge) == key)["description"] = "drift"

    with pytest.raises(ValueError, match="migrated edge drifted"):
        transform(SLUG, doc)


def test_refuses_partial_replay():
    doc = _before()
    graph = doc["causal_graphs"][0]
    replacement = EDGE_REPLACEMENTS[0]
    old_key = _edge_key(replacement["before"])
    graph["edges"] = [
        copy.deepcopy(replacement["after"]) if _edge_key(edge) == old_key else edge
        for edge in graph["edges"]
    ]

    with pytest.raises(ValueError, match="partial evidence replay"):
        transform(SLUG, doc)


def test_replay_leaves_live_record_unchanged():
    doc = _current()
    before = copy.deepcopy(doc)
    original = migration_record(f"data/traits/{SLUG}.yaml")
    graph = doc["causal_graphs"][0]
    if graph["graph_id"] == original["causal_graphs"][0]["graph_id"]:
        assert not transform(SLUG, doc)
    else:
        assert doc["causal_graphs"] != original["causal_graphs"]
        assert any(event["action"] == ACTION for event in doc["curation_history"][:-1])
        with pytest.raises(ValueError, match="expected graph_id"):
            transform(SLUG, doc)
    assert doc == before
