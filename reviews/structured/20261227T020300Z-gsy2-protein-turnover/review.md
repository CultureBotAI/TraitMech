# What does Atg45-dependent turnover of Gsy2 establish in yeast?

- Review: 20261227T020300Z-gsy2-protein-turnover
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T01:54:37Z
- Finished UTC: 2026-12-27T02:03:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Atg45 promotes turnover of the glycogen-associated protein Gsy2 in yeast. The Atg8 interaction and separate cargo controls support the new autophagy graph. Glycogen hydrolysis remains open.

## Scope And Provenance

Reviewed the autophagy record and its two graphs. Fresh primary-source checks cover all six nodes and six edges of the Gsy2 graph. The unchanged seven-node Atg15 graph retains its previous review and evidence limits.

Selection: Reviewing glycogen degradation identified direct evidence for turnover of an associated protein. The measurements distinguish the two endpoints.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3276f37c705451d51d637f14bd44bc7ed22cd705.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000638 | data/traits/physiology/autophagy.yaml | maintained | autophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000638 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000638 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000638 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000638 | The maintained UniProt audit checked the merged inventory with 617 uses and no findings. An independent local comparison to the archived response verified the Atg8 reference entry. |
| ground nodes | passed | True | traitmech:000638 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000638 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000638 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000638 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000638 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000638 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000638 | All 362 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000638 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000638 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000638 | The structural canonical example audit passed with live resolution disabled. The single canonical yeast example remains unchanged. |
| discussion and provenance tests | passed | True | traitmech:000638 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000638 | The candidate passed strict, snippet, grounding, taxon coverage, discussion and graph checks. The new graph has six connected nodes and six edges. The earlier seven-node graph is unchanged. |
| source check | passed | True | traitmech:000638 | Verified twelve excerpt placements against the article XML. Inspected Figures 1 to 6 in the original PDF. Checked the Atg8 reference, family, taxon, versions, sequence checksum and the citation for interaction with Atg45. |
| product comparison | passed | True | traitmech:000638 | Verified the page, data projection, discussion entry, exactness report and graph reports. The label-only list gained Atg45 and Gsy2. The trait page shows the discussion rationale and excerpts. The data projection also preserves the discussion source notes. Changes to the priority table were confined to autophagy. |
| qc | passed | True | traitmech:000638 | Full offline QC passed. The source audit retained two earlier licensing warnings. |
| committed inputs | passed | True | traitmech:000638 | The 124 recorded inputs matched their Git blobs. |
| local proteins | passed | True | traitmech:000638 | Applied the maintained resolver to the archived reference entry for Atg8. Its previous use in aggrephagy gained a reuse count of two. The single new row matches the archived entry. |
| Corpus priority tests | failed | False | traitmech:000638 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000638 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Autophagy has two separate internally connected graphs. This changes its priority from CURATE_ROOT to DEEPEN_CAUSAL_GRAPH. |

## Scientific And Domain Assessments

### Which phenotype is measured?

identity: supported. Targets: traitmech:000638.

Gsy2 turnover through vacuolar delivery satisfies the protein branch of autophagy. The whole-cell YPH499 example, broad definition and hierarchy retain the earlier scope. The separate child record requires evidence for carbohydrate breakdown.

### What associates with glycogen?

graph: supported. Targets: traitmech:000638.

Separate sedimentation assays support associations of Gsy2 and Atg45 with glycogen. They cannot distinguish binding by purified partners from association through another constituent of a lysate.

### How does the receptor affect Gsy2 turnover?

graph: supported. Targets: traitmech:000638.

Loss and increased expression of Atg45 support a positive effect on reporter processing in cells that produce glycogen. The Atg8 interaction is supported by co-immunoprecipitation. No direct proteolytic activity is assigned to either protein.

### What can the two reference groups establish?

consistency: supported. Targets: traitmech:000638.

Figure 3D reports P = 0.0250 against wild type and P = 0.2837 against the glycogen-deficient reference. These tests do not establish an interaction between genotype and glycogen status. The second result does not prove equal activity.

### What does the protein accession identify?

grounding: supported. Targets: traitmech:000638.

