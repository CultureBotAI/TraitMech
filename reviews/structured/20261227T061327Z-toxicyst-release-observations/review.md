# What distinguishes toxicyst discharge from the opening of a cell mouth?

- Review: 20261227T061327Z-toxicyst-release-observations
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T06:02:10Z
- Finished UTC: 2026-12-27T06:13:27Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The Lacrymaria description places discharge before the opening of the cell mouth. A Paramecium micrograph illustrates how membrane continuity can coexist with a retained trichocyst matrix. The new discussion citations clarify the limits of those observations. The mechanism of toxicyst discharge remains open.

## Scope And Provenance

Assess the two revised discussions, the broader parent, the absence of a canonical example and the evidence needed for a causal graph.

Selection: A class without a graph has descriptions of outward release and structural evidence from several different organisms.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b706e2da3117cf2d4e6a8c5bf0a29477671fdfc9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000685 | data/traits/physiology/toxicyst_discharge.yaml | maintained | toxicyst discharge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000685 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000685 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000685 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000685 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000685 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000685 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000685 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000685 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000685 | The UniProt audit reported no findings for 627 uses. |
| ground nodes | passed | True | traitmech:000685 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000685 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000685 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000685 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000685 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000685 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000685 | The generated index retains both discussion IDs and their open status. |
| validate history | passed | True | traitmech:000685 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000685 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000685 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000685 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000685 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000685 | All 458 focused tests passed. They cover the three discharge writers, discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000685 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000685 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000685 | All 966 examples passed structural checks. Live taxon resolution was disabled. No example changed. |
| discussion and provenance tests | passed | True | traitmech:000685 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000685 | The trial preserved the parent and original evidence. No unsupported graph, anchor or snippet change was introduced. |
| source check | passed | True | traitmech:000685 | Each excerpt matched its recorded source and location. Figure 9 and its caption were inspected together. The two citations retain different evidence roles. |
| rendered | passed | True | traitmech:000685 | Only the two intended entries changed among 1,068 discussion rows. The page displays both citations. The priority output and all records outside this target are unchanged. |
| qc | passed | True | traitmech:000685 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000685 | All 128 recorded inputs match the local source commit. |

## Scientific And Domain Assessments

### Which event is the phenotype?

identity: supported. Targets: traitmech:000685.

Release of material from the organelle defines the trait. The position of a toxicyst, opening of the cell mouth and subsequent ingestion each answer a different question.

### Does the account establish a fusion pore?

scope: supported. Targets: traitmech:000685.

The account places the opening of the cell mouth later in the sequence. It does not show continuity between the toxicyst membrane and cell surface. The broad phenotype parent remains appropriate pending evidence for a more specific relationship.

### What does the image establish?

evidence: supported. Targets: traitmech:000685.

The trichocyst image serves as a counterexample to inferring complete expulsion from an opening alone. It cannot establish that a toxicyst behaves the same way. The contextual status of that citation is appropriate.

### Which article actually studied each organelle?

provenance: supported. Targets: traitmech:000685.

A broad citation range in the Tetrahymena paper includes the Coleps reference. That reference does not make the Tetrahymena experiments a second observation in Coleps. The Lacrymaria compilation has a separate unresolved source attribution.

### Is the named species sufficient for an example?

evidence: unknown. Targets: traitmech:000685.

The compiled account gives a species name and an event sequence. The available material leaves the original observation, stock identity and outward movement of material insufficiently documented for a new canonical example.

### Does a source link a physical driver or protein to this release?

graph: unknown. Targets: traitmech:000685.

No inspected primary passage connects a specific physical change or protein to outward release from a toxicyst in a verified example. Transferring the trichocyst or mucocyst interpretation would erase the distinction between the organelles.

## Findings

### cause: Primary evidence for a causal step remains unresolved

major / open / confirmed; issue key: toxicyst-release-primary-evidence.

The revised questions separate the cell mouth, the membrane boundary and movement of material. The archived passages leave the causal link and the source of the compiled observation open.

## Recommended Actions And Acceptance Checks

