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


def _current(slug: str = SLUG) -> dict:
    path = ROOT / "data" / "traits" / f"{slug}.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _graph(doc: dict, scope: str) -> dict:
    (graph,) = (g for g in doc["causal_graphs"] if g["scope_status"] == scope)
    return graph


def _before() -> dict:
    # The live record has since been re-curated. Exercise the original migration
    # against its actual source graph, including the untouched outer membrane edge.
    path = ROOT / "tests" / "fixtures" / "gram_stain_before_183.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def test_historical_migration_refuses_to_overwrite_the_current_review():
    doc = _current()
    original = copy.deepcopy(doc)
    with pytest.raises(ValueError, match="expected exactly one graph"):
        transform(SLUG, doc)
    assert doc == original


def test_historical_migration_also_rejects_the_revised_classification_alone():
    doc = _current()
    doc["causal_graphs"] = [_graph(doc, "NONMECHANISTIC")]
    original = copy.deepcopy(doc)
    with pytest.raises(ValueError, match="missing source edge"):
        transform(SLUG, doc)
    assert doc == original


def test_gram_reaction_classes_and_marker_observations():
    graph = _graph(_current(), "NONMECHANISTIC")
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


def test_wall_retention_and_marker_escape_have_distinct_physical_drivers():
    parent = _graph(_current(), "PHYSICAL_MECHANISM")
    positive = _current("morphology/gram_positive")
    classification = _graph(positive, "NONMECHANISTIC")
    retention = _graph(positive, "PHYSICAL_MECHANISM")
    assert "physical_driver" not in classification
    assert parent["physical_driver"] == "gram_marker_envelope_openings"
    assert retention["physical_driver"] == "bacillus_wall_barrier_to_marker_loss"

    (trait,) = (n for n in retention["nodes"] if n["node_type"] == "TRAIT")
    assert trait["grounding"] == positive["identifier"] == "METPO:1000698"
    incoming = {e["subject"]: e for e in retention["edges"] if e["object"] == trait["node_id"]}
    barrier = incoming[retention["physical_driver"]]
    deposit = incoming["bacillus_inner_marker_deposit"]
    assert barrier["predicate_id"] == "biolink:causes"
    assert deposit["predicate_id"] == "RO:0002326"  # contributes to
    (example,) = (e for e in positive["canonical_examples"] if e["taxon_id"] == "NCBITaxon:1423")
    assert example["reference"] == "DOI:10.1128/jb.156.2.846-858.1983"
    for edge in (barrier, deposit):
        assert any(item["reference"] == example["reference"] for item in edge["evidence"])
    assert any("cell surface" in item["snippet"] for item in barrier["evidence"])
    assert any("retained by the cell wall" in item["snippet"] for item in barrier["evidence"])


def test_gram_negative_marker_loss_distinguishes_the_two_deposits():
    negative = _current("morphology/gram_negative")
    classification = _graph(negative, "NONMECHANISTIC")
    mechanism = _graph(negative, "PHYSICAL_MECHANISM")
    parent = _graph(_current(), "PHYSICAL_MECHANISM")
    assert "physical_driver" not in classification
    assert mechanism["physical_driver"] == parent["physical_driver"]
    assert mechanism["physical_driver"] == "gram_marker_envelope_openings"
    (trait,) = (n for n in mechanism["nodes"] if n["node_type"] == "TRAIT")
    assert trait["grounding"] == negative["identifier"] == "METPO:1000699"

    leakage = "gram_marker_leakage"
    surface = "gram_marker_surface_clearance"
    edges = {(e["subject"], e["object"]): e for e in mechanism["edges"]}
    assert {pair: e["predicate_id"] for pair, e in edges.items()} == {
        (mechanism["physical_driver"], leakage): "biolink:causes",
        (leakage, trait["node_id"]): "biolink:causes",
        (surface, trait["node_id"]): "RO:0002326",
    }
    (example,) = (e for e in negative["canonical_examples"] if e["taxon_id"] == "NCBITaxon:562")
    for edge in mechanism["edges"]:
        assert any(item["reference"] == example["reference"] for item in edge["evidence"])
    passage = edges[mechanism["physical_driver"], leakage]
    assert any("through which leaked" in item["snippet"] for item in passage["evidence"])
    clearing = edges[surface, trait["node_id"]]
    assert any("surface-bound and cellular" in item["snippet"] for item in clearing["evidence"])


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
