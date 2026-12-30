"""Regression tests for the temperature-range-mid4 review in issue #183."""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest

from tests.graph_migration_snapshot import BEFORE_REVIEW, before_connector, historical_trait

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from review_temperature_range_mid4_graph_183 import (  # noqa: E402
    ACTION,
    EDGE_REPLACEMENTS,
    NODE_REPLACEMENTS,
    SLUG,
    TIMESTAMP,
    _edge_key,
    transform,
)


def _before() -> dict:
    return historical_trait(SLUG, BEFORE_REVIEW)


def _transform_from_before() -> dict:
    doc = _before()

    assert transform(SLUG, doc)
    return doc


def _has_curation_event(doc: dict, action: str, timestamp: str) -> bool:
    return any(
        event.get("action") == action and event.get("timestamp") == timestamp
        for event in doc["curation_history"]
    )


def test_review_sources_and_grounds_warm_mesophile_edges():
    doc = _transform_from_before()
    graph = doc["causal_graphs"][0]
    nodes = {node["node_id"] for node in graph["nodes"]}
    by_key = {_edge_key(edge): edge for edge in graph["edges"]}

    assert _has_curation_event(doc, ACTION, TIMESTAMP)
    assert "membrane_lipid_composition" not in nodes
    assert "chaperone_systems" not in nodes
    assert {
        ("membrane_fluidity", "requires", "compensatory_adaptation"),
        ("rpoh_regulon", "induces", "chaperone_systems"),
    }.isdisjoint(by_key)

    for replacement in EDGE_REPLACEMENTS:
        expected = replacement["after"]
        assert by_key[_edge_key(expected)] == expected
        assert all(item.get("reference") for item in expected["evidence"])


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


def test_refuses_source_node_drift_before_migration():
    doc = _before()
    graph = doc["causal_graphs"][0]
    next(
        node
        for node in graph["nodes"]
        if node["node_id"] == NODE_REPLACEMENTS[0]["before"]["node_id"]
    )["label"] = "drift"

    with pytest.raises(ValueError, match="source node drifted"):
        transform(SLUG, doc)


def test_refuses_migrated_edge_drift_after_migration():
    doc = _transform_from_before()
    graph = doc["causal_graphs"][0]
    key = _edge_key(EDGE_REPLACEMENTS[1]["after"])
    next(edge for edge in graph["edges"] if _edge_key(edge) == key)["description"] = "drift"

    with pytest.raises(ValueError, match="migrated edge drifted"):
        transform(SLUG, doc)


def test_refuses_partial_replay():
    doc = _before()
    graph = doc["causal_graphs"][0]
    replacement = EDGE_REPLACEMENTS[7]
    old_key = _edge_key(replacement["before"])
    graph["edges"] = [
        copy.deepcopy(replacement["after"]) if _edge_key(edge) == old_key else edge
        for edge in graph["edges"]
    ]

    with pytest.raises(ValueError, match="partial evidence replay"):
        transform(SLUG, doc)


def test_review_reproduces_the_frozen_connector_input():
    assert _transform_from_before() == before_connector(SLUG)
