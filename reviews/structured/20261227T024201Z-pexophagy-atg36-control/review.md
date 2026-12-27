# How does the exportomer restrain Atg36 during yeast pexophagy?

- Review: 20261227T024201Z-pexophagy-atg36-control
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T02:34:13Z
- Finished UTC: 2026-12-27T02:42:01Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Pex1/6 inhibited phosphorylation of Atg36 by Hrr25. Cells with a shortened receptor retained a modified form of Atg36 when loss of Atg11 suppressed reporter processing. The graph separates these two observations.

## Scope And Provenance

Review of the pexophagy record and the second six-node, six-edge graph on receptor regulation and Atg11. The earlier adaptor graph is preserved.

Selection: The original regulatory comparisons distinguish inhibition of phosphorylation from dependence on the scaffold.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d4af2e1cbbc5390034994502ff00a6aa0e51228c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000640 | data/traits/physiology/pexophagy.yaml | maintained | pexophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000640 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000640 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000640 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000640 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000640 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000640 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000640 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000640 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000640 | The maintained UniProt audit checked the merged inventory with 621 uses and no findings. An offline comparison verified both yeast entries against the archived responses. |
| ground nodes | passed | True | traitmech:000640 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000640 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000640 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000640 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000640 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000640 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000640 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000640 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000640 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000640 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000640 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000640 | All 365 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000640 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000640 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000640 | The structural canonical example audit passed with live resolution disabled. The single canonical yeast example remains unchanged. |
| discussion and provenance tests | passed | True | traitmech:000640 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000640 | The candidate passed strict, snippet, grounding, taxon coverage, discussion and graph checks. The new graph has six connected nodes and six edges. The earlier four-node graph is unchanged. |
| source check | passed | True | traitmech:000640 | Verified eleven excerpts against archived article text. Checked Figures 1 and 7 in Motley et al., Figures 1, 3 and 4 and Figure 3 supplement 2 in Yu et al., the relevant strain rows, protein records and ontology entries. |
| product comparison | passed | True | traitmech:000640 | Verified the page, data projection, discussion entry, exactness report and graph reports. Atg36 has a reviewed label and Atg11 has a family identifier. The trait page shows the discussion rationale and excerpts. The data projection also preserves the discussion source notes. Changes to the priority table were confined to pexophagy. |
| qc | passed | True | traitmech:000640 | Full offline QC passed. The source audit retained two earlier licensing warnings. |
| committed inputs | passed | True | traitmech:000640 | The 120 recorded inputs matched their Git blobs. |
| local proteins | passed | True | traitmech:000640 | Applied the maintained resolver to the two archived entries. The new rows match P46983 and Q12527. The earlier uses of Q12527 now report three files instead of two. All other fields on existing rows were preserved. |
| Corpus priority tests | failed | False | traitmech:000640 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000640 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Pexophagy keeps the same priority action. Its score changes from 15 to 6 as two internally connected graphs replace the single three-edge graph. |

## Scientific And Domain Assessments

### What outcome establishes pexophagy?

identity: supported. Targets: traitmech:000640.

The matrix and membrane reporters together support selective vacuolar turnover of peroxisomal cargo. Atg11 proximity alone would leave the fate of the cargo open.

### Does the ATPase suppress all kinase activity?

scope: supported. Targets: traitmech:000640.

In the same reaction Hrr25 still labeled Atg19. Cdc48 retained substantial basal ATP hydrolysis but showed little inhibition of labeling of Atg36. The effect is specific to this tested combination.

### Which way does the exportomer act?

graph: supported. Targets: traitmech:000640.

Wild-type Pex1/6 lowered phosphorylation in the purified comparison. Loss of ATPase function in the cellular comparison increased both the modified receptor signal and reporter cleavage. These effects establish the inhibitory sign.

### Is phosphorylation enough for turnover?

graph: supported. Targets: traitmech:000640.

Loss of Atg11 reduced the increase in cleavage while a shifted Atg36 band remained visible. The separate cytosolic comparison gives a second reason to distinguish activation from processing.

### How directly was the scaffold observed?

