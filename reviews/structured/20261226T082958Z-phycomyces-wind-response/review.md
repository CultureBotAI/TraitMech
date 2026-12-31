# Which Phycomyces strain grew into the wind?

- Review: 20261226T082958Z-phycomyces-wind-response
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T08:20:57Z
- Finished UTC: 2026-12-26T08:29:58Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The moving-barrier study establishes windward growth in wild-type Phycomyces blakesleeanus NRRL 1555(-). The evidence supports the new example. It leaves the local cause of bending unresolved.

## Scope And Provenance

Review the canonical example and assess whether the available wind studies support a causal graph.

Selection: The archived primary article names the strain. Two independent sources clarify wild provenance and the taxonomic identifier.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 115182db827ab0f330c50c9e553fef3a7d798a4f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000600 | data/traits/physiology/rheotropism.yaml | maintained | rheotropism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000600 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000600 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000600 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000600 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000600 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000600 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000600 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000600 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000600 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000600 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000600 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000600 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000600 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000600 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000600 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000600 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000600 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000600 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000600 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000600 | The dashboard reflects the new curation timestamp and 946 records with graphs. |
| focused tests | passed | True | traitmech:000600 | All 235 focused tests passed, including rheotropism, canonical examples and physical evidence checks. |
| history recheck | passed | True | traitmech:000600 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000600 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000600 | The structural canonical example audit passed with ontology lookups disabled. The strain name was checked separately against the archived taxonomy record. |
| candidate | passed | True | traitmech:000600 | The excerpt for the new example and the earlier excerpt about laminar wind matched the archived abstracts. The named strain passed the local example audit with the archived UniProt alternate label. No live taxonomy lookup was made. |
| product comparison | passed | True | traitmech:000600 | The generated page has the example, all four evidence items and the updated question. The priority score decreased from 58 to 28 after the example was added. The graph reports were unchanged. |
| qc | passed | True | traitmech:000600 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000600 | The 94 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### How was growth direction measured?

identity: supported. Targets: traitmech:000600.

Both illustrated moving-barrier paths lead into the wind, even though only one leads toward the barrier. The earlier transverse wind abstract distinguishes a change in direction from a change in the rate of growth in a longitudinal wind. A separate laminar flow study also reports growth into the wind.

### Which culture is supported?

grounding: supported. Targets: traitmech:000600.

The Methods identify wild-type NRRL1555(-). Shakya and Idnurm include NRRL1555 among wild isolates. The archived UniProt strain record 763407 lists the minus name and species parent 4837. The example stays with the moving-barrier report. The laminar wind abstract does not identify a strain.

### What conclusions survive the discrepancies in the paper?

evidence: supported. Targets: traitmech:000600.

The abstract and page 840 assign Figure 2C to counterclockwise motion. The arrows in panels B and C point in opposite directions. The caption contradicts the Results for C. All five clockwise entries in Table I are negative and all four counterclockwise entries are positive. Their signs support the direction comparison without relying on the inconsistent stationary mean or treating two pictured paths as population values.

### Where could humidity matter?

scope: supported. Targets: traitmech:000600.

Greater humidity can increase extensibility. The equilibrium angle study reports a joint effect of wind and gravity and challenges the predicted relation to humidity. Neither study measures unequal extension of the two sides as bending begins.

### What changes locally to make the stalk bend?

graph: concern. Targets: traitmech:000600.

The authors could not distinguish a change in mass transfer from receptor sensing. The moving barrier changes the environment, and the recorded path is the outcome. The load measurements do not locate a difference between flanks that drives this outcome.

## Findings

### growth-asymmetry: The cause of windward growth remains unresolved

major / open / confirmed; issue key: rheotropism-local-cause-of-bending.

The strain and paths are documented. Whole-stalk extension and a calculated flow gradient cannot establish which local change makes the stalk bend. The primary study leaves multiple explanations open.

## Recommended Actions And Acceptance Checks

### check-bending-driver

Check for direct evidence that a local change in an identified organism accounts for the direction of growth in flow.

