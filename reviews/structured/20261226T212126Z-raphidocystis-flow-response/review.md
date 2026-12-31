# What triggers axopodial withdrawal in Raphidocystis contractilis?

- Review: 20261226T212126Z-raphidocystis-flow-response
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T21:12:38Z
- Finished UTC: 2026-12-26T21:21:26Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The authors show that a mechanical disturbance of the fluid elicits rapid withdrawal. They attribute the trigger to shear. The inward force, sensor and local mechanical threshold remain unknown.

## Scope And Provenance

Review the experimentally elicited response, the two species examples and all thirteen excerpts.

Selection: Previous reviews examined the force that shortens a projection. The contrast between a liquid disturbance and gentle flow addresses a separate causal question about initiation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 33de6c9040bdd66eb035d8c51490ced5ba67f9c2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000682 | data/traits/physiology/rapid_axopodial_contraction.yaml | maintained | rapid axopodial contraction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000682 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000682 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000682 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000682 | The incremental audit reused the checked inventory. The new physical graph introduces no protein or accession. |
| ground nodes | passed | True | traitmech:000682 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000682 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000682 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000682 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000682 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000682 | The dashboard reflects the new curation timestamp and 967 records with graphs. |
| focused tests | passed | True | traitmech:000682 | All 363 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000682 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000682 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000682 | The structural canonical example audit passed with live resolution disabled. The local taxonomy comparison is recorded separately. |
| discussion and provenance tests | passed | True | traitmech:000682 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000682 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. The Raphidocystis example cites the physical stimulus study. The 1995 field isolate remains separately documented. |
| source check | passed | True | traitmech:000682 | Checked the video comparison, chamber controls and fixation panels in the original PDF. Verified historical names, the independent calcium observation and the limits of the force evidence. |
| product comparison | passed | True | traitmech:000682 | The rendered nodes, driver, edge and evidence match the source. Each graph report contains its expected changes, with one local physical stimulus label left without a more specific ontology identifier. The discussion index reflects the open question. |
| qc | passed | True | traitmech:000682 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000682 | The 128 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000682 | Both example names match the NCBI Taxonomy ontology from 12 July 2026. All 951 example IDs resolved. The same 91 label warnings occur on other records before and after this change. |
| Corpus priority tests | failed | False | traitmech:000682 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000682 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the axopodial contraction record changed priority, moving from graph construction to further development. |

## Scientific And Domain Assessments

### What shortened?

identity: supported. Targets: traitmech:000682.

In Figure 1 the projections radiate from the cell and withdraw together. The original observation concerns the axopodia. The evidence supports the existing definition and cellular contraction parent.

### Which species and culture?

grounding: supported. Targets: traitmech:000682.

The two names describe one species. The graph and revised example refer to the cells observed by Ikeda and colleagues. The 1995 example remains in the record evidence with its collection site. The species name cannot establish a shared isolate.

### What did the investigators change?

graph: supported. Targets: traitmech:000682.

The authors disturbed the liquid and recorded the ensuing withdrawal. In their chamber comparison gentle flow did not evoke it. The causal edge from fluid_motion_against_raphidocystis to rapid_axopodial_contraction_trait covers this physical stimulus. The attribution to fluid shear follows the authors. The local stress was not measured.

### Could short projections reflect preservation?

scope: supported. Targets: traitmech:000682.

Yes. The preservation comparison shows that some fixed cells have short projections even with gentle delivery. The causal claim rests on the video observations in living cells.

### Can the panels establish speed?

evidence: unknown. Targets: traitmech:000682.

The length difference and scale bar establish an extent of shortening. The interval between panels is unspecified and the frame rates differ in the paper. The rate in the earlier abstract cannot supply this missing time.

### What pulls the projections inward?

evidence: unknown. Targets: traitmech:000682.