### trace-observation

When the original material is available locally, check the source behind the compiled description and the evidence distinguishing membrane continuity from outward release.

- Identify the organism, organelle and observation attached to each source. Distinguish a drawing from a micrograph and a compilation from a primary report.
- Require direct evidence for any causal step in that organism. Keep the class parent unchanged until the defining fusion-pore criterion is supported.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/toxicyst_discharge.yaml; Definition, original evidence and two open discussions | supports | The trait requires outward release of material from a toxicyst. The revision separates this endpoint from the opening of the cell mouth and from the appearance of adjacent membranes. |
| old | data/traits/physiology/toxicyst_discharge.yaml; Notes on the three original citations | partial | The record distinguishes a report of released material, an experimental response in a second ciliate and structural observations in a third. Its notes identify the illustration of discharge as a drawing. The microscopy panels concern fixed cells. These are historical source assessments. |
| definition | data/traits/physiology/exocytosis.yaml; Definition and parent | context_only | This corpus defines exocytosis by the presence of a fusion pore connecting an intracellular compartment with the exterior. A broader report of discharge leaves this criterion open. |
| account | https://www.nies.go.jp/chiiki1/protoz/morpho/ciliopho/lacrymar.htm; Lacrymaria olor, Descriptions, passage ending with reference ID 7558 | partial | The account puts the reported toxicyst event at the apical dome before the cell mouth opens. The observation distinguishes the two events. It does not identify the membrane route or a physical driver. |
| matrix | DOI:10.1016/s0143-4160(98)90030-6; Klauke et al., page 356, Figure 9 and caption | context_only | The caption identifies membrane continuity in panels a, c and e. Panel c shows the compact trichocyst matrix still within the cell. This is an observation in Paramecium and concerns another organelle. |
| range | DOI:10.1371/journal.pgen.1010194; Introduction, paragraph 3, references 30 through 34, and Results on mucocysts | context_only | The general statement about secretory vesicles includes reference 31 on Coleps. The paper identifies that citation by DOI and PMID. Its own observations concern Tetrahymena mucocysts. The PDF and XML represent one publication. |
| assembly | DOI:10.1128/EC.00058-15; PubMed abstract, final sentence | context_only | The authors distinguish assembly of mucocyst cores from their later expansion. This result concerns mucocysts. It supplies no direct observation of the movement of toxicyst contents. |
| neck | DOI:10.1016/j.cub.2024.09.003; Discussion of cell shape and references 11 and 22 | context_only | The bibliography lists different Tatchell papers on ingestion and on extension and contraction. The year in the compiled account accompanies the description of neck behavior. It cannot safely identify the source of the entire discharge sequence. |
| manifest | research/toxicyst_discharge-observations-sources-2026-12-27.json; Two reused sources and hashes of the excerpts | supports | Each discussion points to the passage relevant to its question. Only the species account describes toxicyst discharge. The micrograph serves as a comparison. |
| limits | src/traitmech/validation/physical_mechanism.py; physical_graph_errors, driver and first causal edge | context_only | A physical graph requires a documented driver and a causal path supported at its first step by a primary reference shared with a canonical example. |
| local | Local source archive and literature catalog; Article identifiers, ciliate names and terms for toxicysts and other extrusomes | context_only | Twelve text units matched. These included a compiled species description, two representations of one paper citing the Coleps study, bibliographies and reports about other cell structures. The search did not recover the three original studies for direct reassessment. |

## Limits And Additional Notes

- The compiled species account does not resolve primary attribution of the event sequence.
- The adjacent organelle studies cannot establish a mechanism for toxicysts.
- The bounded local search omitted unavailable objects and had no optical character recognition. No online verification was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T061327Z-toxicyst-release-observations
kind: record
repository: CultureBotAI/TraitMech
title: What distinguishes toxicyst discharge from the opening of a cell mouth?
started_at: '2026-12-27T06:02:10Z'
finished_at: '2026-12-27T06:13:27Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The agent who revised the discussions also checked the archived
    sources, trial write and rendered products.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The Lacrymaria description places discharge before the opening of the cell
  mouth. A Paramecium micrograph illustrates how membrane continuity can coexist with
  a retained trichocyst matrix. The new discussion citations clarify the limits of
  those observations. The mechanism of toxicyst discharge remains open.
