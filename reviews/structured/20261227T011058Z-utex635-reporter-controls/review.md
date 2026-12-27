# What did the two phosphatase assays measure in Asteromonas gracilis?

- Review: 20261227T011058Z-utex635-reporter-controls
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T01:04:03.711538Z
- Finished UTC: 2026-12-27T01:10:58Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The algal culture showed sparse particles in a substrate-dependent dye reaction. The comparison of fixed and unfixed cells measured activity with beta-glycerophosphate. Which protein cleaved Naphthol AS-BI phosphate remains open.

## Scope And Provenance

Review the species example, the control comparisons and their bearing on a protein mechanism.

Selection: The cited thesis identifies the algal material and includes separate assays whose interpretation affects the open graph question.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ab0935f58e72783646883d200b3e76bfb8040f8f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000174 | data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml | maintained | naphthol-AS-BI-phosphohydrolase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000174 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000174 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000174 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000174 | The maintained audit reused the existing protein records. This edit introduces no protein claim. |
| ground nodes | passed | True | traitmech:000174 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000174 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000174 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000174 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000174 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000174 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000174 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000174 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000174 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000174 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000174 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000174 | The structural canonical example audit passed with live resolution disabled. The separate local taxonomy check verifies the example. |
| discussion and provenance tests | passed | True | traitmech:000174 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000174 | The private candidate and its validated file round trip passed checks for taxon identity, evidence excerpts and discussion anchors. The only scientific edits add one example and explain the comparator in one evidence note. The graph question stays open. |
| source check | passed | True | traitmech:000174 | Verified ten passages from the thesis and checked the identity of the substrate in each figure. Used the printed page to verify the genus and the percent sign where text extraction failed. |
| product comparison | passed | True | traitmech:000174 | The new example and evidence note match the rendered page. The graph reports, protein report, other records and discussion index are unchanged. |
| qc | passed | True | traitmech:000174 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000174 | The 107 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000174 | All 955 examples resolved against the local NCBI Taxonomy release. The same 91 label warnings occurred in other records. The new species label and its parent genus match the local ontology. The culture number comes from the thesis. |
| Corpus priority tests | failed | False | traitmech:000174 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000174 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the Naphthol AS-BI example count changed. Its priority remains to build a causal graph. |

## Scientific And Domain Assessments

### Do the genus names indicate separate observations?

identity: supported. Targets: traitmech:000174.

The methods identify UTEX 635 and explain the name used in the abstract. Both refer to the same material.

### At what rank can the example be assigned?

grounding: supported. Targets: traitmech:000174.

The species label agrees with the taxonomy release. Attribution to UTEX 635 follows the thesis. No strain taxon or field collection history is inferred.

### What supports a positive reaction?

evidence: supported. Targets: traitmech:000174.

The particles in the test preparation, markedly reduced signal with fluoride and reported absence without substrate support activity in this culture. The plate shows only the fluoride comparison.

### Does fixation reduce the reporter signal by 70%?

consistency: supported. Targets: traitmech:000174.

The rate comparison and its no-substrate background concern phosphate release in the beta-glycerophosphate experiment. The fixed-cell dye comparison gives no ratio for retention of activity after fixation.

### Does the stain locate the enzyme?

scope: supported. Targets: traitmech:000174.

The particles mark where product remains visible. Differential diffusion could influence that distribution.

### Can the activity be assigned to a particular catalyst?

graph: concern. Targets: traitmech:000174.

The thesis contains no sequence-level link between Naphthol AS-BI hydrolysis and an algal protein. Shared sensitivity to fluoride cannot identify one enzyme across assays.

## Findings

### catalyst: The enzyme responsible for the Naphthol AS-BI reaction remains unidentified

major / open / confirmed; issue key: naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap.

The algal observations establish activity in a named culture. Neither the stain nor the quantitative measurement with another substrate identifies the protein or directly establishes both products of the named reaction.

## Recommended Actions And Acceptance Checks

### check-products

Review evidence linking an identified microbial protein to cleavage of the exact reporter and to the observed products.

