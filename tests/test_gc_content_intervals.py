"""The four METPO GC intervals overlap at their endpoints."""

from decimal import Decimal
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "data" / "traits" / "genomics"
# Pinned METPO OWL release of 2026-06-12. The last synonym differs from
# the minInclusive restriction. The formal restrictions govern membership.
CLASSES = {
    "gc_low": ("1000429", "GC_<=42.65", None, "42.65", "35.4"),
    "gc_mid1": ("1000430", "GC_42.65_57.0", "42.65", "57", "43.8"),
    "gc_mid2": ("1000431", "GC_57.0_66.3", "57", "66.3", "61.0"),
    "gc_high": ("1000432", "GC_>66.3", "66.3", None, "72.1"),
}


def _record(slug):
    return yaml.safe_load((DIR / f"{slug}.yaml").read_text(encoding="utf-8"))


def test_parent_graph_identifies_the_four_intervals():
    parent = _record("gc_content")
    assert parent["identifier"] == "METPO:1000127"
    graph, = parent["causal_graphs"]
    terms = {node["node_id"]: node.get("grounding") for node in graph["nodes"]}
    assert {
        (terms[edge["subject"]], terms[edge["object"]])
        for edge in graph["edges"]
        if edge.get("predicate_id") == "rdfs:subClassOf"
    } == {("METPO:" + row[0], parent["identifier"]) for row in CLASSES.values()}


@pytest.mark.parametrize("slug", CLASSES)
def test_gc_interval_keeps_its_identifier_and_uses_an_interior_example(slug):
    number, code, low, high, pct = CLASSES[slug]
    doc = _record(slug)
    assert doc["identifier"] == "METPO:" + number
    assert doc["parent_traits"] == ["METPO:1000127"]
    assert doc["definition_source"] == "https://w3id.org/metpo/" + number
    assert [
        x["synonym_text"] for x in doc["synonyms"]
        if x["source"] == "metpo.owl" and x["synonym_type"] == "RELATED_SYNONYM"
    ] == [code]
    assert all(str(bound) in doc["definition"] for bound in (low, high) if bound)
    assert any(pct in ex["note"] for ex in doc["canonical_examples"])
    assert low is None or Decimal(low) < Decimal(pct)
    assert high is None or Decimal(pct) < Decimal(high)
    graph, = doc["causal_graphs"]
    assert graph["scope_status"] == "NONMECHANISTIC"
    assert any(pct + "%" in node["label"] for node in graph["nodes"])


@pytest.mark.parametrize(
    "left,right,endpoint",
    [
        ("gc_low", "gc_mid1", "42.65"),
        ("gc_mid1", "gc_mid2", "57.0"),
        ("gc_mid2", "gc_high", "66.3"),
    ],
)
def test_neighbouring_definitions_disclose_the_shared_boundary(left, right, endpoint):
    lower = _record(left)
    upper = _record(right)
    for doc, neighbour in ((lower, upper), (upper, lower)):
        assert endpoint + "%" in doc["definition"]
        assert neighbour["label"] in doc["definition"]
