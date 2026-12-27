# How does matrix expansion contribute to trichocyst discharge?

- Review: 20261227T050446Z-trichocyst-matrix-expansion
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T04:57:51Z
- Finished UTC: 2026-12-27T05:04:46Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Wild-type Paramecium caudatum expels elongated trichocyst contents. A mutant can retain condensed material after membrane fusion. The graph uses these observations and the isolated organelle comparison to explain the rapid extrusion step.

## Scope And Provenance

Review the new physical graph and the wild-type species example.

Selection: The earlier graph addressed secretion-site assembly. The release comparison distinguishes physical expansion from fusion.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 208759c724f653dc99c1b800732146be7e8fb68e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000683 | data/traits/physiology/trichocyst_discharge.yaml | maintained | trichocyst discharge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000683 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000683 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000683 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000683 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000683 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000683 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000683 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000683 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000683 | The maintained UniProt audit checked the merged inventory with 627 uses and no findings. Both graphs retain their respective physical and molecular scopes. |
| ground nodes | passed | True | traitmech:000683 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000683 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000683 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000683 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000683 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000683 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000683 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000683 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000683 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000683 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000683 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000683 | All 370 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000683 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000683 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000683 | The structural canonical example audit passed with live resolution disabled. The new species was also checked against the archived taxonomy entry. |
| discussion and provenance tests | passed | True | traitmech:000683 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000683 | The guarded trial passed strict and graph checks. Four independent negative controls removed the driver, substituted an unmatched citation, removed an excerpt or reversed the edge. Each failed the physical mechanism check as expected. |
| source check | passed | True | traitmech:000683 | Verified four excerpts from the archived Klauke article, the Knoll abstract and the Paramecium caudatum taxonomy entry. |
| product comparison | passed | True | traitmech:000683 | The rendered graph reproduces the two nodes and one edge. The calmodulin mechanism remains unchanged. Both coverage rows count the two examples at record level. Only the trichocyst row changed in the priority table. |
| qc | passed | True | traitmech:000683 | Full offline QC passed with two earlier licensing warnings. |
| committed inputs | passed | True | traitmech:000683 | The 117 recorded inputs matched their Git blobs. |
| physical scope | passed | True | traitmech:000683 | The driver cites the same DOI as the positive example. No protein was added and the physical mechanism has a directed path to the trait. |
| Corpus priority tests | failed | False | traitmech:000683 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000683 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. The two separate mechanisms increase the priority score from 15 to 18. The recommended action stays the same. |

## Scientific And Domain Assessments

### What establishes discharge?

identity: supported. Targets: traitmech:000683.

Wild-type cells expel elongated contents to the exterior. An open membrane alone falls short of this endpoint. The parent remains exocytosis.

### Which cells supply the example?

grounding: supported. Targets: traitmech:000683.

The positive observation concerns wild-type Paramecium caudatum. The species identifier is distinct from that of the existing Paramecium tetraurelia example. The stock origin remains open.

### How does expansion contribute to extrusion?

graph: supported. Targets: traitmech:000683.

In an open trichocyst the condensed cargo lengthens into a needle as it emerges. The loss of this response in isolated mutant organelles, together with retention in open trichocysts in cells, supports a physical contribution after membrane fusion.

### Which observations separate access from release?

evidence: supported. Targets: traitmech:000683.

The marker reaches retained contents. The separate sections show membrane continuity in unstimulated cells. The study does not track the same trichocyst through these assays.

### What do the timestamps mean?

quantity: supported. Targets: traitmech:000683.

The time labels in Figures 1–4 refer to snapshots of the cells. The review assigns no duration, force, fraction released or universal calcium threshold to a single trichocyst.

### Does this explain all discharge?

scope: supported. Targets: traitmech:000683.

The graph covers rapid extrusion. The slow response and the uncertain biochemical lesion limit extrapolation. A study in another species would need its own physical evidence.

### Why keep two graphs?

consistency: supported. Targets: traitmech:000683.

