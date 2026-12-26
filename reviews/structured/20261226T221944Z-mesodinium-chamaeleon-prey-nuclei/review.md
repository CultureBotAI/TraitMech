# Do prey nuclei remain active in Mesodinium chamaeleon?

- Review: 20261226T221944Z-mesodinium-chamaeleon-prey-nuclei
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T22:09:19Z
- Finished UTC: 2026-12-26T22:19:44Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Images and RNA measurements from separate experiments support retention and transcription after free prey cleared. The evidence leaves the mechanism of selective retention open.

## Scope And Provenance

Assess one strain-qualified species example, its RNA attribution and the limits on causal interpretation.

Selection: The prior microscopy assessment left a question about nuclear fate. Figure S3 and Table S1 bear on the separate questions of activity and regulation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 23888dbb42b065b620f64c97eec726b9a94fc728.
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
| audit uniprot | passed | True | traitmech:000630 | The incremental audit reused the checked inventory. The revised observations introduce no protein or accession. |
| ground nodes | passed | True | traitmech:000630 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000630 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000630 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000630 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000630 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000630 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000630 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000630 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000630 | The structural canonical example audit passed with live resolution disabled. The local taxonomy comparison is recorded separately. |
| discussion and provenance tests | passed | True | traitmech:000630 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000630 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. The original example remains intact. The second example documents a separate study in a different species. |
| source check | passed | True | traitmech:000630 | Checked Figure 1, Figures S1 through S3 with their captions and all 117 rows of Table S1. Verified both excerpts in the archived article XML and checked the sample definitions against Methods. |
| product comparison | passed | True | traitmech:000630 | The rendered page and discussion index match the source record. Only this record gained an example and a citation. The graph and protein audits stayed unchanged. |
| qc | passed | True | traitmech:000630 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000630 | The 111 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000630 | NCBI Taxonomy from 12 July 2026 resolves Mesodinium chamaeleon at species rank. NRMC-1802 identifies the culture. All 953 example IDs resolved. The same 91 label warnings occur on other records before and after this change. |
| Corpus priority tests | failed | False | traitmech:000630 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000630 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the example count in the karyoklepty row changed. The record still needs a causal graph. |

## Scientific And Domain Assessments

### Does the study distinguish a retained nucleus from a plastid?

identity: supported. Targets: traitmech:000630.

Yes. The DNA channel distinguishes the prey nucleus from host nuclei. Images show persistence after loss of the prey surface signal. The RNA data support use beyond plastid retention alone.

### Which organism exhibits the trait?

grounding: supported. Targets: traitmech:000630.

The second example identifies Mesodinium chamaeleon as the host. The observations are restricted to NRMC-1802 with the stated prey.

### Could the authors still detect prey RNA once free prey had cleared?

evidence: supported. Targets: traitmech:000630.

Yes. The timepoints overlap on days 4 and 7. This supports the authors’ interpretation of transcription in retained nuclei. The two series used different samples. Neither one measures new RNA synthesis by a particular nucleus.

### Can these measurements resolve inheritance or activity at day 21?

scope: supported. Targets: traitmech:000630.

The microscopy counts do not establish parent to daughter continuity. The RNA baseline follows an earlier starvation period. Extending the RNA time course to day 21 or transferring a fate model to another species would overstate the evidence.

### How does the ciliate preserve a prey nucleus?

graph: unknown. Targets: traitmech:000630.

The staining identifies structures. Neither the markers nor the correlations explain selective retention. The loss of nuclei over time has several possible explanations. No causal graph or protein assignment follows from these observations.

## Findings

### retention: The mechanism of selective nuclear retention remains unresolved

major / open / confirmed; issue key: karyoklepty-selective-retention.

The ciliate retains nuclei after other prey structures disappear. The study cannot identify a factor that preserves the nuclei or distinguish loss by digestion from partition through cell division.

## Recommended Actions And Acceptance Checks

