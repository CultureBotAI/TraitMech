"""Regression tests for the first morphology tranche of issue #183."""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest
import yaml

from tests.graph_migration_snapshot import migration_record

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from connect_morphology_graphs_183 import (  # noqa: E402
    ACTION,
    ADDITIONS,
    EXPECTED_COMPONENTS,
    REMOVALS,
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
    graph["edges"] = [edge for edge in graph["edges"] if _edge_key(edge) not in new_keys]

    if slug == "morphology/flagellated":
        graph["nodes"].extend([
            {
                "node_id": "ion_motive_force",
                "label": "ion motive force",
                "node_type": "BIOLOGICAL_PROCESS",
            },
            {
                "node_id": "proton_channel",
                "label": "proton channel",
                "node_type": "MOLECULAR_FUNCTION",
            },
            {
                "node_id": "stator_complex",
                "label": "stator complex",
                "node_type": "GENE_OR_PROTEIN",
            },
        ])
        graph["edges"].extend([
            {
                "subject": "ion_motive_force",
                "predicate": "powers",
                "object": "stator_complex",
                "evidence": [{"reference": "DOI:10.3389/fmicb.2021.659464"}],
            },
            {
                "subject": "stator_complex",
                "predicate": "has function",
                "object": "proton_channel",
                "evidence": [{"reference": "DOI:10.3390/biom14121488"}],
            },
        ])
    doc["curation_history"] = [
        event
        for event in doc.get("curation_history", [])
        if event.get("action") != ACTION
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
    assert doc["curation_history"][-1]["action"] == ACTION


def test_flagellar_motor_island_is_removed_as_out_of_scope():
    slug = "morphology/flagellated"
    doc = _before(slug)

    assert transform(slug, doc)

    graph = doc["causal_graphs"][0]
    node_ids = {node["node_id"] for node in graph["nodes"]}
    edge_keys = {_edge_key(edge) for edge in graph["edges"]}
    assert not (REMOVALS[slug]["nodes"] & node_ids)
    assert not (REMOVALS[slug]["edges"] & edge_keys)


@pytest.mark.parametrize("slug", sorted(ADDITIONS))
def test_repaired_record_is_exactly_idempotent(slug: str):
    doc = _migration_output(slug)
    before = copy.deepcopy(doc)

    assert not transform(slug, doc)
    assert doc == before


def test_refuses_connector_metadata_drift_after_migration():
    slug = "morphology/brown_pigmented"
    doc = _migration_output(slug)
    graph = doc["causal_graphs"][0]
    key = _edge_key(ADDITIONS[slug][0])
    next(edge for edge in graph["edges"] if _edge_key(edge) == key)["description"] = "drift"

    with pytest.raises(ValueError, match="connector drifted"):
        transform(slug, doc)


@pytest.mark.parametrize("slug", sorted(ADDITIONS))
def test_replay_leaves_live_graph_unchanged(slug: str):
    path = ROOT / "data" / "traits" / f"{slug}.yaml"
    doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    original = copy.deepcopy(doc)
    (graph,) = doc["causal_graphs"]
    assert _components(graph) == 1
    keys = {_edge_key(edge) for edge in graph["edges"]}
    connectors = {_edge_key(edge) for edge in ADDITIONS[slug]}
    if connectors <= keys:
        # This graph still has the original connectors. Check all their metadata.
        assert not transform(slug, doc)
    else:
        # Later curation can replace a connected graph. Replaying a historical
        # repair on it must fail before adding any obsolete edge.
        events = doc["curation_history"]
        assert any(event["action"] == ACTION for event in events[:-1])
        with pytest.raises(ValueError, match="does not match exact migration state"):
            transform(slug, doc)
    assert doc == original
