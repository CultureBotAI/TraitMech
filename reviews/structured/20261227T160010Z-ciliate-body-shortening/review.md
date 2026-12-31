# What triggers body shortening in Stentor and what does the Spirostomum mesh explain?

- Review: 20261227T160010Z-ciliate-body-shortening
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T15:46:18Z
- Finished UTC: 2026-12-27T16:00:10Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Mechanical and electrical stimuli each elicit shortening in Stentor. Two Spirostomum species illustrate the broader trait. The model of shortening along a mesh remains an explanation to test. The original Stentor controls and two numerical discrepancies remain unresolved.

## Scope And Provenance

Review the added stimuli and check whether the Spirostomum measurements establish a mechanism for whole-cell shortening.

Selection: The earlier review left force generation unresolved. The archived comparison of mesh geometries and the manuscript descriptions of stimulus responses address different parts of that question.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0f6d34e69fe89b817c443be377256ab0ef37ab38.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000728 | data/traits/physiology/cell_body_contraction.yaml | maintained | cell-body contraction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000728 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000728 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000728 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000728 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000728 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000728 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000728 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000728 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000728 | The UniProt audit reported no findings for 635 uses. |
| ground nodes | passed | True | traitmech:000728 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000728 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000728 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000728 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000728 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000728 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000728 | The index now reports the mesh hypothesis reference for the existing question. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000728 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000728 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000728 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000728 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000728 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000728 | All 416 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000728 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000728 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000728 | All 973 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000728 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000728 | The trial passed. The validator rejected a missing source reference, an invalid support value, a physical driver on a molecular graph and an unknown node type. |
| source check | passed | True | traitmech:000728 | All six selected quotations match their source paragraphs. The Results and Figure 6B caption disagree on the number of trials. The published lateral mesh means imply a different percentage from the text. |
| rendered | passed | True | traitmech:000728 | The page shows six connected nodes and five edges. Both pulse and mechanical branches reach the measured response. The earlier genetic edges and protein rows remain unchanged. |
| taxonomy | passed | True | traitmech:000728 | All 973 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000728 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000728 | All 118 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000728 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000728 | Both versions give the same 20 recommendations for pH and salinity traits. Only the priority row for cell-body contraction changed. Its recommended action stayed the same. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which cell part contracts?

scope: supported. Targets: traitmech:000728.

Each example concerns the body of a ciliate. The graph applies to Stentor. The other examples cover two independently identified species.

### What do the two paths explain?

graph: supported. Targets: traitmech:000728.

Pipetting or tapping and an electrical pulse each elicit shortening in control cells. The two inputs converge on a measured process. The arrows leave the molecular connection between stimulus and force open.

### Which comparisons can be made across assays?

evidence: supported. Targets: traitmech:000728.

A partial shortening contributes to the length comparison but fails the full-response criterion. Timing after a tap concerns completion among responding cells. Neither measure can be substituted for the probability of a response. The trial count for pipetting is unresolved.

### How much did the mesh dimensions differ?

evidence: supported. Targets: traitmech:000728.

The reported lateral means imply about 22% shortening. Values within half a unit of the last reported decimal imply roughly 19.7% to 24.7%. The text gives 30%. Report the means and the discrepancy. Repeated segments are nested in cells.

### Does the evidence establish that mesh shortening causes body shortening?

graph: supported. Targets: traitmech:000728.

The direction of pitch change favors the intersecting helices over the alternative. The model imposes shorter rest lengths. The observed motion of the cell outline cannot establish local force or bundle motion in a named species. Keep this as a hypothesis.

### Does the source comparison close the earlier finding?

consistency: concern. Targets: traitmech:000728.

The captions and Results differ in trial count. The original Stentor figures and controls still need inspection. The studies of other species cannot settle those questions.

## Findings

### yan-original-asset-assessment: Required original-asset assessment remains incomplete

major / open / confirmed; issue key: cell-body-contraction-yan-original-asset-assessment.

The manuscript supports the two stimulus responses. Figure 6B and the Results disagree about the number of pipetting trials. The original Figure 6 panels and supplemental controls still require inspection to evaluate sampling, cross-depletion and antibody specificity.

## Recommended Actions And Acceptance Checks

### inspect-yan-original-assets