consistency: supported. Targets: traitmech:000640.

Copurification with a negative control supports association. Proximity was measured in cells lacking Atg1. Neither readout measures the affinity of two purified partners or the order of binding.

### What do the protein entries represent?

grounding: supported. Targets: traitmech:000640.

Both reviewed S288c proteins are reference examples for the yeast machinery. The canonical strain is a BY4741 derivative. Atg11 has a matching family entry. Atg36 retains a reviewed label because a whole-protein family link was unavailable in its archived cross-references.

### How do the regulatory effects reach the phenotype?

graph: supported. Targets: traitmech:000640.

An inhibitory effect on phosphorylation and a positive relation from phosphorylation to turnover describe different steps. Atg11 separately promotes efficient processing. The represented macroautophagic process confers the broader phenotype in this yeast.

### Which comparisons were checked against the underlying studies?

provenance: supported. Targets: traitmech:000640.

Eleven excerpts were matched to archived paragraphs. The source inventory records the original figures, strain rows and biochemical controls. Conclusions drawn from text alone retain their own limits.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/pexophagy.yaml; Pexophagy in budding yeast | supports | The new branch distinguishes the ATPase effect on phosphorylation from an Atg11 requirement for efficient reporter processing. The original cargo adaptor graph and canonical strain example are unchanged. |
| prior | reviews/structured/20261214T045650Z-pexophagy-atg36-adaptor/review.yaml; Atg36 cargo adaptor | context_only | The previous assessment connects cargo recognition with selective turnover and records the boundaries of the other receptor and delivery routes. |
| kinase | doi:10.7554/elife.74531; Figure 3F–G and caption on pages 6–7 | supports | The Pex1/6 complex reduced Atg36 labeling. Cdc48 showed a much smaller effect. The effect was selective for Atg36 when Hrr25 had two substrates in the same reaction. |
| control | source:pexoph-yu2022fig3supp2:original; Figure 3 supplement 2A–E | supports | The kinase-inactive control lacked the time-dependent Atg36 signal. The two active ATPase controls had comparable basal activity. Atg19 labeling persisted. |
| receptor | doi:10.7554/elife.74531; Figure 1A–D, page 3 | supports | Phosphatase and Hrr25 depletion distinguished receptor phosphorylation from a nonspecific shift. The Walker B and deletion groups showed more reporter cleavage than wild type. |
| scaffold | doi:10.7554/elife.74531; Figure 4B–C, page 9 | supports | The shortened receptor still showed a shifted band without Atg11, but the reporter processing signal fell. Restored contact through Pex6 reduced both signals in the presence of Atg11. |
| strains | source:pexoph-yu2022strains:original; Supplementary File 1, rows for Figures 1C, 1D and 4C | supports | VDY5863 and VDY5864 share the Pex1 degron background. The latter lacks Atg11. Figure 4C identifies the truncation as N-terminal. VDY5859 serves as the comparator in both 1D and 4C. |
| limits | doi:10.7554/elife.74531; Results, Figures 3 and 4 and Discussion | supports | The authors also report that cytosolic phosphorylation could occur despite defective reporter processing. They leave competition, conformation and residence at the membrane open. |
| interaction | doi:10.1038/emboj.2012.151; Figure 7A–D on page 2861 | supports | The signal for Atg11 in tagged Atg36 isolates exceeded the negative control under starvation. Proximity to peroxisomes was measured separately in cells blocked in autophagosome formation. |
| cargo | doi:10.1038/emboj.2012.151; Figure 1A–E on page 2855 | supports | The blots and localization panels follow membrane and matrix reporters. The vacuolar protease comparison separates delivery from degradation. |
| proximity | doi:10.1038/emboj.2012.151; Results for Figure 7 | supports | More than 65% of cells with Atg36 showed close proximity or colocalization in the blocked background. The figure fell below 15% without Atg36. |
| atg36 | source:uniprot:P46983-json; P46983 | supports | Reviewed Atg36 reference for YJL185C. Verified the two versions, proteome, taxon, sequence checksum and length. Checked family and domain cross-references. |
| atg11 | source:uniprot:Q12527-json; Q12527 | supports | Reviewed Atg11 reference for YPR049C. Verified the two versions, proteome, taxon, sequence checksum and length. Distinguished the family from individual domains. |
| family | source:interpro:IPR040040-json; IPR040040 | supports | Checked the Atg11 family name, accession and entry type against the reviewed protein record. |
| process | source:ols:GO0000425-json; GO0000425 | supports | Checked the active pexophagy process label against the archived GO release. |
| terms | GO; GO:0016887, GO:0006468 and GO:0000425 | supports | The activity and two processes match active terms in the local release. The organismal phenotype retains its own identifier. |
| roles | RO; RO:0002212, RO:0002213 and RO:0004032 | supports | The process relationships have opposite signs. The Atg11 relationship expresses a positive contribution without specifying which step the scaffold executes. |
| relations | mappings/predicate_grounding.tsv; Confers and regulatory predicates | supports | The signed regulation predicates apply to processes. The process confers the phenotype. |
| proposal | proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv; METPO:2007700 | supports | The local proposal defines confers. The exactness report cannot resolve this proposed term against the upstream release. |

