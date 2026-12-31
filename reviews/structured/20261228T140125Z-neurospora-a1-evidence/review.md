# What does the mating protein entry establish for Neurospora africana?

- Review: 20261228T140125Z-neurospora-a1-evidence
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T13:44:21Z
- Finished UTC: 2026-12-28T14:01:25Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Two Swiss-Prot releases agree on Q02292. The diagram of essential mating genes depicts N. crassa. The report about self-fertility in another species leaves the role of A-1 in N. africana unresolved.

## Scope And Provenance

Review the species, identity and evidence of function for the proposed A-1 candidate.

Selection: The record lacks a causal graph. The local release files give a specific candidate for a saprobic species mentioned in the earlier assessment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c98ddd779e75cb17850e757e835a5bb1a0a8807b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000613 | data/traits/physiology/unisexual_reproduction.yaml | maintained | unisexual reproduction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000613 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000613 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000613 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000613 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000613 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000613 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000613 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000613 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000613 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000613 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000613 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000613 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000613 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000613 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000613 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000613 | The discussion now identifies A-1 and explains why the comparative evidence leaves its role open. |
| validate history | passed | True | traitmech:000613 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000613 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000613 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000613 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000613 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000613 | All 395 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000613 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000613 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000613 | All 1002 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000613 | All 45 overlapping checks passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000613 | The writer accepted the change. Two negative checks rejected a missing reference and an invalid support value. |
| source check | passed | True | traitmech:000613 | All three excerpts match their sources. The diagram and the caption concern different species. The two protein records agree. |
| rendered | passed | True | traitmech:000613 | The page and index preserve the evidence, its qualifications and the open question. The priority table did not change. |
| taxonomy | passed | True | traitmech:000613 | All 1002 examples resolve. The 88 label warnings on other records are identical to those before the change. The edited record has no canonical example. |
| qc | passed | True | traitmech:000613 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000613 | All 125 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000613 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000613 | Both versions give the same 20 recommendations for pH and salinity traits. All priority scores and actions agree. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which species does Q02292 identify?

identity: supported. Targets: traitmech:000613.

The organism code in both headers agrees with the NCBI species label. The headers identify no experimental strain.

### What do the asterisks mean?

evidence: supported. Targets: traitmech:000613.

The drawing concerns N. crassa. The caption does not identify the essential genes of N. africana.

### Why keep the capital A?

nomenclature: supported. Targets: traitmech:000613.

The terminology review distinguishes mat A from mat a. The introduction uses A-1 for N. africana. The protein label is consistent with that usage.

### How many independent observations are available?

provenance: supported. Targets: traitmech:000613.

The two releases describe one entry. The introduction and the review cite the same paper for the N. africana example.

### What does a result in another species establish?

scope: supported. Targets: traitmech:000613.

The cited comparison asks if the mat A region suffices in another species. The requirement for the A-1 protein in its native species remains open.

### Does a specific protein account for the phenotype?

graph: concern. Targets: traitmech:000613.

Protein identity alone cannot establish a causal role or identify the genetic contributors to the offspring.

## Findings

### role: The role of A-1 in unisexual reproduction remains unresolved

major / open / confirmed; issue key: unisexual-reproduction-mechanism-and-examples.

The reported result concerns a region in another fungus. The available evidence cannot link this accession to the completion of a sexual cycle with genetic contribution from a single mating type in N. africana.

## Recommended Actions And Acceptance Checks

### check-role

Assess the original N. africana evidence for the role of A-1 and the mating type of the genetic contributors.