### check-retention

Assess evidence directly linking a defined process to selective retention in one documented host and prey pair.

- Distinguish nuclear retention from whole prey persistence, plastid function and RNA carryover. Check the sampling unit and the measured endpoint.
- Check the identity and functional evidence for any proposed protein. Require lineage evidence before asserting inheritance of a specific nucleus.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/karyoklepty.yaml; evidence[4], canonical_examples[1], discussions[1] | supports | The second example names the ciliate, its culture and the prey. Its evidence separates images of retained prey nuclei from RNA assigned to those nuclei. |
| previous | reviews/structured/20261226T125707Z-mesodinium-transcripts/review.yaml; Question about inheritance of a central prey nucleus | context_only | The preceding review distinguishes transcript abundance and diversity in Mesodinium rubrum. A different ciliate cannot settle the fate of that central nucleus. |
| source | DOI:10.1093/ismejo/wrag204; Abstract and Methods on experimental design, microscopy and RNA sequencing | supports | Jacobs and colleagues studied NRMC-1802 with Storeatula major strain g. They report six culture replicates, three replicates per RNA treatment and a separate experiment for microscopy. |
| images | DOI:10.1093/ismejo/wrag204; Figure 1 on page 5, DNA and centrin channels during feeding and on days 4 and 7 | supports | The authors label the prey nuclei separately from host nuclei. They remain visible after the signal outlining the exterior of newly ingested prey disappears. |
| counts | DOI:10.1093/ismejo/wrag204; Supplement, Figures S1A, S1B and S2, with legends | supports | Figure S1A reports counts for four cells on day 4 and five on day 7. Only two cells represent day 21. The fitted relationship in panel B describes counts. It cannot track a nucleus into a daughter. The prey to host ratio in Figure S2 reaches the baseline by day 4. |
| rna | DOI:10.1093/ismejo/wrag204; Supplement, Figure S3, axis labels and legend | supports | The plot shows reads assigned to retained prey nuclei at days 4 and 7. The denominator includes reads assigned to either host macronuclear or prey nuclear orthology groups. The starved sample comes before feeding. There is no RNA point for day 21 after feeding. |
| pathways | DOI:10.1093/ismejo/wrag204; Supplement, Table S1, worksheet rows 2–118, especially 114, 117 and 118 | supports | Of the 117 signed correlations, the largest is 0.938 for the KEGG grouping called Gap junction. Nitrogen metabolism and DNA replication rank second and fifth. The table compares gene expression. It supplies no direct evidence of a junction, nuclear replication or a direction of control. |
| alternatives | DOI:10.1093/ismejo/wrag204; Results on transcriptional investment and Discussion of the loss of sequestered organelles | supports | The authors interpret the prey nuclei as transcriptionally active. They consider digestion, removal and dilution through division as explanations for declining counts. |
| taxon | NCBI Taxonomy 2026-07-12; NCBITaxon:1132834, NCBITaxon:704171 and NCBITaxon:46950 | supports | Mesodinium chamaeleon and Mesodinium rubrum resolve as distinct species in the same genus. Storeatula major is the prey. The example uses the ciliate species ID and gives the culture in prose. |
| inventory | Local evidence inventory; Species, culture, article IDs, prey nuclei and variants of karyoklepty | context_only | Seventeen text matches include two representations of the main article. These are one study. The supplemental archive was checked separately. |
| library | Local library catalog; Same search terms in additional cached objects | context_only | The extra text layers yielded no further match. This search cannot rule out evidence in inaccessible material. |

## Limits And Additional Notes

