# Proton export and calcite deposition in coccoliths

- Review: 20261227T234244Z-coccolith-calcite-and-intracellular-ph
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T23:30:35Z
- Finished UTC: 2026-12-27T23:42:44Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Coccolithus braarudii accumulates new calcite after external plates are removed. Activation of outward proton current raises intracellular pH. Two brief perturbations that acidify the cells slow calcification. Acclimation at lower seawater pH reduces outward current in a separate comparison.

## Scope And Provenance

Review all eight nodes and seven edges of biomineral_coccolith_calcite, its protein reference and the added PLY 182G example.

Selection: The previous graph addresses silica production. The coccolith studies independently support formation of a different mineral in another algal lineage.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6d3b8973303eef65f363f721e5a421131ed37dc5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000690 | data/traits/physiology/biomineralization.yaml | maintained | biomineralization |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000690 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000690 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000690 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000690 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000690 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000690 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000690 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000690 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000690 | The UniProt audit reported no findings for 643 uses. |
| ground nodes | passed | True | traitmech:000690 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000690 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000690 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000690 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000690 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000690 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000690 | The exported discussion data is unchanged. |
| validate history | passed | True | traitmech:000690 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000690 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000690 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000690 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000690 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000690 | All 437 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000690 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000690 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000690 | All 982 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000690 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000690 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | traitmech:000690 | Two parsers independently checked nine excerpts in the XML of three articles. Visual checks covered Taylor Figures 6 and S7 and Kottmeier Figure 3. |
| rendered | passed | True | traitmech:000690 | All eight nodes form one component. Seven edges, eight edge excerpts and the protein example are present in the page. The silica graph is unchanged. This check inspected HTML and graph data without testing the interactive controls. |
| taxonomy | passed | True | traitmech:000690 | All 982 examples resolve. The 88 label differences elsewhere are unchanged. The added example resolves to Coccolithus braarudii. The separate protein example belongs to Emiliania huxleyi. |
| qc | passed | True | traitmech:000690 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000690 | All 136 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000690 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000690 | Only the biomineralization row changed. The additional edges remove its thin graph penalty and the action is now CURATE_ROOT. Both versions propose the same 20 pH and salinity combinations and fail the same two assertions. |

## Scientific And Domain Assessments

### What qualifies as mineral formation?

identity: supported. Targets: traitmech:000690.

The alga makes new calcite in the cell. A change in birefringence after external plate removal supplies evidence beyond the presence of mineral on a cell surface. The existing diatom graph addresses a separate product.

### Which evidence supports proton export?

graph: supported. Targets: traitmech:000690.

Expression of both channel constructs and the native electrical response support a family contribution. The faster kinetics in the expression system and the presence of more than one homolog limit assignment of the native current.

### How does acclimation affect outward current?

graph: supported. Targets: traitmech:000690.

The common recording solution separates the prior seawater treatment from an immediate change in the bath. Mean outward current decreases. The measurements do not establish which isoform changed or a transcriptional cause.

### How does proton movement affect pH?

graph: supported. Targets: traitmech:000690.

Simultaneous current and pH measurements show reversible alkalinization. The inward chloride control strengthens the link. The proposed bicarbonate-associated acid load gives context without identifying the path out of the vesicle.

### What connects intracellular pH to calcification?

graph: supported. Targets: traitmech:000690.

A brief decrease in external pH and an ammonium pulse at constant external pH both precede slower calcification. The contrasting timing of acidification argues for recording the shared pH change. The two treatments could have indirect effects.

### Can the slopes and accumulated amounts be compared directly?

quantity: supported. Targets: traitmech:000690.

The reported reductions of 69% and 67% leave about 31% and 33% of the initial rates in the middle interval. Near recovery of the final slopes can coexist with a deficit in the accumulated amount. The optical proxy does not measure secretion separately.

### Does the percentage establish the number of cells without current?

evidence: supported. Targets: traitmech:000690.

The Results group greatly reduced and undetectable currents together. The Figure 3D threshold and sample of 18 do not yield an integer count from the reported 52.9%. The graph uses the mean comparison in Figure 3C.

### Why does deposition lead to the broader phenotype?

graph: supported. Targets: traitmech:000690.

