# Which sugars do the starch enzymes release?

- Review: 20261217T164523Z-starch-fragments-and-terminal-glucose
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T03:29:56Z
- Finished UTC: 2026-12-17T16:45:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

An alpha-amylase can split a long chain and leave short glucans. In Bacteroides thetaiotaomicron, a second enzyme can remove glucose from the ends of short chains after import.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 98eca2bd2a198577276a1c5d3fb98a60522cd8b2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000115 | data/traits/metabolism/starch_degradation.yaml | maintained | starch degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000115 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000115 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000115 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000115 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000115 | The source check verified 15 retained files and 14 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000115 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000115 | The live reference check passed for UniProtKB:P06278, UniProtKB:Q8A1G3, UniProtKB:G8JZS4. |
| live-abstract-attempt-1 | failed | False | traitmech:000115 | 14 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | traitmech:000115 | 14 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | traitmech:000115 | 14 unresolved. The plate, kinetic table and anomer comparison were checked in the original articles. The CAZy citation supplies classification context. The live abstract service returned timeouts, HTTP 503, HTTP 500, HTTP 504 and gateway timeouts across 3 attempts. The final check left 8 references unresolved. The retained sources provide the evidence for the excerpts. |

## Scientific And Domain Assessments

### What the starch assay can resolve

identity: supported. Targets: traitmech:000115.

The enzymology review and the starch utilization study supply the substrate context. The assay with a Bacillus preparation measures starch loss. A database classification and a bibliographic record cannot resolve the product mixture.

### What the Bacillus protein represents

grounding: supported. Targets: traitmech:000115.

The genome paper identifies an organism. The preparation is assigned to a species and enzyme class. P06278 supplies a reviewed example of that activity. Neither source establishes the sequence of the commercial material.

### What identifies the fragments

graph: supported. Targets: traitmech:000115.

The Bacillus experiment uses a nine-unit chain. A separate comparison with the Bacteroides ovatus enzyme identifies maltose and longer products. The control lanes in Figure 2 distinguish the effects of substrate accessibility.

### Which activities occur in the same strain

grounding: supported. Targets: traitmech:000115.

The accessibility and binding tests separate SusG catalysis from the principal binding activity. The VPI-5482 study identifies SusB by locus and protein accession. Both reviewed entries name the same strain.

### What makes SusB an inverting glucoamylase

graph: supported. Targets: traitmech:000115.

Table IV ranks maltotriose first among the short glucans tested. The glucose determinations and the analysis of the initial anomer are distinct measurements. Figure 1 reports the latter for a model glucoside.

### Source coverage and record history

provenance: supported. Targets: traitmech:000115.

