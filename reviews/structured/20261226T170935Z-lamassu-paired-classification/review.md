# Where does the paired Hydrolase-Protease class belong within Lamassu?

- Review: 20261226T170935Z-lamassu-paired-classification
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T17:01:09Z
- Finished UTC: 2026-12-26T17:09:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The paired record falls under type II. The two shorter names have direct links to Lamassu. Three catalogue rows distinguish the names. The existing definition supports the more specific placement of the pair. Questions about the model and biological activity remain open.

## Scope And Provenance

Check the classification of the paired record and distinguish it from the two shorter catalogue entries.

Selection: The paired class lacked a graph. Its existing discussion identifies a conflict between source representations and a potential ambiguity in the names.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 43bb5f39b52e4d7f4dda461d9a8517aff6f3d5ed.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000567 | data/traits/genomics/lamassu_hydrolase_protease_system.yaml | maintained | Lamassu Hydrolase-Protease system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000567 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000567 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000567 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000567 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000567 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000567 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000567 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000567 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000567 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000567 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000567 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000567 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000567 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000567 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000567 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000567 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000567 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000567 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000567 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000567 | The dashboard reflects the new curation timestamp and 956 records with graphs. |
| focused tests | passed | True | traitmech:000567 | All 431 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes and six relevant record writers. |
| history recheck | passed | True | traitmech:000567 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000567 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000567 | The structural canonical example audit passed with live resolution disabled. The existing example was preserved. |
| discussion and provenance tests | passed | True | traitmech:000567 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000567 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. Five distinct recorded excerpts support the four links. |
| source check | passed | True | traitmech:000567 | Checked five excerpts against the original records, compared two short names with the full row prefixes and traced the change of direct parent. The articles and original table were unavailable for direct comparison. |
| product comparison | passed | True | traitmech:000567 | The rendered page preserves the four relationships, their evidence and all five grounded classes. The open discussion links to the paired class. |
| qc | passed | True | traitmech:000567 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000567 | The 135 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### How many catalogue entries do these labels refer to?

identity: supported. Targets: traitmech:000567.

The summary table distinguishes a paired entry from two entries with shorter names. The paired record preserves the two related labels and the existing definition. Shared name fragments alone cannot establish equivalence.

### Which parent links does the corpus support?

graph: supported. Targets: traitmech:000567.

The paired record has one direct parent, type II. Type II, Hydrolase and Protease each point to Lamassu. The graph expresses these four direct links and leaves overlap between organism-level traits open.

### Does the type II placement depend on the summary table?

graph: supported. Targets: traitmech:000567.

The paired definition already included the component when curators refined the parent. The published criterion applies to that definition. The paired row alone cannot settle this classification.

### How many sources underlie the five excerpts?

evidence: supported. Targets: traitmech:000567.

Two article passages and three distinct rows from a single catalogue appear in the graph. The two shorter row excerpts match the starts of the longer quotations in their respective records. The original sources were unavailable in the local search.

### Does the graph reconcile the model and summary?

scope: unknown. Targets: traitmech:000567.

The older label remains useful as a record of naming. The discrepancy with the accompanying model is still open and the graph adopts no new definition from the summary.

### What can these names establish about biological function?

scope: unknown. Targets: traitmech:000567.