The calcium requirement does not identify a receptor or the structure producing force. Force measurements in another genus cannot resolve this question. The trigger does not establish a common mechanism for feeding and stimulation.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/rapid_axopodial_contraction.yaml; Physical driver and trait node of rapid_axopodial_contraction_fluid_stimulus | supports | The graph asks what can initiate rapid retraction in the living Raphidocystis cell. The force inside the projections remains an open question. The scope covers the physical stimulus in this species. |
| prior | reviews/structured/20261226T194703Z-actinophrys-feeding/review.yaml; Actinophrys feeding and the origin of force | context_only | The preceding review concerned a different organism. A change in its tubules and the contraction of an isolated preparation do not identify a force generator in Raphidocystis. |
| live | DOI:10.4467/16890027AP.20.001.12157; Ikeda et al. (2020), page 3, Video microscopy and Results, and Figure 1A–B on page 4 | supports | A disturbance of the liquid triggered synchronous withdrawal of the axopodia. The authors report a final length below one tenth of the initial value. The arrow in B marks apparent widening. The arrowheads in A mark kinetocysts. |
| flow | DOI:10.4467/16890027AP.20.001.12157; Pages 3 and 5, Evaluation of fixation procedures and Figure 3 | supports | The authors varied the flow of medium past the cells and describe a range without rapid contraction. The diagram shows the chamber. It does not plot contractile responses. |
| shear | DOI:10.4467/16890027AP.20.001.12157; Page 2, motivation for the chamber, and page 8, opening of Discussion | supports | The authors describe a physical stimulus caused by the motion of the liquid. They identify fluid shear as a trigger. The chamber measurements cannot establish the value of stress at the cell surface. |
| fixed | DOI:10.4467/16890027AP.20.001.12157; Page 5, Results and Figure 4A–D on page 6 | context_only | Length varied with the preservation conditions even under gentle delivery. The long projections in panel D contrast with the short outlines in A–C. The separate observations of living cells establish retraction. |
| rate | DOI:10.4467/16890027AP.20.001.12157; Page 1 abstract, page 3 Methods and page 4 caption | context_only | The abstract refers to 30 frames per second. The video method gives 25. Figure 1 identifies the two endpoints and gives a length scale without a time between the panels. |
| calcium | DOI:10.2108/zsj.20.1367; Khan et al. (2003), PMID 14624035, first two sentences of the abstract | supports | This study reports induction by stimulation and a requirement for extracellular calcium. The abstract leaves the site of action unresolved. Its speed estimate belongs to that study. |
| origin | DOI:10.1111/j.1550-7408.1995.tb01581.x; Kinoshita et al. (1995), Crossref abstract | context_only | The original description ties a feeding response to an isolate from a brackish pond in Hiroshima. The later study does not document that lineage for its cells. |
| taxonomy | NCBI Taxonomy ontology 2026-07-12; NCBITaxon:2792838, parent NCBITaxon:2126174, and NCBITaxon:238771 | supports | The older combination Raphidiophrys contractilis resolves to Raphidocystis contractilis. The parent genus and synonym agree with UniProt Taxonomy. Actinophrys sol resolves separately. |
| archive | Local literature catalog and worktree source inventory; Heliozoans, spellings of Raphidocystis, contraction, shear, publication identifiers and the species identifier | context_only | There were 39 worktree matches and five additional library text matches. The latter included unrelated name fragments, an identification in a figure and a plant study. None added a measurement of the physical trigger in this species. |

## Limits And Additional Notes

- The physical graph explains induction by moving liquid in Raphidocystis contractilis. Neither the local shear stress nor the inward force on one projection was measured.
- The Results give a range of flows without contraction. The paper supplies no response curve or universal threshold.
- The abstract mentions 30 frames per second. The video method on page 3 gives 25. The images establish the change in length without resolving the speed.
- The role of calcium comes from a separate study available as an abstract. A common culture across studies and a specific intracellular mechanism remain unverified.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T212126Z-raphidocystis-flow-response
kind: record
repository: CultureBotAI/TraitMech
title: What triggers axopodial withdrawal in Raphidocystis contractilis?
started_at: '2026-12-26T21:12:38Z'
finished_at: '2026-12-26T21:21:26Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the live and fixed comparisons, the figures
    and the abstract against the Methods. No independent human review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The authors show that a mechanical disturbance of the fluid elicits rapid
  withdrawal. They attribute the trigger to shear. The inward force, sensor and local
  mechanical threshold remain unknown.
scope:
  description: Review the experimentally elicited response, the two species examples
    and all thirteen excerpts.
  selection: Previous reviews examined the force that shortens a projection. The contrast
    between a liquid disturbance and gentle flow addresses a separate causal question
    about initiation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000682
  exclusions:
  - target: Intracellular force generation
    reason: The mechanical stimulus does not identify the force generator.
  - target: Kinetics of shortening
    reason: The elapsed time between images remains unresolved.
