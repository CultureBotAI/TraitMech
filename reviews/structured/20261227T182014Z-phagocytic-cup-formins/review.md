# When does ForB contribute to yeast particle uptake?

- Review: 20261227T182014Z-phagocytic-cup-formins
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T18:10:38Z
- Finished UTC: 2026-12-27T18:20:14Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The direct uptake comparison supports a ForB contribution in amoebae lacking ForG. The fragment experiments support actin assembly. The graph treats the two results separately and leaves movement of closed phagosomes outside the uptake mechanism.

## Scope And Provenance

Review the two new ForB edges, the additional evidence for ForG, the protein example and the distinction between uptake and subsequent movement.

Selection: The existing ForG graph left the contribution of other assembly factors open. The 2023 study includes a direct recovery comparison for yeast particles.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7e402480999c9b9c4c84ea345529395c84c12c67.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000627 | data/traits/physiology/phagocytosis.yaml | maintained | phagocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000627 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000627 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000627 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000627 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000627 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000627 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000627 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000627 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000627 | The UniProt audit reported no findings for 638 uses. The only new row comes from the archived native Q54SP2 response. |
| ground nodes | passed | True | traitmech:000627 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000627 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000627 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000627 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000627 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000627 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000627 | The open discussion distinguishes particle uptake from movement after closure. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000627 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000627 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000627 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000627 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000627 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000627 | All 450 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000627 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000627 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000627 | All 976 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000627 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000627 | The trial passed. The validator rejected missing entry status and missing taxon identifier in separate trials. |
| source check | passed | True | traitmech:000627 | Five new excerpts match the 2023 Results. The figure axes put elongation in S5D. The locus and length on supplementary page 2 agree with Q54SP2. |
| rendered | passed | True | traitmech:000627 | All five edges retain their endpoints, predicates, descriptions and evidence. Both protein rows are present and all five nodes are connected. The other 1,129 records are unchanged. |
| taxonomy | passed | True | traitmech:000627 | All 976 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000627 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000627 | All 115 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000627 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000627 | Both versions give the same 20 recommendations for pH and salinity traits. Only the phagocytosis row changed. Its node and edge counts increased, with the new edge count reflected in the reason. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which cell displays phagocytosis?

identity: supported. Targets: traitmech:000627.

The amoeba internalizes yeast particles. The record distinguishes this phenotype from bulk fluid uptake, growth and movement of internal cargo. The existing definition and canonical examples apply.

### What establishes a contribution from ForB?

graph: supported. Targets: traitmech:000627.

The mean without ForB alone was 100.3% of the control. Cells lacking both proteins had a lower mean than cells lacking ForG alone. Recovery with full-length ForB in S4D supports the conditional effect. The comparison does not establish statistical equivalence or a universal requirement.

### What does the actin edge describe?

graph: supported. Targets: traitmech:000627.

Bulk assembly and elongation support the activity of a purified fragment. The Results cite S5C for elongation. S5C counts filaments and S5D gives the rates. The graph leaves causal mediation through assembly open.

### Can a selected contour stand for a population uptake rate?

evidence: supported. Targets: traitmech:000627.

The authors could measure only cups that formed. They report difficulty finding cups in cells lacking both formins. The cell counts and fluorescence profiles complement the uptake measurements. Their denominators differ.

### Does the newer result support the original ForG contribution?

evidence: supported. Targets: traitmech:000627.

Both studies report reduced uptake in cells lacking ForG. Each estimate uses its own control. The recovery experiment in S4D concerns ForB in the absence of ForG.

### How closely does the example match the experiment?

grounding: supported. Targets: traitmech:000627.

The reviewed Q54SP2 entry and study agree on locus and full-length size. Exact protein sequences in the experimental stocks remain open. Domain matches cannot identify the entire ForB protein. GO:0030041 and GO:0006911 remain process groundings.

### Which sources are independent?

provenance: supported. Targets: traitmech:000627.

