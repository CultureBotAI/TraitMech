# Which source names Druantia type II directly?

- Review: 20261226T181711Z-druantia-ii-classification
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T18:09:35Z
- Finished UTC: 2026-12-26T18:17:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The table names type II. The later study uses it to describe another variant. The new links document classification and leave the activity of the complete system unresolved.

## Scope And Provenance

Review the source attribution and hierarchy of the Druantia type II possession record.

Selection: The record lacked a graph and its first excerpt used type II as a comparator. The family record preserved a direct naming source.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 581004a949924d29835e90f8bfd4fddb7ebd48b8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000579 | data/traits/genomics/druantia_type_ii_system.yaml | maintained | Druantia type II system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000579 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000579 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000579 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000579 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000579 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000579 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000579 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000579 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000579 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000579 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000579 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000579 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000579 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000579 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000579 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000579 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000579 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000579 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000579 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000579 | The dashboard reflects the new curation timestamp and 960 records with graphs. |
| focused tests | passed | True | traitmech:000579 | All 386 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes proposal citations and the three Druantia subtype writers. |
| history recheck | passed | True | traitmech:000579 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000579 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000579 | The structural canonical example audit passed with live resolution disabled. The existing example was preserved. |
| discussion and provenance tests | passed | True | traitmech:000579 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000579 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. Each of the three parent links has a distinct retained excerpt. |
| source check | passed | True | traitmech:000579 | Matched three excerpts to their earliest record revisions. Checked the original table against the family review, the study locator correction and the variant attribution. The local archive yielded a bibliographic reference only. |
| product comparison | passed | True | traitmech:000579 | The rendered page preserves all three relationships, their evidence and all four grounded classes. The open discussion links to type II. |
| qc | passed | True | traitmech:000579 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000579 | The 120 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which source names type II directly?

identity: supported. Targets: traitmech:000579.

The opening of the Druantia row in Table 1 names type II. The family history independently confirms that this identifier is the intended child record.

### How do the two types fit into the family?

graph: supported. Targets: traitmech:000579.

Types II and IV are siblings within Druantia. The third link follows the family to its parent. The graph focuses on the comparison and the family record lists all four children. Separate loci can give one organism both possession traits.

### Which variant does the later quotation describe?

evidence: supported. Targets: traitmech:000579.

The opening words describe the variant. Type II provides the comparison. The longer excerpt shares the same beginning and source. The numeral IV depends on the existing figure attribution. The locator correction preserved that attribution. Fresh figure verification remains unavailable.

### What does the article list add?

evidence: supported. Targets: traitmech:000579.

It identifies the family publication by title and DOI. The entry supports the broader classification and supplies no independent test of either variant.

### What mechanism applies to the full system?

scope: unknown. Targets: traitmech:000579.

Classification does not establish a mechanism. The earlier correction also removed an unsupported generalization from the family. The discussion remains open.

### What activity does the example demonstrate in the source organism?

scope: unknown. Targets: traitmech:000579.

