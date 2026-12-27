# How does a chytrid zoospore bring its axoneme inside?

- Review: 20261227T224735Z-chytrid-axoneme-withdrawal-routes
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T22:36:24Z
- Finished UTC: 2026-12-27T22:47:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Spizellomyces punctatus can reel in the axoneme, wrap the cilium around the cell, or lose the separate ciliary compartment. Sections show that the assembled core reaches the cytoplasm. The actin evidence concerns the fraction of cells that complete withdrawal by ten minutes. It leaves the force for each route open.

## Scope And Provenance

Review all nine nodes and eight edges, both record-level observations, the canonical strain, the protein example and the limits of the comparison with bacteria.

Selection: The bacterial filament record raised a question about the endpoint of inward movement. The related chytrid record had direct evidence for three routes and the internal structure that its graph did not yet describe.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 926777535c5b35b9eb9368500e74a968a7687186.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000734 | data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml | maintained | eukaryotic flagellar axoneme internalization |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000734 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000734 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000734 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000734 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000734 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000734 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000734 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000734 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000734 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000734 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000734 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000734 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000734 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000734 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000734 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000734 | The exported discussion data is unchanged. |
| validate history | passed | True | traitmech:000734 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000734 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000734 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000734 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000734 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000734 | All 407 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000734 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000734 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000734 | All 981 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000734 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000734 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | traitmech:000734 | All twelve excerpts match. Combining the mode counts, means and within-mode dispersion reproduces the three reported overall means and sample standard deviations to the displayed precision. |
| rendered | passed | True | traitmech:000734 | All eight edges have the expected descriptions, relations and excerpts. Nine nodes form one component. I checked the HTML and embedded data without running the interactive client. |
| taxonomy | passed | True | traitmech:000734 | All 981 examples resolve and the same 88 label differences remain. The spelling of the DAOM BR117 strain differs between UniProt and NCBI for the same taxon, 645134. |
| qc | passed | True | traitmech:000734 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000734 | All 118 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000734 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000734 | Only the axoneme record changed priority. Its eight edges move it above the cutoff of six. Both revisions recommend combining the same 20 pH and salinity records and fail the same two assertions. |

## Scientific And Domain Assessments

### Which observations count as internalization?

identity: supported. Targets: traitmech:000734.

The endpoint requires the cell to retain its assembled core. Loss of an external cilium alone also fits severing. The coiling observation supports that boundary in a second chytrid without extending the actin claim to that species.

### Alternative routes

graph: supported. Targets: traitmech:000734.

Each of the three modes is a form of withdrawal. Separate subtype edges avoid imposing a sequence. Table 2 groups reeling events together, so the graph gives no strain-specific frequency for rotation.

### Existing structure at a new location

graph: supported. Targets: traitmech:000734.

The axoneme persists while its position and membrane enclosure change. The output is that same axoneme exposed to cytoplasm. Fixed sections cannot assign a final location to each filmed mode.

### Cell counts and event times

evidence: supported. Targets: traitmech:000734.

The ten-minute cell counts support a role for actin in timely completion. The shorter observed mean in the treated movies could reflect which cells completed withdrawal. A delay and a persistent block remain distinguishable only with further observations.

### What the actin evidence establishes

graph: supported. Targets: traitmech:000734.

Cytoplasmic actin belongs to the network. The population comparison supports network participation in withdrawal. The three types of completed events persist with perturbation, and the study identifies neither a specific motor nor an obligatory step for any one mode.

### Route names and cellular components

grounding: supported. Targets: traitmech:000734.

The network, axoneme and cytoplasm have matching component terms. The three reviewed labels retain the distinctions in Figure 1. Mapping each route to cilium disassembly would lose those distinctions.

### Strain identity and sequence specificity

grounding: supported. Targets: traitmech:000734.

The shared taxon number, culture designation and reference proteome identify the same strain. Retaining the UniProt spelling preserves provenance. The example illustrates the actin family in that strain and leaves the two loci unresolved.

### Endpoint and comparison with bacterial filaments

completeness: supported. Targets: traitmech:000734.