- Verify the source strain and protein identity in the study.
- Check that the study links the protein to reproduction in that organism and identifies the contributing mating type.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/unisexual_reproduction.yaml; Second discussion and three evidence entries | supports | The record gives a candidate accession and leaves the role of A-1 in unisexual reproduction open. |
| prior | reviews/structured/20261226T223720Z-saprobic-fungi-fruiting-and-parentage/review.yaml; Finding on mating type contribution | context_only | The earlier review distinguishes spore production from the genetic contribution to individual spores. |
| figure | research/unisexual_reproduction-mating-type-sources-2026-12-28.json; Klix et al., Figure 1 and note 2 (p. 895), discussion on p. 901 and references 29 and 30 on p. 904 | supports | The asterisks in the Neurospora row mark genes in N. crassa. The legend groups four other species by the reported mating genes. |
| naming | research/unisexual_reproduction-mating-type-sources-2026-12-28.json; Czaja et al., introduction citing Glass and Smith (1994) | context_only | The authors describe mat A-1 in N. africana. They studied another fungus. |
| region | research/unisexual_reproduction-mating-type-research-2026-12-28.md; What did the comparison test? | partial | The review describes a test of self-fertility in another species. It leaves native function unresolved. |
| species | NCBITaxon:5143; NCBI Taxonomy, 12 July 2026. Label and rank | supports | The taxon is a species with the label Neurospora africana. |
| swiss03 | https://ftp.uniprot.org/pub/databases/uniprot/previous_releases/release-2026_03/knowledgebase/uniprot_sprot-only2026_03.tar.gz; Swiss-Prot 2026_03 canonical FASTA, Q02292 | supports | The header names mating type protein A-1, gene MTA-1 and N. africana. It gives no study strain. |
| swiss04 | https://ftp.uniprot.org/pub/databases/uniprot/current_release/knowledgebase/complete/uniprot_sprot.fasta.gz; Swiss-Prot 2026_04 canonical FASTA, Q02292 | supports | The header names mating type protein A-1, gene MTA-1 and N. africana. It gives no study strain. |
| scope | research/unisexual_reproduction-mating-type-sources-2026-12-28.json; Comparison and limitations | supports | Both releases have the same entry digest. Two texts refer to Glass and Smith as their source. Neither pair supplies independent functional replication. |

## Limits And Additional Notes

- The reviewed protein name and species establish an accession candidate. FASTA omits the study strain, primary role evidence and entry history. The version field SV refers to the sequence.
- The 1994 study was available only through citations. Its observations could not be checked directly. The two secondary accounts that cite it are dependent.
- The drawing concerns N. crassa. A report about self-fertility in a different fungus cannot identify a requirement in N. africana or establish the genetic contribution to its spores.
- The search included hidden and ignored local sources and 7,452 objects. Uncached catalog items, large files, unsupported formats and image-only passages limit coverage.
- Two optional priority tests failed on both the preceding and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T140125Z-neurospora-a1-evidence
kind: record
repository: CultureBotAI/TraitMech
title: What does the mating protein entry establish for Neurospora africana?
started_at: '2026-12-28T13:44:21Z'
finished_at: '2026-12-28T14:01:25Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the two release files, the NCBI taxonomy,
    the cited passages and the original figure against the record and page.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Two Swiss-Prot releases agree on Q02292. The diagram of essential mating
  genes depicts N. crassa. The report about self-fertility in another species leaves
  the role of A-1 in N. africana unresolved.
scope:
  description: Review the species, identity and evidence of function for the proposed
    A-1 candidate.
  selection: The record lacks a causal graph. The local release files give a specific
    candidate for a saprobic species mentioned in the earlier assessment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000613
  exclusions:
  - target: Original study by Glass and Smith (1994)
    reason: The checked local materials cite that paper but do not supply its experimental
      report.
