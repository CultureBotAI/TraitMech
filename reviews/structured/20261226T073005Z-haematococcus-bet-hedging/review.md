# What the return of mixed algal populations shows about bet hedging

- Review: 20261226T073005Z-haematococcus-bet-hedging
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T07:28:00Z
- Finished UTC: 2026-12-26T07:30:05Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Tang et al. support the growth and survival tradeoff in the existing citation. Their populations became mixed again after transfer to fresh medium. A separate comparison in spent medium produced a different result. The study does not resolve a causal mechanism for switching within a lineage. The trait record remains unchanged.

## Scope And Provenance

Reassess evidence[2] and the proposed algal route to diversifying bet hedging. Only the Haematococcus study supplies experimental evidence for this assessment.

Selection: The archived XML for the DOI in evidence[2] was available for direct checking against the corrected definition and earlier reviews.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c2d964293b83d904e59b2c6966ccdb58c2a2250d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000708 | data/traits/physiology/diversifying_bet_hedging.yaml | maintained | diversifying bet hedging |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000708 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000708 | All 42 tests of the original writer and both scope corrections passed. |
| graphs | passed | True | traitmech:000708 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000708 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000708 | The corpus audit reported no new snippet findings. Direct source matching here covers evidence[2] only. |
| Article and input verification | passed | True | traitmech:000708 | All 66 inspected files match their Git blobs. The archived article matches its recorded digest, DOI, PMID and PMCID. The existing excerpt in evidence[2] is verbatim. |

## Scientific And Domain Assessments

### What does environmental independence require?

identity: supported. Targets: traitmech:000708.

The maintained definition requires alternative states in a clonal lineage before environmental change, together with a performance tradeoff. It does not require a purely random molecular mechanism. The current assessment leaves the previous wording corrections resolved.

### What does evidence[2] support?

evidence: supported. Targets: traitmech:000708.

The excerpt accurately describes the tradeoff. Figure 2 compares population outcomes. The reported difference in final cell number cannot be read as an intrinsic growth rate for a cell that remains mobile throughout. The record appropriately leaves long-term fitness optimization open.

### Do comparable final fractions establish continual switching?

scope: concern. Targets: traitmech:000708.

Figure 5 compares triplicate populations after transfer to fresh medium. The difference between the two reported means is 2.5 percentage points. A nonsignificant Welch test does not establish equality or give a transition rate. The nonmobile population behaved differently in the day-ten supernatant comparison. The two settings cannot be treated as a single uninterrupted lineage history.

### Which step remains unresolved?

graph: concern. Targets: traitmech:000708.

The observed growth and survival tradeoff gives a reason that diversification could spread risk. It does not identify what produces both states. The study neither links a particular protein to the transitions nor identifies a physical cause of switching. Gene expression patterns, movement and cell shape alone cannot supply either causal path.

## Findings

### algal-switch: The algal comparison leaves the cause of switching open

major / open / confirmed; issue key: diversifying-bet-hedging-haematococcus-switching-evidence.

The current record correctly defers causal attribution. The fresh-medium comparison establishes that mixed populations reappear after transfer. It cannot distinguish a change in transition probability from selective expansion of cells in different states or identify a molecular cause. This gap concerns the algal route only.

## Recommended Actions And Acceptance Checks

### separate-trajectory-from-composition

Before proposing a graph for this alga, check evidence that distinguishes changes of state within a lineage from changes in the relative sizes of subpopulations.

