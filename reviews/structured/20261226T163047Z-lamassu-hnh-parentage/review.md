# Why does Lamassu-HNH have two parents?

- Review: 20261226T163047Z-lamassu-hnh-parentage
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T16:24:22Z
- Finished UTC: 2026-12-26T16:30:47Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The HNH definition supports both parents. One study explicitly names the short family. The type II link applies the component criterion from a separate study. Functional evidence remains an open question.

## Scope And Provenance

Check the two parent links and distinguish their evidentiary basis.

Selection: This class had two recorded parents and lacked a graph showing how the criteria apply together.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base e9f957dfc5ad1b21b3a5137535c0172b92754782.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000568 | data/traits/genomics/lamassu_hnh_system.yaml | maintained | Lamassu-HNH system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000568 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000568 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000568 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000568 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000568 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000568 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000568 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000568 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000568 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000568 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000568 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000568 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000568 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000568 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000568 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000568 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000568 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000568 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000568 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000568 | The dashboard reflects the new curation timestamp and 952 records with graphs. |
| focused tests | passed | True | traitmech:000568 | All 388 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes and the four relevant record writers. |
| history recheck | passed | True | traitmech:000568 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000568 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000568 | The structural canonical example audit passed with live resolution disabled. The existing example was preserved. |
| discussion and provenance tests | passed | True | traitmech:000568 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000568 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. Both graph relationships follow existing parent links. |
| source check | passed | True | traitmech:000568 | Compared the recorded paper passages with the same fields at introduction. Checked the definition across both changes of parent and confirmed the earlier verification notes for each passage. Neither original paper was retrieved. |
| product comparison | passed | True | traitmech:000568 | The rendered page preserves the two relationships, their evidence and all three grounded classes. The earlier question is linked to the HNH class. |
| qc | passed | True | traitmech:000568 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000568 | The 116 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Did the definition change as the parents were refined?

identity: supported. Targets: traitmech:000568.

The definition, prior evidence, synonyms and example match the original HNH record and both later versions. The graph follows the existing parent links.

### Which study directly names the family?

graph: supported. Targets: traitmech:000568.

Haudiquet and colleagues place HNH in the short family. This agrees with the short-form restriction in the curated definition.

### Which link is inferred?

graph: supported. Targets: traitmech:000568.

Payne and colleagues define type II by the presence of an additional component. Applying that criterion to the HNH definition gives the second relationship. The survey percentage is not specific to HNH.

### Do both parents mean the same thing?

scope: supported. Targets: traitmech:000568.

The structural comparison and the component classification answer distinct questions. The graph contains neither an equivalence nor a subclass relationship between the parents.

### How far were both citations checked?

evidence: supported. Targets: traitmech:000568.

Each excerpt matches its original committed record. The two histories document the earlier checks. The article text was unavailable for a fresh comparison.

### Does the graph validate a biological function?

scope: unknown. Targets: traitmech:000568.

The example is computational and the related label has a broader scope. The graph supplies no experimental evidence. The discussion of model scope and function remains open.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| child | data/traits/genomics/lamassu_hnh_system.yaml; Definition, first passage, synonym scope, example and discussion | supports | HNH is explicitly named in the short family. The HNH definition also includes the component specified by type II. The computational example does not demonstrate activity. |
| short | data/traits/genomics/short_lamassu_system.yaml; Definition and parent relation | supports | The structural family is defined in comparison with long Lamassu. The definition places it directly under Lamassu without making it a synonym of type II. |
| second | data/traits/genomics/lamassu_type_ii_system.yaml; Definition, first evidence item and discussion | supports | The first quotation supplies the component criterion for type II. The discussion explains the definition-based application of that criterion to HNH. |
| first-change | history/records/lamassu_hnh_system/2026-10-03T124014Z-codex-213b36.yaml; Change from the broad Lamassu parent to the short family | supports | The more specific placement followed a feature already required by the HNH definition. The earlier broader relationship still holds through the short family. |
| second-change | history/records/lamassu_hnh_system/2026-10-03T152000Z-codex-ffab92.yaml; Addition of the type II parent | supports | This change preserved the short-family parent. It records a separate inference from the component already present in the definition. |
| hnh-origin | history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml; Original HNH review history | supports | The original review reports exact source checks. The passage describing the family placement survives unchanged in the HNH record. |
| type-origin | history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml; First type II history entry | supports | The earlier review checked the two quoted passages against the respective sources. The graph uses the first, which gives the type II criterion. |
| availability | Local search for the two cited studies; Local literature catalog and archived source text | unknown | The two recorded passages were verified against their respective original commits. The searchable local material did not yield the underlying articles. |