- Distinguish windward growth from barrier avoidance and a change in average extension.
- Match the driver and the measured outcome to the same organism. Verify function and taxon-specific protein examples for any molecular mechanism.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| gasarchive | doi:10.1085/jgp.79.5.835; https://pmc-oa-opendata.s3.amazonaws.com/PMC2215502.1/PMC2215502.1.pdf — Gamow and Böttger, abstract on page 835, strain on page 836, stationary measurement on page 837, Figure 2 on page 839, Results and Table I on page 840, Figures 3–5 and discussion on pages 841–847. | supports | The initial paths in moving air point upwind. The Results assign the positive illustrated displacement to counterclockwise rotation despite a conflicting negation in the Figure 2C caption. The signs in Table I agree across the moving groups. The whole-stalk extension test leaves the relative growth of the two sides unresolved. |
| windpub | doi:10.1007/bf00397538; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24258181&amp;retmode=xml — PubMed abstract, PMID 24258181, laminar airflow and ethylene comparison. | supports | Growth turned upwind within 2–4 minutes. Added ethylene did not prevent the response. The abstract supplies no strain name. |
| avoidhtml | doi:10.1085/jgp.66.1.67; https://pmc.ncbi.nlm.nih.gov/articles/PMC2226190/ — Journal abstract, transverse and longitudinal wind responses. | context_only | Transverse wind changes growth direction. Longitudinal wind changes growth rate transiently. The proposed gas and sensor remain hypothetical. |
| anglehtml | doi:10.1085/jgp.84.5.727; https://pmc.ncbi.nlm.nih.gov/articles/PMC2228755/ — Journal abstract, anemogeotropic equilibrium angle. | context_only | With gravity and wind acting together, the angle from vertical increases with humidity and wind speed. This challenges a prediction of the proposed transfer model. |
| humiditypub | doi:10.1104/pp.76.1.275; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16663814&amp;retmode=xml — PubMed abstract, wind humidity and stage IVb mechanical measurements. | context_only | Wall extensibility increases after exposure to more humid wind and decreases when humidity drops. The abstract gives no comparison of the two flanks during bending. |
| taxonomy | source:uniprot:taxonomy-763407-json; https://rest.uniprot.org/taxonomy/763407.json — UniProt Taxonomy 763407, active strain record, scientific name, other names and parent. | supports | The alternate name gives Phycomyces blakesleeanus NRRL 1555(-) at strain rank, with species parent 4837. This identifies the strain independently of the response. |
| shakya2014web | DOI:10.1128/EC.00203-13; https://journals.asm.org/doi/pdf/10.1128/ec.00203-13 — Shakya and Idnurm, DOI:10.1128/EC.00203-13, archived extraction of the publisher PDF, Materials and Methods, first page, lines 55–60. | supports | The listed wild isolates include the standard laboratory strain NRRL1555. A56 is the stated exception. The wind study and taxonomy record supply the minus designation. |

## Limits And Additional Notes

- This example applies to the moving-barrier study. The other three records of growth in flow retain their original experimental scope. The two liquid-flow excerpts were outside this check.
- A moving barrier can elicit concurrent responses. Neither the calculated gradient nor a change in extensibility of the whole stalk identifies the local cause of bending.
- The printed numbers for the stationary mean disagree. The moving groups also have small differences between the reported means and the arithmetic means of printed integers. Use the directions and illustrated paths only.
- Four prior local receipts record pending publication. Registration of the three other objects remains unverified. All evidence was read locally.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T082958Z-phycomyces-wind-response
kind: record
repository: CultureBotAI/TraitMech
title: Which Phycomyces strain grew into the wind?
started_at: '2026-12-26T08:20:57Z'
finished_at: '2026-12-26T08:29:58Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original paths and angle table, the
    strain attribution, the independent taxonomy record and the rendered example.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The moving-barrier study establishes windward growth in wild-type Phycomyces
  blakesleeanus NRRL 1555(-). The evidence supports the new example. It leaves the
  local cause of bending unresolved.
scope:
  description: Review the canonical example and assess whether the available wind
    studies support a causal graph.
  selection: The archived primary article names the strain. Two independent sources
    clarify wild provenance and the taxonomic identifier.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000600
  exclusions:
  - target: Liquid flow studies
    reason: The Botrytis and Aspergillus excerpts were outside this source check.
  - target: External equivalences and hierarchy
    reason: This review addresses the Phycomyces example and its mechanism.