The example documents the source of the locus. The preprint observations on a component leave full-system activity in the source organism open. The example remains unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| second | data/traits/genomics/druantia_type_ii_system.yaml; Definition, example, evidence and discussion | supports | The record concerns possession. The table entry names type II. The earlier quotation uses type II as a reference for a different variant. The example retains its original scope. |
| fourth | data/traits/genomics/druantia_type_iv_system.yaml; First excerpt and notes | supports | The type IV record quotes more of the same passage and attributes its interpretation to the Results and Figure 2C. |
| family | data/traits/genomics/druantia_system.yaml; First excerpt, parent assignment and classification graph | supports | The table lists type II within Druantia. The family has four recorded children and belongs to the broader phage defense system class. |
| parent | data/traits/genomics/phage_defense_system.yaml; Label and identifier | supports | The identifier on the family record resolves to the phage defense system class. |
| catalog | data/traits/genomics/druantia_iii_system.yaml; Fourth excerpt, family article list | supports | The article list maps the family name to the Doron publication. This row is independent of the functional claims about type III. |
| correction | history/records/druantia_system/2026-10-03T194522Z-codex-55bc39.yaml; Change to the family definition | supports | The earlier correction withdrew a universal claim about the family mechanism. |
| crosslink | history/records/druantia_system/2026-10-03T212555Z-codex-582105.yaml; Update to the family discussion | supports | The earlier curator linked the type II class from the family record. |
| accepted | history/records/druantia_type_iv_system/2026-10-03T194519Z-codex-7c2212.yaml; Creation of the type IV class | supports | The earlier review treats the later variant as a separate class under Druantia. |
| initial | history/records/druantia_type_ii_system/2026-10-03T212553Z-codex-afdf61.yaml; Creation of the type II class | supports | The record preserves the distinction between a locus source and evidence of full-system activity. |
| locator | history/records/druantia_type_ii_system/2026-10-03T213223Z-codex-e7f0cb.yaml; Correction to the subsection name | supports | The earlier review corrected the Results subsection title after examining the XML. The selected words and Figure 2C reference stayed the same. |
| availability | Local search for Druantia and cited source identifiers; Retained sources and literature catalog | unknown | The one text match was a bibliographic citation of the original study. It supplied no table or figure. Each selected excerpt was checked against the earlier record. The publications and article list were not checked afresh. |

## Limits And Additional Notes

- The three distinct excerpts were checked against previously committed records. The original publications and catalog were not reopened.
- The type IV name relies on the earlier review of Figure 2C. The comparison alone omits the numeral. The short and long versions of the comparison refer to the same passage.
- The preprint identifies the example as the locus source. The activity of the full system in the source organism remains unresolved. No new protein or taxonomic assessment was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T181711Z-druantia-ii-classification
kind: record
repository: CultureBotAI/TraitMech
title: Which source names Druantia type II directly?
started_at: '2026-12-26T18:09:35Z'
finished_at: '2026-12-26T18:17:11Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the short and long versions of the passage,
    checked the recorded table and registry entries against earlier commits and verified
    the rendered links.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The table names type II. The later study uses it to describe another variant.
  The new links document classification and leave the activity of the complete system
  unresolved.
scope:
  description: Review the source attribution and hierarchy of the Druantia type II
    possession record.
  selection: The record lacked a graph and its first excerpt used type II as a comparator.
    The family record preserved a direct naming source.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000579
  exclusions:
  - target: Fresh primary sources and external identifier resolution
    reason: The review used retained excerpts and history. No source retrieval or
      taxonomic lookup was performed.
  - target: Functional interpretation and edits to related records
    reason: The related records supplied classification evidence only. The activity
      of the complete system remains open.