P38182 is a reviewed S288c reference for ATG8 at YBL078C. Its family cross-reference matches IPR004241. The study used tagged proteins. Atg45 and Gsy2 have reviewed labels without assignments based on partial domains or catalytic activity alone. The proposed trait predicate is retained with its local provenance.

### What happens to the carbohydrate?

scope: supported. Targets: traitmech:000638.

The reporter tracks protein cleavage. Carbohydrate staining in a different background supports sequestration. The combined observations cannot establish vacuolar cleavage of glycogen, and no such edge is asserted.

### Can the new claims be checked independently of the earlier graph?

provenance: supported. Targets: traitmech:000638.

All twelve excerpt placements map to the archived XML. Six main figures were examined in the corresponding PDF. Both files describe one study. The previous graph has its own sources and review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/autophagy.yaml; Autophagy and turnover of the yeast protein Gsy2 | supports | The second graph identifies the cargo, two protein partners, glycogen, the vacuolar process and the trait. The previous graph remains intact. |
| prior | reviews/structured/20261227T013608Z-atg15-activation/review.yaml; Membrane disassembly and activation of Atg15 | context_only | The previous assessment establishes the earlier graph and records the limits of claims about subsequent degradation of a particular cargo. |
| signal | doi:10.1016/j.isci.2024.109810; Results on the reporter, Figure 1 and limitations of the study | supports | The authors use release of free GFP to measure processing of a tagged protein after delivery to the vacuole. They caution that some Gsy2 may remain free of glycogen. |
| partition | doi:10.1016/j.isci.2024.109810; Figures 1C and 5A–B | supports | With glycogen present, Gsy2 and full-length Atg45 appear in the pellet in separate comparisons. The N-terminal region of Atg45 also sediments with glycogen. Neither half of Atg45 alone reproduces the effect of the full-length receptor on reporter processing. |
| turnover | doi:10.1016/j.isci.2024.109810; Figures 1A and 2A, D and E | supports | Free GFP from the Gsy2 fusion accumulates later than the Pgk1 reporter signal. Loss of Atg2 or Atg17 impairs processing. The Atg24 comparison is more pronounced for Gsy2 than for Pgk1. |
| loss | doi:10.1016/j.isci.2024.109810; Figure 3A and C–D | supports | Yil024c is identified as Atg45. The two comparisons in D have separately normalized references. Processing falls with loss of Atg45 in glycogen-producing cells. The comparison in glycogen-deficient cells remains inconclusive. |
| images | doi:10.1016/j.isci.2024.109810; Figures 2B–C and 4B, D and E | supports | The reporter is processed earlier with more Atg45. The microscopy in cells lacking Atg15 shows carbohydrate within autophagic structures. The 48-hour sample size in Figure 2C reads 55 on the plot and 52 in the caption. Neither value is used as evidence of hydrolysis. |
| association | doi:10.1016/j.isci.2024.109810; Figures 5C–D and 6D | supports | Tagged Atg45 co-precipitates with GFP-Atg8. Altering the interaction motif weakens recovery and reduces reporter processing in a separate comparison. Residual activity and the independent contribution of the C-terminal region limit claims about the motif. |
| context | doi:10.1016/j.isci.2024.109810; Figure 3D caption, Results on Atg45 and Methods on strains and constructs | supports | The caption specifies three observations per group and separate Welch tests. The Methods refer to supplementary tables for the strain and plasmid lists. The reference entry cannot authenticate the experimental stock. |
| atg8 | source:uniprot:P38182-json; P38182 | supports | Reviewed S288c Atg8. Checked the primary accession, gene, locus, taxon, proteome, entry and sequence versions, checksum and citation for the Atg45 interaction. |
| family | source:interpro:IPR004241-json; IPR004241 | supports | Atg8 ubiquitin-like family. The Atg8 reference entry carries this family cross-reference. |
| vacuole | GO; GO:0007039 | supports | The process term refers specifically to protein catabolism in the vacuole. |
| polymer | CHEBI; CHEBI:28087 | supports | The compound is the branched glucose polymer glycogen. This grounding does not imply hydrolysis. |
| roles | RO; RO:0004032 and RO:0002233 | supports | The positive effect of Atg45 on protein turnover is distinct from the role of Gsy2 as the input to this process. |
| relations | mappings/predicate_grounding.tsv; Interaction, association and confers | supports | The local mapping gives the two Biolink labels and the proposed METPO confers relation. Its object is a trait. |
| proposal | proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv; METPO:2007700 | supports | The local proposal defines confers. The exactness report cannot resolve this proposed term against the upstream release. |

