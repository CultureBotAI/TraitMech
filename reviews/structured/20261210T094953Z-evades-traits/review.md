# Adversarial batch review of 32 EVADES-reconciled microbiology TraitRecords (traitmech:000736-traitmech:000767)

- Review: 20261210T094953Z-evades-traits
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-10T09:24:53Z
- Finished UTC: 2026-12-10T09:49:53Z
- Reviewer: antigravity (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Batch scientific and technical review of all 32 new microbiology TraitRecords (traitmech:000736-traitmech:000767; 29 GENOMICS, 3 PHYSIOLOGY) derived from EVADES (DOI:10.1002/pro.70888, issue #2109) at commit 3b92bef00b3a1557dad76e91a1f178b3b37e5677. All 32 records pass closed-mode LinkML validation, citation bar (&gt;=2 independent peer-reviewed publications per record, 0 preprints required), live NCBI PubMed abstract verification (73/73 abstracts, 214/214 snippets VERIFIED), NCBI Taxonomy API verification (0 errors, 0 new warnings), causal-graph/predicate/grounding/synonym ratchets (0 new findings), ROBOT/ELK reasoning and RDF IRI inspection of proposals/metpo_traitmech_v612/ (METPO:1068900-METPO:1068931), append-only history checks, and full just qc. Qualified as pass_with_limitations due to PROPOSED status awaiting human/METPO review, NONMECHANISTIC system-level graphs pending protein-level curation, Europe PMC read timeouts during live verify_snippets.py (mitigated via live NCBI PubMed EFetch), absent local KG-Microbe DeepWalk input for embeddings, and pending Drive sync of local shared-literature imports.

## Scope And Provenance

Complete adversarial review of all 32 EVADES-derived TraitRecords minted in scripts/add_evades_traits.py (6 prokaryotic defense/genomics traits + 26 viral/MGE anti-defense system traits) and their companion proposal proposals/metpo_traitmech_v612/.

Selection: All 32 TraitRecords added on branch records/agy-20261210-evades for issue #2109.
Coverage: full; 32 reviewed / 32 in the declared population.
Source: git_commit at Git base 3b92bef00b3a1557dad76e91a1f178b3b37e5677.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000736 | data/traits/genomics/toxin_antitoxin_system.yaml | maintained | toxin-antitoxin system |
| traitmech:000737 | data/traits/genomics/phd_doc_system.yaml | maintained | Phd-Doc system |
| traitmech:000738 | data/traits/genomics/lsoab_system.yaml | maintained | LsoAB system |
| traitmech:000739 | data/traits/physiology/o_antigen_mediated_phage_resistance.yaml | maintained | O-antigen-mediated phage resistance |
| traitmech:000740 | data/traits/physiology/lon_mediated_antiviral_defense.yaml | maintained | Lon-mediated antiviral defense |
| traitmech:000741 | data/traits/physiology/recbcd_mediated_phage_defense.yaml | maintained | RecBCD-mediated phage defense |
| traitmech:000742 | data/traits/genomics/anti_defense_system.yaml | maintained | anti-defense system |
| traitmech:000743 | data/traits/genomics/phage_dna_modification_anti_defense.yaml | maintained | phage DNA modification anti-defense |
| traitmech:000744 | data/traits/genomics/host_defense_signaling_depletion_or_sequestration_anti_defense.yaml | maintained | host-defense signaling-molecule depletion or sequestration anti-defense |
| traitmech:000745 | data/traits/genomics/host_defense_post_translational_inactivation_anti_defense.yaml | maintained | host-defense post-translational inactivation anti-defense |
| traitmech:000746 | data/traits/genomics/co_injected_dna_shielding_anti_defense.yaml | maintained | co-injected DNA-shielding anti-defense |
| traitmech:000747 | data/traits/genomics/anti_prrc_trna_repair_system.yaml | maintained | anti-PrrC tRNA repair system |
| traitmech:000748 | data/traits/genomics/nad_reconstitution_anti_defense_system.yaml | maintained | NAD+ reconstitution anti-defense system |
| traitmech:000749 | data/traits/genomics/phage_trna_replenishment_anti_defense.yaml | maintained | phage tRNA replenishment anti-defense |
| traitmech:000750 | data/traits/genomics/broad_spectrum_anti_defense_system.yaml | maintained | broad-spectrum anti-defense system |
| traitmech:000751 | data/traits/genomics/anti_crispr_system.yaml | maintained | anti-CRISPR system |
| traitmech:000752 | data/traits/genomics/anti_restriction_modification_system.yaml | maintained | anti-restriction-modification system |
| traitmech:000753 | data/traits/genomics/anti_cbass_system.yaml | maintained | anti-CBASS system |
| traitmech:000754 | data/traits/genomics/anti_thoeris_system.yaml | maintained | anti-Thoeris system |
| traitmech:000755 | data/traits/genomics/anti_toxin_antitoxin_system.yaml | maintained | anti-toxin-antitoxin system |
| traitmech:000756 | data/traits/genomics/anti_brex_system.yaml | maintained | anti-BREX system |
| traitmech:000757 | data/traits/genomics/anti_gabija_system.yaml | maintained | anti-Gabija system |
| traitmech:000758 | data/traits/genomics/anti_retron_system.yaml | maintained | anti-Retron system |
| traitmech:000759 | data/traits/genomics/anti_recbcd_system.yaml | maintained | anti-RecBCD system |
| traitmech:000760 | data/traits/genomics/anti_sos_response_system.yaml | maintained | anti-SOS response system |
| traitmech:000761 | data/traits/genomics/anti_pycsar_system.yaml | maintained | anti-Pycsar system |
| traitmech:000762 | data/traits/genomics/anti_dsr_system.yaml | maintained | anti-DSR system |
| traitmech:000763 | data/traits/genomics/anti_lon_counter_defense_system.yaml | maintained | anti-Lon counter-defense system |
| traitmech:000764 | data/traits/genomics/anti_rexab_system.yaml | maintained | anti-RexAB system |
| traitmech:000765 | data/traits/genomics/anti_dgtpase_system.yaml | maintained | anti-dGTPase system |
| traitmech:000766 | data/traits/genomics/anti_spbk_system.yaml | maintained | anti-SpbK system |
| traitmech:000767 | data/traits/genomics/anti_old_exonuclease_system.yaml | maintained | anti-OLD exonuclease system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| Full TraitMech composite QC pipeline | passed | True | traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767 | All 22 QC gates passed across 1,162 records (0 strict errors, 647/647 proposals passing, 0 new graph/snippet/predicate/synonym findings, all derived reports and pages current). |
| History schema, links, and PR provenance gate | passed | True | traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767 | 1,331 history records validated (0 invalid); audit-history-records detected 32 changed trait records and 1 new history record. |
| METPO proposal v612 template verification, coverage, ROBOT/ELK reasoning, and RDF IRI inspection | passed | True | traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767 | 0 template failures, 767/767 corpus traitmech IDs lifted, ELK exited 0 with 0 UNSAT (+4 inferred lines), and rdflib confirmed all 32 classes expand under https://w3id.org/metpo/1068900..1068931. |
| Canonical example NCBITaxon resolution against NCBI API | passed | True | traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767 | 830/830 canonical examples resolved against NCBITaxon with 0 errors and 0 new TAXON_LABEL_DRIFT warnings on EVADES records. |
| Live batched NCBI PubMed abstract verification of all 214 snippets using verify_snippets.classify() | passed | True | traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767 | 73/73 unique cited DOIs/PMIDs fetched live from NCBI PubMed EFetch; 214/214 snippets classified VERIFIED (0 LIKELY_PARAPHRASE, 0 NOT_IN_ABSTRACT, 0 UNRESOLVED). |
| Europe PMC REST verify_snippets.py probe | unavailable | False | traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767 | Europe PMC REST search endpoint timed out (read timeout on DOI:10.1002/pro.70888 and DOI:10.1002/j.1460-2075.1987.tb02532.x) during the session; mitigated by live batched NCBI PubMed EFetch verification of all 73 abstracts and 214/214 snippets. |
| Writer, README, QC dashboard, and priority dashboard tests | passed | True | traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767 | 49/49 tests passed. |
| Ontology id&lt;-&gt;label correspondence gate | passed | True | traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767 | OK_CANONICAL: 361, OK_SYNONYM: 2, OK_EXCEPTION: 1, SKIPPED_NO_ADAPTER: 123; all id&lt;-&gt;label pairs correspond. |

## Scientific And Domain Assessments

### Novelty, METPO-first check, and ID reservation hygiene across all 32 records

identity: supported. Targets: traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767.

Ignored-and-hidden checks across metpo.owl, 1,130 existing records, proposals/, and 25 open PRs confirmed none of the 32 traits existed as an active METPO class or TraitRecord; obsolete METPO terms were not reactivated; IDs traitmech:000736-000767 and METPO:1068900-1068931 have zero conflicts.

### Category, parent hierarchy, and scope of the 6 prokaryotic defense/genomics traits

scope: supported. Targets: traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741.

Toxin-antitoxin umbrella (traitmech:000736) sits cleanly under quality (METPO:1000188) as parent of Phd-Doc (000737) and LsoAB (000738); O-antigen-mediated phage resistance (000739), Lon-mediated antiviral defense (000740), and RecBCD-mediated phage defense (000741) sit cleanly under physiology/phenotype (METPO:1000059) without conflating housekeeping presence with antiviral defense phenotype.

### Umbrella, non-disjoint strategy vs target-family axes, and deferrals for 26 viral/MGE anti-defense traits

scope: supported. Targets: traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767.

Anti-defense system (traitmech:000742) mirrors phage defense system under quality (METPO:1000188) and parents 8 mechanistic-strategy classes (000743-000750) and 17 multi-source target-family classes (000751-000767); individual EVADES proteins/ORFs are rejected and single-study/preprint/paywalled/unknown-MoA entries are explicitly deferred in reports/evades_2026_reconciliation.md.

### Peer-reviewed multi-source citation bar and verbatim abstract quote verification

evidence: supported. Targets: traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767.

Every one of the 32 PROPOSED records cites &gt;=2 independent peer-reviewed journal articles (zero preprints relied on), quotes its definition_source in record-level evidence[], and achieved 214/214 VERIFIED exact abstract matches against live NCBI PubMed EFetch.

### NONMECHANISTIC causal graphs, NCBITaxon canonical examples, guarded writer, and history provenance

provenance: supported. Targets: traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767.

All 32 NONMECHANISTIC system-level graphs pass structural, connectivity, predicate-domain, protein-taxon, and unapplied-grounding audits with 0 new findings; all canonical_examples resolve via NCBI Taxonomy API with 0 errors and 0 new warnings; guarded writer, per-record curation_history, append-only history/, and download.yaml license disclosures all pass.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| ev-evades-paper | DOI:10.1002/pro.70888; PMC13836300 full-text XML (SHA-256 0c2655aa9f63e4ed7dfd844fa60768a8a8c389612b95a0273fdbc42042d1091d) and EVADES downloads/metadata.tsv (268 rows, SHA-256 ec5dbc72ef88663b51f290c959f0632261d10ba0c241f4dc2447c0b4689f48d8) | supports | EVADES Protein Science 2027 OA article (CC-BY-4.0) and web portal downloads reconciling 268 entries (266 non-redundant) across 247 systems and 45 raw defense tokens (43 distinct families). |
| ev-pubmed-snippets | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi; 73 PMIDs mapped from all 73 cited references across traitmech:000736..000767 | supports | Live NCBI PubMed EFetch verification of all 73 cited peer-reviewed articles confirmed 214/214 record-level and causal-edge snippets as exact contiguous abstract substrings (VERIFIED). |
| ev-just-qc | just qc; commit 3b92bef00b3a1557dad76e91a1f178b3b37e5677 | supports | Full composite QC suite passed with 0 strict validation errors, 0 new ratchet findings, 0 unapplied groundings, and all derived reports/pages/dashboards current. |
| ev-proposal-v612 | proposals/metpo_traitmech_v612/metpo_proposal_classes_robot.tsv; rows 1..34 (METPO:1068900..METPO:1068931) | supports | ROBOT template compiled 32 OWL classes under https://w3id.org/metpo/, merged cleanly with data/raw/metpo.owl, and reasoned via ELK with 0 unsatisfiable classes; cross-cohort coverage 767/767. |
| ev-ncbi-taxa | scripts/audit_canonical_examples.py; --ncbi-api full corpus run | supports | All canonical_examples NCBITaxon CURIEs resolved against NCBI Taxonomy with 0 errors and 0 new TAXON_LABEL_DRIFT warnings on any EVADES-added trait. |
| ev-history | history/infrastructure/add_evades_traits/2026-12-10T091320Z-antigravity-7a3302.yaml; events[0] | supports | Append-only repository history record validated against src/traitmech/schema/history.yaml and audit_history_records.py --base origin/main. |
| ev-novelty-search | data/raw/metpo.owl; data/traits/; proposals/; reports/evades_2026_reconciliation.md; Full local corpus (1,130 pre-existing records), 25 open/draft PRs, local worktrees including ignored/hidden files | supports | Bounded ignored-and-hidden novelty and reservation checks confirmed zero active METPO or TraitMech duplicates and zero competing reservations for traitmech:000736-000767 or METPO:1068900-1068999. |

## Limits And Additional Notes

- All 32 new records remain mapping_status: PROPOSED with placeholder METPO:1068900-1068931 awaiting human scientific review and upstream berkeleybop/metpo release.
- All 32 causal graphs are scoped NONMECHANISTIC at the system/process level; taxon-paired UniProt protein_examples and protein-resolved MECHANISTIC graphs remain future curation work.
- Europe PMC REST search returned read timeouts during the final verify_snippets.py invocation; all 73 cited abstracts and 214/214 snippets were live-verified via NCBI PubMed EFetch using verify_snippets.classify().
- just build-embeddings was not run because the local 5.7 GB KG-Microbe DeepWalk file is absent in this workspace.
- Shared-literature catalog registration of PMC13836300 XML and EVADES metadata.tsv/sequences.fasta completed durably locally (exit 2) while Google Drive sync remains pending; raw EVADES downloads were not committed to git due to unconfirmed bulk redistribution and AlphaFold 3 model terms.
- Reconciliation report: reports/evades_2026_reconciliation.md.
- Independent Copilot and Claude PR reviews will be requested after pushing branch records/agy-20261210-evades.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T094953Z-evades-traits
kind: batch
repository: CultureBotAI/TraitMech
title: Adversarial batch review of 32 EVADES-reconciled microbiology TraitRecords
  (traitmech:000736-traitmech:000767)
started_at: '2026-12-10T09:24:53Z'
finished_at: '2026-12-10T09:49:53Z'
reviewer:
  identity: antigravity
  kind: agent
  model: gemini-4-neon
  independence: self_review
  independence_basis: Repository-local adversarial self-review executed by the authoring
    agent against checkpoint commit 3b92bef00b3a1557dad76e91a1f178b3b37e5677 before
    PR publication; separate from independent Copilot/Claude/human PR review.
skill: .claude/skills/add-trait/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: 'Batch scientific and technical review of all 32 new microbiology TraitRecords
  (traitmech:000736-traitmech:000767; 29 GENOMICS, 3 PHYSIOLOGY) derived from EVADES
  (DOI:10.1002/pro.70888, issue #2109) at commit 3b92bef00b3a1557dad76e91a1f178b3b37e5677.
  All 32 records pass closed-mode LinkML validation, citation bar (>=2 independent
  peer-reviewed publications per record, 0 preprints required), live NCBI PubMed abstract
  verification (73/73 abstracts, 214/214 snippets VERIFIED), NCBI Taxonomy API verification
  (0 errors, 0 new warnings), causal-graph/predicate/grounding/synonym ratchets (0
  new findings), ROBOT/ELK reasoning and RDF IRI inspection of proposals/metpo_traitmech_v612/
  (METPO:1068900-METPO:1068931), append-only history checks, and full just qc. Qualified
  as pass_with_limitations due to PROPOSED status awaiting human/METPO review, NONMECHANISTIC
  system-level graphs pending protein-level curation, Europe PMC read timeouts during
  live verify_snippets.py (mitigated via live NCBI PubMed EFetch), absent local KG-Microbe
  DeepWalk input for embeddings, and pending Drive sync of local shared-literature
  imports.'
source:
  git_revision: 3b92bef00b3a1557dad76e91a1f178b3b37e5677
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/review-yaml-category/SKILL.md
    sha256: bb113dff90c4ea42bd0abaafa3df8054009122e094c0d66b5b1d15421f4e50de
    role: context
  - path: data/traits/genomics/anti_brex_system.yaml
    sha256: 782e4518167af9d4735e3e7b6af41ff778274a9566505d97a2266cd5bc23bbba
    role: target
  - path: data/traits/genomics/anti_cbass_system.yaml
    sha256: b7a8f9ce77c285b1e6ae5e290ea54c60e86765f56c1115f863f5e7a2b7421a0f
    role: target
  - path: data/traits/genomics/anti_crispr_system.yaml
    sha256: ff764ce1b0f3e05800f6e5d4b221f0724f59d71b990b10ec4ac67123593d2894
    role: target
  - path: data/traits/genomics/anti_defense_system.yaml
    sha256: fb4a5c1110724f16759874ff983af1dd5dde3a17008d48a032a4ac540acfd1c7
    role: target
  - path: data/traits/genomics/anti_dgtpase_system.yaml
    sha256: e7590e489ab53039044ca5bca847e2b97efab8c1bfe8f0bb5394c3242792b5fa
    role: target
  - path: data/traits/genomics/anti_dsr_system.yaml
    sha256: 18733ba7b3f42899c316266c224e6fa9f9d52e604f94cf8116acb81e8c05375b
    role: target
  - path: data/traits/genomics/anti_gabija_system.yaml
    sha256: ad5786eca50619b00a3ff8743cd622d0393433976d7e5e9101f5c5581e7329a5
    role: target
  - path: data/traits/genomics/anti_lon_counter_defense_system.yaml
    sha256: 273b1cee3ed277c0ffc85acab3dfbd61c1030f28804b309bfba26377ea3fadfe
    role: target
  - path: data/traits/genomics/anti_old_exonuclease_system.yaml
    sha256: aaa1fee7715660bf423da504b8ca23fbe894297991723ca574eba875524b6843
    role: target
  - path: data/traits/genomics/anti_prrc_trna_repair_system.yaml
    sha256: 1582ca96a84eef0340df0c8ca68326b5046d1a5361241b9d9049d1f047405da3
    role: target
  - path: data/traits/genomics/anti_pycsar_system.yaml
    sha256: e45f7188f770a6ff3fd6375355be98092809bc66f3914181326661c12ebe6493
    role: target
  - path: data/traits/genomics/anti_recbcd_system.yaml
    sha256: d8ad04401d4f9432d34ba732ff6b095257daf9526b966903d07a82a3af3f7bd6
    role: target
  - path: data/traits/genomics/anti_restriction_modification_system.yaml
    sha256: 23fc50738aea444e2627078e1148556aa4ade8aec10c0a94a0035becaaefbad3
    role: target
  - path: data/traits/genomics/anti_retron_system.yaml
    sha256: 8341c51316f049dc8e48249524b884fc56d54a604e8db4214291a12eab010c86
    role: target
  - path: data/traits/genomics/anti_rexab_system.yaml
    sha256: 12d1365112d5257ff2e3ba07d4be43e97c75ba2c563e17bd71dc4eb218344211
    role: target
  - path: data/traits/genomics/anti_sos_response_system.yaml
    sha256: e2aa536c6e73d4ec49a5d662c16d9f198c3f48cbe74d0c081254cdfde5d9fc1c
    role: target
  - path: data/traits/genomics/anti_spbk_system.yaml
    sha256: f2949cfa3f035969841caa533d054410de79bf4a43b59491dfcad356f87c126c
    role: target
  - path: data/traits/genomics/anti_thoeris_system.yaml
    sha256: 6c974a82c260632bb85b6e328bbd5d1289b09efe16cd97aaf27fecbbe364493e
    role: target
  - path: data/traits/genomics/anti_toxin_antitoxin_system.yaml
    sha256: a05a59e048583343bb0aeae9e0e1acd15546609ea997044a9970c483a1b85cc4
    role: target
  - path: data/traits/genomics/broad_spectrum_anti_defense_system.yaml
    sha256: 36994290a21471662e42fdd2249ac769fce54cb40b0753ff3183be8f89a79ae7
    role: target
  - path: data/traits/genomics/co_injected_dna_shielding_anti_defense.yaml
    sha256: 6bb2aa5a3043f4fd743f9af23064a6e7193ad4a4ea6556983d9110ff9dff5a42
    role: target
  - path: data/traits/genomics/host_defense_post_translational_inactivation_anti_defense.yaml
    sha256: c88f0bdd3365b67b86c646c8fe3acf26342b177c74cfaf840f087408dde58d03
    role: target
  - path: data/traits/genomics/host_defense_signaling_depletion_or_sequestration_anti_defense.yaml
    sha256: 6f2204c9f044a20f17d93f046327b183dd5e49fb566d2c073c8677730fa54028
    role: target
  - path: data/traits/genomics/lsoab_system.yaml
    sha256: 1361f2710a0aff6ee73d596206554c52c70294944f58a349ef9c71805576f53a
    role: target
  - path: data/traits/genomics/nad_reconstitution_anti_defense_system.yaml
    sha256: e5218992b967210a60908c51901cfa2ad18538d4df19f7b36c30a105dac65351
    role: target
  - path: data/traits/genomics/phage_dna_modification_anti_defense.yaml
    sha256: 760127992bfcf44db8dcd80f6df5c5dc03f16ad82dd2bf53aeba53caf0bc8d72
    role: target
  - path: data/traits/genomics/phage_trna_replenishment_anti_defense.yaml
    sha256: cc4fab4404b1a1454b3432a93f1b953b6d0627ab2b520fda2c7db8b60801d36d
    role: target
  - path: data/traits/genomics/phd_doc_system.yaml
    sha256: 82c23503f8ead6499042621126b89ddf589b5bf5338955b4fed9a38fc4afd6df
    role: target
  - path: data/traits/genomics/toxin_antitoxin_system.yaml
    sha256: 08e69f8d89b50c93ed763c79b372b91f6bdec2a41da1af41a3f768fc0417b650
    role: target
  - path: data/traits/physiology/lon_mediated_antiviral_defense.yaml
    sha256: 97c6129c136a87837639a77017a2c5971d53e7f4fe163f193b5c9c9a4df91099
    role: target
  - path: data/traits/physiology/o_antigen_mediated_phage_resistance.yaml
    sha256: 8660df147303036763c5be51cfd2f5143920590f8430f9e3a54a455a9b6fc5ce
    role: target
  - path: data/traits/physiology/recbcd_mediated_phage_defense.yaml
    sha256: fdb53794b40318a92c4707ca386488f286ae5d4c9930bd94c610422bcdde0370
    role: target
  - path: download.yaml
    sha256: 35188508ac070e0261b515d329cae32358e11d7c25f77ffa7d876391ad9c42bc
    role: context
  - path: proposals/metpo_traitmech_v612/metpo_proposal_classes_robot.tsv
    sha256: 6c5509cdcdf15e5daee3a9fa2e1fc4f61cac95a16c9d6f288dddc6dfffd85285
    role: context
  - path: proposals/metpo_traitmech_v612/proposal.md
    sha256: ed305c07062cc2e276d174a6708148656f3142ea47a67ae8cc61a9a92eae3328
    role: context
  - path: reports/evades_2026_reconciliation.md
    sha256: 83cf6d3b3a533987c8b94a48044c4a24a56e50bdaae5bf1079df1cb0074524cd
    role: context
  - path: scripts/add_evades_traits.py
    sha256: d254b8062cdc54432c33bf01eb917465915ee5f2564a71b4c8767fff885305cc
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: Complete adversarial review of all 32 EVADES-derived TraitRecords minted
    in scripts/add_evades_traits.py (6 prokaryotic defense/genomics traits + 26 viral/MGE
    anti-defense system traits) and their companion proposal proposals/metpo_traitmech_v612/.
  selection: 'All 32 TraitRecords added on branch records/agy-20261210-evades for
    issue #2109.'
  coverage: full
  population_size: 32
  reviewed_target_ids:
  - traitmech:000736
  - traitmech:000737
  - traitmech:000738
  - traitmech:000739
  - traitmech:000740
  - traitmech:000741
  - traitmech:000742
  - traitmech:000743
  - traitmech:000744
  - traitmech:000745
  - traitmech:000746
  - traitmech:000747
  - traitmech:000748
  - traitmech:000749
  - traitmech:000750
  - traitmech:000751
  - traitmech:000752
  - traitmech:000753
  - traitmech:000754
  - traitmech:000755
  - traitmech:000756
  - traitmech:000757
  - traitmech:000758
  - traitmech:000759
  - traitmech:000760
  - traitmech:000761
  - traitmech:000762
  - traitmech:000763
  - traitmech:000764
  - traitmech:000765
  - traitmech:000766
  - traitmech:000767
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Listed in DO_NOT_WORK.md; preserved untouched.
  - target: EVADES downloads/metadata.tsv (268 individual ADP/ORF rows)
    reason: Individual proteins, ORFs, domains, and raw database rows are excluded
      as TraitRecords per add-trait/SKILL.md.
  - target: Single-study, preprint-only, paywalled-only, and unknown-MoA EVADES families
      (TerI/anti-TerI, anti-Gasdermin, anti-Zorya, anti-Hachiman, anti-Dnd, anti-Avs,
      anti-Druantia, DRT, Septu, AbiH, AbiU, NLR/bNACHT, Tmn, hhe, Sir2+HerA, Ugi,
      Gnarl1-3)
    reason: Explicitly deferred in reports/evades_2026_reconciliation.md pending >=2
      independent peer-reviewed sources with verified mechanisms.
targets:
- target_id: traitmech:000736
  path: data/traits/genomics/toxin_antitoxin_system.yaml
  label: toxin-antitoxin system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/toxin_antitoxin_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000737
  path: data/traits/genomics/phd_doc_system.yaml
  label: Phd-Doc system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/phd_doc_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000738
  path: data/traits/genomics/lsoab_system.yaml
  label: LsoAB system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/lsoab_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000739
  path: data/traits/physiology/o_antigen_mediated_phage_resistance.yaml
  label: O-antigen-mediated phage resistance
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/o_antigen_mediated_phage_resistance.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000740
  path: data/traits/physiology/lon_mediated_antiviral_defense.yaml
  label: Lon-mediated antiviral defense
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/lon_mediated_antiviral_defense.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000741
  path: data/traits/physiology/recbcd_mediated_phage_defense.yaml
  label: RecBCD-mediated phage defense
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/recbcd_mediated_phage_defense.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000742
  path: data/traits/genomics/anti_defense_system.yaml
  label: anti-defense system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_defense_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000743
  path: data/traits/genomics/phage_dna_modification_anti_defense.yaml
  label: phage DNA modification anti-defense
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/phage_dna_modification_anti_defense.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000744
  path: data/traits/genomics/host_defense_signaling_depletion_or_sequestration_anti_defense.yaml
  label: host-defense signaling-molecule depletion or sequestration anti-defense
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/host_defense_signaling_depletion_or_sequestration_anti_defense.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000745
  path: data/traits/genomics/host_defense_post_translational_inactivation_anti_defense.yaml
  label: host-defense post-translational inactivation anti-defense
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/host_defense_post_translational_inactivation_anti_defense.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000746
  path: data/traits/genomics/co_injected_dna_shielding_anti_defense.yaml
  label: co-injected DNA-shielding anti-defense
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/co_injected_dna_shielding_anti_defense.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000747
  path: data/traits/genomics/anti_prrc_trna_repair_system.yaml
  label: anti-PrrC tRNA repair system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_prrc_trna_repair_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000748
  path: data/traits/genomics/nad_reconstitution_anti_defense_system.yaml
  label: NAD+ reconstitution anti-defense system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/nad_reconstitution_anti_defense_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000749
  path: data/traits/genomics/phage_trna_replenishment_anti_defense.yaml
  label: phage tRNA replenishment anti-defense
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/phage_trna_replenishment_anti_defense.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000750
  path: data/traits/genomics/broad_spectrum_anti_defense_system.yaml
  label: broad-spectrum anti-defense system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/broad_spectrum_anti_defense_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000751
  path: data/traits/genomics/anti_crispr_system.yaml
  label: anti-CRISPR system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_crispr_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000752
  path: data/traits/genomics/anti_restriction_modification_system.yaml
  label: anti-restriction-modification system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_restriction_modification_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000753
  path: data/traits/genomics/anti_cbass_system.yaml
  label: anti-CBASS system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_cbass_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000754
  path: data/traits/genomics/anti_thoeris_system.yaml
  label: anti-Thoeris system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_thoeris_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000755
  path: data/traits/genomics/anti_toxin_antitoxin_system.yaml
  label: anti-toxin-antitoxin system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_toxin_antitoxin_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000756
  path: data/traits/genomics/anti_brex_system.yaml
  label: anti-BREX system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_brex_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000757
  path: data/traits/genomics/anti_gabija_system.yaml
  label: anti-Gabija system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_gabija_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000758
  path: data/traits/genomics/anti_retron_system.yaml
  label: anti-Retron system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_retron_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000759
  path: data/traits/genomics/anti_recbcd_system.yaml
  label: anti-RecBCD system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_recbcd_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000760
  path: data/traits/genomics/anti_sos_response_system.yaml
  label: anti-SOS response system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_sos_response_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000761
  path: data/traits/genomics/anti_pycsar_system.yaml
  label: anti-Pycsar system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_pycsar_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000762
  path: data/traits/genomics/anti_dsr_system.yaml
  label: anti-DSR system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_dsr_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000763
  path: data/traits/genomics/anti_lon_counter_defense_system.yaml
  label: anti-Lon counter-defense system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_lon_counter_defense_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000764
  path: data/traits/genomics/anti_rexab_system.yaml
  label: anti-RexAB system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_rexab_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000765
  path: data/traits/genomics/anti_dgtpase_system.yaml
  label: anti-dGTPase system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_dgtpase_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000766
  path: data/traits/genomics/anti_spbk_system.yaml
  label: anti-SpbK system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_spbk_system.yaml
    role: maintained TraitRecord YAML
- target_id: traitmech:000767
  path: data/traits/genomics/anti_old_exonuclease_system.yaml
  label: anti-OLD exonuclease system
  record_class: TraitRecord
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: scripts/add_evades_traits.py
    role: generator
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/anti_old_exonuclease_system.yaml
    role: maintained TraitRecord YAML
checks:
- check_id: just-qc
  name: Full TraitMech composite QC pipeline
  command: just qc
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  target_ids:
  - traitmech:000736
  - traitmech:000737
  - traitmech:000738
  - traitmech:000739
  - traitmech:000740
  - traitmech:000741
  - traitmech:000742
  - traitmech:000743
  - traitmech:000744
  - traitmech:000745
  - traitmech:000746
  - traitmech:000747
  - traitmech:000748
  - traitmech:000749
  - traitmech:000750
  - traitmech:000751
  - traitmech:000752
  - traitmech:000753
  - traitmech:000754
  - traitmech:000755
  - traitmech:000756
  - traitmech:000757
  - traitmech:000758
  - traitmech:000759
  - traitmech:000760
  - traitmech:000761
  - traitmech:000762
  - traitmech:000763
  - traitmech:000764
  - traitmech:000765
  - traitmech:000766
  - traitmech:000767
  evidence_ids:
  - ev-just-qc
  summary: All 22 QC gates passed across 1,162 records (0 strict errors, 647/647 proposals
    passing, 0 new graph/snippet/predicate/synonym findings, all derived reports and
    pages current).
- check_id: history-gates
  name: History schema, links, and PR provenance gate
  command: just validate-history && just audit-history-records --base origin/main
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  target_ids:
  - traitmech:000736
  - traitmech:000737
  - traitmech:000738
  - traitmech:000739
  - traitmech:000740
  - traitmech:000741
  - traitmech:000742
  - traitmech:000743
  - traitmech:000744
  - traitmech:000745
  - traitmech:000746
  - traitmech:000747
  - traitmech:000748
  - traitmech:000749
  - traitmech:000750
  - traitmech:000751
  - traitmech:000752
  - traitmech:000753
  - traitmech:000754
  - traitmech:000755
  - traitmech:000756
  - traitmech:000757
  - traitmech:000758
  - traitmech:000759
  - traitmech:000760
  - traitmech:000761
  - traitmech:000762
  - traitmech:000763
  - traitmech:000764
  - traitmech:000765
  - traitmech:000766
  - traitmech:000767
  evidence_ids:
  - ev-history
  summary: 1,331 history records validated (0 invalid); audit-history-records detected
    32 changed trait records and 1 new history record.
- check_id: proposal-robot-elk
  name: METPO proposal v612 template verification, coverage, ROBOT/ELK reasoning,
    and RDF IRI inspection
  command: uv run python scripts/verify_metpo_proposal.py proposals/metpo_traitmech_v612
    --skip-scope-c && uv run python scripts/verify_metpo_proposal.py --coverage &&
    uv run python scripts/robot_validate_proposal.py proposals/metpo_traitmech_v612
    --out .temp/evades/v612_robot_out
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  target_ids:
  - traitmech:000736
  - traitmech:000737
  - traitmech:000738
  - traitmech:000739
  - traitmech:000740
  - traitmech:000741
  - traitmech:000742
  - traitmech:000743
  - traitmech:000744
  - traitmech:000745
  - traitmech:000746
  - traitmech:000747
  - traitmech:000748
  - traitmech:000749
  - traitmech:000750
  - traitmech:000751
  - traitmech:000752
  - traitmech:000753
  - traitmech:000754
  - traitmech:000755
  - traitmech:000756
  - traitmech:000757
  - traitmech:000758
  - traitmech:000759
  - traitmech:000760
  - traitmech:000761
  - traitmech:000762
  - traitmech:000763
  - traitmech:000764
  - traitmech:000765
  - traitmech:000766
  - traitmech:000767
  evidence_ids:
  - ev-proposal-v612
  summary: 0 template failures, 767/767 corpus traitmech IDs lifted, ELK exited 0
    with 0 UNSAT (+4 inferred lines), and rdflib confirmed all 32 classes expand under
    https://w3id.org/metpo/1068900..1068931.
- check_id: canonical-examples-ncbi
  name: Canonical example NCBITaxon resolution against NCBI API
  command: uv run python scripts/audit_canonical_examples.py --ncbi-api
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  target_ids:
  - traitmech:000736
  - traitmech:000737
  - traitmech:000738
  - traitmech:000739
  - traitmech:000740
  - traitmech:000741
  - traitmech:000742
  - traitmech:000743
  - traitmech:000744
  - traitmech:000745
  - traitmech:000746
  - traitmech:000747
  - traitmech:000748
  - traitmech:000749
  - traitmech:000750
  - traitmech:000751
  - traitmech:000752
  - traitmech:000753
  - traitmech:000754
  - traitmech:000755
  - traitmech:000756
  - traitmech:000757
  - traitmech:000758
  - traitmech:000759
  - traitmech:000760
  - traitmech:000761
  - traitmech:000762
  - traitmech:000763
  - traitmech:000764
  - traitmech:000765
  - traitmech:000766
  - traitmech:000767
  evidence_ids:
  - ev-ncbi-taxa
  summary: 830/830 canonical examples resolved against NCBITaxon with 0 errors and
    0 new TAXON_LABEL_DRIFT warnings on EVADES records.
- check_id: live-pubmed-snippets
  name: Live batched NCBI PubMed abstract verification of all 214 snippets using verify_snippets.classify()
  command: uv run python -c "<batched NCBI EFetch + verify_snippets.classify across
    32 EVADES records>"
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  target_ids:
  - traitmech:000736
  - traitmech:000737
  - traitmech:000738
  - traitmech:000739
  - traitmech:000740
  - traitmech:000741
  - traitmech:000742
  - traitmech:000743
  - traitmech:000744
  - traitmech:000745
  - traitmech:000746
  - traitmech:000747
  - traitmech:000748
  - traitmech:000749
  - traitmech:000750
  - traitmech:000751
  - traitmech:000752
  - traitmech:000753
  - traitmech:000754
  - traitmech:000755
  - traitmech:000756
  - traitmech:000757
  - traitmech:000758
  - traitmech:000759
  - traitmech:000760
  - traitmech:000761
  - traitmech:000762
  - traitmech:000763
  - traitmech:000764
  - traitmech:000765
  - traitmech:000766
  - traitmech:000767
  evidence_ids:
  - ev-pubmed-snippets
  - ev-evades-paper
  summary: 73/73 unique cited DOIs/PMIDs fetched live from NCBI PubMed EFetch; 214/214
    snippets classified VERIFIED (0 LIKELY_PARAPHRASE, 0 NOT_IN_ABSTRACT, 0 UNRESOLVED).
- check_id: epmc-verify-snippets
  name: Europe PMC REST verify_snippets.py probe
  command: uv run python scripts/verify_snippets.py --delay 0.5 --fail-on paraphrase
    --record <32 EVADES records>
  status: unavailable
  required: false
  target_ids:
  - traitmech:000736
  - traitmech:000737
  - traitmech:000738
  - traitmech:000739
  - traitmech:000740
  - traitmech:000741
  - traitmech:000742
  - traitmech:000743
  - traitmech:000744
  - traitmech:000745
  - traitmech:000746
  - traitmech:000747
  - traitmech:000748
  - traitmech:000749
  - traitmech:000750
  - traitmech:000751
  - traitmech:000752
  - traitmech:000753
  - traitmech:000754
  - traitmech:000755
  - traitmech:000756
  - traitmech:000757
  - traitmech:000758
  - traitmech:000759
  - traitmech:000760
  - traitmech:000761
  - traitmech:000762
  - traitmech:000763
  - traitmech:000764
  - traitmech:000765
  - traitmech:000766
  - traitmech:000767
  evidence_ids:
  - ev-pubmed-snippets
  summary: Europe PMC REST search endpoint timed out (read timeout on DOI:10.1002/pro.70888
    and DOI:10.1002/j.1460-2075.1987.tb02532.x) during the session; mitigated by live
    batched NCBI PubMed EFetch verification of all 73 abstracts and 214/214 snippets.
- check_id: pytest-targeted
  name: Writer, README, QC dashboard, and priority dashboard tests
  command: uv run pytest tests/test_readme_artifacts.py tests/test_qc_dashboard_artifacts.py
    tests/test_trait_priority.py tests/test_add_evades_traits.py -v
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  target_ids:
  - traitmech:000736
  - traitmech:000737
  - traitmech:000738
  - traitmech:000739
  - traitmech:000740
  - traitmech:000741
  - traitmech:000742
  - traitmech:000743
  - traitmech:000744
  - traitmech:000745
  - traitmech:000746
  - traitmech:000747
  - traitmech:000748
  - traitmech:000749
  - traitmech:000750
  - traitmech:000751
  - traitmech:000752
  - traitmech:000753
  - traitmech:000754
  - traitmech:000755
  - traitmech:000756
  - traitmech:000757
  - traitmech:000758
  - traitmech:000759
  - traitmech:000760
  - traitmech:000761
  - traitmech:000762
  - traitmech:000763
  - traitmech:000764
  - traitmech:000765
  - traitmech:000766
  - traitmech:000767
  evidence_ids:
  - ev-just-qc
  summary: 49/49 tests passed.
- check_id: validate-products
  name: Ontology id<->label correspondence gate
  command: just validate-products
  status: passed
  required: true
  exit_code: 0
  expected_exit_code: 0
  target_ids:
  - traitmech:000736
  - traitmech:000737
  - traitmech:000738
  - traitmech:000739
  - traitmech:000740
  - traitmech:000741
  - traitmech:000742
  - traitmech:000743
  - traitmech:000744
  - traitmech:000745
  - traitmech:000746
  - traitmech:000747
  - traitmech:000748
  - traitmech:000749
  - traitmech:000750
  - traitmech:000751
  - traitmech:000752
  - traitmech:000753
  - traitmech:000754
  - traitmech:000755
  - traitmech:000756
  - traitmech:000757
  - traitmech:000758
  - traitmech:000759
  - traitmech:000760
  - traitmech:000761
  - traitmech:000762
  - traitmech:000763
  - traitmech:000764
  - traitmech:000765
  - traitmech:000766
  - traitmech:000767
  evidence_ids:
  - ev-just-qc
  summary: 'OK_CANONICAL: 361, OK_SYNONYM: 2, OK_EXCEPTION: 1, SKIPPED_NO_ADAPTER:
    123; all id<->label pairs correspond.'
evidence:
- evidence_id: ev-evades-paper
  kind: primary_source
  reference: DOI:10.1002/pro.70888
  locator: PMC13836300 full-text XML (SHA-256 0c2655aa9f63e4ed7dfd844fa60768a8a8c389612b95a0273fdbc42042d1091d)
    and EVADES downloads/metadata.tsv (268 rows, SHA-256 ec5dbc72ef88663b51f290c959f0632261d10ba0c241f4dc2447c0b4689f48d8)
  accessed_at: '2026-12-10T09:49:53Z'
  support: supports
  summary: EVADES Protein Science 2027 OA article (CC-BY-4.0) and web portal downloads
    reconciling 268 entries (266 non-redundant) across 247 systems and 45 raw defense
    tokens (43 distinct families).
  quote: Here, we present the encyclopedia of bacterial virus anti-defense systems
    (EVADES), a comprehensive and publicly accessible database that systematically
    curates and integrates data for 266 non-redundant ADPs targeting 45 families of
    bacterial defense systems.
- evidence_id: ev-pubmed-snippets
  kind: validation
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  locator: 73 PMIDs mapped from all 73 cited references across traitmech:000736..000767
  accessed_at: '2026-12-10T09:49:53Z'
  support: supports
  summary: Live NCBI PubMed EFetch verification of all 73 cited peer-reviewed articles
    confirmed 214/214 record-level and causal-edge snippets as exact contiguous abstract
    substrings (VERIFIED).
- evidence_id: ev-just-qc
  kind: validation
  reference: just qc
  locator: commit 3b92bef00b3a1557dad76e91a1f178b3b37e5677
  accessed_at: '2026-12-10T09:49:53Z'
  support: supports
  summary: Full composite QC suite passed with 0 strict validation errors, 0 new ratchet
    findings, 0 unapplied groundings, and all derived reports/pages/dashboards current.
- evidence_id: ev-proposal-v612
  kind: validation
  reference: proposals/metpo_traitmech_v612/metpo_proposal_classes_robot.tsv
  locator: rows 1..34 (METPO:1068900..METPO:1068931)
  accessed_at: '2026-12-10T09:49:53Z'
  support: supports
  summary: ROBOT template compiled 32 OWL classes under https://w3id.org/metpo/, merged
    cleanly with data/raw/metpo.owl, and reasoned via ELK with 0 unsatisfiable classes;
    cross-cohort coverage 767/767.
- evidence_id: ev-ncbi-taxa
  kind: validation
  reference: scripts/audit_canonical_examples.py
  locator: --ncbi-api full corpus run
  accessed_at: '2026-12-10T09:49:53Z'
  support: supports
  summary: All canonical_examples NCBITaxon CURIEs resolved against NCBI Taxonomy
    with 0 errors and 0 new TAXON_LABEL_DRIFT warnings on any EVADES-added trait.
- evidence_id: ev-history
  kind: record_content
  reference: history/infrastructure/add_evades_traits/2026-12-10T091320Z-antigravity-7a3302.yaml
  locator: events[0]
  accessed_at: '2026-12-10T09:49:53Z'
  support: supports
  summary: Append-only repository history record validated against src/traitmech/schema/history.yaml
    and audit_history_records.py --base origin/main.
- evidence_id: ev-novelty-search
  kind: record_content
  reference: data/raw/metpo.owl; data/traits/; proposals/; reports/evades_2026_reconciliation.md
  locator: Full local corpus (1,130 pre-existing records), 25 open/draft PRs, local
    worktrees including ignored/hidden files
  accessed_at: '2026-12-10T09:49:53Z'
  support: supports
  summary: Bounded ignored-and-hidden novelty and reservation checks confirmed zero
    active METPO or TraitMech duplicates and zero competing reservations for traitmech:000736-000767
    or METPO:1068900-1068999.
assessments:
- assessment_id: assess-identity-novelty
  area: identity
  topic: Novelty, METPO-first check, and ID reservation hygiene across all 32 records
  outcome: supported
  summary: Ignored-and-hidden checks across metpo.owl, 1,130 existing records, proposals/,
    and 25 open PRs confirmed none of the 32 traits existed as an active METPO class
    or TraitRecord; obsolete METPO terms were not reactivated; IDs traitmech:000736-000767
    and METPO:1068900-1068931 have zero conflicts.
  target_ids:
  - traitmech:000736
  - traitmech:000737
  - traitmech:000738
  - traitmech:000739
  - traitmech:000740
  - traitmech:000741
  - traitmech:000742
  - traitmech:000743
  - traitmech:000744
  - traitmech:000745
  - traitmech:000746
  - traitmech:000747
  - traitmech:000748
  - traitmech:000749
  - traitmech:000750
  - traitmech:000751
  - traitmech:000752
  - traitmech:000753
  - traitmech:000754
  - traitmech:000755
  - traitmech:000756
  - traitmech:000757
  - traitmech:000758
  - traitmech:000759
  - traitmech:000760
  - traitmech:000761
  - traitmech:000762
  - traitmech:000763
  - traitmech:000764
  - traitmech:000765
  - traitmech:000766
  - traitmech:000767
  evidence_ids:
  - ev-novelty-search
  - ev-proposal-v612
- assessment_id: assess-prokaryotic-defense-scope
  area: scope
  topic: Category, parent hierarchy, and scope of the 6 prokaryotic defense/genomics
    traits
  outcome: supported
  summary: Toxin-antitoxin umbrella (traitmech:000736) sits cleanly under quality
    (METPO:1000188) as parent of Phd-Doc (000737) and LsoAB (000738); O-antigen-mediated
    phage resistance (000739), Lon-mediated antiviral defense (000740), and RecBCD-mediated
    phage defense (000741) sit cleanly under physiology/phenotype (METPO:1000059)
    without conflating housekeeping presence with antiviral defense phenotype.
  target_ids:
  - traitmech:000736
  - traitmech:000737
  - traitmech:000738
  - traitmech:000739
  - traitmech:000740
  - traitmech:000741
  evidence_ids:
  - ev-evades-paper
  - ev-proposal-v612
  - ev-pubmed-snippets
- assessment_id: assess-antidefense-scope
  area: scope
  topic: Umbrella, non-disjoint strategy vs target-family axes, and deferrals for
    26 viral/MGE anti-defense traits
  outcome: supported
  summary: Anti-defense system (traitmech:000742) mirrors phage defense system under
    quality (METPO:1000188) and parents 8 mechanistic-strategy classes (000743-000750)
    and 17 multi-source target-family classes (000751-000767); individual EVADES proteins/ORFs
    are rejected and single-study/preprint/paywalled/unknown-MoA entries are explicitly
    deferred in reports/evades_2026_reconciliation.md.
  target_ids:
  - traitmech:000742
  - traitmech:000743
  - traitmech:000744
  - traitmech:000745
  - traitmech:000746
  - traitmech:000747
  - traitmech:000748
  - traitmech:000749
  - traitmech:000750
  - traitmech:000751
  - traitmech:000752
  - traitmech:000753
  - traitmech:000754
  - traitmech:000755
  - traitmech:000756
  - traitmech:000757
  - traitmech:000758
  - traitmech:000759
  - traitmech:000760
  - traitmech:000761
  - traitmech:000762
  - traitmech:000763
  - traitmech:000764
  - traitmech:000765
  - traitmech:000766
  - traitmech:000767
  evidence_ids:
  - ev-evades-paper
  - ev-proposal-v612
  - ev-pubmed-snippets
- assessment_id: assess-evidence-snippets
  area: evidence
  topic: Peer-reviewed multi-source citation bar and verbatim abstract quote verification
  outcome: supported
  summary: Every one of the 32 PROPOSED records cites >=2 independent peer-reviewed
    journal articles (zero preprints relied on), quotes its definition_source in record-level
    evidence[], and achieved 214/214 VERIFIED exact abstract matches against live
    NCBI PubMed EFetch.
  target_ids:
  - traitmech:000736
  - traitmech:000737
  - traitmech:000738
  - traitmech:000739
  - traitmech:000740
  - traitmech:000741
  - traitmech:000742
  - traitmech:000743
  - traitmech:000744
  - traitmech:000745
  - traitmech:000746
  - traitmech:000747
  - traitmech:000748
  - traitmech:000749
  - traitmech:000750
  - traitmech:000751
  - traitmech:000752
  - traitmech:000753
  - traitmech:000754
  - traitmech:000755
  - traitmech:000756
  - traitmech:000757
  - traitmech:000758
  - traitmech:000759
  - traitmech:000760
  - traitmech:000761
  - traitmech:000762
  - traitmech:000763
  - traitmech:000764
  - traitmech:000765
  - traitmech:000766
  - traitmech:000767
  evidence_ids:
  - ev-pubmed-snippets
  - ev-just-qc
- assessment_id: assess-graphs-taxa-provenance
  area: provenance
  topic: NONMECHANISTIC causal graphs, NCBITaxon canonical examples, guarded writer,
    and history provenance
  outcome: supported
  summary: All 32 NONMECHANISTIC system-level graphs pass structural, connectivity,
    predicate-domain, protein-taxon, and unapplied-grounding audits with 0 new findings;
    all canonical_examples resolve via NCBI Taxonomy API with 0 errors and 0 new warnings;
    guarded writer, per-record curation_history, append-only history/, and download.yaml
    license disclosures all pass.
  target_ids:
  - traitmech:000736
  - traitmech:000737
  - traitmech:000738
  - traitmech:000739
  - traitmech:000740
  - traitmech:000741
  - traitmech:000742
  - traitmech:000743
  - traitmech:000744
  - traitmech:000745
  - traitmech:000746
  - traitmech:000747
  - traitmech:000748
  - traitmech:000749
  - traitmech:000750
  - traitmech:000751
  - traitmech:000752
  - traitmech:000753
  - traitmech:000754
  - traitmech:000755
  - traitmech:000756
  - traitmech:000757
  - traitmech:000758
  - traitmech:000759
  - traitmech:000760
  - traitmech:000761
  - traitmech:000762
  - traitmech:000763
  - traitmech:000764
  - traitmech:000765
  - traitmech:000766
  - traitmech:000767
  evidence_ids:
  - ev-just-qc
  - ev-ncbi-taxa
  - ev-history
findings: []
actions: []
limitations:
- 'All 32 new records remain mapping_status: PROPOSED with placeholder METPO:1068900-1068931
  awaiting human scientific review and upstream berkeleybop/metpo release.'
- All 32 causal graphs are scoped NONMECHANISTIC at the system/process level; taxon-paired
  UniProt protein_examples and protein-resolved MECHANISTIC graphs remain future curation
  work.
- Europe PMC REST search returned read timeouts during the final verify_snippets.py
  invocation; all 73 cited abstracts and 214/214 snippets were live-verified via NCBI
  PubMed EFetch using verify_snippets.classify().
- just build-embeddings was not run because the local 5.7 GB KG-Microbe DeepWalk file
  is absent in this workspace.
- Shared-literature catalog registration of PMC13836300 XML and EVADES metadata.tsv/sequences.fasta
  completed durably locally (exit 2) while Google Drive sync remains pending; raw
  EVADES downloads were not committed to git due to unconfirmed bulk redistribution
  and AlphaFold 3 model terms.
notes:
- 'Reconciliation report: reports/evades_2026_reconciliation.md.'
- Independent Copilot and Claude PR reviews will be requested after pushing branch
  records/agy-20261210-evades.
links:
- https://github.com/CultureBotAI/TraitMech/issues/2109
- https://doi.org/10.1002/pro.70888
- https://www.ebi.ac.uk/finn-srv/evades/
tags:
- evades
- issue-2109
- add-trait
- anti-defense
- metpo-v612
```
