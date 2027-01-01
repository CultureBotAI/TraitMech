"""Unit tests for scripts/audit_evidence_snippets.py.

The hard part of this audit is not detecting a bad snippet — it is deciding
which direction text travelled. A curated snippet appearing in a research report
proves nothing on its own, because the pipeline feeds the trait's EXISTING
evidence into the prompt. Both confounds cost real false positives while this
was being built (257 findings, then 41, then 7), so both are pinned here.
"""

from __future__ import annotations

import sys
import textwrap
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import audit_evidence_snippets as aes  # noqa: E402
from audit_evidence_snippets import _prompt_evidence, audit, iter_evidence  # noqa: E402


def _write_trait(tmp_path, monkeypatch, body: str):
    traits = tmp_path / "data" / "traits" / "ecology"
    traits.mkdir(parents=True)
    (traits / "x.yaml").write_text(textwrap.dedent(body))
    monkeypatch.setattr(aes, "TRAITS_DIR", tmp_path / "data" / "traits")
    monkeypatch.setattr(aes, "RESEARCH_DIR", tmp_path / "research" / "traits")
    monkeypatch.setattr(
        aes,
        "DEFENSE_FINDER_ARTICLES_MD",
        tmp_path / "data" / "raw" / "defense_finder" / "wiki" / "List_system_article.md",
    )
    return traits


def _defects(findings):
    return sorted(f["defect"] for f in findings)


def test_ellipsis_is_flagged_as_non_contiguous(tmp_path, monkeypatch):
    _write_trait(tmp_path, monkeypatch, """
        evidence:
          - reference: DOI:10.1/x
            snippet: obligate aerobe ... stops growing
        """)
    assert _defects(audit(check_reports=False)) == ["ELLIPTICAL_SNIPPET"]


def test_unicode_ellipsis_counts_too(tmp_path, monkeypatch):
    _write_trait(tmp_path, monkeypatch, """
        evidence:
          - reference: DOI:10.1/x
            snippet: GH48, GH6 with CBM2 domains … release glucose
        """)
    assert _defects(audit(check_reports=False)) == ["ELLIPTICAL_SNIPPET"]


def test_a_single_word_snippet_supports_nothing(tmp_path, monkeypatch):
    _write_trait(tmp_path, monkeypatch, """
        evidence:
          - reference: DOI:10.1/x
            snippet: toxins
        """)
    assert _defects(audit(check_reports=False)) == ["UNSUPPORTIVE_SNIPPET"]


def test_a_real_quote_is_clean(tmp_path, monkeypatch):
    _write_trait(tmp_path, monkeypatch, """
        evidence:
          - reference: DOI:10.1/x
            snippet: aerobes require molecular oxygen as a terminal electron acceptor
        """)
    assert audit(check_reports=False) == []


def test_a_reference_with_no_quote_is_reported(tmp_path, monkeypatch):
    _write_trait(tmp_path, monkeypatch, """
        evidence:
          - reference: DOI:10.1/x
        """)
    assert _defects(audit(check_reports=False)) == ["MISSING_SNIPPET"]


def test_reuse_across_edges_of_one_graph_is_flagged(tmp_path, monkeypatch):
    _write_trait(tmp_path, monkeypatch, """
        causal_graphs:
          - graph_id: g1
            edges:
              - subject: a
                object: b
                evidence: [{reference: 'DOI:10.1/x', snippet: virulence factors present}]
              - subject: b
                object: c
                evidence: [{reference: 'DOI:10.1/x', snippet: virulence factors present}]
              - subject: c
                object: d
                evidence: [{reference: 'DOI:10.1/x', snippet: virulence factors present}]
        """)
    assert "REUSED_SNIPPET" in _defects(audit(check_reports=False))


def test_two_uses_are_not_yet_reuse(tmp_path, monkeypatch):
    _write_trait(tmp_path, monkeypatch, """
        causal_graphs:
          - graph_id: g1
            edges:
              - subject: a
                object: b
                evidence: [{reference: 'DOI:10.1/x', snippet: a genuinely recurring key phrase}]
              - subject: b
                object: c
                evidence: [{reference: 'DOI:10.1/x', snippet: a genuinely recurring key phrase}]
        """)
    assert "REUSED_SNIPPET" not in _defects(audit(check_reports=False))


def test_node_protein_snippets_have_stable_locators_and_share_graph_counts(tmp_path, monkeypatch):
    _write_trait(tmp_path, monkeypatch, """
        causal_graphs:
          - graph_id: g1
            edges:
              - subject: a
                object: b
                evidence:
                  - snippet: A shared snippet with enough words
            nodes:
              - node_id: a
                protein_examples:
                  - uniprot_id: UniProtKB:P12345
                    evidence:
                      - snippet: short
                      - snippet: This is ... truncated
                      - snippet: A shared snippet with enough words
                  - uniprot_id: UniProtKB:P23456
                    evidence:
                      - snippet: A shared snippet with enough words
                      - reference: PMID:123
          - graph_id: g2
            nodes:
              - node_id: b
                protein_examples:
                  - uniprot_id: UniProtKB:P12345
                    evidence:
                      - snippet: A shared snippet with enough words
        """)
    findings = audit(check_reports=False)
    assert [(f["locator"], f["defect"]) for f in findings] == [
        ("g1:a:UniProtKB:P12345[0]", "UNSUPPORTIVE_SNIPPET"),
        ("g1:a:UniProtKB:P12345[1]", "ELLIPTICAL_SNIPPET"),
        ("g1:a:UniProtKB:P23456[1]", "MISSING_SNIPPET"),
        ("g1:*", "REUSED_SNIPPET"),
    ]
    assert findings[-1]["detail"].startswith("3 evidence items")


def test_record_and_edge_evidence_are_both_walked():
    doc = {
        "evidence": [{"reference": "DOI:10.1/x"}],
        "causal_graphs": [{"graph_id": "g1", "edges": [
            {"subject": "a", "object": "b", "evidence": [{"reference": "DOI:10.1/y"}]}]}],
    }
    locators = [loc for loc, _, _ in iter_evidence(doc)]
    assert locators == ["evidence[0]", "g1:a->b[0]"]