## Limits And Additional Notes

- Laboratory yeast strains, with S288c protein references. The experiments use tagged reporters and engineered comparisons. Individual stock sequences remain unverified.
- The numerical inhibition estimate comes from the authors. The reporter comparison uses plotted means and direction of effect. The individual raw measurements and Figure 1 supplement 1A and Figure 3 supplement 1E images were outside this inspection.
- A soluble phosphorylation assay cannot establish the physical route of inhibition at a membrane. The Atg11 microscopy uses cells blocked in autophagosome formation. No site assignment or order of binding is inferred.
- Pex11-GFP cleavage is a cargo readout. The evidence for delivery and degradation also includes a separate matrix reporter and vacuolar protease controls.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T024201Z-pexophagy-atg36-control
kind: record
repository: CultureBotAI/TraitMech
title: How does the exportomer restrain Atg36 during yeast pexophagy?
started_at: '2026-12-27T02:34:13Z'
finished_at: '2026-12-27T02:42:01Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the archived text, primary figures, control
    panels, reference proteins, ontologies and regenerated data. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Pex1/6 inhibited phosphorylation of Atg36 by Hrr25. Cells with a shortened
  receptor retained a modified form of Atg36 when loss of Atg11 suppressed reporter
  processing. The graph separates these two observations.
scope:
  description: Review of the pexophagy record and the second six-node, six-edge graph
    on receptor regulation and Atg11. The earlier adaptor graph is preserved.
  selection: The original regulatory comparisons distinguish inhibition of phosphorylation
    from dependence on the scaffold.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000640
  exclusions:
  - target: Raw blot files, independent strain sequencing and alternate yeast routes
    reason: The review concerns the archived evidence for receptor regulation in Saccharomyces
      cerevisiae. Other examples retain the limits of the earlier review.
