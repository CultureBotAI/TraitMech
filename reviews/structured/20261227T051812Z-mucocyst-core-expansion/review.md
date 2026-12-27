# How does expansion of a mucocyst core contribute to release?

- Review: 20261227T051812Z-mucocyst-core-expansion
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T05:10:11Z
- Finished UTC: 2026-12-27T05:18:12Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Crystalline cores can assemble despite impaired directional expansion and inefficient release. The new graph explains that physical contribution. The separate tip localization data reproduce the plotted counts, with a sample size discrepancy in the caption.

## Scope And Provenance

Review the new physical graph, the second study of the species and the interpretation of Mdl1p localization.

Selection: Kumar et al. distinguish the assembly of a crystal from extrusion. The Kuppannan study provides imaging data for the separate docking graph.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 57bb0f1f5e8c34d0d47e43b702ad93b429648288.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000684 | data/traits/physiology/mucocyst_discharge.yaml | maintained | mucocyst discharge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000684 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000684 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000684 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000684 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000684 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000684 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000684 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000684 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000684 | The maintained UniProt audit checked the merged inventory with 627 uses and no findings. Both graphs retain their respective physical and molecular scopes. |
| ground nodes | passed | True | traitmech:000684 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000684 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000684 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000684 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000684 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000684 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000684 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000684 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000684 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000684 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000684 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000684 | All 370 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000684 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000684 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000684 | The structural canonical example audit passed with live resolution disabled. The species assignment was also checked against the archived lineage. |
| discussion and provenance tests | passed | True | traitmech:000684 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000684 | The guarded trial passed strict and graph checks. Four independent negative controls removed the driver, substituted an unmatched citation, removed an excerpt or reversed the edge. Each failed the physical mechanism check as expected. |
| source check | passed | True | traitmech:000684 | Verified three excerpts in both copies of the Kumar abstract. Checked the reference taxon and protein and reproduced the Figure 3 counts from S1 Dataset in Kuppannan et al. |
| product comparison | passed | True | traitmech:000684 | The rendered graph reproduces the two nodes and one edge. The molecular graph retains its topology and now distinguishes localization from temporal evidence. Both coverage rows count the two examples at record level. Only the mucocyst row changed in the priority table. |
| qc | passed | True | traitmech:000684 | Full offline QC passed with two earlier licensing warnings. |
| committed inputs | passed | True | traitmech:000684 | The 118 recorded inputs matched their Git blobs. |
| physical scope | passed | True | traitmech:000684 | The driver cites the same DOI as the positive example. No protein was added and the physical mechanism has a directed path to the trait. |
| Corpus priority tests | failed | False | traitmech:000684 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000684 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. The two separate mechanisms increase the priority score from 15 to 18. The recommended action stays the same. |

## Scientific And Domain Assessments

### Which event defines discharge?

identity: supported. Targets: traitmech:000684.

The endpoint is release of mucocyst contents to the exterior by exocytosis. A crystal can be present even when extrusion is poor.

### Which cells do the examples describe?

grounding: supported. Targets: traitmech:000684.

Both studies describe Tetrahymena thermophila. The added example concerns the normal response. The mutant supplies the contrast. The abstract gives no stock identifier.

### What drives efficient extrusion?

graph: supported. Targets: traitmech:000684.

The crystal expands in the direction of discharge. The authors explain the impaired release of assembled crystals by the loss of normal expansion. The graph assigns no force, rate or universal dependence to this process.

### What do the fixed images establish?

evidence: supported. Targets: traitmech:000684.

Tip polarity can persist in the absence of docking. Panel H cannot establish when the protein arrives or which step it controls.

### What do the supplemental measurements count?

quantity: supported. Targets: traitmech:000684.

The median measured angle was 13.39 degrees and the median normalized distance was 0.993. The 51 rows reproduce the histograms. The caption reports 32 speckles from six cells. The absence of cell labels precludes a cell-level comparison.

### How far does the comparison extend?

scope: supported. Targets: traitmech:000684.

The same abstract occurs in two archives. The narrow mechanical claim follows the authors’ interpretation. Other effects of altered maturation and the amount of remaining release stay unresolved.

### Why are the two graphs separate?

consistency: supported. Targets: traitmech:000684.