The four parent links describe the classification of the entries. They leave the biological activity of the paired system and the interpretation of the separate entries unresolved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| pair | data/traits/genomics/lamassu_hydrolase_protease_system.yaml; Definition, first and seventh evidence items, and the open discussion | supports | The authors describe a pair. The table records a combined name. The discrepancy with the model remains open. The definition supplies the criterion for the type II parent. |
| type | data/traits/genomics/lamassu_type_ii_system.yaml; Definition, first passage and parent link | supports | The authors describe a named type within Lamassu. Its defining component also appears in the definition of the paired class. |
| family | data/traits/genomics/lamassu_system.yaml; Identifier and label | supports | The wider Lamassu family is the direct parent of type II and of the two shorter catalogue entries. |
| hyd | data/traits/genomics/lamassu_hydrolase_system.yaml; Direct parent and second evidence item on the family link | supports | The preserved excerpt is the start of the longer catalogue row. The record has a direct link to the Lamassu family. |
| prot | data/traits/genomics/lamassu_protease_system.yaml; Direct parent and second evidence item on the family link | supports | The separate row names Lamassu-Protease. Its link goes directly to Lamassu. |
| first | history/records/lamassu_hydrolase_protease_system/2026-10-03T093020Z-codex-1612cf.yaml; Original review of the paired system | supports | The history reports earlier full-text checks and records the disagreement between the source representations. |
| change | history/records/lamassu_hydrolase_protease_system/2026-10-03T151957Z-codex-b26307.yaml; Change to the more specific parent | supports | The definition was preserved. The change followed the type II criterion and left the model discrepancy unresolved. |
| type-origin | history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml; Introduction of type II | supports | The history documents the earlier comparison of the quoted passage with the publication. |
| hyd-origin | history/records/lamassu_hydrolase_system/2026-10-03T031000Z-codex-70e822.yaml; Introduction of the Hydrolase entry | supports | The original history identifies a catalogue class and a nonmechanistic family link. |
| prot-origin | history/records/lamassu_protease_system/2026-10-03T054859Z-codex-54de3c.yaml; Introduction of the Protease entry | supports | A separate history records the source of the other name and its family placement. |
| availability | Local search for the Lamassu articles and catalogue; Archived sources and cached literature objects including text and spreadsheets | unknown | The papers and catalogue were unavailable for fresh comparison. All five excerpts match their original committed records. |

## Limits And Additional Notes

- Five excerpts match the original committed records. The two cited papers and the catalogue were unavailable for direct local comparison.
- The paired entry in the summary table differs from the accompanying model. The table supports the name and family. The curated definition supplies the basis for the type II link.
- No functional, taxonomic or protein reassessment was made. Similar names alone do not establish equivalence or exclusion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T170935Z-lamassu-paired-classification
kind: record
repository: CultureBotAI/TraitMech
title: Where does the paired Hydrolase-Protease class belong within Lamassu?
started_at: '2026-12-26T17:01:09Z'
finished_at: '2026-12-26T17:09:35Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked all four parent assignments, traced the
    five excerpts to their original records, compared the earlier definition with
    the later hierarchy and verified the rendered graph.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The paired record falls under type II. The two shorter names have direct
  links to Lamassu. Three catalogue rows distinguish the names. The existing definition
  supports the more specific placement of the pair. Questions about the model and
  biological activity remain open.
scope:
  description: Check the classification of the paired record and distinguish it from
    the two shorter catalogue entries.
  selection: The paired class lacked a graph. Its existing discussion identifies a
    conflict between source representations and a potential ambiguity in the names.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000567
  exclusions:
  - target: Original articles, catalogue and taxonomic checks
    reason: The local review used the retained excerpts and histories. The original
      sources were unavailable for a new comparison. The example was preserved without
      renewed taxonomic resolution.
  - target: Reconciliation of the model and biological claims
    reason: The classification follows the current definitions. The source conflict
      and functional questions remain open.