source:
  git_revision: c98ddd779e75cb17850e757e835a5bb1a0a8807b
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
    sha256: 4d2a36956af9a06eb25445af5be0044e96fd25c8b8971c75806595adba7650c5
    role: context
  - path: app/dashboard/priority.html
    sha256: 4912206cc4c6431000249457260525a6076fde171d48ea4d13418f51c209b901
    role: context
  - path: app/discussions/data.js
    sha256: 24f43bbfe41406e0363f0315fae81e7bffaa289ef5b81505e15b46416f2cef88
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
  - path: dashboard/index.html
    sha256: f4a22a261879be8be11436bbc48e1c345beaac89c3d3d9415e64720a03b0014e
    role: context
  - path: data/traits/physiology/homothallism.yaml
    sha256: c9efcbf7fbc470987c5abbd811cf9292e4f5b7d49542f57cc43ce25be8856abb
    role: context
  - path: data/traits/physiology/parasexuality.yaml
    sha256: 4a52c72a6eae95ac75f7afab2c880dbbde66ede4d369096c8a639a0ec2410363
    role: context
  - path: data/traits/physiology/primary_homothallism.yaml
    sha256: e1d6e339661fd8b643dadbf8bb8aeb3f1ff77f0d47bb56b3f89850cd348cd8ec
    role: context
  - path: data/traits/physiology/pseudohomothallism.yaml
    sha256: 1aa60107619a223663411c2ef94883791c61ca6ec9296509a766c37b92613147
    role: context
  - path: data/traits/physiology/unisexual_reproduction.yaml
    sha256: 4b0b869af8d02a5e5463374816374bbd650b863a90f60379cfec2df30b9e5583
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/unisexual_reproduction/2026-10-05T044954Z-codex-86f6d0.yaml
    sha256: 4bc140452bbca6bb486d9cc23dfee66b139c6aa04bcaa1ed654ca16ad2ae0695
    role: context
  - path: history/records/unisexual_reproduction/2026-10-05T050532Z-codex-d05aa9.yaml
    sha256: 702a02d4e88340154125a6d948e8c7e58398ef7ea73376d519db630eacd05e63
    role: context
  - path: history/records/unisexual_reproduction/2026-12-26T223107Z-codex-d3995d.yaml
    sha256: ff0a4ac3d7455335a9f2b1deee1a2ab4f3b3df7b9e643ea632ca4d99ca689783
    role: context
  - path: history/records/unisexual_reproduction/2026-12-28T135421Z-codex-0a0cb4.yaml
    sha256: 4dd4f01c4bea6657aa160e5bd9a5cd5eab6d1d1a77dc30a8f0390311a0767db8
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
  - path: pages/browse.html
    sha256: 040fe571656e8d4989f9ccfe38bcd13148a035314d9d2922d4effa8720a4eb4e
    role: context
  - path: pages/category/ecology.html
    sha256: b4aedfd469b87b66af763dd792857068128d6a32a18b6b1096e6d90f16fb93e9
    role: context
  - path: pages/category/environment.html
    sha256: 4667abdf2251cc5d4875e28f1aceff90550328d4ce25ac8627d1642858198419
    role: context
  - path: pages/category/genomics.html
    sha256: 63871ccd9d316744c41613835d882733620efb75bc25e62538be0199563d4ad8
    role: context
  - path: pages/category/metabolism.html
    sha256: 3cd8be17bcf3a356b009f01e0e6601582f51782958458a7843f4ed63b08ff8ae
    role: context
  - path: pages/category/morphology.html
    sha256: 96a564e348a6e0d5c82680059332bbfe7355d912c6b2928cc7166249420d5ba0
    role: context
  - path: pages/category/observation.html
    sha256: 7dce50eaefb3824f1f242fa5197747df16c745173f246d70565f90e63b4798ee
    role: context
  - path: pages/category/other.html
    sha256: 793cf3a0d59078b20d7acd8569bde5dfd2dc7a25376cc0937a035284129e4e7a
    role: context
  - path: pages/category/physiology.html
    sha256: bbb5cd1e929d525725f25b3afb8885a3566401190b5e3df70658093b7f9252e9
    role: context
  - path: pages/category/quantitative_property.html
    sha256: f02fb5a29b6eb19438a7b1feeb0053fc0ba4425c744cfd8042629d0c9246760d
    role: context
  - path: pages/category/upper.html
    sha256: 7b0fbd3e713d0720fa5e67da78b33936063b1b418830e6bc31083acfd5c2c83c
    role: context
  - path: pages/data/traits.json
    sha256: 40f45e15c6746138f93b63ab1725e18b6f6ed22338980e6ddf37d5fa2c2d4eda
    role: context
  - path: pages/graph.html
    sha256: 2756a44b78ae992bfb9bf17ccaaf1325501d7d47d9904dcbfb1503be46547a75
    role: context
  - path: pages/index.html
    sha256: 5bc0cdd9ae7f4c3e74574dbbb2add3ce772017135a9a6e7251e7e4f67cc7a0f1
    role: context
  - path: pages/map.html
    sha256: a217838b2cda80a67e6311112474e23dbbeca346ff6fec635baa00c0883547b7
    role: context
  - path: pages/sequence-map.html
    sha256: 5c202cf16d6eb3c66ed91a88d7ba279ec222fa9da4a538756b7121475b06120c
    role: context
  - path: pages/traits/physiology/unisexual_reproduction.html
    sha256: eb8ad29756452696870b9f7fd32a81ad97d60436aed42d0c102d4b8251344a0c
    role: context
  - path: pages/umap.html
    sha256: 3d2cc22041831f95e135d57bb618d975c559aacf98bb26e26783c7fe52a4f40b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: de7bb457785234c49641a43e64b5ba33717d6e2fc28bad3f0ab2f3f9e698bba4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d49cba59643e3eebfad15673212fcb6f2a995706f32a077bf77323b54fbf8cd6
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 91eb059c7e386306310e263aac934a09ae5ae619b86c99c4c1552140ff7a1a65
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/paedogamy-evidence-research-2026-12-26.md
    sha256: 0e18678ae856b4b84baf54c19c4bc0ee6f91ff372c18b948a0fb8d28b9c25c7f
    role: context
  - path: research/paedogamy-evidence-sources-2026-12-26.json
    sha256: f4589d5bd48c646fc172244ade713a156156a628dd168fa3112a9f25c6eb22e9
    role: context
  - path: research/primary_homothallism-causal-research-2026-12-16.md
    sha256: 86f966989d1c56e23f9b8543cadb46d36eba13fd0f73b85f72bb515043dd85f9
    role: context
  - path: research/primary_homothallism-causal-sources-2026-12-16.json
    sha256: efd648dec207288eb97d36c12cfa9dcf94f6e75711493138496732ffe198ea7b
    role: context
  - path: research/unisexual_reproduction-mating-type-research-2026-12-28.md
    sha256: f2be18b7d1f1cdadfd642633ebb9b9207c9ac33c1e0339595fe5f746802d3ab2
    role: context
  - path: research/unisexual_reproduction-mating-type-sources-2026-12-28.json
    sha256: bd037a830f0bf83a0c811266f17311bbb435491f180f70dbfe758825549ec606
    role: context
  - path: research/unisexual_reproduction-mechanism-followup-2026-12-19.json
    sha256: 55b115b7756aa02457d21f0ec28ead92140a174b766d36a1c88e7a078774d692
    role: context
  - path: research/unisexual_reproduction-mechanism-followup-2026-12-19.md
    sha256: 0b0de969d7d2c2645ffb75f2361f74679702cd8a5c1ab112acc1d48c0e15e263
    role: context
  - path: research/unisexual_reproduction-parentage-research-2026-12-26.md
    sha256: db69b417697094312dbebcea7044b5d80a012bf755e9e66d1fde9a8e9d1a79ad
    role: context
  - path: research/unisexual_reproduction-parentage-sources-2026-12-26.json
    sha256: ecef9828b44e4bb2a03200f73ff6ce85236622b9a6be5f1ea1e1ddf1ff7406bc
    role: context
  - path: reviews/structured/20261226T092935Z-huntiella-unisexual-evidence/review.md
    sha256: 844488210c61284cab377c225beb01747d8fbb6706d3d985f2af8270726cbd66
    role: context
  - path: reviews/structured/20261226T092935Z-huntiella-unisexual-evidence/review.yaml
    sha256: f02e0421c32c24ad99a169a8c6fc1157ca0ed6e781b3a8213c3eecbdcd4f9257
    role: context
  - path: reviews/structured/20261226T223720Z-saprobic-fungi-fruiting-and-parentage/review.md
    sha256: dd3d1834650066f18d95207de3958a23e8d23ce35eeb4cfecabe8195b6fa7cfb
    role: context
  - path: reviews/structured/20261226T223720Z-saprobic-fungi-fruiting-and-parentage/review.yaml
    sha256: 67c6d2a8b66b0a67cc112ad4eb56926344fb0ee73dbda547279851187eab194a
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_unisexual_reproduction_trait.py
    sha256: 706cda98405516993d94c3317ad67c874c997b24e30220ff1b6e30a6d2ee51a1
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
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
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
  - path: src/traitmech/validation/pathway_links.py
    sha256: 0e0c97a353437fa9214347a75dc8596d0f56c4e984c6d208a326d8f3246bd470
    role: context
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_unisexual_reproduction_trait.py
    sha256: 4a94983369bea5eb5586cf88ad53dfce8489051be449a19dc54ae8732f509974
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
  target_id: traitmech:000613
  path: data/traits/physiology/unisexual_reproduction.yaml
  label: unisexual reproduction
  ownership_note: Trace the primary Neurospora africana references and assess whether
    same-type genetic parentage is linked to a causal mechanism in this saprobe. Distinguish
    fertility from identity of the genetic contributors.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - traitmech:000613
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion now identifies A-1 and explains why the comparative evidence
    leaves its role open.
  target_ids:
  - traitmech:000613
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000613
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
  - traitmech:000613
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
  - traitmech:000613
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000613
  command: just validate data/traits/physiology/unisexual_reproduction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000613
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 395 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000613
  command: uv run --offline pytest -q --tb=short tests/test_add_unisexual_reproduction_trait.py
    tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py
    tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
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
  - traitmech:000613
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000613
  command: just validate-strict data/traits/physiology/unisexual_reproduction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 1002 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000613
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 overlapping checks passed for discussion anchors and data, curation
    events, and offline snippet verification.
  target_ids:
  - traitmech:000613
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The writer accepted the change. Two negative checks rejected a missing
    reference and an invalid support value.
  target_ids:
  - traitmech:000613
  command: Run the guarded writer and inspect evidence and anchors
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All three excerpts match their sources. The diagram and the caption concern
    different species. The two protein records agree.
  target_ids:
  - traitmech:000613
  command: Compare three excerpts, the figure, its citations and both protein entries
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page and index preserve the evidence, its qualifications and the open
    question. The priority table did not change.
  target_ids:
  - traitmech:000613
  command: Compare the record and discussion with their rendered versions
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 1002 examples resolve. The 88 label warnings on other records are identical
    to those before the change. The edited record has no canonical example.
  target_ids:
  - traitmech:000613
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000613
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 125 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000613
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
  - traitmech:000613
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All priority scores and actions agree. The two assertions failed on the same lines
    for both revisions.
  target_ids:
  - traitmech:000613
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/unisexual_reproduction.yaml
  locator: Second discussion and three evidence entries
  accessed_at: '2026-12-28T14:01:25Z'
  support: supports
  summary: The record gives a candidate accession and leaves the role of A-1 in unisexual
    reproduction open.
  snapshot_sha256: 4b0b869af8d02a5e5463374816374bbd650b863a90f60379cfec2df30b9e5583
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T223720Z-saprobic-fungi-fruiting-and-parentage/review.yaml
  locator: Finding on mating type contribution
  accessed_at: '2026-12-28T14:01:25Z'
  support: context_only
  summary: The earlier review distinguishes spore production from the genetic contribution
    to individual spores.
  snapshot_sha256: 67c6d2a8b66b0a67cc112ad4eb56926344fb0ee73dbda547279851187eab194a