- Verify the protein identity in the organism that supplied the activity evidence.
- Check which products were established for Naphthol AS-BI phosphate itself.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml; Evidence for Swanson, second example and open graph discussion | supports | Asteromonas gracilis is the name used in the abstract. The example identifies the material and reports a qualitative reaction. |
| prior | reviews/structured/20261226T121704Z-naphthol-stains/review.yaml; Activity and protein attribution | context_only | The earlier review considered the stain and its controls. It left the identity of the active enzyme open. |
| study | https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&amp;disposition=inline; Abstract and pages 2, 4, 8 and 12–13 | supports | The author calls the organism Asteromonas gracilis, identifies UTEX 635 in the methods and reports reaction product with the named substrate. Two controls address the contribution of the reaction to the visible particles. |
| material | https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&amp;disposition=inline; Page 4 | supports | The printed culture name reads Stephanoptera gracilis. The author explicitly adopts Asteromonas as the genus. |
| preparation | https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&amp;disposition=inline; Page 8 | supports | The author describes fixation for the dye procedure and separate controls omitting substrate and including fluoride. |
| rate | https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&amp;disposition=inline; Page 10 | supports | The reported 70% decrease after fixation concerns beta-glycerophosphate. |
| reaction | https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&amp;disposition=inline; Page 12 | supports | Cells grown under normal conditions showed sparse particles. The author identifies coiled membranes in the anterior region. |
| control | https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&amp;disposition=inline; Page 13 | supports | The fluoride control had much less product. The author reports none in cells tested without substrate. |
| retention | https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&amp;disposition=inline; Page 17 | supports | The author suggests that processing may remove product from some compartments and that stacked membranes may slow diffusion. |
| substrate | https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&amp;disposition=inline; Figure 2 caption on page 28 | supports | Beta-glycerophosphate is the substrate named in the caption. |
| bars | https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&amp;disposition=inline; Figure 2 on page 29 | supports | The first pair of bars shows a lower rate in fixed cells. The middle pair shows a signal with no added substrate. |
| legend | https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&amp;disposition=inline; Figures 12 and 13 on page 34 | supports | The author identifies the comparison with fluoride and describes only a small amount of precipitate in the control. |
| plate | https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&amp;disposition=inline; Figures 12 and 13 on page 35 | supports | Figure 12 shows particles in a coiled structure. Figure 13 shows dark outlines, which by themselves cannot indicate a stronger reaction. |
| taxonomy | NCBI Taxonomy 2026-07-12; NCBITaxon:3156 and NCBITaxon:3155 | supports | The first identifier labels the species Asteromonas gracilis. Its parent is the genus Asteromonas. Neither entry authenticates the culture. |
| inventory | research/naphthol_as_bi_phosphohydrolase_activity-utex635-sources-2026-12-27.json; Ten passages from the same thesis | supports | The comparison records the source of the name and the separate biochemical and microscopic observations. The excerpts refer to one study. |

## Limits And Additional Notes

- The species label follows Swanson. The taxonomy release verifies this name at species rank. It does not authenticate the culture or its collection history.
- The stain is qualitative. The comparison of fixed and unfixed cells used a different substrate. Dye retention may vary between compartments.
- The reaction in this algal material cannot be assigned to a particular protein. No molecular mechanism or live-cell rate is inferred.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T011058Z-utex635-reporter-controls
kind: record
repository: CultureBotAI/TraitMech
title: What did the two phosphatase assays measure in Asteromonas gracilis?
started_at: '2026-12-27T01:04:03.711538Z'
finished_at: '2026-12-27T01:10:58Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the scanned thesis, taxonomy, saved record
    and rendered page. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The algal culture showed sparse particles in a substrate-dependent dye reaction.
  The comparison of fixed and unfixed cells measured activity with beta-glycerophosphate.
  Which protein cleaved Naphthol AS-BI phosphate remains open.
scope:
  description: Review the species example, the control comparisons and their bearing
    on a protein mechanism.
  selection: The cited thesis identifies the algal material and includes separate
    assays whose interpretation affects the open graph question.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000174
  exclusions:
  - target: Other bacterial and fungal examples
    reason: This review concerns the algal observation. Previous assessments cover
      the other studies.