## Limits And Additional Notes

- Both article excerpts match earlier committed records. The original papers were unavailable for a fresh comparison in the local search.
- The first paper names the short family. The second supplies the definition of type II. Its survey statistic applies to that study, not specifically to HNH.
- The historical example remains computational. This review did not recheck the original dataset or taxonomic identification and makes no inference about activity.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T163047Z-lamassu-hnh-parentage
kind: record
repository: CultureBotAI/TraitMech
title: Why does Lamassu-HNH have two parents?
started_at: '2026-12-26T16:24:22Z'
finished_at: '2026-12-26T16:30:47Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the definition and both changes of parent
    in Git, traced the two preserved passages and checked the rendered relationships.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The HNH definition supports both parents. One study explicitly names the
  short family. The type II link applies the component criterion from a separate study.
  Functional evidence remains an open question.
scope:
  description: Check the two parent links and distinguish their evidentiary basis.
  selection: This class had two recorded parents and lacked a graph showing how the
    criteria apply together.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000568
  exclusions:
  - target: Fresh primary article and taxon checks
    reason: The papers were unavailable for direct local verification. The historical
      example, its dataset and taxonomic attribution were preserved without reassessment.
  - target: Detector behavior and functional claims
    reason: The links describe curated classes. The existing discussion tracks unresolved
      model scope and activity.
