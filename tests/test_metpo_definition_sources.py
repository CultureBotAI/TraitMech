"""Keep METPO attribution separate from a curator's citation and synonym sources."""

from pathlib import Path
import sys

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import seed_from_metpo as seed  # noqa: E402


def test_definition_sources_from_the_locked_snapshot():
    terms = seed.parse_owl(seed.OWL_PATH)
    parents = {c: t["parents"] for c, t in terms.items()}
    for number, expected in {
        "1000881": ["OBA:2040145"],
        "1000882": ["OBA:2040146"],
        "1000601": ["UPHENO:0049673", "https://purl.dsmz.de/schema/OxygenTolerance"],
        "1000703": ["OMP:0000133", "OMP:0007488", "OMP:0007489", "OMP:0007490", "UPHENO:0034076"],
        "1000872": ["OMP:0000018", "OMP:0007232", "OMP:0007236", "OMP:0007434", "UPHENO:0083394"],
    }.items():
        curie = "METPO:" + number
        doc = seed.to_record(curie, terms[curie], seed.categorize(curie, terms[curie], parents))
        assert doc["metpo_definition_sources"] == expected
        assert seed.validate_record(doc) is None


def test_attribution_is_scoped_to_this_definition(tmp_path):
    owl = tmp_path / "input.owl"
    owl.write_text("""<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"
        xmlns:owl="http://www.w3.org/2002/07/owl#" xmlns:obo="http://purl.obolibrary.org/obo/">
      <owl:Axiom>
        <owl:annotatedSource rdf:resource="https://w3id.org/metpo/10"/>
        <owl:annotatedProperty rdf:resource="http://purl.obolibrary.org/obo/IAO_0000115"/>
        <owl:annotatedTarget>Current definition</owl:annotatedTarget>
        <obo:IAO_0000119 rdf:resource="http://purl.obolibrary.org/obo/MICRO_0000495"/>
        <obo:IAO_0000119>MICRO:0000495</obo:IAO_0000119>
      </owl:Axiom>
      <owl:Class rdf:about="https://w3id.org/metpo/10">
        <obo:IAO_0000115>Current definition</obo:IAO_0000115>
        <obo:IAO_0000119>PMID:123</obo:IAO_0000119>
        <obo:IAO_0000119 rdf:resource="http://purl.obolibrary.org/obo/OMP_0000001"/>
      </owl:Class>
      <owl:Axiom>
        <owl:annotatedSource rdf:resource="https://w3id.org/metpo/10"/>
        <owl:annotatedProperty rdf:resource="http://purl.obolibrary.org/obo/IAO_0000115"/>
        <owl:annotatedTarget>Earlier definition</owl:annotatedTarget>
        <obo:IAO_0000119>DOI:old</obo:IAO_0000119>
      </owl:Axiom>
      <owl:Axiom>
        <owl:annotatedSource rdf:resource="https://w3id.org/metpo/10"/>
        <owl:annotatedProperty rdf:resource="http://www.geneontology.org/formats/oboInOwl#hasExactSynonym"/>
        <owl:annotatedTarget>Current definition</owl:annotatedTarget>
        <obo:IAO_0000119>DOI:synonym</obo:IAO_0000119>
      </owl:Axiom>
    </rdf:RDF>""", encoding="utf-8")
    term = seed.parse_owl(owl)["METPO:10"]
    assert term["definition_source"] == "PMID:123"
    assert term["metpo_definition_sources"] == ["MICRO:0000495", "OMP:0000001", "PMID:123"]


def test_preview_uses_identifier_and_leaves_the_paper_untouched(tmp_path, capsys):
    path = tmp_path / "renamed.yaml"
    record = {"identifier": "METPO:1000881", "definition_source": "DOI:10.123/test"}
    path.write_text(yaml.safe_dump(record))
    before = path.read_bytes()
    seed.preview_sources(seed.parse_owl(seed.OWL_PATH), tmp_path)
    summary = capsys.readouterr().out
    assert "renamed.yaml" in summary and "OBA:2040145" in summary
    assert "DOI:10.123/test" in summary
    assert "review" in summary.lower()
    assert path.read_bytes() == before