source:
  git_revision: 43bb5f39b52e4d7f4dda461d9a8517aff6f3d5ed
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
    sha256: 556a943c572a860ee41485d227ad8faa8d4d22421d06f4e6f51d3be934e21e76
    role: context
  - path: app/dashboard/priority.html
    sha256: 3a9e40381768127686c10b5ee30f4f6e22f754359552f7041921bffdea7e48f2
    role: context
  - path: app/dashboard/priority.json
    sha256: 9cbcef876eb706fc9fe9d4cde291cc90a088940e465f6f77ac4a6ce700911826
    role: context
  - path: app/discussions/data.js
    sha256: 4fbebea2c98d14143db76e206c8263610922f7c30c046b10fc7d4b63c4777fd9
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
    sha256: 43d3e63897e2275d52c8b6a14595cee43cb2c4c312ba0a28a26193215de6128b
    role: context
  - path: dashboard/index.html
    sha256: 70c48bdbf0e4eedb3a4c3472aafa5c6d4ffd86acfbfbe84762b7d6bf138eb03a
    role: context
  - path: data/traits/genomics/lamassu_hydrolase_protease_system.yaml
    sha256: b180569e90ff2f3d5ee32e7adbb120bf403e2df4290cc9cd80eca043ff292504
    role: target
  - path: data/traits/genomics/lamassu_hydrolase_system.yaml
    sha256: 6206c93e1beb63ef01db2bd1f94c0c4bcdaec896d17c122e6155163eee76ef35
    role: context
  - path: data/traits/genomics/lamassu_protease_system.yaml
    sha256: 3c9fd08cd8a3f87dcf984eb24fe9ec849ce8a54b5cd9a5934b883f29ea638a65
    role: context
  - path: data/traits/genomics/lamassu_system.yaml
    sha256: ceb6fc4ef2dc65655e801efc7395e61bf43a8600308c556249d2e5f3f3d5b6ed
    role: context
  - path: data/traits/genomics/lamassu_type_ii_system.yaml
    sha256: 61d58e20dcdf651a9cdb9dcc4e743ffb06b108ebea3d02e508b92b8e06b64a33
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
  - path: history/records/lamassu_hydrolase_protease_system/2026-10-03T093020Z-codex-1612cf.yaml
    sha256: ac903c9fbaeb39554bb59f95ba0a5d4a4250f69b46d547f323afb7d5c9823ad3
    role: context
  - path: history/records/lamassu_hydrolase_protease_system/2026-10-03T151957Z-codex-b26307.yaml
    sha256: 779dfe1a891bc2019424c221786a02128de1fff3f9a3fc578bbb0bade77441f6
    role: context
  - path: history/records/lamassu_hydrolase_protease_system/2026-12-26T170308Z-codex-317467.yaml
    sha256: a9ba08993c48745faef098cfe464d4ab9a51a4e54c0c0f2e3676a22c15e6fbc4
    role: context
  - path: history/records/lamassu_hydrolase_system/2026-10-03T031000Z-codex-70e822.yaml
    sha256: a17cd4abb2b47ffc67ced9115d5ebe5157527ce5396379d3dd165d0902e0bd4d
    role: context
  - path: history/records/lamassu_protease_system/2026-10-03T054859Z-codex-54de3c.yaml
    sha256: d8fc29a5c5b6e9ea92c4257b82354d753ff139c395b254a3842c31ac97161cff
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
    sha256: 012a8cd91f199767259de7055b7f6fb6cc8f86d3b443228902f1d80a27128d3e
    role: context
  - path: pages/category/ecology.html
    sha256: e8401b7d8e45086af3a5b10e4471645cdec46afc3bb907e36805523767f9aba0
    role: context
  - path: pages/category/environment.html
    sha256: 363e6d13b15c15d9c136faedd735a999632f2c27a3b2a5eaf91f710c28a7618f
    role: context
  - path: pages/category/genomics.html
    sha256: ae880047eba918645a19d493aced3e2d71088d5c3b27702d0c119198db91507a
    role: context
  - path: pages/category/metabolism.html
    sha256: 81c832d7a41d7bfd193c87e58f51b43edf2ba862d2832c5a06aa9f7f8d91713c
    role: context
  - path: pages/category/morphology.html
    sha256: a94734963e8a6fbc068e7477637ba19d709c9b2e7c83feb135fa7ed30665f432
    role: context
  - path: pages/category/observation.html
    sha256: effb2088ab2075d01b0e5197b07153e9b6a2c51a322877786bbeed6a98ea4803
    role: context
  - path: pages/category/other.html
    sha256: 9504cf458aad75d807da39ecd87f07cc70a7b2a1f319bbb99c330ba503917fd9
    role: context
  - path: pages/category/physiology.html
    sha256: fb5de2e78eb1c9f59903c83b7194bfea95191d3755cde7e57b3e13d810126f1d
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 218095245f2083d1345765753669f528bf2e5e3b1753697ba09ac35908afc9bd
    role: context
  - path: pages/category/upper.html
    sha256: 5b08b249c7dbb72778efa30b9c97e5b0207ad471ba7ff36a0742cfd8a77aa497
    role: context
  - path: pages/data/traits.json
    sha256: 47fe732bb082a96470b948ad4beb0e8a4d61c34321f28fa9e758db66b6fed177
    role: context
  - path: pages/graph.html
    sha256: 292114682bec9ff6501f0d04a6c78d5221313cec1ef286974b332dcf2187e27a
    role: context
  - path: pages/index.html
    sha256: 87d744edbe497850cc552759153abdd037c63b7f1fd39df22adc3ad183defc8e
    role: context
  - path: pages/map.html
    sha256: 632b169534dd3327f096d517e1abb397ac168dd6cd9f6c15f4b4304dca3599d7
    role: context
  - path: pages/sequence-map.html
    sha256: 2d174ac5c7db448a0433ef930ed5e3d0a0e5e7d7a627bfb14ac85bb47415c8a1
    role: context
  - path: pages/traits/genomics/lamassu_hydrolase_protease_system.html
    sha256: a48b50d7a9d11e8a4581b6d3911b9dcba3e913db0bae313ade0883a1f1897c49
    role: context
  - path: pages/umap.html
    sha256: 73bdcb4d45966d64e22a854c636090419aa477edd16daab736cf97bf2b42bbc5
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 4f9c396da6b8c8c862e608a27a72b09ba8c2acfcbf7ac1f6a0d94766a0a7571c
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: d72406b67fade6220f69c0174a2b0725a020f35753284bcd1bec6b859c138560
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
  - path: research/lamassu_hydrolase_protease_system-classification-research-2026-12-26.md
    sha256: 4aba5fbc3051d0c3c2a10119d38809e9d6c00baf8bd309c5dc035a93e7aa664d
    role: context
  - path: research/lamassu_hydrolase_protease_system-classification-sources-2026-12-26.json
    sha256: cd557d8e8c37cb9749b21dbcbd6fac409929f9cb48637806838e8062b8f058c7
    role: context
  - path: research/lamassu_type_ii_system-classification-sources-2026-12-26.json
    sha256: 2105142dd5dfbb20a4f3718004f00d80e0ed75c4cd240e675a055a8094e4230e
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_lamassu_hydrolase_protease_system_trait.py
    sha256: 96cb2a1c5232b01f2e4af0c6a4b9ab0c00510fbd8c454bf71e71fe25978b7bd0
    role: context
  - path: scripts/add_lamassu_hydrolase_system_trait.py
    sha256: 9575472223860da3b7c95ef271bb0fd3024097326dc30220f7f06befa34069c9
    role: context
  - path: scripts/add_lamassu_protease_system_trait.py
    sha256: 1dd8d1520f0516ab4d57fe7471f7c56398c124203c0aee93b73b83e478937f71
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
  path: data/traits/genomics/lamassu_hydrolase_protease_system.yaml
  target_id: traitmech:000567
  label: Lamassu Hydrolase-Protease system
  ownership_note: Check the existing classification of the paired Lamassu entry against
    the two similarly named catalogue entries. Distinguish evidence for each link
    from unanswered questions about biological activity.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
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
  - traitmech:000567
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000567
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
  - traitmech:000567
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
  - traitmech:000567
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 956 records with
    graphs.
  target_ids:
  - traitmech:000567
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
  - traitmech:000567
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
  - traitmech:000567
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000567
  command: just validate-strict data/traits/genomics/lamassu_hydrolase_protease_system.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing example was preserved.
  target_ids:
  - traitmech:000567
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
  - traitmech:000567
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The dry run, validated file round trip and checks for connectivity, grounding,
    example structure, excerpts and discussion anchors passed. Five distinct recorded
    excerpts support the four links.
  target_ids:
  - traitmech:000567
  command: .venv/bin/python .temp/causal-20261210/paired-lamassu-m5-v1695/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked five excerpts against the original records, compared two short
    names with the full row prefixes and traced the change of direct parent. The articles
    and original table were unavailable for direct comparison.
  target_ids:
  - traitmech:000567
  command: .venv/bin/python .temp/causal-20261210/paired-lamassu-m5-v1695/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page preserves the four relationships, their evidence and
    all five grounded classes. The open discussion links to the paired class.
  target_ids:
  - traitmech:000567
  command: .venv/bin/python .temp/causal-20261210/paired-lamassu-m5-v1695/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000567
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 135 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000567
  command: .venv/bin/python .temp/causal-20261210/paired-lamassu-m5-v1695/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: pair
  kind: record_content
  reference: data/traits/genomics/lamassu_hydrolase_protease_system.yaml
  locator: Definition, first and seventh evidence items, and the open discussion
  accessed_at: '2026-12-26T17:09:35Z'
  support: supports
  summary: The authors describe a pair. The table records a combined name. The discrepancy
    with the model remains open. The definition supplies the criterion for the type
    II parent.
  snapshot_sha256: b180569e90ff2f3d5ee32e7adbb120bf403e2df4290cc9cd80eca043ff292504