## Limits And Additional Notes

- The cargo mechanism comes from one yeast study. The PDF and XML describe the same experiments. The experimental strain and construct tables in the supplement were outside this inspection. The S288c entry identifies a reference protein and does not authenticate the assay stocks.
- The sedimentation and co-immunoprecipitation experiments used lysates. They leave direct pairwise contacts and the possibility of intermediates open. The motif variant retains some activity.
- Cleavage of the Gsy2 fusion supports protein turnover. Some Gsy2 may be free of glycogen. The images identify carbohydrate in autophagic structures. Neither observation establishes intravacuolar cleavage of glycogen.
- Atg45 and Gsy2 retain reviewed labels. The local evidence does not include complete versioned reference entries for these two roles.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T020300Z-gsy2-protein-turnover
kind: record
repository: CultureBotAI/TraitMech
title: What does Atg45-dependent turnover of Gsy2 establish in yeast?
started_at: '2026-12-27T01:54:37Z'
finished_at: '2026-12-27T02:03:00Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the archived text, six figures, reference
    protein, family and regenerated data. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Atg45 promotes turnover of the glycogen-associated protein Gsy2 in yeast.
  The Atg8 interaction and separate cargo controls support the new autophagy graph.
  Glycogen hydrolysis remains open.
scope:
  description: Reviewed the autophagy record and its two graphs. Fresh primary-source
    checks cover all six nodes and six edges of the Gsy2 graph. The unchanged seven-node
    Atg15 graph retains its previous review and evidence limits.
  selection: Reviewing glycogen degradation identified direct evidence for turnover
    of an associated protein. The measurements distinguish the two endpoints.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000638
  exclusions:
  - target: New acquisition of earlier sources, strain tables and other cargo pathways
    reason: This is a local review of protein cargo turnover. The earlier sources
      retain their recorded access limits.