The docking comparison and the expansion comparison address different steps in the same species. The experiments do not order the proteins in one causal pathway.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/mucocyst_discharge.yaml; mucocyst_core_expansion and mdl1_docking_and_release | supports | One graph addresses the physical step in extrusion. The other links Mdl1p to docking and secretion. The first Mdl1p edge clarifies the limits of the images. |
| prior | reviews/structured/20261216T091649Z-mucocyst-mdl1-release/review.yaml; Mdl1p, cortical docking and bulk secretion | supports | The earlier review separates a bulk release measurement from direct evidence for fusion. It leaves processing and expansion distinct from docking. |
| normal | DOI:10.1128/ec.00058-15; PubMed abstract, opening description | supports | Kumar and colleagues describe rapid expansion of the crystalline core during secretion in Tetrahymena thermophila. |
| assembly | DOI:10.1128/ec.00058-15; PubMed abstract, disrupted cells | supports | The cells with impaired processing can still assemble crystalline cores. The authors distinguish a failure to expand normally from a failure to make the crystal. |
| extrusion | DOI:10.1128/ec.00058-15; PubMed abstract, directional expansion and extrusion | supports | The authors attribute poor extrusion to abnormal directional expansion. This supports a contribution to efficiency. The abstract gives no direct measurement of force or residual secretion. |
| maturation | DOI:10.1128/ec.00058-15; PubMed abstract, catalytic residues | supports | The authors report that a second change affecting enzyme function produced similar defects. Both perturbations concern maturation and cannot isolate the mechanical step from all other changes. |
| duplicate | DOI:10.1128/ec.00058-15; PMC4519746, abstract and identifiers | supports | The archived PMC response has the same abstract after whitespace normalization. It supplies neither an independent experiment nor the body of the article. |
| localization | DOI:10.1371/journal.pgen.1010194; Results on Mdl1p, Figure 3D–H and image analysis methods | supports | The authors observe tip localization in both docked and undocked organelles. Panel H uses a different marker and selected orientations. Panel G reports 32 speckles from six cells. |
| worksheet | DOI:10.1371/journal.pgen.1010194; Figure 3 JPEG, S1 Dataset, Fig 3F and 3G sheet, A1 to D52 | supports | The measured angle and distance columns each have 51 entries. Their binned counts reproduce the two panels. The table does not map these observations to cells. |
| taxon | source:uniprot:taxonomy-312017-json; Species in the lineage of strain SB210 | supports | The species is Tetrahymena thermophila, NCBITaxon:5911. A species match cannot identify the experimental lines as SB210. |
| inventory | research/mucocyst_discharge-expansion-sources-2026-12-27.json; Evidence locators, source hashes and figure counts | supports | Three passages trace the physical claim to one article. The ranges and reconstructed bin edges concern a separate article on docking. |

## Limits And Additional Notes

- The two archived copies of Kumar et al. supply the abstract only. The original figures, measurements, strains and methods for expansion remain unverified.
- The physical interpretation is the authors’ explanation of an extrusion defect. The perturbations also affect processing. Neither the force nor a direct role in membrane fusion is established.
- The 2022 workbook contains 51 measured offsets. The caption reports 32 speckles in six cells. The worksheet lacks cell identifiers. A position within the organelle does not establish the timing of docking.
- The articles address different steps in the same species. They do not establish the order of action of the proteins in a single pathway.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T051812Z-mucocyst-core-expansion
kind: record
repository: CultureBotAI/TraitMech
title: How does expansion of a mucocyst core contribute to release?
started_at: '2026-12-27T05:10:11Z'
finished_at: '2026-12-27T05:18:12Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the source passages, protein records, graph,
    scope and rendered output in the same worktree.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Crystalline cores can assemble despite impaired directional expansion and
  inefficient release. The new graph explains that physical contribution. The separate
  tip localization data reproduce the plotted counts, with a sample size discrepancy
  in the caption.
scope:
  description: Review the new physical graph, the second study of the species and
    the interpretation of Mdl1p localization.
  selection: Kumar et al. distinguish the assembly of a crystal from extrusion. The
    Kuppannan study provides imaging data for the separate docking graph.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000684
  exclusions:
  - target: Protein processing pathway
    reason: The archived 2015 abstract leaves the full experimental details unavailable.
  - target: Cell-level significance of the offsets
    reason: The workbook gives no cell identifiers.