source:
  git_revision: 115182db827ab0f330c50c9e553fef3a7d798a4f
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
    sha256: 0e0c76da50cd13990e94d64d0aa8b9f2198177ca16cafb040c64fd9462ec89bb
    role: context
  - path: app/dashboard/priority.html
    sha256: b1209a522f148a2e4a418b8e4112c454488793ed666b11fa19d3919e84ce66df
    role: context
  - path: app/dashboard/priority.json
    sha256: 1bb4997ec194eb2aedc4b7df882fb7df3ab3379e7ff47a5ef4c560670558b1a1
    role: context
  - path: app/discussions/data.js
    sha256: 492733d784bbc5bceddf5f7b381526790f4be723e631d1c3db918c8e7004aa27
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
    sha256: eb636d944ff5e9bc64cfd0d782678caad38c35a43481ffa05c1fd6c6a120d449
    role: context
  - path: data/traits/physiology/aerotropism.yaml
    sha256: dde63174b81c32bc919e4f4c8b65009b106a21bfbf642bb92f6782fecd1bbe99
    role: context
  - path: data/traits/physiology/gravitropism.yaml
    sha256: b6b85031e6d14aa762744b31fd70d45ae0b7c551154bf9f94dcbb7cfbb3c1960
    role: context
  - path: data/traits/physiology/phototropism.yaml
    sha256: 86c5566fee2e948a98d66d206252efd8d2c154cc6e8808adca68837ae06fcc20
    role: context
  - path: data/traits/physiology/rheotropism.yaml
    sha256: af7dc5cf1d8ca0e5435f3f415e2a8acd7e5d27ad297e405c2b5ba855bf8da6df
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
  - path: history/records/rheotropism/2026-10-04T164645Z-codex-e13da9.yaml
    sha256: cdb9ab4830186a49f0487a432cf60d231b7bac2557a6e17797bf9e06a78bb4a7
    role: context
  - path: history/records/rheotropism/2026-12-26T082428Z-codex-4cf4c4.yaml
    sha256: 56b358dee7ee2a46ee2dc7d5891b4fb76410473a8828b8b0bbbde217519b53f1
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
    sha256: a31dc45c54614c14d31a8744bac579b7e28af7c2c79f2d964b2220951b5d4d3a
    role: context
  - path: pages/category/ecology.html
    sha256: c051a9b2853456a99e11ee07e6c535a9d8db66105e8c166dca4f5ebdc471190f
    role: context
  - path: pages/category/environment.html
    sha256: df166ae3f061758d0bb3a254f7a7c41e88246cf3e5b5fe71ef906d144445a907
    role: context
  - path: pages/category/genomics.html
    sha256: 02454bada3422ad93ee0d358ece45ccc1ac4b00f9634720afb2b6cf824e33082
    role: context
  - path: pages/category/metabolism.html
    sha256: 57d7254ecbcaf109e45cafbb63801d3e25503c4db43ab53f5a2f3295c484bd13
    role: context
  - path: pages/category/morphology.html
    sha256: ec2ebb0628de5daceedb50ca59f4a58053e8470c0e32934929b5065f457f6745
    role: context
  - path: pages/category/observation.html
    sha256: 9ae74456c5f7731d0e5c57089fa006f15d27ce623dbed15616e7a2e07acd607f
    role: context
  - path: pages/category/other.html
    sha256: 9c13fc116a32d47e8df363a987c21d4c2646445b9a57f0ca79dcf1cefd96457a
    role: context
  - path: pages/category/physiology.html
    sha256: 2c5e4ce4a3512e4c10ceca74a173c76d4726121fb9308266f69805eeb9435c64
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 3b4a17f696eb2620d8eb3d18bb4fe4320600ff7d75d3a6e06a290d2f40f7dcf8
    role: context
  - path: pages/category/upper.html
    sha256: d4792b9ae7932383e90d803a8506c6578bca241a598b6b12fc918358b37d9236
    role: context
  - path: pages/data/traits.json
    sha256: f58d2854c0a70acc3d0a9ecb4569b22de33c6f544da0b4cf952e2154bbb35786
    role: context
  - path: pages/graph.html
    sha256: 60db2b93fb72f35ca7339b1470463ee4c71bdca5e6244f9264ab28dcd26697a1
    role: context
  - path: pages/index.html
    sha256: e3b0a2a464d02c80d61d511bc33f30467c8e280d41db021091ccaf9753a8098d
    role: context
  - path: pages/map.html
    sha256: fa8e3d85801e529c719a9220ae6bebf61700b62447fe2bf7f4512dce642cc422
    role: context
  - path: pages/sequence-map.html
    sha256: 9e307d1b37fae603e8f9bab7cad5f58dceaca8e5f637b07b9c6ec12ff71af757
    role: context
  - path: pages/traits/physiology/rheotropism.html
    sha256: 8019bd7e1a8ee92aafa28835de12c8cc813897859b2ec9793b93d80e40fcd621
    role: context
  - path: pages/umap.html
    sha256: 2dfc9d3ce7b8445a6694817d52a2d779654da2ed514324ad79be0b7201b411a8
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 1140a48b330532ecc1992a1d1416c8ee2a4f0c444d3ba361a899b581a1bf9eaf
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 190e0817457cce8da8280056df9543600303ddabb01b2cf13faf0f730a17c99f
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b05aeddd2b8318c19199dacc2e8ab01cae253558c4dad3734ea63e4f83295e02
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 35f949a65cb2e17dcab5621809200d5b896ffcc7d5a9ec078e0a81a2265d54b5
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/gravitropism-causal-sources-2026-12-16.json
    sha256: 1e37391c5db10a15b0c0de0765c6bb3abdce3d142bf0422c041f2f2da706ccee
    role: context
  - path: research/gravitropism-causal-sources-2026-12-20.json
    sha256: a9065d684b9ae66859711e2b9eca66c4d1c1d0efd29f1d527e40575a73873911
    role: context
  - path: research/rheotropism-example-research-2026-12-26.md
    sha256: 1096376e1b7dd8e6615ed1da7dd0aa813c7bd4957098335ca30070ed24decbf5
    role: context
  - path: research/rheotropism-example-sources-2026-12-26.json
    sha256: 72522734fadcfd32320fe4a34295c900ae05aff8ca5621d35c6e42cc9590fdc2
    role: context
  - path: research/rheotropism-mechanism-assessment-2026-12-17.json
    sha256: 428258eb7b88ce04b514063d671370cde0be0bae2692f65fdd2cdecc88b00c2e
    role: context
  - path: research/rheotropism-mechanism-assessment-2026-12-17.md
    sha256: aba2cceebba77d6463e5eb95600b72a0dcb83967039db80911ee51b1ed1a5ab6
    role: context
  - path: research/rheotropism-mechanism-followup-2026-12-19.json
    sha256: 54fa74a8f90fe59c0a2876a6256ffcfbb2807ff82a5653c5c876beb0408183ee
    role: context
  - path: research/rheotropism-mechanism-followup-2026-12-19.md
    sha256: 4b670a193fae13ab9ffaf69cec235d566104fa26b74d424a44ee4c45c0973a3d
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_rheotropism_trait.py
    sha256: d388cbb67b65ae1a9cd3a9094ff0ae5daa7aed9ffb58622fce3dd578e02e9648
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
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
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
  - path: tests/test_add_rheotropism_trait.py
    sha256: 862be720ee9f150e670eef5963dc861cad246146aa78a5a32514fe4c6e75c446
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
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
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/rheotropism.yaml
  target_id: traitmech:000600
  label: rheotropism
  ownership_note: Evaluate directional growth in moving air separately from gravitational
    bending, avoidance and passive deflection.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The default adapter locations require uncached resources. The correspondence
    policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000600
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    .temp/causal-20261210/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000600
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 946 records with
    graphs.
  target_ids:
  - traitmech:000600
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 235 focused tests passed, including rheotropism, canonical examples
    and physical evidence checks.
  target_ids:
  - traitmech:000600
  command: uv run --offline pytest -q --tb=short tests/test_add_rheotropism_trait.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000600
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000600
  command: just validate-strict data/traits/physiology/rheotropism.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    The strain name was checked separately against the archived taxonomy record.
  target_ids:
  - traitmech:000600
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The excerpt for the new example and the earlier excerpt about laminar wind
    matched the archived abstracts. The named strain passed the local example audit
    with the archived UniProt alternate label. No live taxonomy lookup was made.
  target_ids:
  - traitmech:000600
  command: .venv/bin/python .temp/causal-20261210/wind-m5-v1642/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The generated page has the example, all four evidence items and the updated
    question. The priority score decreased from 58 to 28 after the example was added.
    The graph reports were unchanged.
  target_ids:
  - traitmech:000600
  command: .venv/bin/python .temp/causal-20261210/wind-m5-v1642/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed on the source commit. Two existing warnings concern upstream
    catalog licensing.
  target_ids:
  - traitmech:000600
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 94 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000600
  command: .venv/bin/python .temp/causal-20261210/wind-m5-v1642/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: gasarchive
  kind: primary_source
  reference: doi:10.1085/jgp.79.5.835
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2215502.1/PMC2215502.1.pdf
    — Gamow and Böttger, abstract on page 835, strain on page 836, stationary measurement
    on page 837, Figure 2 on page 839, Results and Table I on page 840, Figures 3–5
    and discussion on pages 841–847.
  accessed_at: '2026-12-26T08:24:54Z'
  support: supports
  summary: The initial paths in moving air point upwind. The Results assign the positive
    illustrated displacement to counterclockwise rotation despite a conflicting negation
    in the Figure 2C caption. The signs in Table I agree across the moving groups.
    The whole-stalk extension test leaves the relative growth of the two sides unresolved.
  snapshot_sha256: 50303f064a232c3dbe899fbb087a828696c69ae15bd0260181f2381f3ab4b64a
