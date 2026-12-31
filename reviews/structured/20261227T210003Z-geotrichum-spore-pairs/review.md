# Which spore distinguishes a neighbor from the opening?

- Review: 20261227T210003Z-geotrichum-spore-pairs
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T20:51:41Z
- Finished UTC: 2026-12-27T21:00:03Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

In a radial pair, emergence at the free end of the nearer spore agrees with two possible directions of growth. The farther spore sometimes produced a tube beside its partner. This observation constrains the explanation by avoidance but leaves the role of oxygen unresolved.

## Scope And Provenance

Examine the direction of emergence in paired Geotrichum candidum spores and check the meaning of the printed reference comparisons.

Selection: The existing counts leave open what growth away from another spore can explain.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 100a46dbc0fd0f0ed7f7e3dad68995c68ec9419a.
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
| audit uniprot | passed | True | traitmech:000601 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000601 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000601 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000601 | The discussion now distinguishes orientation relative to the opening from orientation relative to the other spore. All 1,075 other discussions are unchanged. |
| validate history | passed | True | traitmech:000601 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000601 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000601 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000601 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000601 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000601 | All 394 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000601 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000601 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000601 | All 979 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000601 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000601 | The validator accepted the discussion and rejected a missing reference and invalid values for support, status and kind. |
| source check | passed | True | traitmech:000601 | The passages agree with the scans. I checked the diagrams, the 25 pairs of counts, their printed marks and the footnotes. The pooled calculation matches all 16 markings and omissions in the varying columns. SciPy independently reproduced both calculations for all 16 comparisons and the conditional result for the farther member in row three. |
| rendered | passed | True | traitmech:000601 | The page includes the three new passages. The first six discussion excerpts are unchanged. Only the aerotropism entry changed in the full export. |
| taxonomy | passed | True | traitmech:000601 | The local database has the recorded file identity and ontology version. All 979 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000601 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000601 | All 128 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000601 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000601 | All priority rows are identical. The same two assertions failed on the preceding revision, which also recommended combining 20 pH and salinity records. |

## Scientific And Domain Assessments

### Can the nearer spore separate the two cues?

evidence: supported. Targets: traitmech:000601.

The free end faces the opening and points away from the partner. Each explanation predicts the same site in A. Repetition of that observation cannot distinguish them.

### Which observations distinguish the directions?

evidence: supported. Targets: traitmech:000601.

In B the free end points away from the opening. Emergence beside the partner is inconsistent with an absolute rule of avoidance. Counting the pairs that used both free ends needs only the assumption that A and B refer to the same pairs because every A used its free end.

### How can the site change while the end stays the same?

evidence: supported. Targets: traitmech:000601.

Each free end has a corner facing the opening. The counts at these corners vary while the text reports continued emergence at free ends. The totals describe spores and cannot supply joint counts for tangential pairs.

### Does the last row act like a second sample?

evidence: supported. Targets: traitmech:000601.

For B in the third row a fixed reference gives a chi-square statistic of 50 and a pooled comparison gives 5.983. The latter agrees with the unmarked cell. The small expected count limits the approximation. The conditional calculation gives a nominal two-sided probability of 0.031. This comparison cannot identify the original test or the number of independent plates.

### Can a choice of corner establish subsequent bending?

evidence: supported. Targets: traitmech:000601.

The counts describe emergence. The diagrams identify possible sites. The report of later bending has no corresponding count.

### Does this identify oxygen as the cause?

graph: unknown. Targets: traitmech:000601.

The paired observations distinguish directions. Their geometry supplies no measurement of oxygen across a cell and no causal link from respiration to directional growth. The mechanism remains open.

## Findings

### cue: The cue for directional growth remains unresolved

major / open / confirmed; issue key: aerotropism-oxygen-direction-molecular-gap.

The two possible directions coincide for the nearer spore. Counts for the farther spore show that avoidance alone cannot explain every event. The data do not establish that oxygen caused the change in site or a later turn.