source:
  git_revision: e9f957dfc5ad1b21b3a5137535c0172b92754782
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
    sha256: 5cca1ea477293cee8b587b799fcab5de20dd417e93a2def7630a632792632745
    role: context
  - path: app/dashboard/priority.html
    sha256: 62cf358cfffd5209e075674095056950cc63ac143c251e1b9ca8f0976c3249de
    role: context
  - path: app/dashboard/priority.json
    sha256: 0a2e3e6a850a9ea17a1762e8a5269d59dd5b47b8ba78d76a097884e8d846230d
    role: context
  - path: app/discussions/data.js
    sha256: 80d573ee918324009277078f36b61f7d1f403c8e18a07dc903f78853e19a1580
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
  - path: dashboard/coverage.png
    sha256: 6ee1ce2f4c4d777e4360744f30e037e89075b8d4d6092b3adba6a0abc6cd5564
    role: context
  - path: dashboard/index.html
    sha256: beb33c187662705d114a4c2c8b8beb3952d0e1af1978c268bc6d3712ca427761
    role: context
  - path: data/traits/genomics/lamassu_hnh_system.yaml
    sha256: ce03b1500bfd7e19b7c122a9222ce0f46073af4cf26e3e6560a5865513b1f273
    role: target
  - path: data/traits/genomics/lamassu_smek_system.yaml
    sha256: 4d8df1f059b146bb9ca465a7f77b4689d9a813dcd338523caf4055ac376bceaf
    role: context
  - path: data/traits/genomics/lamassu_system.yaml
    sha256: ceb6fc4ef2dc65655e801efc7395e61bf43a8600308c556249d2e5f3f3d5b6ed
    role: context
  - path: data/traits/genomics/lamassu_type_ii_system.yaml
    sha256: 108c96bbece6b2f36fb36edc0fdeb8f8b07634cad295a11a982630fc48dc6a68
    role: context
  - path: data/traits/genomics/long_lamassu_system.yaml
    sha256: 14632da7817cca36c528036276d0da2492f7476e5da1a7d8c669ecf1da30666f
    role: context
  - path: data/traits/genomics/short_lamassu_system.yaml
    sha256: 060426ed387f5913bd2a8b763dac52e2b666c90e19f22d86b119f3111754ebf8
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
  - path: history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml
    sha256: fcf979a06a2fe048992062788efb472d8be96a6516fb04838cab8259b70b6d28
    role: context
  - path: history/records/lamassu_hnh_system/2026-10-03T124014Z-codex-213b36.yaml
    sha256: d20a90814d25bf25f0d0fa026481f75fd5a2e213e96479457d7f3e05e90479a4
    role: context
  - path: history/records/lamassu_hnh_system/2026-10-03T152000Z-codex-ffab92.yaml
    sha256: bf2a5de4be1695b22f5def8c0033ba7455d4f1f10566264b6942e38762a66cfa
    role: context
  - path: history/records/lamassu_hnh_system/2026-12-26T162526Z-codex-79ef53.yaml
    sha256: 8c3a0e8d14102271badcf9f5c6e3539f31579f19c6496db622800fa20b7337c1
    role: context
  - path: history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml
    sha256: 7ee03daf4aab950f6a07a4f2e1654dfb50c052b977c9e0d1efde23e9f7852cdf
    role: context
  - path: history/records/lamassu_type_ii_system/2026-10-03T160135Z-codex-112202.yaml
    sha256: ed88517df510ebe380c981d8774283b166fa45dc3df24943a2775a197c1966f0
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T123955Z-codex-03d7dc.yaml
    sha256: 61140a9b5649396c71cb8f885ffa5d8fff15f291d71b2dafbb06027366d3c7ca
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T131935Z-codex-e20e84.yaml
    sha256: 6a4bc465fa8e3cb2da9e3d4d4d10ebb58c2b61cbce82bb81239589fad5c16c42
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T134416Z-codex-8cc5a0.yaml
    sha256: 4f683a10eaff10b4aa836b217dea455a6fd577bb88a799eec28f23189ca034b7
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T135828Z-codex-e2b8c0.yaml
    sha256: 3084c7a1bcf25ffa405b0fec1210eed808b8a0d62d948ed9f6348c87f5182ad2
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T160130Z-codex-fe8783.yaml
    sha256: 7cf4db7af57cfccb1c13e9abd42b584153acec14df8c5c7da3b2a565d21ee42f
    role: context
  - path: history/records/short_lamassu_system/2026-12-26T160833Z-codex-1c17a5.yaml
    sha256: 6cbfbf2491bb156cc5ea567308a8d3838481fbb90c5e0717f7ed649b916b90e4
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
    sha256: 41ba7d778d063593e033579b3490fda6a56cfdf7ce6d28c4aaf3dbb4d984d361
    role: context
  - path: pages/category/ecology.html
    sha256: 6ccb627493733e6688a30d925a34c606172e59604c70df3732b53917aeb20e1b
    role: context
  - path: pages/category/environment.html
    sha256: 380a7e238efd1fd8ae032dd100d3b705856f055645cb83e7c3791445584dcdb4
    role: context
  - path: pages/category/genomics.html
    sha256: 54b2b72476ffab3e729d1055281eadf237389323ebeb3e1c84ef88f89a5c504f
    role: context
  - path: pages/category/metabolism.html
    sha256: 8732e5f4a497c3c9139bbbcfdf0f60b9734f16c9ceeae304db64aec1e62c9a5e
    role: context
  - path: pages/category/morphology.html
    sha256: ee5442436b0d4fe23ec39b0002ee0604f9178680301c426a50106b8a345d030b
    role: context
  - path: pages/category/observation.html
    sha256: 866c78a23aa0c8339549d6ddb17de575fa2b14e8b6738f17e6b1d3ffc1c4d863
    role: context
  - path: pages/category/other.html
    sha256: 187b9eadb8c2de13c10f7de6d210a9319343c51fd48787aa5891be3df1dc201e
    role: context
  - path: pages/category/physiology.html
    sha256: 2ae2f3f29d1a97691bb55e5068edf7f0d675fcfa89e70c7cb4188f7b566efb68
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 7f144b4992694cbade54de4a226305fbd02367dfa321ccb46ae0dbd1105e63c5
    role: context
  - path: pages/category/upper.html
    sha256: 5cc96bb86d064cd787ffdf82e148aa1fe43578b07f544d45d21d0ea1cc401172
    role: context
  - path: pages/data/traits.json
    sha256: eaecf697a926c8137e21446868774cdf869639c977b0882c0d91cea8b8127ce3
    role: context
  - path: pages/graph.html
    sha256: d0ed4d093e467208423adde7dcf6d2b2b22c62be74fb1326fb58a327b2647347
    role: context
  - path: pages/index.html
    sha256: 70aca2cd358b550bdd16aa49b46185251e014fce4a95b26bb0665aa72a80dcd8
    role: context
  - path: pages/map.html
    sha256: d6bb4829e2e9c8a0e2bec8f9dca3661c213b7d1359645e113df753eb59069c0a
    role: context
  - path: pages/sequence-map.html
    sha256: c35b93655db019f21612c1dad3cc5b1c936922970b932fd9bfde4ccedf2a690c
    role: context
  - path: pages/traits/genomics/lamassu_hnh_system.html
    sha256: 76aa600418bba50fa2972d494acd8e11711d55c4207cfd5f23c02549e20e1109
    role: context
  - path: pages/umap.html
    sha256: 7e6d557aa5d7653138ac3e0e7a38f7a23881b497d0438729784415d1a10493df
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: cc41e4ec7ff51ba44570432d9c4ada80090f98c06f417d80a1666afae94ff0fb
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 6e0202105b803da76005ff46e332a377ca9ff1a523a53089023775b0ac2acbe7
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/lamassu_hnh_system-classification-research-2026-12-26.md
    sha256: 77388db8b2fb55bd7100201b0e40a620205a0b0cce9f059ff0a41106969e6bac
    role: context
  - path: research/lamassu_hnh_system-classification-sources-2026-12-26.json
    sha256: 69370e3c319593d03d04b29fbc28c6533a706299995634c075bcc70b35d0ae83
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_lamassu_hnh_system_trait.py
    sha256: d577b8bb6c983129e0e4a1f170c3b8799aec008d3301fcc7d2b4b834693b47bc
    role: context
  - path: scripts/add_lamassu_type_ii_system_trait.py
    sha256: 03e7df2675a900b91948fd7bbdead782b750ccc463b8d523021c0c9e7013b607
    role: context
  - path: scripts/add_short_lamassu_system_trait.py
    sha256: 31882f3d720022f968a65b1c9b6222bf3ed3e6e9227d2a927ef2550859d95dfb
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
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_lamassu_hnh_system_trait.py
    sha256: d9a790d868e11f107bf56f68fa25505ea2158e6f65853b713fbbe8ee6b38ef24
    role: context
  - path: tests/test_add_lamassu_smek_system_trait.py
    sha256: 71f6a4e2d545e273ce1072bb5996dcf8b145ba4cba8bb7b60259b46e7b87eb69
    role: context
  - path: tests/test_add_lamassu_type_ii_system_trait.py
    sha256: 4fa3c3fb61e3dbe764d5576782a7c4624e3a44c8281f01cf4bd57b3e6469cc86
    role: context
  - path: tests/test_add_short_lamassu_system_trait.py
    sha256: ccdd304617d2a4d73ae5384094fb287975e39df6b9fd5690cfb76f024159db56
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
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_curation_event.py
    sha256: 8cc01fdd5b6854da6d553f3da12cf5ee47cd8f7926da4154e2835901fa577714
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
  path: data/traits/genomics/lamassu_hnh_system.yaml
  target_id: traitmech:000568
  label: Lamassu-HNH system
  ownership_note: Check the two recorded parents of the Lamassu-HNH class against
    the original definitions and cited wording. Keep the scope of the classification
    separate from any claim about function.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The classification
    introduces no new protein or accession.
  target_ids:
  - traitmech:000568
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000568
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000568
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
  - traitmech:000568
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 952 records with
    graphs.
  target_ids:
  - traitmech:000568
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 388 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes
    and the four relevant record writers.
  target_ids:
  - traitmech:000568
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_add_short_lamassu_system_trait.py tests/test_add_lamassu_hnh_system_trait.py
    tests/test_add_lamassu_type_ii_system_trait.py tests/test_add_lamassu_smek_system_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000568
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000568
  command: just validate-strict data/traits/genomics/lamassu_hnh_system.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing example was preserved.
  target_ids:
  - traitmech:000568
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
  - traitmech:000568
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The dry run, validated file round trip and checks for connectivity, grounding,
    example structure, excerpts and discussion anchors passed. Both graph relationships
    follow existing parent links.
  target_ids:
  - traitmech:000568
  command: .venv/bin/python .temp/causal-20261210/hnh-parentage-m5-v1691/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Compared the recorded paper passages with the same fields at introduction.
    Checked the definition across both changes of parent and confirmed the earlier
    verification notes for each passage. Neither original paper was retrieved.
  target_ids:
  - traitmech:000568
  command: .venv/bin/python .temp/causal-20261210/hnh-parentage-m5-v1691/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page preserves the two relationships, their evidence and all
    three grounded classes. The earlier question is linked to the HNH class.
  target_ids:
  - traitmech:000568
  command: .venv/bin/python .temp/causal-20261210/hnh-parentage-m5-v1691/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000568
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 116 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000568
  command: .venv/bin/python .temp/causal-20261210/hnh-parentage-m5-v1691/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: child
  kind: record_content
  reference: data/traits/genomics/lamassu_hnh_system.yaml
  locator: Definition, first passage, synonym scope, example and discussion
  accessed_at: '2026-12-26T16:30:47Z'
  support: supports
  summary: HNH is explicitly named in the short family. The HNH definition also includes
    the component specified by type II. The computational example does not demonstrate
    activity.
  snapshot_sha256: ce03b1500bfd7e19b7c122a9222ce0f46073af4cf26e3e6560a5865513b1f273
