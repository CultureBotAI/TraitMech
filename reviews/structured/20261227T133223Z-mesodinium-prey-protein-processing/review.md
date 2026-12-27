# Does Mesodinium take over protein processing for a retained prey nucleus?

- Review: 20261227T133223Z-mesodinium-prey-protein-processing
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T13:22:15Z
- Finished UTC: 2026-12-27T13:32:23Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Low transcript recovery in an Antarctic ciliate suggested that the host might process prey proteins. Many prey genes associated with processing showed higher expression in a different pairing. The studies leave protein movement and the mechanism of selective nuclear retention unresolved.

## Scope And Provenance

Assess whether a proposed host role in protein processing explains how Mesodinium rubrum uses retained cryptophyte nuclei.

Selection: The previous functional review left the identity of the contributing gene products open. Two archived papers address whether the host supplies the missing functions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0e05dc5b3a2b7a346170c35ace449d254c7a950c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000630 | data/traits/physiology/karyoklepty.yaml | maintained | karyoklepty |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000630 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000630 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000630 | The UniProt audit reported no findings for 634 uses. |
| ground nodes | passed | True | traitmech:000630 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000630 | The index now reports sixteen pieces of evidence for the existing question. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000630 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000630 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000630 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000630 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000630 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000630 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000630 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000630 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000630 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000630 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000630 | The validator rejected a missing reference and an invalid support code on the new discussion evidence. The candidate passed the writer and the checks for snippets, anchors and graph integrity. |
| source check | passed | True | traitmech:000630 | Four additional excerpts and two existing ones match the archived originals. The main figures show three comparisons between groups and nine within-group comparisons. The two host isolates used different prey species. |
| rendered | passed | True | traitmech:000630 | The question, rationale and sixteen evidence excerpts appear on the page. The exported data match the revised record. The priority table is unchanged. |
| taxonomy | passed | True | traitmech:000630 | All 970 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000630 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000630 | All 133 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000630 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000630 | Both versions give the same 20 recommendations for pH and salinity traits. All scores and recommendations are unchanged. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Do both comparisons describe the same biological system?

scope: supported. Targets: traitmech:000630.

The Antarctic and Danish studies used different ciliate isolates and different cryptophyte prey. Changes in the host, prey and analytical design prevent attribution of the difference to one factor.

### What supports the proposal that the host takes over transport?

evidence: supported. Targets: traitmech:000630.

The scarcity of specific prey transcripts led to the proposal. Low transcript recovery cannot demonstrate host protein delivery. The study explicitly acknowledges that gap.

### Does low expression of processing genes generalize?

consistency: supported. Targets: traitmech:000630.

The Danish study found increased expression of many relevant genes. The two comparisons limit a common takeover model. They do not establish that the host never supplies a transport function.

### What changes with the time of sampling?

evidence: supported. Targets: traitmech:000630.

Within each group, the sampled times differ in both light exposure and time of day. A gene can contribute to several contrasts. The bar totals cannot be used as counts of distinct responsive genes.

### Can RNA abundance identify a causal protein or the mechanism of nuclear retention?

graph: concern. Targets: traitmech:000630.

A proposed role for the host endoplasmic reticulum and reduced variation across the light cycle leave the identity and direction of control unresolved. The physical act of sparing a prey nucleus was outside these comparisons.

### Are the numbers and the limits of inspection explicit?

provenance: supported. Targets: traitmech:000630.

The two ratios calculated from Figure 4b agree with the Results. The source inventory records the nine comparisons in Figure 5c. The report distinguishes direct figure checks from statements about supplementary panels.

## Findings

### function: The proposed host role in processing prey gene products remains unresolved

major / open / confirmed; issue key: karyoklepty-control-and-inheritance-mechanism.

Two studies report different patterns of prey gene expression. Neither assigns protein transport to one partner or shows how a ciliate preserves a prey nucleus. The timing data also leave the regulator unidentified.

## Recommended Actions And Acceptance Checks

### review-nuclear-function

Check for direct evidence of protein origin and transport in a documented ciliate and prey pairing before drawing a causal link to use of the retained nucleus.

