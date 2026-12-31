# What does SMEK name in the Lamassu and DS-27 records?

- Review: 20261226T165928Z-lamassu-smek-name-scope
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T16:51:01Z
- Finished UTC: 2026-12-26T16:59:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The records use SMEK at different levels. The graph keeps the two paths separate until their common parent. The type II link follows from the current definition. Length and function remain open.

## Scope And Provenance

Review the Lamassu-SMEK classification, the shared name and the scope of the four parent links.

Selection: The record lacked a graph and its open discussion flags a name shared with DS-27.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5641d4ef8e0a1107550adfc4b2720d94f685e8b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000569 | data/traits/genomics/lamassu_smek_system.yaml | maintained | Lamassu-SMEK system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000569 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000569 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000569 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000569 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000569 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000569 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000569 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000569 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000569 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000569 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000569 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000569 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000569 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000569 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000569 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000569 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000569 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000569 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000569 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000569 | The dashboard reflects the new curation timestamp and 955 records with graphs. |
| focused tests | passed | True | traitmech:000569 | All 431 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes and six relevant record writers. |
| history recheck | passed | True | traitmech:000569 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000569 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000569 | The structural canonical example audit passed with live resolution disabled. The existing example was preserved. |
| discussion and provenance tests | passed | True | traitmech:000569 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000569 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. Six distinct recorded excerpts support the four links. |
| source check | passed | True | traitmech:000569 | Compared the six passages at introduction, confirmed the distinct synonym scopes and traced the change of direct parent. The articles and source tables were unavailable for direct comparison. |
| product comparison | passed | True | traitmech:000569 | The rendered page preserves the four relationships, their evidence and all five grounded classes. The open discussion links to Lamassu-SMEK. |
| qc | passed | True | traitmech:000569 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000569 | The 134 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What does the bare word SMEK mean?

identity: supported. Targets: traitmech:000569.

Its interpretation depends on the source. One record describes a whole system named for a domain. The other retains a working name for the unit displayed as DS-27. The shared text cannot support an exact synonym between the records.

### How do the two class paths meet?

graph: supported. Targets: traitmech:000569.

The Lamassu-SMEK path passes through type II and Lamassu. DS-27 has a direct link to the broad phage defense class. The four links reproduce existing parent assignments.

### What supports the more specific parent?

graph: supported. Targets: traitmech:000569.

The original Lamassu-SMEK definition already included LmuC before the direct parent changed. The classification follows from the type II criterion. The article that names SMEK in the short family cannot establish this link on its own.

### Do the annotations establish a single length family?

scope: unknown. Targets: traitmech:000569.

The article associates SMEK with the short family. The earlier source assessment flags multiple component rows for one exceptional annotation. The outlying call alone cannot validate a biological subtype or settle the scope of the whole class.

### How were the excerpts counted and checked?

evidence: supported. Targets: traitmech:000569.

Six passages match the same fields in the committed records at introduction. Dataset S1 and Table S8 each belong to a cited article. Counting by publication gives three studies. The original text and workbooks could not be rechecked locally.

### Does the shared label establish common activity?

scope: unknown. Targets: traitmech:000569.