source:
  git_revision: 581004a949924d29835e90f8bfd4fddb7ebd48b8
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
    sha256: 15a27782e06f4dcf2b3cfd31d1e3ba22eeeda21173ce333e877f73321b18dcb6
    role: context
  - path: app/dashboard/priority.html
    sha256: 793a488e8f28519da32f5e7c711a270a2a6986290aa043badd6d0772b697e55e
    role: context
  - path: app/dashboard/priority.json
    sha256: fcc05d3535910c32a13deed71e5e25a9cbd2c2576113fc429b7e9185539904c5
    role: context
  - path: app/discussions/data.js
    sha256: 4deeb0f15eb0bde9fcb353c99c918a3c7d4ce5a108ff919f262cde2553c113a5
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
    sha256: 3347a31939cf8ceca976bf36fe9916f70994336e35c2b2a0d20ab237bff0aac8
    role: context
  - path: dashboard/index.html
    sha256: 1da2801fe1cbbb78bab25d510677abaa9ca295ab96eba9f0558cf0298f671167
    role: context
  - path: data/traits/genomics/druantia_iii_system.yaml
    sha256: 298ca60ed8e3b1fc79cfcbb7a06eeb598b017e7f50703b9a5da7f560abbcf661
    role: context
  - path: data/traits/genomics/druantia_system.yaml
    sha256: d1bac0953b5e7393308f71113e753861c4d1c2aaf711d935bd1846577095d2fe
    role: context
  - path: data/traits/genomics/druantia_type_ii_system.yaml
    sha256: f1653d9a769ae11d484071c494195107f4b042c52f9caee998d676a44b3914ce
    role: target
  - path: data/traits/genomics/druantia_type_iv_system.yaml
    sha256: 830fd87c88a4b599b5e7c18ec980fd12dd925c12c24b880e3c627d87c8a56d57
    role: context
  - path: data/traits/genomics/phage_defense_system.yaml
    sha256: 37e9acdb5482cc2ed8a9bda28cbc3d6f072008016dbc09f9cdecbd062f1856a6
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
  - path: history/records/druantia_iii_system/2026-10-03T012414Z-claude-code-47813a.yaml
    sha256: adf3641dbfe2083c74a50d9839b34ef16060be8d382826e54d85ccb8f50b91e2
    role: context
  - path: history/records/druantia_system/2026-09-16T003600Z-codex-4f8b08.yaml
    sha256: c275436ca6fbff41bb30ccc7ef912e8ed1d4905fdcc05f154ea609dcaa7325bd
    role: context
  - path: history/records/druantia_system/2026-10-03T012415Z-claude-code-31aa76.yaml
    sha256: 7c1c2a5d146652735ea08c55db8685bbf7c51663042d0658b7dc5ec4e6ae5ba0
    role: context
  - path: history/records/druantia_system/2026-10-03T194522Z-codex-55bc39.yaml
    sha256: db28657f7fba402fa40f34823cc753eb00275467cea2163d451815698bda103f
    role: context
  - path: history/records/druantia_system/2026-10-03T202701Z-codex-27ec2e.yaml
    sha256: 947081afce6553183bd1909e058b4991366d2fec4204bedec637b1dcc2d390ab
    role: context
  - path: history/records/druantia_system/2026-10-03T212555Z-codex-582105.yaml
    sha256: 90c24bc185179562e3de7ae2bc375bf15c293dda3041cc6ef952dea5c9293014
    role: context
  - path: history/records/druantia_system/2026-12-26T171458Z-codex-6d095f.yaml
    sha256: ffefe519637f33f67d13be824442ae3a8b617bdec43c9aae746d475c6da83197
    role: context
  - path: history/records/druantia_type_ii_system/2026-10-03T212553Z-codex-afdf61.yaml
    sha256: 8d6aa9d9332dfbc051d736a9950cb7ec98e2ab0f88ffed1d851986bb406c1204
    role: context
  - path: history/records/druantia_type_ii_system/2026-10-03T213223Z-codex-e7f0cb.yaml
    sha256: b2324bf801328c35504e40ed1e6fe376d8716df88243afe0ed6d2c416cb2b066
    role: context
  - path: history/records/druantia_type_ii_system/2026-12-26T181137Z-codex-476486.yaml
    sha256: 2475a12cd3b143a5268a498c6c1de4bcd8e7c58058ff6f77a526c7b5f6e07a51
    role: context
  - path: history/records/druantia_type_iv_system/2026-10-03T194519Z-codex-7c2212.yaml
    sha256: c14887037c590fc7fcd10f70b4c3eb97d636cdf8d154152426ed33e41e28682f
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
    sha256: 67d51d908c37ba24fd8c1441c5e593c4a96a258f309b32f582dd58f04e4fd153
    role: context
  - path: pages/category/ecology.html
    sha256: a36344427932fbc4b1a39c3dee5ab44b3c2b082aee779006252c1ec0742f9f35
    role: context
  - path: pages/category/environment.html
    sha256: 9a2146b97c1708f5187c7cf434402ba706baeff21c2a9955da0fa31a3a5b4044
    role: context
  - path: pages/category/genomics.html
    sha256: 6cc1e6480dd2ede2a50f8865e32ad8cca5fd15087433892174fa857ff7a36377
    role: context
  - path: pages/category/metabolism.html
    sha256: ba54042766ca5a55a725773debf87097d825ac86c9a65e55e90984b90319c266
    role: context
  - path: pages/category/morphology.html
    sha256: 90fe5d5111e86606dd48baf761043379abe5deac9206044a36b0784333308310
    role: context
  - path: pages/category/observation.html
    sha256: 8224b72fbb3a30b92cdb20d152591a02966d42a1bb4d0a66b29359275ca516cf
    role: context
  - path: pages/category/other.html
    sha256: e729686cf1790b7e294a4bf509e0af04f97ed81e37f8d20b76a250fb49af0749
    role: context
  - path: pages/category/physiology.html
    sha256: 821f68faaa18e5a4d5c4f7d9d610993dace8f46218b3ceaa21d7ba5c6869e849
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 6b0fdddc88e3a45ff00d8f4c8302d2f36f07b7e34a6ea4a4c98882b09b5afd29
    role: context
  - path: pages/category/upper.html
    sha256: f9295fa84ccda135da327100da9f9658a6f111bb4e8f1aa04dd7c2be7ec344c2
    role: context
  - path: pages/data/traits.json
    sha256: b927f2cc0df5c2c1a360b82a93c39a71353a6f88b5f617089084232ccf4e79c1
    role: context
  - path: pages/graph.html
    sha256: e72e8db09b6c43b3f5fae8b950d3372b92e954becabbe22d0c34f431c0f27f62
    role: context
  - path: pages/index.html
    sha256: ea0e7c85dd7fc59d7e87fac9b6a3c949b86255b5d3d4464840320cd5da6baa53
    role: context
  - path: pages/map.html
    sha256: 33397372919f3fcedf45567a352e4123cf384c3d1b12faa141c5b290463b537a
    role: context
  - path: pages/sequence-map.html
    sha256: a3de7ccf0defc08c4d8954bc06d2dfde0ed895d87fbc06fcea2da653495be756
    role: context
  - path: pages/traits/genomics/druantia_type_ii_system.html
    sha256: 85e6d9825ff8721760800a2628164a65f3ee0589d1a36ad50344787a436e9533
    role: context
  - path: pages/umap.html
    sha256: bdc9b5bf76ce0d5fe06b8af11c4f8947ae13805418b5446aaffdff4427c39480
    role: context
  - path: proposals/metpo_traitmech_v456/proposal.md
    sha256: d52fdc07ba3b653d9428af87e0be05bfc3cd698ccc8fd0fee0c89b595c357e26
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 536202d00ed586eb0b127e924bf84ab424d1332a9d14cc74940c7add297df8be
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 535071292f200b01ec76746b222b1e326bf29a8ec8c20444215895b0e501d693
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: ec26c3c3c32a3b004a52235547066e8815e2d5748645458ad6920e579b0ec672
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/druantia_system-classification-research-2026-12-26.md
    sha256: 8214b177b70c38f5fc037fe3eda66d7bb79fd6333500196b7e052523dde38fb4
    role: context
  - path: research/druantia_system-classification-sources-2026-12-26.json
    sha256: d54a04f3f8886bcac134a23f3e0edd77a046bc285fcc5bb4dcfad92b077d933f
    role: context
  - path: research/druantia_type_ii_system-classification-research-2026-12-26.md
    sha256: eb2245d3e14af6baef9d84b1e38e5de4408265b164cf79355ad256436780bfd0
    role: context
  - path: research/druantia_type_ii_system-classification-sources-2026-12-26.json
    sha256: 12365dbb7cc460b251d7b4d4301a9db2e3aa930e3b64554b6c7be93f92a94c9f
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_druantia_iii_system_trait.py
    sha256: ecc3e12a23f578bafb91f370966a54b22beeda6df705ec62c51b75a5d2d13660
    role: context
  - path: scripts/add_druantia_system_trait.py
    sha256: 20327b9da11fd4f53e7861dbb5f9e944f3fb0d8e2e50185cf58f3ce5391be94b
    role: context
  - path: scripts/add_druantia_type_i_system_trait.py
    sha256: 8b64b5a2fbecf037b34f59889050d4b9eb1e77fae2a92247650797dbc1dc666c
    role: context
  - path: scripts/add_druantia_type_ii_system_trait.py
    sha256: 1bafd330b49714355cf60773286ee6c6f4bcaee318dc58bab3a05e5ec91ac9dd
    role: context
  - path: scripts/add_druantia_type_iv_system_trait.py
    sha256: 9f47e53f68dfbca3f597da3e39b61e02d1777044cf961f137c8f0bffcd25a371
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
  - path: tests/test_add_druantia_type_i_system_trait.py
    sha256: 7c2743f4a94f8a6984654ecffd88fa2163122dbb0c45a786ee15f47bb4dd4679
    role: context
  - path: tests/test_add_druantia_type_ii_system_trait.py
    sha256: e272e90cd086966809c837e786d3d8f6c55bf3a1bedbf405f05655882f51eba9
    role: context
  - path: tests/test_add_druantia_type_iv_system_trait.py
    sha256: 0f7d41b6fcd89d7e6875ba354ff9ac04ea8a0a000063efc6e897fc33d6f1231c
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
  path: data/traits/genomics/druantia_type_ii_system.yaml
  target_id: traitmech:000579
  label: Druantia type II system
  ownership_note: Check which study names Druantia type II directly and which uses
    it as a comparator. Review classification of locus possession separately from
    evidence for function.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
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
  - traitmech:000579
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000579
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
  - traitmech:000579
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
  - traitmech:000579
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 960 records with
    graphs.
  target_ids:
  - traitmech:000579
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 386 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes
    proposal citations and the three Druantia subtype writers.
  target_ids:
  - traitmech:000579
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_add_druantia_type_i_system_trait.py
    tests/test_add_druantia_type_iv_system_trait.py tests/test_audit_proposals.py
    tests/test_add_druantia_type_ii_system_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000579
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000579
  command: just validate-strict data/traits/genomics/druantia_type_ii_system.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing example was preserved.
  target_ids:
  - traitmech:000579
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
  - traitmech:000579
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The dry run, validated file round trip and checks for connectivity, grounding,
    example structure, excerpts and discussion anchors passed. Each of the three parent
    links has a distinct retained excerpt.
  target_ids:
  - traitmech:000579
  command: .venv/bin/python .temp/causal-20261210/druantia-ii-scope-m5-v1701/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Matched three excerpts to their earliest record revisions. Checked the
    original table against the family review, the study locator correction and the
    variant attribution. The local archive yielded a bibliographic reference only.
  target_ids:
  - traitmech:000579
  command: .venv/bin/python .temp/causal-20261210/druantia-ii-scope-m5-v1701/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page preserves all three relationships, their evidence and
    all four grounded classes. The open discussion links to type II.
  target_ids:
  - traitmech:000579
  command: .venv/bin/python .temp/causal-20261210/druantia-ii-scope-m5-v1701/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000579
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 120 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000579
  command: .venv/bin/python .temp/causal-20261210/druantia-ii-scope-m5-v1701/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: second
  kind: record_content
  reference: data/traits/genomics/druantia_type_ii_system.yaml
  locator: Definition, example, evidence and discussion
  accessed_at: '2026-12-26T18:17:11Z'
  support: supports
  summary: The record concerns possession. The table entry names type II. The earlier
    quotation uses type II as a reference for a different variant. The example retains
    its original scope.
  snapshot_sha256: f1653d9a769ae11d484071c494195107f4b042c52f9caee998d676a44b3914ce
