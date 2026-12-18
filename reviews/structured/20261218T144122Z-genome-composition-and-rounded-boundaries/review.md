# What genomic GC content measures

- Review: 20261218T144122Z-genome-composition-and-rounded-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T14:39:12Z
- Finished UTC: 2026-12-18T14:41:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

GC content is a percentage of genomic DNA. The numerator counts guanine and cytosine and the denominator counts all bases in the same genome. The number of base pairs, coding density and GC at a subset of sites are distinct measurements.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b68e8e376fae9dedb617bf53985b5531b5c36b15.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000127 | data/traits/genomics/gc_content.yaml | maintained | GC content |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000127 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000127 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000127 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000127 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000127 | The source check verified the ontology, 4 retained files and 9 excerpt occurrences for this record. |
| gc-interval-tests | passed | True | METPO:1000127 | The tests checked the three shared endpoints, the four examples, the historical graph migrations and the integrity of their successors. |
| candidate-science | passed | True | METPO:1000127 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | failed | False | METPO:1000127 | 3 verified in abstracts, 1 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | METPO:1000127 | 2 unresolved, 1 absent from abstracts, 1 verified in abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | passed | False | METPO:1000127 | 3 verified in abstracts, 1 absent from abstracts. The symbiont name and rounded percentage were checked in Table 1 of the full comparative review. The LL16 measurement and population association appear in the indexed abstracts. |

## Scientific And Domain Assessments

### The numerator and denominator

identity: supported. Targets: METPO:1000127.

GC content is calculated over the genome. The LL16 paper reports 35.4% GC and a separate genome size. Taxon 1360 identifies the subspecies named by the authors.

### How to read an endpoint

graph: supported. Targets: METPO:1000127.

The four direct subclasses have inclusive restrictions. The published 57.0 for Pantoea sp. symbiont A illustrates why a value at the precision shown in the table can satisfy both intermediate intervals.

### A population association

grounding: supported. Targets: METPO:1000127.

Hildebrand and colleagues report a correlation between synonymous and whole-genome GC content. Their interpretation of selection pertains to populations. No mechanism for the measured composition of LL16 follows from this comparison.

### Source coverage and record history

provenance: supported. Targets: METPO:1000127.

All 9 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 4 external files. External file counts are 4 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1093/femsre/fuw028; https://pmc-oa-opendata.s3.amazonaws.com/PMC5091035.1/PMC5091035.1.xml — Table 1, column headers | supports | Genome size, percentage GC and coding density occupy separate columns. The fourth column supplies the percentage of interest. |
| source-2 | doi:10.3390/microorganisms11041034; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, genome summary | supports | The authors assign dairy isolate LL16 to Lactococcus lactis subsp. lactis and report 35.4 percent GC for the sequenced genome. The number of base pairs is a separate quantity. |
| source-3 | source:uniprot:taxonomy-1360-json; https://rest.uniprot.org/taxonomy/1360.json — Taxon identifier and rank | context_only | Taxon 1360 is the subspecies Lactococcus lactis subsp. lactis. The name LL16 designates the dairy isolate in the paper. |
| source-4 | doi:10.1371/journal.pgen.1001107; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparative scope | supports | The authors compared synonymous polymorphisms across 149 bacterial species. They found that synonymous GC composition correlated with genomic GC composition. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000127, METPO:1000429, METPO:1000430, METPO:1000431, METPO:1000432 | supports | The four classes restrict the GC percentage. The formal limits are inclusive at 42.65%, 57.0% and 66.3%. The synonym for GC high uses a strict inequality at the last boundary. |

## Limits And Additional Notes