## Recommended Actions And Acceptance Checks

### review-cue

Review direct primary evidence linking an oxygen gradient to a directional response in the named organism.

- Distinguish initial polarity from later bending and assess the sampling frame of each measure.
- Require causal evidence in the relevant taxon for each proposed graph link. Verify protein or physical evidence under the applicable scope.
- Check whether the direction relative to a neighbor can be distinguished from the direction of the measured gradient. Preserve the units of observation and the underlying experimental replication.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/aerotropism.yaml; Definition and open discussion of controls | supports | The definition requires directional growth in response to a spatial gradient of oxygen. The discussion distinguishes emergence sites from later bending. |
| orientation | https://doi.org/10.1111/j.1469-8137.1973.tb02113.x; Robinson (1973), Figure 2 and recording zone, page 1351 | supports | The diagrams show possible sites and directions for spores singly and in pairs. The observations come from a ring around the opening. |
| single | https://doi.org/10.1111/j.1469-8137.1973.tb02113.x; Robinson (1973), Table 1 and footnote, page 1352 | supports | The isolated spores have two columns of counts by orientation, each with 100 observations per row. The last row supplies the reference for the table marks. |
| tangent | https://doi.org/10.1111/j.1469-8137.1973.tb02113.x; Robinson (1973), Page 1353, tangential pairs in Table 2 and preceding text | supports | The text places emergence at the two free ends. The table counts corners facing the opening separately. Those counts range from 33 to 96 per 100 spores. |
| radial | https://doi.org/10.1111/j.1469-8137.1973.tb02113.x; Robinson (1973), Table 2 and surrounding text on page 1353 | supports | The 50 nearer spores in every row used the free end. The farther spores used a corner beside their partner in 37, 30, 8, 0 and 1 of 50 observations in printed order. |
| mark | https://doi.org/10.1111/j.1469-8137.1973.tb02113.x; Robinson (1973), Table 2, outer end of B and footnote on page 1353 | supports | Only the first two rows for B have an asterisk. The third has 42 observations at the outer end and eight at the adjoining corners. The reference row has 49 and one. |
| hypothesis | https://doi.org/10.1111/j.1469-8137.1973.tb02113.x; Robinson (1973), Figure 3 on page 1354 and the Discussion on page 1355 | supports | The author proposes that differences in respiration across the cell could direct emergence or growth. The diagram illustrates the proposed gradient. |
| arithmetic | research/aerotropism-pairs-sources-2026-12-27.json; Table comparison and sensitivity to the treatment of the reference row | supports | The two-sample calculation agrees with all the printed marks in the varying columns. Treating the last row as fixed expectations changes one result. |
| neighbor | data/traits/physiology/negative_autotropism.yaml; Definition of negative autotropism | context_only | The neighboring cell provides a second direction of reference. Its position need not coincide with the direction of the opening. |
| prior | reviews/structured/20261226T193732Z-geotrichum-attribution/review.yaml; Earlier assessment of the oxygen attribution | context_only | The preceding review separated the spore sample from the population of the entire layer. It found one underlying observation behind two descriptions of Geotrichum. |

## Limits And Additional Notes

- The original pages were available in the local source archive. The catalog check did not locate a separate entry using the digest or DOI fragment. This assessment uses a single publication.
- The alternative calculations check how a reader might reproduce the marks. The paper does not specify a complete statistical procedure. Spores from the same plate could have correlated outcomes.
- Stock identity and the other publications cited on the record were outside the scope of the new comparison.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T210003Z-geotrichum-spore-pairs
kind: record
repository: CultureBotAI/TraitMech
title: Which spore distinguishes a neighbor from the opening?
started_at: '2026-12-27T20:51:41Z'
finished_at: '2026-12-27T21:00:03Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the figures and table headings with the
    printed counts, checked the earlier transcription and calculated the consequences
    of two readings of the footnotes.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: In a radial pair, emergence at the free end of the nearer spore agrees with
  two possible directions of growth. The farther spore sometimes produced a tube beside
  its partner. This observation constrains the explanation by avoidance but leaves
  the role of oxygen unresolved.