Building calcite scales realizes coccolith production. The existing parent relation identifies this phenotype as biomineralization. It requires neither a fully intact external covering nor transfer of the channel mechanism to diatoms.

### Do the terms match the observations?

grounding: supported. Targets: traitmech:000690.

The seawater comparison remains above pH 7. The graph uses the response to pH term without labeling the water acidic. It distinguishes cellular acidification and pH control, and preserves the label for intracellular coccolith calcification. The two negative edges connect processes.

### Which organism provided each observation?

provenance: supported. Targets: traitmech:000690.

The example and native recordings refer to C. braarudii. The EhHv1 example is a separate reference for channel function. The two example taxa and all nine excerpts can be traced from the rendered page to their sources.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/biomineralization.yaml; Definition, two canonical examples and the calcite graph | supports | The record distinguishes two minerals, two physiological settings and the algal phenotype that specializes the parent trait. |
| previous | reviews/structured/20261219T175650Z-biomineralization-diatom-wall/review.yaml; Sin1 and silica deposition | supports | The earlier comparison concerns silica formation in a diatom. It leaves other mineral examples open. |
| child | data/traits/physiology/coccolith_production.yaml; Coccolith production and its parent trait | supports | The existing subtype supplies the parent relation, the PLY 182G strain history and the protein reference. The source checks for the new graph are separate. |
| channel | https://doi.org/10.1371/journal.pbio.1001085; Methods and Results, Figures 4 and 5 | supports | The two cloned channels produced voltage-dependent outward current in HEK293 cells. Native current activation raised intracellular pH. An inward chloride current had no significant effect in the control. |
| rates | https://doi.org/10.1371/journal.pbio.1001085; Page 10, Figure 6A and B | supports | The traces measure accumulated calcite. The bars show the rates relative to each initial rate. The slopes recover later even though the accumulated amounts remain lower than in controls. |
| timing | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3119654/supplementaryFiles; Supplementary Figure S7, both traces | supports | The low external pH interval coincides with the fall in intracellular pH. Ammonium addition raises intracellular pH and removal causes a fall below baseline. |
| proxy | https://doi.org/10.1371/journal.pbio.1001085; Results and captions for Figures 6, S6 and S7 | supports | Residual internal plates account for the initial signal. New calcite increases the birefringence. The interval slopes show a similar transient reduction after two different treatments. |
| acclimation | https://doi.org/10.1073/pnas.2118009119; Page 5, Figure 3B–E and accompanying text | supports | At the same recording pH the group acclimated at pH 7.55 showed smaller outward currents. Reversal potentials support protons as the main charge carrier. HV1 and HV2 expression showed no significant difference in the acclimation comparison. |
| strain | https://doi.org/10.1073/pnas.2118009119; Introduction and Methods, cultures and pH acclimation | supports | The authors give PLY182g and both organism names. They identify the site of mineral formation as an intracellular vesicle and distinguish the acclimation and recording conditions. |
| mineral | https://doi.org/10.1038/ncomms11228; Introduction, first paragraph | supports | The component mineral in these scales is calcite. This identifies the product and supports the broader trait classification. |
| protein | UniProtKB:A0A0D3IF35; Entry 8, sequence 1, taxon, cross-references and proteome | supports | The unreviewed reference is a 339-residue CCMP1516 protein in UP000013827 with a match to InterPro family IPR031846. Its existence is predicted. |
| locus | NCBIGene:17255936; Gene symbol, locus and cross-reference | supports | HVCN1 and EMIHUDRAFT_631975 link the reference to the locus reported by Taylor et al. The symbol comes from the gene record and the article. |
| taxon | NCBITaxon:221442; Scientific name in the archived taxonomy entry | supports | The species name matches the PLY 182G example. No strain genome assignment follows. |
| go | GO; GO:1902600, GO:0051453, GO:0051452, GO:0071467 and GO:0031215 | supports | The first four terms cover proton transport, intracellular pH regulation, reduction of intracellular pH and cellular response to pH. The process labels supply direction and context. Shell calcification has an animal developmental scope. |
| ro | RO; RO:0002305 and RO:0002326 | supports | The first relation connects an earlier process to a decrease in another. The contributory relations leave other routes open. |
| trace | research/biomineralization-carbonate-ph-sources-2026-12-27.json; Article locations and reference metadata | supports | The source file identifies the nine excerpts, archived representations, channel locus, comparisons and limitations. |
| render | pages/traits/physiology/biomineralization.html; Graphs, examples and evidence list | supports | The page preserves the earlier silica graph and displays the eight new nodes and seven edges with the channel evidence. |