- evidence_id: windpub
  kind: primary_source
  reference: doi:10.1007/bf00397538
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24258181&retmode=xml
    — PubMed abstract, PMID 24258181, laminar airflow and ethylene comparison.
  accessed_at: '2026-12-26T08:24:54Z'
  support: supports
  summary: Growth turned upwind within 2–4 minutes. Added ethylene did not prevent
    the response. The abstract supplies no strain name.
  snapshot_sha256: a01fb32750fe906a579bd9cd0d222336adf10791b1e8ce8b62f1621fdd8358ae
- evidence_id: avoidhtml
  kind: primary_source
  reference: doi:10.1085/jgp.66.1.67
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2226190/ — Journal abstract, transverse
    and longitudinal wind responses.
  accessed_at: '2026-12-26T08:24:54Z'
  support: context_only
  summary: Transverse wind changes growth direction. Longitudinal wind changes growth
    rate transiently. The proposed gas and sensor remain hypothetical.
  snapshot_sha256: f0f587bc2ae7368fc537506ae5d01211a377ddc7bd4793f504ea98f31dfc7864
- evidence_id: anglehtml
  kind: primary_source
  reference: doi:10.1085/jgp.84.5.727
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2228755/ — Journal abstract, anemogeotropic
    equilibrium angle.
  accessed_at: '2026-12-26T08:24:54Z'
  support: context_only
  summary: With gravity and wind acting together, the angle from vertical increases
    with humidity and wind speed. This challenges a prediction of the proposed transfer
    model.
  snapshot_sha256: 2616ae376f5bc483b8276a4623ac14dddb261e7dca0bf0977bb22ef8583c6e8c
