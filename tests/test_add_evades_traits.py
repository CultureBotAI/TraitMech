"""Unit tests for the guarded EVADES microbiology trait writer (#2109)."""

from __future__ import annotations

import csv
import io
import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import add_evades_traits as writer  # noqa: E402


def _snapshot(root: Path) -> dict[str, bytes]:
    return {
        str(p.relative_to(root)): p.read_bytes()
        for p in sorted(root.rglob("*"))
        if p.is_file()
    }


def test_trait_spec_invariants() -> None:
    assert len(writer.TRAIT_SPECS) == 32
    ids = [s.identifier for s in writer.TRAIT_SPECS]
    metpo_ids = [s.proposed_metpo_id for s in writer.TRAIT_SPECS]
    slugs = [s.slug for s in writer.TRAIT_SPECS]
    assert len(set(ids)) == 32
    assert len(set(metpo_ids)) == 32
    assert len(set(slugs)) == 32
    assert ids[0] == "traitmech:000736"
    assert ids[-1] == "traitmech:000767"
    assert metpo_ids[0] == "METPO:1068900"
    assert metpo_ids[-1] == "METPO:1068931"

    for spec in writer.TRAIT_SPECS:
        rec = writer.build_record(spec)
        assert rec["mapping_status"] == "PROPOSED"
        assert rec["term_kind"] == "CLASS"
        refs = {e["reference"] for e in rec["evidence"]}
        assert rec["definition_source"] in refs
        assert len(refs) >= 2
        assert rec.get("canonical_examples"), f"{spec.slug} missing canonical_examples"
        assert all(
            e.get("snippet") and len(e["snippet"]) >= 12 and "..." not in e["snippet"]
            for e in rec["evidence"]
        )
        assert rec["curation_history"][0]["action"] == "MINTED_TRAITMECH_ID"
        assert rec["curation_history"][0]["llm_assisted"] is True
        assert rec["curation_history"][0]["timestamp"] == writer.TIMESTAMP
        assert rec["curation_history"][-1]["action"] == "REVIEW_REMEDIATION"
        assert rec["curation_history"][-1]["llm_assisted"] is True
        assert rec["curation_history"][-1]["timestamp"] == writer.REVIEW_TIMESTAMP
        for graph in rec["causal_graphs"]:
            for edge in graph["edges"]:
                desc = edge["description"]
                assert "A anti-" not in desc, f"grammar error in {spec.slug}: {desc}"
                assert "genes encodes" not in desc, f"grammar error in {spec.slug}: {desc}"


def test_proposal_tsv_structure() -> None:
    tsv_text = writer.render_proposal_tsv()
    rows = list(csv.reader(io.StringIO(tsv_text), delimiter="\t"))
    assert len(rows) == 34  # 2 header rows + 32 data rows
    assert {len(row) for row in rows} == {11}
    assert rows[1][:8] == [
        "ID",
        "LABEL",
        "A IAO:0000115",
        ">A IAO:0000119",
        "SC %",
        "A oboInOwl:hasExactSynonym SPLIT=|",
        "A oboInOwl:hasDbXref SPLIT=|",
        "A oboInOwl:inSubset",
    ]
    assert rows[1][8:] == ["", "", ""]
    in_file_ids = {r[0] for r in rows[2:]}
    for row in rows[2:]:
        assert row[7] == writer.SUBSET_TAG
        assert row[4] in in_file_ids or row[4] in {"METPO:1000188", "METPO:1000059"}
        assert row[10].startswith("traitmech:0007")


def test_dry_run_apply_idempotent_and_fail_closed(tmp_path: Path) -> None:
    assert _snapshot(tmp_path) == {}
    # Dry-run writes nothing
    assert writer.run(apply=False, root=tmp_path) == []
    assert _snapshot(tmp_path) == {}

    # Apply writes all 32 YAMLs + 1 proposal TSV
    written = writer.run(apply=True, root=tmp_path)
    assert len(written) == 33
    snap = _snapshot(tmp_path)
    assert len(snap) == 33

    # Spot-check YAML parses cleanly and matches build_record
    first = writer.TRAIT_SPECS[0]
    loaded = yaml.safe_load((tmp_path / first.rel_path).read_text(encoding="utf-8"))
    assert loaded == writer.build_record(first)

    # Idempotent replay leaves tree byte-identical
    writer.run(apply=True, root=tmp_path)
    assert _snapshot(tmp_path) == snap

    # Fail-closed on conflicting target YAML
    conflict_yaml = tmp_path / first.rel_path
    conflict_yaml.write_text("conflicting: true\n", encoding="utf-8")
    with pytest.raises(SystemExit):
        writer.run(apply=True, root=tmp_path)

    # Restore YAML and test fail-closed on conflicting proposal TSV
    conflict_yaml.write_bytes(snap[str(first.rel_path)])
    conflict_tsv = tmp_path / writer.PROPOSAL_TSV.relative_to(writer.ROOT)
    conflict_tsv.write_text("bad\ttsv\n", encoding="utf-8")
    with pytest.raises(SystemExit):
        writer.run(apply=True, root=tmp_path)


def test_late_yaml_conflict_leaves_tree_unmodified(tmp_path: Path) -> None:
    """A conflict on a later record must not write earlier records (#2111)."""
    late_spec = writer.TRAIT_SPECS[1]
    conflict_yaml = tmp_path / late_spec.rel_path
    conflict_yaml.parent.mkdir(parents=True, exist_ok=True)
    conflict_yaml.write_text("conflicting: true\n", encoding="utf-8")
    before = _snapshot(tmp_path)

    with pytest.raises(SystemExit):
        writer.run(apply=True, root=tmp_path)

    assert _snapshot(tmp_path) == before


def test_proposal_tsv_conflict_leaves_tree_unmodified(tmp_path: Path) -> None:
    """A conflict on the final proposal TSV must not write any TraitRecord YAMLs (#2111)."""
    conflict_tsv = tmp_path / writer.PROPOSAL_TSV.relative_to(writer.ROOT)
    conflict_tsv.parent.mkdir(parents=True, exist_ok=True)
    conflict_tsv.write_text("bad\ttsv\n", encoding="utf-8")
    before = _snapshot(tmp_path)

    with pytest.raises(SystemExit):
        writer.run(apply=True, root=tmp_path)

    assert _snapshot(tmp_path) == before


def test_proposal_tsv_respects_explicit_definition_sources() -> None:
    """Context-only evidence excluded via definition_sources must not leak into IAO:0000119 (#2119)."""
    tsv_text = writer.render_proposal_tsv()
    rows = {r[10]: r for r in list(csv.reader(io.StringIO(tsv_text), delimiter="\t"))[2:]}
    assert "DOI:10.1038/s41564-025-02063-y" not in rows["traitmech:000766"][3]
    assert "DOI:10.1111/1751-7915.70462" in rows["traitmech:000766"][3]
    assert "DOI:10.1074/jbc.273.1.518" not in rows["traitmech:000740"][3]