- One study with separate experiments. No correspondence between a transcript and an individual imaged nucleus.
- The RNA baseline precedes feeding. Day 21 after feeding has images but no RNA timepoint in Figure S3.
- KO assignments measure a subset of mapped reads. Correlation cannot establish transfer of a gene product, host regulation or inheritance.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T221944Z-mesodinium-chamaeleon-prey-nuclei
kind: record
repository: CultureBotAI/TraitMech
title: Do prey nuclei remain active in Mesodinium chamaeleon?
started_at: '2026-12-26T22:09:19Z'
finished_at: '2026-12-26T22:19:44Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the Methods, original images, supplemental
    captions and worksheet against the revised record. There was no independent human
    review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Images and RNA measurements from separate experiments support retention and
  transcription after free prey cleared. The evidence leaves the mechanism of selective
  retention open.
scope:
  description: Assess one strain-qualified species example, its RNA attribution and
    the limits on causal interpretation.
  selection: The prior microscopy assessment left a question about nuclear fate. Figure
    S3 and Table S1 bear on the separate questions of activity and regulation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000630
  exclusions:
  - target: Other host and prey combinations
    reason: The current primary source comparison covers NRMC-1802 and Storeatula
      major strain g. Earlier work on Mesodinium rubrum supplies context.
  - target: Raw data reanalysis
    reason: Reviewed published observations, counts and correlations. No read remapping,
      image segmentation or independent reconstruction of the statistical models.