source:
  git_revision: d4af2e1cbbc5390034994502ff00a6aa0e51228c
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
    sha256: 091d747e669612dff1eb883385119e2fb399eca318c88b6ed61f557641ba1630
    role: context
  - path: app/discussions/data.js
    sha256: 3580ca1ee2867456e648dbcb4069a84755a297aa3acecc60bd3d84501fefa240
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
    sha256: c43d8b7eb6a0ba511b426b9d377312e4b33213147ded595e7b9e5587d04ee4b6
    role: context
  - path: data/traits/physiology/aggrephagy.yaml
    sha256: 53bc2a3798884c8bc18a0ceb7a3e72c529f65248c51321de64e7b9490bd74848
    role: context
  - path: data/traits/physiology/mitophagy.yaml
    sha256: bc959c4a14a633464146f180cefbe748269ec8455e4bf14aa7f43ba9adf481c0
    role: context
  - path: data/traits/physiology/pexophagy.yaml
    sha256: 31334d65adc908e11056582203e584b9e0e41abe0a605cc258a03a53cdf22013
    role: target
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
  - path: history/records/pexophagy/2026-10-06T110820Z-codex-d48e77.yaml
    sha256: 1c81f5936470382968961c9833e94ecfa614f600911ea707354aec774c787a28
    role: context
  - path: history/records/pexophagy/2026-12-14T043224Z-codex-e8cfbd.yaml
    sha256: c061d42f0837992037ec401209a48f4bca3b55f56577b7f371c8a63dced3dc0c
    role: context
  - path: history/records/pexophagy/2026-12-27T023546Z-codex-578e75.yaml
    sha256: 8d7ce8930a1a342bfd107027a0dc992483b7b4111de178e4c5c13479fc316216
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
    sha256: 77011b7d2a23e1c9eada2bed7beb3defb61d43d0537f86b014a39869c469b589
    role: context
  - path: pages/category/ecology.html
    sha256: 643462328a7f49fc221085b8d39b9c7ad2747d30b46793861270c7f079e168ae
    role: context
  - path: pages/category/environment.html
    sha256: 210de408195b197b2dab76ca1c865df121a27e24a51a0fdb7b30c3a84340b0d9
    role: context
  - path: pages/category/genomics.html
    sha256: 361c2a89b8d25d6312e2b854a9ed4348d7145df1326e60d2703518a8b35843de
    role: context
  - path: pages/category/metabolism.html
    sha256: a46a13dcdfad6acb49e2109a5633464fa0757d02ed01a8569b136ce4b1277533
    role: context
  - path: pages/category/morphology.html
    sha256: 2b889eb9cf50bea5ce362db9251b7f9e06fa257578d3a161f9b556048a217286
    role: context
  - path: pages/category/observation.html
    sha256: ddc35f7838f1c52352213b3d96e36de3a1a3059df12e7e7a143aa0d2405f14ae
    role: context
  - path: pages/category/other.html
    sha256: 52e35718186a7d66fbb932ba8081d50bf33d569dedf40208c92fb1d05aea9212
    role: context
  - path: pages/category/physiology.html
    sha256: 6f7909a6bf436f1c162e9f117eba94541dd112409b0816c320cc396cf2946aa0
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 69944309117560d3486c76922c0635acc45d85fc2c6d3afcaf5e4ecc8a1109cd
    role: context
  - path: pages/category/upper.html
    sha256: 2004200bb974534628357cdc69f662060ea0054e00a42815ba703d3816c2f274
    role: context
  - path: pages/data/traits.json
    sha256: a338b1655bab2d42d02c1c7b88795bd8e3c4e6207b75314c049c2f725646c80b
    role: context
  - path: pages/graph.html
    sha256: ebd4867ef2fbef543a0f670092c2a4ee8f1fe40d02d29d20e7ca295dc418bee0
    role: context
  - path: pages/index.html
    sha256: cdb1ac73a717ac39501f4a3997d8f3a633edeb79a6fcf526ac1ef639ae0b0997
    role: context
  - path: pages/map.html
    sha256: 82e22263ff41e23fddfa6b9d4c9983d6f1f560df45b5845b11f4c788ab2c71b7
    role: context
  - path: pages/sequence-map.html
    sha256: 4dd42399b053bb55cd27415cbfff100d382851905dd75a80a5cb1722d3bd999f
    role: context
  - path: pages/traits/physiology/pexophagy.html
    sha256: c22e99c2cd277254b3c6b6b6819f8eda621651078fecbdeb025e94d5f703245e
    role: context
  - path: pages/umap.html
    sha256: 6a4f422d42520b9dca730659630ab4045a912c56cb46e1000851ed8a9be42fa9
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d4ef49c1f5dc0c575da3b850bda733156394d949d0105fad4c5db675312ff884
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e6f01a235a4828012586ca48072d5952c1ab18b0e6aa4d5ed6505c22a45d259a
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 56d8517a05b8f9506bfeb92312cd9cf2d18f3fcd433ba84d8baef0277a79f03c
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: e91ac3820545ec0c74152b57eea241cda54ad66e2563228ffb00dfc41c450f73
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 56cbd2e2ed623b7a888b0f7c583c2ad0a3b95de5ac73495c3c0a3768900979c8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 1dbff3311662bfe667285ae1457bd66656f436e4667c346d2b979a1caa0003e0
    role: context
  - path: research/aggrephagy-causal-sources-2026-12-13.json
    sha256: 063eae43e7cf7650b4dfaa1d6c941f22caf08e8d666fbd84ee118010814412be
    role: context
  - path: research/pexophagy-causal-research-2026-12-14.md
    sha256: 931a04de9d14d0cc1a950843b68f74812e9a06c3fcc138d5dd7b15f15243094a
    role: context
  - path: research/pexophagy-causal-sources-2026-12-14.json
    sha256: 6efbbbfb7c2531821122219648ec8ec808cf351805f1e007336a5d06b1aca170
    role: context
  - path: research/pexophagy-control-research-2026-12-27.md
    sha256: e848538e4831cdfcfe4c0849ce31fae0b099f72feeba1c035c7f5325d0ee4b89
    role: context
  - path: research/pexophagy-control-sources-2026-12-27.json
    sha256: c13148558ff5f6abe52c244ab530df917bf8c1075d95e91630aa70b59c2d92ab
    role: context
  - path: reviews/structured/20261214T045650Z-pexophagy-atg36-adaptor/review.md
    sha256: a58de24ac1981122a6dc34820331a9e111ebaa1c5fc59c9e9b7be61c14c33be8
    role: context
  - path: reviews/structured/20261214T045650Z-pexophagy-atg36-adaptor/review.yaml
    sha256: 175d99e971fd0eadf63342db1e0b0a8c2da8709ddb5e7ccf5ec7e46181337437
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_autophagy_trait.py
    sha256: e9d60ed8f467d30eb3b1e391f76dc48a6fe6379ff98fdb17bc8f004be9862151
    role: context
  - path: scripts/add_pexophagy_trait.py
    sha256: 0cfd1750d2e0840c70e8351b5067769b0e38b432a30d792d951cacad6a17a147
    role: context
  - path: scripts/add_ribophagy_trait.py
    sha256: f69f39f6387ba7ff4aae412a40d809eacfbdcf68d90c9b90fef1083295151eb7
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
  - path: tests/test_add_autophagy_trait.py
    sha256: 26c68cab4cefb548ef8d80924c5e622673dd6d2033a7675c28087014a1dd6527
    role: context
  - path: tests/test_add_pexophagy_trait.py
    sha256: 1ef958c26976fc0912caa07891b5620d1be48582bdc7d8bbc8810f0a6d102a45
    role: context
  - path: tests/test_add_ribophagy_trait.py
    sha256: 2eb9c3677a642c3527a96ed0f4118c604c2e24b5adb66c503ebe8b3af44279fb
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
  path: data/traits/physiology/pexophagy.yaml
  target_id: traitmech:000640
  label: pexophagy
  ownership_note: Check how the exportomer limits phosphorylation of Atg36 and how
    Atg11 affects processing. Preserve the existing cargo adaptor graph.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained UniProt audit checked the merged inventory with 621 uses
    and no findings. An offline comparison verified both yeast entries against the
    archived responses.
  target_ids:
  - traitmech:000640
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000640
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
  - traitmech:000640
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
  - traitmech:000640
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
  - traitmech:000640
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 365 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000640
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_pexophagy_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000640
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000640
  command: just validate-strict data/traits/physiology/pexophagy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The single canonical yeast example remains unchanged.
  target_ids:
  - traitmech:000640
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
  - traitmech:000640
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed strict, snippet, grounding, taxon coverage, discussion
    and graph checks. The new graph has six connected nodes and six edges. The earlier
    four-node graph is unchanged.
  target_ids:
  - traitmech:000640
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified eleven excerpts against archived article text. Checked Figures
    1 and 7 in Motley et al., Figures 1, 3 and 4 and Figure 3 supplement 2 in Yu et
    al., the relevant strain rows, protein records and ontology entries.
  target_ids:
  - traitmech:000640
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Verified the page, data projection, discussion entry, exactness report
    and graph reports. Atg36 has a reviewed label and Atg11 has a family identifier.
    The trait page shows the discussion rationale and excerpts. The data projection
    also preserves the discussion source notes. Changes to the priority table were
    confined to pexophagy.
  target_ids:
  - traitmech:000640
  command: .venv/bin/python $REVIEW_WORK/verify_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed. The source audit retained two earlier licensing
    warnings.
  target_ids:
  - traitmech:000640
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 120 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000640
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-proteins
  name: local proteins
  status: passed
  required: true
  summary: Applied the maintained resolver to the two archived entries. The new rows
    match P46983 and Q12527. The earlier uses of Q12527 now report three files instead
    of two. All other fields on existing rows were preserved.
  target_ids:
  - traitmech:000640
  command: .venv/bin/python $REVIEW_WORK/local_protein.py --apply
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
  - traitmech:000640
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Pexophagy keeps the same priority action. Its score changes
    from 15 to 6 as two internally connected graphs replace the single three-edge
    graph.
  target_ids:
  - traitmech:000640
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/pexophagy.yaml
  locator: Pexophagy in budding yeast
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: The new branch distinguishes the ATPase effect on phosphorylation from
    an Atg11 requirement for efficient reporter processing. The original cargo adaptor
    graph and canonical strain example are unchanged.
  snapshot_sha256: 31334d65adc908e11056582203e584b9e0e41abe0a605cc258a03a53cdf22013
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261214T045650Z-pexophagy-atg36-adaptor/review.yaml
  locator: Atg36 cargo adaptor
  accessed_at: '2026-12-27T02:42:01Z'
  support: context_only
  summary: The previous assessment connects cargo recognition with selective turnover
    and records the boundaries of the other receptor and delivery routes.
  snapshot_sha256: 175d99e971fd0eadf63342db1e0b0a8c2da8709ddb5e7ccf5ec7e46181337437