- Distinguish prey transcripts, translated proteins and delivery of those proteins to a compartment.
- Require evidence that links an identified mechanism to retention or use of the acquired nucleus. Preserve the scope of each host and prey pairing.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/karyoklepty.yaml; karyoklepty-control-and-inheritance-mechanism | supports | The revised discussion separates inheritance, gene expression and physiological measurements. The two canonical species remain unchanged. The record still lacks a causal graph. |
| cultures | DOI:10.1186/s12864-015-2052-9; Methods on growth of the Antarctic isolate and analysis of RNA | supports | The authors studied M. rubrum CCMP 2563 and G. cryophila CCMP 2564. They reported some residual free prey and no biological replication. They compared expression by fold changes. |
| processing | DOI:10.1186/s12864-015-2052-9; Results and caption for Figure 4 | supports | Few of the prey transcripts associated with endoplasmic reticulum processing or vesicular transport were detected in the ciliate sample compared with free-living prey. The authors combined counts by predicted function and corrected for transcript length. |
| hypothesis | DOI:10.1186/s12864-015-2052-9; Discussion on protein transport to plastids and organelle arrangement | partial | The authors propose that the host could supply the missing functions and explicitly note the lack of direct evidence for ciliate control of transport. |
| design | DOI:10.1038/s41396-020-00830-9; Cultures on page 1057, Methods on page 1061 and Results on page 1063 | supports | The authors studied M. rubrum MBL-DK2009 with T. amphioxeia SCCAP K-1837. Biological triplicates covered three parts of the light cycle. Differential expression required a mean count threshold, adjusted significance and a fold change threshold. |
| groups | DOI:10.1038/s41396-020-00830-9; Pages 1064–1066 and Figure 4b–d | supports | Figure 4b gives 25,089 and 22,993 genes for contrasts against free-swimming prey, compared with 927 between ciliate groups. Figure 4d maps gene expression to a replication complex. It cannot establish division of a nucleus. |
| retained | DOI:10.1038/s41396-020-00830-9; Results across pages 1065–1066, account of Figures S4 and S5 | partial | The authors describe increased expression of many prey genes associated with the endoplasmic reticulum membrane and messenger RNA surveillance. This qualifies the earlier hypothesis of host takeover. |
| time | DOI:10.1038/s41396-020-00830-9; Figure 5c and d on page 1067 and preceding Results | supports | The day versus night comparison gives 5,031 genes in free-swimming prey, 69 inside well-fed ciliates and two inside starved ciliates. The heat map illustrates a subset that retains high expression at night. Time and light changed together. |
| inventory | research/karyoklepty-transcription-sources-2026-12-27.json; Source checksums, evidence occurrences and reported counts | supports | The inventory distinguishes the two study designs and maps six excerpts to their source passages. The numbers in Figures 4b and 5c match the comparison tables. |
| search | Local catalog and archived documents; Ciliate and cryptophyte names, kleptokaryon terminology and prey nuclear material | context_only | The local search located both articles and earlier studies. The selected primary reports lack a direct test of the proposed host transport function. |
| leads | Archived citations to dinoflagellate studies; References 17, 18 and 29 of DOI:10.1038/s41467-026-70516-x | context_only | The twelve matched objects were other publications. The three citations are leads only. The local screen did not recover a primary article for any of them. |

## Limits And Additional Notes

- The 2015 comparison lacked biological replicates. The review used the article text and Figure 4 caption. It did not inspect the figure image or supplements.
- The 2021 main figures were checked against the PDF. The observations in Figures S4 and S5 come from the authors’ account in the main text.
- Light and sampling time varied together. The two studies differed in ciliate isolate, prey species and analysis. Neither traced a protein to its destination or identified how the host preserves a prey nucleus.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T133223Z-mesodinium-prey-protein-processing
kind: record
repository: CultureBotAI/TraitMech
title: Does Mesodinium take over protein processing for a retained prey nucleus?
started_at: '2026-12-27T13:22:15Z'
finished_at: '2026-12-27T13:32:23Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original article text and the published
    main plots for the expression contrasts used in this edit.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Low transcript recovery in an Antarctic ciliate suggested that the host might
  process prey proteins. Many prey genes associated with processing showed higher
  expression in a different pairing. The studies leave protein movement and the mechanism
  of selective nuclear retention unresolved.