source:
  git_revision: ab0935f58e72783646883d200b3e76bfb8040f8f
  state: git_commit
  inputs:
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
    sha256: 44dcc1f12120a418c015a92ce03e4e41921454c2671a8e570767cb805f76aff6
    role: context
  - path: app/dashboard/priority.json
    sha256: 326fdcabffa196990e3ca4eaf7a32910623ece7c24aff7b603024ad0c3f88bdb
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
    sha256: ac9294cb166f31ba00b7cbbbeb982413a1b3b34995ee77951d8034d6f99e1f77
    role: context
  - path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    sha256: 8046a46d063d615ab144dbf5369509d7fb8b997e9fb35870e7ad4bc408f3c5d9
    role: target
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
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-09-12T150952Z-codex-886c4b.yaml
    sha256: d9b9797cb2aacea297456dcd2defed81053b67ae5ab49cb04de678b86431c956
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-13T152510Z-codex-ed008b.yaml
    sha256: 740160bd0da82f41262872af21f6ca92935c408b0acddde62c28cfe22d061916
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-26T121119Z-codex-177159.yaml
    sha256: 30de6e1c9f0a554431dead17fe9172973d1f7288fc8847c32f7f1b64bf821b10
    role: context
  - path: history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-27T010458Z-codex-057ff7.yaml
    sha256: 3e1e49892c14f865bb31008fa54871af143843ecc477c18ec81b8d6e18dc910d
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
    sha256: 23a961e863d15f33943bc81443c6c14f4cb643877f2a16d583b7a241a874a5f1
    role: context
  - path: pages/category/ecology.html
    sha256: 9bfd154815b325223683fb1ce88447f30e2cea9b7482e071a57ec2bfaf60f18b
    role: context
  - path: pages/category/environment.html
    sha256: 99a80c2480d9f7c8807731cd8fc0c3d5cc05ee686f79403631bc2d0bad0efc37
    role: context
  - path: pages/category/genomics.html
    sha256: 563c8a3f6a43a577cfb51d2b62285542fb7a55900ac67392976900ef1569b415
    role: context
  - path: pages/category/metabolism.html
    sha256: a496e6a5544d9b9f099fb1784e44cd9eb2ef5c00432ed74b31a70cbe35605e76
    role: context
  - path: pages/category/morphology.html
    sha256: 3cf11bb13a456b750a726ef39e30406919c52aa28008c209f718a19c87cc8723
    role: context
  - path: pages/category/observation.html
    sha256: da54d554be42e6a380dea0dd558dd587bc9a1bb19229116226207ac4c21c2918
    role: context
  - path: pages/category/other.html
    sha256: e03b92976df53a84b34f59e98553070422ae2731a74b300715bf7a6685983a46
    role: context
  - path: pages/category/physiology.html
    sha256: fd3b2163a046f67983d9338aacdc32acc779e359fa0e3635b5cb5dba34853650
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 706e37ebe454eaa1948c45fddc35e216d32185e6e4e0ee76fb54f62399ac51df
    role: context
  - path: pages/category/upper.html
    sha256: e80bc2ab7f451ba07dc9b327e906b3fad67e63173b5f4f31166c30690ac566d3
    role: context
  - path: pages/data/traits.json
    sha256: 4b3f6daa4281cba4f218f4e471250615daa8dae65594af0a44f679c2e04a31ff
    role: context
  - path: pages/graph.html
    sha256: 0508ea7a2dd0fade484a3d97d9226a4a81709c7b8d2dd2f58930e3a8d1d27a8f
    role: context
  - path: pages/index.html
    sha256: 61d4b8c3fcda220a55af2fb3fa569ecf2a23391223c57c9c9107f530d9c37d61
    role: context
  - path: pages/map.html
    sha256: 932eb8f3328e6638576514f3a76a3069a1c2eb3cd923414c88b071000f6110ab
    role: context
  - path: pages/sequence-map.html
    sha256: 5559bb68b2518f3c783524fad280f8ee2892fbcd0aceee692b1b3098903fc70d
    role: context
  - path: pages/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.html
    sha256: f1ed965dfaff6b5d7f7fd7d7767f05cba1d5f87112d4f1f0d54460439a155cef
    role: context
  - path: pages/umap.html
    sha256: 3b3cd98a12e2641757870236bc601de46367065fc47c7d30a5223169c65b81d2
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: c05b3ad0067c72bcd1100cb88184107dc10cb8544340d97f5d1f8b39a54eda84
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 6babcf3f0fd1e33a8e5097b027d5cc84e860b79d61c0d9c323348242ec00f297
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c1c5452288c80100b34509ef4db8f378f96ed8ad3c9a46c425bebb274e864eb7
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3939ff4913d828233fefea5ccd456538d00bd5efbef1d85751ecb333b0a249b0
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-causal-research-2026-12-13.md
    sha256: 5289070de834fdeb98bb01ef08501d79d9bc3b0901bbee75228fb2a7376eb132
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-causal-sources-2026-12-13.json
    sha256: f913e68c20a37df9970bdadc2295ad7e1b69c6442f4745607a453678183be5d9
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-mechanism-followup-2026-12-18.json
    sha256: 58e4e30b33a3f0d445e5890cf34bb61c4ce4f271e3a998dd931240117ee29cf0
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-mechanism-followup-2026-12-18.md
    sha256: 66a61c2344663717245936144c8a5c5c0775895bb7da14767fe27b4d9a247011
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-reporter-research-2026-12-26.md
    sha256: f07397f3d6e5e648cd187af5b36abf869a5625932cd51434165e0ff6f66fe44e
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-reporter-sources-2026-12-26.json
    sha256: 396584c3b8281986aca5e9a0b988a2de0067f7dc536d0ed1957cdb6e7c7173db
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-utex635-research-2026-12-27.md
    sha256: d9c606c445a89c229c4b909ae9ac1e2b318b83db6b9b3dd3e60eaab509eaf624
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-utex635-sources-2026-12-27.json
    sha256: 1169fb59456ae7e1c4efb66f23e0826cc54e93493d8334ab19f48a413b33e471
    role: context
  - path: reviews/structured/20261213T154757Z-naphthol-as-bi-microbial-enzyme-gap/review.md
    sha256: 104840cd716b132c0845d0568bdb69c3dfcfe48d085657dc8b82cdaa7308bd51
    role: context
  - path: reviews/structured/20261213T154757Z-naphthol-as-bi-microbial-enzyme-gap/review.yaml
    sha256: ebcd6065df48f1b573a507b585e870c1517f110db046431c8bb6c9bb6e9209ea
    role: context
  - path: reviews/structured/20261226T121704Z-naphthol-stains/review.md
    sha256: 5c7311c7cbe7af9534e6948e6cf5faf1ced24f0c174d6f0955e29b2ace1a02ba
    role: context
  - path: reviews/structured/20261226T121704Z-naphthol-stains/review.yaml
    sha256: 9472b20e35c7d20eb64fa26f2a3311091ee1e9ad76933602fa8f6c2dc31b7913
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_naphthol_as_bi_phosphohydrolase_activity_trait.py
    sha256: 6fb5427921f09c6774187ac7dd2c1dd6114efb3711515ef829dc0f4091584296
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
  - path: tests/test_trait_priority.py
    sha256: e4012f337e86d8338aadc16b5bad10fb4bea5f7ffe5ee5acd81f7c4747e9e096
    role: context
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  target_id: traitmech:000174
  label: naphthol-AS-BI-phosphohydrolase activity
  ownership_note: Verify the identity of the algal culture, the reporter and its controls
    against the scanned thesis. Assess whether the observations identify a causal
    phosphatase.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained audit reused the existing protein records. This edit introduces
    no protein claim.
  target_ids:
  - traitmech:000174
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000174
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
  - traitmech:000174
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
  - traitmech:000174
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 969 records with
    graphs.
  target_ids:
  - traitmech:000174
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 343 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000174
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000174
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000174
  command: just validate-strict data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The separate local taxonomy check verifies the example.
  target_ids:
  - traitmech:000174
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
  - traitmech:000174
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate and its validated file round trip passed checks for
    taxon identity, evidence excerpts and discussion anchors. The only scientific
    edits add one example and explain the comparator in one evidence note. The graph
    question stays open.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified ten passages from the thesis and checked the identity of the substrate
    in each figure. Used the printed page to verify the genus and the percent sign
    where text extraction failed.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The new example and evidence note match the rendered page. The graph reports,
    protein report, other records and discussion index are unchanged.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python $REVIEW_WORK/verify_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000174
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 107 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: All 955 examples resolved against the local NCBI Taxonomy release. The
    same 91 label warnings occurred in other records. The new species label and its
    parent genus match the local ontology. The culture number comes from the thesis.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python $REVIEW_WORK/resolve.py --apply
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
  - traitmech:000174
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the Naphthol AS-BI example count changed. Its priority
    remains to build a causal graph.
  target_ids:
  - traitmech:000174
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
  locator: Evidence for Swanson, second example and open graph discussion
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: Asteromonas gracilis is the name used in the abstract. The example identifies
    the material and reports a qualitative reaction.
  snapshot_sha256: 8046a46d063d615ab144dbf5369509d7fb8b997e9fb35870e7ad4bc408f3c5d9
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T121704Z-naphthol-stains/review.yaml
  locator: Activity and protein attribution
  accessed_at: '2026-12-27T01:10:58Z'
  support: context_only
  summary: The earlier review considered the stain and its controls. It left the identity
    of the active enzyme open.
  snapshot_sha256: 9472b20e35c7d20eb64fa26f2a3311091ee1e9ad76933602fa8f6c2dc31b7913