The original figures and appendix are part of the 2023 publication. The 2016 paper gives a separate comparison. The database query and the accession identify one reference. The earlier review retains the provenance for unchanged evidence.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/phagocytosis.yaml; Definition, discussion of mediation and phagocytosis_forg_contribution | supports | The graph preserves the engulfment endpoint. It adds two ForB contributions and an independent estimate of the ForG effect. |
| study | DOI:10.1073/pnas.2220825120; Results on particle uptake, actin assembly and phagosome movement | supports | The single ForB comparison was close to control. Loss of both formins gave the lowest uptake rate. The authors distinguish movement after closure. |
| rates | DOI:10.1073/pnas.2220825120; Figure 2H and I | supports | Panel H reports uptake rates with 8, 3, 5 and 6 independent experiments. I shows individual fields. Panel F measures a fluid marker. |
| cups | DOI:10.1073/pnas.2220825120; Figure 4A–E | supports | The base lies at zero on each contour in B. C counts cells with internalized particles. D counts cells with phagosomes at different stages of engulfment. |
| supplement | DOI:10.1073/pnas.2220825120; Appendix pages 2, 6, 12, 13 and 15 | supports | The locus and protein length identify the reference. S4D compares particle uptake after ForB recovery. S5D measures filament elongation. S7C plots selected profiles. |
| protein | https://rest.uniprot.org/uniprotkb/Q54SP2.json; Q54SP2, entry 124 and sequence 1 | supports | The reviewed entry assigns forB to DDB_G0282297 in Dictyostelium discoideum and lists UP000002195. The separate query returned the same record. |
| earlier | DOI:10.1073/pnas.1611024113; Results on uptake of yeast particles | supports | The earlier study measured 55% of the control uptake rate in cells without ForG. Its growth comparison cannot show direct recovery of particle uptake. |
| earlier-panel | DOI:10.1073/pnas.1611024113; Figure 3E–G | supports | Panel G reports four experiments with yeast particles. Panel F shows a different cargo. |
| archive | research/phagocytosis-formins-sources-2026-12-27.json; Eleven source objects and five new excerpts | supports | The inventory groups the supplementary data with the main paper and distinguishes the gene query from the accession response. |
| prior | reviews/structured/20261214T101109Z-phagocytosis-forg-particle-engulfment/review.yaml; Earlier assessment of ForG and engulfment | supports | The prior graph kept isolated fragment activity separate from whole-cell uptake. This distinction still applies to ForB. |

## Limits And Additional Notes

- The curvature, timing and force of cup closure cannot be inferred from fixed profiles. The graph leaves the connection between filament assembly and uptake open.
- The review checked the indicated article passages, figures and supplementary pages. Original movies, raw data and exact stock sequences remain outside the evidence reviewed.
- Protein resolution used archived native entries. No live lookup was performed.
- The local product check skipped 122 entries without adapters. Both optional priority assertions also failed on the preceding revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T182014Z-phagocytic-cup-formins
kind: record
repository: CultureBotAI/TraitMech
title: When does ForB contribute to yeast particle uptake?
started_at: '2026-12-27T18:10:38Z'
finished_at: '2026-12-27T18:20:14Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the two studies, supplementary figures
    and archived protein entries with the committed graph.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The direct uptake comparison supports a ForB contribution in amoebae lacking
  ForG. The fragment experiments support actin assembly. The graph treats the two
  results separately and leaves movement of closed phagosomes outside the uptake mechanism.
scope:
  description: Review the two new ForB edges, the additional evidence for ForG, the
    protein example and the distinction between uptake and subsequent movement.
  selection: The existing ForG graph left the contribution of other assembly factors
    open. The 2023 study includes a direct recovery comparison for yeast particles.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000627
  exclusions:
  - target: Other routes of uptake
    reason: The adjacent records provide scope context. This assessment concerns particle
      uptake in Dictyostelium.