- evidence_id: figure
  kind: record_content
  reference: research/unisexual_reproduction-mating-type-sources-2026-12-28.json
  locator: Klix et al., Figure 1 and note 2 (p. 895), discussion on p. 901 and references
    29 and 30 on p. 904
  accessed_at: '2026-12-28T14:01:25Z'
  support: supports
  summary: The asterisks in the Neurospora row mark genes in N. crassa. The legend
    groups four other species by the reported mating genes.
  snapshot_sha256: bd037a830f0bf83a0c811266f17311bbb435491f180f70dbfe758825549ec606
- evidence_id: naming
  kind: record_content
  reference: research/unisexual_reproduction-mating-type-sources-2026-12-28.json
  locator: Czaja et al., introduction citing Glass and Smith (1994)
  accessed_at: '2026-12-28T14:01:25Z'
  support: context_only
  summary: The authors describe mat A-1 in N. africana. They studied another fungus.
  snapshot_sha256: bd037a830f0bf83a0c811266f17311bbb435491f180f70dbfe758825549ec606
- evidence_id: region
  kind: record_content
  reference: research/unisexual_reproduction-mating-type-research-2026-12-28.md
  locator: What did the comparison test?
  accessed_at: '2026-12-28T14:01:25Z'
  support: partial
  summary: The review describes a test of self-fertility in another species. It leaves
    native function unresolved.
  snapshot_sha256: f2be18b7d1f1cdadfd642633ebb9b9207c9ac33c1e0339595fe5f746802d3ab2
