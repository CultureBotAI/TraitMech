# Two observations distinguish four bacterial flagellar arrangements

- Review: 20261219T104707Z-flagellum-number-and-position-in-four-bacterial-species
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-18T04:10:01Z
- Finished UTC: 2026-12-19T10:47:07Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The graph compares bacterial arrangements. Number and position jointly describe the pattern. One group of flagella can contain several filaments, and one distribution can occupy both poles.

## Scope And Provenance

Flagellar morphology, graph nodes and edges, associated evidence, added examples, history and generated pages.

Selection: The assessment covers each graph assertion for this record. It checks the text of pre-existing canonical examples for preservation only.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5bc782cac0b146b56621d409ec66c3ef6124cd7d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000056 | data/traits/morphology/flagellar_arrangement.yaml | maintained | flagellar arrangement |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000056 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000056 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000056 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000056 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000056 | The source check verified the ontology, 6 retained files and 11 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000056 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | passed | False | traitmech:000056 | 9 verified in abstracts, 2 absent from abstracts. Nine passages matched the indexed abstracts. The two descriptions of placement along the cell body matched the discussion in the archived Bacillus subtilis manuscript. |

## Scientific And Domain Assessments

### Distinguish number, grouping and position

identity: supported. Targets: traitmech:000056.

The review defines patterns by number and location. The four local forms are children of the same record, while the METPO release uses a different set of parent relations.

### Compare one flagellum with one tuft

graph: supported. Targets: traitmech:000056.

A single flagellum in Caulobacter soli and a polar tuft in Jannaschia rubra both occupy polar sites. The number of filaments distinguishes them.

### Recognize a tuft at each end

graph: supported. Targets: traitmech:000056.

The report on Spirillum winogradskyi specifies bipolar tufts. The local meaning of amphitrichous admits this example. The corresponding METPO term requires one flagellum per end.

### Check the extent of the flagellar distribution

graph: supported. Targets: traitmech:000056.

The Bacillus subtilis study describes several attachment sites along the length of the cell. Peritrichous does not require random positions.

### Preserve the local class identities

grounding: supported. Targets: traitmech:000056.

The release review records overlapping concepts. Their wording and hierarchy differ. The graph keeps the local identifiers and records the external definitions for comparison.

### Source coverage and record history

provenance: supported. Targets: traitmech:000056.

The 11 passages used in this assessment matched the original sources. The manifest covers the pinned ontology and 6 external files. External file counts are 6 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1093/femsre/fuv034; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=26195616&amp;retmode=xml — Abstract, opening sentence and fourth sentence | supports | The review distinguishes flagellum number from position and describes patterns visible at the cell surface. It treats their molecular basis as incompletely understood. |
| source-2 | doi:10.1099/ijsem.0.004264; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=32525471&amp;retmode=xml — Abstract, opening sentence and closing type strain designation | supports | The authors describe a single polar flagellum in the soil isolate Ji-3-8, the type strain of Caulobacter soli. |
| source-3 | doi:10.1099/ijs.0.63412-0; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=15774638&amp;retmode=xml — Abstract, description of motility and last sentence | supports | The authors describe a tuft of polar flagella in the marine rod Jannaschia rubra and identify 4SM3 as the type strain. |
| source-4 | doi:10.1099/ijs.0.009605-0; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=19625415&amp;retmode=xml — Abstract, cell morphology and proposal of the species name | supports | The original description specifies bipolar tufts in Spirillum winogradskyi D-427. Its designation DSM 12756 also appears in the species entry in NCBI Taxonomy. |
| source-5 | doi:10.1111/mmi.12103; https://pmc-oa-opendata.s3.amazonaws.com/PMC3538361.1/PMC3538361.1.xml — Author manuscript NIHMS423500, summary and Figure 7C with accompanying results and Discussion, opening paragraph and account of wild type spacing | supports | Locations of individual basal bodies mark where flagella insert. The study reports a mean near 26 basal bodies per cell. Fewer occur at the poles than a random placement model predicts. The authors use peritrichous for multiple flagella along the length of the rod. Basal bodies show regular spacing and symmetry around midcell. |
| source-6 | source:ncbi:taxonomy-flagellar-pattern-studies-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=2708539,282197,307497,1423,968,1141890&amp;retmode=xml — Taxon 1423, 282197, 307497, 2708539, ScientificName and Rank | context_only | NCBI Taxonomy places Bacillus subtilis (1423), Jannaschia rubra (282197), Spirillum winogradskyi (307497), and Caulobacter soli (2708539) at species rank. This lookup covers the named species only. Other examples in the record fall outside this particular check. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1007005 | supports | METPO:1007005 describes a pattern of flagella. The local record uses two observations to describe that pattern, the number of flagella and their positions. |
| release-pato | PATO releases/2025-05-14/pato.obo; pato.obo — PATO:0000070, PATO:0000140 | supports | The amount and position terms describe separate observations. A count alone cannot locate the flagella. |
| release-go | GO releases/2026-07-26; go.obo — GO:0009288, GO:0009425, GO:0009986, GO:0044780, GO:0044781, GO:0060187 | supports | The release distinguishes the whole flagellum, the basal body, and the cell pole. The GO terms do not imply a number or distribution of flagella. |