Obtain the exact final-paper original figures and supplementary controls through legal access and reassess the bounded contributions.

- Verify publication and asset identity; inspect original figure pixels, captions and supplementary controls rather than a challenge response or metadata-only retrieval.
- Resolve or explicitly retain the antibody, cross-RNAi, trial-count and caption limits without promoting reference sequences to authenticated assay-stock proteins.
- Save a new linked scientific review with this same issue key and predecessor identity. Apply any necessary record correction through the guarded writer, both histories, maintained regeneration and full QC.
- Do not close the gap from source registration, deterministic validation, or this preparation alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/cell_body_contraction.yaml; Stentor mechanism, its two additional stimulus edges, examples and open discussion | supports | The existing Stentor process has two alternative inputs. Each connects to the observed response. Both Spirostomum examples illustrate whole-cell shortening and neither supplies protein evidence for Stentor. |
| mechanical | DOI:10.1016/j.cub.2026.06.062; PMC13637444.1, Results S7, STAR Methods and Figure 6B and C captions | supports | Roughly 87% of controls shortened after pipetting. The Results say four trials and the caption says three. After a mechanical tap, timing began at the onset of movement. It measures completion time. |
| electrical | DOI:10.1016/j.cub.2026.06.062; PMC13637444.1, Electrical Pulse Assay, Results S7 and Figure 6D–G captions | supports | Control cells responded under both pulse conditions. Full responses counted toward the contraction fraction. The length analysis also included partial responders. Cells that failed to contract were excluded from that analysis. |
| sampling | DOI:10.1073/pnas.2601408123; Results for Figure 1, paragraphs on body dimensions, microtubules and the myoneme mesh | supports | The short and long groups have different cell counts for body dimensions. The lateral mesh means imply 22.2% relative shortening. Rounding to one decimal place cannot account for the reported 30%. The longitudinal means agree with the reported 24%. |
| geometry | DOI:10.1073/pnas.2601408123; Original Figures 1, 2 and 6 on pages 3, 4 and 9 | supports | The mean pitch angle falls and the angle within a mesh unit rises. The two simulated arrangements differ in the predicted sign of the pitch change. Figure 6C depicts a possible series arrangement along the long axis. |
| model | DOI:10.1073/pnas.2601408123; Supplement pages 5–6, Figure S4 on page 13 and Table S2 on page 21 | supports | The reported uncertainty uses averages for individual cells. The model changes preferred strand lengths. Fitted parameters cannot establish the temporal order of changes in a live cell. |
| minus | DOI:10.1126/sciadv.add6550; PMC9946354.1, Methods on the East Lake culture, Figure 1 caption and Results on contraction and viability | supports | The authors identified their isolate by morphology, staining and small-subunit ribosomal DNA and report responses in viable cells. Figure 1A shows both cell shapes. The optical reconstruction in B concerns microtubules. |
| motion | DOI:10.1073/pnas.2217737120; PMC10288572.1, Figure 4 caption and culture source | supports | The contours and measured midlines show a change of length with staggered movement of the ends. The simulated curve is distinct. The study identifies the genus and does not track individual mesh units. |
| taxa | obo:ncbitaxon/2026-07-12/ncbitaxon.owl; Species 37688 and 402029 under genus 37867 | supports | Both names resolve to distinct species in the same genus. The historical related name for S. minus does not justify combining the two stocks. |
| earlier | reviews/structured/20261215T223331Z-cell-body-contraction-stentor-contributions/review.yaml; Open assessment of Yan figures and supplemental controls | context_only | The earlier review identified missing original assets. The present check of the manuscript does not assess the original plots, antibody specificity or cross-depletion controls. |

## Limits And Additional Notes

- The final Yan figure images and supplemental controls still require inspection. The pipetting trial count remains unresolved.
- Neither stimulus establishes a molecular route to force generation. The genetic evidence and reference sequences stay specific to Stentor.
- The archived fixed-cell comparison, genus-level movie analysis and model do not demonstrate a sequence of changes in the mesh of either named species.
- These are bounded archived search results. No claim of absence in current databases.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.
- The source inventory preserves earlier pending library status. Both stimulus nodes have descriptive labels. The maintained mapping supplied no exact identifier.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T160010Z-ciliate-body-shortening
kind: record
repository: CultureBotAI/TraitMech
title: What triggers body shortening in Stentor and what does the Spirostomum mesh
  explain?