scope:
  description: Assess the two revised discussions, the broader parent, the absence
    of a canonical example and the evidence needed for a causal graph.
  selection: A class without a graph has descriptions of outward release and structural
    evidence from several different organisms.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000685
  exclusions:
  - target: Independent reassessment of the three original papers
    reason: The local search located citations and historical notes but did not recover
      the three original articles.
source:
  git_revision: b706e2da3117cf2d4e6a8c5bf0a29477671fdfc9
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
    sha256: 44dcc1f12120a418c015a92ce03e4e41921454c2671a8e570767cb805f76aff6
    role: context
  - path: app/dashboard/priority.html
    sha256: 14b340727278144560d495f21f706a4a1c45e3cfb3169cdf6540da22c77eeca1
    role: context
  - path: app/dashboard/priority.json
    sha256: 811b97fa0d722b01f377293b42077d3420cda2fd9dd7d7e2f9c8f177e42e477b
    role: context
  - path: app/discussions/data.js
    sha256: 7eed0520abdb541e82d80d1464a3855e04be7a91dec9ea817c5f4a58dddba4a1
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
    sha256: ce2968d014f217406a4b5d1f9e6c441b1624df9cf31dbb9c4a95de12a9db8d42
    role: context
  - path: data/traits/morphology/flask_shaped.yaml
    sha256: 122f75b5e243e1f3e0aa63a9c4c57c8dd50ca27c25b044d6c199b17305ad4188
    role: context
  - path: data/traits/physiology/exocytosis.yaml
    sha256: ccbd8c52cadaa7abec6567d1591b46d49109049f65c434c2bf1c3c6f367482b7
    role: context
  - path: data/traits/physiology/haptocyst_discharge.yaml
    sha256: 10cda5738e472d2121fc8296a433362979634a734cc928adbacaf0531d8fbbad
    role: context
  - path: data/traits/physiology/kinetocyst_discharge.yaml
    sha256: a62eed7064504f8b445a730431361084d5ef534585e9687ee3d5f588f1e51040
    role: context
  - path: data/traits/physiology/mucocyst_discharge.yaml
    sha256: 7dfaf1a798036eb1e2c08972b9447937768fd57f4064e76d18f6a95873ce7140
    role: context
  - path: data/traits/physiology/toxicyst_discharge.yaml
    sha256: 574d71339bbe9b274923ef981c93847f2e8146e4bc3d9a770fdf3668d22362d3
    role: target
  - path: data/traits/physiology/trichocyst_discharge.yaml
    sha256: 43d0d85f753adc9bd8e384ec838f328f42e9493431973506203b83e74ddc8280
    role: context
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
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
  - path: history/records/toxicyst_discharge/2026-10-08T182437Z-codex-39f57d.yaml
    sha256: 05bc4d9e9ed08f6f7d0fb4ed5d2754f73755380542a7d2d76380401e76ca2513
    role: context
  - path: history/records/toxicyst_discharge/2026-12-27T060724Z-codex-16eb1e.yaml
    sha256: 39d0638d85aacce36791fac4e8c3ce92a6aab757235947788d6c04d17c2cc12d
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
    sha256: e2c7feb19ec042400319afb67c50484ff4aa64b3753f0f6be0f15e38a4166206
    role: context
  - path: pages/category/ecology.html
    sha256: 3671fd478f0b9b8ee4f12a9501d256f9b2fcd0ed680274463fc539fca5d333cf
    role: context
  - path: pages/category/environment.html
    sha256: b4f680b9a6ad5efaea732fa078c769cf05539cd8fe4fd849412d3d8af5943b38
    role: context
  - path: pages/category/genomics.html
    sha256: 892d8a1f9230e0e7d0b8881d7425388110a5f9fd900dfea65b338f4e44b6bffc
    role: context
  - path: pages/category/metabolism.html
    sha256: 0aacc076b18e37d68442b7c8b265c9fae2996a1baf2d7eb4cc41d49593f03d93
    role: context
  - path: pages/category/morphology.html
    sha256: adba805fa2b6d4bf690ab5601cdc5203a5e0d3880a2bc9c795e7679d97e99aed
    role: context
  - path: pages/category/observation.html
    sha256: f28d07fdc8c9e5ae74ce65a48c91216753f08507820f5e9a84bb3535ea19c7d2
    role: context
  - path: pages/category/other.html
    sha256: f42f949186efb920c7c0bb644462c82f3cceec6dd9bc54e9c9929a72f49e8956
    role: context
  - path: pages/category/physiology.html
    sha256: 52500eb8841a033fa77594f807daa3c7750e0ee6956acb59c9e53227cfd5456f
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 3ec5d22bea151ad825fc6246bad34ac0ef795f53bbfb20e7398ecc45abbef9ae
    role: context
  - path: pages/category/upper.html
    sha256: c692d2ed16b7a6d31aded246c7540d36082aac4c9477754aab5a225c698a9765
    role: context
  - path: pages/data/traits.json
    sha256: fc75a078acdec4b26d9dba71ea5b9389c5a096f1b345f8d1956e29b5ee54875b
    role: context
  - path: pages/graph.html
    sha256: bd66605436694848e461be297b61436b6cef7a8ed7be2a04af730d1950090ac6
    role: context
  - path: pages/index.html
    sha256: ea33d4b874e3c6598f66b9d3cb7c465a44b7e80fe8781bfc6e2975fb31e9a85b
    role: context
  - path: pages/map.html
    sha256: 678c32a8383594a5fdfa42d804147ab598e6a0b13f716bc831b4cf98998c3c02
    role: context
  - path: pages/sequence-map.html
    sha256: 01325b2d5a84598f70a5974f4ff401d81a8ee87041ccdcb9513579dc28e2bcee
    role: context
  - path: pages/traits/physiology/toxicyst_discharge.html
    sha256: 34cacbcc7dddeb99884085793b381072967f5a3449d4054128287ae29852468c
    role: context
  - path: pages/umap.html
    sha256: 5fac62cc5e8c850d18cb3a67e9e7bf1e5361520104fb819664ecaf4ccdf0ae3a
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 94b89806cc16b8e368e7b009b9abbf36f72bb1c7d0cd69136cd0e4bd0cd0dbe9
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 71a0aad9f1b04a0d133d77a946d5412babb294220b372482cf78f8a473847602
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 63629f15eac97039b49f9d89341b98f7a8c96727480b4e0262b15fa8cbaa9def
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4e4460d2106712a4ab9d78eeda8059cb5794413b230cddda91ca5f3183388859
    role: context
  - path: research/collective-predation-causal-sources-2026-12-11.json
    sha256: d3cc3b6aba0c1011aae95da98127e47e013ae01f6bdd79016a80ee1ae95d1d54
    role: context
  - path: research/exocytosis-causal-sources-2026-12-15.json
    sha256: 0ce1f821c34c1fd88c652cfb528ef282e2afd06f70962263791e617d5161341e
    role: context
  - path: research/flask_shaped-causal-sources-2026-12-18.json
    sha256: de66552096f5369aa114aa95307fee621b3984645863a5a7266d02f4424dd71a
    role: context
  - path: research/gravikinesis-causal-sources-2026-12-16.json
    sha256: df348dc77eb0f864c939496006fb01302c0bcfb2bdbc65851925e0a94e50cffb
    role: context
  - path: research/kinetocyst_discharge-cargo-sources-2026-12-26.json
    sha256: 919d7fca9bcb7aa66ca60afc0b5b2d66e9f329ad30a148004c58eca2c0158e06
    role: context
  - path: research/kinetocyst_discharge-evidence-sources-2026-12-26.json
    sha256: 30cb6ffe6a55f34064207221ad411f8d9adace8a78ec24a7cc40654690d91ebf
    role: context
  - path: research/kinetocyst_discharge-mechanism-assessment-2026-12-17.json
    sha256: 2ba685dc6a90fe7ed89899d9ee1ca27667262d884c4ca05483103ee7f46ee827
    role: context
  - path: research/mucocyst_discharge-causal-sources-2026-12-15.json
    sha256: 9c35fab3e92e83e4e2efbdc985b154a138539808eb5e937287b5d4f5e651e9dd
    role: context
  - path: research/mucocyst_discharge-expansion-sources-2026-12-27.json
    sha256: 25c5d95f87117434918e1fd8b8697edfddff774982b2a75b0f76f8f5d17f1f98
    role: context
  - path: research/myzocytosis-geometry-sources-2026-12-27.json
    sha256: 89d45d48dd91fa5f245f203cd6596c7530d26581c11cfe5481efdad62040ae8d
    role: context
  - path: research/myzocytosis-mechanism-assessment-2026-12-17.json
    sha256: b4c671d3b252d8616271d2e623fc93192821fb61bec112adec6dabec4f60d9d4
    role: context
  - path: research/myzocytosis-passage-sources-2026-12-26.json
    sha256: 332c20b45ca9e390d54d1cd1a62454e2712ba35a80d4b1e300bb3e1039b57a9b
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-19.json
    sha256: fdce1a41b7f437ade1aa42a3bd1a08d5199ad6da02196ea0859d359e8e1afc9e
    role: context
  - path: research/toxicyst_discharge-observations-research-2026-12-27.md
    sha256: 28d5519b6b194c95018d690ca73e39eef3c978fc2a350f498a550cdfb216f3cf
    role: context
  - path: research/toxicyst_discharge-observations-sources-2026-12-27.json
    sha256: 482468851df4c835332558acbb76baa09a6395b03a6000af3b23504313e1de79
    role: context
  - path: research/trichocyst_discharge-causal-sources-2026-12-15.json
    sha256: d6a56a1c3fe5aed3d8e1d49c7e0128063cbc21fb5756408d31ddb00c4176dbc6
    role: context
  - path: research/trichocyst_discharge-expansion-sources-2026-12-27.json
    sha256: a96feeef9fbac329fe84efdb2eda0e366e784083a55f5fc0ac3d165e44eadb60
    role: context
  - path: reviews/structured/20261227T050446Z-trichocyst-matrix-expansion/review.md
    sha256: 045fb845042587525f4ec5d8dfbb58bc65156f692a89cbaaba1be29fcc017a29
    role: context
  - path: reviews/structured/20261227T050446Z-trichocyst-matrix-expansion/review.yaml
    sha256: f71801a1531793faf1c3b762d402884ae7f4c0b1a34729da932278af9017c018
    role: context
  - path: reviews/structured/20261227T051812Z-mucocyst-core-expansion/review.md
    sha256: 8c83d77d5926a92ce3ee3fe0f06a0d390ee969dabe562defaa65da19fa60a718
    role: context
  - path: reviews/structured/20261227T051812Z-mucocyst-core-expansion/review.yaml
    sha256: 43f31cfab2f723965ba2c7b5f88c614baf8f2d1321c9cb16ad3889b7638a8a20
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_toxicyst_discharge_trait.py
    sha256: 34dfa520e8d4de58198f4c0f4959aec8c20f83e8bab7a98cfb1b44c7419faf8d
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
  - path: tests/test_add_mucocyst_discharge_trait.py
    sha256: 2a472a1197715d1dfe90582bfcf84dd40576572ad473642704a47c9a6f32274a
    role: context
  - path: tests/test_add_toxicyst_discharge_trait.py
    sha256: 087eab967bf941e4620835962fc0f10d03d51ebdddd621924471703d6ac94f7c
    role: context
  - path: tests/test_add_trichocyst_discharge_trait.py
    sha256: 3c9c89a57afb27931acf05f460b60575430c4caf155304e6c2ab2e2991efbde7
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
  target_id: traitmech:000685
  path: data/traits/physiology/toxicyst_discharge.yaml
  label: toxicyst discharge
  ownership_note: Assess whether observations of ciliate organelles establish outward
    release, which observations belong to a different organelle, and whether the sources
    support a causal graph or a narrower parent.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 627 uses.
  target_ids:
  - traitmech:000685
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The generated index retains both discussion IDs and their open status.
  target_ids:
  - traitmech:000685
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000685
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
  - traitmech:000685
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
  - traitmech:000685
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000685
  command: just validate data/traits/physiology/toxicyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000685
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 458 focused tests passed. They cover the three discharge writers, discussion
    anchors, snippets, guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000685
  command: uv run --offline pytest -q --tb=short tests/test_add_toxicyst_discharge_trait.py
    tests/test_add_trichocyst_discharge_trait.py tests/test_add_mucocyst_discharge_trait.py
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
  - traitmech:000685
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000685
  command: just validate-strict data/traits/physiology/toxicyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 966 examples passed structural checks. Live taxon resolution was disabled.
    No example changed.
  target_ids:
  - traitmech:000685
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
  - traitmech:000685
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial preserved the parent and original evidence. No unsupported graph,
    anchor or snippet change was introduced.
  target_ids:
  - traitmech:000685
  command: Guarded trial write and evidence audit
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Each excerpt matched its recorded source and location. Figure 9 and its
    caption were inspected together. The two citations retain different evidence roles.
  target_ids:
  - traitmech:000685
  command: Comparison of archived HTML and PDF text with both discussion excerpts
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only the two intended entries changed among 1,068 discussion rows. The
    page displays both citations. The priority output and all records outside this
    target are unchanged.
  target_ids:
  - traitmech:000685
  command: Compare the generated page, discussion index, trait data and priority outputs
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000685
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 128 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000685
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/toxicyst_discharge.yaml
  locator: Definition, original evidence and two open discussions
  accessed_at: '2026-12-27T06:13:27Z'
  support: supports
  summary: The trait requires outward release of material from a toxicyst. The revision
    separates this endpoint from the opening of the cell mouth and from the appearance
    of adjacent membranes.
  snapshot_sha256: 574d71339bbe9b274923ef981c93847f2e8146e4bc3d9a770fdf3668d22362d3