- Document which transitions precede a change in conditions and which comparisons follow a transfer. Preserve the distinction between cell histories and population fractions.
- Require direct evidence for the proposed causal step in the cited organism. Resolve the relationship of the collection strain to the taxon and any protein accession before assigning them.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| early | DOI:10.1038/s41467-024-46297-6; Tang et al. (2024), PMC10920660. Abstract, Methods on strain identity and Results on phenotypic diversification, Figure 1b–c. | supports | The authors describe Haematococcus pluvialis FACHB-712 and also give the name H. lacustris. A population initially scored as mobile included nonmobile cells before the imposed stress comparison. The authors followed a changing batch culture. |
| tradeoff | DOI:10.1038/s41467-024-46297-6; Results on the growth and survival tradeoff, Figure 2, and Methods on growth and survival assays. | supports | The population initially classed as mobile reached a higher cell count in the standard comparison. The nonmobile population generally survived stress better. The comparisons use populations whose composition can change during observation. |
| reset | DOI:10.1038/s41467-024-46297-6; Results on the ability of both phenotypes to diversify again, Figure 5a–c caption, Methods on separation and the repeat comparison. | partial | The researchers checked the enriched fractions by microscopy. After transfer to fresh medium, both groups produced mixed populations. The reported mean nonmobile fractions after ten days were 20.1% and 17.6%. Panel c is a schematic. In the comparison using day-ten culture supernatant, the nonmobile population stayed nonmobile. |
| signals | DOI:10.1038/s41467-024-46297-6; Results on transcriptomic profiles, Figure 4 and Discussion of the origins of bet hedging. | context_only | The authors compare transcript levels between phenotypes. They consider stochastic gene expression a possible origin of the differences. These snapshots leave the causal role of individual proteins open. |
| scope-history | 20261012T084933Z-bet-hedging-external-fix; reviews/structured/20261012T084933Z-bet-hedging-external-fix/review.yaml — the two resolved definition findings | context_only | The prior correction distinguishes environmental independence from a requirement that switching be purely stochastic. |

## Limits And Additional Notes

- The four experimental evidence entries are different parts of the same paper. The figures were assessed through the text and captions. The original panels, supplements and raw measurements were outside this review.
- The study names the collection strain. No fresh nomenclatural verification or independent check of clonality was performed.
- The review covers one article and contributes no new graph or canonical example. Other routes remain open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T073005Z-haematococcus-bet-hedging
kind: record
repository: CultureBotAI/TraitMech
title: What the return of mixed algal populations shows about bet hedging
started_at: '2026-12-26T07:28:00Z'
finished_at: '2026-12-26T07:30:05Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: This review rechecks one source used by the existing record.
    It draws on the earlier local evidence assessment and is not an independent replication.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Tang et al. support the growth and survival tradeoff in the existing citation.
  Their populations became mixed again after transfer to fresh medium. A separate
  comparison in spent medium produced a different result. The study does not resolve
  a causal mechanism for switching within a lineage. The trait record remains unchanged.
scope:
  description: Reassess evidence[2] and the proposed algal route to diversifying bet
    hedging. Only the Haematococcus study supplies experimental evidence for this
    assessment.
  selection: The archived XML for the DOI in evidence[2] was available for direct
    checking against the corrected definition and earlier reviews.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000708
  exclusions:
  - target: Bacterial and yeast examples
    reason: The other systems require separate organism-specific assessments. This
      finding cannot establish whether a graph is possible for those systems.
  - target: Taxonomic mapping, primary figure images and raw data
    reason: The source was reviewed in article XML with captions. No new taxonomic
      or molecular assignment was made.