scope:
  description: Examine the direction of emergence in paired Geotrichum candidum spores
    and check the meaning of the printed reference comparisons.
  selection: The existing counts leave open what growth away from another spore can
    explain.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000601
  exclusions:
  - target: Other species
    reason: The two tables concern Geotrichum candidum.
source:
  git_revision: 100a46dbc0fd0f0ed7f7e3dad68995c68ec9419a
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
    sha256: da6646949d0992d9dee5fa24d950ebe6f980ffd7766c6d8d7f6bfca7c16eee32
    role: context
  - path: app/dashboard/priority.html
    sha256: 0b9d1a96390d87a854ae8fce153f1b7f9149210a05ffd683080aa0619e4f9994
    role: context
  - path: app/dashboard/priority.json
    sha256: 075815da226c9ec027e7711402e5178eccc739827e66901f00fac331cb76d56d
    role: context
  - path: app/discussions/data.js
    sha256: 2162f4eca434e90e6a934639adc40246f11a409ff1525510009bd252e12b7b7b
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
    sha256: 3f59e328c7dbbb6b0d8bd415e69538ad1482cc0d0dad91aee0f69e6f52693f7f
    role: context
  - path: data/traits/physiology/aerotropism.yaml
    sha256: c040fc650e6ba0e173506fe021037f967bcb2f2c1bead8622253975ca7e4f8f2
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
    sha256: e8cebb734df815c9416ce098c735fae594786cdb77900a4d3e8825537d14967a
    role: context
  - path: pages/category/ecology.html
    sha256: d49aec9ea45c1f953f955a24492f35425f7196592ea6b5404650b4c322bc1e7c
    role: context
  - path: pages/category/environment.html
    sha256: 271afaeb33f47933947c50cbdf815ce7bd3f43e820baa4d84e7fb163b2d337a1
    role: context
  - path: pages/category/genomics.html
    sha256: d599e09416d1222d3e318428096cd22e547f827aa3dc72b34546a55ca56ab73e
    role: context
  - path: pages/category/metabolism.html
    sha256: a512cdd316eb01eb98d059d580e925f05a5b2b29519aa237a5f406242c907ed9
    role: context
  - path: pages/category/morphology.html
    sha256: b8158e0fbb59bf096c31f3577db545554d12b952e80777851e62b4cefdfbb879
    role: context
  - path: pages/category/observation.html
    sha256: dcfd7608d2c77921a2ca58b6cbe676a3c73a0c19ac7efe496516344fa04d718c
    role: context
  - path: pages/category/other.html
    sha256: f57fa616e4e1bbe5571a1d271f50a8610daa47cdef892aca5ac2364420482425
    role: context
  - path: pages/category/physiology.html
    sha256: 11e88d30f5eddf386f575bf474b34f4be26e61391e6d5e1134e2c06577ae39ff
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 48fbc2e896fcebbdff434c72b70689b94e9ec9e87be507b276ad415b70654dcb
    role: context
  - path: pages/category/upper.html
    sha256: ce97f04a359a0d3a5fd94cf0dc6a805c1b18d4ebae6d27b498667bddbdc606c4
    role: context
  - path: pages/data/traits.json
    sha256: a754b29f55f4d3a7a0730869a7550fe905cc27fb4e221c30ae49f6d6cb1b4643
    role: context
  - path: pages/graph.html
    sha256: 3a726230c7d5112d95f05ff17852381d7b5e5525637e3ff17284936c0d5d61a4
    role: context
  - path: pages/index.html
    sha256: ed1365a55e5005281c2ae785d607bd0108c7c85f75c99a7780f931552ee96cdf
    role: context
  - path: pages/map.html
    sha256: 08492d996df8389f047d67e8377e6a6aa76705dc77e790135109c82b4441de55
    role: context
  - path: pages/sequence-map.html
    sha256: 0bf32cfa6af52bdf8ba14aa8d1c2c6c4fc5238e3d94a10e03856aa7a73f818e6
    role: context
  - path: pages/traits/physiology/aerotropism.html
    sha256: c2e4a6ee5d8f01d725efcfcd4c279fd8eed19d0d5e73dcf032140f36b7d6d96b
    role: context
  - path: pages/umap.html
    sha256: 1ff5ed05f4923caed8e7e3cc25e03b10032d70efb6a6032144bbe818fadc2977
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b00f92c3a77955e3e60c4cf5c6ff28d8937e4e3e717c8b6fa00429da2700e4f5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a20e24afff11cfaa84557234860c549b8e1d934e1059ac83add97ab62b35a23a
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b51e37cc8a04e36033f5231f3144fd85f23a9948bde0adefb9badd7504964620
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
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
  target_id: traitmech:000601
  path: data/traits/physiology/aerotropism.yaml
  label: aerotropism
  ownership_note: Check which observations in paired Geotrichum spores can distinguish
    growth toward an opening from emergence away from a neighbor. Recheck the reference
    distribution for the published table marks.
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
  summary: The UniProt audit reported no findings for 642 uses.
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
  summary: The discussion now distinguishes orientation relative to the opening from
    orientation relative to the other spore. All 1,075 other discussions are unchanged.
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
  summary: All 394 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000601
  command: uv run --offline pytest -q --tb=short tests/test_add_aerotropism_trait.py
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
  summary: All 979 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000601
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: A separate run passed all 45 tests on discussion anchors and data, curation
    events and offline snippet verification. Some also ran in the focused suite.
  target_ids:
  - traitmech:000601
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator accepted the discussion and rejected a missing reference
    and invalid values for support, status and kind.
  target_ids:
  - traitmech:000601
  command: Validate the proposed discussion and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The passages agree with the scans. I checked the diagrams, the 25 pairs
    of counts, their printed marks and the footnotes. The pooled calculation matches
    all 16 markings and omissions in the varying columns. SciPy independently reproduced
    both calculations for all 16 comparisons and the conditional result for the farther
    member in row three.
  target_ids:
  - traitmech:000601
  command: Compare the three new excerpts and both sets of counts with the printed
    paper
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page includes the three new passages. The first six discussion excerpts
    are unchanged. Only the aerotropism entry changed in the full export.
  target_ids:
  - traitmech:000601
  command: Compare the discussion and the full export with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: The local database has the recorded file identity and ontology version.
    All 979 examples resolve. All 88 label differences on other records are identical
    before and after the change.
  target_ids:
  - traitmech:000601
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000601
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 128 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000601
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
  - traitmech:000601
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: All priority rows are identical. The same two assertions failed on the
    preceding revision, which also recommended combining 20 pH and salinity records.
  target_ids:
  - traitmech:000601
  command: Compare the two queues and repeat the two failed assertions on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/aerotropism.yaml
  locator: Definition and open discussion of controls
  accessed_at: '2026-12-27T21:00:03Z'
  support: supports
  summary: The definition requires directional growth in response to a spatial gradient
    of oxygen. The discussion distinguishes emergence sites from later bending.
  snapshot_sha256: c040fc650e6ba0e173506fe021037f967bcb2f2c1bead8622253975ca7e4f8f2
