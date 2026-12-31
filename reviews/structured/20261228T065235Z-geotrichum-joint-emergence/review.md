# Where both germ tubes start in pairs of Geotrichum spores

- Review: 20261228T065235Z-geotrichum-joint-emergence
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T06:43:34Z
- Finished UTC: 2026-12-28T06:52:35Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

In the third radial row, only eight pairs have both starts nearer the opening, assuming complete pairs. Grouping the single-spore scores gives at least 35. The difference cannot identify oxygen or isolate an effect of contact.

## Scope And Provenance

Check the joint counts implied by Robinson’s observations of radial and tangential pairs and compare them with all groupings of the single-spore scores.

Selection: The earlier comparison left the number of tangential pairs with both starts facing the opening unspecified. Tables 1 and 2 permit bounds on this quantity and a comparison with the singles.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 616c7cf4ce48c8b876f79fc853825fd08b2edd45.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000601 | data/traits/physiology/aerotropism.yaml | maintained | aerotropism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000601 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000601 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000601 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000601 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000601 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000601 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000601 | The question about the oxygen cue includes three new passages and remains open. |
| validate history | passed | True | traitmech:000601 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000601 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000601 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000601 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000601 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000601 | All 425 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000601 | All 2,060 history links passed. |
| strict recheck | passed | True | traitmech:000601 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000601 | All 998 examples passed structural checks. The separate taxonomy check resolved their identifiers. |
| candidate | passed | True | traitmech:000601 | The guarded writer accepted the valid record. The validator rejected a missing reference, an invalid evidence rating, an extra field and a missing discussion prompt. |
| source check | passed | True | traitmech:000601 | All 17 excerpts matched the preserved sources after normalization. The three new passages were also checked on the page images. A second calculation reproduced the ranges from 23,426 possible combinations of the two member counts and their overlap. |
| rendered | passed | True | traitmech:000601 | Only aerotropism changed in the corpus export. The displayed discussion links all three new references and gives the conditional bounds. |
| taxonomy | passed | True | traitmech:000601 | All 998 examples resolved. The 88 label differences elsewhere were unchanged. NCBITaxon:1173061 identifies the species but leaves the stock unknown. |
| qc | passed | True | traitmech:000601 | Offline QC passed with two ENIGMA license warnings. |
| committed inputs | passed | True | traitmech:000601 | All 140 inputs matched the local source commit. |
| Two previously failing priority assertions | failed | False | traitmech:000601 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | traitmech:000601 | The priority rows and both rendered views were unchanged. This record still needs a causal graph. |

## Scientific And Domain Assessments

### What observation needs explaining?

identity: supported. Targets: traitmech:000601.

The growth site chosen by a spore and the later direction of its tube can differ. A directional response to oxygen also requires evidence identifying the cue. The record retains the distinction between tropism and germination alone.

### How many radial pairs count twice?

quantity: supported. Targets: traitmech:000601.

Assume the A and B columns describe the same 50 complete pairs. Since every A used the nearer end, any B scoring at the adjacent corners gives a pair with two nearer starts. The resulting counts in printed order are 37, 30, 8, 0 and 1.

### What can the single-spore totals reproduce?

quantity: supported. Targets: traitmech:000601.

In the third radial row, at most 15 hypothetical pairs can contain any of the 15 scores at the farther end. At least 35 have both starts at the nearer end. The upper limit is 42. The observed count of eight falls below both limits. The minimum differences in the first two rows are 12 and 17.

### Why do the tangential columns give ranges?

evidence: supported. Targets: traitmech:000601.

The table pools the tangential partners. The third row permits 25 to 37 complete pairs with two nearer starts. Grouping the single tangential scores permits 28 to 39. Neither row identifies an actual pairing of the individual scores.

### Are the same sites available in both arrangements?

consistency: supported. Targets: traitmech:000601.

A free end can face away from a partner and have a corner toward the opening in a tangential pair. The farther radial member must use the corners beside its partner to score on the nearer side. Those categories differ from the two ends of an isolated radial spore.

### Do the counts establish an effect of contact?

scope: supported. Targets: traitmech:000601.

