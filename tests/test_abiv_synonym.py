"""The proposal and the AbiV record should expose the same related name."""

import csv
import runpy
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_abiv_related_synonym_in_record_and_writer():
    proposal = ROOT / "proposals/metpo_traitmech_v177/metpo_proposal_classes_robot.tsv"
    with proposal.open(encoding="utf-8", newline="") as stream:
        row, = (r for r in csv.DictReader(stream, delimiter="\t") if r["label"] == "AbiV system")
    assert row["related_synonyms"] == "AbiV"
    record = yaml.safe_load((ROOT / "data/traits/genomics/abiv_system.yaml").read_text())
    writer = runpy.run_path(str(ROOT / "scripts/add_abiv_system_trait.py"))
    for doc in (record, writer["build_record"]()):
        assert any(
            s["synonym_text"] == row["related_synonyms"] and s["synonym_type"] == "RELATED_SYNONYM"
            for s in doc.get("synonyms", [])
        )