- evidence_id: study
  kind: primary_source
  reference: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&disposition=inline
  locator: Abstract and pages 2, 4, 8 and 12–13
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: The author calls the organism Asteromonas gracilis, identifies UTEX 635
    in the methods and reports reaction product with the named substrate. Two controls
    address the contribution of the reaction to the visible particles.
  snapshot_sha256: aa30b8f9d2994b14b1bdec5b40b149f9a3049f8740812f6975d6a327b6747bc7
- evidence_id: material
  kind: primary_source
  reference: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&disposition=inline
  locator: Page 4
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: The printed culture name reads Stephanoptera gracilis. The author explicitly
    adopts Asteromonas as the genus.
  snapshot_sha256: 868ce442939e0c658c35a2a1787640b46b0c989599b4842713b439b2816d59ad
- evidence_id: preparation
  kind: primary_source
  reference: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&disposition=inline
  locator: Page 8
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: The author describes fixation for the dye procedure and separate controls
    omitting substrate and including fluoride.
  snapshot_sha256: 27974a564048d77d48badd126df7d6aae37c3bc15d3ae59c5af0ac13ea7a7002
- evidence_id: rate
  kind: primary_source
  reference: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&disposition=inline
  locator: Page 10
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: The reported 70% decrease after fixation concerns beta-glycerophosphate.
  snapshot_sha256: 28c196ff32fd1514b6f598297b4855ee3816131f6a85c9845354abb620ef1297