The comparison holds for all possible groupings of the scores under the stated assumptions. Contact, sample membership and available sites vary together. No estimate of a treatment effect, partner coordination or significance follows.

### Does this distinguish oxygen from other cues?

graph: unknown. Targets: traitmech:000601.

The counts identify positions relative to an opening. They do not identify a measured oxygen gradient, a causal change in growth across a tip or a molecular driver. The comparison leaves the mechanism open.

### What was checked against the article?

provenance: supported. Targets: traitmech:000601.

The diagrams, column headings, counts and three new excerpts were checked on scans of pages 1351 through 1353. The arithmetic check enumerated all possible combinations of the two member totals and their overlap. Reanalysis of the same study adds no independent experiment.

## Findings

### cue: The directional cue remains unresolved

minor / open / confirmed; issue key: aerotropism-directional-cue.

The site counts do not show that oxygen directed emergence or establish what caused the later bending.

## Recommended Actions And Acceptance Checks

### review-cue-evidence

Review any further local observations that distinguish oxygen from other directional cues and connect a physical or molecular driver to polarized growth.

- Verify the organism and the primary source for the proposed example.
- Distinguish the site of emergence from the later growth of an existing tip.
- Require evidence that identifies the cue and connects it to the actual directional response.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/aerotropism.yaml; Definition, Robinson evidence and both open questions | supports | The trait concerns the direction of growth in an oxygen gradient. The reported observations separate the site of first emergence from later bending. |
| previous | reviews/structured/20261227T210003Z-geotrichum-spore-pairs/review.yaml; Near and far members of radial pairs | supports | The previous review separated the predictions of neighboring-spore avoidance and a cue associated with the opening. It left joint counts for the tangential pairs unknown. |
| analysis | research/aerotropism-joint-research-2026-12-28.md; Single-spore benchmark and paired counts | supports | In the first three radial rows, fewer pairs use both nearer sites than any grouping of the separate single-spore scores would allow. The tangential intervals overlap for all five rows. |
| manifest | research/aerotropism-joint-sources-2026-12-28.json; Transcription of Tables 1 and 2, assumptions and possible joint counts | supports | Each range covers all ways of grouping the recorded scores into 50 complete pairs. The table distinguishes hypothetical groupings from the observations on adjacent spores. |
| display | pages/traits/physiology/aerotropism.html; What the third row means | supports | The rendered example compares a minimum of 35 regrouped pairs with eight observed radial pairs having both starts nearer the opening. The text states the complete-pair condition. |
| diagram | DOI:10.1111/j.1469-8137.1973.tb02113.x; Page 1351, Figure 2 caption | supports | The arrows indicate possible origins and usual directions. The caption does not give frequencies of turning or identify partners in the count tables. |
| selection | DOI:10.1111/j.1469-8137.1973.tb02113.x; Pages 1351–1352, end of Methods | supports | The observers selected radial and tangential spores in a region around the opening. These counts do not cover all spores in the layer. |
| single | DOI:10.1111/j.1469-8137.1973.tb02113.x; Page 1352, Table 1, two diagrams and five rows | supports | The third row gives 85 nearer ends among single radial spores and 78 nearer corners among single tangential spores. Each orientation accounts for 100 scores. |
| paired | DOI:10.1111/j.1469-8137.1973.tb02113.x; Page 1353, Table 2, diagrams and five rows | supports | All 50 nearer radial partners used the nearer end in every row. In the third row eight farther members used the nearer corners. The two tangential partners contribute to one pooled count of 75 nearer starts. |
| turning | DOI:10.1111/j.1469-8137.1973.tb02113.x; Pages 1352–1353, sentence across the page break | supports | The text describes tubes turning as they elongate. The tables give no denominator for that later response. |
| related | data/traits/physiology/negative_autotropism.yaml; Definition of negative autotropism | context_only | Growth away from another spore can coincide with a start nearer the opening. Which positions meet both descriptions depends on orientation. |

## Limits And Additional Notes