The calmodulin study concerns formation of functional secretion sites. The added study addresses the fate of cargo after fusion. The two studies do not establish one causal chain in either species.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/trichocyst_discharge.yaml; Second graph and canonical example | supports | The second graph links expansion of condensed trichocyst material to rapid expulsion in the wild-type laboratory cells. The cited mutant is a comparator. |
| prior | reviews/structured/20261216T091644Z-trichocyst-calmodulin-release/review.yaml; Calmodulin and discharge in Paramecium tetraurelia | supports | The earlier graph covers site assembly in another species. It recognizes that membrane fusion can occur without discharge. |
| cells | DOI:10.1016/s0143-4160(98)90030-6; Page 351, Figures 1–4 and page 352, Results | supports | The wild-type images show expelled needles. Mutant cells display calcium transients without the corresponding release. Many trichocysts remain inside a responding wild-type cell. |
| mode | DOI:10.1016/s0143-4160(98)90030-6; Page 353, membrane fusion without release | supports | The authors distinguish rapid extrusion by decondensation from later loss of retained material. Mechanical disruption can confound interpretation of mutant material. |
| marker | DOI:10.1016/s0143-4160(98)90030-6; Page 354, Figures 6 and 7 | supports | The extracellular fluorescent marker reaches material in the mutant. This observation establishes accessibility while the contents remain visible at the cortex. |
| open | DOI:10.1016/s0143-4160(98)90030-6; Page 356, Figure 9a, c and e | supports | Unstimulated mutant cells show profiles in which the membrane around a retained trichocyst is continuous with the cell membrane. They provide independent morphological evidence of opening. |
| isolates | DOI:10.1016/s0143-4160(98)90030-6; Page 355, Results and page 357, Figure 10 | supports | In the comparison of isolated organelles, wild-type material expands into needles while the tnd1 preparation remains condensed. Only the living cells demonstrate passage to the outside. |
| interpretation | DOI:10.1016/s0143-4160(98)90030-6; Pages 349 and 358, summary and discussion | supports | The authors suggest defective calcium binding. The cause of the mutant phenotype and the mechanics of the molecular rearrangement remain unresolved. |
| slow | DOI:10.1016/0143-4160(93)90065-e; Knoll et al., PubMed abstract, PMID 7684653 | supports | Slower extrusion under other calcium conditions precedes resealing. The authors distinguish this from later cell death. |
| taxon | source:uniprot:taxonomy-5885-json; Species and parent in UniProt Taxonomy | supports | The active species 5885 belongs to Paramecium. The taxonomic record cannot identify the original culture. |
| inventory | research/trichocyst_discharge-expansion-sources-2026-12-27.json; Source checksums and passage locators | supports | Four short excerpts trace the physical explanation to the archived article. The inventory distinguishes the full paper from the earlier abstract. |

## Limits And Additional Notes

- The published panels illustrate the events. They do not yield a new estimate of force, single-organelle speed or release frequency.
- The example identifies the wild-type laboratory material at species rank. Its geographic origin and stock sequence remain unresolved.
- A calcium signal, an open membrane or expansion of an isolated matrix alone cannot establish cellular release. The molecular defect in tnd1 remains uncertain.
- The Knoll comparison used the archived abstract. Its timing and calcium conditions cannot be transferred to the wild-type images in the other study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T050446Z-trichocyst-matrix-expansion
kind: record
repository: CultureBotAI/TraitMech
title: How does matrix expansion contribute to trichocyst discharge?
started_at: '2026-12-27T04:57:51Z'
finished_at: '2026-12-27T05:04:46Z'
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
summary: Wild-type Paramecium caudatum expels elongated trichocyst contents. A mutant
  can retain condensed material after membrane fusion. The graph uses these observations
  and the isolated organelle comparison to explain the rapid extrusion step.
scope:
  description: Review the new physical graph and the wild-type species example.
  selection: The earlier graph addressed secretion-site assembly. The release comparison
    distinguishes physical expansion from fusion.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000683
  exclusions:
  - target: Calmodulin and site assembly
    reason: The prior graph and its protein example are unchanged.
  - target: Molecular cause of the tnd1 phenotype
    reason: The paper leaves the biochemical explanation uncertain.