The naming convention and class hierarchy establish no transfer of activity from DS-27 to Lamassu-SMEK. The existing example and discussion retain their original scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| smek | data/traits/genomics/lamassu_smek_system.yaml; Definition, synonyms, evidence items 1, 6 and 8, and the open discussion | supports | SMEK qualifies a component in the name of a whole Lamassu system. Two compound labels remain related synonyms. The retained annotation exception leaves the length family open. |
| ds | data/traits/genomics/ds_27_system.yaml; Definition, related synonym and Table S8 mapping | supports | The same string was used for a transcriptional unit. Its display name is DS-27. The bare name has related synonym scope in this record. |
| component | data/traits/genomics/lamassu_type_ii_system.yaml; First passage and definition | supports | The additional component defines the type II class. Applying that criterion to the existing Lamassu-SMEK definition supports the link. |
| family | data/traits/genomics/lamassu_system.yaml; Second passage and parent class | supports | The authors describe the wider Lamassu family as antiviral. Its parent is the phage defense system class. |
| common | data/traits/genomics/phage_defense_system.yaml; Identifier and class label | supports | This class is the direct parent of Lamassu and DS-27 in the corpus. |
| first | history/records/lamassu_smek_system/2026-10-03T111700Z-codex-09d3d1.yaml; Original review of the Lamassu-SMEK label | supports | The earlier review describes matching the spreadsheet cells. It counts distinct calls and identifies the exceptional annotation. |
| change | history/records/lamassu_smek_system/2026-10-03T152002Z-codex-c13b2d.yaml; Refinement of the parent | supports | Type II became the direct parent on the basis of the existing definition. The change left the length family unresolved. |
| type-origin | history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml; Introduction of type II | supports | The earlier review records a direct check of the published component criterion. |
| family-origin | history/records/lamassu_system/2026-09-15T231441Z-codex-61a02a.yaml; Introduction of Lamassu | supports | The earlier entry identifies the family and its literature sources. |
| other-origin | history/records/ds_27_system/2026-09-29T041310Z-codex-916618.yaml; Introduction of DS-27 | supports | The history identifies Table S8 as the source for the mapping from the working name to the display name. |
| availability | Local search for the three publications and their associated tables; Archived source texts, literature catalog and cached objects including spreadsheet content | unknown | Text and metadata matches were unrelated to these records. The six passages could be traced to the original committed records. The papers and source tables were unavailable for fresh comparison. |

## Limits And Additional Notes

- Six excerpts match their original committed sources. The three papers and their source tables were unavailable for a fresh comparison.
- The earlier counts are retained as a report about annotations. The length exception remains unresolved. The graph leaves activity open.
- No renewed taxonomic check or reassessment of the existing example was performed. The graph keeps the two meanings of SMEK separate without excluding their coexistence in an organism.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T165928Z-lamassu-smek-name-scope
kind: record
repository: CultureBotAI/TraitMech
title: What does SMEK name in the Lamassu and DS-27 records?
started_at: '2026-12-26T16:51:01Z'
finished_at: '2026-12-26T16:59:28Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared both uses of the name, traced the direct
    parent assignments and six passages in Git, and checked the rendered graph against
    the YAML.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The records use SMEK at different levels. The graph keeps the two paths separate
  until their common parent. The type II link follows from the current definition.
  Length and function remain open.
scope:
  description: Review the Lamassu-SMEK classification, the shared name and the scope
    of the four parent links.
  selection: The record lacked a graph and its open discussion flags a name shared
    with DS-27.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000569
  exclusions:
  - target: Full articles, original tables and renewed taxonomic resolution
    reason: The comparison used committed evidence and prior source checks. The local
      search did not recover the papers or original tables.
  - target: Experimental activity and full review of related records
    reason: The other records provide context for the name and parent relationships.
      The graph makes no claim about functional equivalence.