- evidence_id: orientation
  kind: primary_source
  reference: https://doi.org/10.1111/j.1469-8137.1973.tb02113.x
  locator: Robinson (1973), Figure 2 and recording zone, page 1351
  accessed_at: '2026-12-27T21:00:03Z'
  support: supports
  summary: The diagrams show possible sites and directions for spores singly and in
    pairs. The observations come from a ring around the opening.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: single
  kind: primary_source
  reference: https://doi.org/10.1111/j.1469-8137.1973.tb02113.x
  locator: Robinson (1973), Table 1 and footnote, page 1352
  accessed_at: '2026-12-27T21:00:03Z'
  support: supports
  summary: The isolated spores have two columns of counts by orientation, each with
    100 observations per row. The last row supplies the reference for the table marks.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: tangent
  kind: primary_source
  reference: https://doi.org/10.1111/j.1469-8137.1973.tb02113.x
  locator: Robinson (1973), Page 1353, tangential pairs in Table 2 and preceding text
  accessed_at: '2026-12-27T21:00:03Z'
  support: supports
  summary: The text places emergence at the two free ends. The table counts corners
    facing the opening separately. Those counts range from 33 to 96 per 100 spores.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: radial
  kind: primary_source
  reference: https://doi.org/10.1111/j.1469-8137.1973.tb02113.x
  locator: Robinson (1973), Table 2 and surrounding text on page 1353
  accessed_at: '2026-12-27T21:00:03Z'
  support: supports
  summary: The 50 nearer spores in every row used the free end. The farther spores
    used a corner beside their partner in 37, 30, 8, 0 and 1 of 50 observations in
    printed order.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: mark
  kind: primary_source
  reference: https://doi.org/10.1111/j.1469-8137.1973.tb02113.x
  locator: Robinson (1973), Table 2, outer end of B and footnote on page 1353
  accessed_at: '2026-12-27T21:00:03Z'
  support: supports
  summary: Only the first two rows for B have an asterisk. The third has 42 observations
    at the outer end and eight at the adjoining corners. The reference row has 49
    and one.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: hypothesis
  kind: primary_source
  reference: https://doi.org/10.1111/j.1469-8137.1973.tb02113.x
  locator: Robinson (1973), Figure 3 on page 1354 and the Discussion on page 1355
  accessed_at: '2026-12-27T21:00:03Z'
  support: supports
  summary: The author proposes that differences in respiration across the cell could
    direct emergence or growth. The diagram illustrates the proposed gradient.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: arithmetic
  kind: record_content
  reference: research/aerotropism-pairs-sources-2026-12-27.json
  locator: Table comparison and sensitivity to the treatment of the reference row
  accessed_at: '2026-12-27T21:00:03Z'
  support: supports
  summary: The two-sample calculation agrees with all the printed marks in the varying
    columns. Treating the last row as fixed expectations changes one result.
  snapshot_sha256: a45ccd00e417ed7ada437fabe8e7c78d6dcc7fbbe18dbf7785503b6ef72e5b18