## Limits And Additional Notes

- This is a self-review of archived evidence. Visual checks covered Taylor Figures 6 and S7 and Kottmeier Figure 3. No original measurements were digitized.
- Channel expression, native voltage recordings, acclimation and acute pH perturbations are separate comparisons. Vesicle pH, exclusive mediation and isoform necessity remain unresolved.
- The two species serve distinct evidentiary roles. The new graph has no exact protein taxon match to a canonical example. Its family-level interpretation preserves this distinction.
- The offline product check skipped 122 entries without adapters. Two optional priority tests failed on the parent and source revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T234244Z-coccolith-calcite-and-intracellular-ph
kind: record
repository: CultureBotAI/TraitMech
title: Proton export and calcite deposition in coccoliths
started_at: '2026-12-27T23:30:35Z'
finished_at: '2026-12-27T23:42:44Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator reread the primary evidence, compared individual
    figures and verified the committed record, generated page and source locations.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Coccolithus braarudii accumulates new calcite after external plates are removed.
  Activation of outward proton current raises intracellular pH. Two brief perturbations
  that acidify the cells slow calcification. Acclimation at lower seawater pH reduces
  outward current in a separate comparison.
scope:
  description: Review all eight nodes and seven edges of biomineral_coccolith_calcite,
    its protein reference and the added PLY 182G example.
  selection: The previous graph addresses silica production. The coccolith studies
    independently support formation of a different mineral in another algal lineage.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000690
  exclusions:
  - target: biomineral_sin1_silica_deposition
    reason: The diatom graph is unchanged. This review verified preservation of its
      record and rendered content.