## Limits And Additional Notes

- The observation of a tuft does not provide an exact count.
- The observations concern four bacterial species. They do not test a shared mechanism across all bacteria or establish where archaeal motility structures occur.
- The review covers the graph and its cited observations. Previously listed canonical examples remain unchanged and their separate publications were outside this assessment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T104707Z-flagellum-number-and-position-in-four-bacterial-species
kind: record
repository: culturebotai/TraitMech
title: Two observations distinguish four bacterial flagellar arrangements
started_at: '2026-12-18T04:10:01Z'
finished_at: '2026-12-19T10:47:07Z'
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
summary: The graph compares bacterial arrangements. Number and position jointly describe
  the pattern. One group of flagella can contain several filaments, and one distribution
  can occupy both poles.
source:
  git_revision: 5bc782cac0b146b56621d409ec66c3ef6124cd7d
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
    sha256: fe87766f884ba1f9a578b3927f887a2537405055415e3aebd49e69f53702e9b1
    role: context
  - path: app/dashboard/priority.json
    sha256: 9e97158de76285159ef95f889b485555b1723480340d2fe2285aeb74b3d6fe37
    role: context
  - path: app/discussions/data.js
    sha256: a05b41b9da1c73b32fa8811449949f1325af4a8818279405ee7b038f619a57aa
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/amphitrichous.yaml
    sha256: 29b496a9570829b5178c374fb6b50592a7608e01ffaf28f46539fbdd13dc451c
    role: context
  - path: data/traits/morphology/flagellar_arrangement.yaml
    sha256: 6dbdcdcf8caacce7885e602860d3074072a65fb00f36908225a173ba18577110
    role: target
  - path: data/traits/morphology/lophotrichous.yaml
    sha256: cc1cbfd47dbd65bc080a2f929e7a6d899f000f503fb571ce72e40c4cd823d5b4
    role: context
  - path: data/traits/morphology/monotrichous.yaml
    sha256: e894b58e452bdf849cce5dca6237bbe07b2d9c78d78329124049fe3b4ee345e3
    role: context
  - path: data/traits/morphology/peritrichous.yaml
    sha256: f35de8d784d7978784117884d9ebb08090cc43590e8de44c61923f0ad0114207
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
  - path: history/records/flagellar_arrangement/2026-12-19T095927Z-codex-d709ac.yaml
    sha256: d8412fc859d086c95a4898328691aca787a04d1524cdf770847e432a0e90499b
    role: context
  - path: history/records/lophotrichous/2026-10-03T171052Z-codex-36850a.yaml
    sha256: bec4159e42699365c856f410355dce8b95c17c735db054cb65c0b74914025f26
    role: context
  - path: history/records/lophotrichous/2026-10-03T173240Z-codex-b39371.yaml
    sha256: 5c3ec062aed6a6f11c4b7b01ad09f6a08537c3ecbccbf327aa4f158ac0c5e546
    role: context
  - path: history/records/peritrichous/2026-08-21T165530Z-codex-21ea8d.yaml
    sha256: 2161b4b47c831a49e2b2dbb20241ffdc967a3cf0a7e93db97b1810fa25ebbe84
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 13d03f1209df92c92ef6bd6c8cd6c192a33052c531425d4209cb2132be669aae
    role: context
  - path: pages/category/physiology.html
    sha256: b8de4ef35c9b54720051bdffbe7ff50cb1cdf0b445ce21d405a509d15816dc32
    role: context
  - path: pages/data/traits.json
    sha256: 54c63c60c4b46cfbc8dece4509b2910f45a3935cf1537d6c520cc55a65c52a36
    role: context
  - path: pages/traits/morphology/flagellar_arrangement.html
    sha256: 3f43f70ade4e0061dd4a3ba7b0c06135a5b159138f74d221bab7790ab0f28fe7
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 487d37ff430aa35b87ace8fd92209ff187185b2c00a259a35ccf647cc453d14c
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ecf0ff0b59cd4713cff05de10b5e3b05dc9a6a11c6e218614ff9a81f96f4daa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 2f33d1bdf33eeffcc4c154233efd28614b1549964f17a4c2d27c850ef0688e12
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: aef61f1c79965aeac3dd2eee7e1bb2aab36b37fa3a2c85af5948e48d73194f28
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/metpo_2026_06_12_release_delta.tsv
    sha256: afe858d2aa0ade08322c7808d5917ff370e069ba02c2642d483342db8e9323ac
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: d0b020615a0e6f9c55e94ef385deffed5f7acd011dd687c6a20ab1f1106e5d6c
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 7c8ac565e64904369a5bf73b951484d69bfc1827f0c58f7e0a7457ee139ab954
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9950d9e5e89a4b893e67715b3a7c5ae261b2856637438f893586f22fbe0b9680
    role: context
  - path: research/flagellar_arrangement-causal-research-2026-12-19.md
    sha256: 6f058fb4287744fb0ae24f2900b35603c335d3b1040fd1570d7cbfdc97aa6191
    role: context
  - path: research/flagellar_arrangement-causal-sources-2026-12-19.json
    sha256: 67b35951aab0d6c20ec823037bd0d7d24d2a2effb713218e5e7af631c4ac1905
    role: context
  - path: research/traits/environment/facultative_oxygen_preference-deep-research-falcon.md
    sha256: 5f63089c9e11d9d531591d00f4fef65502bd987d5c681e703e24a489e6af115d
    role: context
  - path: research/traits/morphology/amphitrichous-deep-research-falcon.md
    sha256: 54c4d17d971438a0de780a05c66189abb2beb8d8e1ff7071ffa490beb0d12289
    role: context
  - path: research/traits/morphology/axially_filamented-deep-research-falcon.md
    sha256: 961bef614b6d693a7b686fd9f1d43b761d85ac72baf1e2f14e6d87ec3dfeb0db
    role: context
  - path: research/traits/morphology/flagellar_arrangement-deep-research-falcon.md
    sha256: 7aab5fe746d9d09a0e8b65a892f35dbfddd262abbded88c8f385dc46a43f9541
    role: context
  - path: research/traits/morphology/flagellated-deep-research-falcon.md
    sha256: 19efcaab63bf52c5d03897ed132d8d747dc413375b416d1f2870bcd62bb280f7
    role: context
  - path: research/traits/morphology/lophotrichous-deep-research-falcon.md
    sha256: aca55c2e2f4ed8013f63abd07d831cd99bcd38935ec70949011b7eddf4871cf1
    role: context
  - path: research/traits/morphology/monotrichous-deep-research-falcon.md
    sha256: 8491049c58295b4e5869a6ba2707087bab348dc0e921e63cfd47a2b991bd3a9e
    role: context
  - path: research/traits/morphology/motility-deep-research-falcon.md
    sha256: e0081bd216a228f3729811a7d3af0eb13c5c62eb33b889980221e366fd289fbb
    role: context
  - path: research/traits/morphology/peritrichous-deep-research-falcon.md
    sha256: fc30f98c5d7fde886d21bfd434aa1e87290f7335b785716b08029ebc432e57af
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/chemotaxis-deep-research-falcon.md
    sha256: 86b3b35bf2b7c2ddb22b643347fb86ade295421e67ca905be097a70b89c0981a
    role: context
  - path: research/traits/physiology/eukaryotic_flagellar_resorption-source-verification.json
    sha256: 546ed21f2c6b3abed59883db4a357a64e31641d97c319cca08c11cf1fa1995bd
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
  - path: reviews/structured/20261025T130000Z-cycle4-stage5-remediated-records-review/review.yaml
    sha256: 0087f8dc82f87dd7b35ff332ba23bee3dfd476dd3ff6bad11a533ed359339612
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
  - path: scripts/add_morphology_motility_exemplars.py
    sha256: 2e908ab31cac7092e80b8e7a9a9092786075851e7073c942faaed02ce3b96035
    role: context
  - path: scripts/add_multiseriate_growth_trait.py
    sha256: 8a6eeb8718034328fb5ee2b6a7fca9029de783038e3974edd28ba69d4cc4d606
    role: context
  - path: scripts/add_rosette_cell_arrangement_trait.py
    sha256: a673c90b5f150afa1a0cbcd63a0b3a408a2863f2e8f57e8923d314736d777abf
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
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/enrich_lateral_flagellation_trait.py
    sha256: 841e82aad335fcb81d9ba6113b36eed8b35bb9c9f7ae1132effe6e2a1bae5520
    role: context
  - path: scripts/enrich_polar_flagellation_trait.py
    sha256: d4afcbcf0a2204fe62890ee2c2fe1c74c1a9cd337f73b20492a99cad20b8dad4
    role: context
  - path: scripts/enrich_polytrichous_flagellation_trait.py
    sha256: e3e543c3f0dd3432c1c438cebdd22f904851ae5fd57ae1a67320505ca94f2e5d
    role: context
  - path: scripts/enrich_subpolar_flagellation_trait.py
    sha256: 3c088222a206670e05ae748f8a775695fec516498281efda91c7e85b77f3a586
    role: context
  - path: scripts/finalize_metpo_2026_06_12_review.py
    sha256: b850b386183b2d86647dada43f7f157059017dbb881f7e1fb2e220ae697d3bea
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/repair_legacy_canonical_citations_1626.py
    sha256: 36b4338cc42b002eca7698ac4fb060aa31ff4a14112a9ba52e9e7295a8c186e2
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
targets:
- kind: maintained
  path: data/traits/morphology/flagellar_arrangement.yaml
  target_id: traitmech:000056
  label: flagellar arrangement
  ownership_note: Distinguish flagellum number, position and polarity. Compare primary
    descriptions of natural cell forms with the terminology in the flagellation review.