source:
  git_revision: 5641d4ef8e0a1107550adfc4b2720d94f685e8b6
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
    sha256: 8913a21fa4b958303e64e278f81ed108db09c56de0b3837db00b6622f2649c70
    role: context
  - path: app/dashboard/priority.html
    sha256: 8921f9b1794e1287d616aac3ea34e80a69639670f71822e4ac98e9fdc7adb428
    role: context
  - path: app/dashboard/priority.json
    sha256: 404d36df8ba542ef91aa0b825cf781be3fb90c09cc758192d75e68878926553e
    role: context
  - path: app/discussions/data.js
    sha256: 2893f4e9a4487527e8b6fbd69533cbb70438cf6e900407fce5b75b497d85643d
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
    sha256: a632acdaf5470edd379266b0b515f6f65a56268cf909e53dc47d7b30ad30510d
    role: context
  - path: dashboard/index.html
    sha256: 937443e9a02d2c126e9a0e3ffd2615384f1824b69a4e51ed7b8aa52a1f145d2a
    role: context
  - path: data/traits/genomics/ds_27_system.yaml
    sha256: 8b964bc06d97c072c838aeaa0703e0c303bf6debcf958de0a4804a0c0ecc7f26
    role: context
  - path: data/traits/genomics/lamassu_smek_system.yaml
    sha256: 24597174b272fc03dd870fd04b48e9b5f258b1c7a7b0fa651cedd2af4c931b12
    role: target
  - path: data/traits/genomics/lamassu_system.yaml
    sha256: ceb6fc4ef2dc65655e801efc7395e61bf43a8600308c556249d2e5f3f3d5b6ed
    role: context
  - path: data/traits/genomics/lamassu_type_ii_system.yaml
    sha256: 61d58e20dcdf651a9cdb9dcc4e743ffb06b108ebea3d02e508b92b8e06b64a33
    role: context
  - path: data/traits/genomics/long_lamassu_system.yaml
    sha256: 14632da7817cca36c528036276d0da2492f7476e5da1a7d8c669ecf1da30666f
    role: context
  - path: data/traits/genomics/phage_defense_system.yaml
    sha256: 37e9acdb5482cc2ed8a9bda28cbc3d6f072008016dbc09f9cdecbd062f1856a6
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
  - path: history/records/ds_27_system/2026-09-29T041310Z-codex-916618.yaml
    sha256: 9838ec309f90344b77954a4d1529b9e283aa3a6cc069f30ac79daea481054c32
    role: context
  - path: history/records/lamassu_smek_system/2026-10-03T111700Z-codex-09d3d1.yaml
    sha256: 290e0006ce86836ff90d78c876bf6cd166a7c81f3167343f7c3f7ed8af202d6a
    role: context
  - path: history/records/lamassu_smek_system/2026-10-03T152002Z-codex-c13b2d.yaml
    sha256: ce7eedd977346da638b30dd94418f8c248b3647895ebd82984bf485db486e58c
    role: context
  - path: history/records/lamassu_smek_system/2026-12-26T165356Z-codex-a110a9.yaml
    sha256: 574faa8145036fd5ec6abd981b624399d374125f730ba6aacf904697c407974e
    role: context
  - path: history/records/lamassu_system/2026-09-15T231441Z-codex-61a02a.yaml
    sha256: 5b51865abbc6fd2934bb89c265fcba941aecce11385698d46982084217bfc16d
    role: context
  - path: history/records/lamassu_system/2026-10-02T214543Z-codex-6a8286.yaml
    sha256: 35244a16a40c9a713633ccae8c96cbdd45833d86828cb21692b47b2534669b9d
    role: context
  - path: history/records/lamassu_system/2026-10-02T221628Z-codex-fbdcd7.yaml
    sha256: 3c37972b48191a76bf89382ba82005c0ea0538182ade7bbff0c8b7c5e84cc13b
    role: context
  - path: history/records/lamassu_system/2026-10-02T231347Z-codex-d04761.yaml
    sha256: 5986582df854b045dace0618c06d549607c9549e7b31d85698646c4272531e22
    role: context
  - path: history/records/lamassu_system/2026-10-03T031001Z-codex-3fedb1.yaml
    sha256: ca029c67f34016f7c6205a7d8ee973f058f685b37a38064f98613e48fdc5ceb1
    role: context
  - path: history/records/lamassu_system/2026-10-03T034936Z-codex-4f5745.yaml
    sha256: e6281285c883b993ff7c06983ab3711c6788980094731df7899ca762bc36229a
    role: context
  - path: history/records/lamassu_system/2026-10-03T042809Z-codex-3527f3.yaml
    sha256: 414b4455c92946e2463ee7e5fc4343e915be36948672495ce3726f0190660127
    role: context
  - path: history/records/lamassu_system/2026-10-03T050641Z-codex-b95746.yaml
    sha256: 038ac6467bf2c12a10582c2f54f35f1e260d826e58091d7275d3411c0ac46abe
    role: context
  - path: history/records/lamassu_system/2026-10-03T054900Z-codex-a2247f.yaml
    sha256: 8c385571fa4e392b1769cb72e9109ac8606764551bce095cf6737e14f4b6f057
    role: context
  - path: history/records/lamassu_system/2026-10-03T063704Z-codex-b9e021.yaml
    sha256: a487185c585d36521a3888babcd2dc8a9a285835ec1ea889e98b3045d6167ce7
    role: context
  - path: history/records/lamassu_system/2026-10-03T093023Z-codex-302d2c.yaml
    sha256: d23171d8d44a15fb5f311eb4f4a57104f1e116d82a356a84c056007fc74c94c5
    role: context
  - path: history/records/lamassu_system/2026-10-03T103559Z-codex-2b924c.yaml
    sha256: 061f64776155fc6dc821041aded6df54b005c988882b134be0d4776263a5bf4e
    role: context
  - path: history/records/lamassu_system/2026-10-03T111703Z-codex-d9dcee.yaml
    sha256: 6b072cebc72ab8b77eb70e37a0e147de13bad471d66cd8f6a616ff8506f3db0d
    role: context
  - path: history/records/lamassu_system/2026-10-03T124004Z-codex-54df45.yaml
    sha256: c6b485665798ae0a578e06cce4839db6f8fbe510595c79a15f99d57237e37ccd
    role: context
  - path: history/records/lamassu_system/2026-10-03T143335Z-codex-cb839b.yaml
    sha256: c5b7801db28248655f8707d13c60b8c81b8037588af5f3bc3202529bf6d0d166
    role: context
  - path: history/records/lamassu_system/2026-10-03T151954Z-codex-cb4733.yaml
    sha256: 768446068bc45483d7e241fc52032ea7a58cbc3e8b0ddfc7a0acedc3ca8340f1
    role: context
  - path: history/records/lamassu_system/2026-10-03T160125Z-codex-1a5a1c.yaml
    sha256: 972777b43726c334553764ac71091af0958d5e2ddcba4ab1e0cce25b549d2493
    role: context
  - path: history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml
    sha256: 7ee03daf4aab950f6a07a4f2e1654dfb50c052b977c9e0d1efde23e9f7852cdf
    role: context
  - path: history/records/lamassu_type_ii_system/2026-10-03T160135Z-codex-112202.yaml
    sha256: ed88517df510ebe380c981d8774283b166fa45dc3df24943a2775a197c1966f0
    role: context
  - path: history/records/lamassu_type_ii_system/2026-12-26T164307Z-codex-2e3d59.yaml
    sha256: 7fc17bbe4e29d6ad4650e5383dca3f7cb3e6bcdf8f377beb19bdd2db25080f18
    role: context
  - path: history/records/phage_defense_system/2026-09-15T074927Z-codex-477d57.yaml
    sha256: 01f2f4f9b9c1dde2132d5688e80667a2fb0f42e17211cb93e5535a44dcde5bba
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
    sha256: 627ae59ec99bfbcdea900636a354790001276a630d9c389245fdae242c6e62d6
    role: context
  - path: pages/category/ecology.html
    sha256: db640ac9fca36f0533963c7484b9187dcfea7d4733efcb71cd72522ee0a38118
    role: context
  - path: pages/category/environment.html
    sha256: cad0ac3f4f4584987e32168c06611845485dfca2eb093560baeb16d96d235260
    role: context
  - path: pages/category/genomics.html
    sha256: 3f525f791651b020ab45a3c48b4db2a50f1516a2c07b3138f82d6ab6840164eb
    role: context
  - path: pages/category/metabolism.html
    sha256: c6c3fcac1d3cf57b17ef78241b3308d46691611cb0669c54aa9a2c04998b9b73
    role: context
  - path: pages/category/morphology.html
    sha256: 8b235d5aba7ecfe40ffa671544c86ecc38ef271249845436997e2265ecd62c3a
    role: context
  - path: pages/category/observation.html
    sha256: efa0962811ffd79b797be6704291ae6460d22aa4d9734c4a36a2e48b7a935dff
    role: context
  - path: pages/category/other.html
    sha256: f9616a636ed660fb0944ddf966f010a2f8d3adddcecd0892753c644d0c1515e2
    role: context
  - path: pages/category/physiology.html
    sha256: 9ce6d054ac68386334e659bd986bb3ca40b02a4be7b2b2f473b5f571960886ec
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 8ad15f4d7f3bc3941c19feaf5ca15c86fd6a315dedb77210ebb38ff8a1e08295
    role: context
  - path: pages/category/upper.html
    sha256: 074a45952fe237ce1fe180cc948eac31c0ce986ada663743e6ff3cda27224de8
    role: context
  - path: pages/data/traits.json
    sha256: 15dcb02dff215964f54e03e35aa1a44a6ae9800cda8bff01e5d0d229b480c571
    role: context
  - path: pages/graph.html
    sha256: c0dfe4adf52ea9444239327a7d182a5980d0a8e181898aa74c113dc24ddfeb68
    role: context
  - path: pages/index.html
    sha256: 320e07b9a2dd7dc65148a35ce0c9828b91020bf3a022a39ba155e2bf5099ad85
    role: context
  - path: pages/map.html
    sha256: aa97cc6e55dcbef9a1f02080c7a73c11395f5d02c6ade35c80e039a39455a307
    role: context
  - path: pages/sequence-map.html
    sha256: 08b20e7a16b67b1637ff109f3db34c9f281642e8b0f7fc121c4bba0a8615478d
    role: context
  - path: pages/traits/genomics/lamassu_smek_system.html
    sha256: bf5756d6648a22851789d1ccabb76fd4ab47e693eda12cce0a5c2f90b2ef75c6
    role: context
  - path: pages/umap.html
    sha256: 06d30d41cd95debd52df8c949aa538dd13fbe3399f06fe8e12c1b57c7d4a23f3
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f04c2064d9b433ae34872439ddcb1f9b7c9b3215062c2d95276d9a219e14520b
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a6572b688e15a13d98bf4c810318aeef4a4903759d295f243b3bd606ce28eba8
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
  - path: research/lamassu_smek_system-classification-research-2026-12-26.md
    sha256: b4ba5e331333dac706f0c7f2fc9804ef6e5ab68f8697384ee48fd425e2f68c07
    role: context
  - path: research/lamassu_smek_system-classification-sources-2026-12-26.json
    sha256: 0a714681d253ad8f9061a21da1da02b6fc5264740870f08ff45c1289953af65e
    role: context
  - path: research/lamassu_type_ii_system-classification-sources-2026-12-26.json
    sha256: 2105142dd5dfbb20a4f3718004f00d80e0ed75c4cd240e675a055a8094e4230e
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_ds_27_system_trait.py
    sha256: f3cc1280435ed4aada4bb2f86aa0b9178970c0184f69eb1a666cc96a79b9f9c1
    role: context
  - path: scripts/add_lamassu_smek_system_trait.py
    sha256: 2f8537e705653b47a7d966fec14b57defa3f8fcaaebac67ac38859f647a28ed3
    role: context
  - path: scripts/add_lamassu_system_trait.py
    sha256: bfc3388442fb8fddede797711ceea6e06f51c421d15ec7fcd2b9d3c71affee4d
    role: context
  - path: scripts/add_lamassu_type_ii_system_trait.py
    sha256: 03e7df2675a900b91948fd7bbdead782b750ccc463b8d523021c0c9e7013b607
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
  - path: tests/test_add_lamassu_type_i_system_trait.py
    sha256: 5a486a7ae2f5a87620c96b1bf01716417959af8edcb71614809f8b54fc1fbd12
    role: context
  - path: tests/test_add_lamassu_type_ii_system_trait.py
    sha256: 4fa3c3fb61e3dbe764d5576782a7c4624e3a44c8281f01cf4bd57b3e6469cc86
    role: context
  - path: tests/test_add_long_lamassu_system_trait.py
    sha256: 14dcf3aca990909900b6d2ad794f49f93235b688274af6e60bb5a895592f807a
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
  path: data/traits/genomics/lamassu_smek_system.yaml
  target_id: traitmech:000569
  label: Lamassu-SMEK system
  ownership_note: Disambiguate two uses of SMEK through existing class links. Check
    which placements follow from the definitions and which claims about length and
    activity remain unresolved.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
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
  - traitmech:000569
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000569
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
  - traitmech:000569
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
  - traitmech:000569
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 955 records with
    graphs.
  target_ids:
  - traitmech:000569
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 431 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes
    and six relevant record writers.
  target_ids:
  - traitmech:000569
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_add_short_lamassu_system_trait.py tests/test_add_lamassu_type_i_system_trait.py
    tests/test_add_lamassu_type_ii_system_trait.py tests/test_add_long_lamassu_system_trait.py
    tests/test_add_lamassu_hnh_system_trait.py tests/test_add_lamassu_smek_system_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000569
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000569
  command: just validate-strict data/traits/genomics/lamassu_smek_system.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing example was preserved.
  target_ids:
  - traitmech:000569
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
  - traitmech:000569
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The dry run, validated file round trip and checks for connectivity, grounding,
    example structure, excerpts and discussion anchors passed. Six distinct recorded
    excerpts support the four links.
  target_ids:
  - traitmech:000569
  command: .venv/bin/python .temp/causal-20261210/smek-name-m5-v1694/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Compared the six passages at introduction, confirmed the distinct synonym
    scopes and traced the change of direct parent. The articles and source tables
    were unavailable for direct comparison.
  target_ids:
  - traitmech:000569
  command: .venv/bin/python .temp/causal-20261210/smek-name-m5-v1694/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page preserves the four relationships, their evidence and
    all five grounded classes. The open discussion links to Lamassu-SMEK.
  target_ids:
  - traitmech:000569
  command: .venv/bin/python .temp/causal-20261210/smek-name-m5-v1694/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000569
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 134 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000569
  command: .venv/bin/python .temp/causal-20261210/smek-name-m5-v1694/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: smek
  kind: record_content
  reference: data/traits/genomics/lamassu_smek_system.yaml
  locator: Definition, synonyms, evidence items 1, 6 and 8, and the open discussion
  accessed_at: '2026-12-26T16:59:28Z'
  support: supports
  summary: SMEK qualifies a component in the name of a whole Lamassu system. Two compound
    labels remain related synonyms. The retained annotation exception leaves the length
    family open.
  snapshot_sha256: 24597174b272fc03dd870fd04b48e9b5f258b1c7a7b0fa651cedd2af4c931b12