The graph covers the observed withdrawal modes and internal endpoint. It stops before later disassembly. The periplasmic bacterial filament supplies no evidence for a shared route or driving force.

### Source and record checks

provenance: supported. Targets: traitmech:000734.

The twelve edge passages, protein evidence and first record excerpt match the Venard manuscript. The second record excerpt matches section s11 of the older study. The source inventory records the article versions, counts, calculations and limits.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml; Definition, canonical example, discussions and graph | supports | The trait concerns retention of an assembled axoneme inside the cell. The canonical example selects the strain used in the main study. The existing discussions preserve questions about the mechanism. |
| routes | https://doi.org/10.1002/cm.21637; Venard et al., Results and Figure 1c–f caption, Tables 1 and 2 | supports | The authors describe shortening of the external segment, wrapping around the cell, and loss of the separate ciliary compartment. In S. punctatus they counted 9, 4 and 19 such events, respectively. Severing detaches the cilium. |
| core | https://doi.org/10.1002/cm.21637; Venard et al., Results on electron microscopy and Figure 2 caption | supports | Fixed sections show an internal axoneme with the central pair and nine outer doublets. Cytoplasm surrounds the structure. The authors observed both cortical and deeper positions. |
| network | https://doi.org/10.1002/cm.21637; Venard et al., Figure 3a–j and accompanying Results | supports | The authors visualized actin structures and reported a smaller fraction of retracted axonemes and a larger fraction of external cilia ten minutes after actin perturbation. Six experiments contributed to the comparison. Crawling also changed. |
| completion | https://doi.org/10.1002/cm.21637; Venard et al., Tables 3 and 4 and their footnotes | supports | All three modes occurred among the 81 control and 91 treated completions. The means of 75.27 and 62.33 seconds describe these selected events. Cells whose axonemes remained outside for the entire movie could not contribute. |
| counts | research/eukaryotic_flagellar_axoneme_internalization-routes-sources-2026-12-27.json; Comparison of the three series of completed events | supports | Weighting the three mode means by their counts and pooling within-mode and between-mode variation recovers the three pairs of means and standard deviations in Tables 1 and 3. The first series has 32 events. |
| comparison | https://doi.org/10.1038/s41564-023-01401-2; Kaplan et al., Results on filament localization and Discussion of force | context_only | A bacterial filament in the periplasm differs in both structure and location from the axoneme in the zoospore. Static positions leave the proposed explanation for movement open. |
| coiling | https://doi.org/10.1083/jcb.201701074; Fritz-Laylin et al., Discussion, section s11 | context_only | The earlier article describes coiling of the entire axoneme into the cell body in another chytrid. The passage supports the existing record-level observation only. |
| actin | UniProtKB:A0A0L0HD30; Unreviewed entry, version 45, sequence version 1 | supports | The predicted cytoplasmic actin sequence maps to SPPG_05993 and SPPG_07715. The strain matches the example. The microscopy cannot assign withdrawal to either gene product. |
| proteome | UniProt:UP000053201; Reference proteome and organism | supports | The proteome connects DAOM BR117 with taxon 645134. |
| strain | NCBITaxon:645134; Archived UniProt taxon entry, referent and strain | supports | The strain name in the record follows UniProt. The local NCBI label gives the same strain without the parenthetical strain designation. |
| components | GO; OBO release 2026-07-26, GO:0015629, GO:0005930, GO:0005737 and GO:0061523 | supports | The three cellular components correspond to the network, core and destination. Cilium disassembly is too broad to distinguish the three routes and could conflate withdrawal with later breakdown. |
| relations | RO; OBO release 2025-12-17, RO:0002234 and RO:0002326 | supports | The output relation allows an existing participant that changes during a process. The usage note on contributes to concerns annotation of molecular functions. Network participation expresses the process evidence more precisely. |

## Limits And Additional Notes

