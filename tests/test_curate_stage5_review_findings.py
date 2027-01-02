"""Tests for Stage 5 grouped review remediation (Cycles 1–11, #1981, #1995, #2002)."""

from __future__ import annotations

import copy
import csv
import shutil
import sys
from collections import Counter
from functools import partial
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "src"))

import audit_evidence_snippets as aes  # noqa: E402
import curate_stage5_review_findings as stage5  # noqa: E402
from curate_stage5_review_findings import (  # noqa: E402
    ACTION,
    CURATOR,
    CYCLE2_TIMESTAMP,
    CYCLE3_TIMESTAMP,
    CYCLE4_TIMESTAMP,
    CYCLE5_TIMESTAMP,
    CYCLE6_TIMESTAMP,
    CYCLE7_TIMESTAMP,
    CYCLE8_TIMESTAMP,
    CYCLE9_TIMESTAMP,
    CYCLE10_TIMESTAMP,
    CYCLE11_TIMESTAMP,
    REMEDIATION_SPECS,
    TIMESTAMP,
    process_all,
    prune_evidence_snippet_baseline,
)
from traitmech.curate.curation_event import record_curation_event  # noqa: E402
from traitmech.validation.write_validated import validate_trait  # noqa: E402


def test_stage5_scope_excludes_do_not_work_and_matches_counts() -> None:
    assert len(REMEDIATION_SPECS) == 127
    assert "data/traits/physiology/spore_germination.yaml" not in REMEDIATION_SPECS
    finding_ids = {spec["finding_id"] for spec in REMEDIATION_SPECS.values()}
    assert finding_ids == {
        "F-DEF-SRC-CYANOPHYCIN-001",
        "F-DEF-SRC-CADMIUM-002",
        "F-DEF-SRC-COBALT-003",
        "F-DEF-SRC-ZINC-004",
        "F-DEF-SRC-CARBON-FIXATION-010",
        "F-DEF-SRC-WOOD-LJUNGDAHL-011",
        "F-DEF-SRC-PROPIONIC-FERM-012",
        "F-DEF-SRC-MANGANESE-OX-013",
        "F-DEF-SRC-CELLULOLYSIS-014",
        "F-DEF-SRC-CHITINOLYSIS-015",
        "F-C3S4-DEF-SRC-001",
        "F-C3S4-DEF-SRC-002",
        "F-C3S4-DEF-SRC-003",
        "F-C3S4-DEF-SRC-004",
        "F-C3S4-DEF-SRC-005",
        "F-C3S4-DEF-SRC-006",
        "F-C3S4-DEF-SRC-007",
        "F-C3S4-DEF-SRC-008",
        "F-C3S4-DEF-SRC-009",
        "F-C3S4-DEF-SRC-010",
        "F-C3S4-DEF-SRC-011",
        "F-C3S4-DEF-SRC-012",
        "F-C3S4-DEF-SRC-013",
        "F-C3S4-DEF-SRC-014",
        "F-C3S4-DEF-SRC-015",
        "F-C3S4-DEF-SRC-016",
        "F-C3S4-DEF-SRC-017",
        "F-C4S4-DEF-SRC-001",
        "F-C4S4-DEF-SRC-002",
        "F-C4S4-DEF-SRC-003",
        "F-C4S4-DEF-SRC-004",
        "F-C4S4-DEF-SRC-005",
        "F-C4S4-DEF-SRC-006",
        "F-C4S4-DEF-SRC-007",
        "F-C4S4-DEF-SRC-008",
        "F-C4S4-DEF-SRC-009",
        "F-C4S4-DEF-SRC-010",
        "F-C4S4-DEF-SRC-011",
        "F-C4S4-DEF-SRC-012",
        "F-C4S4-DEF-SRC-013",
        "F-C4S4-DEF-SRC-014",
        "F-C4S4-DEF-SRC-015",
        "F-C4S4-DEF-SRC-016",
        "F-C4S4-DEF-SRC-017",
        "F-C4S4-DEF-SRC-018",
        "F-C5S4-DEF-SRC-001",
        "F-C5S4-DEF-SRC-002",
        "F-C5S4-DEF-SRC-003",
        "F-C5S4-DEF-SRC-004",
        "F-C5S4-DEF-SRC-005",
        "F-C5S4-DEF-SRC-006",
        "F-C5S4-DEF-SRC-007",
        "F-C6S4-DEF-SRC-001",
        "F-C6S4-DEF-SRC-002",
        "F-C6S4-DEF-SRC-003",
        "F-C6S4-DEF-SRC-004",
        "F-C6S4-DEF-SRC-005",
        "F-C6S4-DEF-SRC-006",
        "F-C6S4-DEF-SRC-007",
        "F-C6S4-DEF-SRC-008",
        "F-C6S4-DEF-SRC-009",
        "F-C6S4-DEF-SRC-010",
        "F-C6S4-DEF-SRC-011",
        "F-C6S4-DEF-SRC-012",
        "F-C6S4-DEF-SRC-013",
        "F-C7S4-DEF-SRC-001",
        "F-C7S4-DEF-SRC-002",
        "F-C7S4-DEF-SRC-003",
        "F-C7S4-DEF-SRC-004",
        "F-C7S4-DEF-SRC-005",
        "F-C7S4-DEF-SRC-006",
        "F-C7S4-DEF-SRC-007",
        "F-C7S4-DEF-SRC-008",
        "F-C7S4-DEF-SRC-009",
        "F-C7S4-DEF-SRC-010",
        "F-C7S4-DEF-SRC-011",
        "F-C7S4-DEF-SRC-012",
        "F-C7S4-DEF-SRC-013",
        "F-C7S4-DEF-SRC-014",
        "F-C7S4-DEF-SRC-015",
        "F-C8S4-DEF-SRC-001",
        "F-C8S4-DEF-SRC-002",
        "F-C8S4-DEF-SRC-003",
        "F-C8S4-DEF-SRC-004",
        "F-C8S4-DEF-SRC-005",
        "F-C8S4-DEF-SRC-006",
        "F-C8S4-DEF-SRC-007",
        "F-C8S4-DEF-SRC-008",
        "F-C8S4-DEF-SRC-009",
        "F-C8S4-DEF-SRC-010",
        "F-C8S4-DEF-SRC-011",
        "F-C8S4-DEF-SRC-012",
        "F-C9S4-DEF-SRC-001",
        "F-C9S4-DEF-SRC-002",
        "F-C9S4-DEF-SRC-003",
        "F-C9S4-DEF-SRC-004",
        "F-C9S4-DEF-SRC-005",
        "F-C9S4-DEF-SRC-006",
        "F-C9S4-DEF-SRC-007",
        "F-C9S4-DEF-SRC-008",
        "F-C9S4-DEF-SRC-009",
        "F-C10S4-DEF-SRC-001",
        "F-C10S4-DEF-SRC-002",
        "F-C10S4-DEF-SRC-003",
        "F-C10S4-DEF-SRC-004",
        "F-C10S4-DEF-SRC-005",
        "F-C10S4-DEF-SRC-006",
        "F-C10S4-DEF-SRC-007",
        "F-C10S4-DEF-SRC-008",
        "F-C10S4-DEF-SRC-009",
        "F-C10S4-DEF-SRC-010",
        "F-C10S4-DEF-SRC-011",
        "F-C10S4-DEF-SRC-012",
        "F-C10S4-DEF-SRC-013",
        "F-C10S4-DEF-SRC-014",
        "F-C11S4-DEF-SRC-001",
        "F-C11S4-DEF-SRC-002",
        "F-C11S4-DEF-SRC-003",
        "F-C11S4-DEF-SRC-004",
        "F-C11S4-DEF-SRC-005",
        "F-C11S4-DEF-SRC-006",
        "F-C11S4-DEF-SRC-007",
        "F-C11S4-DEF-SRC-008",
        "F-C11S4-DEF-SRC-009",
        "F-C11S4-DEF-SRC-010",
        "F-C11S4-DEF-SRC-011",
        "F-C11S4-DEF-SRC-012",
    }


