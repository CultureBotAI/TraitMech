"""Regression tests for the oxidative_stress_response review in issue #183."""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest

from tests.graph_migration_snapshot import BEFORE_REVIEW, historical_trait

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from review_oxidative_stress_response_graph_183 import (  # noqa: E402
    ACTION,
    EDGE_REPLACEMENTS,
    RECORD_EVIDENCE_REPLACEMENTS,
    SLUG,
    _edge_key,
    transform,
)


def _before() -> dict:
    return historical_trait(SLUG, BEFORE_REVIEW)


def _transform_from_before() -> dict:
    doc = _before()

    assert transform(SLUG, doc)
    return doc


def _has_curation_event(doc: dict, action: str) -> bool:
    return any(event.get("action") == action for event in doc["curation_history"])


def test_review_adds_snippets_to_oxidative_stress_response_edges():
    doc = _transform_from_before()
    graph = doc["causal_graphs"][0]
    by_key = {_edge_key(edge): edge for edge in graph["edges"]}

    assert _has_curation_event(doc, ACTION)
    assert all("snippet" in evidence for evidence in doc["evidence"])

    for replacement in EDGE_REPLACEMENTS:
        expected = replacement["after"]
        assert by_key[_edge_key(expected)] == expected
        assert all(item.get("reference") and item.get("snippet") for item in expected["evidence"])


def test_repaired_record_is_exactly_idempotent():
    doc = _transform_from_before()
    before = copy.deepcopy(doc)

    assert not transform(SLUG, doc)
    assert doc == before


def test_refuses_source_record_evidence_drift_before_migration():
    doc = _before()
    doc["evidence"][0]["notes"] = "drift"

    with pytest.raises(ValueError, match="missing source record evidence"):
        transform(SLUG, doc)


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
    replacement = RECORD_EVIDENCE_REPLACEMENTS[0]
    doc["evidence"] = [
        copy.deepcopy(replacement["after"]) if item == replacement["before"] else item
        for item in doc["evidence"]
    ]

    with pytest.raises(ValueError, match="partial evidence replay"):
        transform(SLUG, doc)
