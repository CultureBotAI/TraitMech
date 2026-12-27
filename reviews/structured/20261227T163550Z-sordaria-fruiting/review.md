# Which step in Sordaria fruiting requires SmtA-2?

- Review: 20261227T163550Z-sordaria-fruiting
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T16:26:35Z
- Finished UTC: 2026-12-27T16:35:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The strains lacking SmtA-2 produced young fruiting bodies. Mature structures and asci returned when the gene was restored. This supports a role in maturation. The mechanism linking that role to nuclear pairing remains open.

## Scope And Provenance

Review both new edges for Sordaria, its wild-type example and the limits of the proposed molecular interpretation.

Selection: The primary study distinguishes precursor formation from maturation. Genetic and developmental observations can be compared in the same species.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 55762cca59017c4e16b781249b59475028f24dbf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000614 | data/traits/physiology/primary_homothallism.yaml | maintained | primary homothallism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000614 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000614 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000614 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000614 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000614 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000614 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000614 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000614 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000614 | The UniProt audit reported no findings for 635 uses. |
| ground nodes | passed | True | traitmech:000614 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000614 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000614 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000614 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000614 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000614 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000614 | The existing open discussion distinguishes observed maturation from a proposed arrest after nuclear pairing. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000614 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000614 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000614 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000614 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000614 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000614 | All 402 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000614 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000614 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000614 | All 974 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000614 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000614 | The trial passed. The validator rejected a missing source reference, an invalid support value, a physical driver on a molecular graph and an unknown node type. |
| source check | passed | True | traitmech:000614 | Six excerpts match the archived PDF. I checked the Sordaria row in Figure 1, developmental stages in Figure 2, transcription in Figure 3 and the model in Figure 5. |
| rendered | passed | True | traitmech:000614 | All eight nodes and seven edges are connected. The graph distinguishes maturation from early development. The MatA example and the four earlier protein contributions are unchanged. |
| taxonomy | passed | True | traitmech:000614 | All 974 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000614 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000614 | All 133 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000614 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000614 | Both versions give the same 20 recommendations for pH and salinity traits. Only the primary homothallism row changed. It crossed the edge-count threshold and now lists the absence of synonyms as its only reason for attention. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which observation bears on primary homothallism?

scope: supported. Targets: traitmech:000614.

The wild type can complete sexual development without a partner and carries determinants of both mating types at one locus. These findings address a different question from the parentage of individual spores.

### Which step depends on SmtA-2 in the study?

graph: supported. Targets: traitmech:000614.

Development began in both strains lacking the gene. Subsequent maturation failed. Restoration in the single mutant recovered mature structures. The first edge captures the contribution to maturation. The second places it within the self-fertile route.

### What was the experimental unit?

evidence: supported. Targets: traitmech:000614.

The columns show representative structures from separate genotypes. They cannot identify a transition probability for a particular precursor or measure germination of the resulting spores.

### What remains uncertain about the arrest?

consistency: supported. Targets: traitmech:000614.

RNA abundance alone fails to explain fertility. The proposed release from nuclear arrest is a model. Neither pairing nor direct transcriptional control follows from the developmental images.

### Which strain did the authors score as wild type?

provenance: supported. Targets: traitmech:000614.

The study reports S48977. The taxon is resolved at species rank and the example excludes the mutant phenotypes. Original collection history remains open.

### How are protein assignments separated?

graph: supported. Targets: traitmech:000614.