source:
  git_revision: c2d964293b83d904e59b2c6966ccdb58c2a2250d
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: da8896328a0fd6cc92f1adf0d8be8980d0ddd41f3172c7936f2c7f119b293ac1
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: README.md
    sha256: dc06f1a819f0698436593efa61d2c7aa8bb0d91eaef92ebfbb4bccdd43d22eeb
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/id_label_targets.yaml
    sha256: 57cef8b4d2d56d13abe6d3328d7e45096ab699c53662f48280f297f335f5dd79
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: a2e6c31765f8fffb5a0992d5878de99b4550e76046e01d8e1011f46762145393
    role: context
  - path: conf/pathwaymech_index.json
    sha256: 83e698f179caa0ca058989326d58eda780ea70269990ae5fc91fd2c285cef5b6
    role: context
  - path: conf/pathwaymech_pin.yaml
    sha256: 5a8f6487d9b8e23d881d112cbe58b3c548133f9ca7c9fc80761793860204eb9c
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: conf/record_review.yaml
    sha256: 5adc6244761fb2baf8a059d81f23b0c9b32a33f9426ab84094234c3ec417269d
    role: context
  - path: data/traits/physiology/diversifying_bet_hedging.yaml
    sha256: 4f0a0c64729b1060791f6d33b148a10f2ea89197a4d4a73a15e990ca301e159a
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: d9c04a9a7b0de990d6cc71fae65206a19758968082201246bcd5dbf6c388383e
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/records/diversifying_bet_hedging/2026-10-12T064244Z-codex-3115b4.yaml
    sha256: 9e01e88045a03cca375e9b289b6ec41683ba3c69eb60f8148e7610658ef610c3
    role: context
  - path: history/records/diversifying_bet_hedging/2026-10-12T070727Z-codex-919cc1.yaml
    sha256: 34a227177e9b78a6bf2ec6d4f5b8976f3e32679f7902caec47fb9b58be2ae16b
    role: context
  - path: history/records/diversifying_bet_hedging/2026-10-12T081113Z-codex-d6790f.yaml
    sha256: a9f70a34a8b280a8b3f435fc7614bffc6043e11e735c3bbcfdebdee4909972fd
    role: context
  - path: justfile
    sha256: 99a10e70a4bba1df23f82ac691d91db69cb5ff6d72c256d777745a14952fa4b2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/traits/physiology/diversifying_bet_hedging.html
    sha256: a16d16d1b6eddc3884ce81c8614c33101a09bbbdca52d4fedaa82cb42c6c8d42
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: fba8b23a64f66285dbdb0742084266da84e65687e6f6a66adfea41152d658ab8
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 82f2b672eeefb82802be57f9eb0756baf19c0a83505de958c01968d0be9004aa
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 277ec2cc55fe2cddbd84f5a882ad82f993804cbc8d7f16ffce742eccb5641260
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-16.json
    sha256: 8301e262fb50ae56314cfc5dfa2bdd7590e29003a89e2c416168c38ad431e628
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-16.md
    sha256: 294fc9d73a74e00eb3ab376d8132f09cffd47ebd04fa93ded2917ca3fff67bc6
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-19.json
    sha256: fb5b6a103f556c48d3f241a78a2bcea75daaa5f33398e8db78830ee9c9c62f6b
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-19.md
    sha256: b71a529f6c8ff2ce82eac88aaf4fc66210bee1d78e4b67ab2c1132d9cfc85b8c
    role: context
  - path: research/diversifying_bet_hedging-source-assessment-2026-12-15.json
    sha256: 4b46c9d823dc3238b6d0c7fb0fe5039675f8533e471db102729a9d1a66b4678b
    role: context
  - path: research/diversifying_bet_hedging-source-assessment-2026-12-15.md
    sha256: b61228e63f19e739e58b2c784185335933682a9207e5de09dac909ebd9c88d64
    role: context
  - path: reviews/structured/20261012T070401Z-bet-hedging-scope/review.yaml
    sha256: afa5c03a9836829a78390f3439166d9edf6eec1e7941cbbbcc181d929d052d96
    role: context
  - path: reviews/structured/20261012T074314Z-diversifying-bet-hedging/review.yaml
    sha256: fe8a5e774b1e88ab19ff62104bc983fee50fc80f8915c20d2286e5404cd47809
    role: context
  - path: reviews/structured/20261012T084748Z-bet-hedging-external-finding/review.yaml
    sha256: 2cfee84ea03c7521ccc3c95881b32c0fe90103f5f184407b9cd3247a131f139a
    role: context
  - path: reviews/structured/20261012T084933Z-bet-hedging-external-fix/review.yaml
    sha256: c40f25be0623803c3e0691d68665de3c07808c8771e7e90186039174744c853d
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_diversifying_bet_hedging_trait.py
    sha256: 0ae53bbd87b82b91329a9e3aa7c8905b7fd0ff33f38bce9967022317aa09e38b
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/correct_bet_hedging_independence.py
    sha256: ab85551b9b8862e16dec0be4664ab2459a93e3592ce446787b925eb2679c7daf
    role: context
  - path: scripts/qualify_bet_hedging_scope.py
    sha256: 7ea82b791934c2a950eafc0782750bbf298a16364c034229d24c75cc768c06d0
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 3edb22561072ab9ff56ca349ed8b0d3f7a7a65f6f76b232d7ef8d86545249a08
    role: context
  - path: src/traitmech/templates/trait.html
    sha256: 49e519b93780a671f24d1bbe8b0bb5074bbb1a584fd832717d2e703ea0f927d1
    role: context
  - path: src/traitmech/validation/pathway_links.py
    sha256: 0e0c97a353437fa9214347a75dc8596d0f56c4e984c6d208a326d8f3246bd470
    role: context
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_diversifying_bet_hedging_trait.py
    sha256: c29195b998c24d993b54fc995242089f24444bb450208f6657e4945f97df5f2d
    role: context
  - path: tests/test_correct_bet_hedging_independence.py
    sha256: 801242fe70c0782cde99c5164a68715d055ceb95d9a0e99c56747396fe123835
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
  - path: tests/test_qualify_bet_hedging_scope.py
    sha256: 39296fb637bc4b3f51e1c4df9777a9cc9f29cf9af088aa3127de04fac9b659ae
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/diversifying_bet_hedging.yaml
  target_id: traitmech:000708
  label: diversifying bet hedging
  ownership_note: Authorized microbial graph research. Require reversible pre-existing
    state interconversion and performance trade-offs; distinguish capsule switching,
    artificial selection and modeled fitness.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000708
  command: just validate-strict data/traits/physiology/diversifying_bet_hedging.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 42 tests of the original writer and both scope corrections passed.
  target_ids:
  - traitmech:000708
  command: uv run --offline pytest -q --tb=short tests/test_add_diversifying_bet_hedging_trait.py
    tests/test_correct_bet_hedging_independence.py tests/test_qualify_bet_hedging_scope.py
  exit_code: 0
  expected_exit_code: 0