source:
  git_revision: 6d3b8973303eef65f363f721e5a421131ed37dc5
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
    sha256: b29aa461823cd0214d617f93036fa9ad48720c366dd69819846ffbcd012ddda3
    role: context
  - path: app/dashboard/priority.json
    sha256: a518d7736ddf1a1f0f36d3221cc1506ec46d68fadc73147a42addbb1f6fd8254
    role: context
  - path: app/discussions/data.js
    sha256: db55dc08a06d6b7b094c8947508e383d3257c91e761125cd81a4e617ba19b8d8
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
    sha256: 55004c96fb90a774106b2615f561316e45593591332d7f9e1d823c0b63baab58
    role: context
  - path: data/traits/physiology/biomineralization.yaml
    sha256: a60372b36125c85f1c23c3a2724567da28035f5a7b5bb6955965b5e40f8aeda6
    role: target
  - path: data/traits/physiology/coccolith_production.yaml
    sha256: e1c0d3ebbd463de9f16df4319b925b5fe86a19c5093e6f6572626b2a2b247a58
    role: context
  - path: data/traits/physiology/diatom_frustule_production.yaml
    sha256: e46224bc71295f86acd5ea2d8057e52e45e3aeffcd08a319cf10615399d736e8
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
  - path: history/records/biomineralization/2026-10-10T080728Z-codex-a8dd97.yaml
    sha256: 8ff588159cfe8945de5ed8425591ec8ab03056734fca186552863ad0c15de9c2
    role: context
  - path: history/records/biomineralization/2026-12-16T042410Z-codex-f53275.yaml
    sha256: d0cebe5e49b8e0d49b7e3b0c9558bb2218a57b1beae51ff962b3b8813a529433
    role: context
  - path: history/records/biomineralization/2026-12-19T165457Z-codex-bd0e21.yaml
    sha256: 52566f7b43acf176e645d65a4a0956e0bd921201c15393c46f1c981a5daf552c
    role: context
  - path: history/records/biomineralization/2026-12-27T233545Z-codex-08b65e.yaml
    sha256: 4d0555372787b2c801226bb4f59db9997aaa8d9cd468a1d04e190baed98077b2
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
    sha256: 33e4b6c39f3cd8d6d3e4f38063289b22bc51a2d226e5b5c01f659751851ada59
    role: context
  - path: pages/category/ecology.html
    sha256: 03912779b3a2e1abb33d0ac505db44a8c660a6681f6a7c48c615ac454573963c
    role: context
  - path: pages/category/environment.html
    sha256: 0cc60ff6db353e7e105ec14e0c4cf3133ec49b70c33829a159ae0a4d429ba564
    role: context
  - path: pages/category/genomics.html
    sha256: 005d2c9a8f3db4c9b1e9a012d51a2127eee96fee25a7ada659c679999d2e90bd
    role: context
  - path: pages/category/metabolism.html
    sha256: a191a33fc3b03ad3254b87864e0a917faf685650d44bc9f8f475dbf02b8bd6ba
    role: context
  - path: pages/category/morphology.html
    sha256: fe2e9b60097a7639afbb7d75d1b0405ee16e7c267af4ae0186c95d37819fef57
    role: context
  - path: pages/category/observation.html
    sha256: 60350f71dabf38ec4e18e62acfbe31b100247875a07de994627ee24370c3406b
    role: context
  - path: pages/category/other.html
    sha256: a03b49016c5a50f1cec4776775665bafc4580b8bdc2d78ff3cc596618eca3481
    role: context
  - path: pages/category/physiology.html
    sha256: 7e9c63745429843e2aa9c39de373595131acca516c93eba103c35403d5793eaa
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 38497c56fd4e33838078fac5d31a9ffb5dfa2a82faaeb395d052fe7f8b011279
    role: context
  - path: pages/category/upper.html
    sha256: 5a9b627cefb2b4adbe7fc7786568088185e12e2f6f5c8576f33425baa7486aae
    role: context
  - path: pages/data/traits.json
    sha256: 4b2226ffbae2aef47ff71b76a1f80433513918dd0a42a95f3add14c1fa3034e1
    role: context
  - path: pages/graph.html
    sha256: 03cd1f99a1947a72119d844b7bedaa80059d03227861a2b0a0474c1e65d68615
    role: context
  - path: pages/index.html
    sha256: 3458055c389caafed1ddf9fb6c7356b2adb3478d548bb57382978d6214429c11
    role: context
  - path: pages/map.html
    sha256: 10052fa92513ee544b60f2ba0aee324dd1d5e758b6761fd84ea36d46b0744900
    role: context
  - path: pages/sequence-map.html
    sha256: a70c66a834d0d67ab4bff25b939773e6eb5ddb09419808402aa413cde8507b68
    role: context
  - path: pages/traits/physiology/biomineralization.html
    sha256: f17c77c380b8e6866fd654fe209d3a9bceba6e5f77e4ac7e61c737bebb450251
    role: context
  - path: pages/umap.html
    sha256: 1df12ab957d20cb3d8cfdc80a419992f4a702b4229193373f00b8b7095229d12
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: bcb9945d28994248750d6fd43356ed44ea695a82c39b5021fe75ca12c1fa46bc
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 2fc6f59a01fbfdec14dc661515fdffaa81f9e85f371f49cc959ada28bcfd8873
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 2403035d069a3d259025ceb9177644917e59904d14b2d70687915b0c8768d538
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 32b368a62f258a791f20754c2f77195fc66c499b0b48b25efc593ec6a5af7724
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 41a428bfaa228f2238b3930c765ea98029585faa110a237dda370b7280490249
    role: context
  - path: research/biomineralization-carbonate-ph-research-2026-12-27.md
    sha256: d24f6cd951f11562410d561a5b8cc0551066279fd564ade32d5b0fe6705fa748
    role: context
  - path: research/biomineralization-carbonate-ph-sources-2026-12-27.json
    sha256: 34d04bbf1b022db761acc1fd6c5a48f12e4d69e7de96b69db3f4b3da255605f3
    role: context
  - path: research/biomineralization-causal-research-2026-12-15.md
    sha256: 8a988340b47c79bdd058e17d5d7dbb3b0b79ee95ab1350a809461d0f1f42e8a4
    role: context
  - path: research/biomineralization-causal-research-2026-12-19.md
    sha256: 37e39c055a6e32118ac5d967ff377c09785671ec495e5ba66e6e86f30352b48a
    role: context
  - path: research/biomineralization-causal-sources-2026-12-15.json
    sha256: 433e80a3366c62237aa39bfdac07453712a3e8d6ce38661ef2a222d5322b8882
    role: context
  - path: research/biomineralization-causal-sources-2026-12-19.json
    sha256: 49e5778f94e25b3e12b8159efe224c9f0f19d3b8936dff7e16f055efe71f3a92
    role: context
  - path: research/coccolith_production-causal-research-2026-12-15.md
    sha256: f0720d3ba993ebc588e7ecf084e0a7f884b69de86e5825b13c1ac8caea54378a
    role: context
  - path: research/coccolith_production-causal-sources-2026-12-15.json
    sha256: 60a7ea7b998940505c9c506d7f48d7b91d4a855b5c908f84d217468bafaf4aaf
    role: context
  - path: research/diatom_frustule_production-causal-research-2026-12-19.md
    sha256: 61a86109cb474473f5b5b2e6235eebe8e7c80cc9769ae5f13e08ac3af88ab632
    role: context
  - path: research/diatom_frustule_production-causal-sources-2026-12-19.json
    sha256: eac0f3636c22ac7554d1a47c3fd8cb03eafea08617436ff948715aa5b37f38b2
    role: context
  - path: reviews/structured/20261216T041504Z-coccolith-hv1-ph-calcification/review.md
    sha256: 62ad44068520e23edcc746a21e280ee640648339ae0e9474d2a5bf276a763738
    role: context
  - path: reviews/structured/20261216T041504Z-coccolith-hv1-ph-calcification/review.yaml
    sha256: 4438f6a7e719be7cc6a11c9effceadf53fe8e530808b4419a3f4164f76338a1c
    role: context
  - path: reviews/structured/20261216T052638Z-microbial-biomineralization-sin1/review.md
    sha256: ae15a6b8dcd56b15683f0d138320e939fd02461e21dfbfed188fdd84069f338f
    role: context
  - path: reviews/structured/20261216T052638Z-microbial-biomineralization-sin1/review.yaml
    sha256: de1e021c3451902007604dc762dc1fe5b1b3e28416d359edee5247e51aad714a
    role: context
  - path: reviews/structured/20261219T164529Z-diatom-frustule-silica-and-valve-bridges/review.yaml
    sha256: 200b18872fc523606cd03ddb06e1a4fc8e8d9d700ae6d0f5f19594da24b355b4
    role: context
  - path: reviews/structured/20261219T175650Z-biomineralization-diatom-wall/review.md
    sha256: 0206d6997dfc1ba734b6fc20ac216a78c544759338f9d12abecfde9d5c8ff4cb
    role: context
  - path: reviews/structured/20261219T175650Z-biomineralization-diatom-wall/review.yaml
    sha256: b28641d60c8bbe25a8d41bff72846df3697e01bec1ae77283cbca572b95f9723
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_biomineralization_trait.py
    sha256: aa79240cfb2d4b371520b27b130ff6e2f6f450d6ef3845b6aae751e98aa0c63e
    role: context
  - path: scripts/add_coccolith_production_trait.py
    sha256: 3cc44a1aa92ecaa24b442393b6934b33b4ca9392611ce09b18440085045bdcb0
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
  - path: tests/test_add_biomineralization_trait.py
    sha256: b0a3d43e59a5c5e7805c83e7282704aedfbb9dae22c7f2f01938c406deffe9af
    role: context
  - path: tests/test_add_coccolith_production_trait.py
    sha256: d328ff8709e963bd271241a39fe46d44fbabcc0698e35f0b08cfe8bbe14766d8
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
  target_id: traitmech:000690
  path: data/traits/physiology/biomineralization.yaml
  label: biomineralization
  ownership_note: Assess proton export, intracellular pH and carbonate mineral production.
    Keep organism, protein, assay and mineral identity explicit and verify that the
    existing silica route remains intact.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 643 uses.
  target_ids:
  - traitmech:000690
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The exported discussion data is unchanged.
  target_ids:
  - traitmech:000690
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000690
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
  - traitmech:000690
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
  - traitmech:000690
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000690
  command: just validate data/traits/physiology/biomineralization.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000690
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 437 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000690
  command: uv run --offline pytest -q --tb=short tests/test_add_biomineralization_trait.py
    tests/test_add_coccolith_production_trait.py tests/test_discussions_deep_links.py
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
  - traitmech:000690
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000690
  command: just validate-strict data/traits/physiology/biomineralization.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 982 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000690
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
  - traitmech:000690
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed graph, coverage, predicate, discussion and excerpt
    checks. Validation rejected the deletion of a subject, predicate or evidence reference
    and the use of an invalid scope.
  target_ids:
  - traitmech:000690
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Two parsers independently checked nine excerpts in the XML of three articles.
    Visual checks covered Taylor Figures 6 and S7 and Kottmeier Figure 3.
  target_ids:
  - traitmech:000690
  command: Compare retained and new excerpts with local primary sources and independently
    parse the article
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All eight nodes form one component. Seven edges, eight edge excerpts and
    the protein example are present in the page. The silica graph is unchanged. This
    check inspected HTML and graph data without testing the interactive controls.
  target_ids:
  - traitmech:000690
  command: Compare the rendered graphs and read every evidence entry in the algal
    graph
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 982 examples resolve. The 88 label differences elsewhere are unchanged.
    The added example resolves to Coccolithus braarudii. The separate protein example
    belongs to Emiliania huxleyi.
  target_ids:
  - traitmech:000690
  command: Resolve the complete example list against the pinned local taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000690
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 136 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000690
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
  - traitmech:000690
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the biomineralization row changed. The additional edges remove its
    thin graph penalty and the action is now CURATE_ROOT. Both versions propose the
    same 20 pH and salinity combinations and fail the same two assertions.
  target_ids:
  - traitmech:000690
  command: Compare the two priority tables and run the two failed assertions on both
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/biomineralization.yaml
  locator: Definition, two canonical examples and the calcite graph
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The record distinguishes two minerals, two physiological settings and the
    algal phenotype that specializes the parent trait.
  snapshot_sha256: a60372b36125c85f1c23c3a2724567da28035f5a7b5bb6955965b5e40f8aeda6
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261219T175650Z-biomineralization-diatom-wall/review.yaml
  locator: Sin1 and silica deposition
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The earlier comparison concerns silica formation in a diatom. It leaves
    other mineral examples open.
  snapshot_sha256: b28641d60c8bbe25a8d41bff72846df3697e01bec1ae77283cbca572b95f9723