The prior branches remain specific to their lineages. The PPF domain and locus designation distinguish MAT1-1-2 in this study. The graph retains a reviewed descriptive label and makes no transfer of an Aspergillus accession to Sordaria.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/primary_homothallism.yaml; Self-fertile sexual development and the Sordaria branch | supports | The new branch shows the contribution of SMTA-2 to perithecium development. Maturation forms part of the route to fertility in this fungus. The other two organisms retain their own paths. |
| locus | DOI:10.1128/EC.00019-10; Page 895 and Figure 1, Sordaria row | supports | The locus includes genes corresponding to both mating types. SmtA-2 is MAT1-1-2. The authors distinguish it from the similarly named HMG and alpha-domain genes. |
| control | DOI:10.1128/EC.00019-10; Pages 895–896 and Figure 2, wild type | supports | The authors identify S48977 as their wild type. They describe self-fertility and show the older fruiting body with asci. The control supports an example at species rank. |
| stages | DOI:10.1128/EC.00019-10; Page 897 and Figure 2 on page 898 | supports | Both sterile strains show immature fruiting bodies. Mature perithecia and asci appear in the wild type, both fertile single mutants and the restored strain. The panels give no estimate of the proportion that matured. |
| signal | DOI:10.1128/EC.00019-10; Page 898 and Figure 3A and B on page 899 | supports | The direction of the ppg2 difference from the wild type reverses between two strains. The strain with much more RNA remained sterile. This excludes a simple account in which high RNA abundance ensures fruiting. |
| model | DOI:10.1128/EC.00019-10; Page 901 discussion and Figure 5 on page 902 | context_only | The authors propose that a mating protein releases a block in development after nuclear pairing. The evidence leaves hyphal fusion and the need for two functions in one nucleus as alternative explanations of failed complementation. |
| ontology | obo:go/releases/2026-07-26/extensions/go-plus.ofn; GO:0120165 and GO:0120166 | supports | The development term covers progression to maturity. Formation of a precursor is a separate process that still occurred in the sterile strains. |
| taxonomy | obo:ncbitaxon/2026-07-12/ncbitaxon.owl; NCBITaxon:5147 | supports | This current species entry in the pinned taxonomy has the label Sordaria macrospora. The strain identifier stays in the evidence note. |
| reference | UniProtKB:C8VAU1; Entry 79, sequence 1, taxon 227321 | context_only | The retained MatA example belongs to the Aspergillus reference proteome UP000000560. The Sordaria determinant has a separate label and no protein example. |
| prior | reviews/structured/20261216T144238Z-primary-homothallism-resident-determinants/review.yaml; Earlier review of the two existing branches | context_only | The earlier comparison covers Phaffia and Aspergillus and identifies Sordaria as a separate lineage. Its two control examples and four protein contributions remain intact. |

## Limits And Additional Notes

- The Sordaria images show representative fields. They do not give a germination rate, the ancestry of single spores or the provenance of S48977 before the study.
- Direct control of nuclear pairing and the role of each transcript remain open. No individual protein accession was assigned to SmtA-2.
- The original study supplied the single new developmental comparison. No new inspection of Figure 4, associated raw data or supplementary experiments. The previous assessments of the two other fungi remain separate.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.
- A specific Sordaria protein accession remains unverified. The original library status of each source is retained.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T163550Z-sordaria-fruiting
kind: record
repository: CultureBotAI/TraitMech
title: Which step in Sordaria fruiting requires SmtA-2?
started_at: '2026-12-27T16:26:35Z'
finished_at: '2026-12-27T16:35:50Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the developmental images, RNA results and
    proposed model with the graph and checked the taxon and ontology records.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The strains lacking SmtA-2 produced young fruiting bodies. Mature structures
  and asci returned when the gene was restored. This supports a role in maturation.
  The mechanism linking that role to nuclear pairing remains open.
scope:
  description: Review both new edges for Sordaria, its wild-type example and the limits
    of the proposed molecular interpretation.
  selection: The primary study distinguishes precursor formation from maturation.
    Genetic and developmental observations can be compared in the same species.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000614
  exclusions:
  - target: A new review of all primary experiments in Phaffia and Aspergillus
    reason: The existing branches and MatA example were checked for preservation.
      The new evidence concerns Sordaria.
