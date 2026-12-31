"""Regression tests for the temperature_delta_very_low component repair in issue #183."""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest
import yaml

from tests.graph_migration_snapshot import migration_record

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import connect_temperature_delta_very_low_graph_183 as migration  # noqa: E402
from connect_temperature_delta_very_low_graph_183 import (  # noqa: E402
    ACTION,
    ADDED_EDGES,
    ADDED_NODES,
    EXPECTED_COMPONENTS,
    GRAPH_METADATA_AFTER,
    GRAPH_METADATA_BEFORE,
    SLUG,
    SOURCE_CONNECTOR_EDGES,
    TIMESTAMP,
    _components,
    _edge_key,
    transform,
)


def _current() -> dict:
    path = ROOT / "data" / "traits" / f"{SLUG}.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _before() -> dict:
    doc = migration_record(f"data/traits/{SLUG}.yaml")
    graph = doc["causal_graphs"][0]

    added_node_ids = {node["node_id"] for node in ADDED_NODES}
    added_edge_keys = {_edge_key(edge) for edge in ADDED_EDGES}

    graph.update(GRAPH_METADATA_BEFORE)
    graph["nodes"] = [
        copy.deepcopy(node)
        for node in graph["nodes"]
        if node["node_id"] not in added_node_ids
    ]
    graph["edges"] = [
        copy.deepcopy(edge)
        for edge in graph["edges"]
        if _edge_key(edge) not in added_edge_keys
    ]
    return doc


def _transform_from_before() -> dict:
    doc = _before()
    assert _components(doc["causal_graphs"][0]) == EXPECTED_COMPONENTS

    assert transform(SLUG, doc)
    return doc


def _has_curation_event(doc: dict, action: str, timestamp: str) -> bool:
    return any(
        event.get("action") == action and event.get("timestamp") == timestamp
        for event in doc["curation_history"]
    )


def test_repair_reaches_one_component_with_exact_snippet_backed_edges():
    doc = _transform_from_before()
    graph = doc["causal_graphs"][0]

    assert _components(graph) == 1
    assert {field: graph[field] for field in GRAPH_METADATA_AFTER} == GRAPH_METADATA_AFTER

    nodes = {node["node_id"]: node for node in graph["nodes"]}
    by_key = {_edge_key(edge): edge for edge in graph["edges"]}

    for expected in ADDED_NODES:
        assert nodes[expected["node_id"]] == expected
    for expected in ADDED_EDGES:
        assert by_key[_edge_key(expected)] == expected
        assert all(item.get("reference") and item.get("snippet") for item in expected["evidence"])
    assert _has_curation_event(doc, ACTION, TIMESTAMP)


def test_repaired_record_is_exactly_idempotent():
    doc = _transform_from_before()
    before = copy.deepcopy(doc)

    assert not transform(SLUG, doc)
    assert doc == before


def test_refuses_source_metadata_drift_before_migration():
    doc = _before()
    doc["causal_graphs"][0]["title"] = "drift"

    with pytest.raises(ValueError, match="source graph metadata drifted"):
        transform(SLUG, doc)


def test_refuses_source_connector_drift_before_migration():
    doc = _before()
    graph = doc["causal_graphs"][0]
    key = _edge_key(SOURCE_CONNECTOR_EDGES[0])
    next(edge for edge in graph["edges"] if _edge_key(edge) == key)["description"] = "drift"

    with pytest.raises(ValueError, match="source edge drifted"):
        transform(SLUG, doc)


def test_refuses_added_node_drift_after_migration():
    doc = _transform_from_before()
    graph = doc["causal_graphs"][0]
    node_id = ADDED_NODES[0]["node_id"]
    next(node for node in graph["nodes"] if node["node_id"] == node_id)["label"] = "drift"

    with pytest.raises(ValueError, match="migrated node drifted"):
        transform(SLUG, doc)


def test_refuses_added_edge_drift_after_migration():
    doc = _transform_from_before()
    graph = doc["causal_graphs"][0]
    key = _edge_key(ADDED_EDGES[0])
    next(edge for edge in graph["edges"] if _edge_key(edge) == key)["description"] = "drift"

    with pytest.raises(ValueError, match="migrated edge drifted"):
        transform(SLUG, doc)


def test_refuses_missing_added_endpoint(monkeypatch: pytest.MonkeyPatch):
    doc = _before()
    monkeypatch.setattr(migration, "ADDED_NODES", ADDED_NODES[1:])

    with pytest.raises(ValueError, match="connector endpoint missing"):
        transform(SLUG, doc)


def test_refuses_partial_replay():
    doc = _before()
    doc["causal_graphs"][0]["nodes"].append(copy.deepcopy(ADDED_NODES[0]))

    with pytest.raises(ValueError, match="partial connector replay"):
        transform(SLUG, doc)


def test_replay_leaves_live_record_unchanged():
    doc = _current()
    before = copy.deepcopy(doc)
    original = migration_record(f"data/traits/{SLUG}.yaml")
    if doc["causal_graphs"] == original["causal_graphs"]:
        assert not transform(SLUG, doc)
    else:
        assert _has_curation_event(doc, ACTION, TIMESTAMP)
        with pytest.raises(ValueError, match="expected graph_id"):
            transform(SLUG, doc)
    assert doc == before