source:
  git_revision: 7e402480999c9b9c4c84ea345529395c84c12c67
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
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
  - path: app/dashboard/priority.html
    sha256: 837a12164f7d4f8294855cdd390e8360e40a7a86af35d3b05b28051ba9687ca6
    role: context
  - path: app/dashboard/priority.json
    sha256: a07486b3461f0b709c3ad5c7ab16cc2d48ce551d1d3a01e0c35c1c1b28743eca
    role: context
  - path: app/discussions/data.js
    sha256: e1bd2db3d7bbc4f86cccf408317d4c5c4df277d2e4ad664fe1bc9b0aec4bd807
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: f42798798f074ff9a63fb3864e991a990ede79a7f80e73deccd52415bfe18d30
    role: context
  - path: data/traits/physiology/endocytosis.yaml
    sha256: d600b7807bb86ec53f9e6f4ad94f8cdf2c558796b4aecccaefd9c86ea73b60c1
    role: context
  - path: data/traits/physiology/macropinocytosis.yaml
    sha256: 1d69eb8ba6c7bf500a42e5a98b13dab31d5cc88800d8faae038621ded884d633
    role: context
  - path: data/traits/physiology/myzocytosis.yaml
    sha256: d5801516e4b91ee269dc05307207dbdc136d76014ed0bdbdba460fe4a807392d
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: 930e7383840d17107e4da5aade25f77d0f331b122e5517c3e785aa6fc9ca85b1
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/phagocytosis/2026-10-05T204236Z-codex-dd00de.yaml
    sha256: 75d4ebda422efccc8298291474930f4e8ae1775c420a887fbcce8f97ecb13f19
    role: context
  - path: history/records/phagocytosis/2026-10-06T065052Z-codex-525d28.yaml
    sha256: 568d5e87eb6eb174e59e26ae808bd335e936637bb98bf42a39b57ff564235096
    role: context
  - path: history/records/phagocytosis/2026-12-14T094828Z-codex-76c9d8.yaml
    sha256: bcde4ac3af583c62b038c95cc26461727f933217f70d38c12dc88e74fe437ee2
    role: context
  - path: history/records/phagocytosis/2026-12-27T181323Z-codex-be2613.yaml
    sha256: 6d1dde0b2470ab47516e83d4e6ad874bed67036c21c7e4e879fa9cecce239d1b
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 1989f9494296b68ecdc0fe944ba1f9a09f7898e1fec8e9257f31d6effdf93b4b
    role: context
  - path: pages/category/ecology.html
    sha256: d0f75e443ecf81ab1bd1333417b9cab8f648daadc7d5d1361cdf6461eae175f6
    role: context
  - path: pages/category/environment.html
    sha256: 41abe65e4fe8fa694761fb3d89fe5d323c7e850cfb3c029297d5117a91d50c95
    role: context
  - path: pages/category/genomics.html
    sha256: 1f0f6f4615a20147a25ccd3194c5bfd1367ece382a5eb794af854b1d46b603b7
    role: context
  - path: pages/category/metabolism.html
    sha256: 9adaf5510f191f07372d9266cd1dcfe934c71039fb5d9641a2a237ba1d24b388
    role: context
  - path: pages/category/morphology.html
    sha256: 9710a4ca95c3e612f416df5dfcf18d6a6fe3edb740e06be595916243af9920be
    role: context
  - path: pages/category/observation.html
    sha256: 248ce4d8d8cf29105599f60e3c19a0843bf55c3820ad30b10d693fd449f071f7
    role: context
  - path: pages/category/other.html
    sha256: 86467fd610c12a47813e2dcd6ece122e45d5331b6a892e16da7dca581f55508a
    role: context
  - path: pages/category/physiology.html
    sha256: 9863bb5320c89b0f706da853a1b3d664dcaeecaba0e17230aad8fac52b4ecee8
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 6c17f400b4a2900709b650ed98e8227df850d3cf84acff6bcb128478f2540621
    role: context
  - path: pages/category/upper.html
    sha256: 527a80307f2181f0dd2a8aa15e49629fad1d9c9ba260b086328b803b781319cd
    role: context
  - path: pages/data/traits.json
    sha256: 9e030d0c57b9534cd58d23be09c4e53ce5c64f0b824c21ad857d93cee3fe8c7c
    role: context
  - path: pages/graph.html
    sha256: d920f4e4f2e0c0aed66f5558151af40581a417700c3c9c148c7062f018bf8dcb
    role: context
  - path: pages/index.html
    sha256: 86b4eca05b5aed97c2fb52571b6bd87d6ff201be9031197a403c1c5b4993a95e
    role: context
  - path: pages/map.html
    sha256: 79c6a03d3007acc44736054130a2842be5fa8687bcc3b62121b2239cbd5dae1b
    role: context
  - path: pages/sequence-map.html
    sha256: e34fedd6c337a247e4014ddf8fd99703191fb575a6e58ea1ce7b7ae92b833450
    role: context
  - path: pages/traits/physiology/phagocytosis.html
    sha256: 13dbb6addd1d23cf25a547a9c8b8e82416b907074000327d5eb0760fa2ec4cf6
    role: context
  - path: pages/umap.html
    sha256: 0e17e7050c8e4b2bfb3574d937f19461c75a7f41b80e3b6ed46ce6dbf2257272
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d7428d90623bb2ed016a9277a3934ac57a432afa852c465ea7410567fd5cc4e4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 1a2e4051c753ca60f75acb9212d77738cccbe72ee5506c438be682b7a092a785
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ae667a5d81a4eb1b6ff80d42dd26dd8b0535706fa07cfc2d390a4e60033249d9
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 942a745fb46e2e827900dc2e09c560fc317d09742098f2d6a47f32adfe13e263
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 3f3592d39b1d20aab54aacea8c692ab37b114347519caf3a0dfed9d7bbaf70fe
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 7bbcc8ebc470b70a2e207df27bde1a152e300055cc49766f01041f5293e2d36d
    role: context
  - path: research/endocytosis-causal-sources-2026-12-14.json
    sha256: 01e7d778ffed9e33642dce2e80546058934d1b67454e5f4ee57a6df14a5d2934
    role: context
  - path: research/macropinocytosis-causal-sources-2026-12-14.json
    sha256: 2373f4518ae9392876e1ff2eb8dd186283de2c6471176871cd1b9aaf2cacce64
    role: context
  - path: research/myzocytosis-conduit-sources-2026-12-27.json
    sha256: 4ee2c7913137ab06f05dd7d82091f269c89fbfaa45ebfca21a438116ef9d1bb9
    role: context
  - path: research/phagocytosis-causal-research-2026-12-14.md
    sha256: c9bb340722b91189879526ed9e2cf77a3ac93c31a32ad998d4458a68bd1bea92
    role: context
  - path: research/phagocytosis-causal-sources-2026-12-14.json
    sha256: ed3a1d7fed73fe99ec14364e4c46d056d4abad8cf2cc00811b2d1a16acd060e6
    role: context
  - path: research/phagocytosis-formins-research-2026-12-27.md
    sha256: 161069c390ed432bf81aadeb948148e78c4b9f46503473eb97affa060ec0caa2
    role: context
  - path: research/phagocytosis-formins-sources-2026-12-27.json
    sha256: 2f882ae8b20e01181153aebab3e81b0fb61c1ad165bdfa96e6399d5eb11c102f
    role: context
  - path: reviews/structured/20261214T074642Z-endocytosis-sla2-pip2-uptake/review.yaml
    sha256: 150d41bc13ca1c1732e31fd43d0078f2ef4f3acb4778be6716859b58bab37807
    role: context
  - path: reviews/structured/20261214T093150Z-macropinocytosis-forg-contributions/review.yaml
    sha256: 9a97aa1b6f4e06b2c1fcf14c62ea2d8972ae2674d0bf8fa2a3a17f3640c91099
    role: context
  - path: reviews/structured/20261214T101109Z-phagocytosis-forg-particle-engulfment/review.md
    sha256: 0af4c20cfae87bea047121975a5e1dc368e988cdfe53779e4158176aa9047927
    role: context
  - path: reviews/structured/20261214T101109Z-phagocytosis-forg-particle-engulfment/review.yaml
    sha256: 64938616b83f5a00161b44aa1e7e09d1bc4e3c4c2110eaa8286fc61155ad438d
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_phagocytosis_trait.py
    sha256: 33c234f98be3a1c73cf2aaf217fafd1156ff12cb9811dc6965333ccfe8096701
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_discussions_data.py
    sha256: 92eeb432fa95c7a2983a1e317da24db395735b256165e6a40515602b8985628c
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
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_endocytosis_trait.py
    sha256: 1c083f2998be3e08dc616eaca40c9ae94eff81c4ea1b547015e5e1dec941383f
    role: context
  - path: tests/test_add_macropinocytosis_trait.py
    sha256: 8b8983b1f90bddbf1d22dad36ec2d0f1f423c3cc9ddf0d5080fb7bab68f09b4e
    role: context
  - path: tests/test_add_phagocytosis_trait.py
    sha256: f733765f53d23dd93462e274f534e907dab9342ea26f49660c8b9683da575895
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_discussion_anchors.py
    sha256: 26a618102ca451ad7cdb3bbe0c52defdecb47e8b184d79f5916361d676bec5c7
    role: context
  - path: tests/test_audit_discussions_data.py
    sha256: e359ae8691dfc6284cc04d2320d6e76df03a35795e085e5914b7fa616dac26d3
    role: context
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_audit_predicate_domains.py
    sha256: b0caff744a3f15038264a208dc795c2f91696ccd53dc83c80b2ad54dbfcc4ab2
    role: context
  - path: tests/test_audit_proposals.py
    sha256: fc7fb118a67292f0efd707ec9cdc7bdcf9451789f96fb7caea0be0ac6634e462
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_curation_event.py
    sha256: 8cc01fdd5b6854da6d553f3da12cf5ee47cd8f7926da4154e2835901fa577714
    role: context
  - path: tests/test_discussions_deep_links.py
    sha256: 1c472d6f50561f0095d431e2910f92c80711e82c4b1b41c410d3a0b48dba29a6
    role: context
  - path: tests/test_ground_causal_nodes.py
    sha256: ffabd715356cac3873189ab2382678404bcbcb44152b63ad61117c27c4c5d1fd
    role: context
  - path: tests/test_ground_causal_predicates.py
    sha256: 2263b2ac30e309f775341ec0e7c527a4fb61dede0bdf96592aaafdc07f40bb16
    role: context
  - path: tests/test_pathway_context_links.py
    sha256: 31b54cd0dd1b484229938b8c6e96639850765c9cdadb4ac1b0dfc6ea1a7fbc4d
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
  - path: tests/test_qc_dashboard_artifacts.py
    sha256: 7fab998c66a53bf22f7ca5c1f8aef76cbc17be6a203f6d9ec7f26f06c842bf3d
    role: context
  - path: tests/test_readme_artifacts.py
    sha256: b9596dafa9cd2734e4c7436751f82817e5ec05ef93070f781b19995c33ee5b52
    role: context
  - path: tests/test_render_trait_pages.py
    sha256: e785b78484951c64f54b00021f200169ca1280b034e18dd687e3f1cac118807a
    role: context
  - path: tests/test_trait_priority.py
    sha256: e4012f337e86d8338aadc16b5bad10fb4bea5f7ffe5ee5acd81f7c4747e9e096
    role: context
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_verify_snippets.py
    sha256: b63833cef2b056d8d482edb2d918d37cb2149882205f7e799bf704ae326a88c5
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  target_id: traitmech:000627
  path: data/traits/physiology/phagocytosis.yaml
  label: phagocytosis
  ownership_note: Evaluate ForB and ForG contributions to particle uptake in Dictyostelium.
    Separate actin at the cup base from movement of closed phagosomes and from fluid
    uptake.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 638 uses. The only new row comes
    from the archived native Q54SP2 response.
  target_ids:
  - traitmech:000627
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The open discussion distinguishes particle uptake from movement after closure.
    All 1,073 other discussions are unchanged.
  target_ids:
  - traitmech:000627
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - traitmech:000627
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000627
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000627
  command: just validate data/traits/physiology/phagocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000627
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 450 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000627
  command: uv run --offline pytest -q --tb=short tests/test_add_phagocytosis_trait.py
    tests/test_add_endocytosis_trait.py tests/test_add_macropinocytosis_trait.py tests/test_discussions_deep_links.py
    tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py
    tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000627
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000627
  command: just validate-strict data/traits/physiology/phagocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 976 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000627
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events, and offline snippet verification.
  target_ids:
  - traitmech:000627
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected missing entry status and missing
    taxon identifier in separate trials.
  target_ids:
  - traitmech:000627
  command: Validate a trial record and check two invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Five new excerpts match the 2023 Results. The figure axes put elongation
    in S5D. The locus and length on supplementary page 2 agree with Q54SP2.
  target_ids:
  - traitmech:000627
  command: Check Results, captions, figures, appendix and native database entries
    against the proposed edges
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All five edges retain their endpoints, predicates, descriptions and evidence.
    Both protein rows are present and all five nodes are connected. The other 1,129
    records are unchanged.
  target_ids:
  - traitmech:000627
  command: Compare the embedded graph and both protein examples with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 976 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000627
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000627
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 115 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000627
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. The two failed assertions expect zero recommendations
    to combine records and a message to that effect. Both fail on the preceding revision
    as well.
  target_ids:
  - traitmech:000627
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the phagocytosis row changed. Its node and edge counts increased, with the
    new edge count reflected in the reason. The two assertions failed on the same
    lines for both revisions.
  target_ids:
  - traitmech:000627
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/phagocytosis.yaml
  locator: Definition, discussion of mediation and phagocytosis_forg_contribution
  accessed_at: '2026-12-27T18:20:14Z'
  support: supports
  summary: The graph preserves the engulfment endpoint. It adds two ForB contributions
    and an independent estimate of the ForG effect.
  snapshot_sha256: 930e7383840d17107e4da5aade25f77d0f331b122e5517c3e785aa6fc9ca85b1