source:
  git_revision: 55762cca59017c4e16b781249b59475028f24dbf
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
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
    sha256: e4edb8fae17bc30f2dcac99c6c091344298c15ba8b29e3f14e0708d4698c05dc
    role: context
  - path: app/discussions/data.js
    sha256: e00e224f08fcc797f907455a63e00318723f3a56e932ae9a6fe1dfc653d5492a
    role: context
  - path: conf/causal_graph_audit_baseline.tsv
    sha256: ab9b75d0ea655a87588d2125cca22ad99f2109128103dcc2ccedadd0554563d5
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 6f5c2f6336af2eb13df04dee42c0ba603dae75809b2772318b6fef42b0c5219a
    role: context
  - path: data/traits/physiology/homothallism.yaml
    sha256: c9efcbf7fbc470987c5abbd811cf9292e4f5b7d49542f57cc43ce25be8856abb
    role: context
  - path: data/traits/physiology/mating_type_switching.yaml
    sha256: a03cf6e05c0ce9144e25510925d21ff4a2e64ecda196983383bb9af36949e2d8
    role: context
  - path: data/traits/physiology/primary_homothallism.yaml
    sha256: e1d6e339661fd8b643dadbf8bb8aeb3f1ff77f0d47bb56b3f89850cd348cd8ec
    role: target
  - path: data/traits/physiology/unisexual_reproduction.yaml
    sha256: 51c053214b9014d75f30a1e9ab9a9dd96df2bfcac472666686a06a0e85c5a411
    role: context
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/homothallism/2026-10-05T012553Z-codex-d0c991.yaml
    sha256: 10a917e9e095a57d5036be2020710e930e17235a11980de03e8514ce86b889a0
    role: context
  - path: history/records/primary_homothallism/2026-10-05T055323Z-codex-7ef1df.yaml
    sha256: 31e2b20a887e6ec635e39d651f114255444957de5e4957a5caa1b194c5d9e021
    role: context
  - path: history/records/primary_homothallism/2026-12-16T135631Z-codex-460f8f.yaml
    sha256: b001f36731a4705739863435153084da587998e652e29a2b5f9ac7d2e2a0bcd2
    role: context
  - path: history/records/primary_homothallism/2026-12-27T162927Z-codex-64d8d8.yaml
    sha256: 73aef0777990be417e7337a55fca08fd5e7352a243571dc8a2b6432c646740e8
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 7b67920c32bb1f555f156f16b912f223ce1d5012a5ab87853e994a269e9d1646
    role: context
  - path: pages/category/ecology.html
    sha256: ac7673aae95748de203d7c3f0dba6c0e34321e77c858631679e77f811fbbbfeb
    role: context
  - path: pages/category/environment.html
    sha256: 8580e0e42e4c3730d5b43a61847fde6bb1219248b1cb50d6a509e622db7daf1f
    role: context
  - path: pages/category/genomics.html
    sha256: 960fbcc65a4706989862ea82b1ee9be846c9f822998ce8aed74439691f02b9c1
    role: context
  - path: pages/category/metabolism.html
    sha256: 005d3e734a293373ea8bba93c3e7e65b5eac8a1b6c3d2d031771eea0686e090a
    role: context
  - path: pages/category/morphology.html
    sha256: ad80ff0132a0d6362b68bab13a390aafd44dc0d9c7dcec579d9c1386e14ffd18
    role: context
  - path: pages/category/observation.html
    sha256: aa14fcc71b32a5d270b37a099de04a41ad9c59549e044fcb0234f0f827247dd8
    role: context
  - path: pages/category/other.html
    sha256: 7777fa8caa7427b7b6d0ffb741f3f85d0ce64f00793ded92923c99cc6f3a9aff
    role: context
  - path: pages/category/physiology.html
    sha256: 775bd92dabb284fb27c136e251fe0651c201d77743af00f5b0f5e9061777b0a7
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 961e57c6680e2b43c5a017a0d9aed89a90e2727154fb1408fcb6acb889a995dc
    role: context
  - path: pages/category/upper.html
    sha256: 3b9eeedaf4c025b8afe0b9e444b07bb04c8af3677f3a5a24ff0f936a2ad45077
    role: context
  - path: pages/data/traits.json
    sha256: 1b718a3ebb444895f82b8ff801c9412187b7f20931646e8e2cb310b9144c4f8d
    role: context
  - path: pages/graph.html
    sha256: 9975b44f2c35a1c44766c63ae1d27ed5f0af075e51aba8cae0696a4aa933478f
    role: context
  - path: pages/index.html
    sha256: 093f3bae9e1bee680a933e8cf530bd7a197df4dce61433f7630547801d15657d
    role: context
  - path: pages/map.html
    sha256: 2b6a57bac9ebe54e010e5b9475c174915a4aa1e24f5915b027d10be6d7aaf1b6
    role: context
  - path: pages/sequence-map.html
    sha256: 06226640cd13a136d0ccf2ab09bb33d8b03d155f5698b07cd74646948eba6a23
    role: context
  - path: pages/traits/physiology/primary_homothallism.html
    sha256: a26b8cb338efd0104061083d4c0883a9da540b056cc80dc7d77f22db2da97128
    role: context
  - path: pages/umap.html
    sha256: 47dcac4815f802bd4a76d76828545a8288293451265f97faefae5c54b3da6b08
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 28f96a0a6e9e34582aa9c244a6fc17eac69db8658d2f5d053ccf2b7968f309c1
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: fe5cf4e19e33fc7e501e5fbf01741378151f33ba6e46c56e496d7132058959e8
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: f05e8e0980eb0d6c86332a68577e1839dcff3accfc27cabcb4197de033e38dfe
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: d7f7e005f1fa2dab35a5febef64bfbb7aa2b7542a31b5fa4dc977e1bb84e2cc8
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 47622eafef82f5ba47e10d78172993a31cec66135965acba0de2aedb8616a7b8
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c2579da8c4d5356cd19fdfb0845b7c80076c7dfc6ef19d6e23a592f3d02eae05
    role: context
  - path: research/mating_type_switching-causal-research-2026-12-15.md
    sha256: dd382d789b418464e21b1c2aef302e5e54c61895be36397fd65795f9008a7f20
    role: context
  - path: research/mating_type_switching-causal-sources-2026-12-15.json
    sha256: a716e56b6440d3b0ec1be1be8542950975f3ff266e6575999f3da71cb43b3837
    role: context
  - path: research/primary_homothallism-causal-research-2026-12-16.md
    sha256: 86f966989d1c56e23f9b8543cadb46d36eba13fd0f73b85f72bb515043dd85f9
    role: context
  - path: research/primary_homothallism-causal-sources-2026-12-16.json
    sha256: efd648dec207288eb97d36c12cfa9dcf94f6e75711493138496732ffe198ea7b
    role: context
  - path: research/primary_homothallism-fruiting-research-2026-12-27.md
    sha256: a0b8cd4429b0b4dd286dd93bec424bb2faa5156356d6f04af8a2182c24f23d5c
    role: context
  - path: research/primary_homothallism-fruiting-sources-2026-12-27.json
    sha256: 2656f54668ce9cbfb4ded22b61616973d3c19253b8c3ea28b1b5893590545927
    role: context
  - path: research/traits/morphology/carotenoid_pigmentation-deep-research-falcon.md
    sha256: 6b94d49b98f63fa704ef7e1b8804e8081e2a74e7bec1bf0b9bb9b83dee9ba4b0
    role: context
  - path: research/traits/morphology/pink_pigmented-deep-research-falcon.md
    sha256: b96e0a4c72caaf483ebe898cff0f826ca8142f75ab344a939d3369ab81dcbfb0
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: reviews/structured/20261216T144238Z-primary-homothallism-resident-determinants/review.yaml
    sha256: 6fb81305ffe1061973f18dcc4727b830fdae59931fbd21884b9101ffdb79c80f
    role: context
  - path: reviews/structured/20261226T223720Z-saprobic-fungi-fruiting-and-parentage/review.yaml
    sha256: 67c6d2a8b66b0a67cc112ad4eb56926344fb0ee73dbda547279851187eab194a
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_homothallism_trait.py
    sha256: 55ca1485df9740901e4dbb53824e1dc42389929fdd43bb2914bdd2983bcc05b9
    role: context
  - path: scripts/add_pathway_context_links.py
    sha256: 4e9ba44d2306f5d0f86b39fb8f59fc6be5cd200767854dd2987a32b39252fc24
    role: context
  - path: scripts/add_primary_homothallism_trait.py
    sha256: 15b06acbcce1337c76de4458c56c58d3c4ae731129f71edf44667989916a6141
    role: context
  - path: scripts/audit_canonical_examples.py
    sha256: 3b334e4ec3a5ee2b1c8af589354d400a8ae7c3fbc0d66f574b74345546147701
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
  - path: scripts/curate_knowledge_gaps.py
    sha256: 9e0fb7e01a901d84189a28f1912a2552f28d2da8733c113589e4947359d48c73
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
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
  - path: scripts/verify_snippets.py
    sha256: 721c1c5f5ef975c0f12c156fe2826dca5c2da109d6813175bb013b0512f94c1a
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
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_homothallism_trait.py
    sha256: 44dca62d729a68304bec2de85d1e50a2e6c0c7c69c780840568d5423833d74e9
    role: context
  - path: tests/test_add_primary_homothallism_trait.py
    sha256: 9c70f30db07bd6737b5f640db3f4aaee2a22fd9240ff2ab451ff4c16477eca67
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
  target_id: traitmech:000614
  path: data/traits/physiology/primary_homothallism.yaml
  label: primary homothallism
  ownership_note: Assess development from young fruiting bodies to fertile perithecia
    in Sordaria. Keep the source of compatibility distinct from unisexual reproduction
    and separate the observed arrest from a transcriptional model.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 635 uses.
  target_ids:
  - traitmech:000614
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The existing open discussion distinguishes observed maturation from a proposed
    arrest after nuclear pairing. All 1,073 other discussions are unchanged.
  target_ids:
  - traitmech:000614
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000614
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
  - traitmech:000614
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
  - traitmech:000614
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000614
  command: just validate data/traits/physiology/primary_homothallism.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000614
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 402 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000614
  command: uv run --offline pytest -q --tb=short tests/test_add_primary_homothallism_trait.py
    tests/test_add_homothallism_trait.py tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py
    tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000614
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000614
  command: just validate-strict data/traits/physiology/primary_homothallism.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 974 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000614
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
  - traitmech:000614
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected a missing source reference, an
    invalid support value, a physical driver on a molecular graph and an unknown node
    type.
  target_ids:
  - traitmech:000614
  command: Validate a trial record and check four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Six excerpts match the archived PDF. I checked the Sordaria row in Figure
    1, developmental stages in Figure 2, transcription in Figure 3 and the model in
    Figure 5.
  target_ids:
  - traitmech:000614
  command: Check Klix et al., pages 895 through 899 and 901 through 902, against the
    curated evidence
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All eight nodes and seven edges are connected. The graph distinguishes
    maturation from early development. The MatA example and the four earlier protein
    contributions are unchanged.
  target_ids:
  - traitmech:000614
  command: Compare the graph, examples and discussion in the rendered page with the
    source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 974 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000614
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000614
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 133 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000614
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
  - traitmech:000614
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the primary homothallism row changed. It crossed the edge-count threshold
    and now lists the absence of synonyms as its only reason for attention. The two
    assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000614
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/primary_homothallism.yaml
  locator: Self-fertile sexual development and the Sordaria branch
  accessed_at: '2026-12-27T16:35:50Z'
  support: supports
  summary: The new branch shows the contribution of SMTA-2 to perithecium development.
    Maturation forms part of the route to fertility in this fungus. The other two
    organisms retain their own paths.
  snapshot_sha256: e1d6e339661fd8b643dadbf8bb8aeb3f1ff77f0d47bb56b3f89850cd348cd8ec