source:
  git_revision: 33de6c9040bdd66eb035d8c51490ced5ba67f9c2
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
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
    sha256: 2afed9f341f05de8b77754a1e0e0d94ca1bfcbcd0ef492c058be2e937dda64c5
    role: context
  - path: app/dashboard/priority.html
    sha256: f9a193c997c2c5dcdb9b10c59e73cd59e3093ff57e77786d311afa1e25858c09
    role: context
  - path: app/dashboard/priority.json
    sha256: 4855171981b4f0defc74cf8ef1e721a39ce5959e57c921d16b78125504c7d21d
    role: context
  - path: app/discussions/data.js
    sha256: 90156689d346ffc41f1b4dc36d5bd977920ab9169f647652f96493a9f8f8c00c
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
  - path: dashboard/coverage.png
    sha256: 7aea291840548bf63a7235bf8ee0aea26147ae55c5e9645d5916451399769c10
    role: context
  - path: dashboard/index.html
    sha256: 9886a3f3e35fd3efed7c295f38daad080a49d2df820e52a98f752fa44698014a
    role: context
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: c1c20a84087a4a2a011a538a0ff5ba870d4a1db2915420a0c83e5fc7a6cbe4b8
    role: context
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: f05e6d39f7a8e7cf0922d0065a9ab82c642ad36f6a8f5bd6608a52da103ad289
    role: context
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 09ded6349c9a26a9cbbc4916cb5c9878f7035c5295b083c6afc5b080e12b7aad
    role: target
  - path: data/traits/physiology/stalk_contraction.yaml
    sha256: abdb5e4362d1a3b26c0fd27d1afe8bb7547635cf7d985b24f22958f7a74944e2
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
  - path: history/records/rapid_axopodial_contraction/2026-10-08T145708Z-codex-2f9679.yaml
    sha256: 3888a98801b3ad44dc19ef29445f8d433af27a82fcf16d1e7470f19d131c031d
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-10-14T223943Z-codex-966313.yaml
    sha256: 410b41709cf405543a4acd60c075e0c4e5ad9c51546474f50bead509a6de01f6
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T084148Z-codex-71a579.yaml
    sha256: 5fd83215a683cf769b05bef93d9030ede0a212c9c247b8d693bb0ca34c043038
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T104109Z-codex-0a46c7.yaml
    sha256: 3bed6a9877f00875f0aede249396406c2ba22e1aa1db7ac5789c3c89d33b8a30
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T194131Z-codex-c9b959.yaml
    sha256: d6fd0829344e0abfa278ebac8673612f11335ef20baafc21b1e8b4c443e9dfc2
    role: context
  - path: history/records/rapid_axopodial_contraction/2026-12-26T211534Z-codex-cc5873.yaml
    sha256: a3735a529b5b0c76a77e137e8a44014fa35b104b97ec8f5d697c4eded986c833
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
    sha256: fae98ae37d0ef9e62f1b4ed4de55412896877fad29c59eff0d8390d0f298e91a
    role: context
  - path: pages/category/ecology.html
    sha256: 1219e255d54014df0cb1e9281f73a4ec09623eb0f3cbb86a4d12056ec4dda121
    role: context
  - path: pages/category/environment.html
    sha256: ba1a8d7f833824d78ed6e684fed4e4e73845bcf5629740f01975b1e329b5a593
    role: context
  - path: pages/category/genomics.html
    sha256: 4a321c9e16e4e80d739e82fddd5d8b3d3d0c8d36d13657023de31ce70a67b77c
    role: context
  - path: pages/category/metabolism.html
    sha256: e318ecf158f9d540527c5f385776baf06a3b5836db844deb864df2ec059470eb
    role: context
  - path: pages/category/morphology.html
    sha256: 3a3ff394c9877ccf90557e156b881fb8c0ca40eb2210664ca73993e17a5922d1
    role: context
  - path: pages/category/observation.html
    sha256: 5e26638d328fa4050397c56ad10f331244af1c4f0d7018a4a884c46b9c76161b
    role: context
  - path: pages/category/other.html
    sha256: 86f02fdbcfb7d4f85e684dd9be310aff097884756fb747f24d2dd636e1777d0f
    role: context
  - path: pages/category/physiology.html
    sha256: 8e6830dff136a301ae968c0079bdc293e56d8e79af2a6d08678a95cbf489c098
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 99b02ca8d019b0508d6badb66884e738876bf6e88affed78b93dcfed2cee0c58
    role: context
  - path: pages/category/upper.html
    sha256: 4e8fb0eac40981b3354845c747fb0d61bf5c7c439dadb1e4511aaf3a9d0cea8d
    role: context
  - path: pages/data/traits.json
    sha256: 5fcd5336ca5f7c5e1dfcd09b4ef65899d40ee33268bcf17582498083bee9711d
    role: context
  - path: pages/graph.html
    sha256: f5fa06d98701f30f9d3baa0cb69fc6c36ea4bc6593c33083db7e1e79af4e6064
    role: context
  - path: pages/index.html
    sha256: 051d9e5047b2b09eb6bcf840c7317f3a2560d09d4dc4a51da5d0bb9609200f99
    role: context
  - path: pages/map.html
    sha256: 2c9c58d7038e1ec9e129ff29926911be935f590dee4229ef23c6750621628350
    role: context
  - path: pages/sequence-map.html
    sha256: f535b97b34ad696f9167965e2aa791a9bc7067d1b4e36b4c4f2d078bfbf89d6e
    role: context
  - path: pages/traits/physiology/rapid_axopodial_contraction.html
    sha256: 67cfab5ddebe98a712fe568a9d88127171d5a3a4a71595d5b0c30b6ff143e0d5
    role: context
  - path: pages/umap.html
    sha256: 56da509f4268cd3ccf2835a7fb185c7e59f94099bbf38a721d09354cd8d0b2b0
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 887ea9a4a8184bc3bae7649ee8bc54d411688d393fa15ea1535962a952fdba18
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 4bb21ae45b28f65cac4e8f1286bea2371f35a9c397551e7a268a9f1225c763d8
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c7585dd5d1f7526fe284f406d89aaf571904adcc198002e2d9daf178ae954dc3
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 7b4c6e82507bdca61da7aa57f1094fcee69b79efdddae4c7fa2e28bf86785202
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: ec26c3c3c32a3b004a52235547066e8815e2d5748645458ad6920e579b0ec672
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/cellular_contraction-causal-research-2026-12-15.md
    sha256: ae55dcf3877cd6d23eed8474de7183455844379e69406a7c0e5eabcea1b76704
    role: context
  - path: research/cellular_contraction-causal-sources-2026-12-15.json
    sha256: af8059975937e9ef53d826f593ab9877dc58fd74d1714f5bfdf8d8b453d6c892
    role: context
  - path: research/cellular_contraction-causal-sources-2026-12-26.json
    sha256: 6e4dd24fad515fb6d6a2ae04f706097f1353928665c104125bdfae3fa7641a1b
    role: context
  - path: research/rapid_axopodial_contraction-example-research-2026-12-26.md
    sha256: 8711b96b184f1788154ead406f31ec3b12bc6c69cfdff3642e4f1b00ba270165
    role: context
  - path: research/rapid_axopodial_contraction-example-sources-2026-12-26.json
    sha256: 40ad4f51f32d8a445bc1019d23ed349df2c419623bd62cb54da45f690b0c60a3
    role: context
  - path: research/rapid_axopodial_contraction-flow-research-2026-12-26.md
    sha256: a9a67f68f272fd13547770048e0cd85f4b7c96c0200d06b86d9797a4c8c37028
    role: context
  - path: research/rapid_axopodial_contraction-flow-sources-2026-12-26.json
    sha256: 7555cc555bc24891c4a3ed834fb21a118149d0d58de925f76ffcf5801cc80266
    role: context
  - path: research/rapid_axopodial_contraction-force-research-2026-12-26.md
    sha256: 02f25d998f6d2f8b338c9ca26b886e38668c1d0bfdf6293f74564ae9168464e2
    role: context
  - path: research/rapid_axopodial_contraction-force-sources-2026-12-26.json
    sha256: 089254031137007762dd0ac286303441880d0227cee077e33acf0c5bb71ae6cc
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.json
    sha256: 1492eba197d53f7b857ff473e9a4cfdcab596c9d11aced9cd7d901a0daafcc78
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.md
    sha256: 7b81947e1f2be2ea20d31021b18407d961b986fd75a07c2438f0a5cc412e0992
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.json
    sha256: b4d4b7614389e269de003435ca97c35056900c1fef1705a69e9550b6a8ff905d
    role: context
  - path: research/rapid_axopodial_contraction-mechanism-followup-2026-12-19.md
    sha256: 680852a11b0ae80d5c9df89cb22b22ad5d5384f39429e49a23cb3d72dbee4fdd
    role: context
  - path: research/rapid_axopodial_contraction-timing-research-2026-12-26.md
    sha256: 2f9f32abd9c69967e85dd1095451e906fe398b53de63c0c9a5ee8d4fb5247d17
    role: context
  - path: research/rapid_axopodial_contraction-timing-sources-2026-12-26.json
    sha256: f899f6222111d04500593b37ba9c64d18f64086426f7370088d51cdc719a0d4f
    role: context
  - path: reviews/structured/20261226T084933Z-raphidocystis-feeding-response/review.md
    sha256: 6af6e8099054f81b6424e64745b61917c27fa2bb392cf4e713b17f8bf72e744d
    role: context
  - path: reviews/structured/20261226T084933Z-raphidocystis-feeding-response/review.yaml
    sha256: d3a232325ea2e5742ff0abae92fe0e57b60b60b1551e893e921e67fc81f7db21
    role: context
  - path: reviews/structured/20261226T104625Z-axopodial-shrinkage-and-stalk-length/review.md
    sha256: 08086bb8b5daa2f513a9ea051106d5578d3628fc963dfa5d47b2e30df19e9398
    role: context
  - path: reviews/structured/20261226T104625Z-axopodial-shrinkage-and-stalk-length/review.yaml
    sha256: 219c4edbc8ba51cdd3d0a94eae16576d352b156b6295161f8cb53c5424e6d8c7
    role: context
  - path: reviews/structured/20261226T194703Z-actinophrys-feeding/review.md
    sha256: 7fdb2a9c05e6703dea71ee2d79f0d660e08302da130f1d0836b08de89d89a83d
    role: context
  - path: reviews/structured/20261226T194703Z-actinophrys-feeding/review.yaml
    sha256: 345486050f9b313ec9a274153f4c8da74f7bbd8c6a5ea6be6a713ecd5488eca8
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_axopodial_contraction_trait.py
    sha256: 2daf4026bfbe3bda9c5bf42a27c235eac1bd720e81ee93548a3e3d15b935ba64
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
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_axopodial_contraction_trait.py
    sha256: a5fabdbd5b528f183a9cd3c2532e6f9c70d75937f1baeb0899bdaa9c797b29ae
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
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
  path: data/traits/physiology/rapid_axopodial_contraction.yaml
  target_id: traitmech:000682
  label: rapid axopodial contraction
  ownership_note: Assess the physical trigger of rapid shortening in Raphidocystis
    contractilis. Distinguish induced retraction in a living cell from preservation
    artifacts and from the unresolved source of contractile force.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The new physical graph
    introduces no protein or accession.
  target_ids:
  - traitmech:000682
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000682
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
  - traitmech:000682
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
  - traitmech:000682
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 967 records with
    graphs.
  target_ids:
  - traitmech:000682
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 363 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000682
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_axopodial_contraction_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000682
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000682
  command: just validate-strict data/traits/physiology/rapid_axopodial_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The local taxonomy comparison is recorded separately.
  target_ids:
  - traitmech:000682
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
  - traitmech:000682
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
    definition and hierarchy are unchanged. The Raphidocystis example cites the physical
    stimulus study. The 1995 field isolate remains separately documented.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-flow-m5-v1717/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the video comparison, chamber controls and fixation panels in the
    original PDF. Verified historical names, the independent calcium observation and
    the limits of the force evidence.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-flow-m5-v1717/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered nodes, driver, edge and evidence match the source. Each graph
    report contains its expected changes, with one local physical stimulus label left
    without a more specific ontology identifier. The discussion index reflects the
    open question.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-flow-m5-v1717/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000682
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 128 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-flow-m5-v1717/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: Both example names match the NCBI Taxonomy ontology from 12 July 2026.
    All 951 example IDs resolved. The same 91 label warnings occur on other records
    before and after this change.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-flow-m5-v1717/resolve.py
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
  - traitmech:000682
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the axopodial contraction record changed priority, moving
    from graph construction to further development.
  target_ids:
  - traitmech:000682
  command: .venv/bin/python .temp/causal-20261210/axopod-flow-m5-v1717/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/rapid_axopodial_contraction.yaml
  locator: Physical driver and trait node of rapid_axopodial_contraction_fluid_stimulus
  accessed_at: '2026-12-26T21:21:26Z'
  support: supports
  summary: The graph asks what can initiate rapid retraction in the living Raphidocystis
    cell. The force inside the projections remains an open question. The scope covers
    the physical stimulus in this species.
  snapshot_sha256: 09ded6349c9a26a9cbbc4916cb5c9878f7035c5295b083c6afc5b080e12b7aad
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T194703Z-actinophrys-feeding/review.yaml
  locator: Actinophrys feeding and the origin of force
  accessed_at: '2026-12-26T21:21:26Z'
  support: context_only
  summary: The preceding review concerned a different organism. A change in its tubules
    and the contraction of an isolated preparation do not identify a force generator
    in Raphidocystis.
  snapshot_sha256: 345486050f9b313ec9a274153f4c8da74f7bbd8c6a5ea6be6a713ecd5488eca8
