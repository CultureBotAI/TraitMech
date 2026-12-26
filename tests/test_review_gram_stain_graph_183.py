"""Regression tests for the gram_stain review in issue #183."""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from review_gram_stain_graph_183 import (  # noqa: E402
    ACTION,
    EDGE_ADDITIONS,
    EDGE_REPLACEMENTS,
    NODE_ADDITIONS,
    SLUG,
    _edge_key,
    transform,
)


def _current() -> dict:
    path = ROOT / "data" / "traits" / f"{SLUG}.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _before() -> dict:
    # The live record has since been re-curated. Exercise the original migration
    # against its actual source graph, including the untouched outer membrane edge.
    path = ROOT / "tests" / "fixtures" / "gram_stain_before_183.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def test_historical_migration_refuses_to_overwrite_the_current_review():
    doc = _current()
    original = copy.deepcopy(doc)
    with pytest.raises(ValueError, match="missing source edge"):
        transform(SLUG, doc)
    assert doc == original


def test_gram_reaction_classes_and_marker_observations():
    (graph,) = _current()["causal_graphs"]
    assert graph["scope_status"] == "NONMECHANISTIC"
    nodes = {node["node_id"]: node for node in graph["nodes"]}
    (parent,) = (key for key, node in nodes.items() if node.get("grounding") == "METPO:1000697")
    edges = graph["edges"]
    incoming = [edge for edge in edges if edge["object"] == parent]
    assert all(edge["predicate_id"] == "rdfs:subClassOf" for edge in incoming)
    assert {nodes[edge["subject"]]["grounding"] for edge in incoming} == {
        "METPO:1000698",
        "METPO:1000699",
        "METPO:1000700",
    }

    # The microscopy comparison followed a platinum marker in both species.
    # Its loss coincided with shedding of the outer membrane in E. coli.
    by_key = {_edge_key(edge): edge for edge in edges}
    for state in ("retention_of_primary_cell_stain", "loss_of_primary_cell_stain"):
        edge = by_key["gram_stain_platinum_complex", "associated with", state]
        assert edge["evidence"][0]["reference"] == "DOI:10.1128/jb.156.2.846-858.1983"
    assert ("gram_stain_outer_membrane", "associated with", "loss_of_primary_cell_stain") in by_key
    assert ("primary_crystal_violet", "part of", "gram_test_dye_precipitate") in by_key

    # The corpus connectivity report deliberately skips classification graphs.
    linked = {parent}
    for _ in nodes:
        linked |= {edge["subject"] for edge in edges if edge["object"] in linked}
    assert linked == set(nodes)


def _transform_from_before() -> dict:
    doc = _before()

    assert transform(SLUG, doc)
    return doc


def _has_curation_event(doc: dict, action: str) -> bool:
    return any(event.get("action") == action for event in doc["curation_history"])


def test_review_connects_chemistry_and_retention_edges():
    doc = _transform_from_before()
    graph = doc["causal_graphs"][0]
    nodes = {node["node_id"]: node for node in graph["nodes"]}
    by_key = {_edge_key(edge): edge for edge in graph["edges"]}

    assert _has_curation_event(doc, ACTION)
    assert nodes["crystal_violet_iodine_retention"] == NODE_ADDITIONS[0]
    assert {
        ("crystal_violet", "reacts with", "iodine_mordant"),
        ("crystal_violet_iodine_complex", "is retained by", "peptidoglycan_cell_wall"),
        ("alcohol_decolorization", "removes", "outer_membrane"),
    }.isdisjoint(by_key)

    for replacement in EDGE_REPLACEMENTS:
        expected = replacement["after"]
        assert by_key[_edge_key(expected)] == expected
        assert all(item.get("reference") and item.get("snippet") for item in expected["evidence"])

    for expected in EDGE_ADDITIONS:
        assert by_key[_edge_key(expected)] == expected
        assert all(item.get("reference") and item.get("snippet") for item in expected["evidence"])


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


def test_refuses_added_edge_drift_after_migration():
    doc = _transform_from_before()
    graph = doc["causal_graphs"][0]
    key = _edge_key(EDGE_ADDITIONS[0])
    next(edge for edge in graph["edges"] if _edge_key(edge) == key)["description"] = "drift"

    with pytest.raises(ValueError, match="migrated edge drifted"):
        transform(SLUG, doc)


def test_refuses_partial_node_replay():
    doc = _before()
    graph = doc["causal_graphs"][0]
    graph["nodes"].append(copy.deepcopy(NODE_ADDITIONS[0]))

    with pytest.raises(ValueError, match="partial evidence replay"):
        transform(SLUG, doc)


def test_refuses_partial_edge_replay():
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