- check_id: graphs
  name: graphs
  status: passed
  required: true
  summary: The corpus graph audit reported no new blocking findings. The selected
    record has no graph to test.
  target_ids:
  - traitmech:000708
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: coverage
  name: coverage
  status: passed
  required: true
  summary: The corpus audit checks existing graphs. It cannot detect whether a graphless
    record has sufficient scientific evidence.
  target_ids:
  - traitmech:000708
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: snippets
  name: snippets
  status: passed
  required: true
  summary: The corpus audit reported no new snippet findings. Direct source matching
    here covers evidence[2] only.
  target_ids:
  - traitmech:000708
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: source
  name: Article and input verification
  status: passed
  required: true
  summary: All 66 inspected files match their Git blobs. The archived article matches
    its recorded digest, DOI, PMID and PMCID. The existing excerpt in evidence[2]
    is verbatim.
  target_ids:
  - traitmech:000708
  command: .venv/bin/python .temp/causal-20261210/tang-m5-v1633/primary.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: early
  kind: primary_source
  reference: DOI:10.1038/s41467-024-46297-6
  locator: Tang et al. (2024), PMC10920660. Abstract, Methods on strain identity and
    Results on phenotypic diversification, Figure 1b–c.
  accessed_at: '2026-12-26T07:28:09Z'
  support: supports
  summary: The authors describe Haematococcus pluvialis FACHB-712 and also give the
    name H. lacustris. A population initially scored as mobile included nonmobile
    cells before the imposed stress comparison. The authors followed a changing batch
    culture.
  snapshot_sha256: d292fb2bebaa9335ff5589b2ac5301ae40049abc637350c12edd1b953b1e9bbd
- evidence_id: tradeoff
  kind: primary_source
  reference: DOI:10.1038/s41467-024-46297-6
  locator: Results on the growth and survival tradeoff, Figure 2, and Methods on growth
    and survival assays.
  accessed_at: '2026-12-26T07:28:09Z'
  support: supports
  summary: The population initially classed as mobile reached a higher cell count
    in the standard comparison. The nonmobile population generally survived stress
    better. The comparisons use populations whose composition can change during observation.
  snapshot_sha256: d292fb2bebaa9335ff5589b2ac5301ae40049abc637350c12edd1b953b1e9bbd
- evidence_id: reset
  kind: primary_source
  reference: DOI:10.1038/s41467-024-46297-6
  locator: Results on the ability of both phenotypes to diversify again, Figure 5a–c
    caption, Methods on separation and the repeat comparison.
  accessed_at: '2026-12-26T07:28:09Z'
  support: partial
  summary: The researchers checked the enriched fractions by microscopy. After transfer
    to fresh medium, both groups produced mixed populations. The reported mean nonmobile
    fractions after ten days were 20.1% and 17.6%. Panel c is a schematic. In the
    comparison using day-ten culture supernatant, the nonmobile population stayed
    nonmobile.
  snapshot_sha256: d292fb2bebaa9335ff5589b2ac5301ae40049abc637350c12edd1b953b1e9bbd
- evidence_id: signals
  kind: primary_source
  reference: DOI:10.1038/s41467-024-46297-6
  locator: Results on transcriptomic profiles, Figure 4 and Discussion of the origins
    of bet hedging.
  accessed_at: '2026-12-26T07:28:09Z'
  support: context_only
  summary: The authors compare transcript levels between phenotypes. They consider
    stochastic gene expression a possible origin of the differences. These snapshots
    leave the causal role of individual proteins open.
  snapshot_sha256: d292fb2bebaa9335ff5589b2ac5301ae40049abc637350c12edd1b953b1e9bbd