- The main source was an author manuscript. Its text, captions and tables were available. Original movie frames, electron micrographs and raw event measurements were outside this check.
- The event counts in Tables 3 and 4 exclude cells that did not complete withdrawal in the movie. The ten-minute comparison does not distinguish a transient delay from a persistent block.
- The annotated sequence is a strain-matched example. The experiments resolve neither a particular actin isoform nor the motor for an individual route.
- The bacterial comparison is limited to article text and leaves the cause of inward motion open.
- Only the GO object among the eight archived source objects matched the local library catalog by digest. Existing local copies supplied the other evidence. No retrieval or registration occurred.
- The interactive graph was checked through its embedded data and HTML evidence entries. The local product check skipped 122 entries without adapters. The canonical audit retained 88 label warnings, including the strain spelling here.
- Two optional priority tests failed on the same 20 pH and salinity recommendations in both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T224735Z-chytrid-axoneme-withdrawal-routes
kind: record
repository: CultureBotAI/TraitMech
title: How does a chytrid zoospore bring its axoneme inside?
started_at: '2026-12-27T22:36:24Z'
finished_at: '2026-12-27T22:47:35Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the passages with a second parser, reconstructed
    all three series of summary statistics, and compared the generated graph and evidence
    entries with the committed record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Spizellomyces punctatus can reel in the axoneme, wrap the cilium around the
  cell, or lose the separate ciliary compartment. Sections show that the assembled
  core reaches the cytoplasm. The actin evidence concerns the fraction of cells that
  complete withdrawal by ten minutes. It leaves the force for each route open.
scope:
  description: Review all nine nodes and eight edges, both record-level observations,
    the canonical strain, the protein example and the limits of the comparison with
    bacteria.
  selection: The bacterial filament record raised a question about the endpoint of
    inward movement. The related chytrid record had direct evidence for three routes
    and the internal structure that its graph did not yet describe.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000734
  exclusions:
  - target: Bacterial flagellar filament internalization
    reason: The structural comparison does not establish a mechanism for movement
      into the periplasm.