- The value for LL16 describes an isolate. The named taxon is a subspecies.
- A displayed percentage can be rounded. At 57.0% the formal definitions of both intermediate classes apply to the reported number.
- A correlation across species cannot identify the cause of a particular genome percentage.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T144122Z-genome-composition-and-rounded-boundaries
kind: record
repository: culturebotai/TraitMech
title: What genomic GC content measures
started_at: '2026-12-17T14:39:12Z'
finished_at: '2026-12-18T14:41:22Z'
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
summary: GC content is a percentage of genomic DNA. The numerator counts guanine and
  cytosine and the denominator counts all bases in the same genome. The number of
  base pairs, coding density and GC at a subset of sites are distinct measurements.
source:
  git_revision: b68e8e376fae9dedb617bf53985b5531b5c36b15
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/manage-identifiers/SKILL.md
    sha256: a5c5aaa10943ee6d15423a5878ed2189e4e0b28a5c6e09fda80ba299ab779ebb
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
    sha256: 777f47b8a5c49e1bf7277428a0e88bc28bac49776956f6927f54b358397e1233
    role: context
  - path: app/dashboard/priority.json
    sha256: 204e944f58b132ba8378d8fff3fd97630f4a1f83ac23077ec413feba777a7477
    role: context
  - path: app/discussions/data.js
    sha256: 6be134700e20415590d2fd09268d2aa62cf4bddf778d42a918372244b4a42d12
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/genomics/gc_content.yaml
    sha256: 65199d6ef0e359085ccc972afd90a9645fe51730e38eb8d284e63383e1f5a078
    role: target
  - path: data/traits/genomics/gc_high.yaml
    sha256: f9bc2978884137b24c8e185ed98478640f32b94791269e38c85acd5217354887
    role: context
  - path: data/traits/genomics/gc_low.yaml
    sha256: 25d8930454d0ffd63bff347407489d07c0c1b9867b6961bb75966f0a8ea09672
    role: context
  - path: data/traits/genomics/gc_mid1.yaml
    sha256: d380f75088788216556bf826991617c1671ffb2dd7146a40d8b44f7312142227
    role: context
  - path: data/traits/genomics/gc_mid2.yaml
    sha256: 97b9def68d0a3920ad59f01c79d7bf7c5e1a791a975c62aa0c24942aaa57dacf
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
  - path: history/infrastructure/pr664-adversarial-review/2026-09-06T171200Z-codex-3c8677.yaml
    sha256: 0f9e6e876c4253ad25767d9f195f373a376abd716f364ae0ab8c90362e0fd6cc
    role: context
  - path: history/records/gc_content/2026-12-18T140336Z-codex-91936e.yaml
    sha256: 12b5117fc731f1fd85a1bd00f9279e31b3d29a51237f8da1128f311e4a2c3949
    role: context
  - path: history/records/gc_low/2026-09-04T050000Z-codex-2acaab.yaml
    sha256: 6a0eb7c0c17e4520db6b8a9f2114234ef418b67a7db4f2e93b223049cc8b0c75
    role: context
  - path: history/records/gc_low/2026-09-04T234000Z-codex-183.yaml
    sha256: 9ae9943f7b0b4b6b2f566cd2be992ec39041e8ea8f64237cd5194d737e1112d9
    role: context
  - path: history/records/gc_low/2026-09-06T133000Z-codex-ea3882.yaml
    sha256: 5e72d2fdc5cacb1bc1b39be6164f15dbedbb3dea99b983be18ca4dbc774761ec
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: bee900335f4dc39943ed946a4a0248c8cbd23c4004c4219b1c1626c23f3a3a50
    role: context
  - path: pages/category/physiology.html
    sha256: 8351a2b738324f72e34d09f3d6bf44219d1d7fba3db0881a2dcb8f78cc9cc603
    role: context
  - path: pages/data/traits.json
    sha256: 1b9a043ec21819e0c7c98171547282b743d9ca4ca926fbb0aa64239ee6b14f66
    role: context
  - path: pages/traits/genomics/gc_content.html
    sha256: 18035ad195759ce37f5c37bdfd627f2d429200aab9335052eca51496c8749000
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 829736e34aee55f450d1b6d877653010ba1d5c538f2a950970f8c17bcbf55086
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 0032f86932e8e880cafc4ca0f7bd2f6be7177930882de8e1d4306075a6926c40
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 5e2ac83adc7636fcaae435308f798e9af8c2f93bcb91264b3b9b61f022242d4f
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 512968cf8e94a85f136511c9fa7448394623a7180f22477b83dcdaa8f44884b3
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 9b95dcd0c73bd71462aaf774df969d5f30e148345f9e99849186c5bb8015e313
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: cbd23f31710dfd206bd526d6cf5b7c56fdfb494a3b9b1b4b06f369cfa1ac30d4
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
    sha256: b6130c88f6002ab039e64f0376bbf39f705bc7f6abbc07bcfca3fc4aaae18be8
    role: context
  - path: research/cell_width-causal-research-2026-12-17.md
    sha256: 47f3c4c6456de5f0847b66d239ab90deb78c4491962df01292e824fa182b54c9
    role: context
  - path: research/cell_width-causal-sources-2026-12-17.json
    sha256: f12f9cd796107307e40a4924fffba54670bc6d07a3b9df50edaeab0d3e097614
    role: context
  - path: research/cell_width_small-causal-research-2026-12-17.md
    sha256: ba2a96180fd3fe6437a125d8838acc44576af7a66883d3955beeac2fdc171670
    role: context
  - path: research/cellulolysis-causal-research-2026-12-17.md
    sha256: 4e6874d6e37b86303228b05113ebfc52c4a40cd90cad98a0e65e4b7bbc03309d
    role: context
  - path: research/cellulolysis-causal-sources-2026-12-17.json
    sha256: 0369f9810d378cc4ae6b76f529d7562b638a160d632eb9dac1cc64b1c9bd0e0d
    role: context
  - path: research/gc_content-causal-research-2026-12-18.md
    sha256: d18a6e9c68c353552f25c46961ff0d5b9a9d6300f150b42687f4440186de3078
    role: context
  - path: research/gc_content-causal-sources-2026-12-18.json
    sha256: a5f195b221b6c3b6789d8c095722b6a2ee2737f2be2c1ae3aa62f2d5e01a4494
    role: context
  - path: research/traits/environment/facultative_oxygen_preference-deep-research-falcon.md
    sha256: 5f63089c9e11d9d531591d00f4fef65502bd987d5c681e703e24a489e6af115d
    role: context
  - path: research/traits/genomics/codon_usage_bias-deep-research-falcon.md
    sha256: c05bf0d39eaaef2b4c2c0e4f8ecf22ced69ff3e1ac1fb2753be370a6c8823ea0
    role: context
  - path: research/traits/genomics/gc_content-deep-research-falcon.md
    sha256: b59df6fa90c9ec9b6e747ee0fc9f7c34fb4895c33cfe575355fe34215da62bae
    role: context
  - path: research/traits/genomics/gc_high-deep-research-falcon.md
    sha256: 23be16c0bad4cceb49b082e5eb95baee64c42919919eaaf902369f00e5821f18
    role: context
  - path: research/traits/genomics/gc_low-deep-research-falcon.md
    sha256: 634c3bc142f879828dc4fb1599db383001274186d7adea5a5e56e4d20b376ee6
    role: context
  - path: research/traits/genomics/gc_mid1-deep-research-falcon.md
    sha256: c5576c0692fee9d339f2cb23a929c3359ca8e3d8c28ed91126d44f765ce192ad
    role: context
  - path: research/traits/genomics/gc_mid2-deep-research-falcon.md
    sha256: 4575b05d23c93a7d2d6ce83b15fe0a919589f39bdc1a4756e0e831a1417085b6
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
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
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
  - path: scripts/build_embedding_index.py
    sha256: d5ebf6612a04a67d74b2a245014a3624253d25f8d2b810e0b0ce528b7c851cd7
    role: context
  - path: scripts/connect_gc_low_graph_183.py
    sha256: 768499dbaea3113e578ae30bfa778a85482586e1e345362da92d5c376a987225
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
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_gc_low_graph_183.py
    sha256: de3cb5ec75ab3dee8ae79eee7ee1760ebc96568f163a0bc256a4be3068d7a3b5
    role: context
  - path: scripts/seed_from_metpo.py
    sha256: 0fb9c9f7ea6a8f137eecd5c319775b511c398dba6158c81b1fbfb94210f7d851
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
  - path: tests/graph_migration_snapshot.py
    sha256: d87d16a96b802c76a96e0c4077d95e4a093ccfcd5280cb55b8de9619a7f7c01b
    role: context
  - path: tests/test_backfill_canonical_examples_444.py
    sha256: 8ccc8714dc1480677ecedb4dcd2ffc84f66049209fd2d9829082bb48d5db2408
    role: context
  - path: tests/test_connect_gc_low_graph_183.py
    sha256: 2747b45e31a4bece6174a4c29ef7a01ae5ca44fd70be9976e18c67c81d0b0375
    role: context
  - path: tests/test_review_gc_low_graph_183.py
    sha256: 662c37b1fc3728df594dd722c99e1ebd4c0a6b692ddf69251d2035908e645274
    role: context