# --- direction: the part that produced real false positives -------------

def test_prompt_evidence_is_extracted_from_front_matter():
    raw = textwrap.dedent("""\
        ---
        provider: falcon
        template_variables:
          evidence_summary: 'DOI:10.1/x: ArsB extrudes arsenite (note)'
        ---

        # Answer
        """)
    assert "ArsB extrudes arsenite" in _prompt_evidence(raw)


@pytest.mark.parametrize("raw", [
    "no front matter at all\n",
    "---\n: : not yaml : :\n---\nbody\n",
    "---\njust_a_string\n---\nbody\n",
    "---\ntemplate_variables: not-a-mapping\n---\nbody\n",
])
def test_unreadable_front_matter_degrades_to_shown_nothing(raw):
    """Failing open only ever adds findings a human dismisses — never hides one."""
    assert _prompt_evidence(raw) == ""


MARKER = "Warnings for claims that should not yet be curated into TraitMech"


def _write_report(tmp_path, evidence_summary: str, answer: str):
    """A report shaped like a real one: front matter, prompt echoed twice, answer."""
    research = tmp_path / "research" / "traits" / "ecology"
    research.mkdir(parents=True, exist_ok=True)
    (research / "x-deep-research-falcon.md").write_text(
        "---\n"
        "provider: falcon\n"
        "template_variables:\n"
        f"  evidence_summary: {evidence_summary!r}\n"
        "---\n\n"
        f"## Question\n\n- {MARKER}.\n\n"
        f"## Output\n\n- {MARKER}.\n\n"
        f"{answer}\n"
    )


def test_a_snippet_the_provider_was_given_is_not_an_echo(tmp_path, monkeypatch):
    """arsenic_tolerant's real shape: the prompt carried the quote, so the
    answer repeating it says nothing about where the YAML got it."""
    quote = "ArsB is an integral membrane protein able to extrude arsenite from the cell"
    _write_trait(tmp_path, monkeypatch, f"""
        evidence:
          - reference: DOI:10.1/x
            snippet: {quote}
        """)
    _write_report(tmp_path, f"DOI:10.1/x: {quote} (note)", f"# Report\n\n{quote}\n")
    assert "ECHOES_RESEARCH_REPORT" not in _defects(audit(check_reports=True))


def test_a_snippet_only_in_the_answer_is_an_echo(tmp_path, monkeypatch):
    quote = "cellobiohydrolases release cellobiose processively from cellulose chain ends"
    _write_trait(tmp_path, monkeypatch, f"""
        evidence:
          - reference: DOI:10.1/x
            snippet: {quote}
        """)
    _write_report(tmp_path, "DOI:10.1/z: something unrelated (note)", f"# Report\n\n{quote}\n")
    assert "ECHOES_RESEARCH_REPORT" in _defects(audit(check_reports=True))


def test_a_short_snippet_does_not_match_by_coincidence(tmp_path, monkeypatch):
    _write_trait(tmp_path, monkeypatch, """
        evidence:
          - reference: DOI:10.1/x
            snippet: cellulose degradation
        """)
    _write_report(tmp_path, "none", "# Report\n\ncellulose degradation happens here\n")
    assert "ECHOES_RESEARCH_REPORT" not in _defects(audit(check_reports=True))


def test_the_committed_baseline_matches_the_corpus():
    """The ratchet is only a ratchet if the frozen set is current."""
    from audit_evidence_snippets import DEFAULT_BASELINE, compare, load_baseline
    baseline = load_baseline(DEFAULT_BASELINE)
    assert baseline.counts, "baseline is empty — run `just audit-snippets --write-baseline`"
    # compare(), not key membership: `_key(r) not in baseline.counts` would
    # check presence only, ignoring both the occurrence count and the
    # REUSED_SNIPPET magnitude, so a third snippet-less reference or a graph
    # growing from 5 shared snippets to 50 would fail `just qc` while this test
    # passed. This is the only test comparing the committed baseline to the live
    # corpus, so it has to assert what qc enforces (#291).
    new = compare(audit(), baseline)
    assert new == [], f"{len(new)} findings are not baselined, e.g. {new[:2]}"


def test_fold_collapses_whitespace_left_by_stripped_punctuation():
    """An elliptical snippet must still match prose that lacks the ellipsis (#269).

    Stripping punctuation turns "…" into spaces; without a second collapse the
    snippet folds with a double space and the report's prose with one, so the
    substring test fails on exactly the snippets most worth verifying.
    """
    from audit_evidence_snippets import _fold
    snippet = _fold("GH48, GH6 with CBM2 domains … release glucose")
    prose = _fold("GH48 GH6 with CBM2 domains release glucose")
    assert "  " not in snippet
    assert snippet == prose


def test_the_audit_report_is_not_tracked(tmp_path):
    """It is rewritten mid-`qc`, so a committed copy is unobservably stale (#268)."""
    import subprocess
    out = subprocess.run(
        ["git", "ls-files", "reports/evidence_snippet_audit.tsv"],
        cwd=REPO_ROOT, capture_output=True, text=True).stdout.strip()
    assert out == "", (
        "reports/evidence_snippet_audit.tsv is tracked again; either untrack it "
        "or wire it into audit-derived-reports on a `git show HEAD:` basis")


# --- baseline identity (#270) -------------------------------------------

def _row(file, locator, defect, detail=""):
    return {"file": file, "locator": locator, "defect": defect,
            "severity": "WARN", "detail": detail}


def test_the_key_ignores_the_evidence_array_index():
    """evidence[1] renumbers to evidence[0] when item 0 is deleted — an
    improvement that used to fail qc as a new finding (#270)."""
    from audit_evidence_snippets import _key
    assert _key(_row("f.yaml", "evidence[1]", "MISSING_SNIPPET")) == \
           _key(_row("f.yaml", "evidence[0]", "MISSING_SNIPPET"))
    assert _key(_row("f.yaml", "g1:a->b[2]", "MISSING_SNIPPET")) == \
           _key(_row("f.yaml", "g1:a->b[0]", "MISSING_SNIPPET"))