source:
  git_revision: 926777535c5b35b9eb9368500e74a968a7687186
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
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: a2d881fc7a5359c85e4bf74532ef228edad424291b72acebf9c64825bbf2163a
    role: context
  - path: app/dashboard/priority.json
    sha256: 5242629bc7dcf7795797a3266519191bc7a991d5898f9aa7206b036daab98091
    role: context
  - path: app/discussions/data.js
    sha256: db55dc08a06d6b7b094c8947508e383d3257c91e761125cd81a4e617ba19b8d8
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: a3034e15c09fbfe5e06f9dd7d1619120be32123bb94afda752a22d6e8caf301f
    role: context
  - path: data/traits/physiology/autophagy.yaml
    sha256: fb32dc93925fae5f42b5a85cc3e109ed39c6026ba3274f1c55979d99219d4df8
    role: context
  - path: data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
    sha256: b791a9c4800987bb45df8a908dec4bb9e45f3ed8cdbb6f16a45ec0758c6cfddf
    role: context
  - path: data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml
    sha256: 768959fea430fccc0060b579b49e872a05e398d501d5ab555e86baacf8cf1c64
    role: target
  - path: data/traits/physiology/proteaphagy.yaml
    sha256: 527db82b7c7e39355f7b915f5d130d56d6751e13333f40b998cac96f58115b16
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
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/eukaryotic_flagellar_axoneme_internalization/2026-10-15T201607Z-codex-b269cd.yaml
    sha256: b487bf5eb69c2e7c3c500b1649b54d120ec83d8ac1b5bf2026e65c83659e7af5
    role: context
  - path: history/records/eukaryotic_flagellar_axoneme_internalization/2026-10-15T210641Z-codex-d719db.yaml
    sha256: c2e4a8ad12fabf9b657bab9a798ee5d750f975426b9e3f5669a02f4dfb15598b
    role: context
  - path: history/records/eukaryotic_flagellar_axoneme_internalization/2026-12-16T112125Z-codex-c99dbb.yaml
    sha256: 8ba90a5900a54f5cf2b191ab80036b6cb9453c940ca6b71094564d859aa14865
    role: context
  - path: history/records/eukaryotic_flagellar_axoneme_internalization/2026-12-27T223935Z-codex-22ea0f.yaml
    sha256: 0248e49bd4108b87aecfaa2e8a4475a928b0d345ea4d26e8bc99a36fe44b3dc1
    role: context
  - path: history/records/proteaphagy/2026-10-06T153355Z-codex-93d2b2.yaml
    sha256: 908de8bf05929b40f131927761935f1e01593e464a2959b6bee6a12d2149b52a
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: fb83a122ae35d36650eff6a10dbd6161d1aa08799313b5e6e5900688f54404e5
    role: context
  - path: pages/category/ecology.html
    sha256: 947189faa53373685452708a48759954cda759a195e39c2206ff0a365b024612
    role: context
  - path: pages/category/environment.html
    sha256: f337c118706d085df7f3fc8e3cae2ec07a64850147ef93f759ef5e2855eb1778
    role: context
  - path: pages/category/genomics.html
    sha256: 3042fb03ca57acb1241595d236bf13afadc9a13724b0664c6f4142e7fc2b1f19
    role: context
  - path: pages/category/metabolism.html
    sha256: df222cd24c4141233030cfe9df523ba66b527659b9dc15c17c3806b4c6c00fc0
    role: context
  - path: pages/category/morphology.html
    sha256: 40cb27595f9ef31e547ef73dd7144210c260c58d1ae6484d2a0e559618f38f0c
    role: context
  - path: pages/category/observation.html
    sha256: 10f5b0b944bc7fd51a7d726ae1ceb8ad298eeabf6c8b120e2cde4ecc419c17b8
    role: context
  - path: pages/category/other.html
    sha256: c5c447803647df7075431a0e8521d07a732b5e018a3cc5421375167a85989e41
    role: context
  - path: pages/category/physiology.html
    sha256: ac24ca8f71a647ff379deea55b3f0953a5d46a31fee22f3a7e1123a786a3b639
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 50d2f9c668753dcc3e5d7be14c9c35c248153be0678a91f448492463782a0283
    role: context
  - path: pages/category/upper.html
    sha256: 215cc5901f8bc185045d1de975470ca3bfbe41027521429521a3ae60254b68b3
    role: context
  - path: pages/data/traits.json
    sha256: 3cb11205802234b0e60045cd96a4702c7b8cf78034b758422464075027d934e0
    role: context
  - path: pages/graph.html
    sha256: d16f1e01ad0815544d0cd6e8963d73bc2d5eb487552012d1df61c2f139b3ae3f
    role: context
  - path: pages/index.html
    sha256: d7d5f44006dd7fe73e9df466e37701d5d60c32c96d68c812bbc2de5d99815cd3
    role: context
  - path: pages/map.html
    sha256: e1dcf3f93b4ccce45fd6bbd6b502ea0275e56e45eedc0e76b25228a953c7d830
    role: context
  - path: pages/sequence-map.html
    sha256: caa12e73b7184ed84dfcc433b43b02ac9fa62b0a98cbb21228fabf41a43afac9
    role: context
  - path: pages/traits/physiology/eukaryotic_flagellar_axoneme_internalization.html
    sha256: 66cd1a6204430864277f23acf0c2c5aa23796bbc25cf7d663994321dbb2d20c2
    role: context
  - path: pages/umap.html
    sha256: aeaeda294a0e590e13a357c567333e9497b8f8ade76b15cef89cb66ef3064836
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 95d57acaf978babb2cb3252ea4ed9b07f3080a15cecd86d6369a6f785e175613
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 6c69486605fd66effad9a59ae349846e13026511c43194e0d4a54004c4f1228e
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ad01b9c16dff62117ca64df24f556e1b0eda1fd6dab12b1256a9df0c8c5b1910
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 197bb36cbdaaf8971fc763e2a627dba6ef6ac2e1db852d609e464daf54113352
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
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/aggrephagy-causal-sources-2026-12-13.json
    sha256: 063eae43e7cf7650b4dfaa1d6c941f22caf08e8d666fbd84ee118010814412be
    role: context
  - path: research/bacterial_flagellar_filament_internalization-causal-sources-2026-12-15.json
    sha256: 180721fa36792a3b0bc0c7cd69a4ee09f3371a897a986a38634ed2cccddffdf9
    role: context
  - path: research/bacterial_flagellar_filament_internalization-identity-research-2026-12-27.md
    sha256: 08890c6659832b4ac2f9fa951487783c3382b8ce5504195356db89d6d1dc4893
    role: context
  - path: research/eukaryotic_flagellar_axoneme_internalization-causal-research-2026-12-16.md
    sha256: 82e9cda2f4bbee8d746d4d88103b77b873cd4a9c4c1ab98174056791b2dd0379
    role: context
  - path: research/eukaryotic_flagellar_axoneme_internalization-causal-sources-2026-12-16.json
    sha256: f1012fd502db2680a0d4c6792a425bafa58d50d9cf58439e723aba21a3f4d1c4
    role: context
  - path: research/eukaryotic_flagellar_axoneme_internalization-routes-research-2026-12-27.md
    sha256: 81a1e89b9ea1bb2611861a61081b59f1e7e377705bbd2fb389c9e513e29979aa
    role: context
  - path: research/eukaryotic_flagellar_axoneme_internalization-routes-sources-2026-12-27.json
    sha256: 078c4f9f548a9e16e38eee7eceb8073b970f53f185ed6d0696262759943108be
    role: context
  - path: research/traits/physiology/eukaryotic_flagellar_axoneme_internalization-source-verification.json
    sha256: 36ac8e5dfecfdf07e8090c334334277fe84754e6269008aebe364323e97ad49b
    role: context
  - path: reviews/structured/20261216T121815Z-axoneme-internalization-actin/review.md
    sha256: b3a3da2a93506030f5f03bcbb4d18904d5d136ed707b825d1268c26adccfdf1c
    role: context
  - path: reviews/structured/20261216T121815Z-axoneme-internalization-actin/review.yaml
    sha256: 4596e1f66e53fc72755d7ceba229f08b96c98de2f144164bc3a71f61d863e683
    role: context
  - path: reviews/structured/20261227T081359Z-filament-withdrawal-hd100/review.md
    sha256: 6bd52e26b3840420b925bb2a6f5ef2c276b858e432e76d4ed72e87b92dad0eb8
    role: context
  - path: reviews/structured/20261227T081359Z-filament-withdrawal-hd100/review.yaml
    sha256: 977958a0f7dc84d713770b706a1d1a4290caff9ad3dda7e949cba9b1b717fd5a
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_eukaryotic_flagellar_axoneme_internalization_trait.py
    sha256: d88115bc3e0083657fde66af2ef3015740fcfe7426ee39327324e6824615198e
    role: context
  - path: scripts/add_proteaphagy_trait.py
    sha256: 809d77a3c6541adc2cd69a4c2b8638b822c297a08d4b0845fdec88bcf3f25a09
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
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_eukaryotic_flagellar_axoneme_internalization_trait.py
    sha256: 36000d2f7bd120305395f6002c26715a02f5284723427807bdd04f4b5232fda3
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
  target_id: traitmech:000734
  path: data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml
  label: eukaryotic flagellar axoneme internalization
  ownership_note: Distinguish the three observed paths of axoneme uptake and separate
    the population and event measures of the actin effect. Compare the bacterial endpoint.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses.
  target_ids:
  - traitmech:000734
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The exported discussion data is unchanged.
  target_ids:
  - traitmech:000734
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000734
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
  - traitmech:000734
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
  - traitmech:000734
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000734
  command: just validate data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000734
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 407 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000734
  command: uv run --offline pytest -q --tb=short tests/test_add_eukaryotic_flagellar_axoneme_internalization_trait.py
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
  - traitmech:000734
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000734
  command: just validate-strict data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 981 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000734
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
  - traitmech:000734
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
  - traitmech:000734
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All twelve excerpts match. Combining the mode counts, means and within-mode
    dispersion reproduces the three reported overall means and sample standard deviations
    to the displayed precision.
  target_ids:
  - traitmech:000734
  command: Compare the edge excerpts with the manuscript using two parsers and reconstruct
    the summary statistics
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All eight edges have the expected descriptions, relations and excerpts.
    Nine nodes form one component. I checked the HTML and embedded data without running
    the interactive client.
  target_ids:
  - traitmech:000734
  command: Compare the generated HTML evidence entries and embedded graph to the committed
    record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 981 examples resolve and the same 88 label differences remain. The
    spelling of the DAOM BR117 strain differs between UniProt and NCBI for the same
    taxon, 645134.
  target_ids:
  - traitmech:000734
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000734
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 118 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000734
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
  - traitmech:000734
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the axoneme record changed priority. Its eight edges move it above
    the cutoff of six. Both revisions recommend combining the same 20 pH and salinity
    records and fail the same two assertions.
  target_ids:
  - traitmech:000734
  command: Compare both priority dashboards and repeat the two failed assertions on
    each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/eukaryotic_flagellar_axoneme_internalization.yaml
  locator: Definition, canonical example, discussions and graph
  accessed_at: '2026-12-27T22:47:34Z'
  support: supports
  summary: The trait concerns retention of an assembled axoneme inside the cell. The
    canonical example selects the strain used in the main study. The existing discussions
    preserve questions about the mechanism.
  snapshot_sha256: 768959fea430fccc0060b579b49e872a05e398d501d5ab555e86baacf8cf1c64