- evidence_id: reaction
  kind: primary_source
  reference: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&disposition=inline
  locator: Page 12
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: Cells grown under normal conditions showed sparse particles. The author
    identifies coiled membranes in the anterior region.
  snapshot_sha256: 816d6ae714144b43cdad299a391d8cf6b7fca0e8c21aef4db1d3321920b5b6e5
- evidence_id: control
  kind: primary_source
  reference: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&disposition=inline
  locator: Page 13
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: The fluoride control had much less product. The author reports none in
    cells tested without substrate.
  snapshot_sha256: ad9498799cc0fb6523a1b954d09003a5e1b40cacdf3c4b36dcaaebf54767ca25
- evidence_id: retention
  kind: primary_source
  reference: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&disposition=inline
  locator: Page 17
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: The author suggests that processing may remove product from some compartments
    and that stacked membranes may slow diffusion.
  snapshot_sha256: 6bf25a0ca0c499584ec72a29565320c43a0675ddbd666fe04437c0fe8d6c1f57
- evidence_id: substrate
  kind: primary_source
  reference: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&disposition=inline
  locator: Figure 2 caption on page 28
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: Beta-glycerophosphate is the substrate named in the caption.
  snapshot_sha256: e9108b83b66d8eeddb7fb7850ae69e29454b42122e09f5614d3e43428222cab9
- evidence_id: bars
  kind: primary_source
  reference: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&disposition=inline
  locator: Figure 2 on page 29
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: The first pair of bars shows a lower rate in fixed cells. The middle pair
    shows a signal with no added substrate.
  snapshot_sha256: f11719d4a94890312578054ef33db83f9f931ea301f6b32f111550dbe767536b
- evidence_id: legend
  kind: primary_source
  reference: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&disposition=inline
  locator: Figures 12 and 13 on page 34
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: The author identifies the comparison with fluoride and describes only a
    small amount of precipitate in the control.
  snapshot_sha256: 1856ed647dd4bc954aea10eacbeccd64a7f288c9d09e2c9d5c8d31f613bfd3c0
- evidence_id: plate
  kind: primary_source
  reference: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu175207266101974&disposition=inline
  locator: Figures 12 and 13 on page 35
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: Figure 12 shows particles in a coiled structure. Figure 13 shows dark outlines,
    which by themselves cannot indicate a stronger reaction.
  snapshot_sha256: 877eb6bc6c6c3aafa4658929aa794013c38afd2f9be463bd7d4134d768d50644