targets:
- kind: maintained
  path: data/traits/genomics/gc_content.yaml
  target_id: METPO:1000127
  label: GC content
  ownership_note: Check the genomic proportion of G and C bases and the distinction
    between measuring composition and explaining an evolutionary trend.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000127
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The earlier network assigned causes of genome composition to broad categories
      of change. The supporting studies address different populations and inferences.
      A numerical class does not establish any one of those explanations.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000127
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000127
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000127
  command: uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py
    inspect_genomegc_final_v1.py 0ce6090f45b5c6a7e8a9475c3e4fe466f2fdd6591540b5c89499038892b0304c
    genomegc v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000127
  command: uv run --offline python .temp/causal-20261210/verify_gc_rows_v138.py verify
    genomegc v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 4 retained files and 9 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000127
  command: uv run --offline python .temp/causal-20261210/verify_genomegc_composition_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: gc-interval-tests
  name: gc-interval-tests
  status: passed
  required: true
  summary: The tests checked the three shared endpoints, the four examples, the historical
    graph migrations and the integrity of their successors.
  target_ids:
  - METPO:1000127
  command: uv run --offline pytest -q --tb=short tests/test_connect_gc_low_graph_183.py
    tests/test_gc_content_intervals.py tests/test_review_gc_low_graph_183.py tests/test_backfill_canonical_examples_444.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - METPO:1000127
  command: uv run --offline python .temp/causal-20261210/check_gc_successors_v138.py
    genomegc check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 3 verified in abstracts, 1 unresolved. The original-source checks are recorded
    separately.
  target_ids:
  - METPO:1000127
  command: just verify-snippets --record .temp/causal-20261210/basecomp-record-draft.yaml
    --out .temp/causal-20261210/basecomp-live-snippets.tsv --delay 12
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 2 unresolved, 1 absent from abstracts, 1 verified in abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - METPO:1000127
  command: just verify-snippets --record .temp/causal-20261210/basecomp-record-draft.yaml
    --out .temp/causal-20261210/basecomp-live-snippets-v2.tsv --delay 22
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: passed
  required: false
  summary: 3 verified in abstracts, 1 absent from abstracts. The symbiont name and
    rounded percentage were checked in Table 1 of the full comparative review. The
    LL16 measurement and population association appear in the indexed abstracts.
  target_ids:
  - METPO:1000127
  command: just verify-snippets --record .temp/causal-20261210/basecomp-record-draft.yaml
    --out .temp/causal-20261210/basecomp-live-snippets-v3.tsv --delay 32
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: authority
  reference: doi:10.1093/femsre/fuw028
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5091035.1/PMC5091035.1.xml
    — Table 1, column headers
  accessed_at: '2026-12-18T14:01:45.199779Z'
  support: supports
  summary: Genome size, percentage GC and coding density occupy separate columns.
    The fourth column supplies the percentage of interest.
  snapshot_sha256: 8954685773fd540f86a4ee60075efa6306c2b6a9b8950f42933922de4b260d1e
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.3390/microorganisms11041034
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, genome
    summary
  accessed_at: '2026-12-18T14:01:45.199779Z'
  support: supports
  summary: The authors assign dairy isolate LL16 to Lactococcus lactis subsp. lactis
    and report 35.4 percent GC for the sequenced genome. The number of base pairs
    is a separate quantity.
  snapshot_sha256: 25b5c8ccf02653267eb33c60ce1acc9341ecefc512f4baefc4689301876a35df
