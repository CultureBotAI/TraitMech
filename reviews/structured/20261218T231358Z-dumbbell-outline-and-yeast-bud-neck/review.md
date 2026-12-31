# The dumbbell outline and the yeast bud neck

- Review: 20261218T231358Z-dumbbell-outline-and-yeast-bud-neck
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T22:04:02Z
- Finished UTC: 2026-12-18T23:13:58Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The yeast evidence concerns control of the constriction. The study that names the shape and the studies that explain neck growth address different comparisons.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0ddab9b0b86169ce4a4a11d4daf8c9e38cebaf8e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000672 | data/traits/morphology/dumbbell_shaped.yaml | maintained | dumbbell shaped |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000672 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000672 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000672 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000672 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000672 | The source check verified the ontology, 11 retained files and 17 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000672 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1000672 | The live reference check passed for UniProtKB:P53301, UniProtKB:P32623. |
| live-abstract-attempt-1 | passed | False | METPO:1000672 | 14 verified in abstracts, 3 absent from abstracts. Fourteen of seventeen passages matched the indexed abstracts. The remaining three match the full articles. All seventeen were verified in the retained sources. |

## Scientific And Domain Assessments

### Check what has the dumbbell shape

identity: supported. Targets: METPO:1000672.

The original pol1 study locates the nucleus relative to the isthmus and names the shape of the cells. The geometry in PATO adds a criterion of equal size. This record keeps the observed two lobes and the constriction.

### Distinguish chemical linkage from the presence of chitin

graph: supported. Targets: METPO:1000672.

The biochemical studies identify the two transferases. The neck study distinguishes the presence of a chitin ring from its linkage to glucan. In the comparison with impaired septin organization, loss of those links permitted expansion of the neck.

### Distinguish change during budding from variation across cells

graph: supported. Targets: METPO:1000672.

Figure 2 in the neck study compares mean diameters at two stages of bud growth. The ring study measures variation in ring size across cells of different volumes. These observations answer different questions.

### Match both proteins to the same family and strain

grounding: supported. Targets: METPO:1000672.

InterPro includes Crh1 and Crh2 in IPR017168. The reviewed entries and the strain search agree on both loci. The primary paper explicitly equates CRH2 with UTR2. S288C is the reference strain for the proteins.

### Source coverage and record history

provenance: supported. Targets: METPO:1000672.

All 17 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 11 external files. External file counts are 11 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.84.9.2838; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Indexed abstract, phenotype | supports | The description calls the entire cell dumbbell-shaped and places a constriction between mother and daughter. |
| source-2 | doi:10.1111/j.1365-2958.2006.05565.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, opening localization and genetics results | supports | The paper uses CRH2/UTR2 for the same gene. It distinguishes the partially linked chitin at the neck from chitin associated with beta-1,6-glucan in the lateral wall. |
| source-3 | doi:10.1111/febs.13176; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, opening description | supports | The paper describes the two overlapping transglycosylases and explains that they transfer chitin fragments to glucan. |
| source-4 | doi:10.1242/jcs.110460; https://pmc.ncbi.nlm.nih.gov/articles/PMC3575710/ — Introduction, mother and bud | supports | The neck marks the boundary between the enlarging bud and its mother. The paper addresses how further expansion is limited at that location. |
| source-5 | doi:10.1242/jcs.110460; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Indexed abstract | context_only | The record links wall crosslinks to the control of shape at the mother–bud neck and names the background in which the phenotype was apparent. |
| source-6 | doi:10.1038/s41467-020-16764-x; https://pmc.ncbi.nlm.nih.gov/articles/PMC7289848/ — Abstract and Figures 2 and 3 | supports | The diameter of the septin ring at the mother–bud neck varies with cell volume. |
| source-7 | source:uniprot:s288c-crh1-utr2-json; https://rest.uniprot.org/uniprotkb/search — Reviewed entry and locus fields | context_only | P53301 maps to CRH1 at YGR189C. P32623 maps to UTR2 at YEL040W. Both are S288C proteins. |
| source-8 | source:uniprot:P53301-json; https://rest.uniprot.org/uniprotkb/P53301.json — Protein, gene and proteome | context_only | The direct entry agrees with the S288C search for CRH1 at YGR189C. The entry version is 181 and the sequence version is 1. |
| source-9 | source:uniprot:P32623-json; https://rest.uniprot.org/uniprotkb/P32623.json — Protein, gene and proteome | context_only | The direct entry agrees with the S288C search for UTR2 at YEL040W. The entry version is 190 and the sequence version is 3. |
| source-10 | source:interpro:IPR017168-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017168/ — Entry identity | context_only | The CRH-like family includes Crh1, Crh2 and homologues. The two reference protein records both cite this family. |
| source-11 | source:ncbi:taxonomy-cereibacter-budding-yeast-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — 1063 and 272943 | context_only | NCBI records Rhodobacter sphaeroides as a synonym of Cereibacter sphaeroides and ATCC 17023 as a designation for strain 2.4.1. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000672, METPO:1000666 | supports | The METPO class is a cell shape. PATO describes a particular case with two roughly spherical parts of equal size joined by a bar. The yeast description requires a constriction between lobes without imposing equality. |
| release-pato | PATO releases/2025-05-14/pato.obo; pato.obo — PATO:0000918, PATO:0001334, PATO:0001876, PATO:0002008 | supports | The METPO class is a cell shape. PATO describes a particular case with two roughly spherical parts of equal size joined by a bar. The yeast description requires a constriction between lobes without imposing equality. |