All 14 excerpt occurrences matched the retained sources. The manifest covers 15 files, with 9 awaiting receipt verification, 6 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1021/bp060057a; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Opening sentence, substrate and preparation | supports | The authors assayed soluble starch with a commercial alpha-amylase preparation attributed to Bacillus licheniformis. The prior quotation matches the abstract. |
| source-2 | source:uniprot:p06278-json; https://rest.uniprot.org/uniprotkb/P06278.json — Reviewed record, gene and sequence | context_only | The record gives amyS with synonym amyL and links to X03236. The sequence version remains 1 at entry version 175. |
| source-3 | doi:10.1016/s0168-1656(01)00407-2; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, products and enzyme families | supports | The quoted passage concerns industrial applications. The authors also discuss the alpha-amylase family as one family of starch converting enzymes. |
| source-4 | doi:10.1016/j.febslet.2013.12.032; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, series of short glucans | supports | The protein preferentially cleaved the nine-unit substrate. The two major products had three and six glucose units. |
| source-5 | doi:10.1007/s00018-023-04812-w; https://pmc.ncbi.nlm.nih.gov/articles/PMC10540511/ — Figure 2 legend and adjoining results | supports | The authors report that BoGH13ASus releases maltose and longer sugars from accessible starch, without detectable glucose in this comparison. The same enzyme did not break down intact granular potato starch. |
| source-6 | source:pmc:10540511-18-2023-4812-fig2-html-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3ccb/11072045/0afcb713566e/18_2023_4812_Fig2_HTML.jpg — Lower panel, PS and PS# | context_only | The PS# lane with enzyme has multiple bands, including one level with G2. They are absent in its paired control. The two PS lanes lack a comparable ladder. A clear G1 band is not apparent for PS# with enzyme. |
| source-7 | doi:10.1074/jbc.m806115200; https://pmc.ncbi.nlm.nih.gov/articles/PMC2662298/ — Abstract and results, Table IV | supports | SusB belongs to the Bacteroides thetaiotaomicron starch utilization system. The authors compared hydrolysis across a series of maltooligosaccharides and reported the highest specificity constant in that series for maltotriose. |
| source-8 | doi:10.1074/jbc.m806115200; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, anomeric form | context_only | The abstract reports an inverting reaction for the Bacteroides thetaiotaomicron enzyme. The same work reports the product and kinetic assays in the full paper. |
| source-9 | doi:10.1128/jb.181.23.7206-7211.1999; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Activity and accessibility | supports | The authors conclude that SusG contributes to starch hydrolysis at the surface. Protease accessibility supports that location. |
| source-10 | source:uniprot:q8a1g3-json; https://rest.uniprot.org/uniprotkb/Q8A1G3.json — Organism and gene | context_only | The reviewed entry identifies SusG at BT_3698 of Bacteroides thetaiotaomicron VPI-5482. The reference proteome and taxon agree with the distinct SusB entry. |
| source-11 | doi:10.1093/nar/gkt1178; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, classification scope | context_only | The database relates sequence families to structural and functional information on enzymes that act on carbohydrates. |
| source-12 | doi:10.1186/gb-2004-5-10-r77; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC545597/fullTextXML — Background and polysaccharide degradation | context_only | The genome paper reports industrial use of Bacillus licheniformis and discusses the predicted contribution of amylase and glucosidase to starch degradation in the sequenced strain. |
| source-13 | doi:10.1016/0003-9861(73)90117-3; https://api.crossref.org/works/10.1016/0003-9861(73)90117-3 — Title and DOI | context_only | The title identifies an extracellular enzyme of the target species. |
| source-14 | doi:10.1128/mbio.01506-24; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11633381/fullTextXML — Rechecked source in the present assessment | supports | The authors identify strain VPI-5482 and name bt_3703 and AAO78808.1. Their substrate comparison supports exo activity. The introductory pathway overview includes another periplasmic enzyme. SusB is not the only possible route. |
| source-15 | source:uniprot:G8JZS4-json; https://rest.uniprot.org/uniprotkb/G8JZS4.json — Rechecked source in the present assessment | context_only | The reviewed entry G8JZS4 identifies SusB in Bacteroides thetaiotaomicron VPI-5482. It links to AAO78808.1 and carries EC 3.2.1.3. P71094 is a secondary identifier. The caution concerns the older alpha-glucosidase attribution. |

## Limits And Additional Notes

- A commercial enzyme from Bacillus licheniformis does not establish which reference sequence the preparation contained.
- The Bacteroides ovatus comparison depends on accessibility of the starch granule. The authors report no detectable breakdown of granular potato starch under the conditions tested.
- The initial glucose configuration was determined with a model substrate. Additional enzymes contribute to starch use in whole cells.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T164523Z-starch-fragments-and-terminal-glucose
kind: record
repository: culturebotai/TraitMech
title: Which sugars do the starch enzymes release?
started_at: '2026-12-17T03:29:56Z'
finished_at: '2026-12-17T16:45:23Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: An alpha-amylase can split a long chain and leave short glucans. In Bacteroides
  thetaiotaomicron, a second enzyme can remove glucose from the ends of short chains
  after import.
