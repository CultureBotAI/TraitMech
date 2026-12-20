"""The physical exception needs its own positive evidence and a directed cause."""

from __future__ import annotations

import sys
from copy import deepcopy
from pathlib import Path

import pytest
import yaml

from traitmech.validation.write_validated import (
    ValidationFailedError,
    validate_trait,
    write_validated_trait,
)

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from audit_causal_graphs import audit, connectivity_rows  # noqa: E402
from audit_graph_protein_taxa import gate_exit_code, graph_row  # noqa: E402
from trait_causal_graph import causal_graphs_for_template  # noqa: E402
from validate_strict import validate_one  # noqa: E402


@pytest.fixture
def record():
    """Synthetic fixture. The publication and all observations are placeholders."""
    return {
        "identifier": "traitmech:000001",
        "label": "passive settling",
        "trait_category": "PHYSIOLOGY",
        "term_kind": "CLASS",
        "mapping_status": "PROPOSED",
        "canonical_examples": [{
            "taxon_id": "NCBITaxon:123",
            "taxon_label": "Example alga",
            "reference": "https://doi.org/10.1000/SETTLING",
        }],
        "causal_graphs": [{
            "graph_id": "passive_settling",
            "scope_status": "PHYSICAL_MECHANISM",
            "scope_notes": "The study reports passive displacement only.",
            "physical_driver": "density",
            "nodes": [
                {"node_id": "density", "label": "density difference", "node_type": "QUALITY",
                 "description": "The cell is denser than the fluid."},
                {"node_id": "result", "label": "passive settling", "node_type": "TRAIT",
                 "grounding": "traitmech:000001"},
            ],
            "edges": [{
                "subject": "density", "predicate": "causes", "object": "result",
                "predicate_id": "biolink:causes",
                "evidence": [{
                    "reference": "DOI:10.1000/settling",
                    "snippet": "The denser particles sank.",
                    "notes": "The observation links the density difference to displacement.",
                }],
            }],
        }],
    }


def test_physical_scope_round_trip_and_reports(record, tmp_path):
    path = tmp_path / "settling.yaml"
    write_validated_trait(record, path)
    assert yaml.safe_load(path.read_text()) == record
    assert validate_one(path) == []
    row = graph_row(path.name, record, record["causal_graphs"][0])
    assert row["status"] == "PHYSICAL_MECHANISM"
    assert row["protein_nodes"] == row["protein_examples"] == 0
    assert gate_exit_code([row], "any") == 0
    assert audit([(path.name, record)]) == []
    assert connectivity_rows([(path.name, record)])[0]["components"] == "1"
    rendered, = causal_graphs_for_template(record)
    assert rendered["physical_driver"] == "density difference"


@pytest.mark.parametrize(("path", "value", "reason"), [
    (("scope_notes",), " ", "scope_notes"),
    (("physical_driver",), "unknown", "local node"),
    (("physical_driver",), "result", "driving physical"),
    (("nodes", 0, "description"), " ", "driving physical"),
    (("nodes", 0, "node_type"), "GENE_OR_PROTEIN", "outside the physical scope"),
    (("nodes", 0, "node_type"), "RNA", "outside the physical scope"),
    (("nodes", 0, "gene_symbols"), ["abc"], "outside the physical scope"),
    (("nodes", 1, "grounding"), "METPO:1000059", "grounded to this record"),
    (("edges", 0, "evidence", 0, "reference"), "UniProtKB:Q12345", "DOI or PMID"),
    (("edges", 0, "evidence", 0, "reference"), "PMID:1234", "canonical taxon"),
    (("edges", 0, "evidence", 0, "snippet"), " ", "snippet"),
    (("edges", 0, "evidence", 0, "notes"), "", "notes"),
    (("edges", 0, "predicate_id"), "biolink:related_to", "biolink:causes"),
    (("nodes", 0, "grounding"), "UniProtKB:P12345", "outside the physical scope"),
    (("nodes", 0, "grounding"), "InterPro:IPR000001", "outside the physical scope"),
    (("edges", 0, "predicate"), "correlated with", "predicate must match"),
    (("edges", 0, "object"), "density", "distinct local nodes"),
    (("scope_status",), "NONMECHANISTIC", "requires PHYSICAL_MECHANISM"),
    (("scope_status",), "MECHANISTIC", "requires PHYSICAL_MECHANISM"),
])
def test_inconsistent_claims_fail_all_gates(record, tmp_path, path, value, reason):
    graph = record["causal_graphs"][0]
    part = graph
    for key in path[:-1]:
        part = part[key]
    part[path[-1]] = value
    target = tmp_path / "invalid.yaml"
    with pytest.raises(ValidationFailedError, match=reason):
        write_validated_trait(record, target)
    assert not target.exists()
    target.write_text(yaml.safe_dump(record))
    assert any(reason in row["message"] for row in validate_one(target))
    row = graph_row(target.name, record, graph, protected=True)
    assert reason in row["unmet_requirements"]
    assert row["status"] == "ERROR"
    assert gate_exit_code([row], "errors") != 0