scope:
  description: Flagellar morphology, graph nodes and edges, associated evidence, added
    examples, history and generated pages.
  selection: The assessment covers each graph assertion for this record. It checks
    the text of pre-existing canonical examples for preservation only.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000056
  exclusions:
  - target: Earlier canonical examples
    reason: Their original sources were outside the review. These examples are independent
      of the new graph evidence.
  - target: Further mechanistic claims
    reason: The classification compares structural observations. Proteins that affect
      placement in an individual lineage cannot define all four forms.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000056
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000056
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000056
  command: uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py
    inspect_flagpatterns_final_v1.py 3ab0d192b0b6e5f0be3bce2299b550489190b27d253ba5f270c921f159f27bc2
    flagpatterns v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000056
  command: uv run --offline python .temp/causal-20261210/verify_flagpatterns_products_v1.py
    flagpatterns v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 6 retained files and 11 excerpt
    occurrences for this record.
  target_ids:
  - traitmech:000056
  command: uv run --offline python .temp/causal-20261210/verify_flagpatterns_morphology_sources_v1.py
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
  - traitmech:000056
  command: uv run --offline python .temp/causal-20261210/check_flagpatterns_candidates_v1.py
    flagpatterns check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 9 verified in abstracts, 2 absent from abstracts. Nine passages matched
    the indexed abstracts. The two descriptions of placement along the cell body matched
    the discussion in the archived Bacillus subtilis manuscript.
  target_ids:
  - traitmech:000056
  command: just verify-snippets --record .temp/causal-20261210/flgaxis-record-draft-v2.yaml
    --out .temp/causal-20261210/flgaxis-live-snippets.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: authority
  reference: doi:10.1093/femsre/fuv034
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=26195616&retmode=xml
    — Abstract, opening sentence and fourth sentence
  accessed_at: '2026-12-19T09:58:14.574108Z'
  support: supports
  summary: The review distinguishes flagellum number from position and describes patterns
    visible at the cell surface. It treats their molecular basis as incompletely understood.
  snapshot_sha256: c1684be3b0268848a5615192e04d11ad307b62c5756059d9436a5a5b5470a148
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1099/ijsem.0.004264
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32525471&retmode=xml
    — Abstract, opening sentence and closing type strain designation
  accessed_at: '2026-12-19T09:58:14.574108Z'
  support: supports
  summary: The authors describe a single polar flagellum in the soil isolate Ji-3-8,
    the type strain of Caulobacter soli.
  snapshot_sha256: 22f232c992c9929962d6bc54aa3c4aeedabec3f75cd980a8ad2283346fcb5d75
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1099/ijs.0.63412-0
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=15774638&retmode=xml
    — Abstract, description of motility and last sentence
  accessed_at: '2026-12-19T09:58:14.574108Z'
  support: supports
  summary: The authors describe a tuft of polar flagella in the marine rod Jannaschia
    rubra and identify 4SM3 as the type strain.
  snapshot_sha256: 4cfbde7bdbed6033f42b441dfae3145ce1481cbd988de536bd7e027bc43e4594
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1099/ijs.0.009605-0
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19625415&retmode=xml
    — Abstract, cell morphology and proposal of the species name
  accessed_at: '2026-12-19T09:58:14.574108Z'
  support: supports
  summary: The original description specifies bipolar tufts in Spirillum winogradskyi
    D-427. Its designation DSM 12756 also appears in the species entry in NCBI Taxonomy.
  snapshot_sha256: 0ff1212627eaf396b77be4d87826c6872aa1519ab978bf7866eca23bfc0bb195
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1111/mmi.12103
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3538361.1/PMC3538361.1.xml
    — Author manuscript NIHMS423500, summary and Figure 7C with accompanying results
    and Discussion, opening paragraph and account of wild type spacing
  accessed_at: '2026-12-19T09:58:14.574108Z'
  support: supports
  summary: Locations of individual basal bodies mark where flagella insert. The study
    reports a mean near 26 basal bodies per cell. Fewer occur at the poles than a
    random placement model predicts. The authors use peritrichous for multiple flagella
    along the length of the rod. Basal bodies show regular spacing and symmetry around
    midcell.
  snapshot_sha256: 1ef78ce2ec4724ad1a9cecf35a338ea67a42ca5141cd1ca8b9ccd6ad7a616d15