source:
  git_revision: 98eca2bd2a198577276a1c5d3fb98a60522cd8b2
  state: git_commit
  inputs:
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
    sha256: faba33c228a1e3829fe0dbb39352a24a06a8b40a6748143534f011ae6c3bc5bd
    role: context
  - path: app/dashboard/priority.json
    sha256: 930e174bfa1fbb47d644ceeb10d2978e17e701a62f4e1c2ba24afd92114a5899
    role: context
  - path: app/discussions/data.js
    sha256: b80bccf80f55fc13e66cafccdf965572c3128df2add95093adc68bb781f26024
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/biopolymer_degradation.yaml
    sha256: b5e921fe276ac3dc831267fcc021e7e1d5a88c3fdaeffccd1700cfb2fb43b2e9
    role: context
  - path: data/traits/metabolism/starch_degradation.yaml
    sha256: 3ed9ddcfc7fd4eede0adc9bf7012bb50ac165f7a66e6f2ace595bc89acda96ab
    role: target
  - path: data/traits/metabolism/xylan_degradation.yaml
    sha256: e93433b736794c748aaaceb0e0322eb0d421ed51954e844a9038e3179502a24d
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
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
  - path: history/infrastructure/backfill_canonical_examples_444/2026-12-17T152248Z-codex-e9681c.yaml
    sha256: 3daa007b02022839b79d04a6e38ed78bda839e6c6d71b4ac2756c723b602bf6b
    role: context
  - path: history/records/starch_degradation/2026-12-17T153432Z-codex-bed149.yaml
    sha256: f86477d11f70660a78887489c236d2a3a5c02246620df19ed541a7f091817390
    role: context
  - path: history/records/xylan_degradation/2026-08-26T091530Z-codex-733d39.yaml
    sha256: 9b4ff762b0c8245c00509dc9cde589aa8b4b18b3bccee6a0e35f9b3e2a742092
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: e62eca40f292d5d04ea3cd10867134305d3502f6241e1f8ec0c022535163ce86
    role: context
  - path: pages/category/physiology.html
    sha256: f603af90c40c129c7fcfe53398af852b9cabc5e56b6cd21540a0d671d8be6fe3
    role: context
  - path: pages/data/traits.json
    sha256: 76afda7de554ce2bc28a6d7df2c3f5c35076798a4777be770c8f408ae48e0879
    role: context
  - path: pages/traits/metabolism/starch_degradation.html
    sha256: 4614579030a77d80f90808175950c1bd88d2f888f4ed72fa187949820e19a8b1
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 4875e5c347309d00de9677a15dde2018ddd3331d6458da46a15b81d2b641614c
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 36c5029c44675c829c130b78b85191e959610f92b7c17933e8dda1a133480427
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a6d039cfee75282a30ae1c3bab39018540cec03cdf3b0afa1f4d34e88f8bd1c6
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 5abee419d82ddad92f6a43ae1d221d3aa41aed31906fd9ac5cd4ddd639e551d0
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: d55f1e2ad43f7627b411e7cb1f0fc55df6b63840ba74a67fdbd1099e3d6764cb
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 5de849dec2af8b022a9c0d4b73d74f40a571f26c1c0b852e89465510f8da10ba
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 422caca5e405c81c92732cedebf3ec653e2325352982e3fc783c25e791f9a1b9
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: dae42b2f36833255169facfd352f4b3161d096ae30e1a9953d898b2027772962
    role: context
  - path: research/alpha_glucosidase_activity-causal-sources-2026-12-13.json
    sha256: 5af2332773b240c544f72a1429aea6d1e3a022a9a037ad778203133d435e8d31
    role: context
  - path: research/starch_degradation-causal-research-2026-12-17.md
    sha256: 7828b4dae945bc8336be7958f6ec902ab6127507474120538314fc2f6ec55eac
    role: context
  - path: research/starch_degradation-causal-sources-2026-12-17.json
    sha256: 809a9979ec1694178810394cf24a3d28bc114bf40602d6df18afe9de907846ec
    role: context
  - path: research/traits/metabolism/biopolymer_degradation-deep-research-falcon.md
    sha256: 1176a9ec1d56849c655e4c14ae3d159bdca9b1f013aefea20f976bfa474a005c
    role: context
  - path: research/traits/metabolism/cellulolysis-deep-research-codex.md
    sha256: aaceaf88c5a6e4be31e0c67ef0d06bc0adfb4718cd394d11974c9afc6505fd1f
    role: context
  - path: research/traits/metabolism/cellulolysis-deep-research-falcon.md
    sha256: 3a0efac818030dfc8d47176be71fbcb393cc257da4f6cdd9ad5cdba28dfd534a
    role: context
  - path: research/traits/metabolism/lignin_degradation-deep-research-falcon.md
    sha256: 6175a1f3fd53b8a262307c38d1c7d2464756de7def9f76a8fcbd1c180375437f
    role: context
  - path: research/traits/metabolism/starch_degradation-deep-research-falcon.md
    sha256: 70705c733a038b6e150573486f7fbbed05182f5b6fc256100aadf890a7160ef5
    role: context
  - path: research/traits/metabolism/xylan_degradation-deep-research-falcon.md
    sha256: ec113659a273d8c050e75549cfbbf0084d0d5761e1e3977bc3542f20ebdd453e
    role: context
  - path: research/traits/physiology/chemoorganoheterotrophic-deep-research-falcon.md
    sha256: 199ee4c9ac7b6daaf3d1d1febdc1305eab59a2a45c5db4d81345bd07de078db9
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
  - path: reviews/structured/20261024T025000Z-cycle3-stage5-remediated-records-review/review.yaml
    sha256: e5a486426c0e12e65be815867ce7eb2a06e6f5604967b5124d0ea5ba1e33df1c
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
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_faprotax_metabolic_traits.py
    sha256: 125eed0d037f7bec9299c9aae2d8b04b0f799739e44c51379809269f56b5aa66
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/backfill_canonical_examples_444.py
    sha256: 4725eff3656bacc93bf520fee5855aed1b6738b7b71f3fa56423ae06a8020522
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/restore_substituted_citations.py
    sha256: 5447850371d2017ff5038f48b5c0f6df8c314652d06f7f69100493da6ffcabce
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
  - path: tests/test_backfill_canonical_examples_444.py
    sha256: 8ccc8714dc1480677ecedb4dcd2ffc84f66049209fd2d9829082bb48d5db2408
    role: context