def test_scope_alone_cannot_clear_missing_proteins(record):
    graph = record["causal_graphs"][0]
    del graph["physical_driver"]
    assert "physical_driver" in validate_trait(record)[0].message
    assert graph_row("f", record, graph)["status"] == "ERROR"
    graph["scope_status"] = "MECHANISTIC"
    row = graph_row("f", record, graph)
    assert row["status"] == "GAP"
    assert "NO_PROTEIN_EXAMPLE" in row["unmet_requirements"]
    assert "NO_PROTEIN_NODE" in row["unmet_requirements"]


def test_each_edge_and_each_graph_needs_its_own_evidence(record):
    graph = deepcopy(record["causal_graphs"][0])
    record["causal_graphs"].append(graph)
    graph["graph_id"] = "second"
    graph["nodes"].append({"node_id": "fluid", "label": "fluid", "node_type": "STATE"})
    graph["edges"].append({
        "subject": "fluid", "predicate": "affects", "object": "density",
        "evidence": [{"reference": "PMID:23"}],
    })
    errors = validate_trait(record)
    assert len(errors) == 1
    assert "second" in errors[0].message and "edge 1" in errors[0].message
    graph["edges"][1]["evidence"] = []
    assert graph_row("f", record, graph)["status"] == "ERROR"
    graph["edges"] = []
    assert graph_row("f", record, graph)["status"] == "ERROR"


def test_driver_must_lead_to_trait_and_share_a_cited_organism(record):
    graph = record["causal_graphs"][0]
    record["canonical_examples"] = []
    assert "canonical taxon" in graph_row("f", record, graph)["unmet_requirements"]
    graph["edges"][0].update(subject="result", object="density")
    assert any("directed path" in e.message for e in validate_trait(record))


def test_physical_islands_are_still_audited(record):
    graph = record["causal_graphs"][0]
    graph["nodes"].extend({"node_id": k, "node_type": "STATE", "label": k} for k in ("x", "y"))
    graph["edges"].append(dict(graph["edges"][0], subject="x", object="y"))
    corpus = [("f", record)]
    assert connectivity_rows(corpus)[0]["components"] == "2"
    assert "FRAGMENTED_GRAPH" in {finding["defect"] for finding in audit(corpus)}
    assert "no directed path" in graph_row("f", record, graph)["unmet_requirements"]


def test_support_for_a_different_edge_or_a_different_taxon_is_insufficient(record):
    graph = record["causal_graphs"][0]
    graph["nodes"].append({"node_id": "change", "node_type": "STATE", "label": "motion"})
    edge = graph["edges"][0]
    graph["edges"].append(dict(deepcopy(edge), subject="change"))
    edge["object"] = "change"
    edge["evidence"][0]["reference"] = "PMID:234"
    assert "canonical taxon" in graph_row("f", record, graph)["unmet_requirements"]
    record["canonical_examples"][0]["reference"] = "https://pubmed.ncbi.nlm.nih.gov/234/"
    assert validate_trait(record) == []
    record["canonical_examples"][0]["taxon_id"] = "not a taxon"
    assert graph_row("f", record, graph)["status"] == "ERROR"


def test_adding_a_physical_graph_cannot_excuse_a_protein_gap_in_another_graph(record):
    graph = deepcopy(record["causal_graphs"][0])
    graph.update(graph_id="molecular", scope_status="MECHANISTIC")
    del graph["physical_driver"]
    record["causal_graphs"].append(graph)
    rows = [graph_row("f", record, g) for g in record["causal_graphs"]]
    assert [row["status"] for row in rows] == ["PHYSICAL_MECHANISM", "GAP"]
    assert gate_exit_code(rows, "gaps") != 0


def test_an_association_cannot_complete_the_physical_path(record, tmp_path):
    graph = record["causal_graphs"][0]
    graph["nodes"].append({"node_id": "reading", "node_type": "STATE", "label": "reading"})
    edge = graph["edges"][0]
    graph["edges"].append(dict(
        deepcopy(edge), subject="reading", predicate="related to",
        predicate_id="biolink:related_to",
    ))
    edge["object"] = "reading"
    with pytest.raises(ValidationFailedError, match="biolink:causes path"):
        write_validated_trait(record, tmp_path / "association.yaml")
    assert graph_row("f", record, graph)["status"] == "ERROR"

    # A cited detour plus an uncited (for this taxon) direct path is still insufficient.
    direct = dict(deepcopy(edge), object="result")
    direct["evidence"][0]["reference"] = "PMID:1234"
    graph["edges"].append(direct)
    assert "canonical taxon" in graph_row("f", record, graph)["unmet_requirements"]
    graph["edges"][1].update(predicate="causes", predicate_id="biolink:causes")
    assert validate_trait(record) == []
    assert graph_row("f", record, graph)["status"] == "PHYSICAL_MECHANISM"