started_at: '2026-12-27T15:46:18Z'
finished_at: '2026-12-27T16:00:10Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked native article text, selected figures and
    supplemental pages, taxonomic identities, reported means and the rendered graph.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Mechanical and electrical stimuli each elicit shortening in Stentor. Two
  Spirostomum species illustrate the broader trait. The model of shortening along
  a mesh remains an explanation to test. The original Stentor controls and two numerical
  discrepancies remain unresolved.
scope:
  description: Review the added stimuli and check whether the Spirostomum measurements
    establish a mechanism for whole-cell shortening.
  selection: The earlier review left force generation unresolved. The archived comparison
    of mesh geometries and the manuscript descriptions of stimulus responses address
    different parts of that question.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000728
  exclusions:
  - target: New protein assignments or reassessment of RNA interference specificity
    reason: The graph retains the earlier genetic evidence. The missing controls and
      the exact assay-stock sequences remain open.
  - target: Reanalysis of raw videos or simulation fitting
    reason: The comparisons use the published observations and reported group means.
source:
  git_revision: 0f6d34e69fe89b817c443be377256ab0ef37ab38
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
  - path: .claude/skills/trait-priority/SKILL.md
    sha256: 8b0cac4b8a56a868965ef9a65db4a188af8ec90a06f44b431f9e5c96c2feb8c1
    role: context
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 84923933651526cd5986bbc74108c2d41bedf71db7059d11b48257fafdb38431
    role: context
  - path: app/dashboard/priority.json
    sha256: dcd0517010474fb2e4e7dbb5ab856b2beb488afa9168f5e6b0aa1a675722bfeb
    role: context
  - path: app/discussions/data.js
    sha256: 993f02cfc7a8a58afdae0035632ad5fa96828463237facfd99bb4af504d91545
    role: context
  - path: conf/causal_graph_audit_baseline.tsv
    sha256: ab9b75d0ea655a87588d2125cca22ad99f2109128103dcc2ccedadd0554563d5
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: c1b0184950de58e44c6676ab87efc680a4eac98eb9d6f2195633aac49b264e42
    role: context
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: b175057e10ed4b9b569f5d205d08814566f024fb35d053a5e97c1d4f97b60b6e
    role: target
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: 5518c6d7d975a078e61160691573fb888bbf4e14de7beebb8bdbf24a011c7d75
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
  - path: history/records/cell_body_contraction/2026-12-15T214645Z-codex-7980b8.yaml
    sha256: 823a6a67d5fee00a1d3d41c4d7f96325143e2e9f2961da196d0d490d65be1425
    role: context
  - path: history/records/cell_body_contraction/2026-12-27T155346Z-codex-2d3f78.yaml
    sha256: 30c9d1da83eaee54ffc525100ff57156c753caa5d086a118dc05c94825ed1722
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: dd371229ae555a09ef20c609b878b240f1253ac60df15e2f93a07b5f81105419
    role: context
  - path: pages/category/ecology.html
    sha256: f9b132ba52f0d5b521b6553badfd423b6c156682a03e8a3798af48b146c7122a
    role: context
  - path: pages/category/environment.html
    sha256: 36f2471d7c2a7319da29cdbd6e21cd54d1c3d3e09d7b2a143294cdf9509214db
    role: context
  - path: pages/category/genomics.html
    sha256: fa9c968429bcb140b4526bc3dcda82bcdeed03cafc4dd2cce2c90769b6b5305d
    role: context
  - path: pages/category/metabolism.html
    sha256: 6a5de94ec2dbe5d5b8b33199c783cafce6a2da78625e7aa54d6511964e820a11
    role: context
  - path: pages/category/morphology.html
    sha256: 21471acd0b0235e26d07e4be17a169fe6f183ff8b0a2c91c2b7e06e5cdfcdd96
    role: context
  - path: pages/category/observation.html
    sha256: 79c45b46773df8f08efafbe3a9c1e3d8bc22c24198a30c5979b4c4257de20d35
    role: context
  - path: pages/category/other.html
    sha256: af48ac0614fb75de5475cc3509848b3ede2725d44387c1748bd9ea40eac8d1c3
    role: context
  - path: pages/category/physiology.html
    sha256: 6b431965c5fa4af35c270a3a1324992b31f89c1d924ae015626d02548a4abc4e
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 0b83e13ec3507b24623e3b9e464f564ebae3d85841e0a60cb43ac6ac3546b70e
    role: context
  - path: pages/category/upper.html
    sha256: f0314aa280e3904839c46f3f2815cd4130efd68cdc48df72f5d749eafc188005
    role: context
  - path: pages/data/traits.json
    sha256: ce18db996ec19ac8cf4aa435c1ccf25aa39dace977bfc2e4605154c0c3e4f0aa
    role: context
  - path: pages/graph.html
    sha256: 5a54ccf5893f7e9aaf9462e89f8359d3b3de5a52fbf108a50a1c110a7cbb8f4a
    role: context
  - path: pages/index.html
    sha256: 788c13ba89d9e5181b5f675a30fa5ef4ac404867451d6a3580607f3aadd96b64
    role: context
  - path: pages/map.html
    sha256: 413bc6b7ab3d6ba8cebf3797067475f742c118eb857924a5e7a60a611b59c460
    role: context
  - path: pages/sequence-map.html
    sha256: 6b53757a859d38f4220a4e6e38a174b0924b14d7d9e2ef8c1a1e8f0a7c4f001e
    role: context
  - path: pages/traits/physiology/cell_body_contraction.html
    sha256: 3f435e716068a08031f32275213b63c99195b7327aef5660a14425a19767cb19
    role: context
  - path: pages/umap.html
    sha256: bb2137a00cdf2c47a0aca9c1f062a2182b17273e7d1d953fde80135eb8901663
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 0afc6398de070eb4298e27279c169fb4933c94b9acdf15b179934758d2088d41
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: cee0e1bbc8e5ef79da34e010ba4cc587c4e25ed6422bb3b74e1da0dc8462bcc7
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 9f0884fb491f092aa18ab2e7be47d6f9ee90fc413db838700bce652b979edeee
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 02ecb537122e63581a1ccc65459d6836e1b5c7fa408d030a94726c65997b0132
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 47622eafef82f5ba47e10d78172993a31cec66135965acba0de2aedb8616a7b8
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c2579da8c4d5356cd19fdfb0845b7c80076c7dfc6ef19d6e23a592f3d02eae05
    role: context
  - path: research/cell_body_contraction-causal-research-2026-12-15.md
    sha256: 6b5dd519dad24590d5ae40224300e4d7fdf74c45d817f3ea4be59dbebee37e54
    role: context
  - path: research/cell_body_contraction-causal-sources-2026-12-15.json
    sha256: e375577b7437ab965b53228b590e56a8ab5459accac7d5ec2aa3c4c639bf0581
    role: context
  - path: research/cell_body_contraction-spirostomum-research-2026-12-27.md
    sha256: 35aaaea66f0be46f8a397d767431b7a42ca71f64e93a9166919e3f1b46ad0364
    role: context
  - path: research/cell_body_contraction-spirostomum-sources-2026-12-27.json
    sha256: a5a3c94afeaff821b2991be14742e840dc83361d4c1d5b6a8801e2ea8b979e64
    role: context
  - path: research/cellular_contraction-axopodia-research-2026-12-27.md
    sha256: 84077e0bfff510d99123e9231281471cb1d1ab23fb6da8fd05f0aa64c3ce22c3
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: reviews/structured/20261215T223331Z-cell-body-contraction-stentor-contributions/review.yaml
    sha256: 248f9c20b610738534c939d9f42430027350036912b86c31df3f9750d5b435ac
    role: context
  - path: reviews/structured/20261227T154325Z-heliozoan-projection-withdrawal/review.yaml
    sha256: 7baf70a13fbf29e0ba52d32133ec939cdc6e534b325c79ae2c90ef72c9fd1a70
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_cell_body_contraction_trait.py
    sha256: 9b3d4fa868124764410a5d47145a2398ed0e1fa2c61ca5463f1695839e0b7c8f
    role: context
  - path: scripts/add_pathway_context_links.py
    sha256: 4e9ba44d2306f5d0f86b39fb8f59fc6be5cd200767854dd2987a32b39252fc24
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
  - path: scripts/curate_knowledge_gaps.py
    sha256: 9e0fb7e01a901d84189a28f1912a2552f28d2da8733c113589e4947359d48c73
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
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_cell_body_contraction_trait.py
    sha256: 6bc91e9fdb3db3d758ef7095a8e666d78c3d8157a0ba3dadac0cc2ec7539466b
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
  - path: tests/test_refine_cellular_contraction_proposal.py
    sha256: 60ea993ea1c68b544a16b3abfc558046e0a10d027967a63206caa3e7395fbf66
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
  target_id: traitmech:000728
  path: data/traits/physiology/cell_body_contraction.yaml
  label: cell-body contraction
  ownership_note: Evaluate whether the geometry and dynamics of the Spirostomum cortex
    account for cell shortening. Separate observed motion from models, molecular attribution
    and the existing Stentor example.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 635 uses.
  target_ids:
  - traitmech:000728
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The index now reports the mesh hypothesis reference for the existing question.
    All 1,073 other discussions are unchanged.
  target_ids:
  - traitmech:000728
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000728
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
  - traitmech:000728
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
  - traitmech:000728
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000728
  command: just validate data/traits/physiology/cell_body_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000728
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 416 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000728
  command: uv run --offline pytest -q --tb=short tests/test_add_cell_body_contraction_trait.py
    tests/test_refine_cellular_contraction_proposal.py tests/test_discussions_deep_links.py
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
  - traitmech:000728
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000728
  command: just validate-strict data/traits/physiology/cell_body_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 973 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000728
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
  - traitmech:000728
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected a missing source reference, an
    invalid support value, a physical driver on a molecular graph and an unknown node
    type.
  target_ids:
  - traitmech:000728
  command: Validate a trial record and check four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All six selected quotations match their source paragraphs. The Results
    and Figure 6B caption disagree on the number of trials. The published lateral
    mesh means imply a different percentage from the text.
  target_ids:
  - traitmech:000728
  command: Compare article metadata, excerpts, figures and published means
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page shows six connected nodes and five edges. Both pulse and mechanical
    branches reach the measured response. The earlier genetic edges and protein rows
    remain unchanged.
  target_ids:
  - traitmech:000728
  command: Compare the rendered graph and data with the curated record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 973 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000728
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000728
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 118 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000728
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
  - traitmech:000728
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the priority row for cell-body contraction changed. Its recommended action
    stayed the same. The two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000728
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/cell_body_contraction.yaml
  locator: Stentor mechanism, its two additional stimulus edges, examples and open
    discussion
  accessed_at: '2026-12-27T16:00:10Z'
  support: supports
  summary: The existing Stentor process has two alternative inputs. Each connects
    to the observed response. Both Spirostomum examples illustrate whole-cell shortening
    and neither supplies protein evidence for Stentor.
  snapshot_sha256: b175057e10ed4b9b569f5d205d08814566f024fb35d053a5e97c1d4f97b60b6e