- evidence_id: taxonomy
  kind: authority
  reference: NCBI Taxonomy 2026-07-12
  locator: NCBITaxon:3156 and NCBITaxon:3155
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: The first identifier labels the species Asteromonas gracilis. Its parent
    is the genus Asteromonas. Neither entry authenticates the culture.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: inventory
  kind: record_content
  reference: research/naphthol_as_bi_phosphohydrolase_activity-utex635-sources-2026-12-27.json
  locator: Ten passages from the same thesis
  accessed_at: '2026-12-27T01:10:58Z'
  support: supports
  summary: The comparison records the source of the name and the separate biochemical
    and microscopic observations. The excerpts refer to one study.
  snapshot_sha256: 1169fb59456ae7e1c4efb66f23e0826cc54e93493d8334ab19f48a413b33e471
assessments:
- assessment_id: organism
  area: identity
  topic: Do the genus names indicate separate observations?
  outcome: supported
  summary: The methods identify UTEX 635 and explain the name used in the abstract.
    Both refer to the same material.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - material
  - study
- assessment_id: rank
  area: grounding
  topic: At what rank can the example be assigned?
  outcome: supported
  summary: The species label agrees with the taxonomy release. Attribution to UTEX
    635 follows the thesis. No strain taxon or field collection history is inferred.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - record
  - material
  - taxonomy
- assessment_id: stain
  area: evidence
  topic: What supports a positive reaction?
  outcome: supported
  summary: The particles in the test preparation, markedly reduced signal with fluoride
    and reported absence without substrate support activity in this culture. The plate
    shows only the fluoride comparison.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - study
  - preparation
  - reaction
  - control
  - legend
  - plate
- assessment_id: scale
  area: consistency
  topic: Does fixation reduce the reporter signal by 70%?
  outcome: supported
  summary: The rate comparison and its no-substrate background concern phosphate release
    in the beta-glycerophosphate experiment. The fixed-cell dye comparison gives no
    ratio for retention of activity after fixation.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - rate
  - substrate
  - bars
  - preparation
- assessment_id: location
  area: scope
  topic: Does the stain locate the enzyme?
  outcome: supported
  summary: The particles mark where product remains visible. Differential diffusion
    could influence that distribution.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - plate
  - retention
- assessment_id: assignment
  area: graph
  topic: Can the activity be assigned to a particular catalyst?
  outcome: concern
  summary: The thesis contains no sequence-level link between Naphthol AS-BI hydrolysis
    and an algal protein. Shared sensitivity to fluoride cannot identify one enzyme
    across assays.
  target_ids:
  - traitmech:000174
  evidence_ids:
  - record
  - prior
  - study
  - inventory
findings:
- finding_id: catalyst
  issue_key: naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The enzyme responsible for the Naphthol AS-BI reaction remains unidentified
  description: The algal observations establish activity in a named culture. Neither
    the stain nor the quantitative measurement with another substrate identifies the
    protein or directly establishes both products of the named reaction.
  target_ids:
  - traitmech:000174
  field_paths:
  - causal_graphs
  - discussions#naphthol-as-bi-phosphohydrolase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - prior
  - study
  - substrate
  - control
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-products
  description: Review evidence linking an identified microbial protein to cleavage
    of the exact reporter and to the observed products.
  finding_ids:
  - catalyst
  target_ids:
  - traitmech:000174
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the protein identity in the organism that supplied the activity evidence.
  - Check which products were established for Naphthol AS-BI phosphate itself.
links:
- research/naphthol_as_bi_phosphohydrolase_activity-utex635-sources-2026-12-27.json
- research/naphthol_as_bi_phosphohydrolase_activity-utex635-research-2026-12-27.md
- history/records/naphthol_as_bi_phosphohydrolase_activity/2026-12-27T010458Z-codex-057ff7.yaml
- reviews/structured/20261226T121704Z-naphthol-stains/review.yaml
limitations:
- The species label follows Swanson. The taxonomy release verifies this name at species
  rank. It does not authenticate the culture or its collection history.
- The stain is qualitative. The comparison of fixed and unfixed cells used a different
  substrate. Dye retention may vary between compartments.
- The reaction in this algal material cannot be assigned to a particular protein.
  No molecular mechanism or live-cell rate is inferred.
tags:
- microbiology
- phosphatase
- taxonomy
```