- evidence_id: locus
  kind: primary_source
  reference: DOI:10.1128/EC.00019-10
  locator: Page 895 and Figure 1, Sordaria row
  accessed_at: '2026-12-27T16:35:50Z'
  support: supports
  summary: The locus includes genes corresponding to both mating types. SmtA-2 is
    MAT1-1-2. The authors distinguish it from the similarly named HMG and alpha-domain
    genes.
  snapshot_sha256: 915e8daadb7e9aa0c8ee70ed7d4e8f48879825d546fd68245933b076c82d882f
- evidence_id: control
  kind: primary_source
  reference: DOI:10.1128/EC.00019-10
  locator: Pages 895–896 and Figure 2, wild type
  accessed_at: '2026-12-27T16:35:50Z'
  support: supports
  summary: The authors identify S48977 as their wild type. They describe self-fertility
    and show the older fruiting body with asci. The control supports an example at
    species rank.
  snapshot_sha256: 915e8daadb7e9aa0c8ee70ed7d4e8f48879825d546fd68245933b076c82d882f
- evidence_id: stages
  kind: primary_source
  reference: DOI:10.1128/EC.00019-10
  locator: Page 897 and Figure 2 on page 898
  accessed_at: '2026-12-27T16:35:50Z'
  support: supports
  summary: Both sterile strains show immature fruiting bodies. Mature perithecia and
    asci appear in the wild type, both fertile single mutants and the restored strain.
    The panels give no estimate of the proportion that matured.
  snapshot_sha256: 915e8daadb7e9aa0c8ee70ed7d4e8f48879825d546fd68245933b076c82d882f