- evidence_id: live
  kind: primary_source
  reference: DOI:10.4467/16890027AP.20.001.12157
  locator: Ikeda et al. (2020), page 3, Video microscopy and Results, and Figure 1A–B
    on page 4
  accessed_at: '2026-12-26T21:21:26Z'
  support: supports
  summary: A disturbance of the liquid triggered synchronous withdrawal of the axopodia.
    The authors report a final length below one tenth of the initial value. The arrow
    in B marks apparent widening. The arrowheads in A mark kinetocysts.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: flow
  kind: primary_source
  reference: DOI:10.4467/16890027AP.20.001.12157
  locator: Pages 3 and 5, Evaluation of fixation procedures and Figure 3
  accessed_at: '2026-12-26T21:21:26Z'
  support: supports
  summary: The authors varied the flow of medium past the cells and describe a range
    without rapid contraction. The diagram shows the chamber. It does not plot contractile
    responses.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: shear
  kind: primary_source
  reference: DOI:10.4467/16890027AP.20.001.12157
  locator: Page 2, motivation for the chamber, and page 8, opening of Discussion
  accessed_at: '2026-12-26T21:21:26Z'
  support: supports
  summary: The authors describe a physical stimulus caused by the motion of the liquid.
    They identify fluid shear as a trigger. The chamber measurements cannot establish
    the value of stress at the cell surface.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: fixed
  kind: primary_source
  reference: DOI:10.4467/16890027AP.20.001.12157
  locator: Page 5, Results and Figure 4A–D on page 6
  accessed_at: '2026-12-26T21:21:26Z'
  support: context_only
  summary: Length varied with the preservation conditions even under gentle delivery.
    The long projections in panel D contrast with the short outlines in A–C. The separate
    observations of living cells establish retraction.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: rate
  kind: primary_source
  reference: DOI:10.4467/16890027AP.20.001.12157
  locator: Page 1 abstract, page 3 Methods and page 4 caption
  accessed_at: '2026-12-26T21:21:26Z'
  support: context_only
  summary: The abstract refers to 30 frames per second. The video method gives 25.
    Figure 1 identifies the two endpoints and gives a length scale without a time
    between the panels.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: calcium
  kind: primary_source
  reference: DOI:10.2108/zsj.20.1367
  locator: Khan et al. (2003), PMID 14624035, first two sentences of the abstract
  accessed_at: '2026-12-26T21:21:26Z'
  support: supports
  summary: This study reports induction by stimulation and a requirement for extracellular
    calcium. The abstract leaves the site of action unresolved. Its speed estimate
    belongs to that study.
  snapshot_sha256: f593a184330271a335cdf4c8de934254f80be97dfaa692959a6901024c7509da