- Complete pairs and one score per spore are assumptions. The table gives no individual partner identifiers.
- Regrouping scores compares different samples and scoring categories. It supplies no experimental manipulation of contact, no estimate of coordination and no independent replicate count.
- The result concerns emergence. It cannot quantify later turning, identify oxygen as the cue or establish the mechanism proposed in the article.
- The new page review covers the Robinson article on pages 1351 through 1353 only. Other passages were checked against preserved text.
- Two optional priority assertions fail on both revisions. The product check skipped 122 entries without adapters.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T065235Z-geotrichum-joint-emergence
kind: record
repository: CultureBotAI/TraitMech
title: Where both germ tubes start in pairs of Geotrichum spores
started_at: '2026-12-28T06:43:34Z'
finished_at: '2026-12-28T06:52:35Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator reread the scanned table headings and diagrams,
    compared a direct count transcription with the archived data and verified the
    bounds by a second calculation.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: In the third radial row, only eight pairs have both starts nearer the opening,
  assuming complete pairs. Grouping the single-spore scores gives at least 35. The
  difference cannot identify oxygen or isolate an effect of contact.
scope:
  description: Check the joint counts implied by Robinson’s observations of radial
    and tangential pairs and compare them with all groupings of the single-spore scores.
  selection: The earlier comparison left the number of tangential pairs with both
    starts facing the opening unspecified. Tables 1 and 2 permit bounds on this quantity
    and a comparison with the singles.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000601
  exclusions:
  - target: Protein attribution and assignment of a direct oxygen mechanism
    reason: The article does not identify the physical or molecular cause of the directional
      response.