def test_stage5_remediations_committed_and_schema_valid() -> None:
    for rel_path, spec in REMEDIATION_SPECS.items():
        path = REPO_ROOT / rel_path
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert doc["identifier"] == spec["identifier"]
        assert doc["definition_source"] == spec["definition_source"]
        assert validate_trait(doc) == []
        refs = {ev.get("reference"): ev for ev in doc.get("evidence", [])}
        assert spec["definition_source"] in refs
        assert refs[spec["definition_source"]] == spec["evidence_entry"]
        history = doc["curation_history"]
        if correction := spec.get("note_correction"):
            assert history[-1] == {
                "curator": "codex",
                "action": stage5.NOTE_ACTION,
                "changes": correction["changes"],
                "timestamp": stage5.NOTE_TIMESTAMP,
                "llm_assisted": True,
            }
            history = history[:-1]
        last_event = history[-1]
        assert last_event["curator"] == CURATOR
        assert last_event["action"] == ACTION
        assert last_event["timestamp"] == spec.get("timestamp", TIMESTAMP)
        assert last_event["timestamp"] in {
            TIMESTAMP,
            CYCLE2_TIMESTAMP,
            CYCLE3_TIMESTAMP,
            CYCLE4_TIMESTAMP,
            CYCLE5_TIMESTAMP,
            CYCLE6_TIMESTAMP,
            CYCLE7_TIMESTAMP,
            CYCLE8_TIMESTAMP,
            CYCLE9_TIMESTAMP,
            CYCLE10_TIMESTAMP,
            CYCLE11_TIMESTAMP,
        }
        assert last_event["changes"] == spec["changes"]