- evidence_id: kinase
  kind: primary_source
  reference: doi:10.7554/elife.74531
  locator: Figure 3F–G and caption on pages 6–7
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: The Pex1/6 complex reduced Atg36 labeling. Cdc48 showed a much smaller
    effect. The effect was selective for Atg36 when Hrr25 had two substrates in the
    same reaction.
  snapshot_sha256: 4febd2195eb7451e84f93f3514694fad1a2975611a9a36128049a3b262ae641d
- evidence_id: control
  kind: primary_source
  reference: source:pexoph-yu2022fig3supp2:original
  locator: Figure 3 supplement 2A–E
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: The kinase-inactive control lacked the time-dependent Atg36 signal. The
    two active ATPase controls had comparable basal activity. Atg19 labeling persisted.
  snapshot_sha256: ca4799257b343782cc10dd233f38cddb4cf3234cabd172141c57215e28f48afd
- evidence_id: receptor
  kind: primary_source
  reference: doi:10.7554/elife.74531
  locator: Figure 1A–D, page 3
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: Phosphatase and Hrr25 depletion distinguished receptor phosphorylation
    from a nonspecific shift. The Walker B and deletion groups showed more reporter
    cleavage than wild type.
  snapshot_sha256: 4febd2195eb7451e84f93f3514694fad1a2975611a9a36128049a3b262ae641d