source:
  git_revision: 616c7cf4ce48c8b876f79fc853825fd08b2edd45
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
    sha256: 4b8e7143d8825b32768cd6477b3fc93ee8023385802408a449e02f7917428a5a
    role: context
  - path: app/dashboard/priority.json
    sha256: 00298dca674b96f9e0ebb1521103905b97ca598200df7b79cb6700b578348f1a
    role: context
  - path: app/discussions/data.js
    sha256: f3d0cbd3a9a816eb9cf853531c767362096dc9f1365a4f50967f96b56a215937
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
    sha256: dfa2b2a91cb02f0072e0dc8d5400b44836f4ea0cc64c87db5c0547664bb16915
    role: context
  - path: data/traits/physiology/aerotaxis.yaml
    sha256: 7e8f80f993d3c3d5d1e17d1b0c119c0f3bdfca9e193993dc3d42c25632003a30
    role: context
  - path: data/traits/physiology/aerotropism.yaml
    sha256: c0e6bbbd9bee685c4c5892c4842c3423142366252b9e322bd62c56f00225edeb
    role: target
  - path: data/traits/physiology/chemotropism.yaml
    sha256: d46e47b9ddf101e0270fc5d1262641bb22eec5c89b204a231c5d34740fb7db8a
    role: context
  - path: data/traits/physiology/negative_autotropism.yaml
    sha256: 9dff0b3df22b542099448b0fdb2678c4e7a9f63239b308bf40f396ba3fea1240
    role: context
  - path: data/traits/physiology/rheotropism.yaml
    sha256: abc263acbcc6b8c4f93586781d30ff01404331f829702581494a50a02209a2d4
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
  - path: history/records/aerotropism/2026-10-04T173758Z-codex-bc6cda.yaml
    sha256: 3dbda15462f784120e88ead2a0fabffda629f4a827743504dafe96b5056fe0c7
    role: context
  - path: history/records/aerotropism/2026-10-04T174444Z-codex-d4063c.yaml
    sha256: 2b729d7f431fb418a8cf0727f3e91765e50fb2a86836f9324e2ac81ad72abbb4
    role: context
  - path: history/records/aerotropism/2026-10-04T180339Z-codex-a40156.yaml
    sha256: ded432253fd8cccb4043116ca88771615aedc42058a7fb3965b5851590e5a3a4
    role: context
  - path: history/records/aerotropism/2026-10-04T183005Z-codex-a94090.yaml
    sha256: 59581f05633612f1e85574796596626b0a94d36984d7e38319712288192fcb51
    role: context
  - path: history/records/aerotropism/2026-12-15T014434Z-codex-53d4d7.yaml
    sha256: 93f7fabf530f6533dc57845dc50e9b75d090bdcdccde3dab80b8f4a339312b45
    role: context
  - path: history/records/aerotropism/2026-12-26T141734Z-codex-e05772.yaml
    sha256: a93b1e6df0b046b7446e15196de463487a5039c1a35cad29e5b12d8f1aa7cc4d
    role: context
  - path: history/records/aerotropism/2026-12-26T193039Z-codex-f78e81.yaml
    sha256: a15a2d95dc0cd74c8bf904d9908eb6f996c1cfb41e0242d3e1bce752ef07846f
    role: context
  - path: history/records/aerotropism/2026-12-27T205359Z-codex-15f405.yaml
    sha256: 3c640f981014669e8db07aa0ab629d7df05d4b973763fd0aec25927b690d9bf9
    role: context
  - path: history/records/aerotropism/2026-12-28T064556Z-codex-6ddb0b.yaml
    sha256: ea98f8e14276cbdf58b5bd080860e47041ae039960ad79ad67b4bd590d98bcec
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
    sha256: d892b7cacfe84be55106751059fb50bfa715954e2dda7633cbcb800d60880716
    role: context
  - path: pages/category/ecology.html
    sha256: a8e6ddda929b85325a6ffad3e9c5e2c251dfc24aeac1b6562df1c3b419a51d71
    role: context
  - path: pages/category/environment.html
    sha256: 1cca607178e11c791a6161288b043825c5dde85c41d0c221b5ab67c3b9569925
    role: context
  - path: pages/category/genomics.html
    sha256: e457c94fdeba5e3cb87914ecdcf972b16123e40c758af3d830d10a1ebded75a9
    role: context
  - path: pages/category/metabolism.html
    sha256: ef72f00957b281f827f38bd52f9b154960e26cc6c665bc6948694081268790ef
    role: context
  - path: pages/category/morphology.html
    sha256: 640f684179e4452b6eb9666d4f94a31b4d31fb4c9913fc8a1fcc3fb7bb3a236d
    role: context
  - path: pages/category/observation.html
    sha256: d2c79e5bd827371a2cce93b882f769db0d1edb41cecaabfb998bd7cc778a9b7d
    role: context
  - path: pages/category/other.html
    sha256: dec6e89d7e7861f764f16889329138056ec5138cea57f04012342d2bf3bc252f
    role: context
  - path: pages/category/physiology.html
    sha256: eeec3bbc5f8e435129eaa1464e88fd3600b5128fd7da0ed2786633a9e4d9affb
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 35afefce011bbef6394ef7a13abf8f331a0443453cc05fe17f374028174e4b99
    role: context
  - path: pages/category/upper.html
    sha256: 48055c3ea69ac48df02a27eaa4e9dc3ab2905101b2f8285308fd36b656b68729
    role: context
  - path: pages/data/traits.json
    sha256: 3b3e17f6fd941532777bb6c14779b4c47c89d3cd385e384d1502343b119241bb
    role: context
  - path: pages/graph.html
    sha256: 9ec50fe1f91a5d9005ffcf71f1b4c2fc9e93aa413d736d9324749475bf5d5745
    role: context
  - path: pages/index.html
    sha256: 2ac2002abab11775b4c895a3597dfbb10cffe89a0b5be35b0f2580ee3fad4022
    role: context
  - path: pages/map.html
    sha256: 70d75fbbb1a2ab4d08b5e3df8ba3caebf9cadd5ad3f83d8620252af7e7ca6803
    role: context
  - path: pages/sequence-map.html
    sha256: f43a81d30f5c11f4157577cbacfb93ff394479a65119e6f56340f7946bb5a21f
    role: context
  - path: pages/traits/physiology/aerotropism.html
    sha256: c278a2112be6fb5d0fbad169ce7219d20f43f4878bd08966871a63fa322c05c0
    role: context
  - path: pages/umap.html
    sha256: 7c34b3c59d6d5e0a39f798e5333c3d5ff0fad6ae16263d26748dd5730edb2a20
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: ee4129ba0009375ef24907315b38494aa7904abfb8e6cb925b25c014738b096b
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 5baf80ee5b508ab732c55578e7a9500c2dbd352a9660ba77294707f946889e3a
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: be3000f51085f349d30a003fc37d5a83415eb4b9840e1e3407070dc9d5c4e36b
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 06b01efdfdf4cca17b5e2ee832da1ad5d68495caa9cdaaed9c2f4d76a9ce081b
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/aerotropism-attribution-research-2026-12-26.md
    sha256: 18dcc113d14e4510b0fed3897e76f7ccf6c0cbc69de93c9753216606cdf7d0fd
    role: context
  - path: research/aerotropism-attribution-sources-2026-12-26.json
    sha256: 432e8b9b26ab65cc6f414bb51bf7e41ddb1603d033376d95b9d4bb56c1770206
    role: context
  - path: research/aerotropism-causal-research-2026-12-15.md
    sha256: e34a5588e0298842137895c229e6e24d3453ba599d6eb84f6e2c7e0773b95783
    role: context
  - path: research/aerotropism-causal-sources-2026-12-15.json
    sha256: d81232fbdf2cf251049533ae78ab7054c0ea1872e8b8766593a8c82e6a5dad98
    role: context
  - path: research/aerotropism-joint-research-2026-12-28.md
    sha256: a1f5768a3bd60158393521045c577310841714f1f51d03c2098d13430fc4b769
    role: context
  - path: research/aerotropism-joint-sources-2026-12-28.json
    sha256: c926eab45a43c81aebc8faf5b06797c6db12bc14bad82fd0b96d1fec82b5549d
    role: context
  - path: research/aerotropism-orientation-research-2026-12-26.md
    sha256: ef1b5b97dceacacf7fba5894808fcb4e9aa75034520b3101985eb8d979c9afdc
    role: context
  - path: research/aerotropism-orientation-sources-2026-12-26.json
    sha256: 6c0bf2b774fcf0a0d437108d3719b38282a2d7b5dc5efc3df146ea19ab3cbda7
    role: context
  - path: research/aerotropism-pairs-research-2026-12-27.md
    sha256: f3376e6f87776f6f5f66dcf48339f4acd8731631eb92d4aec0b7ac35cfcf7b85
    role: context
  - path: research/aerotropism-pairs-sources-2026-12-27.json
    sha256: a45ccd00e417ed7ada437fabe8e7c78d6dcc7fbbe18dbf7785503b6ef72e5b18
    role: context
  - path: reviews/structured/20261215T020521Z-aerotropism-primary-evidence-and-molecular-gap/review.md
    sha256: 07b08a44d8ca4a42c0b452084ab01f7d037a34a34572676734764a66d85d5805
    role: context
  - path: reviews/structured/20261215T020521Z-aerotropism-primary-evidence-and-molecular-gap/review.yaml
    sha256: 74d7711cf6d738aa06511c326b593f63203d1a72b4ea2c293b5313a1258bcfa7
    role: context
  - path: reviews/structured/20261226T142308Z-aerotropism-emergence-and-turning/review.md
    sha256: 22d4788ae9283731fd4d9953da5df363407722c227bd14c78c32036c0237138c
    role: context
  - path: reviews/structured/20261226T142308Z-aerotropism-emergence-and-turning/review.yaml
    sha256: 2b972542258a13f3309a57f366eca90cf9d313bb07d5bc25062688fa91310b76
    role: context
  - path: reviews/structured/20261226T193732Z-geotrichum-attribution/review.md
    sha256: d6b2aaf7c9779aed120f0486d12f3d3f3a39b257eaf9a39c49b7b390b2d74cbe
    role: context
  - path: reviews/structured/20261226T193732Z-geotrichum-attribution/review.yaml
    sha256: 52e6dd3e70a2841840375ec8a58b4a61bce9af4c1930ddfb162d66eed2a9ae09
    role: context
  - path: reviews/structured/20261227T210003Z-geotrichum-spore-pairs/review.md
    sha256: cd89f8ef94673ac6979f6b80b84ac26f02a70de0efaf486907601b5a58b1e870
    role: context
  - path: reviews/structured/20261227T210003Z-geotrichum-spore-pairs/review.yaml
    sha256: 50eff70dc7a3e61ca34e171bf7a73e07f77fec6233870b07c1165e7b080cebff
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_aerotropism_trait.py
    sha256: 65a3a7a7ca3c039c05b5d7653a5d13e3f066c79f7ef3e4e8d3a7d349aadde1b3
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
  - path: tests/test_add_aerotropism_trait.py
    sha256: 9b2db771a3254cbc4bc9f4d14312ae55b12d2c00332d6f519029d89fbdb05436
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
  - path: tests/test_new_history_record.py
    sha256: 16787978d841ab9f0090082a1c80f3c519da283bcf7d20500fa695b37121dd96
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
  - path: tests/test_validate_history_links.py
    sha256: 3292b187a91232f4d79cf96226cbb4851d481e79821270576583950323fd7d63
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
  target_id: traitmech:000601
  path: data/traits/physiology/aerotropism.yaml
  label: aerotropism
  ownership_note: Compare the joint distribution of emergence sites for end-to-end
    spore pairs with every possible regrouping of single spores. Check whether the
    observed orientation effect identifies a directional oxygen cue.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - traitmech:000601
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The question about the oxygen cue includes three new passages and remains
    open.
  target_ids:
  - traitmech:000601
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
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
  - traitmech:000601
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
  - traitmech:000601
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000601
  command: just validate data/traits/physiology/aerotropism.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000601
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 425 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000601
  command: uv run --offline pytest -q --tb=short tests/test_add_aerotropism_trait.py
    tests/test_curation_event.py tests/test_new_history_record.py tests/test_validate_history_links.py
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
  summary: All 2,060 history links passed.
  target_ids:
  - traitmech:000601
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000601
  command: just validate-strict data/traits/physiology/aerotropism.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 998 examples passed structural checks. The separate taxonomy check
    resolved their identifiers.
  target_ids:
  - traitmech:000601
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The guarded writer accepted the valid record. The validator rejected a
    missing reference, an invalid evidence rating, an extra field and a missing discussion
    prompt.
  target_ids:
  - traitmech:000601
  command: Validate the candidate and four invalid versions
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 17 excerpts matched the preserved sources after normalization. The
    three new passages were also checked on the page images. A second calculation
    reproduced the ranges from 23,426 possible combinations of the two member counts
    and their overlap.
  target_ids:
  - traitmech:000601
  command: Compare the scan with the reported counts and evaluate all possible pair
    totals
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only aerotropism changed in the corpus export. The displayed discussion
    links all three new references and gives the conditional bounds.
  target_ids:
  - traitmech:000601
  command: Compare the corpus export, discussion data and rendered record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 998 examples resolved. The 88 label differences elsewhere were unchanged.
    NCBITaxon:1173061 identifies the species but leaves the stock unknown.
  target_ids:
  - traitmech:000601
  command: Check identifiers and the name Geotrichum candidum in the local taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Offline QC passed with two ENIGMA license warnings.
  target_ids:
  - traitmech:000601
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 140 inputs matched the local source commit.
  target_ids:
  - traitmech:000601
  command: Compare review inputs with Git objects
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-assertions
  name: Two previously failing priority assertions
  status: failed
  required: false
  summary: Both tests expect zero recommendations to combine records. They fail on
    the source parent and on this revision, with the same 20 recommendations concerning
    salt and pH.
  target_ids:
  - traitmech:000601
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: The priority rows and both rendered views were unchanged. This record still
    needs a causal graph.
  target_ids:
  - traitmech:000601
  command: Compare the two prioritization tables and rendered HTML against their sources
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/aerotropism.yaml
  locator: Definition, Robinson evidence and both open questions
  accessed_at: '2026-12-28T06:52:35Z'
  support: supports
  summary: The trait concerns the direction of growth in an oxygen gradient. The reported
    observations separate the site of first emergence from later bending.
  snapshot_sha256: c0e6bbbd9bee685c4c5892c4842c3423142366252b9e322bd62c56f00225edeb
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261227T210003Z-geotrichum-spore-pairs/review.yaml
  locator: Near and far members of radial pairs
  accessed_at: '2026-12-28T06:52:35Z'
  support: supports
  summary: The previous review separated the predictions of neighboring-spore avoidance
    and a cue associated with the opening. It left joint counts for the tangential
    pairs unknown.
  snapshot_sha256: 50eff70dc7a3e61ca34e171bf7a73e07f77fec6233870b07c1165e7b080cebff