- evidence_id: mechanical
  kind: primary_source
  reference: DOI:10.1016/j.cub.2026.06.062
  locator: PMC13637444.1, Results S7, STAR Methods and Figure 6B and C captions
  accessed_at: '2026-12-27T16:00:10Z'
  support: supports
  summary: Roughly 87% of controls shortened after pipetting. The Results say four
    trials and the caption says three. After a mechanical tap, timing began at the
    onset of movement. It measures completion time.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: electrical
  kind: primary_source
  reference: DOI:10.1016/j.cub.2026.06.062
  locator: PMC13637444.1, Electrical Pulse Assay, Results S7 and Figure 6D–G captions
  accessed_at: '2026-12-27T16:00:10Z'
  support: supports
  summary: Control cells responded under both pulse conditions. Full responses counted
    toward the contraction fraction. The length analysis also included partial responders.
    Cells that failed to contract were excluded from that analysis.
  snapshot_sha256: 43286627741442c1b46106d3c607021763e98bc6592d60bf343da2a2697ffc0b
- evidence_id: sampling
  kind: primary_source
  reference: DOI:10.1073/pnas.2601408123
  locator: Results for Figure 1, paragraphs on body dimensions, microtubules and the
    myoneme mesh
  accessed_at: '2026-12-27T16:00:10Z'
  support: supports
  summary: The short and long groups have different cell counts for body dimensions.
    The lateral mesh means imply 22.2% relative shortening. Rounding to one decimal
    place cannot account for the reported 30%. The longitudinal means agree with the
    reported 24%.
  snapshot_sha256: 70d8cd7ed475090b3c6daf7268328104c1d9a23bfd181abb8d80161f065c4a70