- evidence_id: scaffold
  kind: primary_source
  reference: doi:10.7554/elife.74531
  locator: Figure 4B–C, page 9
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: The shortened receptor still showed a shifted band without Atg11, but the
    reporter processing signal fell. Restored contact through Pex6 reduced both signals
    in the presence of Atg11.
  snapshot_sha256: 4febd2195eb7451e84f93f3514694fad1a2975611a9a36128049a3b262ae641d
- evidence_id: strains
  kind: primary_source
  reference: source:pexoph-yu2022strains:original
  locator: Supplementary File 1, rows for Figures 1C, 1D and 4C
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: VDY5863 and VDY5864 share the Pex1 degron background. The latter lacks
    Atg11. Figure 4C identifies the truncation as N-terminal. VDY5859 serves as the
    comparator in both 1D and 4C.
  snapshot_sha256: 66f523b5a9c77c452ee40fea416ec8f277409a67e294e792ab226c46f4ad9c43
- evidence_id: limits
  kind: primary_source
  reference: doi:10.7554/elife.74531
  locator: Results, Figures 3 and 4 and Discussion
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: The authors also report that cytosolic phosphorylation could occur despite
    defective reporter processing. They leave competition, conformation and residence
    at the membrane open.
  snapshot_sha256: e1034833ee04482b7d8792a23109bba453bf4cb33f55e47cc5ca73b73edfebb6