source:
  git_revision: 208759c724f653dc99c1b800732146be7e8fb68e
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
    sha256: 8b31a6263b9adb2f97e4b1a23e2b5444d48175377a8a890ef16d2b5eeab03395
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
    sha256: 4604a04f9ed796633ae5b86522616dc6cce779a7b8bfd4f31ee058491403bb0d
    role: context
  - path: data/traits/physiology/exocytosis.yaml
    sha256: ccbd8c52cadaa7abec6567d1591b46d49109049f65c434c2bf1c3c6f367482b7
    role: context
  - path: data/traits/physiology/haptocyst_discharge.yaml
    sha256: 10cda5738e472d2121fc8296a433362979634a734cc928adbacaf0531d8fbbad
    role: context
  - path: data/traits/physiology/trichocyst_discharge.yaml
    sha256: 43d0d85f753adc9bd8e384ec838f328f42e9493431973506203b83e74ddc8280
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
  - path: history/records/trichocyst_discharge/2026-10-08T160607Z-codex-c3f17a.yaml
    sha256: 6fbb1ef51c3a385f22fec96afa3f6ab3d8ce513e7053f2cf3419a4b32f59b588
    role: context
  - path: history/records/trichocyst_discharge/2026-12-16T075803Z-codex-dee983.yaml
    sha256: 9b5c14c87ab08d5fec0c8d04410616268f39aa331ae906f7d78edb9aa2c47ce9
    role: context
  - path: history/records/trichocyst_discharge/2026-12-27T045854Z-codex-0381f8.yaml
    sha256: 4cdfb59266ea8e69bf6bd0ffe3aa9b9a5983d5a1b7b76f77b692a6947b1ec28b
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
    sha256: f3c8165c210fb6cc53cc05edfd2b88fec58ac3f991a319b78551e6cba832cf4e
    role: context
  - path: pages/category/ecology.html
    sha256: 853c2d0dd848aa0cc1b00a97b4cd041472bbd5ec34d287535157942369feb08a
    role: context
  - path: pages/category/environment.html
    sha256: a51ed7a4b6870192b994d42669c865ec7f2cf511851a7c061bdc6e308e105903
    role: context
  - path: pages/category/genomics.html
    sha256: c1e26bb94b1389f82d5bd7e89b8000f514392bcd44e997f3a80bb57aa529b127
    role: context
  - path: pages/category/metabolism.html
    sha256: d79521080729c3b05d4099d91f88939d04ba5ced2853b3688a9e3220902e3ec4
    role: context
  - path: pages/category/morphology.html
    sha256: 3edc15c1a25c0bf71a36cf00aac51407171f4768893f22cdb828d747b86ca4d6
    role: context
  - path: pages/category/observation.html
    sha256: 9744645c3866589598ec90f14da48460cdd0eec3f2f144d0d725a8f018b0c38d
    role: context
  - path: pages/category/other.html
    sha256: d502fa20fead8942db6d97ce2d9dd87b931321505880b9bfdd041ea60daf3ad6
    role: context
  - path: pages/category/physiology.html
    sha256: 2f1a800b86b2e27b5dffddab0cfcb58edf0343e09c25c0c2e0d2ae62aa2041ce
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 2cb13dd8cf5b4a2e0b0769139bb8429b30e7b585d80705648d085202d8455389
    role: context
  - path: pages/category/upper.html
    sha256: 650d196280ac3024fe1bb1aa2600cc545d35fb05673e6433c25e785de4533ff6
    role: context
  - path: pages/data/traits.json
    sha256: d7ffda0652dce971fbd3aa57484e50e2a61724048188447d55ac9a20656ec33d
    role: context
  - path: pages/graph.html
    sha256: f6edccf24f0ff4f53e7825887a7a2887e3de31ffaced92a1222e6038d49fc520
    role: context
  - path: pages/index.html
    sha256: cdc8fdeec953ea77bf3ca5cb01032aab6d67169f9ad4cef7addd674455ccbdf9
    role: context
  - path: pages/map.html
    sha256: f04b320b1c99ecbd736e7323d9f5b188f94b87fa5fbec0fa356001388482f426
    role: context
  - path: pages/sequence-map.html
    sha256: c2e716c34e825c0e5cb66505c27c8ea42dd2f5006b54a55dd0d38f7fbfefad98
    role: context
  - path: pages/traits/physiology/trichocyst_discharge.html
    sha256: f53adecedc5883885a00cd5d3f05a8aded5df6da7af6a20e8153c3156483c582
    role: context
  - path: pages/umap.html
    sha256: 03eaa8b2609c75121297046cb370a5599e12de7c5f8db97bd38c758da0f8c403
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
    sha256: 3000da5e8f2cac95dcf66025a7cc8daefde000aaac896d2f12e17e900751d077
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 42d2b18b6a556edfef19b30b5a87ce98b8b1692c831fb71a46649147f4304a4d
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 4281474f3447aebcc80f197399dd5dfe6e90cee32cf985e134a5ed75f45a762d
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 022e5a4df0e59c83451a729c300b886ffe71cc8a4b1947c7ac5fe6c05e899a23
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
  - path: research/gravikinesis-causal-sources-2026-12-16.json
    sha256: df348dc77eb0f864c939496006fb01302c0bcfb2bdbc65851925e0a94e50cffb
    role: context
  - path: research/haptocyst_discharge-membranes-sources-2026-12-26.json
    sha256: 3b7eee5247bafb6be297a29eec54c281060ca196f10d95e8bad6fd8fadc24806
    role: context
  - path: research/trichocyst_discharge-causal-research-2026-12-15.md
    sha256: bec363a3d24a12218a11215eab07f19f0211ca4cebb022df6e9cf1c3cc714487
    role: context
  - path: research/trichocyst_discharge-causal-sources-2026-12-15.json
    sha256: d6a56a1c3fe5aed3d8e1d49c7e0128063cbc21fb5756408d31ddb00c4176dbc6
    role: context
  - path: research/trichocyst_discharge-expansion-research-2026-12-27.md
    sha256: 949f85b3b876bf24307de39dab0e1d79ad01a1247d9ae253a3aed0ae9410e4f5
    role: context
  - path: research/trichocyst_discharge-expansion-sources-2026-12-27.json
    sha256: a96feeef9fbac329fe84efdb2eda0e366e784083a55f5fc0ac3d165e44eadb60
    role: context
  - path: reviews/structured/20261216T091644Z-trichocyst-calmodulin-release/review.md
    sha256: e03fbfa9793bb6dfc859efbe0559d92d298a825b8cb37a234bf9816a8c0a187a
    role: context
  - path: reviews/structured/20261216T091644Z-trichocyst-calmodulin-release/review.yaml
    sha256: aadc279a51aeca9c10c5dc63a95574629632ccef8d76ae9d5b2df70fed5f2131
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_trichocyst_discharge_trait.py
    sha256: 90f90e8441bae24805e992012a2414c4e21dd0b8973c1011692b8a51681b213a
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
  - path: tests/test_add_trichocyst_discharge_trait.py
    sha256: 3c9c89a57afb27931acf05f460b60575430c4caf155304e6c2ab2e2991efbde7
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
  path: data/traits/physiology/trichocyst_discharge.yaml
  target_id: traitmech:000683
  label: trichocyst discharge
  ownership_note: Check whether expansion of the trichocyst matrix accounts for extrusion
    after fusion in Paramecium caudatum.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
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
  - traitmech:000683
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000683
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
  - traitmech:000683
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
  - traitmech:000683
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
  - traitmech:000683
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
  - traitmech:000683
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_trichocyst_discharge_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000683
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000683
  command: just validate-strict data/traits/physiology/trichocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The new species was also checked against the archived taxonomy entry.
  target_ids:
  - traitmech:000683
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
  - traitmech:000683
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
  - traitmech:000683
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified four excerpts from the archived Klauke article, the Knoll abstract
    and the Paramecium caudatum taxonomy entry.
  target_ids:
  - traitmech:000683
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered graph reproduces the two nodes and one edge. The calmodulin
    mechanism remains unchanged. Both coverage rows count the two examples at record
    level. Only the trichocyst row changed in the priority table.
  target_ids:
  - traitmech:000683
  command: .venv/bin/python $REVIEW_WORK/verify_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two earlier licensing warnings.
  target_ids:
  - traitmech:000683
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 117 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000683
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
  - traitmech:000683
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
  - traitmech:000683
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
  - traitmech:000683
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/trichocyst_discharge.yaml
  locator: Second graph and canonical example
  accessed_at: '2026-12-27T05:04:46Z'
  support: supports
  summary: The second graph links expansion of condensed trichocyst material to rapid
    expulsion in the wild-type laboratory cells. The cited mutant is a comparator.
  snapshot_sha256: 43d0d85f753adc9bd8e384ec838f328f42e9493431973506203b83e74ddc8280
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261216T091644Z-trichocyst-calmodulin-release/review.yaml
  locator: Calmodulin and discharge in Paramecium tetraurelia
  accessed_at: '2026-12-27T05:04:46Z'
  support: supports
  summary: The earlier graph covers site assembly in another species. It recognizes
    that membrane fusion can occur without discharge.
  snapshot_sha256: aadc279a51aeca9c10c5dc63a95574629632ccef8d76ae9d5b2df70fed5f2131