- evidence_id: ds
  kind: record_content
  reference: data/traits/genomics/ds_27_system.yaml
  locator: Definition, related synonym and Table S8 mapping
  accessed_at: '2026-12-26T16:59:28Z'
  support: supports
  summary: The same string was used for a transcriptional unit. Its display name is
    DS-27. The bare name has related synonym scope in this record.
  snapshot_sha256: 8b964bc06d97c072c838aeaa0703e0c303bf6debcf958de0a4804a0c0ecc7f26
- evidence_id: component
  kind: record_content
  reference: data/traits/genomics/lamassu_type_ii_system.yaml
  locator: First passage and definition
  accessed_at: '2026-12-26T16:59:28Z'
  support: supports
  summary: The additional component defines the type II class. Applying that criterion
    to the existing Lamassu-SMEK definition supports the link.
  snapshot_sha256: 61d58e20dcdf651a9cdb9dcc4e743ffb06b108ebea3d02e508b92b8e06b64a33
- evidence_id: family
  kind: record_content
  reference: data/traits/genomics/lamassu_system.yaml
  locator: Second passage and parent class
  accessed_at: '2026-12-26T16:59:28Z'
  support: supports
  summary: The authors describe the wider Lamassu family as antiviral. Its parent
    is the phage defense system class.
  snapshot_sha256: ceb6fc4ef2dc65655e801efc7395e61bf43a8600308c556249d2e5f3f3d5b6ed