- evidence_id: origin
  kind: primary_source
  reference: DOI:10.1111/j.1550-7408.1995.tb01581.x
  locator: Kinoshita et al. (1995), Crossref abstract
  accessed_at: '2026-12-26T21:21:26Z'
  support: context_only
  summary: The original description ties a feeding response to an isolate from a brackish
    pond in Hiroshima. The later study does not document that lineage for its cells.
  snapshot_sha256: ddc6fbce17e907a44f54dadfe1cceef402c0ec83c9469ee9c0c066b4dd114d23
- evidence_id: taxonomy
  kind: authority
  reference: NCBI Taxonomy ontology 2026-07-12
  locator: NCBITaxon:2792838, parent NCBITaxon:2126174, and NCBITaxon:238771
  accessed_at: '2026-12-26T21:21:26Z'
  support: supports
  summary: The older combination Raphidiophrys contractilis resolves to Raphidocystis
    contractilis. The parent genus and synonym agree with UniProt Taxonomy. Actinophrys
    sol resolves separately.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: archive
  kind: search
  reference: Local literature catalog and worktree source inventory
  locator: Heliozoans, spellings of Raphidocystis, contraction, shear, publication
    identifiers and the species identifier
  accessed_at: '2026-12-26T21:21:26Z'
  support: context_only
  summary: There were 39 worktree matches and five additional library text matches.
    The latter included unrelated name fragments, an identification in a figure and
    a plant study. None added a measurement of the physical trigger in this species.
  snapshot_sha256: 40c13b0f2ff746abd66667d5c4d60b0da52d57d0f9582b22c9e8352555b68abf
  search_scope: Screened 4,966 retained worktree texts including ignored paths and
    1,486 additional library objects. The search used existing text layers, with no
    OCR or retrieval. Figures and captions were inspected in the retained primary
    paper.