- evidence_id: interaction
  kind: primary_source
  reference: doi:10.1038/emboj.2012.151
  locator: Figure 7A–D on page 2861
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: The signal for Atg11 in tagged Atg36 isolates exceeded the negative control
    under starvation. Proximity to peroxisomes was measured separately in cells blocked
    in autophagosome formation.
  snapshot_sha256: 66994f9383c0fd73a054db1c0c49a8a83af976dbade12fa58ac419404f6b349e
- evidence_id: cargo
  kind: primary_source
  reference: doi:10.1038/emboj.2012.151
  locator: Figure 1A–E on page 2855
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: The blots and localization panels follow membrane and matrix reporters.
    The vacuolar protease comparison separates delivery from degradation.
  snapshot_sha256: 66994f9383c0fd73a054db1c0c49a8a83af976dbade12fa58ac419404f6b349e
- evidence_id: proximity
  kind: primary_source
  reference: doi:10.1038/emboj.2012.151
  locator: Results for Figure 7
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: More than 65% of cells with Atg36 showed close proximity or colocalization
    in the blocked background. The figure fell below 15% without Atg36.
  snapshot_sha256: 6b4724fda364e2737674545e03bd53c6a1a3c783ba9b9359f138e221e1accc30
- evidence_id: atg36
  kind: database
  reference: source:uniprot:P46983-json
  locator: P46983
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: Reviewed Atg36 reference for YJL185C. Verified the two versions, proteome,
    taxon, sequence checksum and length. Checked family and domain cross-references.
  snapshot_sha256: 219f69314e13f2e10db7e7e6d0e7600b383e567ed4d4e2027ec2572c1b5992e0
- evidence_id: atg11
  kind: database
  reference: source:uniprot:Q12527-json
  locator: Q12527
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: Reviewed Atg11 reference for YPR049C. Verified the two versions, proteome,
    taxon, sequence checksum and length. Distinguished the family from individual
    domains.
  snapshot_sha256: 4d46308a4cf3f92b058240629640e559e8ebb5f80f9bd133d62c8ec10c0a48d7
- evidence_id: family
  kind: database
  reference: source:interpro:IPR040040-json
  locator: IPR040040
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: Checked the Atg11 family name, accession and entry type against the reviewed
    protein record.
  snapshot_sha256: b42504315ac4ada43608ff13b6cab99587d03219f1ae9314449949a502546d63
- evidence_id: process
  kind: database
  reference: source:ols:GO0000425-json
  locator: GO0000425
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: Checked the active pexophagy process label against the archived GO release.
  snapshot_sha256: 64981218ab58852ef995e9e785b49e560e124711d8b716062e01b289f1a9f9ba
- evidence_id: terms
  kind: authority
  reference: GO
  locator: GO:0016887, GO:0006468 and GO:0000425
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: The activity and two processes match active terms in the local release.
    The organismal phenotype retains its own identifier.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: roles
  kind: authority
  reference: RO
  locator: RO:0002212, RO:0002213 and RO:0004032
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: The process relationships have opposite signs. The Atg11 relationship expresses
    a positive contribution without specifying which step the scaffold executes.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: relations
  kind: authority
  reference: mappings/predicate_grounding.tsv
  locator: Confers and regulatory predicates
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: The signed regulation predicates apply to processes. The process confers
    the phenotype.
  snapshot_sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
- evidence_id: proposal
  kind: authority
  reference: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
  locator: METPO:2007700
  accessed_at: '2026-12-27T02:42:01Z'
  support: supports
  summary: The local proposal defines confers. The exactness report cannot resolve
    this proposed term against the upstream release.
  snapshot_sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