- evidence_id: child
  kind: record_content
  reference: data/traits/physiology/coccolith_production.yaml
  locator: Coccolith production and its parent trait
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The existing subtype supplies the parent relation, the PLY 182G strain
    history and the protein reference. The source checks for the new graph are separate.
  snapshot_sha256: e1c0d3ebbd463de9f16df4319b925b5fe86a19c5093e6f6572626b2a2b247a58
- evidence_id: channel
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pbio.1001085
  locator: Methods and Results, Figures 4 and 5
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The two cloned channels produced voltage-dependent outward current in HEK293
    cells. Native current activation raised intracellular pH. An inward chloride current
    had no significant effect in the control.
  snapshot_sha256: f2ceaff7b00f465193e4751de5c8aac446e3499ffaa19d4c84fb57191d7978da
- evidence_id: rates
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pbio.1001085
  locator: Page 10, Figure 6A and B
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The traces measure accumulated calcite. The bars show the rates relative
    to each initial rate. The slopes recover later even though the accumulated amounts
    remain lower than in controls.
  snapshot_sha256: aabf259aa3480a7bae1984c7b971b4d92780d87a2817964ee97b9da6b18978d2
- evidence_id: timing
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3119654/supplementaryFiles
  locator: Supplementary Figure S7, both traces
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The low external pH interval coincides with the fall in intracellular pH.
    Ammonium addition raises intracellular pH and removal causes a fall below baseline.
  snapshot_sha256: 1f43ed47b0be15b4e0fa3aa402581daab96d1c462bb047eb4ab6e16d9868e8ec