- evidence_id: routes
  kind: primary_source
  reference: https://doi.org/10.1002/cm.21637
  locator: Venard et al., Results and Figure 1c–f caption, Tables 1 and 2
  accessed_at: '2026-12-27T22:47:34Z'
  support: supports
  summary: The authors describe shortening of the external segment, wrapping around
    the cell, and loss of the separate ciliary compartment. In S. punctatus they counted
    9, 4 and 19 such events, respectively. Severing detaches the cilium.
  snapshot_sha256: b3b438396ab5bd620f3078c69e6dd3c0c87c29bdfc8d6e09a4da3c151676cd1a
- evidence_id: core
  kind: primary_source
  reference: https://doi.org/10.1002/cm.21637
  locator: Venard et al., Results on electron microscopy and Figure 2 caption
  accessed_at: '2026-12-27T22:47:34Z'
  support: supports
  summary: Fixed sections show an internal axoneme with the central pair and nine
    outer doublets. Cytoplasm surrounds the structure. The authors observed both cortical
    and deeper positions.
  snapshot_sha256: b3b438396ab5bd620f3078c69e6dd3c0c87c29bdfc8d6e09a4da3c151676cd1a
- evidence_id: network
  kind: primary_source
  reference: https://doi.org/10.1002/cm.21637
  locator: Venard et al., Figure 3a–j and accompanying Results
  accessed_at: '2026-12-27T22:47:34Z'
  support: supports
  summary: The authors visualized actin structures and reported a smaller fraction
    of retracted axonemes and a larger fraction of external cilia ten minutes after
    actin perturbation. Six experiments contributed to the comparison. Crawling also
    changed.
  snapshot_sha256: b3b438396ab5bd620f3078c69e6dd3c0c87c29bdfc8d6e09a4da3c151676cd1a
