"""Regression tests for four remaining physiology graph repairs in #183."""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest
from tests.graph_migration_snapshot import (
    AFTER_PHYSIOLOGY,
    BEFORE_PHYSIOLOGY,
    historical_trait,
)

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from connect_remaining_physiology_graphs_183 import (  # noqa: E402
    ACTION,
    ADDITIONS,
    EXPECTED_COMPONENTS,
    _components,
    _edge_key,
    transform,
)


def _before(slug: str) -> dict:
    return historical_trait(slug, BEFORE_PHYSIOLOGY)


@pytest.mark.parametrize("slug", sorted(ADDITIONS))
def test_repair_reaches_one_component(slug: str):
    doc = _before(slug)
    assert _components(doc["causal_graphs"][0]) == EXPECTED_COMPONENTS[slug]
    assert transform(slug, doc)
    assert _components(doc["causal_graphs"][0]) == 1
    assert doc["curation_history"][-1]["action"] == ACTION
    assert doc == historical_trait(slug, AFTER_PHYSIOLOGY)


@pytest.mark.parametrize("slug", sorted(ADDITIONS))
def test_repair_is_exactly_idempotent(slug: str):
    doc = historical_trait(slug, AFTER_PHYSIOLOGY)
    before = copy.deepcopy(doc)
    assert not transform(slug, doc)
    assert doc == before


def test_refuses_partial_replay():
    slug = "physiology/antibiotic_resistance"
    doc = _before(slug)
    doc["causal_graphs"][0]["edges"].append(copy.deepcopy(ADDITIONS[slug][0]))
    with pytest.raises(ValueError, match="partial connector replay"):
        transform(slug, doc)


def test_refuses_connector_drift():
    slug = "physiology/natural_competence"
    doc = historical_trait(slug, AFTER_PHYSIOLOGY)
    key = _edge_key(ADDITIONS[slug][0])
    next(edge for edge in doc["causal_graphs"][0]["edges"] if _edge_key(edge) == key)["description"] = "drift"
    with pytest.raises(ValueError, match="connector drifted"):
        transform(slug, doc)