- evidence_id: proxy
  kind: primary_source
  reference: https://doi.org/10.1371/journal.pbio.1001085
  locator: Results and captions for Figures 6, S6 and S7
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: Residual internal plates account for the initial signal. New calcite increases
    the birefringence. The interval slopes show a similar transient reduction after
    two different treatments.
  snapshot_sha256: f2ceaff7b00f465193e4751de5c8aac446e3499ffaa19d4c84fb57191d7978da
- evidence_id: acclimation
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.2118009119
  locator: Page 5, Figure 3B–E and accompanying text
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: At the same recording pH the group acclimated at pH 7.55 showed smaller
    outward currents. Reversal potentials support protons as the main charge carrier.
    HV1 and HV2 expression showed no significant difference in the acclimation comparison.
  snapshot_sha256: 3a95bb6ffa72f5cbea4f957a915012f7cd597c01000b100677d868515a9c8a78
- evidence_id: strain
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.2118009119
  locator: Introduction and Methods, cultures and pH acclimation
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The authors give PLY182g and both organism names. They identify the site
    of mineral formation as an intracellular vesicle and distinguish the acclimation
    and recording conditions.
  snapshot_sha256: 400cdfe62243b6779bc77c6f81120839bcef8fd54eebcb8acef05ea8346a862c