scope:
  description: Assess whether a proposed host role in protein processing explains
    how Mesodinium rubrum uses retained cryptophyte nuclei.
  selection: The previous functional review left the identity of the contributing
    gene products open. Two archived papers address whether the host supplies the
    missing functions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000630
  exclusions:
  - target: Other ciliate species and physical inheritance of prey nuclei
    reason: The selected expression studies concern two isolates of M. rubrum. They
      cannot track the fate of individual nuclei.
  - target: Reanalysis of sequencing reads or supplementary figures
    reason: This review compares the published results, article text and the two specified
      main figures.
source:
  git_revision: 0e05dc5b3a2b7a346170c35ace449d254c7a950c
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
    sha256: 84923933651526cd5986bbc74108c2d41bedf71db7059d11b48257fafdb38431
    role: context
  - path: app/dashboard/priority.json
    sha256: 0b399da73fe93bab3e0cf0993084bc758e04a6380e578fe4d49b099cbc4c6c44
    role: context
  - path: app/discussions/data.js
    sha256: b044764bab311398bcc5d49530bf319de37f5e5a907aa2d0dcd24a10e0a4fdb1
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
    sha256: dc3a63c8cf238fbd17fe78a9ad67ccc7ddca0e2cdda9bb775a73376270aa3dcb
    role: context
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: 6e6c9d661782b6712e5d8265d720efeb1e6d9853c07900c8b21ed9f5d6f8e5cf
    role: target
  - path: data/traits/physiology/kleptoplasty.yaml
    sha256: 7e6261a01f88844209b59c4e93fca34b9b39e1463dd5bb39b1712393860343f7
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
  - path: history/records/karyoklepty/2026-10-05T233908Z-codex-9a2668.yaml
    sha256: 63c028649ebe95731e0885518e8937547717bc69c3effd83f276ca3035282e90
    role: context
  - path: history/records/karyoklepty/2026-12-26T125111Z-codex-6bdf39.yaml
    sha256: 4b28df46aa5cc5ba698442087589daa15c8c229f29cc19455ce871e0a2d9822a
    role: context
  - path: history/records/karyoklepty/2026-12-26T221354Z-codex-b0fb39.yaml
    sha256: eba648f5fe1dac6b3c9e5aaf1f24e1274e43a895db0a15ba727dc892803bf848
    role: context
  - path: history/records/karyoklepty/2026-12-27T000739Z-codex-b19609.yaml
    sha256: 621f17362b235983a6a0fcfa63984c12245769675adb15357e4bdde3729d65c0
    role: context
  - path: history/records/karyoklepty/2026-12-27T034035Z-codex-f3ca7c.yaml
    sha256: e1d04d9fc23b3e86510e9beab5ef0f4fcc8e56eacbf709220eea607db7da77ee
    role: context
  - path: history/records/karyoklepty/2026-12-27T064658Z-codex-279663.yaml
    sha256: 2aab722e6f5cd2d5dad32d260d60933f407292039716268fecb6a954e46b4227
    role: context
  - path: history/records/karyoklepty/2026-12-27T132602Z-codex-e44acd.yaml
    sha256: f44e98d3aa153b16c3d0ffc7efeeb66ad7e5246cbb2c01f762840831d2bce1f4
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
    sha256: c0d14e77d0e7039fcdb1ab4748e593172fe3e951fd8bf7e85b52944231e4d62e
    role: context
  - path: pages/category/ecology.html
    sha256: f2aa4c44ff38ed0613c55607eb731223b115df47d6e6cbcb80559aa329f97aee
    role: context
  - path: pages/category/environment.html
    sha256: 12cb48581c4d10d0130f28a74a7571c7673656d2a64dd1e97a04effaa4839323
    role: context
  - path: pages/category/genomics.html
    sha256: b9945102e51b6da2ef4fab4b6c8b849cd8521c3a7c1d03dcabd365ab6ff5bdc1
    role: context
  - path: pages/category/metabolism.html
    sha256: 248284e2a4fe99114236395240edd880feb8c60df583f2fa66611612535a919e
    role: context
  - path: pages/category/morphology.html
    sha256: 6d04a81b7da96ab2c922ca9bbedec99175a531e54c89a8c79207ac7b0e5b67e3
    role: context
  - path: pages/category/observation.html
    sha256: cec5144585cf0fbbb6181bc59055b914e8f73bbd0df544b8fc79d5c9317827e0
    role: context
  - path: pages/category/other.html
    sha256: 84741e2d1da5c021fe4bfd3959439a1d70d528df240656fc9a6c7320da2dc0fd
    role: context
  - path: pages/category/physiology.html
    sha256: 6a3aa0c6a2379135e4fdc3b11bedda4026ba28b3f14831dfab3f8606f219bee5
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 5ccdfdea36814f7db9ade9f720fd97c776d9803b3722b4a06391114f30445536
    role: context
  - path: pages/category/upper.html
    sha256: 72e3085810b6d63d9044f2380c4246da01a181774b965653769342c51afe0d84
    role: context
  - path: pages/data/traits.json
    sha256: cdaf49709a65a6335855c06cd9fbff54ad04e3c1ececc19c69ae41d6d5be1fcf
    role: context
  - path: pages/graph.html
    sha256: 1032a3cc30ac2420bd5ca4b86bc05130bd400cd949465d56d116f97aa5951e19
    role: context
  - path: pages/index.html
    sha256: 52672b3334b75bc65bf0cb5286148b96c9e8ec9fab0c8b498a479067e441debe
    role: context
  - path: pages/map.html
    sha256: ca4c29b12d717ff3c4ed51bd86df2843b78f6bc37ccf7ed4fb8bae41f7985a88
    role: context
  - path: pages/sequence-map.html
    sha256: d374725ddc656ea490078b6e01997ac6f95d8dee62fe626e991ea5788731b972
    role: context
  - path: pages/traits/physiology/karyoklepty.html
    sha256: 1ed28f144a456ceb36032ec07e6d69896d764d760794f43311b8793979166103
    role: context
  - path: pages/umap.html
    sha256: ea05c71b85bfe7ef4e49e11018698e988d76f72032dd635c3f5613f2a88bd651
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d1e6d3da06de78232060154b1122c9b9afea2154e49944b7c3e137261f0a80a5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3e860df69c14493379f3da74099bb2af3a34cbeb2b3abef4e3655f68f2067f49
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c26ec1a07b71356945fcb85a7f8a1dbbbad8929cb93e2a722528ffc48e2671fc
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/metpo_2026_06_12_release_delta.tsv
    sha256: afe858d2aa0ade08322c7808d5917ff370e069ba02c2642d483342db8e9323ac
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cdbdac89d25ed7ed92c5c5c4122a60437895d34ef63b0ee56752e8f08d140e0a
    role: context
  - path: research/karyoklepty-chamaeleon-research-2026-12-26.md
    sha256: 0713205cea8ac9ec4e4c8d75ab305e87dd98c0c4fdbff94a5a80d58974714c30
    role: context
  - path: research/karyoklepty-chamaeleon-sources-2026-12-26.json
    sha256: 0c20b13aeffde617dc87e938119a2557b39cac1dc413c4956ef97fd0de73d71a
    role: context
  - path: research/karyoklepty-inheritance-research-2026-12-27.md
    sha256: 1d4bdf43d84bd6c88ff655e14a21c6ac37bd13101cad006354295630afebc403
    role: context
  - path: research/karyoklepty-inheritance-sources-2026-12-27.json
    sha256: bdda66253ccec87cf3de0e4a471e5a7a03be17d2adbcab3384e70c5c55da6114
    role: context
  - path: research/karyoklepty-mechanism-assessment-2026-12-17.json
    sha256: 708761069f6109a45f025e151154f60963d5c5d3c4fcbc43ac1cc2d3530e8b88
    role: context
  - path: research/karyoklepty-mechanism-assessment-2026-12-17.md
    sha256: 5c5fd8187424c0504355fc50db544cd423e7abed57795097b5d80e4752b575d4
    role: context
  - path: research/karyoklepty-mechanism-followup-2026-12-19.json
    sha256: f6c01ad58ef00a151da1f6e4c8b49083c07f7582dcf42885302139461214b1c0
    role: context
  - path: research/karyoklepty-mechanism-followup-2026-12-19.md
    sha256: 5350cc0dcc82d73170a5a61d06a9b469b150d8cbd9b210ef17cafe4e3bad5497
    role: context
  - path: research/karyoklepty-nuclear-size-research-2026-12-27.md
    sha256: e27263238c9a2a95a5e5d76f89736ee6f264744b3fdf4d00c2acb93d6e374cc2
    role: context
  - path: research/karyoklepty-nuclear-size-sources-2026-12-27.json
    sha256: 30e9fa9ffac04e94f7d39c8f39fd11edf489539c6e998d3fe009476edabc062d
    role: context
  - path: research/karyoklepty-physiology-research-2026-12-27.md
    sha256: b40c11835564c1ef2950e6325b53ad5e52345bb840aa3c850912e256058d2227
    role: context
  - path: research/karyoklepty-physiology-sources-2026-12-27.json
    sha256: 58ce916cef95c5fce0d43477e290becad77cb734784f3a6858042b3207e879d4
    role: context
  - path: research/karyoklepty-transcription-research-2026-12-26.md
    sha256: a0a02b700be1b554e73547e76694e1228598272f0dd931241143ca6261499fe7
    role: context
  - path: research/karyoklepty-transcription-research-2026-12-27.md
    sha256: 81f018ffa10e6edae2e10427ee96c819c11f4c8f85e2ccc9b27e98752c819ab8
    role: context
  - path: research/karyoklepty-transcription-sources-2026-12-26.json
    sha256: 8320ff8514425742d424ff7bfbd09bd1462d854e2e9bb917c282cf549e24f30a
    role: context
  - path: research/karyoklepty-transcription-sources-2026-12-27.json
    sha256: 57558f6443c32c79d2592b2dd7a37c434c59f323ec11eac6f5c427fabb069de4
    role: context
  - path: research/kleptoplasty-inheritance-sources-2026-12-27.json
    sha256: b91fac5d79e493391e372127046503aa90a2ca8ea0ccb8bdfde4ededbb7f077d
    role: context
  - path: reviews/structured/20261227T034726Z-mesodinium-nuclear-function/review.yaml
    sha256: 61e07c91ca5c358151e561c58286e669d5143507f464c1c96495615cd614c18f
    role: context
  - path: reviews/structured/20261227T065306Z-karyoklepty-nuclear-size/review.md
    sha256: fc625626a45477e7aaa3135fc4adc11167ba6026bdc4bbbf0ff50888a4ada5cf
    role: context
  - path: reviews/structured/20261227T065306Z-karyoklepty-nuclear-size/review.yaml
    sha256: 5866348ddf8f7e4447926a129dc80d6431c6a80f81725a1a393e532c386f6072
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_karyoklepty_trait.py
    sha256: 38bcef080d117b28ef30078d1296504ac83331442c2baee82c1e63d03b261c52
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
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_karyoklepty_trait.py
    sha256: deacce0ec5d527abbb5ee9dd7599aaa9dd486fbce917c13cb74c8cc6554b7b21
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
  target_id: traitmech:000630
  path: data/traits/physiology/karyoklepty.yaml
  label: karyoklepty
  ownership_note: Check whether prey nuclear transcription has a demonstrated role
    in sustained use of retained nuclei in Mesodinium. Separate original transcript
    and protein evidence from the physiology of plastids.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 634 uses.
  target_ids:
  - traitmech:000630
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The index now reports sixteen pieces of evidence for the existing question.
    All 1,073 other discussions are unchanged.
  target_ids:
  - traitmech:000630
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000630
  command: just validate data/traits/physiology/karyoklepty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000630
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 387 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000630
  command: uv run --offline pytest -q --tb=short tests/test_discussions_deep_links.py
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
  - traitmech:000630
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000630
  command: just validate-strict data/traits/physiology/karyoklepty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000630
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
  - traitmech:000630
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator rejected a missing reference and an invalid support code
    on the new discussion evidence. The candidate passed the writer and the checks
    for snippets, anchors and graph integrity.
  target_ids:
  - traitmech:000630
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Four additional excerpts and two existing ones match the archived originals.
    The main figures show three comparisons between groups and nine within-group comparisons.
    The two host isolates used different prey species.
  target_ids:
  - traitmech:000630
  command: Check the article text and the main plots for prey gene expression
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The question, rationale and sixteen evidence excerpts appear on the page.
    The exported data match the revised record. The priority table is unchanged.
  target_ids:
  - traitmech:000630
  command: Compare the HTML and the exported record with the guarded write
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 970 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000630
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000630
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 133 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000630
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
  - traitmech:000630
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All scores and recommendations are unchanged. The two assertions failed on the
    same lines for both revisions.
  target_ids:
  - traitmech:000630
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/karyoklepty.yaml
  locator: karyoklepty-control-and-inheritance-mechanism
  accessed_at: '2026-12-27T13:32:23Z'
  support: supports
  summary: The revised discussion separates inheritance, gene expression and physiological
    measurements. The two canonical species remain unchanged. The record still lacks
    a causal graph.
  snapshot_sha256: 6e6c9d661782b6712e5d8265d720efeb1e6d9853c07900c8b21ed9f5d6f8e5cf