- evidence_id: type
  kind: record_content
  reference: data/traits/genomics/lamassu_type_ii_system.yaml
  locator: Definition, first passage and parent link
  accessed_at: '2026-12-26T17:09:35Z'
  support: supports
  summary: The authors describe a named type within Lamassu. Its defining component
    also appears in the definition of the paired class.
  snapshot_sha256: 61d58e20dcdf651a9cdb9dcc4e743ffb06b108ebea3d02e508b92b8e06b64a33
- evidence_id: family
  kind: record_content
  reference: data/traits/genomics/lamassu_system.yaml
  locator: Identifier and label
  accessed_at: '2026-12-26T17:09:35Z'
  support: supports
  summary: The wider Lamassu family is the direct parent of type II and of the two
    shorter catalogue entries.
  snapshot_sha256: ceb6fc4ef2dc65655e801efc7395e61bf43a8600308c556249d2e5f3f3d5b6ed
- evidence_id: hyd
  kind: record_content
  reference: data/traits/genomics/lamassu_hydrolase_system.yaml
  locator: Direct parent and second evidence item on the family link
  accessed_at: '2026-12-26T17:09:35Z'
  support: supports
  summary: The preserved excerpt is the start of the longer catalogue row. The record
    has a direct link to the Lamassu family.
  snapshot_sha256: 6206c93e1beb63ef01db2bd1f94c0c4bcdaec896d17c122e6155163eee76ef35