def test_process_all_is_idempotent_on_committed_corpus() -> None:
    assert process_all(apply=False) == (127, 0)


CODON = "data/traits/genomics/codon_usage_bias.yaml"
ORIGINAL_CODON_NOTES = "Plotkin & Kudla review the causes and consequences of synonymous codon bias."


@pytest.mark.parametrize("apply", [False, True])
def test_replay_refuses_later_valid_evidence_before_any_write(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, apply: bool
) -> None:
    # A legitimate pending insertion sorts before the later, conflicting edit.
    earlier = "data/traits/environment/cadmium_tolerant.yaml"
    specs = {key: REMEDIATION_SPECS[key] for key in (earlier, CODON)}
    monkeypatch.setattr(stage5, "REMEDIATION_SPECS", specs)
    for rel_path, spec in specs.items():
        doc = yaml.safe_load((REPO_ROOT / rel_path).read_text(encoding="utf-8"))
        if rel_path == earlier:
            assert doc["evidence"].pop() == spec["evidence_entry"]
            assert doc["curation_history"].pop()["changes"] == spec["changes"]
        else:
            entry = doc["evidence"][0]
            entry["snippet"] = entry["snippet"].split(". ", 1)[0] + "."
            entry["notes"] += " Only the opening sentence is quoted here."
            record_curation_event(
                doc,
                curator="reviewer",
                action="QUALIFY_EVIDENCE",
                changes="Shortened the excerpt and qualified its scope.",
                timestamp="2026-12-01T00:00:00Z",
            )
        assert validate_trait(doc) == []
        path = tmp_path / rel_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")

    baseline = tmp_path / stage5.EVIDENCE_SNIPPET_BASELINE_REL
    baseline.parent.mkdir()
    baseline.write_text(
        "file\tlocator\tdefect\tseverity\tdetail\n"
        f"{CODON}\tevidence[0]\tMISSING_SNIPPET\tWARN\t"
        "reference=DOI:10.1038/nrg2899 has no snippet\n",
        encoding="utf-8",
    )
    # Exercise the CLI's write and prune ordering against disposable copies only.
    monkeypatch.setattr(stage5, "process_all", partial(process_all, repo_root=tmp_path))
    monkeypatch.setattr(
        stage5,
        "prune_evidence_snippet_baseline",
        partial(prune_evidence_snippet_baseline, repo_root=tmp_path),
    )
    before = {path: path.read_bytes() for path in tmp_path.rglob("*") if path.is_file()}
    with pytest.raises(ValueError, match="drift.*traitmech:000096"):
        stage5.main(["--apply"] if apply else [])
    assert {path: path.read_bytes() for path in before} == before