- evidence_id: study
  kind: primary_source
  reference: DOI:10.1073/pnas.2220825120
  locator: Results on particle uptake, actin assembly and phagosome movement
  accessed_at: '2026-12-27T18:20:14Z'
  support: supports
  summary: The single ForB comparison was close to control. Loss of both formins gave
    the lowest uptake rate. The authors distinguish movement after closure.
  snapshot_sha256: 976f4088485ee490e615cb5bdc54e382338b9a7b2da39e7c0253bc4bd303d8ed
- evidence_id: rates
  kind: primary_source
  reference: DOI:10.1073/pnas.2220825120
  locator: Figure 2H and I
  accessed_at: '2026-12-27T18:20:14Z'
  support: supports
  summary: Panel H reports uptake rates with 8, 3, 5 and 6 independent experiments.
    I shows individual fields. Panel F measures a fluid marker.
  snapshot_sha256: a7c3ff82c6fab4952480f43757a7876f8b1f1acf994dca3cd31a5428a3415532
- evidence_id: cups
  kind: primary_source
  reference: DOI:10.1073/pnas.2220825120
  locator: Figure 4A–E
  accessed_at: '2026-12-27T18:20:14Z'
  support: supports
  summary: The base lies at zero on each contour in B. C counts cells with internalized
    particles. D counts cells with phagosomes at different stages of engulfment.
  snapshot_sha256: f9d62320f118f2b552d53e6de00153660ee7357db26130da09765591c87d3137