source:
  git_revision: 23888dbb42b065b620f64c97eec726b9a94fc728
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
    sha256: 21fbc45877f994aafb5a72c3e033c6bc103bce5aa60001e9408eed96d2d6e35c
    role: context
  - path: app/discussions/data.js
    sha256: c7823d8e0c69e13877751bc76e7c130a86defe37985a0bd98d0043b9d6574ed9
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
    sha256: b9eaa65f3e28c00e57e76424844c1c3a259f64754b0098799dfab4be715aa53d
    role: context
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: d924f583e1da01618abb6b2aa3ad1b7339a52e2a43e03148d093173fa4240ec5
    role: target
  - path: data/traits/physiology/kleptoplasty.yaml
    sha256: 6a4656b459e606af5accc36d52cc9f21f1d8f361a3b5319b9293eb57886c1cd0
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: d6fda5fe85ff75d02ee50c61ab473ca9c299b186d5894908a0e5f98ea7cf6430
    role: context
  - path: data/traits/physiology/phototrophic.yaml
    sha256: d3d1e0753b809ac806d81a163e38a059a90ca0c05a1cf6ddae1941ed6a36c91a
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
  - path: history/records/karyoklepty/2026-10-05T233908Z-codex-9a2668.yaml
    sha256: 63c028649ebe95731e0885518e8937547717bc69c3effd83f276ca3035282e90
    role: context
  - path: history/records/karyoklepty/2026-12-26T125111Z-codex-6bdf39.yaml
    sha256: 4b28df46aa5cc5ba698442087589daa15c8c229f29cc19455ce871e0a2d9822a
    role: context
  - path: history/records/karyoklepty/2026-12-26T221354Z-codex-b0fb39.yaml
    sha256: eba648f5fe1dac6b3c9e5aaf1f24e1274e43a895db0a15ba727dc892803bf848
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
    sha256: 5f3e8ee3a4a979d4ae731ee0212f7fb6bdb07e18f2937ccef0051295b75dca6a
    role: context
  - path: pages/category/ecology.html
    sha256: ccb81f23e7a45cf0e7f850ac1b255efdfd2a590e3182ae7eae81986d8bf89a62
    role: context
  - path: pages/category/environment.html
    sha256: e43d10a01dc35aa0174c3d684734a1ba9b97358e0558c6fae790024808f4ab24
    role: context
  - path: pages/category/genomics.html
    sha256: 032254d6cd9ce15ea8b46b3e25143440a8172ffa886eeadba2a1fca28fc28fd3
    role: context
  - path: pages/category/metabolism.html
    sha256: 08c03a926321eea1a66760650ed8c1f3da26fe05d70e1817db997776463dfd2e
    role: context
  - path: pages/category/morphology.html
    sha256: 807f8e93204c69c437591a56a89297bfd96f4fca5f57e93a5c0da1d43b263c1a
    role: context
  - path: pages/category/observation.html
    sha256: 80c42b490ef4fa9099d05aa74b9d6da1da6f950c7632448e575b995fcfd7e786
    role: context
  - path: pages/category/other.html
    sha256: 0a2abb928d26c4032292c1ca0c7e289c07d8bd0b0236f86cff2122fc012d83f3
    role: context
  - path: pages/category/physiology.html
    sha256: b5c53911b8e52dd449346d81e7e6280ad5e668de0dee75c1f73345c122e3e6b3
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 2bac60cd59d4ac7ec352e223ea5077395e8d718509e7e5a8b596defb4f45e07a
    role: context
  - path: pages/category/upper.html
    sha256: d3cc48fdf0d85c7c9ab1cb4ea90d45df2e0d9ecd2ffaa28adf30d96ec5c2a587
    role: context
  - path: pages/data/traits.json
    sha256: 10f35696ed32d5919a0d19bf70c163c2e643f6e2fd6cac096cd9a9dc20a21dba
    role: context
  - path: pages/graph.html
    sha256: b53d0f248c92b4bbaf3ea5aac4423c1b69a62ba53cab3f2f2f373456cd068086
    role: context
  - path: pages/index.html
    sha256: 456ea32d9daa91fc445244eb4e6f9c164b52ad94c4be7264e3d1feb2fc22d98e
    role: context
  - path: pages/map.html
    sha256: 84917280f8904b0d3daac33223aaab5849f7bd3372714db2104a8eaf6f69638b
    role: context
  - path: pages/sequence-map.html
    sha256: 9719c284d76dfb0f78ad944caf15a467329c7abadb8975a237c74dc6e456b21e
    role: context
  - path: pages/traits/physiology/karyoklepty.html
    sha256: 6865b43d4fde1e91063081b4d79007d85c02601e9356e7bdf879b72e48479b96
    role: context
  - path: pages/umap.html
    sha256: e13c006acbbfda1e25a39a02d57952e877135af3303aeb40290fae49ec5a5796
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 46a20755ede800046f3b0a285c77ed266bc716b39a6059dcae3adb71db642fd7
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 97a9ec0156192b45ac7b39280875279f84247ec54a48c9b7d1f2be854b56b28c
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 27c09ed2ada9520fb2021c8ae0bac298dd612b4031e528f0717658e15fbf5e63
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: e830dab463680ca64d6b25619b3dc97dea98d0d01faa83ea29edeebcd4e3725b
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 37c8a391655754623145dd7740a065f66a3d0fd29c16b331c77f43667641ab15
    role: context
  - path: research/karyoklepty-chamaeleon-research-2026-12-26.md
    sha256: 0713205cea8ac9ec4e4c8d75ab305e87dd98c0c4fdbff94a5a80d58974714c30
    role: context
  - path: research/karyoklepty-chamaeleon-sources-2026-12-26.json
    sha256: 0c20b13aeffde617dc87e938119a2557b39cac1dc413c4956ef97fd0de73d71a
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
  - path: research/karyoklepty-transcription-research-2026-12-26.md
    sha256: a0a02b700be1b554e73547e76694e1228598272f0dd931241143ca6261499fe7
    role: context
  - path: research/karyoklepty-transcription-sources-2026-12-26.json
    sha256: 8320ff8514425742d424ff7bfbd09bd1462d854e2e9bb917c282cf549e24f30a
    role: context
  - path: research/kleptoplasty-causal-research-2026-12-26.md
    sha256: 155623dd3b8dc8b66f6e7361626e83d2ff0a7747328f134c65e63bea7281e864
    role: context
  - path: research/kleptoplasty-causal-sources-2026-12-26.json
    sha256: 573e1c0a299a6f7866f4bcb8cff4645b0b132d686977017bac32cc644e4dba9c
    role: context
  - path: reviews/structured/20261226T075637Z-mesodinium-prey-nuclear-fate/review.md
    sha256: 007c754886fada3175ff64b0d4b808aa8a17f9e8fba439b4e431ed2d2ec98a1f
    role: context
  - path: reviews/structured/20261226T075637Z-mesodinium-prey-nuclear-fate/review.yaml
    sha256: b808a7220ff89c29ee2f2946d2c8d583be6fb1a17329a8b2dcac09311fa4c85a
    role: context
  - path: reviews/structured/20261226T125707Z-mesodinium-transcripts/review.md
    sha256: 35b32f476124a4b9630d253ae9bad3ac14581885f1da2eefa79516160dd346da
    role: context
  - path: reviews/structured/20261226T125707Z-mesodinium-transcripts/review.yaml
    sha256: 26238ddf156e5e1d235b869f41397133126a4e282598b241a7dca38afe59fa22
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
  - path: tests/test_add_karyoklepty_trait.py
    sha256: deacce0ec5d527abbb5ee9dd7599aaa9dd486fbce917c13cb74c8cc6554b7b21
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
  path: data/traits/physiology/karyoklepty.yaml
  target_id: traitmech:000630
  label: karyoklepty
  ownership_note: Check evidence of retention and use of prey nuclei by Mesodinium
    chamaeleon. Compare the evidence from microscopy and RNA, including the sampling
    basis, free prey and the distinction between detection and control.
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
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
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
  summary: The incremental audit reused the checked inventory. The revised observations
    introduce no protein or accession.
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
  summary: The maintained command completed successfully.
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
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000630
  command: just validate-strict data/traits/physiology/karyoklepty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The local taxonomy comparison is recorded separately.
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
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The trait
    definition and hierarchy are unchanged. The original example remains intact. The
    second example documents a separate study in a different species.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/retained-prey-nuclei-m5-v1724/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked Figure 1, Figures S1 through S3 with their captions and all 117
    rows of Table S1. Verified both excerpts in the archived article XML and checked
    the sample definitions against Methods.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/retained-prey-nuclei-m5-v1724/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page and discussion index match the source record. Only this
    record gained an example and a citation. The graph and protein audits stayed unchanged.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/retained-prey-nuclei-m5-v1724/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000630
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 111 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/retained-prey-nuclei-m5-v1724/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: NCBI Taxonomy from 12 July 2026 resolves Mesodinium chamaeleon at species
    rank. NRMC-1802 identifies the culture. All 953 example IDs resolved. The same
    91 label warnings occur on other records before and after this change.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/retained-prey-nuclei-m5-v1724/resolve.py
    --apply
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
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the example count in the karyoklepty row changed. The
    record still needs a causal graph.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/retained-prey-nuclei-m5-v1724/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/karyoklepty.yaml
  locator: evidence[4], canonical_examples[1], discussions[1]
  accessed_at: '2026-12-26T22:19:44Z'
  support: supports
  summary: The second example names the ciliate, its culture and the prey. Its evidence
    separates images of retained prey nuclei from RNA assigned to those nuclei.
  snapshot_sha256: d924f583e1da01618abb6b2aa3ad1b7339a52e2a43e03148d093173fa4240ec5
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261226T125707Z-mesodinium-transcripts/review.yaml
  locator: Question about inheritance of a central prey nucleus
  accessed_at: '2026-12-26T22:19:44Z'
  support: context_only
  summary: The preceding review distinguishes transcript abundance and diversity in
    Mesodinium rubrum. A different ciliate cannot settle the fate of that central
    nucleus.
  snapshot_sha256: 26238ddf156e5e1d235b869f41397133126a4e282598b241a7dca38afe59fa22