- evidence_id: prot
  kind: record_content
  reference: data/traits/genomics/lamassu_protease_system.yaml
  locator: Direct parent and second evidence item on the family link
  accessed_at: '2026-12-26T17:09:35Z'
  support: supports
  summary: The separate row names Lamassu-Protease. Its link goes directly to Lamassu.
  snapshot_sha256: 3c9fd08cd8a3f87dcf984eb24fe9ec849ce8a54b5cd9a5934b883f29ea638a65
- evidence_id: first
  kind: record_content
  reference: history/records/lamassu_hydrolase_protease_system/2026-10-03T093020Z-codex-1612cf.yaml
  locator: Original review of the paired system
  accessed_at: '2026-12-26T17:09:35Z'
  support: supports
  summary: The history reports earlier full-text checks and records the disagreement
    between the source representations.
  snapshot_sha256: ac903c9fbaeb39554bb59f95ba0a5d4a4250f69b46d547f323afb7d5c9823ad3
- evidence_id: change
  kind: record_content
  reference: history/records/lamassu_hydrolase_protease_system/2026-10-03T151957Z-codex-b26307.yaml
  locator: Change to the more specific parent
  accessed_at: '2026-12-26T17:09:35Z'
  support: supports
  summary: The definition was preserved. The change followed the type II criterion
    and left the model discrepancy unresolved.
  snapshot_sha256: 779dfe1a891bc2019424c221786a02128de1fff3f9a3fc578bbb0bade77441f6
- evidence_id: type-origin
  kind: record_content
  reference: history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml
  locator: Introduction of type II
  accessed_at: '2026-12-26T17:09:35Z'
  support: supports
  summary: The history documents the earlier comparison of the quoted passage with
    the publication.
  snapshot_sha256: 7ee03daf4aab950f6a07a4f2e1654dfb50c052b977c9e0d1efde23e9f7852cdf
- evidence_id: hyd-origin
  kind: record_content
  reference: history/records/lamassu_hydrolase_system/2026-10-03T031000Z-codex-70e822.yaml
  locator: Introduction of the Hydrolase entry
  accessed_at: '2026-12-26T17:09:35Z'
  support: supports
  summary: The original history identifies a catalogue class and a nonmechanistic
    family link.
  snapshot_sha256: a17cd4abb2b47ffc67ced9115d5ebe5157527ce5396379d3dd165d0902e0bd4d
- evidence_id: prot-origin
  kind: record_content
  reference: history/records/lamassu_protease_system/2026-10-03T054859Z-codex-54de3c.yaml
  locator: Introduction of the Protease entry
  accessed_at: '2026-12-26T17:09:35Z'
  support: supports
  summary: A separate history records the source of the other name and its family
    placement.
  snapshot_sha256: d8fc29a5c5b6e9ea92c4257b82354d753ff139c395b254a3842c31ac97161cff