- evidence_id: old
  kind: record_content
  reference: data/traits/physiology/toxicyst_discharge.yaml
  locator: Notes on the three original citations
  accessed_at: '2026-12-27T06:13:27Z'
  support: partial
  summary: The record distinguishes a report of released material, an experimental
    response in a second ciliate and structural observations in a third. Its notes
    identify the illustration of discharge as a drawing. The microscopy panels concern
    fixed cells. These are historical source assessments.
  snapshot_sha256: 574d71339bbe9b274923ef981c93847f2e8146e4bc3d9a770fdf3668d22362d3
- evidence_id: definition
  kind: record_content
  reference: data/traits/physiology/exocytosis.yaml
  locator: Definition and parent
  accessed_at: '2026-12-27T06:13:27Z'
  support: context_only
  summary: This corpus defines exocytosis by the presence of a fusion pore connecting
    an intracellular compartment with the exterior. A broader report of discharge
    leaves this criterion open.
  snapshot_sha256: ccbd8c52cadaa7abec6567d1591b46d49109049f65c434c2bf1c3c6f367482b7
- evidence_id: account
  kind: authority
  reference: https://www.nies.go.jp/chiiki1/protoz/morpho/ciliopho/lacrymar.htm
  locator: Lacrymaria olor, Descriptions, passage ending with reference ID 7558
  accessed_at: '2026-12-27T06:13:27Z'
  support: partial
  summary: The account puts the reported toxicyst event at the apical dome before
    the cell mouth opens. The observation distinguishes the two events. It does not
    identify the membrane route or a physical driver.
  snapshot_sha256: 2d51970b8e99fcd519a658f48578edc2b5316fb4f49de17bdf89d52e4c1588e4