- evidence_id: cultures
  kind: primary_source
  reference: DOI:10.1186/s12864-015-2052-9
  locator: Methods on growth of the Antarctic isolate and analysis of RNA
  accessed_at: '2026-12-27T13:32:23Z'
  support: supports
  summary: The authors studied M. rubrum CCMP 2563 and G. cryophila CCMP 2564. They
    reported some residual free prey and no biological replication. They compared
    expression by fold changes.
  snapshot_sha256: 3db64d3a1a130a3db0c1756436b0801cf28a3e024b5f581a76e2324ff1ac8dbc
- evidence_id: processing
  kind: primary_source
  reference: DOI:10.1186/s12864-015-2052-9
  locator: Results and caption for Figure 4
  accessed_at: '2026-12-27T13:32:23Z'
  support: supports
  summary: Few of the prey transcripts associated with endoplasmic reticulum processing
    or vesicular transport were detected in the ciliate sample compared with free-living
    prey. The authors combined counts by predicted function and corrected for transcript
    length.
  snapshot_sha256: 3db64d3a1a130a3db0c1756436b0801cf28a3e024b5f581a76e2324ff1ac8dbc
- evidence_id: hypothesis
  kind: primary_source
  reference: DOI:10.1186/s12864-015-2052-9
  locator: Discussion on protein transport to plastids and organelle arrangement
  accessed_at: '2026-12-27T13:32:23Z'
  support: partial
  summary: The authors propose that the host could supply the missing functions and
    explicitly note the lack of direct evidence for ciliate control of transport.
  snapshot_sha256: 3db64d3a1a130a3db0c1756436b0801cf28a3e024b5f581a76e2324ff1ac8dbc