source:
  git_revision: 3276f37c705451d51d637f14bd44bc7ed22cd705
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
  - path: app/dashboard/priority.html
    sha256: 14b340727278144560d495f21f706a4a1c45e3cfb3169cdf6540da22c77eeca1
    role: context
  - path: app/dashboard/priority.json
    sha256: e42d142d7b8e60bc5b9c8e8e7e5812d8f8d74c3cb14ae893dcd58044f370c6fc
    role: context
  - path: app/discussions/data.js
    sha256: 88b6c3e8ca587dc4b8e1b09cbb161a0a109e7b0766408c2822bbadb2f26ffb06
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
    sha256: bb2e62d0b939f97db96489e4185f3275841a5009ee53357ef9b7b7cde2ea8fa2
    role: context
  - path: data/traits/physiology/aggrephagy.yaml
    sha256: 53bc2a3798884c8bc18a0ceb7a3e72c529f65248c51321de64e7b9490bd74848
    role: context
  - path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    sha256: 5743b605b8a18281d73ba1bfe4d31ea6a75ef3df1a9e44ee85a7bc7494dfca3b
    role: context
  - path: data/traits/physiology/autophagy.yaml
    sha256: 8f25b824fc48309ec42542922a02ee2db2400038f1a32ba79a61c84ca977d756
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
  - path: history/records/autophagy/2026-10-06T090606Z-codex-00941a.yaml
    sha256: 71a11e453da5e67fbcd335cc6a79f498d394cccc6a230e86e62abfc749ca3138
    role: context
  - path: history/records/autophagy/2026-10-06T133812Z-codex-a9b1dc.yaml
    sha256: 080914fc91767fd96e3b07f149b763842e0a4b58272f9463fb01df683793e212
    role: context
  - path: history/records/autophagy/2026-12-14T024402Z-codex-48dfe4.yaml
    sha256: 7891f4daa52a501256e2a4a74d07ad2aaf74ffa8fa4fd276e5a95ca1b366037e
    role: context
  - path: history/records/autophagy/2026-12-27T012949Z-codex-9ec616.yaml
    sha256: 7d94e38559b27b30d62939238cf648ee4316f607e5724bb8bbb8f9fc3961cf69
    role: context
  - path: history/records/autophagy/2026-12-27T015622Z-codex-149a8f.yaml
    sha256: 85f25aef6d808239572858a48c030919a2bf80d1c2a06f703db0f34c218d14c5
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
    sha256: 49d0f1d4dc2a7f473c9988be9dfc618781770f33838f72c495500341e7e4d8e2
    role: context
  - path: pages/category/ecology.html
    sha256: 3c441af9a20c438b4d0fe4bc8fe89d2e0f61a1788bdd5ed52fd77291680e31e7
    role: context
  - path: pages/category/environment.html
    sha256: 4a818e275749b11692d8ca207e60a891f52402a79acca1179c1b38c0188b5f10
    role: context
  - path: pages/category/genomics.html
    sha256: 210b5f3e9e8373f221620b66b3361abdb09e57b2e290b7c3a8c396eb8dd04ad3
    role: context
  - path: pages/category/metabolism.html
    sha256: e83204b17d6790c88adfc975ec05612d42dc8f7529bc12e895bafc1110d693ba
    role: context
  - path: pages/category/morphology.html
    sha256: e476505d9e017a28ab9c40243ae35b019b4b7452e2fa9818d1e6bff3f47b6221
    role: context
  - path: pages/category/observation.html
    sha256: ea8cb9f9b9538230127d240517acf241350fe1af621608e987d11f15e7dd8953
    role: context
  - path: pages/category/other.html
    sha256: d5349b3b2716bf3c834e1815005848fc6d7a123f2d7ff713824949f43975c696
    role: context
  - path: pages/category/physiology.html
    sha256: 2fe8cb40fb18bcd655a46a5996ac6f96f2248721f5deb088eadaca702901a562
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 10ebd8762b0b6cf712f7e632077f41d19df2a5b1b72e95ec1f3eb191885e24b8
    role: context
  - path: pages/category/upper.html
    sha256: c4811227f80116a5118f592196699d990e46278ad908a9bf16229aefbb71eeed
    role: context
  - path: pages/data/traits.json
    sha256: dc8cb50ab3a7926921133a546cd622d92872a83b0b847714207e6c33b3201de9
    role: context
  - path: pages/graph.html
    sha256: 1a285e35f83df272a8eca91cdc35f609c91e34b71a3dda373fe0edb341f90231
    role: context
  - path: pages/index.html
    sha256: 524fb197f0cacb16f780bf900448275755de17a0ba88b102c5739d93f03bfe1a
    role: context
  - path: pages/map.html
    sha256: f56e7a29397d01dce5ac2d46ae9612c2df6adfd6a8e4b3310a0cf49bc04f8604
    role: context
  - path: pages/sequence-map.html
    sha256: 35b0970bd37fb6aa9ca1d447aa671dee55748c80f00afc1e9e11b9448c78791e
    role: context
  - path: pages/traits/physiology/autophagy.html
    sha256: e09e7871ccaefc60152710ade46b4dc6de06337e5d66abdec182cead300a5f87
    role: context
  - path: pages/umap.html
    sha256: d3edd47d9b0397221981531756842888ac74e6390acaf96d813b3ddc416fbee8
    role: context
  - path: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
    sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 55be9d9159f0e7381c8ed8e0a0a159d9551f866f6e860ad98408e0f31f1b796e
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 2b8bd747b7c1e633760990b7eccd4eec1db46df4e15491143b2b4d70248969cd
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 46c7fc266ca9fe9eb409725638d83324dabbe924ba794d24bada80a6c295199d
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: ddb70bc4ca5808bf0e19e2a40a0a41cf249858caa6298a4cc1687b10c1b79b6b
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: cde0730a65d8b832cfb8650befdac2380acf33d0d5cfb2cb242550a6833ff06c
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 7755bdd3713afcb5967d9710bbbb6679baf6073147c8441c3b3b30508f54259d
    role: context
  - path: research/aggrephagy-causal-sources-2026-12-13.json
    sha256: 063eae43e7cf7650b4dfaa1d6c941f22caf08e8d666fbd84ee118010814412be
    role: context
  - path: research/autophagic_glycogen_degradation-causal-research-2026-12-13.md
    sha256: cab5bb39d58cd1ba9f1fa15fe7e80b2772ed0106b1be73451d6b8a73331d4ddd
    role: context
  - path: research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
    sha256: 781f9570105a035a3a118a35b2f61ca5186bade8ed1ad42d061eecbba6f2b853
    role: context
  - path: research/autophagic_glycogen_degradation-compartment-research-2026-12-26.md
    sha256: 53c70fc7ca42d544531d619a511d536939954c3e88206c47db16e8f8397fc367
    role: context
  - path: research/autophagy-activation-research-2026-12-27.md
    sha256: 5d3feb6888754b3ca269ad78f8fa2d6a9633827ad2e21c365f779da236531c80
    role: context
  - path: research/autophagy-activation-sources-2026-12-27.json
    sha256: 187568e75c03ae3e09c9644bc875c8b172221b592e429355899979b4898e6170
    role: context
  - path: research/autophagy-causal-research-2026-12-13.md
    sha256: e9dd66232a489401a5c489d45f30604988c94df3d8491867594b5840df11f300
    role: context
  - path: research/autophagy-gsy2-research-2026-12-27.md
    sha256: 03c37d747d377d04202a2369b70cb3ea81a0830984d523fffd2e46f2f78932a4
    role: context
  - path: research/autophagy-gsy2-sources-2026-12-27.json
    sha256: e6d47d1a8d3bc59938146a02be80d42313cc87e878fdd694431135206d68b1cc
    role: context
  - path: reviews/structured/20261227T013608Z-atg15-activation/review.md
    sha256: 0323463d94c55e5214a6abce9838e95cfa89251f8b1f5c8c1e640b470c3e89a0
    role: context
  - path: reviews/structured/20261227T013608Z-atg15-activation/review.yaml
    sha256: 07c2c906a87630b2dfcca5ecc95a59230cb84f43bbb05349dfbfdf8b70d7f471
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_autophagy_trait.py
    sha256: e9d60ed8f467d30eb3b1e391f76dc48a6fe6379ff98fdb17bc8f004be9862151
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
  path: data/traits/physiology/autophagy.yaml
  target_id: traitmech:000638
  label: autophagy
  ownership_note: Review Atg45-dependent turnover of the glycogen-associated protein
    Gsy2 in Saccharomyces cerevisiae. Separate protein processing from loss of the
    glucan.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained UniProt audit checked the merged inventory with 617 uses
    and no findings. An independent local comparison to the archived response verified
    the Atg8 reference entry.
  target_ids:
  - traitmech:000638
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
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
  - traitmech:000638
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
  - traitmech:000638
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 362 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000638
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_autophagy_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000638
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000638
  command: just validate-strict data/traits/physiology/autophagy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The single canonical yeast example remains unchanged.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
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
    seven-node graph is unchanged.
  target_ids:
  - traitmech:000638
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified twelve excerpt placements against the article XML. Inspected Figures
    1 to 6 in the original PDF. Checked the Atg8 reference, family, taxon, versions,
    sequence checksum and the citation for interaction with Atg45.
  target_ids:
  - traitmech:000638
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Verified the page, data projection, discussion entry, exactness report
    and graph reports. The label-only list gained Atg45 and Gsy2. The trait page shows
    the discussion rationale and excerpts. The data projection also preserves the
    discussion source notes. Changes to the priority table were confined to autophagy.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 124 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000638
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-proteins
  name: local proteins
  status: passed
  required: true
  summary: Applied the maintained resolver to the archived reference entry for Atg8.
    Its previous use in aggrephagy gained a reuse count of two. The single new row
    matches the archived entry.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Autophagy has two separate internally connected graphs. This
    changes its priority from CURATE_ROOT to DEEPEN_CAUSAL_GRAPH.
  target_ids:
  - traitmech:000638
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/autophagy.yaml
  locator: Autophagy and turnover of the yeast protein Gsy2
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: The second graph identifies the cargo, two protein partners, glycogen,
    the vacuolar process and the trait. The previous graph remains intact.
  snapshot_sha256: 8f25b824fc48309ec42542922a02ee2db2400038f1a32ba79a61c84ca977d756
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T013608Z-atg15-activation/review.yaml
  locator: Membrane disassembly and activation of Atg15
  accessed_at: '2026-12-27T02:03:00Z'
  support: context_only
  summary: The previous assessment establishes the earlier graph and records the limits
    of claims about subsequent degradation of a particular cargo.
  snapshot_sha256: 07c2c906a87630b2dfcca5ecc95a59230cb84f43bbb05349dfbfdf8b70d7f471