source:
  git_revision: 57bb0f1f5e8c34d0d47e43b702ad93b429648288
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
    sha256: 58d2425a45162cdd34eea975aa93fb27a0a25937c83e5994604f5cf3b669be77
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
    sha256: 54dab45aa214aa316a21e1726557060e56f5bc3e2084fd27ae2d06a62c32f3b1
    role: context
  - path: data/traits/physiology/exocytosis.yaml
    sha256: ccbd8c52cadaa7abec6567d1591b46d49109049f65c434c2bf1c3c6f367482b7
    role: context
  - path: data/traits/physiology/kinetocyst_discharge.yaml
    sha256: a62eed7064504f8b445a730431361084d5ef534585e9687ee3d5f588f1e51040
    role: context
  - path: data/traits/physiology/mucocyst_discharge.yaml
    sha256: 7dfaf1a798036eb1e2c08972b9447937768fd57f4064e76d18f6a95873ce7140
    role: target
  - path: data/traits/physiology/trichocyst_discharge.yaml
    sha256: 43d0d85f753adc9bd8e384ec838f328f42e9493431973506203b83e74ddc8280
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
  - path: history/records/mucocyst_discharge/2026-10-08T172018Z-codex-b36772.yaml
    sha256: f979e2ff457a3c413a619451c591eb2a84edfc7ccf84070981159ebf2b5fc434
    role: context
  - path: history/records/mucocyst_discharge/2026-12-16T075810Z-codex-279f3e.yaml
    sha256: 2b4f3a5dc2a9cdc74918a161fee48a2a90b5fd0363f20b381fee2fa85e84c22e
    role: context
  - path: history/records/mucocyst_discharge/2026-12-27T051152Z-codex-77e2d3.yaml
    sha256: 74d7f2bd7c2d55877aa9bde6051a635b4a6c1d2d2a9cb6ade66da120603e9a07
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
    sha256: ef03af6e451a476a350d990552465a6d0aacbaaff561d32cb3925d0d0fcf69d3
    role: context
  - path: pages/category/ecology.html
    sha256: 4c763ab801c6d741a38e776b90c8764435b753f077870426d257f3fc2e9b4900
    role: context
  - path: pages/category/environment.html
    sha256: 5d5ea09b7b5c953143c3cbf0604874b2712f530f4c1a42631aaa9c1683fb1109
    role: context
  - path: pages/category/genomics.html
    sha256: 1e077cc4a97b122f3b3794c0afe416dfb6604371bf4522f905c3ccd1631b63aa
    role: context
  - path: pages/category/metabolism.html
    sha256: b5dd928d1e4a6874e041f8135c7b75904fe465329a1fc375a852dd618cce7128
    role: context
  - path: pages/category/morphology.html
    sha256: b9162b767a431fb06f950fdeb7b9abdcbf2b84a5c788d6005c13c3931ad42893
    role: context
  - path: pages/category/observation.html
    sha256: 1bdf8f9b93b9ad00c9b6292dadd5e9f10595271efab2e592c22614e41b9781ca
    role: context
  - path: pages/category/other.html
    sha256: 91b57c844f3ad5c223d6eef07a2b77f35f4b25c69cbe2ed0d8495cf9d29be131
    role: context
  - path: pages/category/physiology.html
    sha256: 2b326222f44716b10cf14ed5d0d35a5d027f9b21e099036e9176f952227703d0
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 66c181d32abb492a744ff165c38a8039479a53386e6604b31f4f20de39137be1
    role: context
  - path: pages/category/upper.html
    sha256: c92c762dc6b58f98863b2513d919f027323cc5a6df496639f38156cfc1543a14
    role: context
  - path: pages/data/traits.json
    sha256: 2c3e7e1a095d40d726ea17052354c2b13f2357c215ea11c12edad149d3216235
    role: context
  - path: pages/graph.html
    sha256: 18113f30a2629a27127c76d508f57efd46e364d8e0b5087ecbe0f6314a4b4a00
    role: context
  - path: pages/index.html
    sha256: 5ecb5db08cce6870d7ecd721951bd9648050169b18c01539cc6d14da94b54229
    role: context
  - path: pages/map.html
    sha256: c7c97b964180979330d87208c1151573fc855fcf8f22be64a415464dabcfbdd3
    role: context
  - path: pages/sequence-map.html
    sha256: ebd63548e6dc0190e3b1827ae572bf4a323648d0941d4f5ca8a6e653e162dcc4
    role: context
  - path: pages/traits/physiology/mucocyst_discharge.html
    sha256: 1b1fab2a69676e6b76f1d7dd1ac22f49579fd6fecd942ce5ed979fd49b6c5048
    role: context
  - path: pages/umap.html
    sha256: f159bdf2f918c75569b4eece8d0eabb74e79e8befc8dbd27d9d40d6e0e5c8188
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
    sha256: 94b89806cc16b8e368e7b009b9abbf36f72bb1c7d0cd69136cd0e4bd0cd0dbe9
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: ba935fdd380d2d2d897162bb981c820a43be7f2b291200a2f63e4a5e13590b7f
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 63629f15eac97039b49f9d89341b98f7a8c96727480b4e0262b15fa8cbaa9def
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: db984f09467c99672ab80a4821d6f71581d28c98da584d07cfd3dfdcc2138f07
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: a8684d1c27a8df3f0bc2ab24153486efe6a9e2120a76de525491e1a15612c7e8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4e4460d2106712a4ab9d78eeda8059cb5794413b230cddda91ca5f3183388859
    role: context
  - path: research/mucocyst_discharge-causal-research-2026-12-15.md
    sha256: b20f2e5372e2216b9017d325fa8929a57d5b0304489780de42b12f34bc4be690
    role: context
  - path: research/mucocyst_discharge-causal-sources-2026-12-15.json
    sha256: 9c35fab3e92e83e4e2efbdc985b154a138539808eb5e937287b5d4f5e651e9dd
    role: context
  - path: research/mucocyst_discharge-expansion-research-2026-12-27.md
    sha256: abb30537d92cfc0773508001a408dcfce647b7fcec87e6c34f63c1c1d7106cdc
    role: context
  - path: research/mucocyst_discharge-expansion-sources-2026-12-27.json
    sha256: 25c5d95f87117434918e1fd8b8697edfddff774982b2a75b0f76f8f5d17f1f98
    role: context
  - path: research/trichocyst_discharge-expansion-research-2026-12-27.md
    sha256: 949f85b3b876bf24307de39dab0e1d79ad01a1247d9ae253a3aed0ae9410e4f5
    role: context
  - path: research/trichocyst_discharge-expansion-sources-2026-12-27.json
    sha256: a96feeef9fbac329fe84efdb2eda0e366e784083a55f5fc0ac3d165e44eadb60
    role: context
  - path: reviews/structured/20261216T091649Z-mucocyst-mdl1-release/review.md
    sha256: b8a7fec1f8ffa1e699191b436d6ac0a528b69eea65e25cae58bc2105926e77e6
    role: context
  - path: reviews/structured/20261216T091649Z-mucocyst-mdl1-release/review.yaml
    sha256: 86707fadb6cb5e866eb385928b8aed650c6c1450884da6319c1f389aa413aab2
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_mucocyst_discharge_trait.py
    sha256: ffb421f69590013c6626a04424c53f6c144c4236de91d93f111ce0c8513c0791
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
  - path: tests/test_add_mucocyst_discharge_trait.py
    sha256: 2a472a1197715d1dfe90582bfcf84dd40576572ad473642704a47c9a6f32274a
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
  path: data/traits/physiology/mucocyst_discharge.yaml
  target_id: traitmech:000684
  label: mucocyst discharge
  ownership_note: Evaluate the physical contribution of directional core expansion
    to efficient extrusion from Tetrahymena thermophila mucocysts.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained UniProt audit checked the merged inventory with 627 uses
    and no findings. Both graphs retain their respective physical and molecular scopes.
  target_ids:
  - traitmech:000684
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000684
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
  - traitmech:000684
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
  - traitmech:000684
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
  - traitmech:000684
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 370 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000684
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_mucocyst_discharge_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000684
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000684
  command: just validate-strict data/traits/physiology/mucocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The species assignment was also checked against the archived lineage.
  target_ids:
  - traitmech:000684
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
  - traitmech:000684
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The guarded trial passed strict and graph checks. Four independent negative
    controls removed the driver, substituted an unmatched citation, removed an excerpt
    or reversed the edge. Each failed the physical mechanism check as expected.
  target_ids:
  - traitmech:000684
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified three excerpts in both copies of the Kumar abstract. Checked the
    reference taxon and protein and reproduced the Figure 3 counts from S1 Dataset
    in Kuppannan et al.
  target_ids:
  - traitmech:000684
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered graph reproduces the two nodes and one edge. The molecular
    graph retains its topology and now distinguishes localization from temporal evidence.
    Both coverage rows count the two examples at record level. Only the mucocyst row
    changed in the priority table.
  target_ids:
  - traitmech:000684
  command: .venv/bin/python $REVIEW_WORK/verify_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two earlier licensing warnings.
  target_ids:
  - traitmech:000684
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 118 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000684
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: physical-scope
  name: physical scope
  status: passed
  required: true
  summary: The driver cites the same DOI as the positive example. No protein was added
    and the physical mechanism has a directed path to the trait.
  target_ids:
  - traitmech:000684
  command: .venv/bin/python $REVIEW_WORK/review_record.py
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
  - traitmech:000684
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. The two separate mechanisms increase the priority score from
    15 to 18. The recommended action stays the same.
  target_ids:
  - traitmech:000684
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/mucocyst_discharge.yaml
  locator: mucocyst_core_expansion and mdl1_docking_and_release
  accessed_at: '2026-12-27T05:18:12Z'
  support: supports
  summary: One graph addresses the physical step in extrusion. The other links Mdl1p
    to docking and secretion. The first Mdl1p edge clarifies the limits of the images.
  snapshot_sha256: 7dfaf1a798036eb1e2c08972b9447937768fd57f4064e76d18f6a95873ce7140
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261216T091649Z-mucocyst-mdl1-release/review.yaml
  locator: Mdl1p, cortical docking and bulk secretion
  accessed_at: '2026-12-27T05:18:12Z'
  support: supports
  summary: The earlier review separates a bulk release measurement from direct evidence
    for fusion. It leaves processing and expansion distinct from docking.
  snapshot_sha256: 86707fadb6cb5e866eb385928b8aed650c6c1450884da6319c1f389aa413aab2