- evidence_id: availability
  kind: search
  reference: Local search for the Lamassu articles and catalogue
  locator: Archived sources and cached literature objects including text and spreadsheets
  accessed_at: '2026-12-26T17:02:30Z'
  support: unknown
  summary: The papers and catalogue were unavailable for fresh comparison. All five
    excerpts match their original committed records.
  snapshot_sha256: 0ddcdd7d2d1f8f9a0761bc92dd5fd6d812a4a36ce7fbbcaa1084ca6096edd54b
  search_scope: Searched 4,966 archived files including ignored paths and 1,486 other
    library objects including 22 spreadsheets. Checked catalog metadata, one large
    PDF and 68 files that failed PDF extraction. Missing objects, unsupported formats
    and incomplete text layers limit coverage. No OCR or external retrieval.
assessments:
- assessment_id: identity
  area: identity
  topic: How many catalogue entries do these labels refer to?
  outcome: supported
  summary: The summary table distinguishes a paired entry from two entries with shorter
    names. The paired record preserves the two related labels and the existing definition.
    Shared name fragments alone cannot establish equivalence.
  target_ids:
  - traitmech:000567
  evidence_ids:
  - pair
  - hyd
  - prot
  - first
- assessment_id: parents
  area: graph
  topic: Which parent links does the corpus support?
  outcome: supported
  summary: The paired record has one direct parent, type II. Type II, Hydrolase and
    Protease each point to Lamassu. The graph expresses these four direct links and
    leaves overlap between organism-level traits open.
  target_ids:
  - traitmech:000567
  evidence_ids:
  - pair
  - type
  - family
  - hyd
  - prot
- assessment_id: basis
  area: graph
  topic: Does the type II placement depend on the summary table?
  outcome: supported
  summary: The paired definition already included the component when curators refined
    the parent. The published criterion applies to that definition. The paired row
    alone cannot settle this classification.
  target_ids:
  - traitmech:000567
  evidence_ids:
  - first
  - change
  - type
  - type-origin
  - pair
- assessment_id: sources
  area: evidence
  topic: How many sources underlie the five excerpts?
  outcome: supported
  summary: Two article passages and three distinct rows from a single catalogue appear
    in the graph. The two shorter row excerpts match the starts of the longer quotations
    in their respective records. The original sources were unavailable in the local
    search.
  target_ids:
  - traitmech:000567
  evidence_ids:
  - pair
  - type
  - hyd
  - prot
  - hyd-origin
  - prot-origin
  - availability
- assessment_id: conflict
  area: scope
  topic: Does the graph reconcile the model and summary?
  outcome: unknown
  summary: The older label remains useful as a record of naming. The discrepancy with
    the accompanying model is still open and the graph adopts no new definition from
    the summary.
  target_ids:
  - traitmech:000567
  evidence_ids:
  - first
  - change
  - pair
  - availability
- assessment_id: activity
  area: scope
  topic: What can these names establish about biological function?
  outcome: unknown
  summary: The four parent links describe the classification of the entries. They
    leave the biological activity of the paired system and the interpretation of the
    separate entries unresolved.
  target_ids:
  - traitmech:000567
  evidence_ids:
  - pair
  - hyd
  - prot
findings: []
actions: []
links:
- research/lamassu_hydrolase_protease_system-classification-sources-2026-12-26.json
- research/lamassu_hydrolase_protease_system-classification-research-2026-12-26.md
- history/records/lamassu_hydrolase_protease_system/2026-12-26T170308Z-codex-317467.yaml
- history/records/lamassu_hydrolase_protease_system/2026-10-03T093020Z-codex-1612cf.yaml
- history/records/lamassu_hydrolase_protease_system/2026-10-03T151957Z-codex-b26307.yaml
- history/records/lamassu_type_ii_system/2026-10-03T151952Z-codex-1f27cd.yaml
- history/records/lamassu_hydrolase_system/2026-10-03T031000Z-codex-70e822.yaml
- history/records/lamassu_protease_system/2026-10-03T054859Z-codex-54de3c.yaml
limitations:
- Five excerpts match the original committed records. The two cited papers and the
  catalogue were unavailable for direct local comparison.
- The paired entry in the summary table differs from the accompanying model. The table
  supports the name and family. The curated definition supplies the basis for the
  type II link.
- No functional, taxonomic or protein reassessment was made. Similar names alone do
  not establish equivalence or exclusion.
tags:
- microbiology
- classification
- genomics
```