- evidence_id: completion
  kind: primary_source
  reference: https://doi.org/10.1002/cm.21637
  locator: Venard et al., Tables 3 and 4 and their footnotes
  accessed_at: '2026-12-27T22:47:34Z'
  support: supports
  summary: All three modes occurred among the 81 control and 91 treated completions.
    The means of 75.27 and 62.33 seconds describe these selected events. Cells whose
    axonemes remained outside for the entire movie could not contribute.
  snapshot_sha256: b3b438396ab5bd620f3078c69e6dd3c0c87c29bdfc8d6e09a4da3c151676cd1a
- evidence_id: counts
  kind: record_content
  reference: research/eukaryotic_flagellar_axoneme_internalization-routes-sources-2026-12-27.json
  locator: Comparison of the three series of completed events
  accessed_at: '2026-12-27T22:47:34Z'
  support: supports
  summary: Weighting the three mode means by their counts and pooling within-mode
    and between-mode variation recovers the three pairs of means and standard deviations
    in Tables 1 and 3. The first series has 32 events.
  snapshot_sha256: 078c4f9f548a9e16e38eee7eceb8073b970f53f185ed6d0696262759943108be
- evidence_id: comparison
  kind: primary_source
  reference: https://doi.org/10.1038/s41564-023-01401-2
  locator: Kaplan et al., Results on filament localization and Discussion of force
  accessed_at: '2026-12-27T22:47:34Z'
  support: context_only
  summary: A bacterial filament in the periplasm differs in both structure and location
    from the axoneme in the zoospore. Static positions leave the proposed explanation
    for movement open.
  snapshot_sha256: 55647502b44500d195a015a8c97fa8812a7529c9b43e99afd2d26361f4e9ea7a