- evidence_id: fourth
  kind: record_content
  reference: data/traits/genomics/druantia_type_iv_system.yaml
  locator: First excerpt and notes
  accessed_at: '2026-12-26T18:17:11Z'
  support: supports
  summary: The type IV record quotes more of the same passage and attributes its interpretation
    to the Results and Figure 2C.
  snapshot_sha256: 830fd87c88a4b599b5e7c18ec980fd12dd925c12c24b880e3c627d87c8a56d57
- evidence_id: family
  kind: record_content
  reference: data/traits/genomics/druantia_system.yaml
  locator: First excerpt, parent assignment and classification graph
  accessed_at: '2026-12-26T18:17:11Z'
  support: supports
  summary: The table lists type II within Druantia. The family has four recorded children
    and belongs to the broader phage defense system class.
  snapshot_sha256: d1bac0953b5e7393308f71113e753861c4d1c2aaf711d935bd1846577095d2fe
- evidence_id: parent
  kind: record_content
  reference: data/traits/genomics/phage_defense_system.yaml
  locator: Label and identifier
  accessed_at: '2026-12-26T18:17:11Z'
  support: supports
  summary: The identifier on the family record resolves to the phage defense system
    class.
  snapshot_sha256: 37e9acdb5482cc2ed8a9bda28cbc3d6f072008016dbc09f9cdecbd062f1856a6