- evidence_id: analysis
  kind: record_content
  reference: research/aerotropism-joint-research-2026-12-28.md
  locator: Single-spore benchmark and paired counts
  accessed_at: '2026-12-28T06:52:35Z'
  support: supports
  summary: In the first three radial rows, fewer pairs use both nearer sites than
    any grouping of the separate single-spore scores would allow. The tangential intervals
    overlap for all five rows.
  snapshot_sha256: a1f5768a3bd60158393521045c577310841714f1f51d03c2098d13430fc4b769
- evidence_id: manifest
  kind: record_content
  reference: research/aerotropism-joint-sources-2026-12-28.json
  locator: Transcription of Tables 1 and 2, assumptions and possible joint counts
  accessed_at: '2026-12-28T06:52:35Z'
  support: supports
  summary: Each range covers all ways of grouping the recorded scores into 50 complete
    pairs. The table distinguishes hypothetical groupings from the observations on
    adjacent spores.
  snapshot_sha256: c926eab45a43c81aebc8faf5b06797c6db12bc14bad82fd0b96d1fec82b5549d
- evidence_id: display
  kind: record_content
  reference: pages/traits/physiology/aerotropism.html
  locator: What the third row means
  accessed_at: '2026-12-28T06:52:35Z'
  support: supports
  summary: The rendered example compares a minimum of 35 regrouped pairs with eight
    observed radial pairs having both starts nearer the opening. The text states the
    complete-pair condition.
  snapshot_sha256: c278a2112be6fb5d0fbad169ce7219d20f43f4878bd08966871a63fa322c05c0