- evidence_id: species
  kind: authority
  reference: NCBITaxon:5143
  locator: NCBI Taxonomy, 12 July 2026. Label and rank
  accessed_at: '2026-12-28T14:01:25Z'
  support: supports
  summary: The taxon is a species with the label Neurospora africana.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: swiss03
  kind: database
  reference: https://ftp.uniprot.org/pub/databases/uniprot/previous_releases/release-2026_03/knowledgebase/uniprot_sprot-only2026_03.tar.gz
  locator: Swiss-Prot 2026_03 canonical FASTA, Q02292
  accessed_at: '2026-12-28T14:01:25Z'
  support: supports
  summary: The header names mating type protein A-1, gene MTA-1 and N. africana. It
    gives no study strain.
  snapshot_sha256: a9c3496aa727e61d25d9e1291c9ba28d2c2ad19c0e26569dc083d53ec4169536
- evidence_id: swiss04
  kind: database
  reference: https://ftp.uniprot.org/pub/databases/uniprot/current_release/knowledgebase/complete/uniprot_sprot.fasta.gz
  locator: Swiss-Prot 2026_04 canonical FASTA, Q02292
  accessed_at: '2026-12-28T14:01:25Z'
  support: supports
  summary: The header names mating type protein A-1, gene MTA-1 and N. africana. It
    gives no study strain.
  snapshot_sha256: ee99d69f61547d4730fb5e3f71fa574447fbf51f7e841704a3b0f18b98321ac5