- evidence_id: scope-history
  kind: prior_review
  reference: 20261012T084933Z-bet-hedging-external-fix
  locator: reviews/structured/20261012T084933Z-bet-hedging-external-fix/review.yaml
    — the two resolved definition findings
  accessed_at: '2026-12-26T07:30:05Z'
  support: context_only
  summary: The prior correction distinguishes environmental independence from a requirement
    that switching be purely stochastic.
  snapshot_sha256: c40f25be0623803c3e0691d68665de3c07808c8771e7e90186039174744c853d
assessments:
- assessment_id: definition
  area: identity
  topic: What does environmental independence require?
  outcome: supported
  summary: The maintained definition requires alternative states in a clonal lineage
    before environmental change, together with a performance tradeoff. It does not
    require a purely random molecular mechanism. The current assessment leaves the
    previous wording corrections resolved.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - scope-history
  - early
- assessment_id: support
  area: evidence
  topic: What does evidence[2] support?
  outcome: supported
  summary: The excerpt accurately describes the tradeoff. Figure 2 compares population
    outcomes. The reported difference in final cell number cannot be read as an intrinsic
    growth rate for a cell that remains mobile throughout. The record appropriately
    leaves long-term fitness optimization open.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - early
  - tradeoff
- assessment_id: return
  area: scope
  topic: Do comparable final fractions establish continual switching?
  outcome: concern
  summary: Figure 5 compares triplicate populations after transfer to fresh medium.
    The difference between the two reported means is 2.5 percentage points. A nonsignificant
    Welch test does not establish equality or give a transition rate. The nonmobile
    population behaved differently in the day-ten supernatant comparison. The two
    settings cannot be treated as a single uninterrupted lineage history.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - tradeoff
  - reset
- assessment_id: mechanism
  area: graph
  topic: Which step remains unresolved?
  outcome: concern
  summary: The observed growth and survival tradeoff gives a reason that diversification
    could spread risk. It does not identify what produces both states. The study neither
    links a particular protein to the transitions nor identifies a physical cause
    of switching. Gene expression patterns, movement and cell shape alone cannot supply
    either causal path.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - reset
  - signals
  - early
findings:
- finding_id: algal-switch
  issue_key: diversifying-bet-hedging-haematococcus-switching-evidence
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The algal comparison leaves the cause of switching open
  description: The current record correctly defers causal attribution. The fresh-medium
    comparison establishes that mixed populations reappear after transfer. It cannot
    distinguish a change in transition probability from selective expansion of cells
    in different states or identify a molecular cause. This gap concerns the algal
    route only.
  target_ids:
  - traitmech:000708
  field_paths:
  - causal_graphs
  - discussions#bet-hedging-evidence-and-mechanism-limits
  evidence_ids:
  - tradeoff
  - reset
  - signals
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diversifying_bet_hedging.yaml
    role: authoritative trait record
actions:
- action_id: separate-trajectory-from-composition
  description: Before proposing a graph for this alga, check evidence that distinguishes
    changes of state within a lineage from changes in the relative sizes of subpopulations.
  finding_ids:
  - algal-switch
  target_ids:
  - traitmech:000708
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diversifying_bet_hedging.yaml
    role: authoritative trait record
  acceptance_checks:
  - Document which transitions precede a change in conditions and which comparisons
    follow a transfer. Preserve the distinction between cell histories and population
    fractions.
  - Require direct evidence for the proposed causal step in the cited organism. Resolve
    the relationship of the collection strain to the taxon and any protein accession
    before assigning them.
links:
- reviews/structured/20261012T070401Z-bet-hedging-scope/review.yaml
- reviews/structured/20261012T074314Z-diversifying-bet-hedging/review.yaml
- reviews/structured/20261012T084748Z-bet-hedging-external-finding/review.yaml
- reviews/structured/20261012T084933Z-bet-hedging-external-fix/review.yaml
limitations:
- The four experimental evidence entries are different parts of the same paper. The
  figures were assessed through the text and captions. The original panels, supplements
  and raw measurements were outside this review.
- The study names the collection strain. No fresh nomenclatural verification or independent
  check of clonality was performed.
- The review covers one article and contributes no new graph or canonical example.
  Other routes remain open.
tags:
- microbiology
- microalgae
- bet-hedging
```