- evidence_id: cells
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Page 351, Figures 1–4 and page 352, Results
  accessed_at: '2026-12-27T05:04:46Z'
  support: supports
  summary: The wild-type images show expelled needles. Mutant cells display calcium
    transients without the corresponding release. Many trichocysts remain inside a
    responding wild-type cell.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: mode
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Page 353, membrane fusion without release
  accessed_at: '2026-12-27T05:04:46Z'
  support: supports
  summary: The authors distinguish rapid extrusion by decondensation from later loss
    of retained material. Mechanical disruption can confound interpretation of mutant
    material.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: marker
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Page 354, Figures 6 and 7
  accessed_at: '2026-12-27T05:04:46Z'
  support: supports
  summary: The extracellular fluorescent marker reaches material in the mutant. This
    observation establishes accessibility while the contents remain visible at the
    cortex.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: open
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Page 356, Figure 9a, c and e
  accessed_at: '2026-12-27T05:04:46Z'
  support: supports
  summary: Unstimulated mutant cells show profiles in which the membrane around a
    retained trichocyst is continuous with the cell membrane. They provide independent
    morphological evidence of opening.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: isolates
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Page 355, Results and page 357, Figure 10
  accessed_at: '2026-12-27T05:04:46Z'
  support: supports
  summary: In the comparison of isolated organelles, wild-type material expands into
    needles while the tnd1 preparation remains condensed. Only the living cells demonstrate
    passage to the outside.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: interpretation
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Pages 349 and 358, summary and discussion
  accessed_at: '2026-12-27T05:04:46Z'
  support: supports
  summary: The authors suggest defective calcium binding. The cause of the mutant
    phenotype and the mechanics of the molecular rearrangement remain unresolved.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: slow
  kind: primary_source
  reference: DOI:10.1016/0143-4160(93)90065-e
  locator: Knoll et al., PubMed abstract, PMID 7684653
  accessed_at: '2026-12-27T05:04:46Z'
  support: supports
  summary: Slower extrusion under other calcium conditions precedes resealing. The
    authors distinguish this from later cell death.
  snapshot_sha256: 1773e536b9661f1b7df754e923d13ad57b9053d566547065eb4289a6e874cc42