- evidence_id: catalog
  kind: record_content
  reference: data/traits/genomics/druantia_iii_system.yaml
  locator: Fourth excerpt, family article list
  accessed_at: '2026-12-26T18:17:11Z'
  support: supports
  summary: The article list maps the family name to the Doron publication. This row
    is independent of the functional claims about type III.
  snapshot_sha256: 298ca60ed8e3b1fc79cfcbb7a06eeb598b017e7f50703b9a5da7f560abbcf661
- evidence_id: correction
  kind: record_content
  reference: history/records/druantia_system/2026-10-03T194522Z-codex-55bc39.yaml
  locator: Change to the family definition
  accessed_at: '2026-12-26T18:17:11Z'
  support: supports
  summary: The earlier correction withdrew a universal claim about the family mechanism.
  snapshot_sha256: db28657f7fba402fa40f34823cc753eb00275467cea2163d451815698bda103f
- evidence_id: crosslink
  kind: record_content
  reference: history/records/druantia_system/2026-10-03T212555Z-codex-582105.yaml
  locator: Update to the family discussion
  accessed_at: '2026-12-26T18:17:11Z'
  support: supports
  summary: The earlier curator linked the type II class from the family record.
  snapshot_sha256: 90c24bc185179562e3de7ae2bc375bf15c293dda3041cc6ef952dea5c9293014