targets:
- kind: maintained
  path: data/traits/metabolism/starch_degradation.yaml
  target_id: traitmech:000115
  label: starch degradation
  ownership_note: Check measured products of starch hydrolysis, distinguish endo and
    exo activities and test the link between the cited protein and species.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000115
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: Hydrolysis does not by itself demonstrate conversion of every branch to
      glucose or growth on starch as a sole carbon source.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000115
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000115
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000115
  command: uv run --offline python .temp/causal-20261210/inspect_polysaccharides_final_v1.py
    polysaccharides v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000115
  command: uv run --offline python .temp/causal-20261210/verify_polysaccharides_products_v1.py
    polysaccharides v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 15 retained files and 14 excerpt occurrences
    for this record.
  target_ids:
  - traitmech:000115
  command: uv run --offline python .temp/causal-20261210/verify_polysaccharides_hydrolases_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - traitmech:000115
  command: uv run --offline python .temp/causal-20261210/check_polysaccharides_candidates_v1.py
    polysaccharides check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P06278, UniProtKB:Q8A1G3,
    UniProtKB:G8JZS4.
  target_ids:
  - traitmech:000115
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/amypoly-canary-v2 --out .temp/causal-20261210/amypoly-canary-uniprot-v2.tsv
    --accession P06278 --accession Q8A1G3 --accession G8JZS4
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 14 unresolved. The original-source checks are recorded separately.
  target_ids:
  - traitmech:000115
  command: just verify-snippets --record .temp/causal-20261210/amypoly-record-draft-v2.yaml
    --out .temp/causal-20261210/amypoly-revised-live-snippets.tsv --delay 58
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 14 unresolved. The original-source checks are recorded separately.
  target_ids:
  - traitmech:000115
  command: just verify-snippets --record .temp/causal-20261210/amypoly-record-draft-v2.yaml
    --out .temp/causal-20261210/amypoly-revised-live-snippets-v2.tsv --delay 130
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 14 unresolved. The plate, kinetic table and anomer comparison were checked
    in the original articles. The CAZy citation supplies classification context. The
    live abstract service returned timeouts, HTTP 503, HTTP 500, HTTP 504 and gateway
    timeouts across 3 attempts. The final check left 8 references unresolved. The
    retained sources provide the evidence for the excerpts.
  target_ids:
  - traitmech:000115
  command: just verify-snippets --record .temp/causal-20261210/amypoly-record-draft-v2.yaml
    --out .temp/causal-20261210/amypoly-revised-live-snippets-v3.tsv --delay 202
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1021/bp060057a
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Opening sentence,
    substrate and preparation
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The authors assayed soluble starch with a commercial alpha-amylase preparation
    attributed to Bacillus licheniformis. The prior quotation matches the abstract.
  snapshot_sha256: 4024de98eb001a7f543427d20d311aa20f6c4c01b8a58d5412b3ae9b0cf637a4
- evidence_id: source-2
  kind: database
  reference: source:uniprot:p06278-json
  locator: https://rest.uniprot.org/uniprotkb/P06278.json — Reviewed record, gene
    and sequence
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The record gives amyS with synonym amyL and links to X03236. The sequence
    version remains 1 at entry version 175.
  snapshot_sha256: 87be77955609e57f5d4df751176dd9b00b37a9417fe9a904a50cb0fb31e95bfa