## Limits And Additional Notes

- A single narrow neck cannot establish equality of the two lobes. The description applies to the outline of the entire cell.
- The dependence on chitin–glucan links is clearest when septin organization is compromised. The graph does not assign the origin of the pol1 phenotype to either Crh protein.
- The reviewed S288C proteins establish the identities of the enzymes. They do not specify the sequences of the strains in the morphological comparisons.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T231358Z-dumbbell-outline-and-yeast-bud-neck
kind: record
repository: culturebotai/TraitMech
title: The dumbbell outline and the yeast bud neck
started_at: '2026-12-17T22:04:02Z'
finished_at: '2026-12-18T23:13:58Z'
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
summary: The yeast evidence concerns control of the constriction. The study that names
  the shape and the studies that explain neck growth address different comparisons.
source:
  git_revision: 0ddab9b0b86169ce4a4a11d4daf8c9e38cebaf8e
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
    sha256: d4c0a08015d7d7c93bad8473a2b1b30abe521e213b6478e3142e7375814f00fb
    role: context
  - path: app/dashboard/priority.json
    sha256: d81859765e937960688a1800a49e0d3ce0b63fd1c58d15c83022bdd16c931ced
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
  - path: data/traits/morphology/coccobacillus_shaped.yaml
    sha256: 3df4610da2d76b6a1e00ea320f325dbee9d0e8ded9e09b050f928efa2002745e
    role: context
  - path: data/traits/morphology/coccus_shaped.yaml
    sha256: 56e0c9ccc375be6b54c5f7c48014029bb43b070cff613ace57f52387ebab2971
    role: context
  - path: data/traits/morphology/disc_shaped.yaml
    sha256: 1ac248b3a79cb2d52c89794e7daf8154c80a7eaa028f1fe4d1283c06375d5ec4
    role: context
  - path: data/traits/morphology/dumbbell_shaped.yaml
    sha256: 8d385ed30fa09e4863d6a9522844fe486fff5b9a3883f8fa87be0c04fb4f6a31
    role: target
  - path: data/traits/morphology/ellipsoidal.yaml
    sha256: 29aa2573cc24292918d6f48a4fa92c3b1e01a2b31bbbd297c710dd1129b86b55
    role: context
  - path: data/traits/morphology/flask_shaped.yaml
    sha256: 122f75b5e243e1f3e0aa63a9c4c57c8dd50ca27c25b044d6c199b17305ad4188
    role: context
  - path: data/traits/morphology/fusiform_shaped.yaml
    sha256: 8a89d6b94ce6e9f72141d57c0854e117fab969b28c1a7a444552ccc83800ffc6
    role: context
  - path: data/traits/morphology/irregular_shaped.yaml
    sha256: 6236ac76133147d4815e9b6a7134b9ae8f3b39c0bc9f464cba88b9fa63c6b326
    role: context
  - path: data/traits/morphology/pleomorphic_shaped.yaml
    sha256: f6a7c47b427271629d61295d9f94641ef78934c44519aedf000ee1ecdf6cea44
    role: context
  - path: data/traits/morphology/ring_shaped.yaml
    sha256: 825971067085c060456f14e1f4bd9ba3e925e16ccb032c7e7ac6270083b07184
    role: context
  - path: data/traits/morphology/sphere_shaped.yaml
    sha256: 8620f33b2dbea1c608bea4ad39fd21b8a2c149a97f1cf7226c737ebac4343c2e
    role: context
  - path: data/traits/morphology/spindle_shaped.yaml
    sha256: 61199acd03a2d25629a9af448bc85f78ce3b3cd6a81978a24024d34be6a5f1bc
    role: context
  - path: data/traits/morphology/star_shaped.yaml
    sha256: 833f91866740857f0f466b9a8ae2e5572c5983ee20d5fb3514449010dbb9fd32
    role: context
  - path: data/traits/morphology/tailed_shaped.yaml
    sha256: b69e05a49828df0d98d40a32268705aecf0534954683c82f9ee55c59243058f7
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
  - path: history/records/dumbbell_shaped/2026-08-03T230903Z-claude-code-90a277.yaml
    sha256: b7e24af45b29278753dadb97864eb29d72cc41a8fb22ca592b37109eb46af5e9
    role: context
  - path: history/records/dumbbell_shaped/2026-12-18T215659Z-codex-221a67.yaml
    sha256: 05e2c432cb508314770810eac864c0174f19eb8d2bf2150b8d4dea050900eb8f
    role: context
  - path: history/records/ring_shaped/2026-09-04T062000Z-codex-37b20b.yaml
    sha256: 3196a963767e28bdea81871945d544d38e37f3f5d2aa126263eed5f0f59444d8
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 6891aa5c5218809b935e05ea279b7a750d90658dd30b6e12bd2652752aab84c1
    role: context
  - path: pages/category/physiology.html
    sha256: 65a0319a87036f62c1d3ff485c244020112de3349ec99c3e948274db91aeba56
    role: context
  - path: pages/data/traits.json
    sha256: 0a33b1ceaf552cfe1ba0e2fb3c34c72e792381a1f3817332401227912941bc2b
    role: context
  - path: pages/traits/morphology/dumbbell_shaped.html
    sha256: d21275fd4e2b160accecda85d6e9f0edb68536fbf319b8805b7ed55d30a0da91
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 7e03cdd0003b693407bd5336e50dd3749022c253b08e0246c699b6a78d300fc2
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ecf0ff0b59cd4713cff05de10b5e3b05dc9a6a11c6e218614ff9a81f96f4daa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 56dad168d6ae5b54c228fccb33ba7334a03d7be7970d693be206c2aaf8cd9a52
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 926106b8d007e7c5f9f4471f4a43d9ba096df9e9d9f35c105e2d99fe77527d2e
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 71f4722ae145cc22a947b2b6ef0bf0fac9929c8a0170ef85382c7eeb6e2751b5
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 75f16a05bd3605efc4894c7da93fe8576b362438dc60c63f1ae0d46a45ce9495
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
  - path: research/autogamy-causal-research-2026-12-16.md
    sha256: 718f8c07d0ba5f19f570226e0348f7de698e20edfb2277362ec269bbf98f7160
    role: context
  - path: research/autogamy-causal-sources-2026-12-16.json
    sha256: 3ee15cebed72dcf60133768e7e9c41c75596d9c7cee09a98c1042c9277ba286b
    role: context
  - path: research/cell_width-causal-sources-2026-12-17.json
    sha256: f12f9cd796107307e40a4924fffba54670bc6d07a3b9df50edaeab0d3e097614
    role: context
  - path: research/disc_shaped-causal-research-2026-12-17.md
    sha256: b8c41889824196417bb98c3780b16a5e0aec384aa43eb5e2b4958081aeabf37a
    role: context
  - path: research/disc_shaped-causal-sources-2026-12-17.json
    sha256: 8eefb8d7196796d3131f4d9075b86cd7751eb4d5d3264c958d37c1e11e3325e6
    role: context
  - path: research/dumbbell_shaped-causal-research-2026-12-18.md
    sha256: 498c78ea8d15ba34cf97ef9282a991de5cba2125827fdbc3c52d8ab47470ab92
    role: context
  - path: research/dumbbell_shaped-causal-sources-2026-12-18.json
    sha256: c41cd9f0162073fffd75d01097f3422450d35d20badc4fa005773879d69b65e3
    role: context
  - path: research/oxygenic-photosynthesis-causal-research-2026-12-12.md
    sha256: 85680805805b759251efc37fd58cee4279d0a1bf65b8f39ab49baba51c2586d7
    role: context
  - path: research/oxygenic-photosynthesis-causal-sources-2026-12-12.json
    sha256: a8988fe8693a967eceb5769ecdbf9b8d779fa0f2a1226a8c6414264869af082f
    role: context
  - path: research/photoautotrophic-causal-sources-2026-12-12.json
    sha256: 597d88b7103a9c995d6eeb129019b5754f19cccb6bf2c63af3eafe0a66d6c282
    role: context
  - path: research/photolithoautotrophic-causal-sources-2026-12-12.json
    sha256: c6c18dc960b674f66c5498a0608502e154004366d589b7b0b77d5f0722f8434a
    role: context
  - path: research/photosynthesis-causal-sources-2026-12-12.json
    sha256: 8c33072795dbebfa4aecf7dcfc083a7c763010de59a375f5d007eee00a175b97
    role: context
  - path: research/phototrophy-causal-sources-2026-12-12.json
    sha256: e54b8323954aa7663975960b83f77e160abb78af0eb9250d25630244951d4bd4
    role: context
  - path: research/proteorhodopsin-phototrophy-causal-sources-2026-12-12.json
    sha256: 1b21f60e8912ac87621283d7b54c77da8532db725b170729ca052460b35ae0e0
    role: context
  - path: research/square_shaped-causal-sources-2026-12-17.json
    sha256: b8296bef1354914827b23b6ea80d5d497a6e246c57a5c85f06934c378bd0e3b3
    role: context
  - path: research/tailed_shaped-causal-research-2026-12-17.md
    sha256: cdd53313818def660e23af2211f2b1363fcc2d2d155ec1093cf0093e8dc730f7
    role: context
  - path: research/tailed_shaped-causal-sources-2026-12-17.json
    sha256: f267deedd5940d58bda942b1836a8b96888a047d738dd1f267b70ad264023092
    role: context
  - path: research/traits/environment/cobalt_tolerant-deep-research-falcon.md
    sha256: d5bde78cd1ff2680d77b559f94d77869ed8ae812a63588cf28f6fc81492ecb74
    role: context
  - path: research/traits/environment/extremely_halophilic-deep-research-falcon.md
    sha256: 945bd08b3b501de2b1b25e735ed16ed6f0dcab38b2e72c9b143a8b8ed648e709
    role: context
  - path: research/traits/environment/nacl_delta-deep-research-falcon.md
    sha256: d9eac78ee213a4dc9648fbcbf8fb49730701eabdddbff5baf4459e1a7e89cfda
    role: context
  - path: research/traits/environment/ph_delta_low-deep-research-falcon.md
    sha256: dcf1920a4c3c9d77ae345348ad321d0e00d6238feb9e630377cf84765c9c9d69
    role: context
  - path: research/traits/environment/ph_range_mid2-deep-research-falcon.md
    sha256: 818762a6354e978793885d5abcbbe25c256d8f731ce98265cbdb64a217e1f98d
    role: context
  - path: research/traits/environment/stenohaline-deep-research-falcon.md
    sha256: eda4a2f2874a4e1b2c6779db6fc388a4b53ea598aafd202595112558f7d96121
    role: context
  - path: research/traits/genomics/ploidy-deep-research-falcon.md
    sha256: 24b187e63342be9dee90100bfb6a270184fe137d74229ed1d4d059c3ec19adaa
    role: context
  - path: research/traits/metabolism/oxygenic_photosynthesis-deep-research-falcon.md
    sha256: 4de8bdf6a0e46c1d3e9bb7c244447fd9b91809963ce69756e3fd727e45324cd2
    role: context
  - path: research/traits/morphology/bacillus_shaped-deep-research-falcon.md
    sha256: e7a4371ceabec3eeb2babadac5bcabef9337fc9425ac0ac21f296130817c9877
    role: context
  - path: research/traits/morphology/cell_length_medium-deep-research-falcon.md
    sha256: bceb3fa0237bcf7ba56683cfb671ca26cdae44af462388d8b8658646402f74f0
    role: context
  - path: research/traits/morphology/cell_shape-deep-research-falcon.md
    sha256: 7b1b93b220aedd371b2347116e59819d7d724ebb0fc399cec56aa82c6e404549
    role: context
  - path: research/traits/morphology/cell_width-deep-research-falcon.md
    sha256: c04c229516a4b98745dc9b84466958a82bdc985d48a7fe98f51067d72dba58d6
    role: context
  - path: research/traits/morphology/cell_width_large-deep-research-falcon.md
    sha256: 30ad7f8aaf774c5c5695966da270a79deab1cf18a7cdd57c75cf195444b97744
    role: context
  - path: research/traits/morphology/cell_width_medium-deep-research-falcon.md
    sha256: e448b3c7b036d10353825d73e59478db816bac9d4cefd6850dc022419003f06c
    role: context
  - path: research/traits/morphology/cell_width_small-deep-research-falcon.md
    sha256: 42b0011b954ec79a7f08453ad97cd1cf8754c96a682eb1902b1ef97bd2cbcace
    role: context
  - path: research/traits/morphology/coccobacillus_shaped-deep-research-falcon.md
    sha256: dc3785ad5f126d2e3dc9839ce566eaf44d5e8421fc346bf4516d0dbe62118d09
    role: context
  - path: research/traits/morphology/coccus_shaped-deep-research-falcon.md
    sha256: 18ac0279664657d2de5bc13ca5771390a273c9d87dfdfbf2bcbe092ee2fbed74
    role: context
  - path: research/traits/morphology/curved_shaped-deep-research-falcon.md
    sha256: f536ca9a5f284ddd173788dedbaae2a0afa6a2f25285797badf54dc617ccd26c
    role: context
  - path: research/traits/morphology/diplococcus_shaped-deep-research-falcon.md
    sha256: 3a779e39e0c81d6b7ff9c4dfcdfbc28efa829aa0e955450ed3e2db99a3eae8f0
    role: context
  - path: research/traits/morphology/disc_shaped-deep-research-falcon.md
    sha256: aed74fd4a52bab7789766ffa58dca7754674b43e56f84317eea5d32f284a7b8b
    role: context
  - path: research/traits/morphology/dumbbell_shaped-deep-research-falcon.md
    sha256: de1eec9c1cd53665aec1fae24a0f2adbfe4c7bdbf064fb23ce16adfb81284ac6
    role: context
  - path: research/traits/morphology/ellipsoidal-deep-research-falcon.md
    sha256: c55d78d38448e3ceab0ad92c6899f2d6625f95e9d4441755e975d6b5e19f0320
    role: context
  - path: research/traits/morphology/filament_shaped-deep-research-falcon.md
    sha256: 95ad9008d00d46aab05e9f127b69091ff0f40936df21a7035654a2ccc98d49ed
    role: context
  - path: research/traits/morphology/flask_shaped-deep-research-falcon.md
    sha256: 954ba246d7da0691d8075694c7aab389b9a91b5826d4869ddd8c68eec946d877
    role: context
  - path: research/traits/morphology/fusiform_shaped-deep-research-falcon.md
    sha256: ef686102fe217eb0026a1e6092efef90db76c856e59e9c84c50ead302a0df751
    role: context
  - path: research/traits/morphology/gas_vesicle-deep-research-falcon.md
    sha256: a81fd08fc3f7459db4dba16a542ec449adf2e068b7c8dc36895aaab4bcb48d6d
    role: context
  - path: research/traits/morphology/gram_variable-deep-research-falcon.md
    sha256: 13eeccd3c59ca1623cbe0062b48be99cbb39415f520f9f27ba07b4b304297e40
    role: context
  - path: research/traits/morphology/helical_shaped-deep-research-falcon.md
    sha256: 3f688e0def506cf3a98799f366800b0e41b6f8f3d9f5a6e50f05d8140f7896d8
    role: context
  - path: research/traits/morphology/irregular_shaped-deep-research-falcon.md
    sha256: c99ac2087059ed986d970e48322e0ad70a0e33cf2aa6c073530dc5f945714c9c
    role: context
  - path: research/traits/morphology/lophotrichous-deep-research-falcon.md
    sha256: aca55c2e2f4ed8013f63abd07d831cd99bcd38935ec70949011b7eddf4871cf1
    role: context
  - path: research/traits/morphology/oval_shaped-deep-research-falcon.md
    sha256: ffb972217026f5365998de9f5482507c304bbb185d372a53637872a01f516014
    role: context
  - path: research/traits/morphology/pleomorphic_shaped-deep-research-falcon.md
    sha256: 0ce99da8052fde4befbd70752455ebb91b0276917fcbc98849e97267f26ae0ec
    role: context
  - path: research/traits/morphology/polyphosphate_granule-deep-research-falcon.md
    sha256: 65aa95188edbc181aac1056c2df4dfb5a3e3e1f9adc72543154cc2897c918bf4
    role: context
  - path: research/traits/morphology/prosthecate-deep-research-falcon.md
    sha256: 12f3651078171d1217b3a5625f496de092b59df480b84e44f743fa482941480f
    role: context
  - path: research/traits/morphology/ring_shaped-deep-research-falcon.md
    sha256: d6992ba0cb7c6f64b00590861f14e80e64871d09f99b8e868041f47744589055
    role: context
  - path: research/traits/morphology/rod_shaped-deep-research-falcon.md
    sha256: 446d4610556aaf1bea541f9d57d243666514e2b493ac4a5a5964101fed3c3790
    role: context
  - path: research/traits/morphology/s_layer-deep-research-falcon.md
    sha256: 56263bb29c78d81e81ffbeb24f4428294d8a49dadac09480007f61fb2abe3736
    role: context
  - path: research/traits/morphology/sarcina_arrangement-deep-research-falcon.md
    sha256: 256871716702086ff57deeb8bd891de0190dc30e1a096e8136a9522fe925b7dd
    role: context
  - path: research/traits/morphology/sphere_shaped-deep-research-falcon.md
    sha256: eecbf85c308c10fa6b7a6126f1e7bbce11b26599cf95a447f6075430a6c009dc
    role: context
  - path: research/traits/morphology/spindle_shaped-deep-research-falcon.md
    sha256: fa6c14fd2fbc14bfbc763c6f5255d0cde588f54930c9b39cab06235f4fa0bdb8
    role: context
  - path: research/traits/morphology/spiral_shaped-deep-research-falcon.md
    sha256: d11c01b60d18f4b4776ff7e6a35eebc775277b9da6c407ef289a031050a66122
    role: context
  - path: research/traits/morphology/square_shaped-deep-research-falcon.md
    sha256: bcc9e3dc33c7d0a7ebdfed9d5ad44f1f5170bbe0734dc04a29467f93a0f9beef
    role: context
  - path: research/traits/morphology/star_shaped-deep-research-falcon.md
    sha256: 2528c8f3c613688de5e6c1dd0770067d6dd6fd31f2e88652115b76593817ea5b
    role: context
  - path: research/traits/morphology/tailed_shaped-deep-research-falcon.md
    sha256: 68f1a3f1b914adc5ff21404818ffe2ac40fb07c08b65fd1167911196af983818
    role: context
  - path: research/traits/morphology/tetrad_arrangement-deep-research-falcon.md
    sha256: d323c5c3b809407b58058e887119a8a47f4231f3ad0a7899effbab8032810004
    role: context
  - path: research/traits/morphology/triangular_shaped-deep-research-falcon.md
    sha256: dd9e0ef761ae22fb562e5fcfbd58f3e386c6d722ef98be4a40eaf0939f8787a6
    role: context
  - path: research/traits/physiology/autotrophic-deep-research-falcon.md
    sha256: e8b2d51357f6121f37ef0a720f32d6fda59b4b27d6e50d498b846c18666e8a6f
    role: context
  - path: research/traits/physiology/autotrophic-edison-literature-meta.yaml
    sha256: 844d38459783dc5c867b316385112f2dfd31c17ad5851286667461b6b76e5d78
    role: context
  - path: research/traits/physiology/oligotrophic-deep-research-falcon.md
    sha256: e6fa641f2fec5ce37472fe6d534987ce913991311d6b66526b822d806d9c07f0
    role: context
  - path: research/traits/physiology/oxidative_stress_response-deep-research-falcon.md
    sha256: db2484fede3c7fb2440df1b5e2d64a2f628814b3e1c9462d7c4711fcff6b9886
    role: context
  - path: research/traits/physiology/photoautotrophic-deep-research-falcon.md
    sha256: f199d810479d08ff8f4718f97c03799e35429472340f09d76afb9903fd9976e5
    role: context
  - path: research/traits/physiology/photoheterotrophic-deep-research-falcon.md
    sha256: 50952fdef6b1c63e9694827e080f18edc59f9d26e484ad245e50d7d3aa809446
    role: context
  - path: research/traits/physiology/phototrophic-deep-research-falcon.md
    sha256: b2128f1d1d27e45e043898112f839ec28162cdf0f4afd5af8b25e186ceedde85
    role: context
  - path: research/triangular_shaped-causal-sources-2026-12-17.json
    sha256: 8c312f0566932a99a6ffe131dd415806c2874a27162814e3bcd8efaa658e6ead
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
  - path: reviews/structured/20261217T104639Z-caulobacter-polar-growth-and-the-stalk/review.yaml
    sha256: 7e23d35c6f52e13e828f649f8f93910f0355dbe760f654cd7616e5fe0a86d9f0
    role: context
  - path: reviews/structured/20261217T122409Z-haloferax-disc-formation-and-maintenance/review.yaml
    sha256: f4959a03a002da3840c46905d25906ac56a75f9c2ce7d404b2f9fd611d1b2056
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_constricting_ring_trait.py
    sha256: 3862275b91d6ddc79eba5b31a7211c2985d35eb8b9ed085961bd3729211ac274
    role: context
  - path: scripts/add_nonconstricting_ring_trait.py
    sha256: 9f454df79778bbbcdcb75355a9e324d6ebb8b55b2eeb3e8163596a137e367dc3
    role: context
  - path: scripts/add_phototaxis_trait.py
    sha256: c13aa0a8d85f43fc8b20a44b38e7b92255e236b3c1e0d595e4c8f2439b7e5fd7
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
  - path: scripts/backfill_canonical_examples_444.py
    sha256: 4725eff3656bacc93bf520fee5855aed1b6738b7b71f3fa56423ae06a8020522
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/enrich_subpolar_flagellation_trait.py
    sha256: 3c088222a206670e05ae748f8a775695fec516498281efda91c7e85b77f3a586
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/migrate_disposition_typing.py
    sha256: ebafdd145fc0729d32f3b8a45f570d97a8e001838afadd698e2b246cb8950714
    role: context
  - path: scripts/migrate_enables_range_edges.py
    sha256: 3d0d1bddcaa76baef5833973e2e979e4fee1f834c67d1abcc69a8d866ecb8f32
    role: context
  - path: scripts/new_history_record.py
    sha256: 9de876ee7355618cfb3be6204c77cb435d2d09defd7b2c05645b41182230a641
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_cell_length_small_graph_183.py
    sha256: 5a8fe18f0b914ff04aa9a21e25c4eb061fa64c1483ccadc129ff80f9af148553
    role: context
  - path: scripts/review_ring_shaped_graph_183.py
    sha256: b2bc333efa2af3d0292f6a13bbe69980f9b1990e43fcb32a3d52ff8708008da2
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
  path: data/traits/morphology/dumbbell_shaped.yaml
  target_id: METPO:1000672
  label: dumbbell shaped
  ownership_note: Check for observations of two lobes joined by a narrow neck in the
    outline of a whole microbial cell. Separate budding yeast geometry, nuclear shape
    and angles between cells after division.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000672
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: A reference to snapping division does not demonstrate a continuous bilobed
      outline. The direct report in budding yeast identifies both the whole cells
      and the isthmus between mother and daughter. The mechanism addresses control
      of neck width in that species.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000672
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000672
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000672
  command: uv run --offline python .temp/causal-20261210/inspect_celloutlines_final_v1.py
    celloutlines v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000672
  command: uv run --offline python .temp/causal-20261210/verify_celloutlines_products_v1.py
    celloutlines v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 11 retained files and 17 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000672
  command: uv run --offline python .temp/causal-20261210/verify_celloutlines_profiles_sources_v1.py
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
  - METPO:1000672
  command: uv run --offline python .temp/causal-20261210/check_celloutlines_candidates_v126.py
    shortnecks check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P53301, UniProtKB:P32623.
  target_ids:
  - METPO:1000672
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/constricto-canary --out .temp/causal-20261210/constricto-canary-uniprot.tsv
    --accession P53301 --accession P32623
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 14 verified in abstracts, 3 absent from abstracts. Fourteen of seventeen
    passages matched the indexed abstracts. The remaining three match the full articles.
    All seventeen were verified in the retained sources.
  target_ids:
  - METPO:1000672
  command: just verify-snippets --record .temp/causal-20261210/constricto-record-draft.yaml
    --out .temp/causal-20261210/constricto-live-snippets.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.84.9.2838
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Indexed abstract,
    phenotype
  accessed_at: '2026-12-18T21:52:24.624613Z'
  support: supports
  summary: The description calls the entire cell dumbbell-shaped and places a constriction
    between mother and daughter.
  snapshot_sha256: 329148140278cbbec7aa75b75db80b82d0333623d4647b085392f1ace67eb5df
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1111/j.1365-2958.2006.05565.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, opening
    localization and genetics results
  accessed_at: '2026-12-18T21:52:24.624613Z'
  support: supports
  summary: The paper uses CRH2/UTR2 for the same gene. It distinguishes the partially
    linked chitin at the neck from chitin associated with beta-1,6-glucan in the lateral
    wall.
  snapshot_sha256: fb55def01fecdda1251b26d82390c76f2ee434899bebfb7c185e78241b5e3d87
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1111/febs.13176
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, opening
    description
  accessed_at: '2026-12-18T21:52:24.624613Z'
  support: supports
  summary: The paper describes the two overlapping transglycosylases and explains
    that they transfer chitin fragments to glucan.
  snapshot_sha256: b721d75555dc34ec135e21c85548af4dc737589dc736c10abb0264e2c6f0bd99
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1242/jcs.110460
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3575710/ — Introduction, mother
    and bud
  accessed_at: '2026-12-18T21:52:24.624613Z'
  support: supports
  summary: The neck marks the boundary between the enlarging bud and its mother. The
    paper addresses how further expansion is limited at that location.
  snapshot_sha256: f835dcb39f5f309236a9c90e218be3211263677060fc436c5281cd71847e5409
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1242/jcs.110460
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Indexed abstract
  accessed_at: '2026-12-18T21:52:24.624613Z'
  support: context_only
  summary: The record links wall crosslinks to the control of shape at the mother–bud
    neck and names the background in which the phenotype was apparent.
  snapshot_sha256: 4552a85583a6fcf009fab95e638ee65faf0d8f15a0b16d79a4ef2ec202a316b1
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1038/s41467-020-16764-x
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7289848/ — Abstract and Figures
    2 and 3
  accessed_at: '2026-12-18T21:52:24.624613Z'
  support: supports
  summary: The diameter of the septin ring at the mother–bud neck varies with cell
    volume.
  snapshot_sha256: e35ade151d40e98ceb4633bbf3e2f8b90b5456eb426967c9ebc84a39057e879e