- evidence_id: matrix
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Klauke et al., page 356, Figure 9 and caption
  accessed_at: '2026-12-27T06:13:27Z'
  support: context_only
  summary: The caption identifies membrane continuity in panels a, c and e. Panel
    c shows the compact trichocyst matrix still within the cell. This is an observation
    in Paramecium and concerns another organelle.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: range
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010194
  locator: Introduction, paragraph 3, references 30 through 34, and Results on mucocysts
  accessed_at: '2026-12-27T06:13:27Z'
  support: context_only
  summary: The general statement about secretory vesicles includes reference 31 on
    Coleps. The paper identifies that citation by DOI and PMID. Its own observations
    concern Tetrahymena mucocysts. The PDF and XML represent one publication.
  snapshot_sha256: 1ad3d7b31aaa3ecf8db541f5b0a1a1a889a0ecb3a66ffcbc68850185ffc6963b
- evidence_id: assembly
  kind: primary_source
  reference: DOI:10.1128/EC.00058-15
  locator: PubMed abstract, final sentence
  accessed_at: '2026-12-27T06:13:27Z'
  support: context_only
  summary: The authors distinguish assembly of mucocyst cores from their later expansion.
    This result concerns mucocysts. It supplies no direct observation of the movement
    of toxicyst contents.
  snapshot_sha256: 47574e8a4cc0bf6a1d8a33b46bfb888d08e5e91ba45a0763c5a865c19a7c1ff7