- evidence_id: design
  kind: primary_source
  reference: DOI:10.1038/s41396-020-00830-9
  locator: Cultures on page 1057, Methods on page 1061 and Results on page 1063
  accessed_at: '2026-12-27T13:32:23Z'
  support: supports
  summary: The authors studied M. rubrum MBL-DK2009 with T. amphioxeia SCCAP K-1837.
    Biological triplicates covered three parts of the light cycle. Differential expression
    required a mean count threshold, adjusted significance and a fold change threshold.
  snapshot_sha256: 7eaa02fb693eb89f5090a24d0d1d34dc482271372ee3ecbf71163ca09847d196
- evidence_id: groups
  kind: primary_source
  reference: DOI:10.1038/s41396-020-00830-9
  locator: Pages 1064–1066 and Figure 4b–d
  accessed_at: '2026-12-27T13:32:23Z'
  support: supports
  summary: Figure 4b gives 25,089 and 22,993 genes for contrasts against free-swimming
    prey, compared with 927 between ciliate groups. Figure 4d maps gene expression
    to a replication complex. It cannot establish division of a nucleus.
  snapshot_sha256: 7eaa02fb693eb89f5090a24d0d1d34dc482271372ee3ecbf71163ca09847d196
- evidence_id: retained
  kind: primary_source
  reference: DOI:10.1038/s41396-020-00830-9
  locator: Results across pages 1065–1066, account of Figures S4 and S5
  accessed_at: '2026-12-27T13:32:23Z'
  support: partial
  summary: The authors describe increased expression of many prey genes associated
    with the endoplasmic reticulum membrane and messenger RNA surveillance. This qualifies
    the earlier hypothesis of host takeover.
  snapshot_sha256: 7eaa02fb693eb89f5090a24d0d1d34dc482271372ee3ecbf71163ca09847d196