- evidence_id: scope
  kind: record_content
  reference: research/unisexual_reproduction-mating-type-sources-2026-12-28.json
  locator: Comparison and limitations
  accessed_at: '2026-12-28T14:01:25Z'
  support: supports
  summary: Both releases have the same entry digest. Two texts refer to Glass and
    Smith as their source. Neither pair supplies independent functional replication.
  snapshot_sha256: bd037a830f0bf83a0c811266f17311bbb435491f180f70dbfe758825549ec606
assessments:
- assessment_id: organism
  area: identity
  topic: Which species does Q02292 identify?
  outcome: supported
  summary: The organism code in both headers agrees with the NCBI species label. The
    headers identify no experimental strain.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - species
  - swiss03
  - swiss04
- assessment_id: figure
  area: evidence
  topic: What do the asterisks mean?
  outcome: supported
  summary: The drawing concerns N. crassa. The caption does not identify the essential
    genes of N. africana.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - figure
  - record
- assessment_id: case
  area: nomenclature
  topic: Why keep the capital A?
  outcome: supported
  summary: The terminology review distinguishes mat A from mat a. The introduction
    uses A-1 for N. africana. The protein label is consistent with that usage.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - naming
  - record
  - swiss04
- assessment_id: independence
  area: provenance
  topic: How many independent observations are available?
  outcome: supported
  summary: The two releases describe one entry. The introduction and the review cite
    the same paper for the N. africana example.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - naming
  - region
  - scope
- assessment_id: sufficiency
  area: scope
  topic: What does a result in another species establish?
  outcome: supported
  summary: The cited comparison asks if the mat A region suffices in another species.
    The requirement for the A-1 protein in its native species remains open.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - region
  - naming
  - scope
- assessment_id: role
  area: graph
  topic: Does a specific protein account for the phenotype?
  outcome: concern
  summary: Protein identity alone cannot establish a causal role or identify the genetic
    contributors to the offspring.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - prior
  - record
  - scope
  - swiss04
findings:
- finding_id: role
  issue_key: unisexual-reproduction-mechanism-and-examples
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The role of A-1 in unisexual reproduction remains unresolved
  description: The reported result concerns a region in another fungus. The available
    evidence cannot link this accession to the completion of a sexual cycle with genetic
    contribution from a single mating type in N. africana.
  target_ids:
  - traitmech:000613
  field_paths:
  - causal_graphs
  - discussions#unisexual-reproduction-mechanism-and-examples
  evidence_ids:
  - record
  - region
  - naming
  - scope
  - swiss04
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/unisexual_reproduction.yaml
    role: authoritative trait record
actions:
- action_id: check-role
  description: Assess the original N. africana evidence for the role of A-1 and the
    mating type of the genetic contributors.
  finding_ids:
  - role
  target_ids:
  - traitmech:000613
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/unisexual_reproduction.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the source strain and protein identity in the study.
  - Check that the study links the protein to reproduction in that organism and identifies
    the contributing mating type.
links:
- research/unisexual_reproduction-mating-type-sources-2026-12-28.json
- research/unisexual_reproduction-mating-type-research-2026-12-28.md
- history/records/unisexual_reproduction/2026-12-28T135421Z-codex-0a0cb4.yaml
- reviews/structured/20261226T223720Z-saprobic-fungi-fruiting-and-parentage/review.yaml
- research/unisexual_reproduction-mechanism-followup-2026-12-19.json
- research/unisexual_reproduction-parentage-sources-2026-12-26.json
limitations:
- The reviewed protein name and species establish an accession candidate. FASTA omits
  the study strain, primary role evidence and entry history. The version field SV
  refers to the sequence.
- The 1994 study was available only through citations. Its observations could not
  be checked directly. The two secondary accounts that cite it are dependent.
- The drawing concerns N. crassa. A report about self-fertility in a different fungus
  cannot identify a requirement in N. africana or establish the genetic contribution
  to its spores.
- The search included hidden and ignored local sources and 7,452 objects. Uncached
  catalog items, large files, unsupported formats and image-only passages limit coverage.
- Two optional priority tests failed on both the preceding and revised corpus.
tags:
- microbiology
- fungi
- reproduction
```