- evidence_id: diagram
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Page 1351, Figure 2 caption
  accessed_at: '2026-12-28T06:52:35Z'
  support: supports
  summary: The arrows indicate possible origins and usual directions. The caption
    does not give frequencies of turning or identify partners in the count tables.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: selection
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Pages 1351–1352, end of Methods
  accessed_at: '2026-12-28T06:52:35Z'
  support: supports
  summary: The observers selected radial and tangential spores in a region around
    the opening. These counts do not cover all spores in the layer.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: single
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Page 1352, Table 1, two diagrams and five rows
  accessed_at: '2026-12-28T06:52:35Z'
  support: supports
  summary: The third row gives 85 nearer ends among single radial spores and 78 nearer
    corners among single tangential spores. Each orientation accounts for 100 scores.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: paired
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Page 1353, Table 2, diagrams and five rows
  accessed_at: '2026-12-28T06:52:35Z'
  support: supports
  summary: All 50 nearer radial partners used the nearer end in every row. In the
    third row eight farther members used the nearer corners. The two tangential partners
    contribute to one pooled count of 75 nearer starts.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: turning
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Pages 1352–1353, sentence across the page break
  accessed_at: '2026-12-28T06:52:35Z'
  support: supports
  summary: The text describes tubes turning as they elongate. The tables give no denominator
    for that later response.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: related
  kind: record_content
  reference: data/traits/physiology/negative_autotropism.yaml
  locator: Definition of negative autotropism
  accessed_at: '2026-12-28T06:52:35Z'
  support: context_only
  summary: Growth away from another spore can coincide with a start nearer the opening.
    Which positions meet both descriptions depends on orientation.
  snapshot_sha256: 9dff0b3df22b542099448b0fdb2678c4e7a9f63239b308bf40f396ba3fea1240