- evidence_id: common
  kind: record_content
  reference: data/traits/genomics/phage_defense_system.yaml
  locator: Identifier and class label
  accessed_at: '2026-12-26T16:59:28Z'
  support: supports
  summary: This class is the direct parent of Lamassu and DS-27 in the corpus.
  snapshot_sha256: 37e9acdb5482cc2ed8a9bda28cbc3d6f072008016dbc09f9cdecbd062f1856a6
- evidence_id: first
  kind: record_content
  reference: history/records/lamassu_smek_system/2026-10-03T111700Z-codex-09d3d1.yaml
  locator: Original review of the Lamassu-SMEK label
  accessed_at: '2026-12-26T16:59:28Z'
  support: supports
  summary: The earlier review describes matching the spreadsheet cells. It counts
    distinct calls and identifies the exceptional annotation.
  snapshot_sha256: 290e0006ce86836ff90d78c876bf6cd166a7c81f3167343f7c3f7ed8af202d6a
- evidence_id: change
  kind: record_content
  reference: history/records/lamassu_smek_system/2026-10-03T152002Z-codex-c13b2d.yaml
  locator: Refinement of the parent
  accessed_at: '2026-12-26T16:59:28Z'
  support: supports
  summary: Type II became the direct parent on the basis of the existing definition.
    The change left the length family unresolved.
  snapshot_sha256: ce7eedd977346da638b30dd94418f8c248b3647895ebd82984bf485db486e58c