- evidence_id: signal
  kind: primary_source
  reference: doi:10.1016/j.isci.2024.109810
  locator: Results on the reporter, Figure 1 and limitations of the study
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: The authors use release of free GFP to measure processing of a tagged protein
    after delivery to the vacuole. They caution that some Gsy2 may remain free of
    glycogen.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: partition
  kind: primary_source
  reference: doi:10.1016/j.isci.2024.109810
  locator: Figures 1C and 5A–B
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: With glycogen present, Gsy2 and full-length Atg45 appear in the pellet
    in separate comparisons. The N-terminal region of Atg45 also sediments with glycogen.
    Neither half of Atg45 alone reproduces the effect of the full-length receptor
    on reporter processing.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: turnover
  kind: primary_source
  reference: doi:10.1016/j.isci.2024.109810
  locator: Figures 1A and 2A, D and E
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: Free GFP from the Gsy2 fusion accumulates later than the Pgk1 reporter
    signal. Loss of Atg2 or Atg17 impairs processing. The Atg24 comparison is more
    pronounced for Gsy2 than for Pgk1.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: loss
  kind: primary_source
  reference: doi:10.1016/j.isci.2024.109810
  locator: Figure 3A and C–D
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: Yil024c is identified as Atg45. The two comparisons in D have separately
    normalized references. Processing falls with loss of Atg45 in glycogen-producing
    cells. The comparison in glycogen-deficient cells remains inconclusive.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: images
  kind: primary_source
  reference: doi:10.1016/j.isci.2024.109810
  locator: Figures 2B–C and 4B, D and E
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: The reporter is processed earlier with more Atg45. The microscopy in cells
    lacking Atg15 shows carbohydrate within autophagic structures. The 48-hour sample
    size in Figure 2C reads 55 on the plot and 52 in the caption. Neither value is
    used as evidence of hydrolysis.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: association
  kind: primary_source
  reference: doi:10.1016/j.isci.2024.109810
  locator: Figures 5C–D and 6D
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: Tagged Atg45 co-precipitates with GFP-Atg8. Altering the interaction motif
    weakens recovery and reduces reporter processing in a separate comparison. Residual
    activity and the independent contribution of the C-terminal region limit claims
    about the motif.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: context
  kind: primary_source
  reference: doi:10.1016/j.isci.2024.109810
  locator: Figure 3D caption, Results on Atg45 and Methods on strains and constructs
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: The caption specifies three observations per group and separate Welch tests.
    The Methods refer to supplementary tables for the strain and plasmid lists. The
    reference entry cannot authenticate the experimental stock.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: atg8
  kind: database
  reference: source:uniprot:P38182-json
  locator: P38182
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: Reviewed S288c Atg8. Checked the primary accession, gene, locus, taxon,
    proteome, entry and sequence versions, checksum and citation for the Atg45 interaction.
  snapshot_sha256: 28b258b5e4564bd1e58b6ab3fa3b967cc33ea10a8c80722bcf1718033228b4ae