- evidence_id: source
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Abstract and Methods on experimental design, microscopy and RNA sequencing
  accessed_at: '2026-12-26T22:19:44Z'
  support: supports
  summary: Jacobs and colleagues studied NRMC-1802 with Storeatula major strain g.
    They report six culture replicates, three replicates per RNA treatment and a separate
    experiment for microscopy.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: images
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Figure 1 on page 5, DNA and centrin channels during feeding and on days
    4 and 7
  accessed_at: '2026-12-26T22:19:44Z'
  support: supports
  summary: The authors label the prey nuclei separately from host nuclei. They remain
    visible after the signal outlining the exterior of newly ingested prey disappears.
  snapshot_sha256: 6c5b58d8cfd81602c0e771c87a8f7e586e31c8d3f850a7ba30b86a360ebbef0e
- evidence_id: counts
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Supplement, Figures S1A, S1B and S2, with legends
  accessed_at: '2026-12-26T22:19:44Z'
  support: supports
  summary: Figure S1A reports counts for four cells on day 4 and five on day 7. Only
    two cells represent day 21. The fitted relationship in panel B describes counts.
    It cannot track a nucleus into a daughter. The prey to host ratio in Figure S2
    reaches the baseline by day 4.
  snapshot_sha256: 2babd12ad2231fa090134fc037dd235a83d4e801ce86488acb15cbadbbb2c1da
