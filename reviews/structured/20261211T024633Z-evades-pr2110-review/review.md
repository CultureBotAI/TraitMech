# Post-remediation batch review of PR #2110 EVADES traits (traitmech:000736-traitmech:000767)

- Review: 20261211T024633Z-evades-pr2110-review
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-11T00:05:00Z
- Finished UTC: 2026-12-11T02:46:33Z
- Reviewer: antigravity (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Complete post-remediation verification of all 32 EVADES-derived TraitRecords (traitmech:000736-traitmech:000767), guarded writer scripts/add_evades_traits.py, proposals/metpo_traitmech_v612/, download.yaml/scripts/check_sources.py, and reports/evades_2026_reconciliation.md at commit 87723aa4c36aba6183196aff4880fa665b8f5f90. All 12 in-scope issues (#2111-#2122) were fixed and verified: atomic pre-validation before writes (#2111), curated source status and Zenodo DOI:10.5281/zenodo.22096344 vs portal rights (#2112, #2113), anti_thoeris_system canonical taxon corrected to NCBITaxon:2930344 Bacillus phage SBSphiJ7 (#2114), 13 author surnames corrected (#2115), native wild-type canonical examples enforced (#2116), EXACT_SYNONYM and v612 IAO:0000119 restricted to source-attested items (#2117, #2119), all 216 snippets verified verbatim against PubMed/PMC with zero fragments/generic is_a taglines (#2118), published errata PMC343648 and PMC12483331 documented (#2120), 18 edge grammar defects fixed (#2121), and anti-RexAB admission scope reconciled (#2122). One follow-up issue (#2123: reparenting pre-existing TA records under traitmech:000736) is explicitly deferred outside PR #2110.

## Scope And Provenance

Full scientific, provenance, identifier, proposal, and writer verification of all 32 EVADES TraitRecords in PR #2110 after remediation commit 87723aa4c3.

Selection: All 32 EVADES microbiology TraitRecords (traitmech:000736-traitmech:000767) plus companion proposal v612, source catalogue, and writer artifacts.
Coverage: full; 32 reviewed / 32 in the declared population.
Source: git_commit at Git base 87723aa4c36aba6183196aff4880fa665b8f5f90.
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
| Live PubMed/PMC verbatim snippet, author, exact-synonym, and grammar verification | passed | True | traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767 | 216/216 snippets verified verbatim against PubMed abstracts and cached PMC full texts (PMC8594841, PMC13728456); 0 verbatim failures, 0 lowercase fragments, 0 generic is_a taglines, 0 unattested EXACT_SYNONYMs, 0 grammar defects, 0 misattributed authors. |
| Repository QC gate, strict LinkML validation, and derived report freshness | passed | True | traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767 | ruff, pr-sanity, validate-strict (1,162 files, 0 errors), audit-proposals, audit-proposal-coverage, audit-graphs (0 new/blocking, 100.0% attached), audit-graph-protein-taxa (0 gaps), audit-predicate-domains (0 findings), audit-snippets (0 new), audit-exact-synonym-collisions, audit-derived-reports (against HEAD 87723aa4c3), and sources-check all passed. |
| Live NCBI Taxonomy API verification of all corpus canonical examples | passed | True | traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767 | 832/832 canonical examples across 611 records resolved against NCBITaxon (0 errors, 0 new warnings; Bacillus phage SBSphiJ7 verified as species-rank NCBITaxon:2930344). |
| METPO proposal v612 verification, ROBOT template compile, ELK reasoning, and rdflib IRI check | passed | True | traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767 | All 32 proposed classes (METPO:1068900-METPO:1068931) compile cleanly to https://w3id.org/metpo/ IRIs with 12 source-attested oboInOwl:hasExactSynonym annotations and pass ELK reasoning with 0 unsatisfiable classes (delta +4 lines). |
| Append-only history, ID-label products, vendored sync, and unit test suite | passed | True | traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767 | 1,333 history records valid; ID-label correspondence 361 canonical / 2 synonym / 1 exception; 24 governed vendored artifacts match pinned claw SHA; 83 pytest tests passed (0 failed), including atomic conflict tests for #2111 and curated status tests for #2112. |

## Scientific And Domain Assessments

### Scientific accuracy, citation attribution, verbatim evidence, taxonomy, synonyms, and errata across all 32 EVADES records

evidence: supported. Targets: traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767.

All 32 EVADES records carry &gt;=2 independent peer-reviewed publications, verbatim-verified self-contained snippets (216/216), accurate author attributions, native wild-type canonical examples resolved against NCBITaxon, source-attested exact synonyms, and documented erratum checks.

### Closed-schema validation, atomic batch writer, METPO v612 proposal reasoning, and source catalogue hygiene

schema: supported. Targets: traitmech:000736, traitmech:000737, traitmech:000738, traitmech:000739, traitmech:000740, traitmech:000741, traitmech:000742, traitmech:000743, traitmech:000744, traitmech:000745, traitmech:000746, traitmech:000747, traitmech:000748, traitmech:000749, traitmech:000750, traitmech:000751, traitmech:000752, traitmech:000753, traitmech:000754, traitmech:000755, traitmech:000756, traitmech:000757, traitmech:000758, traitmech:000759, traitmech:000760, traitmech:000761, traitmech:000762, traitmech:000763, traitmech:000764, traitmech:000765, traitmech:000766, traitmech:000767.

All 32 records, the atomic writer scripts/add_evades_traits.py, download.yaml/check_sources.py, and ROBOT/ELK-verified proposal v612 pass all repository gates and regression tests with zero collisions or regressions.

## Findings

### finding-ta-parent-reconciliation: Pre-existing TraitMech TA-family records remain parented under phage defense / abortive infection rather than toxin-antitoxin system (traitmech:000736)

minor / deferred / confirmed; issue key: evades-ta-parent-reconciliation-2123.

Pre-existing TraitMech toxin-antitoxin family records (e.g., MazEF, RnlAB, ToxIN, AbiE, DarTG, SanaTA, CapRel, ShosTA) remain under phage defense system (traitmech:000209) or abortive infection system (traitmech:000222) rather than the newly added umbrella toxin-antitoxin system (traitmech:000736).

Disposition: Intentionally deferred outside PR #2110 to keep PR #2110 scoped to EVADES intake and avoid modifying 10+ unrelated pre-existing TraitRecord YAMLs; tracked in issue #2123.

## Recommended Actions And Acceptance Checks

### action-reconcile-existing-ta-parents

In a dedicated follow-up PR for #2123, audit and reparent pre-existing TraitMech TA-family records under traitmech:000736 where appropriate and update their companion proposal rows and rendered pages.

- Each pre-existing TA-family record has a reviewed parent_traits decision documented in history/.
- just qc, just validate-history, and just audit-proposal-coverage pass cleanly.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| ev-pubmed-pmc-literature | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi; 74 distinct peer-reviewed publications (73 DOIs incl. Koga et al. 2011 DOI:10.1534/genetics.110.121798 + PMID:2155228), PubMed XML + PMC8594841, PMC13728456, PMC12483331, PMC343648, PMC3644417, PMC13836300, PMC13785709 | supports | Live Crossref, Europe PMC, PubMed XML, and PMC full-text verification confirmed all 74 cited references, author lists, erratum notices (PMC343648 and PMC12483331), 12 EXACT_SYNONYM attestations, and 216/216 verbatim evidence snippets. |
| ev-evades-zenodo-portal | DOI:10.5281/zenodo.22096344; Zenodo record 22096344 API, DataCite API, and local shared-literature catalog copies (doi:10.1002/pro.70888, source:evades:metadata-tsv, source:evades:sequences-fasta) | supports | Verified EVADES dataset counts (268 rows/FASTA, 11 multicomponent systems, 247 systems, 45 raw/43 distinct tokens) and three-layer rights provenance (article CC-BY-4.0; Zenodo CC-BY-4.0 vs DataCite CC-BY-4.0 + MIT; portal downloads rights: unknown). |
| ev-ncbi-taxonomy-api | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi; NCBI Taxonomy &amp; Nucleotide (OM982674.1 -&gt; NCBITaxon:2930344 Bacillus phage SBSphiJ7; LT960608.1 -&gt; NCBITaxon:2045370 Bacillus phage SBSphiJ; 832 corpus canonical examples) | supports | Confirmed Bacillus phage SBSphiJ7 (Tad1 source) is distinct species-rank NCBITaxon:2930344, separate from Thoeris-sensitive Bacillus phage SBSphiJ (NCBITaxon:2045370), and verified all 832 canonical examples via --ncbi-api. |
| ev-robot-elk-v612 | proposals/metpo_traitmech_v612/metpo_proposal_classes_robot.tsv; ROBOT template + merge with data/raw/metpo.owl + ELK reasoning + rdflib IRI inspection | supports | All 32 proposed METPO classes (METPO:1068900-METPO:1068931) have zero ID collisions across origin/main, open PRs, and data/raw/metpo.owl, and pass ELK reasoning cleanly. |
| ev-strict-qc-suite | justfile; just qc, audit-derived-reports, validate-history, validate-products, check_vendored_sync.sh, pytest | supports | Repository-wide strict LinkML validation, audit ratchets, derived artifact freshness, vendored sync, and unit tests all pass cleanly at commit 87723aa4c36aba6183196aff4880fa665b8f5f90. |

## Limits And Additional Notes

- All 32 records remain mapping_status: PROPOSED with NONMECHANISTIC system-level causal graphs pending upstream METPO acceptance of v612 and future UniProt protein_examples curation.
- This post-remediation verification was executed by the same agent session that applied the in-scope fixes at commit 87723aa4c36aba6183196aff4880fa665b8f5f90 (self_review).
- Reparenting pre-existing TraitMech TA-family records under traitmech:000736 is deferred to follow-up issue #2123.
- Local shared-literature catalog entries for EVADES remain Drive-sync pending; bulk portal files are intentionally uncommitted.
- All 12 in-scope issues identified during adversarial review of 797c7ee14d (#2111-#2122) were fixed in commit 87723aa4c36aba6183196aff4880fa665b8f5f90.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T024633Z-evades-pr2110-review
kind: batch
repository: CultureBotAI/TraitMech
title: 'Post-remediation batch review of PR #2110 EVADES traits (traitmech:000736-traitmech:000767)'
started_at: '2026-12-11T00:05:00Z'
finished_at: '2026-12-11T02:46:33Z'
reviewer:
  identity: antigravity
  kind: agent
  independence: self_review
  independence_basis: 'Initial read-only adversarial audit of PR #2110 head 797c7ee14d
    was conducted in a fresh review session separate from the PR author session, identifying
    10 new issues (#2114-#2123) alongside Codex issues #2111-#2113; because this same
    session implemented the in-scope remediations at commit 87723aa4c36aba6183196aff4880fa665b8f5f90,
    this post-remediation verification record is truthfully declared as self_review.'
skill: .claude/skills/add-trait/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: 'Complete post-remediation verification of all 32 EVADES-derived TraitRecords
  (traitmech:000736-traitmech:000767), guarded writer scripts/add_evades_traits.py,
  proposals/metpo_traitmech_v612/, download.yaml/scripts/check_sources.py, and reports/evades_2026_reconciliation.md
  at commit 87723aa4c36aba6183196aff4880fa665b8f5f90. All 12 in-scope issues (#2111-#2122)
  were fixed and verified: atomic pre-validation before writes (#2111), curated source
  status and Zenodo DOI:10.5281/zenodo.22096344 vs portal rights (#2112, #2113), anti_thoeris_system
  canonical taxon corrected to NCBITaxon:2930344 Bacillus phage SBSphiJ7 (#2114),
  13 author surnames corrected (#2115), native wild-type canonical examples enforced
  (#2116), EXACT_SYNONYM and v612 IAO:0000119 restricted to source-attested items
  (#2117, #2119), all 216 snippets verified verbatim against PubMed/PMC with zero
  fragments/generic is_a taglines (#2118), published errata PMC343648 and PMC12483331
  documented (#2120), 18 edge grammar defects fixed (#2121), and anti-RexAB admission
  scope reconciled (#2122). One follow-up issue (#2123: reparenting pre-existing TA
  records under traitmech:000736) is explicitly deferred outside PR #2110.'
source:
  git_revision: 87723aa4c36aba6183196aff4880fa665b8f5f90
  state: git_commit
  inputs:
  - path: data/traits/genomics/anti_brex_system.yaml
    sha256: 7e069e22b7fed314949422cd7b463fa1d043cbba0e257c23b7577c3c474041fe
    role: target
  - path: data/traits/genomics/anti_cbass_system.yaml
    sha256: a66adfd8603064f2ef1d986a2bad9f128380ce84834389984a5b21046b396bae
    role: target
  - path: data/traits/genomics/anti_crispr_system.yaml
    sha256: 6737104832a0ce6823896d539fbfb8b4413a6511f7a6c4029311584809edc56a
    role: target
  - path: data/traits/genomics/anti_defense_system.yaml
    sha256: e2d2e371f0fdce88409424ff119f863d51454d780f43aaf79c0550cfcdb63fb1
    role: target
  - path: data/traits/genomics/anti_dgtpase_system.yaml
    sha256: d57abb805543855b569803b9cba9c2a5431f45e99df03c7d843b3f07a27218fc
    role: target
  - path: data/traits/genomics/anti_dsr_system.yaml
    sha256: 15dfe0a5eb6d7dc810723aeba31425ca48b5a93852b1d1cd29759826b4ffdb72
    role: target
  - path: data/traits/genomics/anti_gabija_system.yaml
    sha256: 3e18a0f29075d0d778757f4dcfe9034b4d03fcc7cadacac74ac79dfd4ef40b82
    role: target
  - path: data/traits/genomics/anti_lon_counter_defense_system.yaml
    sha256: dd2320463e4671496af3d14dd2b03c1d25dca3433a519776f995ead5c227d74d
    role: target
  - path: data/traits/genomics/anti_old_exonuclease_system.yaml
    sha256: b2a7b8e72c658522a11c9793c5cefa8184424c297e161335b3dea24e28cac7d9
    role: target
  - path: data/traits/genomics/anti_prrc_trna_repair_system.yaml
    sha256: b0cb8a79f60252f50fac701c9de016f9be11f54de585bc9db4fe0a5d083a0091
    role: target
  - path: data/traits/genomics/anti_pycsar_system.yaml
    sha256: c3801a9388963cab2706a18843af9024e181bd012a385de7d5c541f4da7ffac2
    role: target
  - path: data/traits/genomics/anti_recbcd_system.yaml
    sha256: 9e5701991725edd7529078c458af61a7e4796e7bbeabfa44811cc9e0a233bacf
    role: target
  - path: data/traits/genomics/anti_restriction_modification_system.yaml
    sha256: 7eb858c43dc90c00b3c0d279f518c6df8554659bfe4f97879ee2426e6e8f8962
    role: target
  - path: data/traits/genomics/anti_retron_system.yaml
    sha256: d7bc573a538c97238d3e7be46666591b12f5bc783e1e558ef4916420bde1d68b
    role: target
  - path: data/traits/genomics/anti_rexab_system.yaml
    sha256: 433fbc75a6b39399cbaaea1a796b584b10ee55518f6af50d99c8f6e908ed8964
    role: target
  - path: data/traits/genomics/anti_sos_response_system.yaml
    sha256: 33e8d9c1f33a46a90675832c4bd44849cfd1544945a3d787108a1cc9aefb3f38
    role: target
  - path: data/traits/genomics/anti_spbk_system.yaml
    sha256: f1fc97b5d6610dc0797f2556ce591f761b10883012d1c90a62bd20c3ca3d3d0a
    role: target
  - path: data/traits/genomics/anti_thoeris_system.yaml
    sha256: 5e43de61fc1ebcfecfd5dd49b0349b491e61356b92397939b5656e9180dbde3e
    role: target
  - path: data/traits/genomics/anti_toxin_antitoxin_system.yaml
    sha256: d1ee1018553d448c27f9223863d4b6fe1107cea126241bd3389d785251c3cc3f
    role: target
  - path: data/traits/genomics/broad_spectrum_anti_defense_system.yaml
    sha256: 2064526b51a5bbc41a9a8a2bc9aba21d1d0f821280ec7ee02643d731025b3bb6
    role: target
  - path: data/traits/genomics/co_injected_dna_shielding_anti_defense.yaml
    sha256: 695091fb578f5091ec3dd1f6aaa3dc67909cb3d08e0c6fcc5e4274ae55af2660
    role: target
  - path: data/traits/genomics/host_defense_post_translational_inactivation_anti_defense.yaml
    sha256: 8dcd0889752c66cd68a756cb920756737fd9aae360e1fe251f79d7787423cbb2
    role: target
  - path: data/traits/genomics/host_defense_signaling_depletion_or_sequestration_anti_defense.yaml
    sha256: 71a129b3b056e0c112300914163e55ef6ecd3cd8672645131b43a249499092e8
    role: target
  - path: data/traits/genomics/lsoab_system.yaml
    sha256: 40e619ec8cc298b96de49745369193306dcaa5572b03661e972001449a3c2388
    role: target
  - path: data/traits/genomics/nad_reconstitution_anti_defense_system.yaml
    sha256: bd8ba09355f8aaa62b3cf8d1aa0a2e84a9ff98e2f87c0bbfcfc7c30ae430afd4
    role: target
  - path: data/traits/genomics/phage_dna_modification_anti_defense.yaml
    sha256: c7e2279bcffc204972e3a610c674c3030cd57792d90f232d34fcd1d8c3a54beb
    role: target
  - path: data/traits/genomics/phage_trna_replenishment_anti_defense.yaml
    sha256: 4102b51d5e37f3ad47a51032a756452f75ebf8d7ec4c4eeaaf141a30f041602e
    role: target
  - path: data/traits/genomics/phd_doc_system.yaml
    sha256: 982a9105d3729479413470f07b0af1d3f1db2a1b5fcd8f55a076f30f2235a2c6
    role: target
  - path: data/traits/genomics/toxin_antitoxin_system.yaml
    sha256: 2b739dc186a4cba54ca73faa259e52bff972f0a3fa928f1275aa7c0cfaf7ebe9
    role: target
  - path: data/traits/physiology/lon_mediated_antiviral_defense.yaml
    sha256: 9ac823f6fa2258fa2c125e16e07e2804140fd492a26975efe62a01aefde262e5
    role: target
  - path: data/traits/physiology/o_antigen_mediated_phage_resistance.yaml
    sha256: e9cf19d664e1901e946abf649cffd47258c6a2dbc08d58bd0424750ee96431ad
    role: target
  - path: data/traits/physiology/recbcd_mediated_phage_defense.yaml
    sha256: 6676ebfd250f498be93b889a922b637ee1e76bba2c6ef9c8723495027dd43717
    role: target
  - path: download.yaml
    sha256: 78dc09cd244b762e114e03ed95195050e379c1b50996610a64423873853925f2
    role: context
  - path: history/infrastructure/add_evades_traits/2026-12-11T015530Z-antigravity-814bb8.yaml
    sha256: b03897660cf432bf1a4f0b6143ffd78416c38b22d7ed0591b66497168436b092
    role: context
  - path: proposals/metpo_traitmech_v612/metpo_proposal_classes_robot.tsv
    sha256: decb34588e018ae455b14827788faae447eb4e7014f28dfa7db9ee8c17512285
    role: context
  - path: proposals/metpo_traitmech_v612/proposal.md
    sha256: 567237e3f99eeb9db2b7592f80c4f3a79986af722c3f07b19063b1a606346db6
    role: context
  - path: reports/evades_2026_reconciliation.md
    sha256: e316e8692f399732e755b8f09c7b5677720d977c2ea41b89f0823ad7f5c67d42
    role: context
  - path: reviews/structured/20261210T094953Z-evades-traits/review.yaml
    sha256: 83be19876ba5a7cafa063f40ffdaacf79f4c43154ca4b41da1e00ba541c08ed5
    role: context
  - path: reviews/structured/20261210T120332Z-evades-canonical-examples-update/review.yaml
    sha256: 6c7145a56e5ccc05785200e0051a49caa34464130a1eb1868aca17e7b3261360
    role: context
  - path: scripts/add_evades_traits.py
    sha256: 924b4a1704234fd0cedbc5e3db9364fc386156902e3c386d9779cc161fbfda9e
    role: context
  - path: scripts/check_sources.py
    sha256: 0eff3a39c1a365b396478320d0d13ddea64b098cdae4b6da7397e7d07a41b339
    role: context
  - path: tests/test_add_evades_traits.py
    sha256: dc9feb82d3972c15ea72adc58d350a424928be3b09f78941bb1f7a0b0354c6b4
    role: context
  - path: tests/test_check_sources.py
    sha256: a926bee777bcfbe9d1ca08c67ff61bcf7f48ae7d82efbe3b2f782a801132bf95
    role: context
scope:
  description: 'Full scientific, provenance, identifier, proposal, and writer verification
    of all 32 EVADES TraitRecords in PR #2110 after remediation commit 87723aa4c3.'
  selection: All 32 EVADES microbiology TraitRecords (traitmech:000736-traitmech:000767)
    plus companion proposal v612, source catalogue, and writer artifacts.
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
- check_id: verify-216-snippets-synonyms-authors
  name: Live PubMed/PMC verbatim snippet, author, exact-synonym, and grammar verification
  command: .venv/bin/python .temp/verify_remediated_records.py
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
  - ev-pubmed-pmc-literature
  - ev-evades-zenodo-portal
  summary: 216/216 snippets verified verbatim against PubMed abstracts and cached
    PMC full texts (PMC8594841, PMC13728456); 0 verbatim failures, 0 lowercase fragments,
    0 generic is_a taglines, 0 unattested EXACT_SYNONYMs, 0 grammar defects, 0 misattributed
    authors.
- check_id: just-qc-and-derived-reports
  name: Repository QC gate, strict LinkML validation, and derived report freshness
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
  - ev-strict-qc-suite
  summary: ruff, pr-sanity, validate-strict (1,162 files, 0 errors), audit-proposals,
    audit-proposal-coverage, audit-graphs (0 new/blocking, 100.0% attached), audit-graph-protein-taxa
    (0 gaps), audit-predicate-domains (0 findings), audit-snippets (0 new), audit-exact-synonym-collisions,
    audit-derived-reports (against HEAD 87723aa4c3), and sources-check all passed.
- check_id: canonical-examples-ncbi-api
  name: Live NCBI Taxonomy API verification of all corpus canonical examples
  command: just audit-canonical-examples --ncbi-api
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
  - ev-ncbi-taxonomy-api
  summary: 832/832 canonical examples across 611 records resolved against NCBITaxon
    (0 errors, 0 new warnings; Bacillus phage SBSphiJ7 verified as species-rank NCBITaxon:2930344).
- check_id: proposal-v612-robot-elk
  name: METPO proposal v612 verification, ROBOT template compile, ELK reasoning, and
    rdflib IRI check
  command: just verify-proposal metpo_traitmech_v612 --skip-scope-c && just robot-validate-proposal
    metpo_traitmech_v612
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
  - ev-robot-elk-v612
  summary: All 32 proposed classes (METPO:1068900-METPO:1068931) compile cleanly to
    https://w3id.org/metpo/ IRIs with 12 source-attested oboInOwl:hasExactSynonym
    annotations and pass ELK reasoning with 0 unsatisfiable classes (delta +4 lines).
- check_id: history-products-vendored-pytest
  name: Append-only history, ID-label products, vendored sync, and unit test suite
  command: just validate-history && just audit-history-records --base origin/main
    && just validate-products && bash scripts/check_vendored_sync.sh && pytest (8
    test modules)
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
  - ev-strict-qc-suite
  summary: '1,333 history records valid; ID-label correspondence 361 canonical / 2
    synonym / 1 exception; 24 governed vendored artifacts match pinned claw SHA; 83
    pytest tests passed (0 failed), including atomic conflict tests for #2111 and
    curated status tests for #2112.'
evidence:
- evidence_id: ev-pubmed-pmc-literature
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  locator: 74 distinct peer-reviewed publications (73 DOIs incl. Koga et al. 2011
    DOI:10.1534/genetics.110.121798 + PMID:2155228), PubMed XML + PMC8594841, PMC13728456,
    PMC12483331, PMC343648, PMC3644417, PMC13836300, PMC13785709
  accessed_at: '2026-12-11T02:46:33Z'
  support: supports
  summary: Live Crossref, Europe PMC, PubMed XML, and PMC full-text verification confirmed
    all 74 cited references, author lists, erratum notices (PMC343648 and PMC12483331),
    12 EXACT_SYNONYM attestations, and 216/216 verbatim evidence snippets.
- evidence_id: ev-evades-zenodo-portal
  kind: database
  reference: DOI:10.5281/zenodo.22096344
  locator: Zenodo record 22096344 API, DataCite API, and local shared-literature catalog
    copies (doi:10.1002/pro.70888, source:evades:metadata-tsv, source:evades:sequences-fasta)
  accessed_at: '2026-12-11T02:46:33Z'
  support: supports
  summary: 'Verified EVADES dataset counts (268 rows/FASTA, 11 multicomponent systems,
    247 systems, 45 raw/43 distinct tokens) and three-layer rights provenance (article
    CC-BY-4.0; Zenodo CC-BY-4.0 vs DataCite CC-BY-4.0 + MIT; portal downloads rights:
    unknown).'
- evidence_id: ev-ncbi-taxonomy-api
  kind: authority
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi
  locator: NCBI Taxonomy & Nucleotide (OM982674.1 -> NCBITaxon:2930344 Bacillus phage
    SBSphiJ7; LT960608.1 -> NCBITaxon:2045370 Bacillus phage SBSphiJ; 832 corpus canonical
    examples)
  accessed_at: '2026-12-11T02:46:33Z'
  support: supports
  summary: Confirmed Bacillus phage SBSphiJ7 (Tad1 source) is distinct species-rank
    NCBITaxon:2930344, separate from Thoeris-sensitive Bacillus phage SBSphiJ (NCBITaxon:2045370),
    and verified all 832 canonical examples via --ncbi-api.
- evidence_id: ev-robot-elk-v612
  kind: validation
  reference: proposals/metpo_traitmech_v612/metpo_proposal_classes_robot.tsv
  locator: ROBOT template + merge with data/raw/metpo.owl + ELK reasoning + rdflib
    IRI inspection
  accessed_at: '2026-12-11T02:46:33Z'
  support: supports
  summary: All 32 proposed METPO classes (METPO:1068900-METPO:1068931) have zero ID
    collisions across origin/main, open PRs, and data/raw/metpo.owl, and pass ELK
    reasoning cleanly.
- evidence_id: ev-strict-qc-suite
  kind: validation
  reference: justfile
  locator: just qc, audit-derived-reports, validate-history, validate-products, check_vendored_sync.sh,
    pytest
  accessed_at: '2026-12-11T02:46:33Z'
  support: supports
  summary: Repository-wide strict LinkML validation, audit ratchets, derived artifact
    freshness, vendored sync, and unit tests all pass cleanly at commit 87723aa4c36aba6183196aff4880fa665b8f5f90.
assessments:
- assessment_id: assess-scientific-provenance-all-32
  area: evidence
  topic: Scientific accuracy, citation attribution, verbatim evidence, taxonomy, synonyms,
    and errata across all 32 EVADES records
  outcome: supported
  summary: All 32 EVADES records carry >=2 independent peer-reviewed publications,
    verbatim-verified self-contained snippets (216/216), accurate author attributions,
    native wild-type canonical examples resolved against NCBITaxon, source-attested
    exact synonyms, and documented erratum checks.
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
  - ev-pubmed-pmc-literature
  - ev-ncbi-taxonomy-api
  - ev-evades-zenodo-portal
- assessment_id: assess-schema-proposal-writer-gates
  area: schema
  topic: Closed-schema validation, atomic batch writer, METPO v612 proposal reasoning,
    and source catalogue hygiene
  outcome: supported
  summary: All 32 records, the atomic writer scripts/add_evades_traits.py, download.yaml/check_sources.py,
    and ROBOT/ELK-verified proposal v612 pass all repository gates and regression
    tests with zero collisions or regressions.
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
  - ev-robot-elk-v612
  - ev-strict-qc-suite
findings:
- finding_id: finding-ta-parent-reconciliation
  issue_key: evades-ta-parent-reconciliation-2123
  category: scope
  severity: minor
  status: deferred
  certainty: confirmed
  title: Pre-existing TraitMech TA-family records remain parented under phage defense
    / abortive infection rather than toxin-antitoxin system (traitmech:000736)
  description: Pre-existing TraitMech toxin-antitoxin family records (e.g., MazEF,
    RnlAB, ToxIN, AbiE, DarTG, SanaTA, CapRel, ShosTA) remain under phage defense
    system (traitmech:000209) or abortive infection system (traitmech:000222) rather
    than the newly added umbrella toxin-antitoxin system (traitmech:000736).
  target_ids:
  - traitmech:000736
  field_paths:
  - parent_traits
  - discussions
  evidence_ids:
  - ev-strict-qc-suite
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/toxin_antitoxin_system.yaml
    role: parent trait record
  disposition_reason: 'Intentionally deferred outside PR #2110 to keep PR #2110 scoped
    to EVADES intake and avoid modifying 10+ unrelated pre-existing TraitRecord YAMLs;
    tracked in issue #2123.'
  external_issues:
  - https://github.com/CultureBotAI/TraitMech/issues/2123
  tags:
  - deferred
  - issue-2123
actions:
- action_id: action-reconcile-existing-ta-parents
  description: 'In a dedicated follow-up PR for #2123, audit and reparent pre-existing
    TraitMech TA-family records under traitmech:000736 where appropriate and update
    their companion proposal rows and rendered pages.'
  finding_ids:
  - finding-ta-parent-reconciliation
  target_ids:
  - traitmech:000736
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/genomics/toxin_antitoxin_system.yaml
    role: parent trait record
  acceptance_checks:
  - Each pre-existing TA-family record has a reviewed parent_traits decision documented
    in history/.
  - just qc, just validate-history, and just audit-proposal-coverage pass cleanly.
limitations:
- 'All 32 records remain mapping_status: PROPOSED with NONMECHANISTIC system-level
  causal graphs pending upstream METPO acceptance of v612 and future UniProt protein_examples
  curation.'
- This post-remediation verification was executed by the same agent session that applied
  the in-scope fixes at commit 87723aa4c36aba6183196aff4880fa665b8f5f90 (self_review).
- 'Reparenting pre-existing TraitMech TA-family records under traitmech:000736 is
  deferred to follow-up issue #2123.'
- Local shared-literature catalog entries for EVADES remain Drive-sync pending; bulk
  portal files are intentionally uncommitted.
notes:
- All 12 in-scope issues identified during adversarial review of 797c7ee14d (#2111-#2122)
  were fixed in commit 87723aa4c36aba6183196aff4880fa665b8f5f90.
related_reviews:
- repository: CultureBotAI/TraitMech
  review_id: 20261210T094953Z-evades-traits
  relationship: supersedes_after_pr2110_remediation
- repository: CultureBotAI/TraitMech
  review_id: 20261210T120332Z-evades-canonical-examples-update
  relationship: supersedes_after_pr2110_remediation
links:
- https://github.com/CultureBotAI/TraitMech/pull/2110
- https://github.com/CultureBotAI/TraitMech/issues/2109
- https://github.com/CultureBotAI/TraitMech/issues/2111
- https://github.com/CultureBotAI/TraitMech/issues/2112
- https://github.com/CultureBotAI/TraitMech/issues/2113
- https://github.com/CultureBotAI/TraitMech/issues/2114
- https://github.com/CultureBotAI/TraitMech/issues/2115
- https://github.com/CultureBotAI/TraitMech/issues/2116
- https://github.com/CultureBotAI/TraitMech/issues/2117
- https://github.com/CultureBotAI/TraitMech/issues/2118
- https://github.com/CultureBotAI/TraitMech/issues/2119
- https://github.com/CultureBotAI/TraitMech/issues/2120
- https://github.com/CultureBotAI/TraitMech/issues/2121
- https://github.com/CultureBotAI/TraitMech/issues/2122
- https://github.com/CultureBotAI/TraitMech/issues/2123
tags:
- evades
- pr-2110
- remediation
- post-fix-verification
```