- evidence_id: signal
  kind: primary_source
  reference: DOI:10.1128/EC.00019-10
  locator: Page 898 and Figure 3A and B on page 899
  accessed_at: '2026-12-27T16:35:50Z'
  support: supports
  summary: The direction of the ppg2 difference from the wild type reverses between
    two strains. The strain with much more RNA remained sterile. This excludes a simple
    account in which high RNA abundance ensures fruiting.
  snapshot_sha256: 915e8daadb7e9aa0c8ee70ed7d4e8f48879825d546fd68245933b076c82d882f
- evidence_id: model
  kind: primary_source
  reference: DOI:10.1128/EC.00019-10
  locator: Page 901 discussion and Figure 5 on page 902
  accessed_at: '2026-12-27T16:35:50Z'
  support: context_only
  summary: The authors propose that a mating protein releases a block in development
    after nuclear pairing. The evidence leaves hyphal fusion and the need for two
    functions in one nucleus as alternative explanations of failed complementation.
  snapshot_sha256: 915e8daadb7e9aa0c8ee70ed7d4e8f48879825d546fd68245933b076c82d882f
- evidence_id: ontology
  kind: database
  reference: obo:go/releases/2026-07-26/extensions/go-plus.ofn
  locator: GO:0120165 and GO:0120166
  accessed_at: '2026-12-27T16:35:50Z'
  support: supports
  summary: The development term covers progression to maturity. Formation of a precursor
    is a separate process that still occurred in the sterile strains.
  snapshot_sha256: 018a7ef0a5bd1c0767abc3d71b413264a25be7579533daf5349f739cd9a122cd