- evidence_id: type-origin
  kind: record_content
  reference: history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml
  locator: Introduction of type II
  accessed_at: '2026-12-26T16:59:28Z'
  support: supports
  summary: The earlier review records a direct check of the published component criterion.
  snapshot_sha256: 7ee03daf4aab950f6a07a4f2e1654dfb50c052b977c9e0d1efde23e9f7852cdf
- evidence_id: family-origin
  kind: record_content
  reference: history/records/lamassu_system/2026-09-15T231441Z-codex-61a02a.yaml
  locator: Introduction of Lamassu
  accessed_at: '2026-12-26T16:59:28Z'
  support: supports
  summary: The earlier entry identifies the family and its literature sources.
  snapshot_sha256: 5b51865abbc6fd2934bb89c265fcba941aecce11385698d46982084217bfc16d
- evidence_id: other-origin
  kind: record_content
  reference: history/records/ds_27_system/2026-09-29T041310Z-codex-916618.yaml
  locator: Introduction of DS-27
  accessed_at: '2026-12-26T16:59:28Z'
  support: supports
  summary: The history identifies Table S8 as the source for the mapping from the
    working name to the display name.
  snapshot_sha256: 9838ec309f90344b77954a4d1529b9e283aa3a6cc069f30ac79daea481054c32