- evidence_id: accepted
  kind: record_content
  reference: history/records/druantia_type_iv_system/2026-10-03T194519Z-codex-7c2212.yaml
  locator: Creation of the type IV class
  accessed_at: '2026-12-26T18:17:11Z'
  support: supports
  summary: The earlier review treats the later variant as a separate class under Druantia.
  snapshot_sha256: c14887037c590fc7fcd10f70b4c3eb97d636cdf8d154152426ed33e41e28682f
- evidence_id: initial
  kind: record_content
  reference: history/records/druantia_type_ii_system/2026-10-03T212553Z-codex-afdf61.yaml
  locator: Creation of the type II class
  accessed_at: '2026-12-26T18:17:11Z'
  support: supports
  summary: The record preserves the distinction between a locus source and evidence
    of full-system activity.
  snapshot_sha256: 8d6aa9d9332dfbc051d736a9950cb7ec98e2ab0f88ffed1d851986bb406c1204
- evidence_id: locator
  kind: record_content
  reference: history/records/druantia_type_ii_system/2026-10-03T213223Z-codex-e7f0cb.yaml
  locator: Correction to the subsection name
  accessed_at: '2026-12-26T18:17:11Z'
  support: supports
  summary: The earlier review corrected the Results subsection title after examining
    the XML. The selected words and Figure 2C reference stayed the same.
  snapshot_sha256: b2324bf801328c35504e40ed1e6fe376d8716df88243afe0ed6d2c416cb2b066
- evidence_id: availability
  kind: search
  reference: Local search for Druantia and cited source identifiers
  locator: Retained sources and literature catalog
  accessed_at: '2026-12-26T18:10:40Z'
  support: unknown
  summary: The one text match was a bibliographic citation of the original study.
    It supplied no table or figure. Each selected excerpt was checked against the
    earlier record. The publications and article list were not checked afresh.
  snapshot_sha256: 85567a1db8089c27954a405ffb2a1220da84c184b07fcfb57fd851a4f4c2983e
  search_scope: Checked 4,966 archived files including ignored paths and 1,486 additional
    library objects including 22 spreadsheets. Also checked catalog metadata, one
    large PDF and raw files for 68 failed PDF extractions. Uncached objects, two binary
    files, unsupported formats and incomplete text layers limit coverage. No OCR or
    external retrieval.