- evidence_id: supplement
  kind: primary_source
  reference: DOI:10.1073/pnas.2220825120
  locator: Appendix pages 2, 6, 12, 13 and 15
  accessed_at: '2026-12-27T18:20:14Z'
  support: supports
  summary: The locus and protein length identify the reference. S4D compares particle
    uptake after ForB recovery. S5D measures filament elongation. S7C plots selected
    profiles.
  snapshot_sha256: 5270e749647194feb0dc1237bf6ccd4d4779e1a788d6cb698390fa285efb22b2
- evidence_id: protein
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q54SP2.json
  locator: Q54SP2, entry 124 and sequence 1
  accessed_at: '2026-12-27T18:20:14Z'
  support: supports
  summary: The reviewed entry assigns forB to DDB_G0282297 in Dictyostelium discoideum
    and lists UP000002195. The separate query returned the same record.
  snapshot_sha256: 57ac3d7f50390472a4f056b5448da90c0175b9e8c5e9cb5d840eb246c24a4c3b
- evidence_id: earlier
  kind: primary_source
  reference: DOI:10.1073/pnas.1611024113
  locator: Results on uptake of yeast particles
  accessed_at: '2026-12-27T18:20:14Z'
  support: supports
  summary: The earlier study measured 55% of the control uptake rate in cells without
    ForG. Its growth comparison cannot show direct recovery of particle uptake.
  snapshot_sha256: 19e84337dcc9dc9815b085067111f6842159d381b8902651b54d5fe9f9bb11b8