def test_exact_predecessor_applies_once_and_preserves_later_history() -> None:
    spec = REMEDIATION_SPECS[CODON]
    submitted = yaml.safe_load((REPO_ROOT / CODON).read_text(encoding="utf-8"))
    doc = copy.deepcopy(submitted)
    doc["curation_history"].pop()
    doc["evidence"][0] = {
        "reference": "DOI:10.1038/nrg2899",
        "notes": ORIGINAL_CODON_NOTES,
    }
    assert stage5.apply_remediation_to_doc(doc, spec)
    assert doc == submitted
    record_curation_event(
        doc, curator="reviewer", action="REVIEW", timestamp="2026-12-01T00:00:00Z"
    )
    before = copy.deepcopy(doc)
    assert not stage5.apply_remediation_to_doc(doc, spec)
    assert doc == before


def test_notes_only_drift_is_refused_for_every_remediation() -> None:
    for rel_path, spec in REMEDIATION_SPECS.items():
        doc = yaml.safe_load((REPO_ROOT / rel_path).read_text(encoding="utf-8"))
        # Removing the event makes this test rely on the evidence guard alone.
        doc["curation_history"].pop()
        entry = next(e for e in doc["evidence"] if e == spec["evidence_entry"])
        entry["notes"] += " Subsequent qualification."
        before = copy.deepcopy(doc)
        with pytest.raises(ValueError, match="Evidence drift"):
            stage5.apply_remediation_to_doc(doc, spec)
        assert doc == before, rel_path


@pytest.mark.parametrize("case", ["missing", "duplicate", "moved", "different_notes", "reverted"])
def test_replacement_requires_the_exact_unapplied_predecessor(case: str) -> None:
    doc = yaml.safe_load((REPO_ROOT / CODON).read_text(encoding="utf-8"))
    if case != "reverted":
        doc["curation_history"].pop()
    evidence = doc["evidence"]
    if case == "missing":
        evidence.pop(0)
    elif case == "duplicate":
        evidence.append({**evidence[0], "notes": "A separate qualification."})
    elif case == "moved":
        evidence.insert(0, {"reference": "DOI:10.1038/nrmicro3331"})
    else:
        evidence[0].pop("snippet")
        evidence[0]["notes"] = ORIGINAL_CODON_NOTES
        if case == "different_notes":
            evidence[0]["notes"] += " A later qualification."
    before = copy.deepcopy(doc)
    with pytest.raises(ValueError, match="drift"):
        stage5.apply_remediation_to_doc(doc, REMEDIATION_SPECS[CODON])
    assert doc == before


def test_reference_change_only_replaces_the_reviewed_entry() -> None:
    rel_path = "data/traits/genomics/fs_giy_yig_system.yaml"
    submitted = yaml.safe_load((REPO_ROOT / rel_path).read_text(encoding="utf-8"))
    doc = copy.deepcopy(submitted)
    doc["curation_history"].pop()
    first, second = doc["evidence"][:2]
    first["reference"] = "PMID:35985290"
    first["notes"] = (
        "Fillol-Salom et al. support phage-inducible chromosomal islands as carriers of "
        "mobile-element defense mechanisms."
    )
    assert first["reference"] == second["reference"]
    assert stage5.apply_remediation_to_doc(doc, REMEDIATION_SPECS[rel_path])
    assert doc == submitted