- evidence_id: source-3
  kind: authority
  reference: doi:10.1016/s0168-1656(01)00407-2
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, products
    and enzyme families
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The quoted passage concerns industrial applications. The authors also discuss
    the alpha-amylase family as one family of starch converting enzymes.
  snapshot_sha256: 581db3fd84d58c7d10d3fee9d96087c5b5757dce448692a8d5c93d5035c027c7
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1016/j.febslet.2013.12.032
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, series
    of short glucans
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The protein preferentially cleaved the nine-unit substrate. The two major
    products had three and six glucose units.
  snapshot_sha256: 6f346766ff5804e6be127b50d3859fc7aa5775a4c5570bc55618f6d441c2e3be
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1007/s00018-023-04812-w
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC10540511/ — Figure 2 legend and
    adjoining results
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The authors report that BoGH13ASus releases maltose and longer sugars from
    accessible starch, without detectable glucose in this comparison. The same enzyme
    did not break down intact granular potato starch.
  snapshot_sha256: 92fa4ec29a62111d6889ef42dc9a2f72a9fc79f519a1bd363e14053951505952
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:10540511-18-2023-4812-fig2-html-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/3ccb/11072045/0afcb713566e/18_2023_4812_Fig2_HTML.jpg
    — Lower panel, PS and PS#
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The PS# lane with enzyme has multiple bands, including one level with G2.
    They are absent in its paired control. The two PS lanes lack a comparable ladder.
    A clear G1 band is not apparent for PS# with enzyme.
  snapshot_sha256: 2919ba210c81f9b218520f9f76013530b36ea16d7a6c6d378cf5fa9f261d33e2
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1074/jbc.m806115200
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2662298/ — Abstract and results,
    Table IV
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: SusB belongs to the Bacteroides thetaiotaomicron starch utilization system.
    The authors compared hydrolysis across a series of maltooligosaccharides and reported
    the highest specificity constant in that series for maltotriose.
  snapshot_sha256: 4c07ff280e0e9b151d3a0ec42c948a349a4c2d0dff15c4dea9b1fd5af42f850e
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1074/jbc.m806115200
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, anomeric
    form
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The abstract reports an inverting reaction for the Bacteroides thetaiotaomicron
    enzyme. The same work reports the product and kinetic assays in the full paper.
  snapshot_sha256: 59bec83f77c1e789683f5bd45295b708475cc564d71f0308488165d27316ecb6
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1128/jb.181.23.7206-7211.1999
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Activity and
    accessibility
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The authors conclude that SusG contributes to starch hydrolysis at the
    surface. Protease accessibility supports that location.
  snapshot_sha256: 8de00860c7162fca36a7c71997733d6e8f99e1522a231265a69203588f087ef1
- evidence_id: source-10
  kind: database
  reference: source:uniprot:q8a1g3-json
  locator: https://rest.uniprot.org/uniprotkb/Q8A1G3.json — Organism and gene
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The reviewed entry identifies SusG at BT_3698 of Bacteroides thetaiotaomicron
    VPI-5482. The reference proteome and taxon agree with the distinct SusB entry.
  snapshot_sha256: bb6963871848e25908b259faa47cdb2061dc5190314d436f2563002720acdf4c
- evidence_id: source-11
  kind: database
  reference: doi:10.1093/nar/gkt1178
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, classification
    scope
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The database relates sequence families to structural and functional information
    on enzymes that act on carbohydrates.
  snapshot_sha256: 758b7f916970c8d3c2110627fa0a1e8eae59dce95650c387436d69bf7d312d50
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1186/gb-2004-5-10-r77
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC545597/fullTextXML
    — Background and polysaccharide degradation
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The genome paper reports industrial use of Bacillus licheniformis and discusses
    the predicted contribution of amylase and glucosidase to starch degradation in
    the sequenced strain.
  snapshot_sha256: 861235e9877d16c3253bd48303973b2197d6aa711011d21cb77135c039052815