- evidence_id: source-7
  kind: database
  reference: source:uniprot:s288c-crh1-utr2-json
  locator: https://rest.uniprot.org/uniprotkb/search — Reviewed entry and locus fields
  accessed_at: '2026-12-18T21:52:24.624613Z'
  support: context_only
  summary: P53301 maps to CRH1 at YGR189C. P32623 maps to UTR2 at YEL040W. Both are
    S288C proteins.
  snapshot_sha256: 6ebc2093658270a0cc27f4bd2d2bc89f07c465e0f785597bd5afeef72f4c71d5
- evidence_id: source-8
  kind: database
  reference: source:uniprot:P53301-json
  locator: https://rest.uniprot.org/uniprotkb/P53301.json — Protein, gene and proteome
  accessed_at: '2026-12-18T21:52:24.624613Z'
  support: context_only
  summary: The direct entry agrees with the S288C search for CRH1 at YGR189C. The
    entry version is 181 and the sequence version is 1.
  snapshot_sha256: ac995c5b2d33417c97ba41b25adf0576298b6e7b4ac11a4bd772b164f924b255
- evidence_id: source-9
  kind: database
  reference: source:uniprot:P32623-json
  locator: https://rest.uniprot.org/uniprotkb/P32623.json — Protein, gene and proteome
  accessed_at: '2026-12-18T21:52:24.624613Z'
  support: context_only
  summary: The direct entry agrees with the S288C search for UTR2 at YEL040W. The
    entry version is 190 and the sequence version is 3.
  snapshot_sha256: 90d4932132ea93693b9ab7cb72b3186ff5060e8c1a16b79ab6e7973a801c0f86
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR017168-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017168/ — Entry identity
  accessed_at: '2026-12-18T21:52:24.624613Z'
  support: context_only
  summary: The CRH-like family includes Crh1, Crh2 and homologues. The two reference
    protein records both cite this family.
  snapshot_sha256: dda7788e20f538d1250c00001ed4632179c2a5019cce57db9203126ff44ccc8b