assessments:
- assessment_id: identity
  area: identity
  topic: What outcome establishes pexophagy?
  outcome: supported
  summary: The matrix and membrane reporters together support selective vacuolar turnover
    of peroxisomal cargo. Atg11 proximity alone would leave the fate of the cargo
    open.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - record
  - prior
  - cargo
  - proximity
- assessment_id: specificity
  area: scope
  topic: Does the ATPase suppress all kinase activity?
  outcome: supported
  summary: In the same reaction Hrr25 still labeled Atg19. Cdc48 retained substantial
    basal ATP hydrolysis but showed little inhibition of labeling of Atg36. The effect
    is specific to this tested combination.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - kinase
  - control
- assessment_id: direction
  area: graph
  topic: Which way does the exportomer act?
  outcome: supported
  summary: Wild-type Pex1/6 lowered phosphorylation in the purified comparison. Loss
    of ATPase function in the cellular comparison increased both the modified receptor
    signal and reporter cleavage. These effects establish the inhibitory sign.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - kinase
  - control
  - receptor
- assessment_id: coupling
  area: graph
  topic: Is phosphorylation enough for turnover?
  outcome: supported
  summary: Loss of Atg11 reduced the increase in cleavage while a shifted Atg36 band
    remained visible. The separate cytosolic comparison gives a second reason to distinguish
    activation from processing.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - scaffold
  - strains
  - limits
- assessment_id: contact
  area: consistency
  topic: How directly was the scaffold observed?
  outcome: supported
  summary: Copurification with a negative control supports association. Proximity
    was measured in cells lacking Atg1. Neither readout measures the affinity of two
    purified partners or the order of binding.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - interaction
  - proximity
  - strains
- assessment_id: grounding
  area: grounding
  topic: What do the protein entries represent?
  outcome: supported
  summary: Both reviewed S288c proteins are reference examples for the yeast machinery.
    The canonical strain is a BY4741 derivative. Atg11 has a matching family entry.
    Atg36 retains a reviewed label because a whole-protein family link was unavailable
    in its archived cross-references.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - atg36
  - atg11
  - family
  - strains
- assessment_id: endpoints
  area: graph
  topic: How do the regulatory effects reach the phenotype?
  outcome: supported
  summary: An inhibitory effect on phosphorylation and a positive relation from phosphorylation
    to turnover describe different steps. Atg11 separately promotes efficient processing.
    The represented macroautophagic process confers the broader phenotype in this
    yeast.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - roles
  - terms
  - relations
  - proposal
  - process
  - receptor
  - scaffold
  - cargo
- assessment_id: trace
  area: provenance
  topic: Which comparisons were checked against the underlying studies?
  outcome: supported
  summary: Eleven excerpts were matched to archived paragraphs. The source inventory
    records the original figures, strain rows and biochemical controls. Conclusions
    drawn from text alone retain their own limits.
  target_ids:
  - traitmech:000640
  evidence_ids:
  - record
  - prior
  - strains
  - control
  - limits
findings: []
actions: []
links:
- research/pexophagy-control-sources-2026-12-27.json
- research/pexophagy-control-research-2026-12-27.md
- history/records/pexophagy/2026-12-27T023546Z-codex-578e75.yaml
- reviews/structured/20261214T045650Z-pexophagy-atg36-adaptor/review.yaml
limitations:
- Laboratory yeast strains, with S288c protein references. The experiments use tagged
  reporters and engineered comparisons. Individual stock sequences remain unverified.
- The numerical inhibition estimate comes from the authors. The reporter comparison
  uses plotted means and direction of effect. The individual raw measurements and
  Figure 1 supplement 1A and Figure 3 supplement 1E images were outside this inspection.
- A soluble phosphorylation assay cannot establish the physical route of inhibition
  at a membrane. The Atg11 microscopy uses cells blocked in autophagosome formation.
  No site assignment or order of binding is inferred.
- Pex11-GFP cleavage is a cargo readout. The evidence for delivery and degradation
  also includes a separate matrix reporter and vacuolar protease controls.
tags:
- microbiology
- autophagy
- proteins
```