- evidence_id: time
  kind: primary_source
  reference: DOI:10.1038/s41396-020-00830-9
  locator: Figure 5c and d on page 1067 and preceding Results
  accessed_at: '2026-12-27T13:32:23Z'
  support: supports
  summary: The day versus night comparison gives 5,031 genes in free-swimming prey,
    69 inside well-fed ciliates and two inside starved ciliates. The heat map illustrates
    a subset that retains high expression at night. Time and light changed together.
  snapshot_sha256: 7eaa02fb693eb89f5090a24d0d1d34dc482271372ee3ecbf71163ca09847d196
- evidence_id: inventory
  kind: record_content
  reference: research/karyoklepty-transcription-sources-2026-12-27.json
  locator: Source checksums, evidence occurrences and reported counts
  accessed_at: '2026-12-27T13:32:23Z'
  support: supports
  summary: The inventory distinguishes the two study designs and maps six excerpts
    to their source passages. The numbers in Figures 4b and 5c match the comparison
    tables.
  snapshot_sha256: 57558f6443c32c79d2592b2dd7a37c434c59f323ec11eac6f5c427fabb069de4
- evidence_id: search
  kind: search
  reference: Local catalog and archived documents
  locator: Ciliate and cryptophyte names, kleptokaryon terminology and prey nuclear
    material
  accessed_at: '2026-12-27T13:32:23Z'
  support: context_only
  summary: The local search located both articles and earlier studies. The selected
    primary reports lack a direct test of the proposed host transport function.
  snapshot_sha256: e96a9b30d3bc57fd25d1d28bbc9666adf175d00ec32a17d69526aa0eef55edf0
  search_scope: Searched 2,294 catalog entries and screened 7,398 local objects by
    content, including ignored source files. Used text and PDF extraction with selected
    archive members. Some objects were uncached, oversized or unsuitable for text
    extraction. No external retrieval or optical character recognition.