- evidence_id: source-11
  kind: database
  reference: source:ncbi:taxonomy-cereibacter-budding-yeast-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — 1063 and 272943
  accessed_at: '2026-12-18T21:52:24.624613Z'
  support: context_only
  summary: NCBI records Rhodobacter sphaeroides as a synonym of Cereibacter sphaeroides
    and ATCC 17023 as a designation for strain 2.4.1.
  snapshot_sha256: 982210a54136a1783cbe4f8958ed98282ef59a2ee6fc7e0fc95da6a870561861
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000672, METPO:1000666
  accessed_at: '2026-12-18T21:52:24.624613Z'
  support: supports
  summary: The METPO class is a cell shape. PATO describes a particular case with
    two roughly spherical parts of equal size joined by a bar. The yeast description
    requires a constriction between lobes without imposing equality.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: pato.obo — PATO:0000918, PATO:0001334, PATO:0001876, PATO:0002008
  accessed_at: '2026-12-18T21:52:24.624613Z'
  support: supports
  summary: The METPO class is a cell shape. PATO describes a particular case with
    two roughly spherical parts of equal size joined by a bar. The yeast description
    requires a constriction between lobes without imposing equality.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
assessments:
- assessment_id: outline
  area: identity
  topic: Check what has the dumbbell shape
  outcome: supported
  summary: The original pol1 study locates the nucleus relative to the isthmus and
    names the shape of the cells. The geometry in PATO adds a criterion of equal size.
    This record keeps the observed two lobes and the constriction.
  target_ids:
  - METPO:1000672
  evidence_ids:
  - source-1
  - release-pato
  - release-metpo