- evidence_id: neighbor
  kind: record_content
  reference: data/traits/physiology/negative_autotropism.yaml
  locator: Definition of negative autotropism
  accessed_at: '2026-12-27T21:00:03Z'
  support: context_only
  summary: The neighboring cell provides a second direction of reference. Its position
    need not coincide with the direction of the opening.
  snapshot_sha256: 9dff0b3df22b542099448b0fdb2678c4e7a9f63239b308bf40f396ba3fea1240
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261226T193732Z-geotrichum-attribution/review.yaml
  locator: Earlier assessment of the oxygen attribution
  accessed_at: '2026-12-27T21:00:03Z'
  support: context_only
  summary: The preceding review separated the spore sample from the population of
    the entire layer. It found one underlying observation behind two descriptions
    of Geotrichum.
  snapshot_sha256: 52e6dd3e70a2841840375ec8a58b4a61bce9af4c1930ddfb162d66eed2a9ae09
assessments:
- assessment_id: direction
  area: evidence
  topic: Can the nearer spore separate the two cues?
  outcome: supported
  summary: The free end faces the opening and points away from the partner. Each explanation
    predicts the same site in A. Repetition of that observation cannot distinguish
    them.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - orientation
  - radial
  - neighbor
- assessment_id: pairs
  area: evidence
  topic: Which observations distinguish the directions?
  outcome: supported
  summary: In B the free end points away from the opening. Emergence beside the partner
    is inconsistent with an absolute rule of avoidance. Counting the pairs that used
    both free ends needs only the assumption that A and B refer to the same pairs
    because every A used its free end.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - orientation
  - radial
  - arithmetic