- evidence_id: neck
  kind: primary_source
  reference: DOI:10.1016/j.cub.2024.09.003
  locator: Discussion of cell shape and references 11 and 22
  accessed_at: '2026-12-27T06:13:27Z'
  support: context_only
  summary: The bibliography lists different Tatchell papers on ingestion and on extension
    and contraction. The year in the compiled account accompanies the description
    of neck behavior. It cannot safely identify the source of the entire discharge
    sequence.
  snapshot_sha256: 24df7d20bdb382de5e090cf7dbc56c2dbd7b96a70657346f4141cb106ba70a63
- evidence_id: manifest
  kind: record_content
  reference: research/toxicyst_discharge-observations-sources-2026-12-27.json
  locator: Two reused sources and hashes of the excerpts
  accessed_at: '2026-12-27T06:13:27Z'
  support: supports
  summary: Each discussion points to the passage relevant to its question. Only the
    species account describes toxicyst discharge. The micrograph serves as a comparison.
  snapshot_sha256: 482468851df4c835332558acbb76baa09a6395b03a6000af3b23504313e1de79
- evidence_id: limits
  kind: record_content
  reference: src/traitmech/validation/physical_mechanism.py
  locator: physical_graph_errors, driver and first causal edge
  accessed_at: '2026-12-27T06:13:27Z'
  support: context_only
  summary: A physical graph requires a documented driver and a causal path supported
    at its first step by a primary reference shared with a canonical example.
  snapshot_sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
