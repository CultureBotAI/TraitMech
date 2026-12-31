"""Regression tests for the eight two-component metabolism graphs in issue #183."""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest

from tests.graph_migration_snapshot import migration_record

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from connect_metabolism_two_component_graphs_183 import (  # noqa: E402
    ACTION,
    ADDITIONS,
    EXPECTED_COMPONENTS,
    TIMESTAMP,
    _components,
    _edge_key,
    transform,
)


def _migration_output(slug: str) -> dict:
    return migration_record(f"data/traits/{slug}.yaml")


def _before(slug: str) -> dict:
    doc = _migration_output(slug)
    graph = doc["causal_graphs"][0]
    new_keys = {_edge_key(edge) for edge in ADDITIONS[slug]}
    graph["edges"] = [
        edge for edge in graph["edges"] if _edge_key(edge) not in new_keys
    ]
    return doc


@pytest.mark.parametrize("slug", sorted(ADDITIONS))
def test_repair_reaches_one_component_with_exact_snippet_backed_edge(slug: str):
    doc = _before(slug)
    assert _components(doc["causal_graphs"][0]) == EXPECTED_COMPONENTS[slug]

    assert transform(slug, doc)

    graph = doc["causal_graphs"][0]
    assert _components(graph) == 1
    by_key = {_edge_key(edge): edge for edge in graph["edges"]}
    for expected in ADDITIONS[slug]:
        assert by_key[_edge_key(expected)] == expected
        assert all(
            item.get("reference") and item.get("snippet")
            for item in expected["evidence"]
        )
    assert {
        "timestamp": TIMESTAMP,
        "curator": "codex",
        "action": ACTION,
    } in [
        {
            "timestamp": event.get("timestamp"),
            "curator": event.get("curator"),
            "action": event.get("action"),
        }
        for event in doc["curation_history"]
    ]


@pytest.mark.parametrize("slug", sorted(ADDITIONS))
def test_repaired_record_is_exactly_idempotent(slug: str):
    doc = _migration_output(slug)
    before = copy.deepcopy(doc)

    assert not transform(slug, doc)
    assert doc == before


def test_refuses_connector_metadata_drift_after_migration():
    slug = "metabolism/respiration"
    doc = _migration_output(slug)
    graph = doc["causal_graphs"][0]
    key = _edge_key(ADDITIONS[slug][0])
    next(edge for edge in graph["edges"] if _edge_key(edge) == key)[
        "description"
    ] = "drift"

    with pytest.raises(ValueError, match="connector drifted"):
        transform(slug, doc)