- evidence_id: leads
  kind: search
  reference: Archived citations to dinoflagellate studies
  locator: References 17, 18 and 29 of DOI:10.1038/s41467-026-70516-x
  accessed_at: '2026-12-27T13:32:23Z'
  support: context_only
  summary: The twelve matched objects were other publications. The three citations
    are leads only. The local screen did not recover a primary article for any of
    them.
  snapshot_sha256: 18e8b9b4675136d88230658e4ee3bd01ffa790d5939c48ac8deb6452d42e5a8c
  search_scope: Rechecked the same 7,398 local objects for the host names, titles
    and identifiers of DOI:10.1016/j.protis.2015.01.004, DOI:10.1038/s41598-019-46852-y
    and DOI:10.1038/s41396-020-0693-4. Compared article identifiers in XML and PDF
    first pages. The same file and extraction limits apply.
assessments:
- assessment_id: pairing
  area: scope
  topic: Do both comparisons describe the same biological system?
  outcome: supported
  summary: The Antarctic and Danish studies used different ciliate isolates and different
    cryptophyte prey. Changes in the host, prey and analytical design prevent attribution
    of the difference to one factor.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - cultures
  - design
  - record
- assessment_id: origin
  area: evidence
  topic: What supports the proposal that the host takes over transport?
  outcome: supported
  summary: The scarcity of specific prey transcripts led to the proposal. Low transcript
    recovery cannot demonstrate host protein delivery. The study explicitly acknowledges
    that gap.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - cultures
  - processing
  - hypothesis