- evidence_id: earlier-panel
  kind: primary_source
  reference: DOI:10.1073/pnas.1611024113
  locator: Figure 3E–G
  accessed_at: '2026-12-27T18:20:14Z'
  support: supports
  summary: Panel G reports four experiments with yeast particles. Panel F shows a
    different cargo.
  snapshot_sha256: 9ef7489b4f7c806cfb16ad28e38e89c498c2729bd3d12b617f7459b04c01dfff
- evidence_id: archive
  kind: record_content
  reference: research/phagocytosis-formins-sources-2026-12-27.json
  locator: Eleven source objects and five new excerpts
  accessed_at: '2026-12-27T18:20:14Z'
  support: supports
  summary: The inventory groups the supplementary data with the main paper and distinguishes
    the gene query from the accession response.
  snapshot_sha256: 2f882ae8b20e01181153aebab3e81b0fb61c1ad165bdfa96e6399d5eb11c102f
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261214T101109Z-phagocytosis-forg-particle-engulfment/review.yaml
  locator: Earlier assessment of ForG and engulfment
  accessed_at: '2026-12-27T18:20:14Z'
  support: supports
  summary: The prior graph kept isolated fragment activity separate from whole-cell
    uptake. This distinction still applies to ForB.
  snapshot_sha256: 64938616b83f5a00161b44aa1e7e09d1bc4e3c4c2110eaa8286fc61155ad438d