- evidence_id: source-3
  kind: database
  reference: source:uniprot:taxonomy-1360-json
  locator: https://rest.uniprot.org/taxonomy/1360.json — Taxon identifier and rank
  accessed_at: '2026-12-18T14:01:45.199779Z'
  support: context_only
  summary: Taxon 1360 is the subspecies Lactococcus lactis subsp. lactis. The name
    LL16 designates the dairy isolate in the paper.
  snapshot_sha256: edafe8d908b3a375c72406b88628a37ac18fc02814e9990932cd818bb5a6414a
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1001107
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparative
    scope
  accessed_at: '2026-12-18T14:01:45.199779Z'
  support: supports
  summary: The authors compared synonymous polymorphisms across 149 bacterial species.
    They found that synonymous GC composition correlated with genomic GC composition.
  snapshot_sha256: b5f510631bc21dbfad715ea58a15e4d47e6d945d23ed6cf8efd2f8c6d5aec565
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000127, METPO:1000429, METPO:1000430, METPO:1000431,
    METPO:1000432
  accessed_at: '2026-12-18T14:01:45.199779Z'
  support: supports
  summary: The four classes restrict the GC percentage. The formal limits are inclusive
    at 42.65%, 57.0% and 66.3%. The synonym for GC high uses a strict inequality at
    the last boundary.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