def test_cycle11_baseline_prune_is_narrow_and_idempotent(tmp_path: Path) -> None:
    path = tmp_path / CODON
    path.parent.mkdir(parents=True)
    path.write_text(yaml.safe_dump({"evidence": [REMEDIATION_SPECS[CODON]["evidence_entry"]]}))
    conf = tmp_path / "conf"
    conf.mkdir()
    baseline = conf / "evidence_snippet_baseline.tsv"
    baseline.write_text(
        "\n".join(
            [
                "file\tlocator\tdefect\tseverity\tdetail",
                (
                    "data/traits/genomics/codon_usage_bias.yaml\t"
                    "evidence[0]\tMISSING_SNIPPET\tWARN\t"
                    "reference=DOI:10.1038/nrg2899 has no snippet"
                ),
                (
                    "data/traits/genomics/codon_usage_bias.yaml\t"
                    "codon_bias_translation_efficiency:codon_bias_trait->"
                    "translation[0]\tMISSING_SNIPPET\tWARN\t"
                    "reference=DOI:10.1038/nrg2899 has no snippet"
                ),
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    assert prune_evidence_snippet_baseline(repo_root=tmp_path, apply=False) == 1
    before = baseline.read_text(encoding="utf-8")
    assert "evidence[0]\tMISSING_SNIPPET" in before

    assert prune_evidence_snippet_baseline(repo_root=tmp_path, apply=True) == 1
    after = baseline.read_text(encoding="utf-8")
    assert "evidence[0]\tMISSING_SNIPPET" not in after
    assert "codon_bias_translation_efficiency" in after
    assert prune_evidence_snippet_baseline(repo_root=tmp_path, apply=False) == 0


def test_zero_unquoted_definition_sources_on_remediated_records() -> None:
    rows = aes.audit(check_reports=False, check_definition_sources=True)
    unquoted_files = {row["file"] for row in rows if row["defect"] == "UNQUOTED_DEFINITION_SOURCE"}
    assert unquoted_files.isdisjoint(REMEDIATION_SPECS)


def test_protected_record_guard_raises(tmp_path: Path) -> None:
    for rel_path in REMEDIATION_SPECS:
        src = REPO_ROOT / rel_path
        dst = tmp_path / rel_path
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    first_rel = sorted(REMEDIATION_SPECS)[0]
    (tmp_path / "DO_NOT_WORK.md").write_text(f"- `{first_rel}`\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Refusing to touch DO_NOT_WORK.md excluded file"):
        process_all(apply=False, repo_root=tmp_path)


@pytest.fixture
def codon_replay(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """Freeze actual audit rows with the two missing citations in reverse order."""
    monkeypatch.setattr(stage5, "REMEDIATION_SPECS", {CODON: REMEDIATION_SPECS[CODON]})
    monkeypatch.setattr(stage5, "process_all", partial(process_all, repo_root=tmp_path))
    monkeypatch.setattr(
        stage5,
        "prune_evidence_snippet_baseline",
        partial(prune_evidence_snippet_baseline, repo_root=tmp_path),
    )
    monkeypatch.setattr(aes, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(aes, "TRAITS_DIR", tmp_path / "data/traits")
    path = tmp_path / CODON
    path.parent.mkdir(parents=True)
    doc = yaml.safe_load((REPO_ROOT / CODON).read_text(encoding="utf-8"))
    doc["curation_history"].pop()
    first, second = doc["evidence"]
    first.pop("snippet")
    first["notes"] = ORIGINAL_CODON_NOTES
    doc["evidence"] = [second, first]
    path.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    baseline = tmp_path / stage5.EVIDENCE_SNIPPET_BASELINE_REL
    aes.write_tsv(baseline, aes.audit(check_reports=False))
    doc["evidence"].reverse()
    path.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    assert not aes.compare(aes.audit(check_reports=False), aes.load_baseline(baseline))
    return path, baseline


@pytest.mark.parametrize("already_applied", [True, False])
def test_reordered_baseline_preserves_unresolved_citation(codon_replay, already_applied):
    path, baseline = codon_replay
    if already_applied:
        shutil.copyfile(REPO_ROOT / CODON, path)
    assert stage5.main(["--apply"]) == 0
    audit = aes.audit(check_reports=False)
    assert not aes.compare(audit, aes.load_baseline(baseline))
    rows = [line for line in baseline.read_text().splitlines() if "\tevidence[" in line]
    assert len(rows) == 1
    assert "reference=DOI:10.1146/annurev.genet.42.110807.091442 has no snippet" in rows[0]
    before = path.read_bytes(), baseline.read_bytes()
    assert stage5.main(["--apply"]) == 0
    assert before == (path.read_bytes(), baseline.read_bytes())


@pytest.mark.parametrize("apply", [False, True])
@pytest.mark.parametrize("problem", ["duplicate", "unclear", "undercount"])
def test_ambiguous_baseline_prevents_all_writes(codon_replay, apply, problem):
    path, baseline = codon_replay
    lines = baseline.read_text().splitlines(keepends=True)
    target = next(line for line in lines if "\tevidence[1]\t" in line)
    if problem == "duplicate":
        lines.append(target.replace("evidence[1]", "evidence[4]"))
    elif problem == "unclear":
        lines[lines.index(target)] = target.split("reference=")[0] + "unknown citation\n"
    else:
        lines = [line for line in lines if "\tevidence[0]\t" not in line]
    baseline.write_text("".join(lines))
    before = path.read_bytes(), baseline.read_bytes()
    with pytest.raises(ValueError, match="(?i)baseline"):
        stage5.main(["--apply"] if apply else [])
    assert before == (path.read_bytes(), baseline.read_bytes())


def test_only_unresolved_row_in_reordered_audit_stays_baselined(codon_replay):
    path, baseline = codon_replay
    submitted = (REPO_ROOT / CODON).read_bytes()
    doc = yaml.safe_load(submitted)
    doc["evidence"].reverse()
    path.write_text(yaml.safe_dump(doc, sort_keys=False))
    aes.write_tsv(baseline, aes.audit(check_reports=False))
    before = baseline.read_bytes()
    path.write_bytes(submitted)
    assert stage5.main(["--apply"]) == 0
    assert not aes.compare(aes.audit(check_reports=False), aes.load_baseline(baseline))
    assert baseline.read_bytes() == before
    assert path.read_bytes() == submitted


def test_repeated_unresolved_citations_keep_their_full_count(codon_replay):
    path, baseline = codon_replay
    doc = yaml.safe_load(path.read_bytes())
    first, second = doc["evidence"]
    doc["evidence"] = [second, dict(second), first]
    path.write_text(yaml.safe_dump(doc, sort_keys=False))
    aes.write_tsv(baseline, aes.audit(check_reports=False))
    doc["evidence"].reverse()
    path.write_text(yaml.safe_dump(doc, sort_keys=False))
    assert stage5.main(["--apply"]) == 0
    assert not aes.compare(aes.audit(check_reports=False), aes.load_baseline(baseline))
    rows = [line for line in baseline.read_text().splitlines() if "\tevidence[" in line]
    assert len(rows) == 2
    assert all("reference=DOI:10.1146/annurev.genet.42.110807.091442 has no snippet" in r for r in rows)


# The first reviewed state on PR 2089 is a second, exact predecessor for
# these notes. Keep the historical wording independent of the writer.
NOTE_REVISIONS = {
    "genome_size": (
        "Batut et al. review the evolutionary processes that drive large bacterial "
        "genome-size variation and genome reduction.",
        "Batut et al. discuss hypotheses for bacterial genome reduction, contrasting "
        "endocellular symbionts with free-living marine cyanobacteria.",
    ),
    "mobile_genetic_element": (
        "Frost et al. identify plasmids, bacteriophages, and transposons as the principal "
        "agents of horizontal DNA movement in prokaryotes.",
        "Frost et al. identify plasmids, bacteriophages, and transposons as agents of "
        "horizontal DNA movement in prokaryotes.",
    ),
    "pangenome_openness": (
        "Tettelin et al. introduce an open Streptococcus agalactiae pan-genome whose "
        "accessory gene reservoir remains unsaturated as genomes are sampled.",
        "Tettelin et al. project that additional Streptococcus agalactiae genomes will "
        "continue to reveal unique genes, consistent with an open pan-genome.",
    ),
}


@pytest.mark.parametrize("slug", NOTE_REVISIONS)
def test_note_revision_preserves_quote_and_history_from_both_predecessors(slug):
    rel_path = f"data/traits/genomics/{slug}.yaml"
    spec = REMEDIATION_SPECS[rel_path]
    old, new = NOTE_REVISIONS[slug]
    doc = yaml.safe_load((REPO_ROOT / rel_path).read_bytes())
    if doc["evidence"][0]["notes"] == new:
        doc["curation_history"].pop()
        doc["evidence"][0]["notes"] = old
    assert doc["evidence"][0]["notes"] == old
    original = copy.deepcopy(doc)
    assert stage5.apply_remediation_to_doc(doc, spec)
    assert doc["evidence"][0]["notes"] == new
    event = doc["curation_history"][-1]
    assert event["action"] == "QUALIFY_EVIDENCE_NOTE"
    assert event["timestamp"] > CYCLE11_TIMESTAMP
    assert event["llm_assisted"] is True
    expected = copy.deepcopy(original)
    expected["evidence"][0]["notes"] = new
    expected["curation_history"].append(event)
    assert doc == expected
    assert not stage5.apply_remediation_to_doc(doc, spec)
    assert doc == expected

    # A fresh run from the original unquoted entry must produce the same
    # evidence and BOTH events without needing a second invocation.
    fresh = copy.deepcopy(original)
    fresh["curation_history"].pop()
    fresh["evidence"][0].pop("snippet")
    fresh["evidence"][0]["notes"] = spec["predecessor"]["notes"]
    assert stage5.apply_remediation_to_doc(fresh, spec)
    assert fresh == expected

    # The same old text after a different edit is not an approved predecessor.
    record_curation_event(
        original, curator="reviewer", action="REVIEW", timestamp="2026-12-02T00:00:00Z"
    )
    before = copy.deepcopy(original)
    with pytest.raises(ValueError, match="drift"):
        stage5.apply_remediation_to_doc(original, spec)
    assert original == before


def test_record_only_replay_does_not_require_a_baseline(codon_replay, tmp_path):
    path, baseline = codon_replay
    baseline.unlink()
    # The CLI owns both outputs and must reject a missing table before writing.
    before = path.read_bytes()
    with pytest.raises(FileNotFoundError):
        stage5.main(["--apply"])
    assert path.read_bytes() == before
    # A library caller can work on a record-only fixture.
    assert process_all(repo_root=tmp_path, apply=True) == (1, 1)
    assert process_all(repo_root=tmp_path, apply=True) == (1, 0)
    assert path.read_bytes() == (REPO_ROOT / CODON).read_bytes()


def test_unquoted_case_variant_keeps_its_allowance(codon_replay):
    path, baseline = codon_replay
    doc = yaml.safe_load((REPO_ROOT / CODON).read_bytes())
    doc["evidence"].append({"reference": "DOI:10.1038/NRG2899"})
    assert not validate_trait(doc)
    path.write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    aes.write_tsv(baseline, aes.audit())
    before = path.read_bytes(), baseline.read_bytes()
    assert stage5.main(["--apply"]) == 0
    assert not aes.compare(aes.audit(), aes.load_baseline(baseline))
    assert before == (path.read_bytes(), baseline.read_bytes())


@pytest.mark.parametrize("apply", [False, True])
@pytest.mark.parametrize("width", ["extra", "short"])
def test_wrong_baseline_width_prevents_writes(codon_replay, monkeypatch, apply, width):
    path, baseline = codon_replay
    lines = baseline.read_text(encoding="utf-8").splitlines()
    index = next(i for i, line in enumerate(lines) if "\tevidence[0]\t" in line)
    row = lines[index]
    lines[index] = row + "\t" if width == "extra" else row.rsplit("\t", 1)[0]
    baseline.write_text("\n".join(lines) + "\n", encoding="utf-8")
    before = path.read_bytes(), baseline.read_bytes()
    monkeypatch.setattr(stage5, "write_validated_trait", lambda *_: pytest.fail("record write"))
    with pytest.raises(ValueError, match="(?i)baseline"):
        stage5.main(["--apply"] if apply else [])
    assert before == (path.read_bytes(), baseline.read_bytes())


def test_replay_matches_full_audit_and_replaces_baseline_last(codon_replay, tmp_path, monkeypatch):
    path, baseline = codon_replay
    original_inode = baseline.stat().st_ino
    original = baseline.read_bytes()
    write_record = stage5.write_validated_trait

    def check_order(doc, dest):
        write_record(doc, dest)
        assert baseline.read_bytes() == original

    monkeypatch.setattr(stage5, "write_validated_trait", check_order)
    assert process_all(repo_root=tmp_path, apply=True) == (1, 1)
    assert path.read_bytes() == (REPO_ROOT / CODON).read_bytes()
    assert baseline.stat().st_ino != original_inode
    frozen = list(csv.DictReader(baseline.read_text(encoding="utf-8").splitlines(), delimiter="\t"))

    # Positions in the frozen table predate reordering. All other fields and
    # the number of occurrences must agree with a fresh audit from disk.
    def identities(rows):
        return Counter((aes._key(r), r["severity"], r["detail"]) for r in rows)

    fresh = aes.audit()
    assert identities(frozen) == identities(fresh)
    assert not aes.compare(fresh, aes.load_baseline(baseline))

    def snapshot():
        return [(p.read_bytes(), p.stat().st_mtime_ns, p.stat().st_ino) for p in (path, baseline)]

    before = snapshot()
    assert process_all(repo_root=tmp_path, apply=True) == (1, 0)
    assert before == snapshot()


def test_new_finding_outside_targets_prevents_writes(codon_replay):
    path, baseline = codon_replay
    other = path.with_name("other.yaml")
    other.write_text("evidence:\n  - reference: PMID:12345678\n", encoding="utf-8")
    before = path.read_bytes(), baseline.read_bytes()
    with pytest.raises(ValueError, match="(?i)baseline"):
        stage5.main(["--apply"])
    assert before == (path.read_bytes(), baseline.read_bytes())


def test_new_finding_in_proposed_record_prevents_writes(codon_replay, monkeypatch):
    path, baseline = codon_replay
    # The on-disk audit is clean. Only auditing the proposed quote reveals the defect.
    assert not aes.compare(aes.audit(), aes.load_baseline(baseline))
    spec = copy.deepcopy(REMEDIATION_SPECS[CODON])
    spec["evidence_entry"]["snippet"] += " ..."
    monkeypatch.setattr(stage5, "REMEDIATION_SPECS", {CODON: spec})
    before = path.read_bytes(), baseline.read_bytes()
    with pytest.raises(ValueError, match="ELLIPTICAL_SNIPPET"):
        stage5.main(["--apply"])
    assert before == (path.read_bytes(), baseline.read_bytes())


def test_replay_preserves_newer_baseline_during_record_write(codon_replay, monkeypatch, tmp_path):
    path, baseline = codon_replay
    other = tmp_path / "data/traits/ecology/animal_pathogen.yaml"
    other.parent.mkdir()
    doc = yaml.safe_load((REPO_ROOT / other.relative_to(tmp_path)).read_bytes())
    doc["evidence"][0].pop("snippet")
    assert not validate_trait(doc)
    write_record = stage5.write_validated_trait
    published = None

    def interleave(record, dest):
        nonlocal published
        assert dest == path
        write_record(doc, other)
        newer = tmp_path / "newer.tsv"
        aes.write_tsv(newer, aes.audit())
        published = newer.read_bytes()
        newer.replace(baseline)
        write_record(record, dest)

    with monkeypatch.context() as patch:
        patch.setattr(stage5, "write_validated_trait", interleave)
        with pytest.raises(ValueError, match="baseline changed"):
            process_all(repo_root=tmp_path, apply=True, require_baseline=True)

    assert baseline.read_bytes() == published
    assert not aes.compare(aes.audit(), aes.load_baseline(baseline))
    assert process_all(repo_root=tmp_path, apply=True, require_baseline=True) == (1, 0)
    assert not aes.compare(aes.audit(), aes.load_baseline(baseline))


def test_prune_rechecks_the_baseline_read_before_audit(codon_replay, monkeypatch, tmp_path):
    path, baseline = codon_replay
    shutil.copyfile(REPO_ROOT / CODON, path)
    audit = aes.audit
    # Dropping the final newline changes the bytes without invalidating a row.
    updated = baseline.read_bytes().rstrip(b"\r\n")

    def interleave(**kwargs):
        findings = audit(**kwargs)
        baseline.write_bytes(updated)
        return findings

    monkeypatch.setattr(aes, "audit", interleave)
    with pytest.raises(ValueError, match="baseline changed"):
        prune_evidence_snippet_baseline(repo_root=tmp_path, apply=True)
    assert baseline.read_bytes() == updated