- evidence_id: source-6
  kind: database
  reference: source:ncbi:taxonomy-flagellar-pattern-studies-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=2708539,282197,307497,1423,968,1141890&retmode=xml
    — Taxon 1423, 282197, 307497, 2708539, ScientificName and Rank
  accessed_at: '2026-12-19T09:58:14.574108Z'
  support: context_only
  summary: NCBI Taxonomy places Bacillus subtilis (1423), Jannaschia rubra (282197),
    Spirillum winogradskyi (307497), and Caulobacter soli (2708539) at species rank.
    This lookup covers the named species only. Other examples in the record fall outside
    this particular check.
  snapshot_sha256: a6b073269436363e1732e07be6da0c98860ca11afa5988650f8da021232b8b3e
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1007005
  accessed_at: '2026-12-19T09:58:14.574108Z'
  support: supports
  summary: METPO:1007005 describes a pattern of flagella. The local record uses two
    observations to describe that pattern, the number of flagella and their positions.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: pato.obo — PATO:0000070, PATO:0000140
  accessed_at: '2026-12-19T09:58:14.574108Z'
  support: supports
  summary: The amount and position terms describe separate observations. A count alone
    cannot locate the flagella.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: release-go
  kind: authority
  reference: GO releases/2026-07-26
  locator: go.obo — GO:0009288, GO:0009425, GO:0009986, GO:0044780, GO:0044781, GO:0060187
  accessed_at: '2026-12-19T09:58:14.574108Z'
  support: supports
  summary: The release distinguishes the whole flagellum, the basal body, and the
    cell pole. The GO terms do not imply a number or distribution of flagella.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: Distinguish number, grouping and position
  outcome: supported
  summary: The review defines patterns by number and location. The four local forms
    are children of the same record, while the METPO release uses a different set
    of parent relations.
  target_ids:
  - traitmech:000056
  evidence_ids:
  - source-1
  - release-pato
  - release-metpo