- evidence_id: mineral
  kind: primary_source
  reference: https://doi.org/10.1038/ncomms11228
  locator: Introduction, first paragraph
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The component mineral in these scales is calcite. This identifies the product
    and supports the broader trait classification.
  snapshot_sha256: 86aa41e328b3fc24b62eeb1a4ded969885426fb6adc2a794f7a809b95b58ccce
- evidence_id: protein
  kind: database
  reference: UniProtKB:A0A0D3IF35
  locator: Entry 8, sequence 1, taxon, cross-references and proteome
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The unreviewed reference is a 339-residue CCMP1516 protein in UP000013827
    with a match to InterPro family IPR031846. Its existence is predicted.
  snapshot_sha256: 464398778d3f2397b4a81046a6220fa64cf28d19ee6351b114157708e5cb3207
- evidence_id: locus
  kind: database
  reference: NCBIGene:17255936
  locator: Gene symbol, locus and cross-reference
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: HVCN1 and EMIHUDRAFT_631975 link the reference to the locus reported by
    Taylor et al. The symbol comes from the gene record and the article.
  snapshot_sha256: 29a12fb4cee744d10f4c1e657ba93b4d20b21dbef03d65c3e96bcc01f1b631c3
- evidence_id: taxon
  kind: database
  reference: NCBITaxon:221442
  locator: Scientific name in the archived taxonomy entry
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The species name matches the PLY 182G example. No strain genome assignment
    follows.
  snapshot_sha256: 2a8d1000964d04c940fc7e7872a8afca96183e2b4edd7fd13233280b24ee9d55
- evidence_id: go
  kind: database
  reference: GO
  locator: GO:1902600, GO:0051453, GO:0051452, GO:0071467 and GO:0031215
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The first four terms cover proton transport, intracellular pH regulation,
    reduction of intracellular pH and cellular response to pH. The process labels
    supply direction and context. Shell calcification has an animal developmental
    scope.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: ro
  kind: database
  reference: RO
  locator: RO:0002305 and RO:0002326
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The first relation connects an earlier process to a decrease in another.
    The contributory relations leave other routes open.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: trace
  kind: record_content
  reference: research/biomineralization-carbonate-ph-sources-2026-12-27.json
  locator: Article locations and reference metadata
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The source file identifies the nine excerpts, archived representations,
    channel locus, comparisons and limitations.
  snapshot_sha256: 34d04bbf1b022db761acc1fd6c5a48f12e4d69e7de96b69db3f4b3da255605f3
- evidence_id: render
  kind: record_content
  reference: pages/traits/physiology/biomineralization.html
  locator: Graphs, examples and evidence list
  accessed_at: '2026-12-27T23:42:44Z'
  support: supports
  summary: The page preserves the earlier silica graph and displays the eight new
    nodes and seven edges with the channel evidence.
  snapshot_sha256: f17c77c380b8e6866fd654fe209d3a9bceba6e5f77e4ac7e61c737bebb450251
assessments:
- assessment_id: identity
  area: identity
  topic: What qualifies as mineral formation?
  outcome: supported
  summary: The alga makes new calcite in the cell. A change in birefringence after
    external plate removal supplies evidence beyond the presence of mineral on a cell
    surface. The existing diatom graph addresses a separate product.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - record
  - previous
  - mineral
  - proxy
- assessment_id: protein-role
  area: graph
  topic: Which evidence supports proton export?
  outcome: supported
  summary: Expression of both channel constructs and the native electrical response
    support a family contribution. The faster kinetics in the expression system and
    the presence of more than one homolog limit assignment of the native current.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - protein
  - locus
  - channel
  - acclimation