assessments:
- assessment_id: identity
  area: identity
  topic: What shortened?
  outcome: supported
  summary: In Figure 1 the projections radiate from the cell and withdraw together.
    The original observation concerns the axopodia. The evidence supports the existing
    definition and cellular contraction parent.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - record
  - live
- assessment_id: example
  area: grounding
  topic: Which species and culture?
  outcome: supported
  summary: The two names describe one species. The graph and revised example refer
    to the cells observed by Ikeda and colleagues. The 1995 example remains in the
    record evidence with its collection site. The species name cannot establish a
    shared isolate.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - origin
  - taxonomy
  - live
- assessment_id: trigger
  area: graph
  topic: What did the investigators change?
  outcome: supported
  summary: The authors disturbed the liquid and recorded the ensuing withdrawal. In
    their chamber comparison gentle flow did not evoke it. The causal edge from fluid_motion_against_raphidocystis
    to rapid_axopodial_contraction_trait covers this physical stimulus. The attribution
    to fluid shear follows the authors. The local stress was not measured.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - record
  - live
  - flow
  - shear
- assessment_id: artifact
  area: scope
  topic: Could short projections reflect preservation?
  outcome: supported
  summary: Yes. The preservation comparison shows that some fixed cells have short
    projections even with gentle delivery. The causal claim rests on the video observations
    in living cells.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - fixed
  - live
  - flow