- evidence_id: short
  kind: record_content
  reference: data/traits/genomics/short_lamassu_system.yaml
  locator: Definition and parent relation
  accessed_at: '2026-12-26T16:30:47Z'
  support: supports
  summary: The structural family is defined in comparison with long Lamassu. The definition
    places it directly under Lamassu without making it a synonym of type II.
  snapshot_sha256: 060426ed387f5913bd2a8b763dac52e2b666c90e19f22d86b119f3111754ebf8
- evidence_id: second
  kind: record_content
  reference: data/traits/genomics/lamassu_type_ii_system.yaml
  locator: Definition, first evidence item and discussion
  accessed_at: '2026-12-26T16:30:47Z'
  support: supports
  summary: The first quotation supplies the component criterion for type II. The discussion
    explains the definition-based application of that criterion to HNH.
  snapshot_sha256: 108c96bbece6b2f36fb36edc0fdeb8f8b07634cad295a11a982630fc48dc6a68
- evidence_id: first-change
  kind: record_content
  reference: history/records/lamassu_hnh_system/2026-10-03T124014Z-codex-213b36.yaml
  locator: Change from the broad Lamassu parent to the short family
  accessed_at: '2026-12-26T16:30:47Z'
  support: supports
  summary: The more specific placement followed a feature already required by the
    HNH definition. The earlier broader relationship still holds through the short
    family.
  snapshot_sha256: d20a90814d25bf25f0d0fa026481f75fd5a2e213e96479457d7f3e05e90479a4