def test_the_key_ignores_volatile_detail():
    """detail carries the full snippet and the DOI, so retyping a still-bad
    snippet flipped the key. audit_causal_graphs learned this first."""
    from audit_evidence_snippets import _key
    assert _key(_row("f.yaml", "evidence[0]", "ELLIPTICAL_SNIPPET", "a ... b")) == \
           _key(_row("f.yaml", "evidence[0]", "ELLIPTICAL_SNIPPET", "c ... d"))


def test_the_key_still_separates_files_locators_and_defects():
    from audit_evidence_snippets import _key
    base = _row("f.yaml", "evidence[0]", "MISSING_SNIPPET")
    assert _key(base) != _key(_row("g.yaml", "evidence[0]", "MISSING_SNIPPET"))
    assert _key(base) != _key(_row("f.yaml", "g1:a->b[0]", "MISSING_SNIPPET"))
    assert _key(base) != _key(_row("f.yaml", "evidence[0]", "ELLIPTICAL_SNIPPET"))


def test_fewer_occurrences_than_baselined_is_an_improvement():
    from audit_evidence_snippets import Baseline, compare
    rows = [_row("f.yaml", "evidence[0]", "MISSING_SNIPPET")]
    baseline = Baseline({("f.yaml", "evidence[]", "MISSING_SNIPPET"): 2}, {})
    assert compare(rows, baseline) == []


def test_one_more_occurrence_than_baselined_is_new():
    """The false negative a set-membership key would have introduced: a THIRD
    missing snippet matching a baselined pair and passing silently (#270)."""
    from audit_evidence_snippets import Baseline, compare
    rows = [_row("f.yaml", f"evidence[{i}]", "MISSING_SNIPPET") for i in range(3)]
    baseline = Baseline({("f.yaml", "evidence[]", "MISSING_SNIPPET"): 2}, {})
    new = compare(rows, baseline)
    assert len(new) == 1


def test_an_unbaselined_key_is_new():
    from audit_evidence_snippets import Baseline, compare
    rows = [_row("f.yaml", "evidence[0]", "ELLIPTICAL_SNIPPET")]
    assert len(compare(rows, Baseline({}, {}))) == 1


# --- magnitude ratchet for aggregate defects (#291) ----------------------

def _reused(n, graph="g1:*", file="f.yaml"):
    return _row(file, graph, "REUSED_SNIPPET",
                f"{n} evidence items share one snippet: 'virulence factors'")


def test_a_worse_reused_count_is_new_despite_the_same_key():
    """REUSED_SNIPPET has no index and carries its magnitude in detail, so
    dropping detail from the key let 3 -> 9 pass as one unchanged finding."""
    from audit_evidence_snippets import Baseline, _key, _magnitude_key, compare
    baseline = Baseline({_key(_reused(3)): 1}, {_magnitude_key(_reused(3)): 3})
    assert len(compare([_reused(9)], baseline)) == 1


def test_a_better_reused_count_still_passes():
    """The rot #270 fixed, from the other side: a count in the KEY would make
    3 -> 2 an unbaselined finding and fail on an improvement."""
    from audit_evidence_snippets import Baseline, _key, _magnitude_key, compare
    baseline = Baseline({_key(_reused(3)): 1}, {_magnitude_key(_reused(3)): 3})
    assert compare([_reused(2)], baseline) == []
    assert compare([_reused(3)], baseline) == []


def test_a_character_count_is_not_ratcheted():
    """UNSUPPORTIVE_SNIPPET's leading integer is a length, where larger is
    BETTER — ratcheting it would flag 6 chars growing to 10 as a regression."""
    from audit_evidence_snippets import _magnitude
    assert _magnitude(_row("f.yaml", "evidence[0]", "UNSUPPORTIVE_SNIPPET",
                           "6 chars, supports nothing specific: 'toxins'")) == 0
    assert _magnitude(_reused(7)) == 7


def test_the_real_baseline_records_reused_magnitudes():
    """Guards the wiring: a baseline read without magnitudes silently disarms."""
    from audit_evidence_snippets import DEFAULT_BASELINE, load_baseline
    magnitudes = [v for v in load_baseline(DEFAULT_BASELINE).magnitudes.values() if v]
    assert magnitudes, "no REUSED_SNIPPET magnitudes captured from the baseline"
    assert max(magnitudes) >= 3


def test_two_reused_snippets_in_one_graph_get_separate_magnitudes():
    """`{graph_id}:*` means every reused snippet in a graph shares a _key(), so
    a per-key max would let the smaller of an uneven pair grow to the larger
    unnoticed — trophic_type_classification_axes already carries two (#291)."""
    from audit_evidence_snippets import Baseline, _key, _magnitude_key, compare
    a = _row("f.yaml", "g1:*", "REUSED_SNIPPET",
             "3 evidence items share one snippet: 'carbon source'")
    b = _row("f.yaml", "g1:*", "REUSED_SNIPPET",
             "8 evidence items share one snippet: 'energy source'")
    assert _key(a) == _key(b)
    assert _magnitude_key(a) != _magnitude_key(b)
    baseline = Baseline({_key(a): 2},
                        {_magnitude_key(a): 3, _magnitude_key(b): 8})
    worse_a = dict(a, detail="7 evidence items share one snippet: 'carbon source'")
    assert len(compare([worse_a, b], baseline)) == 1, \
        "the smaller snippet grew to below the larger's magnitude and passed"


# ------------------------------------------------- reworded shared snippet (#292)
#
# The magnitude key folds the snippet TEXT in, because two reuse groups in one
# graph share a _key() and keying on the graph alone lets the smaller grow up to
# the larger unnoticed (#291). The cost was that REWORDING a shared snippet
# produced an unseen key, its baselined magnitude read as 0, and a curator was
# told something got worse when nothing had — pushing them at --write-baseline,
# which is the rot #270 was about.


def _reworded(n, graph="g1:*", file="f.yaml"):
    """Same group, same count — only the quoted text differs."""
    return _row(file, graph, "REUSED_SNIPPET",
                f"{n} evidence items share one snippet: 'virulence factors of the pathogen'")


