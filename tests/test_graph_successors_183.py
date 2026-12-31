"""Live contracts for the records whose #183 replays use historical inputs."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from scripts import connect_remaining_physiology_graphs_183 as physiology
from tests.graph_migration_snapshot import (
    AFTER_PHYSIOLOGY,
    REVISION,
    check_successor,
    historical_trait,
)

ROOT = Path(__file__).resolve().parents[1]


def _current(slug: str, revision: str = REVISION) -> list[dict]:
    path = f"data/traits/{slug}.yaml"
    current = yaml.safe_load((ROOT / path).read_bytes())
    # The reference already contains the migration event. Keep the entire prefix.
    check_successor(path, historical_trait(slug, revision), current)
    for graph in current["causal_graphs"]:
        assert any(
            n["node_type"] == "TRAIT" and n.get("grounding") == current["identifier"]
            for n in graph["nodes"]
        ), slug
        for edge in graph["edges"]:
            assert all(item.get("reference") for item in edge["evidence"]), slug
    return current["causal_graphs"]


def _supported_edges(graph: dict) -> set[tuple[str, str, str]]:
    return {
        (edge["subject"], edge["predicate"], edge["object"])
        for edge in graph["edges"]
        if all(item.get("snippet") for item in edge["evidence"])
    }


@pytest.mark.parametrize(
    "name,parent",
    [
        ("ph_delta_mid2", "ph_delta"),
        ("ph_delta_mid3", "ph_delta"),
        ("ph_delta_very_low", "ph_delta"),
        ("ph_range_mid2", "ph_range"),
        ("nacl_delta_mid2", "nacl_delta"),
        ("nacl_range_low", "nacl_range"),
        ("temperature_range_mid3", "temperature_range"),
        ("temperature_range_mid4", "temperature_range"),
        ("temperature_delta_very_low", "temperature_delta"),
    ],
)
def test_current_bin_distinguishes_growth_limits_from_their_difference(name, parent):
    graph, = _current(f"environment/{name}")
    assert graph["scope_status"] == "NONMECHANISTIC"
    edges = _supported_edges(graph)
    assert len(edges) == len(graph["edges"])
    assert (name, "is a", parent) in edges
    if name.startswith("temperature_range"):
        assert ("measured_growth_rate", "associated with", name) in edges
    elif name.startswith("temperature_delta"):
        assert ("growth_temperature_interval", "defines", name) in edges
    else:
        variable = name.split("_")[0]
        assert (f"{variable}_range", "defines", f"{variable}_delta") in edges


def test_current_nacl_delta_is_the_difference_of_growth_limits():
    graph, = _current("environment/nacl_delta")
    assert graph["scope_status"] == "NONMECHANISTIC"
    edges = _supported_edges(graph)
    assert ("nacl_range", "defines", "nacl_delta") in edges
    assert ("nacl_delta", "is a", "difference_of_growth_limits") in edges


@pytest.mark.parametrize(
    "size,measured", [("small", "k12_short_birth_length"), ("large", "k12_long_predivision_rod")]
)
def test_current_length_keeps_measurement_and_division_mechanism_separate(size, measured):
    graphs = _current(f"morphology/cell_length_{size}")
    trait = f"cell_length_{size}_trait"
    context, = (g for g in graphs if g["scope_status"] == "NONMECHANISTIC")
    mechanism, = (g for g in graphs if g["scope_status"] == "MECHANISTIC")
    assert (trait, "is a", "cell_length_trait") in _supported_edges(context)
    edges = _supported_edges(mechanism)
    assert ("ftsz", "regulates", "length_cytokinesis") in edges
    assert (measured, "confers", trait) in edges


def test_current_oxidative_stress_has_two_independent_supported_responses():
    graphs = _current("physiology/oxidative_stress_response")
    assert all(g["scope_status"] == "MECHANISTIC" for g in graphs)
    responses = {
        subject
        for graph in graphs
        for subject, predicate, obj in _supported_edges(graph)
        if predicate == "confers" and obj == "oxidative_stress_response_trait"
    }
    assert responses == {"oxidative_stress_process", "yeast_response_to_hydrogen_peroxide"}
    assert len(graphs) == 2


@pytest.mark.parametrize("slug", sorted(physiology.ADDITIONS))
def test_current_physiology_connectors_or_reviewed_carbon_source(slug):
    graph, = _current(slug, AFTER_PHYSIOLOGY)
    assert graph["scope_status"] == "MECHANISTIC"
    if slug in {"physiology/antibiotic_resistance", "physiology/natural_competence"}:
        for edge in physiology.ADDITIONS[slug]:
            assert edge in graph["edges"]
            assert physiology._edge_key(edge) in _supported_edges(graph)
    else:
        substrate = {"physiology/methanotrophic": "methane", "physiology/methylotrophic": "methanol"}
        trait = slug.split("/")[1] + "_trait"
        assert (trait, "has carbon source", substrate[slug]) in _supported_edges(graph)