- evidence_id: local
  kind: search
  reference: Local source archive and literature catalog
  locator: Article identifiers, ciliate names and terms for toxicysts and other extrusomes
  accessed_at: '2026-12-27T06:13:27Z'
  support: context_only
  summary: Twelve text units matched. These included a compiled species description,
    two representations of one paper citing the Coleps study, bibliographies and reports
    about other cell structures. The search did not recover the three original studies
    for direct reassessment.
  snapshot_sha256: b450713a68b67da85085edeb188b81bfd5a82f3f783c3133b1bdb99368642c2a
  search_scope: Checked 2,060 local catalog entries and 8,855 text units from 6,268
    objects. Included hidden and ignored files under the source archive and available
    cached objects. Excluded 216 unavailable objects, files over 48 MiB, members over
    16 MiB and nested archives. Text layers only.
assessments:
- assessment_id: event
  area: identity
  topic: Which event is the phenotype?
  outcome: supported
  summary: Release of material from the organelle defines the trait. The position
    of a toxicyst, opening of the cell mouth and subsequent ingestion each answer
    a different question.
  target_ids:
  - traitmech:000685
  evidence_ids:
  - record
  - account
- assessment_id: parent
  area: scope
  topic: Does the account establish a fusion pore?
  outcome: supported
  summary: The account places the opening of the cell mouth later in the sequence.
    It does not show continuity between the toxicyst membrane and cell surface. The
    broad phenotype parent remains appropriate pending evidence for a more specific
    relationship.
  target_ids:
  - traitmech:000685
  evidence_ids:
  - definition
  - account
  - record