- evidence_id: taxon
  kind: database
  reference: source:uniprot:taxonomy-5885-json
  locator: Species and parent in UniProt Taxonomy
  accessed_at: '2026-12-27T05:04:46Z'
  support: supports
  summary: The active species 5885 belongs to Paramecium. The taxonomic record cannot
    identify the original culture.
  snapshot_sha256: d36b550ff9718645ed7a8ec756c7e679ef5c317ab32e684f2d9133f666393a46
- evidence_id: inventory
  kind: record_content
  reference: research/trichocyst_discharge-expansion-sources-2026-12-27.json
  locator: Source checksums and passage locators
  accessed_at: '2026-12-27T05:04:46Z'
  support: supports
  summary: Four short excerpts trace the physical explanation to the archived article.
    The inventory distinguishes the full paper from the earlier abstract.
  snapshot_sha256: a96feeef9fbac329fe84efdb2eda0e366e784083a55f5fc0ac3d165e44eadb60
assessments:
- assessment_id: identity
  area: identity
  topic: What establishes discharge?
  outcome: supported
  summary: Wild-type cells expel elongated contents to the exterior. An open membrane
    alone falls short of this endpoint. The parent remains exocytosis.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - record
  - cells
  - marker
  - open
- assessment_id: example
  area: grounding
  topic: Which cells supply the example?
  outcome: supported
  summary: The positive observation concerns wild-type Paramecium caudatum. The species
    identifier is distinct from that of the existing Paramecium tetraurelia example.
    The stock origin remains open.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - record
  - taxon
  - prior
  - cells