- evidence_id: family
  kind: database
  reference: source:interpro:IPR004241-json
  locator: IPR004241
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: Atg8 ubiquitin-like family. The Atg8 reference entry carries this family
    cross-reference.
  snapshot_sha256: c5149473f15a7afe7f11dc92da92c65e93c2b93f79bca667d9d830760ef954e5
- evidence_id: vacuole
  kind: authority
  reference: GO
  locator: GO:0007039
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: The process term refers specifically to protein catabolism in the vacuole.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: polymer
  kind: authority
  reference: CHEBI
  locator: CHEBI:28087
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: The compound is the branched glucose polymer glycogen. This grounding does
    not imply hydrolysis.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: roles
  kind: authority
  reference: RO
  locator: RO:0004032 and RO:0002233
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: The positive effect of Atg45 on protein turnover is distinct from the role
    of Gsy2 as the input to this process.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: relations
  kind: authority
  reference: mappings/predicate_grounding.tsv
  locator: Interaction, association and confers
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: The local mapping gives the two Biolink labels and the proposed METPO confers
    relation. Its object is a trait.
  snapshot_sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
- evidence_id: proposal
  kind: authority
  reference: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
  locator: METPO:2007700
  accessed_at: '2026-12-27T02:03:00Z'
  support: supports
  summary: The local proposal defines confers. The exactness report cannot resolve
    this proposed term against the upstream release.
  snapshot_sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