assessments:
- assessment_id: identity
  area: identity
  topic: What observation needs explaining?
  outcome: supported
  summary: The growth site chosen by a spore and the later direction of its tube can
    differ. A directional response to oxygen also requires evidence identifying the
    cue. The record retains the distinction between tropism and germination alone.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - record
  - selection
  - turning
- assessment_id: pairs
  area: quantity
  topic: How many radial pairs count twice?
  outcome: supported
  summary: Assume the A and B columns describe the same 50 complete pairs. Since every
    A used the nearer end, any B scoring at the adjacent corners gives a pair with
    two nearer starts. The resulting counts in printed order are 37, 30, 8, 0 and
    1.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - paired
  - manifest
  - diagram
- assessment_id: single-spores
  area: quantity
  topic: What can the single-spore totals reproduce?
  outcome: supported
  summary: In the third radial row, at most 15 hypothetical pairs can contain any
    of the 15 scores at the farther end. At least 35 have both starts at the nearer
    end. The upper limit is 42. The observed count of eight falls below both limits.
    The minimum differences in the first two rows are 12 and 17.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - single
  - paired
  - manifest
  - analysis
- assessment_id: orientation
  area: evidence
  topic: Why do the tangential columns give ranges?
  outcome: supported
  summary: The table pools the tangential partners. The third row permits 25 to 37
    complete pairs with two nearer starts. Grouping the single tangential scores permits
    28 to 39. Neither row identifies an actual pairing of the individual scores.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - paired
  - single
  - analysis
  - previous