- evidence_id: second-change
  kind: record_content
  reference: history/records/lamassu_hnh_system/2026-10-03T152000Z-codex-ffab92.yaml
  locator: Addition of the type II parent
  accessed_at: '2026-12-26T16:30:47Z'
  support: supports
  summary: This change preserved the short-family parent. It records a separate inference
    from the component already present in the definition.
  snapshot_sha256: bf2a5de4be1695b22f5def8c0033ba7455d4f1f10566264b6942e38762a66cfa
- evidence_id: hnh-origin
  kind: record_content
  reference: history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml
  locator: Original HNH review history
  accessed_at: '2026-12-26T16:30:47Z'
  support: supports
  summary: The original review reports exact source checks. The passage describing
    the family placement survives unchanged in the HNH record.
  snapshot_sha256: fcf979a06a2fe048992062788efb472d8be96a6516fb04838cab8259b70b6d28
- evidence_id: type-origin
  kind: record_content
  reference: history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml
  locator: First type II history entry
  accessed_at: '2026-12-26T16:30:47Z'
  support: supports
  summary: The earlier review checked the two quoted passages against the respective
    sources. The graph uses the first, which gives the type II criterion.
  snapshot_sha256: 7ee03daf4aab950f6a07a4f2e1654dfb50c052b977c9e0d1efde23e9f7852cdf