assessments:
- assessment_id: composition
  area: identity
  topic: The numerator and denominator
  outcome: supported
  summary: GC content is calculated over the genome. The LL16 paper reports 35.4%
    GC and a separate genome size. Taxon 1360 identifies the subspecies named by the
    authors.
  target_ids:
  - METPO:1000127
  evidence_ids:
  - source-2
  - source-3
  - release-metpo
- assessment_id: classes
  area: graph
  topic: How to read an endpoint
  outcome: supported
  summary: The four direct subclasses have inclusive restrictions. The published 57.0
    for Pantoea sp. symbiont A illustrates why a value at the precision shown in the
    table can satisfy both intermediate intervals.
  target_ids:
  - METPO:1000127
  evidence_ids:
  - source-1
  - release-metpo
- assessment_id: population
  area: grounding
  topic: A population association
  outcome: supported
  summary: Hildebrand and colleagues report a correlation between synonymous and whole-genome
    GC content. Their interpretation of selection pertains to populations. No mechanism
    for the measured composition of LL16 follows from this comparison.
  target_ids:
  - METPO:1000127
  evidence_ids:
  - source-4
  - source-2
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 9 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 4 external files. External file counts are 4 locally imported
    with publication pending. Each record has its own event history and a linked source
    revision. The check compared generated pages and search entries with the written
    records.
  target_ids:
  - METPO:1000127
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - release-metpo
findings: []
actions: []
links:
- research/gc_content-causal-sources-2026-12-18.json
- research/gc_content-causal-research-2026-12-18.md
- history/records/gc_content/2026-12-18T140336Z-codex-91936e.yaml
limitations:
- The value for LL16 describes an isolate. The named taxon is a subspecies.
- A displayed percentage can be rounded. At 57.0% the formal definitions of both intermediate
  classes apply to the reported number.
- A correlation across species cannot identify the cause of a particular genome percentage.
tags:
- microbiology
- microbial-physiology
- gc_content
- primary-evidence
```