- evidence_id: humiditypub
  kind: primary_source
  reference: doi:10.1104/pp.76.1.275
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16663814&retmode=xml
    — PubMed abstract, wind humidity and stage IVb mechanical measurements.
  accessed_at: '2026-12-26T08:24:54Z'
  support: context_only
  summary: Wall extensibility increases after exposure to more humid wind and decreases
    when humidity drops. The abstract gives no comparison of the two flanks during
    bending.
  snapshot_sha256: 8695c647ec1bb529f2e33f958c0a6f62e83c5bc2255f5416bb51d8995733faac
- evidence_id: taxonomy
  kind: database
  reference: source:uniprot:taxonomy-763407-json
  locator: https://rest.uniprot.org/taxonomy/763407.json — UniProt Taxonomy 763407,
    active strain record, scientific name, other names and parent.
  accessed_at: '2026-12-26T08:24:54Z'
  support: supports
  summary: The alternate name gives Phycomyces blakesleeanus NRRL 1555(-) at strain
    rank, with species parent 4837. This identifies the strain independently of the
    response.
  snapshot_sha256: 95b8991a33eb790798864f71aba2ed29d25d6dbb8b8589f492edc47c704448a8
- evidence_id: shakya2014web
  kind: primary_source
  reference: DOI:10.1128/EC.00203-13
  locator: https://journals.asm.org/doi/pdf/10.1128/ec.00203-13 — Shakya and Idnurm,
    DOI:10.1128/EC.00203-13, archived extraction of the publisher PDF, Materials and
    Methods, first page, lines 55–60.
  accessed_at: '2026-12-26T08:24:54Z'
  support: supports
  summary: The listed wild isolates include the standard laboratory strain NRRL1555.
    A56 is the stated exception. The wind study and taxonomy record supply the minus
    designation.
  snapshot_sha256: 9ad4550bbd89c08605f0833088ed29c4e168244489538f146f7b7443e97fbeb7