- evidence_id: coiling
  kind: primary_source
  reference: https://doi.org/10.1083/jcb.201701074
  locator: Fritz-Laylin et al., Discussion, section s11
  accessed_at: '2026-12-27T22:47:34Z'
  support: context_only
  summary: The earlier article describes coiling of the entire axoneme into the cell
    body in another chytrid. The passage supports the existing record-level observation
    only.
  snapshot_sha256: 8f4da6dfd92c5416491cba57300d632fdaac3cc86ff5265ff78c8b56c56c3438
- evidence_id: actin
  kind: database
  reference: UniProtKB:A0A0L0HD30
  locator: Unreviewed entry, version 45, sequence version 1
  accessed_at: '2026-12-27T22:47:34Z'
  support: supports
  summary: The predicted cytoplasmic actin sequence maps to SPPG_05993 and SPPG_07715.
    The strain matches the example. The microscopy cannot assign withdrawal to either
    gene product.
  snapshot_sha256: ae8fb1de12bef6bb536b01957d353dea111c4674e03bcd39ee82d805f3295c4d
- evidence_id: proteome
  kind: database
  reference: UniProt:UP000053201
  locator: Reference proteome and organism
  accessed_at: '2026-12-27T22:47:34Z'
  support: supports
  summary: The proteome connects DAOM BR117 with taxon 645134.
  snapshot_sha256: f99c5f3ddb48287d4bad23cd9379bb412d00588ef533fa7c7786fb0533f19399
- evidence_id: strain
  kind: database
  reference: NCBITaxon:645134
  locator: Archived UniProt taxon entry, referent and strain
  accessed_at: '2026-12-27T22:47:34Z'
  support: supports
  summary: The strain name in the record follows UniProt. The local NCBI label gives
    the same strain without the parenthetical strain designation.
  snapshot_sha256: 0ffdfe8bf86cd67edfe62309cdbee2096dbadbd98518c6cba32d32b6203a2e5a
- evidence_id: components
  kind: database
  reference: GO
  locator: OBO release 2026-07-26, GO:0015629, GO:0005930, GO:0005737 and GO:0061523
  accessed_at: '2026-12-27T22:47:35Z'
  support: supports
  summary: The three cellular components correspond to the network, core and destination.
    Cilium disassembly is too broad to distinguish the three routes and could conflate
    withdrawal with later breakdown.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: relations
  kind: database
  reference: RO
  locator: OBO release 2025-12-17, RO:0002234 and RO:0002326
  accessed_at: '2026-12-27T22:47:35Z'
  support: supports
  summary: The output relation allows an existing participant that changes during
    a process. The usage note on contributes to concerns annotation of molecular functions.
    Network participation expresses the process evidence more precisely.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
assessments:
- assessment_id: boundary
  area: identity
  topic: Which observations count as internalization?
  outcome: supported
  summary: The endpoint requires the cell to retain its assembled core. Loss of an
    external cilium alone also fits severing. The coiling observation supports that
    boundary in a second chytrid without extending the actin claim to that species.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - record
  - routes
  - core
  - coiling
- assessment_id: alternatives
  area: graph
  topic: Alternative routes
  outcome: supported
  summary: Each of the three modes is a form of withdrawal. Separate subtype edges
    avoid imposing a sequence. Table 2 groups reeling events together, so the graph
    gives no strain-specific frequency for rotation.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - record
  - routes
- assessment_id: output
  area: graph
  topic: Existing structure at a new location
  outcome: supported
  summary: The axoneme persists while its position and membrane enclosure change.
    The output is that same axoneme exposed to cytoplasm. Fixed sections cannot assign
    a final location to each filmed mode.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - core
  - routes
  - relations