- evidence_id: taxonomy
  kind: database
  reference: obo:ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: NCBITaxon:5147
  accessed_at: '2026-12-27T16:35:50Z'
  support: supports
  summary: This current species entry in the pinned taxonomy has the label Sordaria
    macrospora. The strain identifier stays in the evidence note.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: reference
  kind: database
  reference: UniProtKB:C8VAU1
  locator: Entry 79, sequence 1, taxon 227321
  accessed_at: '2026-12-27T16:35:50Z'
  support: context_only
  summary: The retained MatA example belongs to the Aspergillus reference proteome
    UP000000560. The Sordaria determinant has a separate label and no protein example.
  snapshot_sha256: ca4cf37bad01aa402904c65b273445f4291cc19f7ba4b72a9b6dd266b248e3b7
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261216T144238Z-primary-homothallism-resident-determinants/review.yaml
  locator: Earlier review of the two existing branches
  accessed_at: '2026-12-27T16:35:50Z'
  support: context_only
  summary: The earlier comparison covers Phaffia and Aspergillus and identifies Sordaria
    as a separate lineage. Its two control examples and four protein contributions
    remain intact.
  snapshot_sha256: 6fb81305ffe1061973f18dcc4727b830fdae59931fbd21884b9101ffdb79c80f
assessments:
- assessment_id: scope
  area: scope
  topic: Which observation bears on primary homothallism?
  outcome: supported
  summary: The wild type can complete sexual development without a partner and carries
    determinants of both mating types at one locus. These findings address a different
    question from the parentage of individual spores.
  target_ids:
  - traitmech:000614
  evidence_ids:
  - record
  - locus
  - control