assessments:
- assessment_id: identity
  area: identity
  topic: Which phenotype is measured?
  outcome: supported
  summary: Gsy2 turnover through vacuolar delivery satisfies the protein branch of
    autophagy. The whole-cell YPH499 example, broad definition and hierarchy retain
    the earlier scope. The separate child record requires evidence for carbohydrate
    breakdown.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - record
  - prior
  - signal
  - turnover
- assessment_id: binding
  area: graph
  topic: What associates with glycogen?
  outcome: supported
  summary: Separate sedimentation assays support associations of Gsy2 and Atg45 with
    glycogen. They cannot distinguish binding by purified partners from association
    through another constituent of a lysate.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - partition
  - polymer
  - signal
- assessment_id: receptor
  area: graph
  topic: How does the receptor affect Gsy2 turnover?
  outcome: supported
  summary: Loss and increased expression of Atg45 support a positive effect on reporter
    processing in cells that produce glycogen. The Atg8 interaction is supported by
    co-immunoprecipitation. No direct proteolytic activity is assigned to either protein.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - association
  - loss
  - images
  - roles
- assessment_id: controls
  area: consistency
  topic: What can the two reference groups establish?
  outcome: supported
  summary: Figure 3D reports P = 0.0250 against wild type and P = 0.2837 against the
    glycogen-deficient reference. These tests do not establish an interaction between
    genotype and glycogen status. The second result does not prove equal activity.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - context
  - loss
- assessment_id: grounding
  area: grounding
  topic: What does the protein accession identify?
  outcome: supported
  summary: P38182 is a reviewed S288c reference for ATG8 at YBL078C. Its family cross-reference
    matches IPR004241. The study used tagged proteins. Atg45 and Gsy2 have reviewed
    labels without assignments based on partial domains or catalytic activity alone.
    The proposed trait predicate is retained with its local provenance.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - atg8
  - family
  - roles
  - relations
  - proposal
  - context
- assessment_id: evidence-limit
  area: scope
  topic: What happens to the carbohydrate?
  outcome: supported
  summary: The reporter tracks protein cleavage. Carbohydrate staining in a different
    background supports sequestration. The combined observations cannot establish
    vacuolar cleavage of glycogen, and no such edge is asserted.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - signal
  - images
  - vacuole
  - polymer
- assessment_id: trace
  area: provenance
  topic: Can the new claims be checked independently of the earlier graph?
  outcome: supported
  summary: All twelve excerpt placements map to the archived XML. Six main figures
    were examined in the corresponding PDF. Both files describe one study. The previous
    graph has its own sources and review.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - record
  - prior
  - context
  - association
  - turnover
findings: []
actions: []
links:
- research/autophagy-gsy2-sources-2026-12-27.json
- research/autophagy-gsy2-research-2026-12-27.md
- history/records/autophagy/2026-12-27T015622Z-codex-149a8f.yaml
- reviews/structured/20261227T013608Z-atg15-activation/review.yaml
limitations:
- The cargo mechanism comes from one yeast study. The PDF and XML describe the same
  experiments. The experimental strain and construct tables in the supplement were
  outside this inspection. The S288c entry identifies a reference protein and does
  not authenticate the assay stocks.
- The sedimentation and co-immunoprecipitation experiments used lysates. They leave
  direct pairwise contacts and the possibility of intermediates open. The motif variant
  retains some activity.
- Cleavage of the Gsy2 fusion supports protein turnover. Some Gsy2 may be free of
  glycogen. The images identify carbohydrate in autophagic structures. Neither observation
  establishes intravacuolar cleavage of glycogen.
- Atg45 and Gsy2 retain reviewed labels. The local evidence does not include complete
  versioned reference entries for these two roles.
tags:
- microbiology
- autophagy
- proteins
```