assessments:
- assessment_id: identity
  area: identity
  topic: Which source names type II directly?
  outcome: supported
  summary: The opening of the Druantia row in Table 1 names type II. The family history
    independently confirms that this identifier is the intended child record.
  target_ids:
  - traitmech:000579
  evidence_ids:
  - second
  - family
  - crosslink
- assessment_id: parents
  area: graph
  topic: How do the two types fit into the family?
  outcome: supported
  summary: Types II and IV are siblings within Druantia. The third link follows the
    family to its parent. The graph focuses on the comparison and the family record
    lists all four children. Separate loci can give one organism both possession traits.
  target_ids:
  - traitmech:000579
  evidence_ids:
  - second
  - fourth
  - family
  - parent
  - accepted
- assessment_id: comparison
  area: evidence
  topic: Which variant does the later quotation describe?
  outcome: supported
  summary: The opening words describe the variant. Type II provides the comparison.
    The longer excerpt shares the same beginning and source. The numeral IV depends
    on the existing figure attribution. The locator correction preserved that attribution.
    Fresh figure verification remains unavailable.
  target_ids:
  - traitmech:000579
  evidence_ids:
  - second
  - fourth
  - accepted
  - locator
  - availability
- assessment_id: catalogue
  area: evidence
  topic: What does the article list add?
  outcome: supported
  summary: It identifies the family publication by title and DOI. The entry supports
    the broader classification and supplies no independent test of either variant.
  target_ids:
  - traitmech:000579
  evidence_ids:
  - catalog
  - parent
  - family
- assessment_id: activity
  area: scope
  topic: What mechanism applies to the full system?
  outcome: unknown
  summary: Classification does not establish a mechanism. The earlier correction also
    removed an unsupported generalization from the family. The discussion remains
    open.
  target_ids:
  - traitmech:000579
  evidence_ids:
  - family
  - correction
  - second
- assessment_id: example
  area: scope
  topic: What activity does the example demonstrate in the source organism?
  outcome: unknown
  summary: The example documents the source of the locus. The preprint observations
    on a component leave full-system activity in the source organism open. The example
    remains unchanged.
  target_ids:
  - traitmech:000579
  evidence_ids:
  - second
  - initial
findings: []
actions: []
links:
- research/druantia_type_ii_system-classification-sources-2026-12-26.json
- research/druantia_type_ii_system-classification-research-2026-12-26.md
- history/records/druantia_type_ii_system/2026-12-26T181137Z-codex-476486.yaml
- history/records/druantia_system/2026-09-16T003600Z-codex-4f8b08.yaml
- history/records/druantia_system/2026-10-03T194522Z-codex-55bc39.yaml
- history/records/druantia_system/2026-10-03T212555Z-codex-582105.yaml
- history/records/druantia_type_iv_system/2026-10-03T194519Z-codex-7c2212.yaml
- history/records/druantia_type_ii_system/2026-10-03T212553Z-codex-afdf61.yaml
- history/records/druantia_type_ii_system/2026-10-03T213223Z-codex-e7f0cb.yaml
- history/records/druantia_iii_system/2026-10-03T012414Z-claude-code-47813a.yaml
- history/records/druantia_system/2026-12-26T171458Z-codex-6d095f.yaml
limitations:
- The three distinct excerpts were checked against previously committed records. The
  original publications and catalog were not reopened.
- The type IV name relies on the earlier review of Figure 2C. The comparison alone
  omits the numeral. The short and long versions of the comparison refer to the same
  passage.
- The preprint identifies the example as the locus source. The activity of the full
  system in the source organism remains unresolved. No new protein or taxonomic assessment
  was performed.
tags:
- microbiology
- classification
- genomics
```