- assessment_id: matrix
  area: graph
  topic: How does expansion contribute to extrusion?
  outcome: supported
  summary: In an open trichocyst the condensed cargo lengthens into a needle as it
    emerges. The loss of this response in isolated mutant organelles, together with
    retention in open trichocysts in cells, supports a physical contribution after
    membrane fusion.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - cells
  - mode
  - open
  - isolates
- assessment_id: opening
  area: evidence
  topic: Which observations separate access from release?
  outcome: supported
  summary: The marker reaches retained contents. The separate sections show membrane
    continuity in unstimulated cells. The study does not track the same trichocyst
    through these assays.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - marker
  - open
  - mode
- assessment_id: times
  area: quantity
  topic: What do the timestamps mean?
  outcome: supported
  summary: The time labels in Figures 1–4 refer to snapshots of the cells. The review
    assigns no duration, force, fraction released or universal calcium threshold to
    a single trichocyst.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - cells
  - mode
  - slow
- assessment_id: limits
  area: scope
  topic: Does this explain all discharge?
  outcome: supported
  summary: The graph covers rapid extrusion. The slow response and the uncertain biochemical
    lesion limit extrapolation. A study in another species would need its own physical
    evidence.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - mode
  - interpretation
  - slow
- assessment_id: consistency
  area: consistency
  topic: Why keep two graphs?
  outcome: supported
  summary: The calmodulin study concerns formation of functional secretion sites.
    The added study addresses the fate of cargo after fusion. The two studies do not
    establish one causal chain in either species.
  target_ids:
  - traitmech:000683
  evidence_ids:
  - record
  - prior
  - inventory
findings: []
actions: []
links:
- research/trichocyst_discharge-expansion-sources-2026-12-27.json
- research/trichocyst_discharge-expansion-research-2026-12-27.md
- history/records/trichocyst_discharge/2026-12-27T045854Z-codex-0381f8.yaml
- reviews/structured/20261216T091644Z-trichocyst-calmodulin-release/review.yaml
limitations:
- The published panels illustrate the events. They do not yield a new estimate of
  force, single-organelle speed or release frequency.
- The example identifies the wild-type laboratory material at species rank. Its geographic
  origin and stock sequence remain unresolved.
- A calcium signal, an open membrane or expansion of an isolated matrix alone cannot
  establish cellular release. The molecular defect in tnd1 remains uncertain.
- The Knoll comparison used the archived abstract. Its timing and calcium conditions
  cannot be transferred to the wild-type images in the other study.
tags:
- microbiology
- trichocyst
- ciliate
```