def test_rewording_the_only_shared_snippet_is_not_new():
    """One baselined magnitude under this key means there is nothing smaller to
    grow into something larger, so comparing against it is safe by construction."""
    from audit_evidence_snippets import (
        Baseline, _key, _magnitude_key, compare)
    baseline = Baseline({_key(_reused(3)): 1}, {_magnitude_key(_reused(3)): 3})
    assert compare([_reworded(3)], baseline) == []


def test_rewording_does_not_let_the_count_grow():
    """The fallback must still ratchet: same group, reworded, but WORSE."""
    from audit_evidence_snippets import (
        Baseline, _key, _magnitude_key, compare)
    baseline = Baseline({_key(_reused(3)): 1}, {_magnitude_key(_reused(3)): 3})
    assert len(compare([_reworded(9)], baseline)) == 1


def test_a_graph_with_two_reuse_groups_still_fails_closed():
    """#292 rejected a per-key MAX fallback because with groups of 4 and 2 the
    2 could be reworded and grown to 4 while the max sheltered it. With more
    than one baselined magnitude the fallback declines, so that cannot happen."""
    from audit_evidence_snippets import (
        Baseline, _key, _magnitude_key, compare)
    baseline = Baseline(
        {_key(_reused(4)): 2},
        {_magnitude_key(_reused(4)): 4,
         _magnitude_key(_row("f.yaml", "g1:*", "REUSED_SNIPPET",
                             "2 evidence items share one snippet: 'energy source'")): 2},
    )
    # the smaller group, reworded and grown to the larger's magnitude
    grown = _row("f.yaml", "g1:*", "REUSED_SNIPPET",
                 "4 evidence items share one snippet: 'energy source used'")
    assert len(compare([grown], baseline)) == 1


def test_an_unrelated_graph_is_not_borrowed_from():
    """The fallback is scoped by _key(), so a different graph's magnitude cannot
    shelter this one."""
    from audit_evidence_snippets import (
        Baseline, _key, _magnitude_key, compare)
    baseline = Baseline({_key(_reused(3)): 1},
                        {_magnitude_key(_reused(9, graph="other:*")): 9})
    assert len(compare([_reworded(3)], baseline)) == 1


def test_unquoted_definition_source_flagged_when_quoted_on_edge_or_sibling(tmp_path, monkeypatch):
    """A PMID:/DOI: definition_source omitted from record-level evidence[].reference
    is flagged when a verbatim snippet for that source already exists on the record's
    causal_graphs edges or parent/sibling records (#1981)."""
    traits = _write_trait(tmp_path, monkeypatch, """
        id: traitmech:000001
        definition_source: DOI:10.1111/1751-7915.13849
        evidence:
          - reference: PMID:12345678
            snippet: an unrelated quote that does not cite the definition source
        causal_graphs:
          - graph_id: g1
            edges:
              - subject: a
                object: b
                evidence:
                  - reference: DOI:10.1111/1751-7915.13849
                    snippet: Cyanophycin is a non-ribosomally synthesized biopolymer
        """)
    assert audit(check_reports=False, check_definition_sources=False) == []
    findings = audit(check_reports=False, check_definition_sources=True)
    assert _defects(findings) == ["UNQUOTED_DEFINITION_SOURCE"]
    assert findings[0]["locator"] == "definition_source"

    # Once the definition_source is added to record-level evidence[], the finding clears
    (traits / "x.yaml").write_text(textwrap.dedent("""
        id: traitmech:000001
        definition_source: DOI:10.1111/1751-7915.13849
        evidence:
          - reference: DOI:10.1111/1751-7915.13849
            snippet: Cyanophycin is a non-ribosomally synthesized biopolymer
        causal_graphs:
          - graph_id: g1
            edges:
              - subject: a
                object: b
                evidence:
                  - reference: DOI:10.1111/1751-7915.13849
                    snippet: Cyanophycin is a non-ribosomally synthesized biopolymer
        """))
    assert audit(check_reports=False, check_definition_sources=True) == []


def test_unquoted_definition_source_parent_sibling_propagation_and_short_snippet_filter(
    tmp_path, monkeypatch
):
    """A child trait citing a parent/sibling's quoted PMID in definition_source without
    a valid record-level quote (or with only an elliptical/short snippet) is flagged."""
    traits = _write_trait(tmp_path, monkeypatch, """
        id: traitmech:000010
        definition_source: PMID:12829273
        evidence:
          - reference: PMID:12829273
            snippet: Heavy-metal resistance in prokaryotes is mediated by efflux systems
        """)
    (traits / "child.yaml").write_text(textwrap.dedent("""
        id: traitmech:000011
        parent_traits:
          - traitmech:000010
        definition_source: PMID:12829273
        evidence:
          - reference: PMID:99999999
            snippet: An unrelated reference on a child trait without the parent quote
        """))
    findings = audit(check_reports=False, check_definition_sources=True)
    assert [f["defect"] for f in findings] == ["UNQUOTED_DEFINITION_SOURCE"]
    assert findings[0]["file"].endswith("child.yaml")

    # An elliptical snippet on record-level evidence does not suppress UNQUOTED_DEFINITION_SOURCE
    (traits / "child.yaml").write_text(textwrap.dedent("""
        id: traitmech:000011
        parent_traits:
          - traitmech:000010
        definition_source: PMID:12829273
        evidence:
          - reference: PMID:12829273
            snippet: Heavy-metal resistance ... mediated by efflux systems
        """))
    defects = _defects(audit(check_reports=False, check_definition_sources=True))
    assert "UNQUOTED_DEFINITION_SOURCE" in defects
    assert "ELLIPTICAL_SNIPPET" in defects