- assessment_id: single
  area: graph
  topic: Compare one flagellum with one tuft
  outcome: supported
  summary: A single flagellum in Caulobacter soli and a polar tuft in Jannaschia rubra
    both occupy polar sites. The number of filaments distinguishes them.
  target_ids:
  - traitmech:000056
  evidence_ids:
  - source-2
  - source-3
  - release-go
  - release-metpo
- assessment_id: bipolar
  area: graph
  topic: Recognize a tuft at each end
  outcome: supported
  summary: The report on Spirillum winogradskyi specifies bipolar tufts. The local
    meaning of amphitrichous admits this example. The corresponding METPO term requires
    one flagellum per end.
  target_ids:
  - traitmech:000056
  evidence_ids:
  - source-4
  - source-6
  - release-metpo
- assessment_id: distributed
  area: graph
  topic: Check the extent of the flagellar distribution
  outcome: supported
  summary: The Bacillus subtilis study describes several attachment sites along the
    length of the cell. Peritrichous does not require random positions.
  target_ids:
  - traitmech:000056
  evidence_ids:
  - source-5
  - release-go
  - release-metpo
- assessment_id: scope
  area: grounding
  topic: Preserve the local class identities
  outcome: supported
  summary: The release review records overlapping concepts. Their wording and hierarchy
    differ. The graph keeps the local identifiers and records the external definitions
    for comparison.
  target_ids:
  - traitmech:000056
  evidence_ids:
  - source-1
  - release-pato
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: The 11 passages used in this assessment matched the original sources. The
    manifest covers the pinned ontology and 6 external files. External file counts
    are 6 locally imported with publication pending. Each record has its own event
    history and a linked source revision. The check compared generated pages and search
    entries with the written records.
  target_ids:
  - traitmech:000056
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - release-metpo
  - release-pato
  - release-go
findings: []
actions: []
links:
- research/flagellar_arrangement-causal-sources-2026-12-19.json
- research/flagellar_arrangement-causal-research-2026-12-19.md
- history/records/flagellar_arrangement/2026-12-19T095927Z-codex-d709ac.yaml
limitations:
- The observation of a tuft does not provide an exact count.
- The observations concern four bacterial species. They do not test a shared mechanism
  across all bacteria or establish where archaeal motility structures occur.
- The review covers the graph and its cited observations. Previously listed canonical
  examples remain unchanged and their separate publications were outside this assessment.
tags:
- microbiology
- microbial-morphology
- flagellar_arrangement
- primary-evidence
```