- evidence_id: availability
  kind: search
  reference: Local search for the three publications and their associated tables
  locator: Archived source texts, literature catalog and cached objects including
    spreadsheet content
  accessed_at: '2026-12-26T16:52:40Z'
  support: unknown
  summary: Text and metadata matches were unrelated to these records. The six passages
    could be traced to the original committed records. The papers and source tables
    were unavailable for fresh comparison.
  snapshot_sha256: 3cd49fdd4740e6bfb8f520fcd29733b91f736448b756189fe811f3ae7cb583cb
  search_scope: Searched 4,966 archived files including ignored paths and 1,486 other
    local objects, including 22 spreadsheets. Also checked a large PDF, 68 files with
    failed PDF extraction and the catalog metadata. Context ruled out an unrelated
    abbreviation, a genomic coordinate, a strain name and a partial identifier match.
    Missing objects, incomplete text layers, images and unsupported formats limit
    this result. No external retrieval.
assessments:
- assessment_id: identity
  area: identity
  topic: What does the bare word SMEK mean?
  outcome: supported
  summary: Its interpretation depends on the source. One record describes a whole
    system named for a domain. The other retains a working name for the unit displayed
    as DS-27. The shared text cannot support an exact synonym between the records.
  target_ids:
  - traitmech:000569
  evidence_ids:
  - smek
  - ds
  - first
  - other-origin