def test_unquoted_definition_source_identifier_field_and_snippet_less_evidence(
    tmp_path, monkeypatch
):
    """TraitRecord YAML files use `identifier:` (not `id:`) for their primary CURIE,
    and snippet-less record-level `evidence[]` entries for `definition_source` must
    still trigger `UNQUOTED_DEFINITION_SOURCE` when a verbatim quote exists in-corpus."""
    traits = _write_trait(tmp_path, monkeypatch, """
        identifier: METPO:1001000
        definition_source: PMID:16159787
        evidence:
          - reference: PMID:16159787
            supports: SUPPORT
        """)
    (traits / "child.yaml").write_text(textwrap.dedent("""
        identifier: METPO:1001001
        parent_traits:
          - METPO:1001000
        definition_source: PMID:16159787
        evidence:
          - reference: PMID:16159787
            supports: SUPPORT
            snippet: The majority of known psychrophiles are Gram-negative bacteria
        """))
    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = [f for f in findings if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"]
    assert len(unquoted) == 1
    assert unquoted[0]["file"].endswith("x.yaml")
    assert "lacks a non-elliptical verbatim snippet in record-level evidence[]" in unquoted[0]["detail"]

    # Also test parent-to-child propagation via `identifier:` when child has snippet-less evidence
    (traits / "x.yaml").write_text(textwrap.dedent("""
        identifier: METPO:1001000
        definition_source: PMID:16159787
        evidence:
          - reference: PMID:16159787
            supports: SUPPORT
            snippet: The majority of known psychrophiles are Gram-negative bacteria
        """))
    (traits / "child.yaml").write_text(textwrap.dedent("""
        identifier: METPO:1001001
        parent_traits:
          - METPO:1001000
        definition_source: PMID:16159787
        evidence:
          - reference: PMID:16159787
            supports: SUPPORT
        """))
    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = [f for f in findings if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"]
    assert len(unquoted) == 1
    assert unquoted[0]["file"].endswith("child.yaml")
    assert "lacks a non-elliptical verbatim snippet in record-level evidence[]" in unquoted[0]["detail"]


def test_unquoted_definition_source_object_property_predicate_stems(
    tmp_path, monkeypatch
):
    """OBJECT_PROPERTY records carry short predicate-stem snippets (e.g. 'alkaline',
    'compartment', 'acid production'); 1-word stems (<12 chars) satisfy OBJECT_PROPERTY
    definition_source coverage and >=12-char OBJECT_PROPERTY stems do not propagate as
    full-sentence quotes to sibling records (#2002, traitmech-infra-0006)."""
    traits = _write_trait(tmp_path, monkeypatch, """
        identifier: METPO:2000003
        term_kind: OBJECT_PROPERTY
        parent_traits:
          - METPO:2000001
        definition_source: PMID:21413255
        evidence:
          - reference: PMID:21413255
            snippet: acid production
        """)
    (traits / "builds_base_from.yaml").write_text(textwrap.dedent("""
        identifier: METPO:2000004
        term_kind: OBJECT_PROPERTY
        parent_traits:
          - METPO:2000001
        definition_source: PMID:21413255
        evidence:
          - reference: PMID:21413255
            snippet: alkaline
        """))
    (traits / "class_sibling.yaml").write_text(textwrap.dedent("""
        identifier: METPO:1009999
        term_kind: CLASS
        parent_traits:
          - METPO:2000001
        definition_source: PMID:21413255
        evidence:
          - reference: PMID:21413255
        """))
    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = [f for f in findings if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"]
    assert unquoted == []

    # Even when a CLASS record provides a full-sentence quote for PMID:21413255,
    # the OBJECT_PROPERTY record with a non-empty 1-word stem ('alkaline') is not flagged,
    # whereas a snippet-less OBJECT_PROPERTY record is flagged.
    (traits / "class_sibling.yaml").write_text(textwrap.dedent("""
        identifier: METPO:1009999
        term_kind: CLASS
        parent_traits:
          - METPO:2000001
        definition_source: PMID:21413255
        evidence:
          - reference: PMID:21413255
            snippet: Organisms that produce alkaline metabolites from the substrate raise pH
        """))
    (traits / "unquoted_prop.yaml").write_text(textwrap.dedent("""
        identifier: METPO:2000999
        term_kind: OBJECT_PROPERTY
        parent_traits:
          - METPO:2000001
        definition_source: PMID:21413255
        evidence:
          - reference: PMID:21413255
        """))
    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = [f for f in findings if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"]
    assert len(unquoted) == 1
    assert unquoted[0]["file"].endswith("unquoted_prop.yaml")


def test_unquoted_definition_source_corpus_wide_16char_quote_when_in_evidence(
    tmp_path, monkeypatch
):
    """When a CLASS record cites definition_source in evidence[].reference without a
    snippet (def_source_in_ev == True), UNQUOTED_DEFINITION_SOURCE also checks
    corpus-wide >=16-char non-elliptical quotes on non-OBJECT_PROPERTY records,
    catching 2-hop ancestors and cross-cohort records (#2002, traitmech-infra-0007)."""
    traits = _write_trait(tmp_path, monkeypatch, """
        identifier: METPO:1005001
        term_kind: CLASS
        parent_traits:
          - METPO:1005000
        definition_source: PMID:99887766
        evidence:
          - reference: PMID:99887766
            supports: SUPPORT
        """)
    # Unrelated cohort record (no shared parent_traits) with a <16-char quote (14 chars):
    # does NOT trigger corpus-wide propagation.
    (traits / "unrelated_short.yaml").write_text(textwrap.dedent("""
        identifier: METPO:1006001
        term_kind: CLASS
        parent_traits:
          - METPO:1006000
        definition_source: PMID:11223344
        evidence:
          - reference: PMID:99887766
            supports: SUPPORT
            snippet: pH homeostasis
        """))
    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = [f for f in findings if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"]
    assert unquoted == []

    # Unrelated cohort CLASS record with a >=16-char non-elliptical quote for PMID:99887766:
    # triggers UNQUOTED_DEFINITION_SOURCE on x.yaml because x.yaml cites PMID:99887766
    # in evidence[].reference without a snippet.
    (traits / "unrelated_long.yaml").write_text(textwrap.dedent("""
        identifier: METPO:1007001
        term_kind: CLASS
        parent_traits:
          - METPO:1007000
        definition_source: PMID:99887766
        evidence:
          - reference: PMID:99887766
            supports: SUPPORT
            snippet: Denitrification is the dissimilatory reduction of nitrate or nitrite
        """))
    # Unrelated CLASS record that does NOT cite PMID:99887766 in evidence[].reference at all
    # (def_source_in_ev == False) is not flagged by distant corpus-wide quotes.
    (traits / "unrelated_absent_ev.yaml").write_text(textwrap.dedent("""
        identifier: METPO:1008001
        term_kind: CLASS
        parent_traits:
          - METPO:1008000
        definition_source: PMID:99887766
        evidence:
          - reference: PMID:55667788
            supports: SUPPORT
            snippet: Dissimilatory reduction of nitrate to dinitrogen gas under anoxia
        """))
    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = [f for f in findings if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"]
    assert len(unquoted) == 1
    assert unquoted[0]["file"].endswith("x.yaml")
    assert "lacks a non-elliptical verbatim snippet in record-level evidence[]" in unquoted[0]["detail"]

    # Adding a verbatim quote to x.yaml clears the finding.
    (traits / "x.yaml").write_text(textwrap.dedent("""
        identifier: METPO:1005001
        term_kind: CLASS
        parent_traits:
          - METPO:1005000
        definition_source: PMID:99887766
        evidence:
          - reference: PMID:99887766
            supports: SUPPORT
            snippet: Denitrification is the dissimilatory reduction of nitrate or nitrite
        """))
    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = [f for f in findings if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"]
    assert unquoted == []


def test_unquoted_definition_source_defense_finder_wiki_doi_to_pmid_alias_file(
    tmp_path, monkeypatch
):
    """When data/raw/defense_finder/wiki/List_system_article.md maps a DOI to a PMID,
    a CLASS record citing the DOI in definition_source while quoting its mapped PMID
    in evidence[] is flagged by UNQUOTED_DEFINITION_SOURCE (#2002, traitmech-infra-0008)."""
    traits = _write_trait(tmp_path, monkeypatch, """
        identifier: traitmech:000516
        term_kind: CLASS
        definition_source: DOI:10.1093/nar/gky781
        evidence:
          - reference: PMID:30202937
            supports: SUPPORT
            snippet: Functional metagenomic selections for DNA modifications identify a family
        """)
    wiki_md = tmp_path / "data" / "raw" / "defense_finder" / "wiki" / "List_system_article.md"
    wiki_md.parent.mkdir(parents=True, exist_ok=True)
    wiki_md.write_text(textwrap.dedent(r"""
        | System | DOI | PMID | Title |
        | --- | --- | --- | --- |
        | TagI | 10\.1093/nar/gky781 | PMID:30202937 | Functional metagenomic selections |
        | MazEF | 10\.1016/s1097-2765(03)00409-x | 12962616 | MazF is an endoribonuclease |
        """))
    aliases = aes._load_defense_finder_ref_aliases()
    assert "PMID:30202937" in aliases["DOI:10.1093/nar/gky781"]
    assert "DOI:10.1093/nar/gky781" in aliases["PMID:30202937"]
    assert "PMID:12962616" in aliases["DOI:10.1016/s1097-2765(03)00409-x"]

    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = [f for f in findings if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"]
    assert len(unquoted) == 1
    assert unquoted[0]["file"].endswith("x.yaml")
    assert "is absent from record-level evidence[].reference" in unquoted[0]["detail"]

    # Aligning evidence[0].reference with definition_source clears the finding.
    (traits / "x.yaml").write_text(textwrap.dedent("""
        identifier: traitmech:000516
        term_kind: CLASS
        definition_source: DOI:10.1093/nar/gky781
        evidence:
          - reference: DOI:10.1093/nar/gky781
            supports: SUPPORT
            snippet: Functional metagenomic selections for DNA modifications identify a family
        """))
    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = [f for f in findings if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"]
    assert unquoted == []


def test_unquoted_definition_source_in_record_list_system_article_doi_pmid_pair(
    tmp_path, monkeypatch
):
    """Even when data/raw/defense_finder/wiki/List_system_article.md is absent on disk,
    in-record List_system_article.md table rows paired with a single quoted PMID
    resolve DOI<->PMID aliases when the wiki row cites the same DOI as definition_source,
    without falsely aliasing records whose wiki row cites a different review DOI
    (#2002, traitmech-infra-0008)."""
    traits = _write_trait(tmp_path, monkeypatch, r"""
        identifier: traitmech:000516
        term_kind: CLASS
        definition_source: DOI:10.1093/nar/gky781
        evidence:
          - reference: PMID:30202937
            supports: SUPPORT
            snippet: Functional metagenomic selections for DNA modifications identify a family
          - reference: https://raw.githubusercontent.com/mdmparis/defense-finder/master/wiki/List_system_article.md
            supports: SUPPORT
            snippet: '| TagI | 10\.1093/nar/gky781 | Functional metagenomic selections |'
        """)
    # Record where List_system_article.md cites a general review DOI different from
    # the primary paper PMID in definition_source/evidence[0] — must NOT be falsely aliased.
    (traits / "abia_like.yaml").write_text(textwrap.dedent(r"""
        identifier: traitmech:000249
        term_kind: CLASS
        definition_source: PMID:2937000
        evidence:
          - reference: PMID:2937000
            supports: SUPPORT
            snippet: Cloning and localization of a Streptococcus lactis plasmid gene
          - reference: https://raw.githubusercontent.com/mdmparis/defense-finder/master/wiki/List_system_article.md
            supports: SUPPORT
            snippet: '| AbiA | 10\.1016/j.mib.2005.06.006 | Phage resistance mechanisms |'
        """))
    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = [f for f in findings if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"]
    assert len(unquoted) == 1
    assert unquoted[0]["file"].endswith("x.yaml")

    # Aligning evidence[0].reference to DOI:10.1093/nar/gky781 clears x.yaml.
    (traits / "x.yaml").write_text(textwrap.dedent(r"""
        identifier: traitmech:000516
        term_kind: CLASS
        definition_source: DOI:10.1093/nar/gky781
        evidence:
          - reference: DOI:10.1093/nar/gky781
            supports: SUPPORT
            snippet: Functional metagenomic selections for DNA modifications identify a family
          - reference: https://raw.githubusercontent.com/mdmparis/defense-finder/master/wiki/List_system_article.md
            supports: SUPPORT
            snippet: '| TagI | 10\.1093/nar/gky781 | Functional metagenomic selections |'
        """))
    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = [f for f in findings if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"]
    assert unquoted == []


def test_unquoted_definition_source_pmc_europepmc_and_repeated_def_source_aliases(
    tmp_path, monkeypatch
):
    """_record_wiki_doi_aliases recognizes PMC and EuropePMC PPR primary references in
    record_refs and pairs definition_source: DOI:... with the single quoted primary
    PMID/PMC/EuropePMC reference when List_system_article.md, canonical_examples[].reference,
    or synonyms[].source confirms the same publication (#2002, traitmech-infra-0009)."""
    traits = _write_trait(tmp_path, monkeypatch, r"""
        identifier: traitmech:000279
        term_kind: CLASS
        definition_source: DOI:10.1101/2023.05.31.542886
        evidence:
          - reference: https://europepmc.org/article/PPR/PPR668921
            supports: SUPPORT
            snippet: Bacteria use a variety of immune systems to protect themselves from phage infection
          - reference: https://raw.githubusercontent.com/mdmparis/defense-finder/master/wiki/List_system_article.md
            supports: SUPPORT
            snippet: '| Card_NLR | 10\.1101/2023.05.31.542886 | Gasdermin and subtilase |'
        """)
    (traits / "pd_t2_1.yaml").write_text(textwrap.dedent(r"""
        identifier: traitmech:000435
        term_kind: CLASS
        definition_source: DOI:10.1093/nar/gkad258
        evidence:
          - reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC10250213/
            supports: SUPPORT
            snippet: Systematic discovery of antiphage defense systems in the microbial pangenome
          - reference: https://raw.githubusercontent.com/mdmparis/defense-finder/master/wiki/List_system_article.md
            supports: SUPPORT
            snippet: '| PD-T2-1 | 10\.1093/nar/gkad258 | Vassallo et al., 2022 |'
        """))
    (traits / "abia.yaml").write_text(textwrap.dedent(r"""
        identifier: traitmech:000249
        term_kind: CLASS
        definition_source: DOI:10.1128/jb.172.1.104-109.1990
        evidence:
          - reference: PMID:2152894
            supports: SUPPORT
            snippet: Cloning and localization of a Streptococcus lactis plasmid gene
          - reference: https://raw.githubusercontent.com/mdmparis/defense-finder/master/wiki/List_system_article.md
            supports: SUPPORT
            snippet: '| AbiA | 10\.1016/j.mib.2005.06.006 | Phage resistance mechanisms |'
        canonical_examples:
          - taxon: Lactococcus lactis
            ncbi_taxid: NCBITaxon:1358
            value: 'true'
            reference: DOI:10.1128/jb.172.1.104-109.1990
        """))
    (traits / "lit.yaml").write_text(textwrap.dedent("""
        identifier: traitmech:000395
        term_kind: CLASS
        definition_source: DOI:10.1002/j.1460-2075.1987.tb02579.x
        synonyms:
          - label: T4 exclusion by e14 prophage lit gene
            scope: RELATED
            source: DOI:10.1002/j.1460-2075.1987.tb02579.x
        evidence:
          - reference: PMID:2824193
            supports: SUPPORT
            snippet: Overproduction of the Lit protein causes severe inhibition of gene expression
        """))
    # Unrelated DOI in definition_source without List_system_article.md or repeated
    # canonical_examples/synonyms reference must NOT be falsely aliased.
    (traits / "unrelated.yaml").write_text(textwrap.dedent("""
        identifier: traitmech:000999
        term_kind: CLASS
        definition_source: DOI:10.1038/nrmicro3380
        evidence:
          - reference: PMID:99999999
            supports: SUPPORT
            snippet: An unrelated open-access review quote that does not match definition_source
        """))

    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = sorted(
        f["file"].rsplit("/", 1)[-1]
        for f in findings
        if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"
    )
    assert unquoted == ["abia.yaml", "lit.yaml", "pd_t2_1.yaml", "x.yaml"]

    # Aligning evidence[0].reference to definition_source clears all four records.
    for fname, doi in [
        ("x.yaml", "DOI:10.1101/2023.05.31.542886"),
        ("pd_t2_1.yaml", "DOI:10.1093/nar/gkad258"),
        ("abia.yaml", "DOI:10.1128/jb.172.1.104-109.1990"),
        ("lit.yaml", "DOI:10.1002/j.1460-2075.1987.tb02579.x"),
    ]:
        p = traits / fname
        text = p.read_text()
        for old_ref in (
            "https://europepmc.org/article/PPR/PPR668921",
            "https://pmc.ncbi.nlm.nih.gov/articles/PMC10250213/",
            "PMID:2152894",
            "PMID:2824193",
        ):
            text = text.replace(f"reference: {old_ref}", f"reference: {doi}")
        p.write_text(text)

    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = [f for f in findings if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"]
    assert unquoted == []


def test_unquoted_definition_source_corpus_16_when_def_source_repeated_outside_evidence(
    tmp_path, monkeypatch
):
    """has_corpus_16_quote flags CLASS records whose definition_source is absent from
    record-level evidence[].reference when definition_source is repeated in
    synonyms[].source, canonical_examples[].reference, or
    causal_graphs[].edges[].evidence[].reference and has a >=16-char quote in
    corpus_quoted_refs_16 (#2002, traitmech-infra-0010)."""
    traits = _write_trait(tmp_path, monkeypatch, """
        identifier: traitmech:009001
        term_kind: CLASS
        parent_traits:
          - METPO:1000901
        definition_source: DOI:10.1126/science.1254070
        evidence:
          - reference: DOI:10.1126/science.1254070
            supports: SUPPORT
            snippet: Decoupling function and taxonomy in the global ocean microbiome
          - reference: DOI:10.1038/nrmicro1852
            supports: SUPPORT
            snippet: The microbial Engines that Drive Earth Biogeochemical Cycles
          - reference: DOI:10.1146/annurev.micro.62.081307.162918
            supports: SUPPORT
            snippet: Biogeochemical cycles of elements are driven by microbial metabolism
        """)
    (traits / "faprotax_syn.yaml").write_text(textwrap.dedent("""
        identifier: traitmech:000121
        term_kind: CLASS
        parent_traits:
          - METPO:1000602
        definition_source: DOI:10.1126/science.1254070
        synonyms:
          - label: human_gut
            scope: EXACT
            source: DOI:10.1126/science.1254070
        evidence:
          - reference: PMID:11111111
            supports: SUPPORT
            snippet: Supporting study for gut-associated microbial functional group
        """))
    (traits / "faprotax_ex.yaml").write_text(textwrap.dedent("""
        identifier: traitmech:000122
        term_kind: CLASS
        parent_traits:
          - METPO:1000602
        definition_source: DOI:10.1038/nrmicro1852
        canonical_examples:
          - taxon: Escherichia coli
            ncbi_taxid: NCBITaxon:562
            value: 'true'
            reference: DOI:10.1038/nrmicro1852
        evidence:
          - reference: PMID:22222222
            supports: SUPPORT
            snippet: Supporting study for canonical example reference repetition
        """))
    (traits / "edge_repeat.yaml").write_text(textwrap.dedent("""
        identifier: traitmech:000123
        term_kind: CLASS
        parent_traits:
          - METPO:1000602
        definition_source: DOI:10.1146/annurev.micro.62.081307.162918
        evidence:
          - reference: PMID:33333333
            supports: SUPPORT
            snippet: Supporting study for causal graph edge reference repetition
        causal_graphs:
          - graph_id: g1
            edges:
              - subject: n1
                object: n2
                evidence:
                  - reference: DOI:10.1146/annurev.micro.62.081307.162918
                    supports: SUPPORT
        """))
    # A record in an unrelated cohort that does NOT cite or repeat definition_source
    # anywhere in evidence, synonyms, canonical_examples, or causal_graphs is not flagged.
    (traits / "unrepeated.yaml").write_text(textwrap.dedent("""
        identifier: traitmech:000124
        term_kind: CLASS
        parent_traits:
          - METPO:1000602
        definition_source: DOI:10.1126/science.1254070
        evidence:
          - reference: PMID:44444444
            supports: SUPPORT
            snippet: Supporting study that does not repeat definition_source anywhere
        """))

    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = sorted(
        f["file"].rsplit("/", 1)[-1]
        for f in findings
        if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"
    )
    assert unquoted == ["edge_repeat.yaml", "faprotax_ex.yaml", "faprotax_syn.yaml"]
    for f in findings:
        if f["defect"] == "UNQUOTED_DEFINITION_SOURCE":
            assert "is absent from record-level evidence[].reference" in f["detail"]


def test_unquoted_definition_source_canonicalizes_doi_casing_across_sets(
    tmp_path, monkeypatch
):
    """_norm_ref canonicalizes DOI casing across record_refs, record_any_refs,
    family_quoted, and corpus_quoted_refs_16 so case-variant DOI citations match
    without false positives or false negatives (#2002, traitmech-infra-0012)."""
    assert aes._norm_ref("doi:10.1093/NAR/GKY781") == "DOI:10.1093/nar/gky781"
    assert aes._norm_ref("PMID:12345678") == "PMID:12345678"

    # Donor record provides uppercase DOI quote in family_quoted (for METPO:1000800)
    # and corpus_quoted_refs_16.
    traits = _write_trait(tmp_path, monkeypatch, """
        identifier: traitmech:009100
        term_kind: CLASS
        parent_traits:
          - METPO:1000800
        definition_source: DOI:10.1002/(SICI)1097-0290(19991005)65:1<1::AID-BIT1>3.0.CO;2-H
        evidence:
          - reference: DOI:10.1002/(SICI)1097-0290(19991005)65:1<1::AID-BIT1>3.0.CO;2-H
            supports: SUPPORT
            snippet: Bioreactor cultivation of hyperthermophilic archaea at high temperature
          - reference: DOI:10.1093/NAR/GKY781
            supports: SUPPORT
            snippet: Functional metagenomic selections for DNA modifications identify a family
        """)
    # 1. Same-record case-variant match in record_refs: definition_source has uppercase SICI
    # while record-level evidence[0].reference has lowercase sici -> must NOT be flagged.
    (traits / "same_record_case_match.yaml").write_text(textwrap.dedent("""
        identifier: traitmech:009101
        term_kind: CLASS
        parent_traits:
          - METPO:1000800
        definition_source: DOI:10.1002/(SICI)1097-0290(19991005)65:1<1::AID-BIT1>3.0.CO;2-H
        evidence:
          - reference: DOI:10.1002/(sici)1097-0290(19991005)65:1<1::aid-bit1>3.0.co;2-h
            supports: SUPPORT
            snippet: Bioreactor cultivation of hyperthermophilic archaea at high temperature
        """))
    # 2. Sibling record in family_quoted with lowercase definition_source and no quote -> flagged.
    (traits / "family_case_unquoted.yaml").write_text(textwrap.dedent("""
        identifier: traitmech:009102
        term_kind: CLASS
        parent_traits:
          - METPO:1000800
        definition_source: DOI:10.1002/(sici)1097-0290(19991005)65:1<1::aid-bit1>3.0.co;2-h
        evidence:
          - reference: PMID:88888888
            supports: SUPPORT
            snippet: An unrelated reference on a sibling record lacking the DOI quote
        """))
    # 3. Unrelated cohort record in corpus_quoted_refs_16 with lowercase definition_source
    # and uppercase snippet-less evidence[0].reference (record_any_refs) -> flagged with
    # "lacks a non-elliptical verbatim snippet in record-level evidence[]".
    (traits / "corpus_case_unquoted.yaml").write_text(textwrap.dedent("""
        identifier: traitmech:009103
        term_kind: CLASS
        parent_traits:
          - METPO:1000999
        definition_source: DOI:10.1093/nar/gky781
        evidence:
          - reference: DOI:10.1093/NAR/GKY781
            supports: SUPPORT
        """))

    findings = audit(check_reports=False, check_definition_sources=True)
    unquoted = {
        f["file"].rsplit("/", 1)[-1]: f["detail"]
        for f in findings
        if f["defect"] == "UNQUOTED_DEFINITION_SOURCE"
    }
    assert set(unquoted) == {"corpus_case_unquoted.yaml", "family_case_unquoted.yaml"}
    assert "is absent from record-level evidence[].reference" in unquoted["family_case_unquoted.yaml"]
    assert "lacks a non-elliptical verbatim snippet in record-level evidence[]" in unquoted["corpus_case_unquoted.yaml"]




