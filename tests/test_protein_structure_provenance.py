"""Closed-schema and citation boundaries for experimental structure examples."""

import copy

import pytest
import yaml

from traitmech.validation.protein_example import primary_reference
from traitmech.validation.write_validated import validate_trait, write_validated_trait


def _record():
    return {
        "identifier": "traitmech:000063", "label": "capsule", "trait_category": "MORPHOLOGY",
        "term_kind": "CLASS", "mapping_status": "REVIEWED",
        "causal_graphs": [{"graph_id": "capsule", "title": "Capsule assembly", "nodes": [
            {"node_id": "wzi", "label": "Wzi", "node_type": "GENE_OR_PROTEIN",
             "grounding": "InterPro:IPR026950", "protein_examples": [{
                 "uniprot_id": "UniProtKB:Q8GNN6", "protein_label": "Wzi", "taxon_id": "NCBITaxon:562",
                 "taxon_label": "Escherichia coli", "entry_status": "UNREVIEWED",
                 "retrieved_on": "2026-12-10", "entry_version": 79, "sequence_version": 1,
                 "experimental_structure": "PDB:2YNK", "role": "Assayed capsule lectin reference.",
                 "evidence": [{"reference": "DOI:10.1016/j.str.2013.03.010",
                               "snippet": "binds the K30 carbohydrate polymer",
                               "notes": "The native protein and assayed construct are distinguished."}]}]}],
            "edges": []}],
    }


def test_structure_declaration_round_trips_through_guarded_writer(tmp_path):
    record = _record()
    assert validate_trait(record) == []
    output = tmp_path / "capsule.yaml"
    write_validated_trait(record, output)
    assert yaml.safe_load(output.read_text()) == record
    invalid = copy.deepcopy(record)
    invalid["causal_graphs"][0]["nodes"][0]["protein_examples"][0]["experimental_structure"] = "AlphaFold:Q8GNN6"
    assert validate_trait(invalid)
    invalid = copy.deepcopy(record)
    invalid["causal_graphs"][0]["nodes"][0]["protein_examples"][0]["structure_approval"] = True
    assert validate_trait(invalid)  # Unknown keys stay closed.


@pytest.mark.parametrize("reference,expected", [
    ("https://doi.org/10.1016/J.STR.2013.03.010", "DOI:10.1016/j.str.2013.03.010"),
    ("https://pubmed.ncbi.nlm.nih.gov/23623732/", "PMID:23623732"),
    ("https://rest.uniprot.org/uniprotkb/Q8GNN6.json", ""),
    ("PDB:2YNK", ""),
    ("DOI:not-a-doi", ""),
])
def test_only_explicit_primary_citation_identifiers_are_normalized(reference, expected):
    assert primary_reference(reference) == expected