- assessment_id: geometry
  area: consistency
  topic: Are the same sites available in both arrangements?
  outcome: supported
  summary: A free end can face away from a partner and have a corner toward the opening
    in a tangential pair. The farther radial member must use the corners beside its
    partner to score on the nearer side. Those categories differ from the two ends
    of an isolated radial spore.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - diagram
  - paired
  - related
  - single
- assessment_id: limits
  area: scope
  topic: Do the counts establish an effect of contact?
  outcome: supported
  summary: The comparison holds for all possible groupings of the scores under the
    stated assumptions. Contact, sample membership and available sites vary together.
    No estimate of a treatment effect, partner coordination or significance follows.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - selection
  - diagram
  - paired
  - analysis
- assessment_id: mechanism
  area: graph
  topic: Does this distinguish oxygen from other cues?
  outcome: unknown
  summary: The counts identify positions relative to an opening. They do not identify
    a measured oxygen gradient, a causal change in growth across a tip or a molecular
    driver. The comparison leaves the mechanism open.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - record
  - turning
  - paired
  - previous
- assessment_id: provenance
  area: provenance
  topic: What was checked against the article?
  outcome: supported
  summary: The diagrams, column headings, counts and three new excerpts were checked
    on scans of pages 1351 through 1353. The arithmetic check enumerated all possible
    combinations of the two member totals and their overlap. Reanalysis of the same
    study adds no independent experiment.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - manifest
  - diagram
  - selection
  - single
  - paired
  - display
findings:
- finding_id: cue
  issue_key: aerotropism-directional-cue
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The directional cue remains unresolved
  description: The site counts do not show that oxygen directed emergence or establish
    what caused the later bending.
  target_ids:
  - traitmech:000601
  field_paths:
  - causal_graphs
  - discussions#aerotropism-controls-and-native-mechanism
  evidence_ids:
  - record
  - paired
  - turning
  - analysis
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/aerotropism.yaml
    role: authoritative trait record
actions:
- action_id: review-cue-evidence
  description: Review any further local observations that distinguish oxygen from
    other directional cues and connect a physical or molecular driver to polarized
    growth.
  finding_ids:
  - cue
  target_ids:
  - traitmech:000601
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/aerotropism.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the organism and the primary source for the proposed example.
  - Distinguish the site of emergence from the later growth of an existing tip.
  - Require evidence that identifies the cue and connects it to the actual directional
    response.
links:
- research/aerotropism-joint-sources-2026-12-28.json
- research/aerotropism-joint-research-2026-12-28.md
- history/records/aerotropism/2026-12-28T064556Z-codex-6ddb0b.yaml
- research/aerotropism-pairs-sources-2026-12-27.json
- research/aerotropism-pairs-research-2026-12-27.md
- reviews/structured/20261227T210003Z-geotrichum-spore-pairs/review.yaml
limitations:
- Complete pairs and one score per spore are assumptions. The table gives no individual
  partner identifiers.
- Regrouping scores compares different samples and scoring categories. It supplies
  no experimental manipulation of contact, no estimate of coordination and no independent
  replicate count.
- The result concerns emergence. It cannot quantify later turning, identify oxygen
  as the cue or establish the mechanism proposed in the article.
- The new page review covers the Robinson article on pages 1351 through 1353 only.
  Other passages were checked against preserved text.
- Two optional priority assertions fail on both revisions. The product check skipped
  122 entries without adapters.
tags:
- microbiology
- fungal-growth
- aerotropism
- geotrichum
```