- assessment_id: acclimation-effect
  area: graph
  topic: How does acclimation affect outward current?
  outcome: supported
  summary: The common recording solution separates the prior seawater treatment from
    an immediate change in the bath. Mean outward current decreases. The measurements
    do not establish which isoform changed or a transcriptional cause.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - strain
  - acclimation
- assessment_id: homeostasis
  area: graph
  topic: How does proton movement affect pH?
  outcome: supported
  summary: Simultaneous current and pH measurements show reversible alkalinization.
    The inward chloride control strengthens the link. The proposed bicarbonate-associated
    acid load gives context without identifying the path out of the vesicle.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - channel
  - strain
- assessment_id: acute
  area: graph
  topic: What connects intracellular pH to calcification?
  outcome: supported
  summary: A brief decrease in external pH and an ammonium pulse at constant external
    pH both precede slower calcification. The contrasting timing of acidification
    argues for recording the shared pH change. The two treatments could have indirect
    effects.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - rates
  - timing
  - proxy
- assessment_id: amount
  area: quantity
  topic: Can the slopes and accumulated amounts be compared directly?
  outcome: supported
  summary: The reported reductions of 69% and 67% leave about 31% and 33% of the initial
    rates in the middle interval. Near recovery of the final slopes can coexist with
    a deficit in the accumulated amount. The optical proxy does not measure secretion
    separately.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - proxy
  - rates
- assessment_id: sampling
  area: evidence
  topic: Does the percentage establish the number of cells without current?
  outcome: supported
  summary: The Results group greatly reduced and undetectable currents together. The
    Figure 3D threshold and sample of 18 do not yield an integer count from the reported
    52.9%. The graph uses the mean comparison in Figure 3C.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - acclimation
  - trace
- assessment_id: classification
  area: graph
  topic: Why does deposition lead to the broader phenotype?
  outcome: supported
  summary: Building calcite scales realizes coccolith production. The existing parent
    relation identifies this phenotype as biomineralization. It requires neither a
    fully intact external covering nor transfer of the channel mechanism to diatoms.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - record
  - child
  - mineral
  - strain
  - proxy
- assessment_id: identifiers
  area: grounding
  topic: Do the terms match the observations?
  outcome: supported
  summary: The seawater comparison remains above pH 7. The graph uses the response
    to pH term without labeling the water acidic. It distinguishes cellular acidification
    and pH control, and preserves the label for intracellular coccolith calcification.
    The two negative edges connect processes.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - go
  - ro
  - strain
- assessment_id: references
  area: provenance
  topic: Which organism provided each observation?
  outcome: supported
  summary: The example and native recordings refer to C. braarudii. The EhHv1 example
    is a separate reference for channel function. The two example taxa and all nine
    excerpts can be traced from the rendered page to their sources.
  target_ids:
  - traitmech:000690
  evidence_ids:
  - taxon
  - channel
  - locus
  - protein
  - trace
  - render
findings: []
actions: []
links:
- research/biomineralization-carbonate-ph-sources-2026-12-27.json
- research/biomineralization-carbonate-ph-research-2026-12-27.md
- history/records/biomineralization/2026-12-27T233545Z-codex-08b65e.yaml
- data/traits/physiology/coccolith_production.yaml
- research/coccolith_production-causal-sources-2026-12-15.json
- research/biomineralization-causal-sources-2026-12-15.json
- reviews/structured/20261219T175650Z-biomineralization-diatom-wall/review.yaml
- research/biomineralization-causal-research-2026-12-19.md
- research/coccolith_production-causal-research-2026-12-15.md
limitations:
- This is a self-review of archived evidence. Visual checks covered Taylor Figures
  6 and S7 and Kottmeier Figure 3. No original measurements were digitized.
- Channel expression, native voltage recordings, acclimation and acute pH perturbations
  are separate comparisons. Vesicle pH, exclusive mediation and isoform necessity
  remain unresolved.
- The two species serve distinct evidentiary roles. The new graph has no exact protein
  taxon match to a canonical example. Its family-level interpretation preserves this
  distinction.
- The offline product check skipped 122 entries without adapters. Two optional priority
  tests failed on the parent and source revisions.
tags:
- microbiology
- biomineralization
- coccoliths
```