- evidence_id: rna
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Supplement, Figure S3, axis labels and legend
  accessed_at: '2026-12-26T22:19:44Z'
  support: supports
  summary: The plot shows reads assigned to retained prey nuclei at days 4 and 7.
    The denominator includes reads assigned to either host macronuclear or prey nuclear
    orthology groups. The starved sample comes before feeding. There is no RNA point
    for day 21 after feeding.
  snapshot_sha256: 2babd12ad2231fa090134fc037dd235a83d4e801ce86488acb15cbadbbb2c1da
- evidence_id: pathways
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Supplement, Table S1, worksheet rows 2–118, especially 114, 117 and 118
  accessed_at: '2026-12-26T22:19:44Z'
  support: supports
  summary: Of the 117 signed correlations, the largest is 0.938 for the KEGG grouping
    called Gap junction. Nitrogen metabolism and DNA replication rank second and fifth.
    The table compares gene expression. It supplies no direct evidence of a junction,
    nuclear replication or a direction of control.
  snapshot_sha256: 2babd12ad2231fa090134fc037dd235a83d4e801ce86488acb15cbadbbb2c1da
- evidence_id: alternatives
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Results on transcriptional investment and Discussion of the loss of sequestered
    organelles
  accessed_at: '2026-12-26T22:19:44Z'
  support: supports
  summary: The authors interpret the prey nuclei as transcriptionally active. They
    consider digestion, removal and dilution through division as explanations for
    declining counts.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: taxon
  kind: authority
  reference: NCBI Taxonomy 2026-07-12
  locator: NCBITaxon:1132834, NCBITaxon:704171 and NCBITaxon:46950
  accessed_at: '2026-12-26T22:19:44Z'
  support: supports
  summary: Mesodinium chamaeleon and Mesodinium rubrum resolve as distinct species
    in the same genus. Storeatula major is the prey. The example uses the ciliate
    species ID and gives the culture in prose.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: inventory
  kind: search
  reference: Local evidence inventory
  locator: Species, culture, article IDs, prey nuclei and variants of karyoklepty
  accessed_at: '2026-12-26T22:19:44Z'
  support: context_only
  summary: Seventeen text matches include two representations of the main article.
    These are one study. The supplemental archive was checked separately.
  snapshot_sha256: b994bdaa1552f9ed2e7e3216bddbaf61a9cb2d34152ce48124363f6c108e7d41
  search_scope: Text from 4,966 local documents including ignored files. Some text
    layers were short. No OCR or retrieval.