- evidence_id: normal
  kind: primary_source
  reference: DOI:10.1128/ec.00058-15
  locator: PubMed abstract, opening description
  accessed_at: '2026-12-27T05:18:12Z'
  support: supports
  summary: Kumar and colleagues describe rapid expansion of the crystalline core during
    secretion in Tetrahymena thermophila.
  snapshot_sha256: 47574e8a4cc0bf6a1d8a33b46bfb888d08e5e91ba45a0763c5a865c19a7c1ff7
- evidence_id: assembly
  kind: primary_source
  reference: DOI:10.1128/ec.00058-15
  locator: PubMed abstract, disrupted cells
  accessed_at: '2026-12-27T05:18:12Z'
  support: supports
  summary: The cells with impaired processing can still assemble crystalline cores.
    The authors distinguish a failure to expand normally from a failure to make the
    crystal.
  snapshot_sha256: 47574e8a4cc0bf6a1d8a33b46bfb888d08e5e91ba45a0763c5a865c19a7c1ff7
- evidence_id: extrusion
  kind: primary_source
  reference: DOI:10.1128/ec.00058-15
  locator: PubMed abstract, directional expansion and extrusion
  accessed_at: '2026-12-27T05:18:12Z'
  support: supports
  summary: The authors attribute poor extrusion to abnormal directional expansion.
    This supports a contribution to efficiency. The abstract gives no direct measurement
    of force or residual secretion.
  snapshot_sha256: 47574e8a4cc0bf6a1d8a33b46bfb888d08e5e91ba45a0763c5a865c19a7c1ff7