- assessment_id: link
  area: graph
  topic: Distinguish chemical linkage from the presence of chitin
  outcome: supported
  summary: The biochemical studies identify the two transferases. The neck study distinguishes
    the presence of a chitin ring from its linkage to glucan. In the comparison with
    impaired septin organization, loss of those links permitted expansion of the neck.
  target_ids:
  - METPO:1000672
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-5
  - release-metpo
- assessment_id: size
  area: graph
  topic: Distinguish change during budding from variation across cells
  outcome: supported
  summary: Figure 2 in the neck study compares mean diameters at two stages of bud
    growth. The ring study measures variation in ring size across cells of different
    volumes. These observations answer different questions.
  target_ids:
  - METPO:1000672
  evidence_ids:
  - source-4
  - source-6
  - release-metpo
- assessment_id: family
  area: grounding
  topic: Match both proteins to the same family and strain
  outcome: supported
  summary: InterPro includes Crh1 and Crh2 in IPR017168. The reviewed entries and
    the strain search agree on both loci. The primary paper explicitly equates CRH2
    with UTR2. S288C is the reference strain for the proteins.
  target_ids:
  - METPO:1000672
  evidence_ids:
  - source-10
  - source-7
  - source-8
  - source-9
  - source-11
  - source-2
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 17 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 11 external files. External file counts are 11 awaiting
    receipt verification. Each record has its own event history and a linked source
    revision. The check compared generated pages and search entries with the written
    records.
  target_ids:
  - METPO:1000672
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
  - release-metpo
  - release-pato
findings: []
actions: []
links:
- research/dumbbell_shaped-causal-sources-2026-12-18.json
- research/dumbbell_shaped-causal-research-2026-12-18.md
- history/records/dumbbell_shaped/2026-12-18T215659Z-codex-221a67.yaml
limitations:
- A single narrow neck cannot establish equality of the two lobes. The description
  applies to the outline of the entire cell.
- The dependence on chitin–glucan links is clearest when septin organization is compromised.
  The graph does not assign the origin of the pol1 phenotype to either Crh protein.
- The reviewed S288C proteins establish the identities of the enzymes. They do not
  specify the sequences of the strains in the morphological comparisons.
tags:
- microbiology
- microbial-physiology
- dumbbell_shaped
- primary-evidence
```