assessments:
- assessment_id: identity
  area: identity
  topic: How was growth direction measured?
  outcome: supported
  summary: Both illustrated moving-barrier paths lead into the wind, even though only
    one leads toward the barrier. The earlier transverse wind abstract distinguishes
    a change in direction from a change in the rate of growth in a longitudinal wind.
    A separate laminar flow study also reports growth into the wind.
  target_ids:
  - traitmech:000600
  evidence_ids:
  - gasarchive
  - avoidhtml
  - windpub
- assessment_id: example
  area: grounding
  topic: Which culture is supported?
  outcome: supported
  summary: The Methods identify wild-type NRRL1555(-). Shakya and Idnurm include NRRL1555
    among wild isolates. The archived UniProt strain record 763407 lists the minus
    name and species parent 4837. The example stays with the moving-barrier report.
    The laminar wind abstract does not identify a strain.
  target_ids:
  - traitmech:000600
  evidence_ids:
  - gasarchive
  - taxonomy
  - shakya2014web
  - windpub
- assessment_id: directions
  area: evidence
  topic: What conclusions survive the discrepancies in the paper?
  outcome: supported
  summary: The abstract and page 840 assign Figure 2C to counterclockwise motion.
    The arrows in panels B and C point in opposite directions. The caption contradicts
    the Results for C. All five clockwise entries in Table I are negative and all
    four counterclockwise entries are positive. Their signs support the direction
    comparison without relying on the inconsistent stationary mean or treating two
    pictured paths as population values.
  target_ids:
  - traitmech:000600
  evidence_ids:
  - gasarchive
- assessment_id: humidity
  area: scope
  topic: Where could humidity matter?
  outcome: supported
  summary: Greater humidity can increase extensibility. The equilibrium angle study
    reports a joint effect of wind and gravity and challenges the predicted relation
    to humidity. Neither study measures unequal extension of the two sides as bending
    begins.
  target_ids:
  - traitmech:000600
  evidence_ids:
  - humiditypub
  - anglehtml
- assessment_id: driver
  area: graph
  topic: What changes locally to make the stalk bend?
  outcome: concern
  summary: The authors could not distinguish a change in mass transfer from receptor
    sensing. The moving barrier changes the environment, and the recorded path is
    the outcome. The load measurements do not locate a difference between flanks that
    drives this outcome.
  target_ids:
  - traitmech:000600
  evidence_ids:
  - gasarchive
  - humiditypub
findings:
- finding_id: growth-asymmetry
  issue_key: rheotropism-local-cause-of-bending
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cause of windward growth remains unresolved
  description: The strain and paths are documented. Whole-stalk extension and a calculated
    flow gradient cannot establish which local change makes the stalk bend. The primary
    study leaves multiple explanations open.
  target_ids:
  - traitmech:000600
  field_paths:
  - causal_graphs
  - discussions#rheotropism-native-mechanism-and-exemplars
  evidence_ids:
  - gasarchive
  - anglehtml
  - humiditypub
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/rheotropism.yaml
    role: authoritative trait record
actions:
- action_id: check-bending-driver
  description: Check for direct evidence that a local change in an identified organism
    accounts for the direction of growth in flow.
  finding_ids:
  - growth-asymmetry
  target_ids:
  - traitmech:000600
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/rheotropism.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish windward growth from barrier avoidance and a change in average extension.
  - Match the driver and the measured outcome to the same organism. Verify function
    and taxon-specific protein examples for any molecular mechanism.
links:
- research/rheotropism-example-sources-2026-12-26.json
- research/rheotropism-example-research-2026-12-26.md
- history/records/rheotropism/2026-12-26T082428Z-codex-4cf4c4.yaml
- research/gravitropism-causal-sources-2026-12-16.json
- research/rheotropism-mechanism-assessment-2026-12-17.json
- research/rheotropism-mechanism-followup-2026-12-19.json
- research/rheotropism-mechanism-assessment-2026-12-17.md
- research/rheotropism-mechanism-followup-2026-12-19.md
limitations:
- This example applies to the moving-barrier study. The other three records of growth
  in flow retain their original experimental scope. The two liquid-flow excerpts were
  outside this check.
- A moving barrier can elicit concurrent responses. Neither the calculated gradient
  nor a change in extensibility of the whole stalk identifies the local cause of bending.
- The printed numbers for the stationary mean disagree. The moving groups also have
  small differences between the reported means and the arithmetic means of printed
  integers. Use the directions and illustrated paths only.
- Four prior local receipts record pending publication. Registration of the three
  other objects remains unverified. All evidence was read locally.
tags:
- microbiology
- fungi
- rheotropism
```