- assessment_id: tangential
  area: evidence
  topic: How can the site change while the end stays the same?
  outcome: supported
  summary: Each free end has a corner facing the opening. The counts at these corners
    vary while the text reports continued emergence at free ends. The totals describe
    spores and cannot supply joint counts for tangential pairs.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - orientation
  - tangent
- assessment_id: marks
  area: evidence
  topic: Does the last row act like a second sample?
  outcome: supported
  summary: For B in the third row a fixed reference gives a chi-square statistic of
    50 and a pooled comparison gives 5.983. The latter agrees with the unmarked cell.
    The small expected count limits the approximation. The conditional calculation
    gives a nominal two-sided probability of 0.031. This comparison cannot identify
    the original test or the number of independent plates.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - single
  - radial
  - mark
  - arithmetic
- assessment_id: scope
  area: evidence
  topic: Can a choice of corner establish subsequent bending?
  outcome: supported
  summary: The counts describe emergence. The diagrams identify possible sites. The
    report of later bending has no corresponding count.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - record
  - orientation
  - single
  - prior
- assessment_id: mechanism
  area: graph
  topic: Does this identify oxygen as the cause?
  outcome: unknown
  summary: The paired observations distinguish directions. Their geometry supplies
    no measurement of oxygen across a cell and no causal link from respiration to
    directional growth. The mechanism remains open.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - record
  - radial
  - hypothesis
  - prior
findings:
- finding_id: cue
  issue_key: aerotropism-oxygen-direction-molecular-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cue for directional growth remains unresolved
  description: The two possible directions coincide for the nearer spore. Counts for
    the farther spore show that avoidance alone cannot explain every event. The data
    do not establish that oxygen caused the change in site or a later turn.
  target_ids:
  - traitmech:000601
  field_paths:
  - causal_graphs
  - discussions#aerotropism-controls-and-native-mechanism
  evidence_ids:
  - record
  - orientation
  - tangent
  - radial
  - hypothesis
  - arithmetic
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/aerotropism.yaml
    role: authoritative trait record
actions:
- action_id: review-cue
  description: Review direct primary evidence linking an oxygen gradient to a directional
    response in the named organism.
  finding_ids:
  - cue
  target_ids:
  - traitmech:000601
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/aerotropism.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish initial polarity from later bending and assess the sampling frame
    of each measure.
  - Require causal evidence in the relevant taxon for each proposed graph link. Verify
    protein or physical evidence under the applicable scope.
  - Check whether the direction relative to a neighbor can be distinguished from the
    direction of the measured gradient. Preserve the units of observation and the
    underlying experimental replication.
links:
- research/aerotropism-pairs-sources-2026-12-27.json
- research/aerotropism-pairs-research-2026-12-27.md
- history/records/aerotropism/2026-12-27T205359Z-codex-15f405.yaml
- research/aerotropism-attribution-sources-2026-12-26.json
- research/aerotropism-orientation-sources-2026-12-26.json
- data/traits/physiology/negative_autotropism.yaml
- data/traits/physiology/chemotropism.yaml
- reviews/structured/20261226T193732Z-geotrichum-attribution/review.yaml
limitations:
- The original pages were available in the local source archive. The catalog check
  did not locate a separate entry using the digest or DOI fragment. This assessment
  uses a single publication.
- The alternative calculations check how a reader might reproduce the marks. The paper
  does not specify a complete statistical procedure. Spores from the same plate could
  have correlated outcomes.
- Stock identity and the other publications cited on the record were outside the scope
  of the new comparison.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- fungi
- aerotropism
```