- evidence_id: geometry
  kind: primary_source
  reference: DOI:10.1073/pnas.2601408123
  locator: Original Figures 1, 2 and 6 on pages 3, 4 and 9
  accessed_at: '2026-12-27T16:00:10Z'
  support: supports
  summary: The mean pitch angle falls and the angle within a mesh unit rises. The
    two simulated arrangements differ in the predicted sign of the pitch change. Figure
    6C depicts a possible series arrangement along the long axis.
  snapshot_sha256: 14fb707cdd67d3efba8b901a735c7d69c331d8d16e0de2e16d30c330008c72c0
- evidence_id: model
  kind: primary_source
  reference: DOI:10.1073/pnas.2601408123
  locator: Supplement pages 5–6, Figure S4 on page 13 and Table S2 on page 21
  accessed_at: '2026-12-27T16:00:10Z'
  support: supports
  summary: The reported uncertainty uses averages for individual cells. The model
    changes preferred strand lengths. Fitted parameters cannot establish the temporal
    order of changes in a live cell.
  snapshot_sha256: 5f0ed8e0ec20647ff5e73da0024cce29a730228ada0029ac31577365d45643da
- evidence_id: minus
  kind: primary_source
  reference: DOI:10.1126/sciadv.add6550
  locator: PMC9946354.1, Methods on the East Lake culture, Figure 1 caption and Results
    on contraction and viability
  accessed_at: '2026-12-27T16:00:10Z'
  support: supports
  summary: The authors identified their isolate by morphology, staining and small-subunit
    ribosomal DNA and report responses in viable cells. Figure 1A shows both cell
    shapes. The optical reconstruction in B concerns microtubules.
  snapshot_sha256: ac75317ab790ad0df49da64163e5091c61fb9a941622c97ea1228b627980610e