- assessment_id: alternative
  area: consistency
  topic: Does low expression of processing genes generalize?
  outcome: supported
  summary: The Danish study found increased expression of many relevant genes. The
    two comparisons limit a common takeover model. They do not establish that the
    host never supplies a transport function.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - processing
  - retained
  - design
- assessment_id: cycle
  area: evidence
  topic: What changes with the time of sampling?
  outcome: supported
  summary: Within each group, the sampled times differ in both light exposure and
    time of day. A gene can contribute to several contrasts. The bar totals cannot
    be used as counts of distinct responsive genes.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - groups
  - time
  - design
- assessment_id: selection
  area: graph
  topic: Can RNA abundance identify a causal protein or the mechanism of nuclear retention?
  outcome: concern
  summary: A proposed role for the host endoplasmic reticulum and reduced variation
    across the light cycle leave the identity and direction of control unresolved.
    The physical act of sparing a prey nucleus was outside these comparisons.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - processing
  - hypothesis
  - retained
  - time
- assessment_id: trace
  area: provenance
  topic: Are the numbers and the limits of inspection explicit?
  outcome: supported
  summary: The two ratios calculated from Figure 4b agree with the Results. The source
    inventory records the nine comparisons in Figure 5c. The report distinguishes
    direct figure checks from statements about supplementary panels.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - groups
  - time
  - inventory
  - search
  - leads
findings:
- finding_id: function
  issue_key: karyoklepty-control-and-inheritance-mechanism
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The proposed host role in processing prey gene products remains unresolved
  description: Two studies report different patterns of prey gene expression. Neither
    assigns protein transport to one partner or shows how a ciliate preserves a prey
    nucleus. The timing data also leave the regulator unidentified.
  target_ids:
  - traitmech:000630
  field_paths:
  - causal_graphs
  - discussions#karyoklepty-control-and-inheritance-mechanism
  evidence_ids:
  - record
  - cultures
  - processing
  - hypothesis
  - design
  - retained
  - time
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
actions:
- action_id: review-nuclear-function
  description: Check for direct evidence of protein origin and transport in a documented
    ciliate and prey pairing before drawing a causal link to use of the retained nucleus.
  finding_ids:
  - function
  target_ids:
  - traitmech:000630
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish prey transcripts, translated proteins and delivery of those proteins
    to a compartment.
  - Require evidence that links an identified mechanism to retention or use of the
    acquired nucleus. Preserve the scope of each host and prey pairing.
links:
- research/karyoklepty-transcription-sources-2026-12-27.json
- research/karyoklepty-transcription-research-2026-12-27.md
- history/records/karyoklepty/2026-12-27T132602Z-codex-e44acd.yaml
- research/karyoklepty-physiology-sources-2026-12-27.json
- research/karyoklepty-physiology-research-2026-12-27.md
- data/traits/physiology/kleptoplasty.yaml
- reviews/structured/20261227T065306Z-karyoklepty-nuclear-size/review.yaml
- reviews/structured/20261227T034726Z-mesodinium-nuclear-function/review.yaml
- research/karyoklepty-mechanism-assessment-2026-12-17.json
- research/karyoklepty-transcription-sources-2026-12-26.json
- research/kleptoplasty-inheritance-sources-2026-12-27.json
limitations:
- The 2015 comparison lacked biological replicates. The review used the article text
  and Figure 4 caption. It did not inspect the figure image or supplements.
- The 2021 main figures were checked against the PDF. The observations in Figures
  S4 and S5 come from the authors’ account in the main text.
- Light and sampling time varied together. The two studies differed in ciliate isolate,
  prey species and analysis. Neither traced a protein to its destination or identified
  how the host preserves a prey nucleus.
- Two optional priority assertions failed on the original and revised corpus.
tags:
- microbiology
- karyoklepty
- transcription
```