- evidence_id: maturation
  kind: primary_source
  reference: DOI:10.1128/ec.00058-15
  locator: PubMed abstract, catalytic residues
  accessed_at: '2026-12-27T05:18:12Z'
  support: supports
  summary: The authors report that a second change affecting enzyme function produced
    similar defects. Both perturbations concern maturation and cannot isolate the
    mechanical step from all other changes.
  snapshot_sha256: 47574e8a4cc0bf6a1d8a33b46bfb888d08e5e91ba45a0763c5a865c19a7c1ff7
- evidence_id: duplicate
  kind: primary_source
  reference: DOI:10.1128/ec.00058-15
  locator: PMC4519746, abstract and identifiers
  accessed_at: '2026-12-27T05:18:12Z'
  support: supports
  summary: The archived PMC response has the same abstract after whitespace normalization.
    It supplies neither an independent experiment nor the body of the article.
  snapshot_sha256: f5180cb2e523bb72df3e3698bcc32b0eddbec54e508bff5a20ace5cd2d203cca
- evidence_id: localization
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010194
  locator: Results on Mdl1p, Figure 3D–H and image analysis methods
  accessed_at: '2026-12-27T05:18:12Z'
  support: supports
  summary: The authors observe tip localization in both docked and undocked organelles.
    Panel H uses a different marker and selected orientations. Panel G reports 32
    speckles from six cells.
  snapshot_sha256: 1ad3d7b31aaa3ecf8db541f5b0a1a1a889a0ecb3a66ffcbc68850185ffc6963b