- assessment_id: images
  area: evidence
  topic: What does the image establish?
  outcome: supported
  summary: The trichocyst image serves as a counterexample to inferring complete expulsion
    from an opening alone. It cannot establish that a toxicyst behaves the same way.
    The contextual status of that citation is appropriate.
  target_ids:
  - traitmech:000685
  evidence_ids:
  - matrix
  - assembly
  - old
- assessment_id: citation
  area: provenance
  topic: Which article actually studied each organelle?
  outcome: supported
  summary: A broad citation range in the Tetrahymena paper includes the Coleps reference.
    That reference does not make the Tetrahymena experiments a second observation
    in Coleps. The Lacrymaria compilation has a separate unresolved source attribution.
  target_ids:
  - traitmech:000685
  evidence_ids:
  - range
  - account
  - neck
  - manifest
- assessment_id: example
  area: evidence
  topic: Is the named species sufficient for an example?
  outcome: unknown
  summary: The compiled account gives a species name and an event sequence. The available
    material leaves the original observation, stock identity and outward movement
    of material insufficiently documented for a new canonical example.
  target_ids:
  - traitmech:000685
  evidence_ids:
  - old
  - account
  - neck
  - local
- assessment_id: mechanism
  area: graph
  topic: Does a source link a physical driver or protein to this release?
  outcome: unknown
  summary: No inspected primary passage connects a specific physical change or protein
    to outward release from a toxicyst in a verified example. Transferring the trichocyst
    or mucocyst interpretation would erase the distinction between the organelles.
  target_ids:
  - traitmech:000685
  evidence_ids:
  - record
  - limits
  - matrix
  - range
  - assembly
  - local
findings:
- finding_id: cause
  issue_key: toxicyst-release-primary-evidence
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Primary evidence for a causal step remains unresolved
  description: The revised questions separate the cell mouth, the membrane boundary
    and movement of material. The archived passages leave the causal link and the
    source of the compiled observation open.
  target_ids:
  - traitmech:000685
  field_paths:
  - causal_graphs
  - discussions#toxicyst-discharge-provenance-and-mechanism
  - discussions#toxicyst-discharge-scope-and-parent
  evidence_ids:
  - old
  - account
  - matrix
  - range
  - limits
  - local
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/toxicyst_discharge.yaml
    role: authoritative trait record
actions:
- action_id: trace-observation
  description: When the original material is available locally, check the source behind
    the compiled description and the evidence distinguishing membrane continuity from
    outward release.
  finding_ids:
  - cause
  target_ids:
  - traitmech:000685
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/toxicyst_discharge.yaml
    role: authoritative trait record
  acceptance_checks:
  - Identify the organism, organelle and observation attached to each source. Distinguish
    a drawing from a micrograph and a compilation from a primary report.
  - Require direct evidence for any causal step in that organism. Keep the class parent
    unchanged until the defining fusion-pore criterion is supported.
links:
- research/toxicyst_discharge-observations-sources-2026-12-27.json
- research/toxicyst_discharge-observations-research-2026-12-27.md
- history/records/toxicyst_discharge/2026-12-27T060724Z-codex-16eb1e.yaml
- research/flask_shaped-causal-sources-2026-12-18.json
- research/trichocyst_discharge-expansion-sources-2026-12-27.json
limitations:
- The compiled species account does not resolve primary attribution of the event sequence.
- The adjacent organelle studies cannot establish a mechanism for toxicysts.
- The bounded local search omitted unavailable objects and had no optical character
  recognition. No online verification was performed.
tags:
- microbiology
- morphology
- evidence
```