- assessment_id: timing
  area: evidence
  topic: Cell counts and event times
  outcome: supported
  summary: The ten-minute cell counts support a role for actin in timely completion.
    The shorter observed mean in the treated movies could reflect which cells completed
    withdrawal. A delay and a persistent block remain distinguishable only with further
    observations.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - network
  - completion
  - counts
- assessment_id: participation
  area: graph
  topic: What the actin evidence establishes
  outcome: supported
  summary: Cytoplasmic actin belongs to the network. The population comparison supports
    network participation in withdrawal. The three types of completed events persist
    with perturbation, and the study identifies neither a specific motor nor an obligatory
    step for any one mode.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - network
  - completion
  - actin
  - relations
- assessment_id: names
  area: grounding
  topic: Route names and cellular components
  outcome: supported
  summary: The network, axoneme and cytoplasm have matching component terms. The three
    reviewed labels retain the distinctions in Figure 1. Mapping each route to cilium
    disassembly would lose those distinctions.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - components
  - routes
  - core
- assessment_id: example
  area: grounding
  topic: Strain identity and sequence specificity
  outcome: supported
  summary: The shared taxon number, culture designation and reference proteome identify
    the same strain. Retaining the UniProt spelling preserves provenance. The example
    illustrates the actin family in that strain and leaves the two loci unresolved.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - record
  - actin
  - strain
  - proteome
- assessment_id: scope
  area: completeness
  topic: Endpoint and comparison with bacterial filaments
  outcome: supported
  summary: The graph covers the observed withdrawal modes and internal endpoint. It
    stops before later disassembly. The periplasmic bacterial filament supplies no
    evidence for a shared route or driving force.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - core
  - comparison
  - routes
- assessment_id: trace
  area: provenance
  topic: Source and record checks
  outcome: supported
  summary: The twelve edge passages, protein evidence and first record excerpt match
    the Venard manuscript. The second record excerpt matches section s11 of the older
    study. The source inventory records the article versions, counts, calculations
    and limits.
  target_ids:
  - traitmech:000734
  evidence_ids:
  - record
  - routes
  - coiling
  - counts
findings: []
actions: []
links:
- research/eukaryotic_flagellar_axoneme_internalization-routes-sources-2026-12-27.json
- research/eukaryotic_flagellar_axoneme_internalization-routes-research-2026-12-27.md
- history/records/eukaryotic_flagellar_axoneme_internalization/2026-12-27T223935Z-codex-22ea0f.yaml
- research/eukaryotic_flagellar_axoneme_internalization-causal-sources-2026-12-16.json
- research/bacterial_flagellar_filament_internalization-causal-sources-2026-12-15.json
- data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
- data/traits/upper/phenotype.yaml
- reviews/structured/20261216T121815Z-axoneme-internalization-actin/review.yaml
- research/bacterial_flagellar_filament_internalization-identity-research-2026-12-27.md
- research/eukaryotic_flagellar_axoneme_internalization-causal-research-2026-12-16.md
limitations:
- The main source was an author manuscript. Its text, captions and tables were available.
  Original movie frames, electron micrographs and raw event measurements were outside
  this check.
- The event counts in Tables 3 and 4 exclude cells that did not complete withdrawal
  in the movie. The ten-minute comparison does not distinguish a transient delay from
  a persistent block.
- The annotated sequence is a strain-matched example. The experiments resolve neither
  a particular actin isoform nor the motor for an individual route.
- The bacterial comparison is limited to article text and leaves the cause of inward
  motion open.
- Only the GO object among the eight archived source objects matched the local library
  catalog by digest. Existing local copies supplied the other evidence. No retrieval
  or registration occurred.
- The interactive graph was checked through its embedded data and HTML evidence entries.
  The local product check skipped 122 entries without adapters. The canonical audit
  retained 88 label warnings, including the strain spelling here.
- Two optional priority tests failed on the same 20 pH and salinity recommendations
  in both revisions.
tags:
- microbiology
- chytrids
- axoneme
- actin
```