- evidence_id: library
  kind: search
  reference: Local library catalog
  locator: Same search terms in additional cached objects
  accessed_at: '2026-12-26T22:19:44Z'
  support: context_only
  summary: The extra text layers yielded no further match. This search cannot rule
    out evidence in inaccessible material.
  snapshot_sha256: 9f925a86bfb7efa5cd69deba14bbe5770ad8662a8f8623f42f7de2ba6f90a671
  search_scope: Examined 1,487 additional cached objects. Skipped 174 uncached objects,
    245 unsupported formats and 82 objects already in the worktree inventory.
assessments:
- assessment_id: observed
  area: identity
  topic: Does the study distinguish a retained nucleus from a plastid?
  outcome: supported
  summary: Yes. The DNA channel distinguishes the prey nucleus from host nuclei. Images
    show persistence after loss of the prey surface signal. The RNA data support use
    beyond plastid retention alone.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - images
  - source
  - rna
- assessment_id: species
  area: grounding
  topic: Which organism exhibits the trait?
  outcome: supported
  summary: The second example identifies Mesodinium chamaeleon as the host. The observations
    are restricted to NRMC-1802 with the stated prey.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - source
  - taxon
- assessment_id: timing
  area: evidence
  topic: Could the authors still detect prey RNA once free prey had cleared?
  outcome: supported
  summary: Yes. The timepoints overlap on days 4 and 7. This supports the authors’
    interpretation of transcription in retained nuclei. The two series used different
    samples. Neither one measures new RNA synthesis by a particular nucleus.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - source
  - counts
  - images
  - rna
  - alternatives
- assessment_id: extent
  area: scope
  topic: Can these measurements resolve inheritance or activity at day 21?
  outcome: supported
  summary: The microscopy counts do not establish parent to daughter continuity. The
    RNA baseline follows an earlier starvation period. Extending the RNA time course
    to day 21 or transferring a fate model to another species would overstate the
    evidence.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - previous
  - source
  - counts
  - rna
- assessment_id: cause
  area: graph
  topic: How does the ciliate preserve a prey nucleus?
  outcome: unknown
  summary: The staining identifies structures. Neither the markers nor the correlations
    explain selective retention. The loss of nuclei over time has several possible
    explanations. No causal graph or protein assignment follows from these observations.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - images
  - pathways
  - alternatives
  - inventory
  - library
findings:
- finding_id: retention
  issue_key: karyoklepty-selective-retention
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The mechanism of selective nuclear retention remains unresolved
  description: The ciliate retains nuclei after other prey structures disappear. The
    study cannot identify a factor that preserves the nuclei or distinguish loss by
    digestion from partition through cell division.
  target_ids:
  - traitmech:000630
  field_paths:
  - causal_graphs
  - discussions#karyoklepty-control-and-inheritance-mechanism
  evidence_ids:
  - source
  - images
  - counts
  - rna
  - pathways
  - alternatives
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
actions:
- action_id: check-retention
  description: Assess evidence directly linking a defined process to selective retention
    in one documented host and prey pair.
  finding_ids:
  - retention
  target_ids:
  - traitmech:000630
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish nuclear retention from whole prey persistence, plastid function and
    RNA carryover. Check the sampling unit and the measured endpoint.
  - Check the identity and functional evidence for any proposed protein. Require lineage
    evidence before asserting inheritance of a specific nucleus.
links:
- research/karyoklepty-chamaeleon-sources-2026-12-26.json
- research/karyoklepty-chamaeleon-research-2026-12-26.md
- history/records/karyoklepty/2026-12-26T221354Z-codex-b0fb39.yaml
- reviews/structured/20261226T125707Z-mesodinium-transcripts/review.yaml
- research/karyoklepty-mechanism-followup-2026-12-19.md
limitations:
- One study with separate experiments. No correspondence between a transcript and
  an individual imaged nucleus.
- The RNA baseline precedes feeding. Day 21 after feeding has images but no RNA timepoint
  in Figure S3.
- KO assignments measure a subset of mapped reads. Correlation cannot establish transfer
  of a gene product, host regulation or inheritance.
tags:
- microbiology
- physiology
- karyoklepty
- protists
```