- evidence_id: motion
  kind: primary_source
  reference: DOI:10.1073/pnas.2217737120
  locator: PMC10288572.1, Figure 4 caption and culture source
  accessed_at: '2026-12-27T16:00:10Z'
  support: supports
  summary: The contours and measured midlines show a change of length with staggered
    movement of the ends. The simulated curve is distinct. The study identifies the
    genus and does not track individual mesh units.
  snapshot_sha256: 934e4dc51293a56d06328892fc513749bc6d78e1cc39386b221540dac429fdf3
- evidence_id: taxa
  kind: database
  reference: obo:ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: Species 37688 and 402029 under genus 37867
  accessed_at: '2026-12-27T16:00:10Z'
  support: supports
  summary: Both names resolve to distinct species in the same genus. The historical
    related name for S. minus does not justify combining the two stocks.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: earlier
  kind: record_content
  reference: reviews/structured/20261215T223331Z-cell-body-contraction-stentor-contributions/review.yaml
  locator: Open assessment of Yan figures and supplemental controls
  accessed_at: '2026-12-27T16:00:10Z'
  support: context_only
  summary: The earlier review identified missing original assets. The present check
    of the manuscript does not assess the original plots, antibody specificity or
    cross-depletion controls.
  snapshot_sha256: 248f9c20b610738534c939d9f42430027350036912b86c31df3f9750d5b435ac
assessments:
- assessment_id: scope
  area: scope
  topic: Which cell part contracts?
  outcome: supported
  summary: Each example concerns the body of a ciliate. The graph applies to Stentor.
    The other examples cover two independently identified species.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - record
  - minus
  - sampling
  - taxa
- assessment_id: inputs
  area: graph
  topic: What do the two paths explain?
  outcome: supported
  summary: Pipetting or tapping and an electrical pulse each elicit shortening in
    control cells. The two inputs converge on a measured process. The arrows leave
    the molecular connection between stimulus and force open.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - record
  - mechanical
  - electrical
- assessment_id: responses
  area: evidence
  topic: Which comparisons can be made across assays?
  outcome: supported
  summary: A partial shortening contributes to the length comparison but fails the
    full-response criterion. Timing after a tap concerns completion among responding
    cells. Neither measure can be substituted for the probability of a response. The
    trial count for pipetting is unresolved.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - mechanical
  - electrical