- evidence_id: worksheet
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010194
  locator: Figure 3 JPEG, S1 Dataset, Fig 3F and 3G sheet, A1 to D52
  accessed_at: '2026-12-27T05:18:12Z'
  support: supports
  summary: The measured angle and distance columns each have 51 entries. Their binned
    counts reproduce the two panels. The table does not map these observations to
    cells.
  snapshot_sha256: 64d0943dee68b6ffaf0ddc695d92b46e08f134befc85ac60b78e15de24131977
- evidence_id: taxon
  kind: database
  reference: source:uniprot:taxonomy-312017-json
  locator: Species in the lineage of strain SB210
  accessed_at: '2026-12-27T05:18:12Z'
  support: supports
  summary: The species is Tetrahymena thermophila, NCBITaxon:5911. A species match
    cannot identify the experimental lines as SB210.
  snapshot_sha256: a2f293e71f0d4afa7a76946749df9bdf4e04c04350a079d1c383a3f5d59a5e54
- evidence_id: inventory
  kind: record_content
  reference: research/mucocyst_discharge-expansion-sources-2026-12-27.json
  locator: Evidence locators, source hashes and figure counts
  accessed_at: '2026-12-27T05:18:12Z'
  support: supports
  summary: Three passages trace the physical claim to one article. The ranges and
    reconstructed bin edges concern a separate article on docking.
  snapshot_sha256: 25c5d95f87117434918e1fd8b8697edfddff774982b2a75b0f76f8f5d17f1f98
assessments:
- assessment_id: identity
  area: identity
  topic: Which event defines discharge?
  outcome: supported
  summary: The endpoint is release of mucocyst contents to the exterior by exocytosis.
    A crystal can be present even when extrusion is poor.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - record
  - normal
  - assembly
- assessment_id: example
  area: grounding
  topic: Which cells do the examples describe?
  outcome: supported
  summary: Both studies describe Tetrahymena thermophila. The added example concerns
    the normal response. The mutant supplies the contrast. The abstract gives no stock
    identifier.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - record
  - taxon
  - normal
  - assembly
- assessment_id: movement
  area: graph
  topic: What drives efficient extrusion?
  outcome: supported
  summary: The crystal expands in the direction of discharge. The authors explain
    the impaired release of assembled crystals by the loss of normal expansion. The
    graph assigns no force, rate or universal dependence to this process.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - normal
  - assembly
  - extrusion
- assessment_id: docking
  area: evidence
  topic: What do the fixed images establish?
  outcome: supported
  summary: Tip polarity can persist in the absence of docking. Panel H cannot establish
    when the protein arrives or which step it controls.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - localization
  - prior
  - record
- assessment_id: counts
  area: quantity
  topic: What do the supplemental measurements count?
  outcome: supported
  summary: The median measured angle was 13.39 degrees and the median normalized distance
    was 0.993. The 51 rows reproduce the histograms. The caption reports 32 speckles
    from six cells. The absence of cell labels precludes a cell-level comparison.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - localization
  - worksheet
  - inventory
- assessment_id: limits
  area: scope
  topic: How far does the comparison extend?
  outcome: supported
  summary: The same abstract occurs in two archives. The narrow mechanical claim follows
    the authors’ interpretation. Other effects of altered maturation and the amount
    of remaining release stay unresolved.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - extrusion
  - maturation
  - duplicate
- assessment_id: consistency
  area: consistency
  topic: Why are the two graphs separate?
  outcome: supported
  summary: The docking comparison and the expansion comparison address different steps
    in the same species. The experiments do not order the proteins in one causal pathway.
  target_ids:
  - traitmech:000684
  evidence_ids:
  - record
  - prior
  - localization
  - maturation
findings: []
actions: []
links:
- research/mucocyst_discharge-expansion-sources-2026-12-27.json
- research/mucocyst_discharge-expansion-research-2026-12-27.md
- history/records/mucocyst_discharge/2026-12-27T051152Z-codex-77e2d3.yaml
- reviews/structured/20261216T091649Z-mucocyst-mdl1-release/review.yaml
limitations:
- The two archived copies of Kumar et al. supply the abstract only. The original figures,
  measurements, strains and methods for expansion remain unverified.
- The physical interpretation is the authors’ explanation of an extrusion defect.
  The perturbations also affect processing. Neither the force nor a direct role in
  membrane fusion is established.
- The 2022 workbook contains 51 measured offsets. The caption reports 32 speckles
  in six cells. The worksheet lacks cell identifiers. A position within the organelle
  does not establish the timing of docking.
- The articles address different steps in the same species. They do not establish
  the order of action of the proteins in a single pathway.
tags:
- microbiology
- mucocyst
- ciliate
```