- evidence_id: availability
  kind: search
  reference: Local search for the two cited studies
  locator: Local literature catalog and archived source text
  accessed_at: '2026-12-26T16:24:42Z'
  support: unknown
  summary: The two recorded passages were verified against their respective original
    commits. The searchable local material did not yield the underlying articles.
  snapshot_sha256: bd5e67f91d397f5853e1cd6aa15ccf67c0123bbe74a42af0f0d870a6b2f09fcc
  search_scope: Checked the unchanged catalog and revalidated hashes for 4,966 archived
    files and 1,464 additional local objects in the earlier family search, which included
    both publication identifiers and ignored paths. Also checked the text of one large
    PDF and 68 files that had failed PDF extraction. Unavailable objects, images,
    unsupported formats and short text layers limit this result. No external retrieval.
assessments:
- assessment_id: identity
  area: identity
  topic: Did the definition change as the parents were refined?
  outcome: supported
  summary: The definition, prior evidence, synonyms and example match the original
    HNH record and both later versions. The graph follows the existing parent links.
  target_ids:
  - traitmech:000568
  evidence_ids:
  - child
  - first-change
  - second-change
- assessment_id: family
  area: graph
  topic: Which study directly names the family?
  outcome: supported
  summary: Haudiquet and colleagues place HNH in the short family. This agrees with
    the short-form restriction in the curated definition.
  target_ids:
  - traitmech:000568
  evidence_ids:
  - child
  - short
  - first-change
  - hnh-origin
- assessment_id: composition
  area: graph
  topic: Which link is inferred?
  outcome: supported
  summary: Payne and colleagues define type II by the presence of an additional component.
    Applying that criterion to the HNH definition gives the second relationship. The
    survey percentage is not specific to HNH.
  target_ids:
  - traitmech:000568
  evidence_ids:
  - child
  - second
  - second-change
  - type-origin
- assessment_id: distinction
  area: scope
  topic: Do both parents mean the same thing?
  outcome: supported
  summary: The structural comparison and the component classification answer distinct
    questions. The graph contains neither an equivalence nor a subclass relationship
    between the parents.
  target_ids:
  - traitmech:000568
  evidence_ids:
  - short
  - second
  - first-change
  - second-change
- assessment_id: provenance
  area: evidence
  topic: How far were both citations checked?
  outcome: supported
  summary: Each excerpt matches its original committed record. The two histories document
    the earlier checks. The article text was unavailable for a fresh comparison.
  target_ids:
  - traitmech:000568
  evidence_ids:
  - hnh-origin
  - type-origin
  - availability
- assessment_id: activity
  area: scope
  topic: Does the graph validate a biological function?
  outcome: unknown
  summary: The example is computational and the related label has a broader scope.
    The graph supplies no experimental evidence. The discussion of model scope and
    function remains open.
  target_ids:
  - traitmech:000568
  evidence_ids:
  - child
  - second-change
findings: []
actions: []
links:
- research/lamassu_hnh_system-classification-sources-2026-12-26.json
- research/lamassu_hnh_system-classification-research-2026-12-26.md
- history/records/lamassu_hnh_system/2026-12-26T162526Z-codex-79ef53.yaml
- history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml
- history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml
- history/records/lamassu_hnh_system/2026-10-03T124014Z-codex-213b36.yaml
- history/records/lamassu_hnh_system/2026-10-03T152000Z-codex-ffab92.yaml
limitations:
- Both article excerpts match earlier committed records. The original papers were
  unavailable for a fresh comparison in the local search.
- The first paper names the short family. The second supplies the definition of type
  II. Its survey statistic applies to that study, not specifically to HNH.
- The historical example remains computational. This review did not recheck the original
  dataset or taxonomic identification and makes no inference about activity.
tags:
- microbiology
- classification
- genomics
```