- evidence_id: source-13
  kind: database
  reference: doi:10.1016/0003-9861(73)90117-3
  locator: https://api.crossref.org/works/10.1016/0003-9861(73)90117-3 — Title and
    DOI
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The title identifies an extracellular enzyme of the target species.
  snapshot_sha256: c3e037012394c1962e923d0d6388c042d6992753590926d1b8278750aeae855f
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1128/mbio.01506-24
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11633381/fullTextXML
    — Rechecked source in the present assessment
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: supports
  summary: The authors identify strain VPI-5482 and name bt_3703 and AAO78808.1. Their
    substrate comparison supports exo activity. The introductory pathway overview
    includes another periplasmic enzyme. SusB is not the only possible route.
  snapshot_sha256: a685419972310a32bf31d00443fa1b736405d9468020fa16e37515993297f881
- evidence_id: source-15
  kind: database
  reference: source:uniprot:G8JZS4-json
  locator: https://rest.uniprot.org/uniprotkb/G8JZS4.json — Rechecked source in the
    present assessment
  accessed_at: '2026-12-17T15:31:50.277774Z'
  support: context_only
  summary: The reviewed entry G8JZS4 identifies SusB in Bacteroides thetaiotaomicron
    VPI-5482. It links to AAO78808.1 and carries EC 3.2.1.3. P71094 is a secondary
    identifier. The caution concerns the older alpha-glucosidase attribution.
  snapshot_sha256: 4f28260f2299adbdebd888700261080cc3185ea8979d1bcc861080ca3effe811
assessments:
- assessment_id: substrate
  area: identity
  topic: What the starch assay can resolve
  outcome: supported
  summary: The enzymology review and the starch utilization study supply the substrate
    context. The assay with a Bacillus preparation measures starch loss. A database
    classification and a bibliographic record cannot resolve the product mixture.
  target_ids:
  - traitmech:000115
  evidence_ids:
  - source-3
  - source-1
  - source-11
  - source-13
  - source-14
- assessment_id: amylase
  area: grounding
  topic: What the Bacillus protein represents
  outcome: supported
  summary: The genome paper identifies an organism. The preparation is assigned to
    a species and enzyme class. P06278 supplies a reviewed example of that activity.
    Neither source establishes the sequence of the commercial material.
  target_ids:
  - traitmech:000115
  evidence_ids:
  - source-12
  - source-1
  - source-2
- assessment_id: fragments
  area: graph
  topic: What identifies the fragments
  outcome: supported
  summary: The Bacillus experiment uses a nine-unit chain. A separate comparison with
    the Bacteroides ovatus enzyme identifies maltose and longer products. The control
    lanes in Figure 2 distinguish the effects of substrate accessibility.
  target_ids:
  - traitmech:000115
  evidence_ids:
  - source-4
  - source-5
  - source-6
- assessment_id: compartments
  area: grounding
  topic: Which activities occur in the same strain
  outcome: supported
  summary: The accessibility and binding tests separate SusG catalysis from the principal
    binding activity. The VPI-5482 study identifies SusB by locus and protein accession.
    Both reviewed entries name the same strain.
  target_ids:
  - traitmech:000115
  evidence_ids:
  - source-10
  - source-9
  - source-14
  - source-15
- assessment_id: terminal
  area: graph
  topic: What makes SusB an inverting glucoamylase
  outcome: supported
  summary: Table IV ranks maltotriose first among the short glucans tested. The glucose
    determinations and the analysis of the initial anomer are distinct measurements.
    Figure 1 reports the latter for a model glucoside.
  target_ids:
  - traitmech:000115
  evidence_ids:
  - source-7
  - source-8
  - source-14
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 14 excerpt occurrences matched the retained sources. The manifest covers
    15 files, with 9 awaiting receipt verification, 6 locally imported with publication
    pending. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000115
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-14
  - source-15
findings: []
actions: []
links:
- research/starch_degradation-causal-sources-2026-12-17.json
- research/starch_degradation-causal-research-2026-12-17.md
- history/records/starch_degradation/2026-12-17T153432Z-codex-bed149.yaml
limitations:
- A commercial enzyme from Bacillus licheniformis does not establish which reference
  sequence the preparation contained.
- The Bacteroides ovatus comparison depends on accessibility of the starch granule.
  The authors report no detectable breakdown of granular potato starch under the conditions
  tested.
- The initial glucose configuration was determined with a model substrate. Additional
  enzymes contribute to starch use in whole cells.
tags:
- microbiology
- microbial-physiology
- starch_degradation
- primary-evidence
```