- assessment_id: speed
  area: evidence
  topic: Can the panels establish speed?
  outcome: unknown
  summary: The length difference and scale bar establish an extent of shortening.
    The interval between panels is unspecified and the frame rates differ in the paper.
    The rate in the earlier abstract cannot supply this missing time.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - rate
  - calcium
  - live
- assessment_id: force
  area: evidence
  topic: What pulls the projections inward?
  outcome: unknown
  summary: The calcium requirement does not identify a receptor or the structure producing
    force. Force measurements in another genus cannot resolve this question. The trigger
    does not establish a common mechanism for feeding and stimulation.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - calcium
  - prior
  - origin
  - archive
findings: []
actions: []
links:
- research/rapid_axopodial_contraction-flow-sources-2026-12-26.json
- research/rapid_axopodial_contraction-flow-research-2026-12-26.md
- history/records/rapid_axopodial_contraction/2026-12-26T211534Z-codex-cc5873.yaml
- reviews/structured/20261226T104625Z-axopodial-shrinkage-and-stalk-length/review.yaml
- research/rapid_axopodial_contraction-force-sources-2026-12-26.json
- reviews/structured/20261226T194703Z-actinophrys-feeding/review.yaml
limitations:
- The physical graph explains induction by moving liquid in Raphidocystis contractilis.
  Neither the local shear stress nor the inward force on one projection was measured.
- The Results give a range of flows without contraction. The paper supplies no response
  curve or universal threshold.
- The abstract mentions 30 frames per second. The video method on page 3 gives 25.
  The images establish the change in length without resolving the speed.
- The role of calcium comes from a separate study available as an abstract. A common
  culture across studies and a specific intracellular mechanism remain unverified.
tags:
- microbiology
- heliozoa
- physical-mechanism
- contraction
```