- assessment_id: stage
  area: graph
  topic: Which step depends on SmtA-2 in the study?
  outcome: supported
  summary: Development began in both strains lacking the gene. Subsequent maturation
    failed. Restoration in the single mutant recovered mature structures. The first
    edge captures the contribution to maturation. The second places it within the
    self-fertile route.
  target_ids:
  - traitmech:000614
  evidence_ids:
  - record
  - stages
  - ontology
- assessment_id: interpretation
  area: evidence
  topic: What was the experimental unit?
  outcome: supported
  summary: The columns show representative structures from separate genotypes. They
    cannot identify a transition probability for a particular precursor or measure
    germination of the resulting spores.
  target_ids:
  - traitmech:000614
  evidence_ids:
  - control
  - stages
- assessment_id: limits
  area: consistency
  topic: What remains uncertain about the arrest?
  outcome: supported
  summary: RNA abundance alone fails to explain fertility. The proposed release from
    nuclear arrest is a model. Neither pairing nor direct transcriptional control
    follows from the developmental images.
  target_ids:
  - traitmech:000614
  evidence_ids:
  - stages
  - signal
  - model
- assessment_id: source
  area: provenance
  topic: Which strain did the authors score as wild type?
  outcome: supported
  summary: The study reports S48977. The taxon is resolved at species rank and the
    example excludes the mutant phenotypes. Original collection history remains open.
  target_ids:
  - traitmech:000614
  evidence_ids:
  - control
  - taxonomy
- assessment_id: separation
  area: graph
  topic: How are protein assignments separated?
  outcome: supported
  summary: The prior branches remain specific to their lineages. The PPF domain and
    locus designation distinguish MAT1-1-2 in this study. The graph retains a reviewed
    descriptive label and makes no transfer of an Aspergillus accession to Sordaria.
  target_ids:
  - traitmech:000614
  evidence_ids:
  - locus
  - reference
  - prior
findings: []
actions: []
links:
- research/primary_homothallism-fruiting-sources-2026-12-27.json
- research/primary_homothallism-fruiting-research-2026-12-27.md
- history/records/primary_homothallism/2026-12-27T162927Z-codex-64d8d8.yaml
- research/primary_homothallism-causal-sources-2026-12-16.json
- research/primary_homothallism-causal-research-2026-12-16.md
- data/traits/physiology/homothallism.yaml
- reviews/structured/20261216T144238Z-primary-homothallism-resident-determinants/review.yaml
- reviews/structured/20261226T223720Z-saprobic-fungi-fruiting-and-parentage/review.yaml
limitations:
- The Sordaria images show representative fields. They do not give a germination rate,
  the ancestry of single spores or the provenance of S48977 before the study.
- Direct control of nuclear pairing and the role of each transcript remain open. No
  individual protein accession was assigned to SmtA-2.
- The original study supplied the single new developmental comparison. No new inspection
  of Figure 4, associated raw data or supplementary experiments. The previous assessments
  of the two other fungi remain separate.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
- A specific Sordaria protein accession remains unverified. The original library status
  of each source is retained.
tags:
- microbiology
- fungi
- primary-homothallism
```