assessments:
- assessment_id: identity
  area: identity
  topic: Which cell displays phagocytosis?
  outcome: supported
  summary: The amoeba internalizes yeast particles. The record distinguishes this
    phenotype from bulk fluid uptake, growth and movement of internal cargo. The existing
    definition and canonical examples apply.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - record
  - study
  - rates
  - earlier-panel
- assessment_id: effect
  area: graph
  topic: What establishes a contribution from ForB?
  outcome: supported
  summary: The mean without ForB alone was 100.3% of the control. Cells lacking both
    proteins had a lower mean than cells lacking ForG alone. Recovery with full-length
    ForB in S4D supports the conditional effect. The comparison does not establish
    statistical equivalence or a universal requirement.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - record
  - study
  - rates
  - supplement
- assessment_id: assembly
  area: graph
  topic: What does the actin edge describe?
  outcome: supported
  summary: Bulk assembly and elongation support the activity of a purified fragment.
    The Results cite S5C for elongation. S5C counts filaments and S5D gives the rates.
    The graph leaves causal mediation through assembly open.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - study
  - supplement
  - record
- assessment_id: sampling
  area: evidence
  topic: Can a selected contour stand for a population uptake rate?
  outcome: supported
  summary: The authors could measure only cups that formed. They report difficulty
    finding cups in cells lacking both formins. The cell counts and fluorescence profiles
    complement the uptake measurements. Their denominators differ.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - cups
  - supplement
  - rates
- assessment_id: earlier-study
  area: evidence
  topic: Does the newer result support the original ForG contribution?
  outcome: supported
  summary: Both studies report reduced uptake in cells lacking ForG. Each estimate
    uses its own control. The recovery experiment in S4D concerns ForB in the absence
    of ForG.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - prior
  - earlier
  - earlier-panel
  - study
  - supplement
- assessment_id: reference
  area: grounding
  topic: How closely does the example match the experiment?
  outcome: supported
  summary: The reviewed Q54SP2 entry and study agree on locus and full-length size.
    Exact protein sequences in the experimental stocks remain open. Domain matches
    cannot identify the entire ForB protein. GO:0030041 and GO:0006911 remain process
    groundings.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - record
  - archive
  - protein
  - supplement
- assessment_id: provenance
  area: provenance
  topic: Which sources are independent?
  outcome: supported
  summary: The original figures and appendix are part of the 2023 publication. The
    2016 paper gives a separate comparison. The database query and the accession identify
    one reference. The earlier review retains the provenance for unchanged evidence.
  target_ids:
  - traitmech:000627
  evidence_ids:
  - archive
  - study
  - earlier
  - protein
  - prior
findings: []
actions: []
links:
- research/phagocytosis-formins-sources-2026-12-27.json
- research/phagocytosis-formins-research-2026-12-27.md
- history/records/phagocytosis/2026-12-27T181323Z-codex-be2613.yaml
- research/phagocytosis-causal-sources-2026-12-14.json
- research/phagocytosis-causal-research-2026-12-14.md
- research/macropinocytosis-causal-sources-2026-12-14.json
- research/endocytosis-causal-sources-2026-12-14.json
- data/traits/physiology/endocytosis.yaml
- data/traits/physiology/macropinocytosis.yaml
- reviews/structured/20261214T101109Z-phagocytosis-forg-particle-engulfment/review.yaml
- reviews/structured/20261214T093150Z-macropinocytosis-forg-contributions/review.yaml
- reviews/structured/20261214T074642Z-endocytosis-sla2-pip2-uptake/review.yaml
limitations:
- The curvature, timing and force of cup closure cannot be inferred from fixed profiles.
  The graph leaves the connection between filament assembly and uptake open.
- The review checked the indicated article passages, figures and supplementary pages.
  Original movies, raw data and exact stock sequences remain outside the evidence
  reviewed.
- Protein resolution used archived native entries. No live lookup was performed.
- The local product check skipped 122 entries without adapters. Both optional priority
  assertions also failed on the preceding revision.
tags:
- microbiology
- amoebae
- phagocytosis
```