- assessment_id: links
  area: graph
  topic: How do the two class paths meet?
  outcome: supported
  summary: The Lamassu-SMEK path passes through type II and Lamassu. DS-27 has a direct
    link to the broad phage defense class. The four links reproduce existing parent
    assignments.
  target_ids:
  - traitmech:000569
  evidence_ids:
  - smek
  - component
  - family
  - family-origin
  - ds
  - common
- assessment_id: inference
  area: graph
  topic: What supports the more specific parent?
  outcome: supported
  summary: The original Lamassu-SMEK definition already included LmuC before the direct
    parent changed. The classification follows from the type II criterion. The article
    that names SMEK in the short family cannot establish this link on its own.
  target_ids:
  - traitmech:000569
  evidence_ids:
  - first
  - change
  - smek
  - component
  - type-origin
- assessment_id: length
  area: scope
  topic: Do the annotations establish a single length family?
  outcome: unknown
  summary: The article associates SMEK with the short family. The earlier source assessment
    flags multiple component rows for one exceptional annotation. The outlying call
    alone cannot validate a biological subtype or settle the scope of the whole class.
  target_ids:
  - traitmech:000569
  evidence_ids:
  - smek
  - first
  - change
  - availability
- assessment_id: sources
  area: evidence
  topic: How were the excerpts counted and checked?
  outcome: supported
  summary: Six passages match the same fields in the committed records at introduction.
    Dataset S1 and Table S8 each belong to a cited article. Counting by publication
    gives three studies. The original text and workbooks could not be rechecked locally.
  target_ids:
  - traitmech:000569
  evidence_ids:
  - first
  - family-origin
  - type-origin
  - other-origin
  - availability
- assessment_id: limits
  area: scope
  topic: Does the shared label establish common activity?
  outcome: unknown
  summary: The naming convention and class hierarchy establish no transfer of activity
    from DS-27 to Lamassu-SMEK. The existing example and discussion retain their original
    scope.
  target_ids:
  - traitmech:000569
  evidence_ids:
  - smek
  - ds
  - other-origin
findings: []
actions: []
links:
- research/lamassu_smek_system-classification-sources-2026-12-26.json
- research/lamassu_smek_system-classification-research-2026-12-26.md
- history/records/lamassu_smek_system/2026-12-26T165356Z-codex-a110a9.yaml
- history/records/lamassu_smek_system/2026-10-03T111700Z-codex-09d3d1.yaml
- history/records/lamassu_smek_system/2026-10-03T152002Z-codex-c13b2d.yaml
- history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml
- history/records/lamassu_system/2026-09-15T231441Z-codex-61a02a.yaml
- history/records/ds_27_system/2026-09-29T041310Z-codex-916618.yaml
limitations:
- Six excerpts match their original committed sources. The three papers and their
  source tables were unavailable for a fresh comparison.
- The earlier counts are retained as a report about annotations. The length exception
  remains unresolved. The graph leaves activity open.
- No renewed taxonomic check or reassessment of the existing example was performed.
  The graph keeps the two meanings of SMEK separate without excluding their coexistence
  in an organism.
tags:
- microbiology
- classification
- genomics
```