- assessment_id: dimensions
  area: evidence
  topic: How much did the mesh dimensions differ?
  outcome: supported
  summary: The reported lateral means imply about 22% shortening. Values within half
    a unit of the last reported decimal imply roughly 19.7% to 24.7%. The text gives
    30%. Report the means and the discrepancy. Repeated segments are nested in cells.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - sampling
  - geometry
  - model
- assessment_id: mechanics
  area: graph
  topic: Does the evidence establish that mesh shortening causes body shortening?
  outcome: supported
  summary: The direction of pitch change favors the intersecting helices over the
    alternative. The model imposes shorter rest lengths. The observed motion of the
    cell outline cannot establish local force or bundle motion in a named species.
    Keep this as a hypothesis.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - model
  - geometry
  - motion
  - record
- assessment_id: limits
  area: consistency
  topic: Does the source comparison close the earlier finding?
  outcome: concern
  summary: The captions and Results differ in trial count. The original Stentor figures
    and controls still need inspection. The studies of other species cannot settle
    those questions.
  target_ids:
  - traitmech:000728
  evidence_ids:
  - earlier
  - mechanical
  - taxa
findings:
- finding_id: yan-original-asset-assessment
  issue_key: cell-body-contraction-yan-original-asset-assessment
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Required original-asset assessment remains incomplete
  description: The manuscript supports the two stimulus responses. Figure 6B and the
    Results disagree about the number of pipetting trials. The original Figure 6 panels
    and supplemental controls still require inspection to evaluate sampling, cross-depletion
    and antibody specificity.
  target_ids:
  - traitmech:000728
  field_paths:
  - causal_graphs[0]
  evidence_ids:
  - mechanical
  - electrical
  - earlier
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/cell_body_contraction.yaml
    role: authoritative trait record and source-assessment owner
  normalization_reason: Major denotes a missing required source-assessment component.
    The review stays partial and outside completed well-supported graph coverage.
actions:
- action_id: inspect-yan-original-assets
  description: Obtain the exact final-paper original figures and supplementary controls
    through legal access and reassess the bounded contributions.
  finding_ids:
  - yan-original-asset-assessment
  target_ids:
  - traitmech:000728
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/cell_body_contraction.yaml
    role: authoritative trait record and source-assessment owner
  acceptance_checks:
  - Verify publication and asset identity; inspect original figure pixels, captions
    and supplementary controls rather than a challenge response or metadata-only retrieval.
  - Resolve or explicitly retain the antibody, cross-RNAi, trial-count and caption
    limits without promoting reference sequences to authenticated assay-stock proteins.
  - Save a new linked scientific review with this same issue key and predecessor identity.
    Apply any necessary record correction through the guarded writer, both histories,
    maintained regeneration and full QC.
  - Do not close the gap from source registration, deterministic validation, or this
    preparation alone.
links:
- research/cell_body_contraction-spirostomum-sources-2026-12-27.json
- research/cell_body_contraction-spirostomum-research-2026-12-27.md
- history/records/cell_body_contraction/2026-12-27T155346Z-codex-2d3f78.yaml
- research/cell_body_contraction-causal-sources-2026-12-15.json
- research/traits/physiology/cell_body_contraction-source-verification.json
- data/traits/physiology/cellular_contraction.yaml
- reviews/structured/20261215T223331Z-cell-body-contraction-stentor-contributions/review.yaml
- reviews/structured/20261227T154325Z-heliozoan-projection-withdrawal/review.yaml
limitations:
- The final Yan figure images and supplemental controls still require inspection.
  The pipetting trial count remains unresolved.
- Neither stimulus establishes a molecular route to force generation. The genetic
  evidence and reference sequences stay specific to Stentor.
- The archived fixed-cell comparison, genus-level movie analysis and model do not
  demonstrate a sequence of changes in the mesh of either named species.
- These are bounded archived search results. No claim of absence in current databases.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
- The source inventory preserves earlier pending library status. Both stimulus nodes
  have descriptive labels. The maintained mapping supplied no exact identifier.
tags:
- microbiology
- cell-body-contraction
- ciliates
```
