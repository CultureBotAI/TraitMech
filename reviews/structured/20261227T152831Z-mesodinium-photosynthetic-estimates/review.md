# What does the rise in photosynthesis tell us about retained prey nuclei?

- Review: 20261227T152831Z-mesodinium-photosynthetic-estimates
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T15:16:27Z
- Finished UTC: 2026-12-27T15:28:31Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The per-cell estimate includes chlorophyll content. The plots agree on when the rate peaked but disagree about its absolute value. The association with prey RNA does not isolate a contribution of retained nuclei to photosynthesis.

## Scope And Provenance

Assess the proposed connection between retained prey nuclei and photosynthesis in Mesodinium chamaeleon.

Selection: A previous review identified a disagreement at the peak. This comparison covers all five time points and the shared pigment measurement.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 70b3412f88f9f705bbad905af3a9d460ffbc9456.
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
| audit uniprot | passed | True | traitmech:000630 | The UniProt audit reported no findings for 635 uses. |
| ground nodes | passed | True | traitmech:000630 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000630 | The index now reports eighteen pieces of evidence for the existing question. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000630 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000630 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000630 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000630 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000630 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000630 | All 398 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000630 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000630 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000630 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000630 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000630 | The validator rejected a missing reference and an invalid support code on the new discussion evidence. The candidate passed the writer and the checks for snippets, anchors and graph integrity. |
| source check | passed | True | traitmech:000630 | Four earlier excerpts and two additions match the archived article. Figure 2C and the two scatterplots agree on the order of all five times and differ in absolute scale. |
| rendered | passed | True | traitmech:000630 | The question, rationale and eighteen evidence excerpts appear on the page. The exported data match the revised record. The priority table is unchanged. |
| taxonomy | passed | True | traitmech:000630 | All 970 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000630 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000630 | All 140 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000630 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000630 | Both versions give the same 20 recommendations for pH and salinity traits. All scores and recommendations are unchanged. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Can these observations follow the contribution of a single nucleus?

scope: supported. Targets: traitmech:000630.

The separate microscopy series supports retention. It cannot identify which nuclei contributed RNA or affected electron transport in the measured populations.

### Do the two day 1 peaks independently support control by a prey nucleus?

evidence: supported. Targets: traitmech:000630.

Chlorophyll per cell enters the rate calculation. More pigment can raise the estimate at constant transport per unit of pigment.

### What can be compared across feeding states?

evidence: supported. Targets: traitmech:000630.

Dividing the 4.21-fold change in electron transport by the 4.41-fold change in chlorophyll gives about 0.96. These are ratios of reported means. They cannot establish a decline or equivalence in efficiency.

### Do all figures give the same rates?

consistency: concern. Targets: traitmech:000630.

All five observations have the same rank order. The multiplier between Figure 2C and either scatterplot is about 15.4. This comparison cannot explain the disagreement or establish a correction.

### Can the association with lipid metabolism justify a causal link?

graph: concern. Targets: traitmech:000630.

Transcript shares and per-cell rates vary together. No specific gene product or causal contribution of nuclear retention to plastid function follows from that association.

### What would resolve the absolute scale?

provenance: supported. Targets: traitmech:000630.

The article cites a data archive. The material available for review permits a comparison of plots but leaves the underlying conversion unresolved.

## Findings

### function: The contribution of retained prey nuclei to photosynthesis remains unresolved

major / open / confirmed; issue key: karyoklepty-control-and-inheritance-mechanism.

The per-cell rate includes pigment content. The plots agree on timing but use different scales. Neither the association with transcript composition nor the rise after feeding identifies a mechanism for sparing or using a prey nucleus.

## Recommended Actions And Acceptance Checks

### review-nuclear-function

Keep the proposed nuclear contribution open until evidence separates it from changes in pigment content and links it to retention or use in a documented host and prey pairing.

- Verify units against the underlying data and calculations before quoting an absolute rate as settled.
- Distinguish per-cell and pigment-normalized measurements. Require direct support for a causal role in nuclear retention or use before adding a graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/karyoklepty.yaml; karyoklepty-control-and-inheritance-mechanism | supports | The record distinguishes nuclear retention, prey RNA and photosynthetic estimates. It retains both example species and keeps the mechanism open. |
| design | DOI:10.1093/ismejo/wrag204; Methods on microscopy and sampling | supports | Microscopy came from a second experiment. Images of prey nuclei and RNA measurements cannot establish the fate or activity of an individual nucleus in the same cell. |
| calculation | DOI:10.1093/ismejo/wrag204; Photosynthesis methods, conversion from a chlorophyll basis to a cellular basis | supports | The authors used the rate per unit of chlorophyll at the growth irradiance and cellular chlorophyll content to estimate electron transport per cell. |
| means | DOI:10.1093/ismejo/wrag204; Results describing Figure 2 and its legend | supports | The reported chlorophyll means change from 11.37 to 50.17 pg per cell. Electron transport changes from 0.14 to 0.59 pmol electrons per cell per second. Both peak on day 1 after feeding. |
| bars | DOI:10.1093/ismejo/wrag204; Page 6, Figure 2A, C and E | supports | The chlorophyll bars match the starting and peak means. Panel C places the electron transport rate near 2.1 in the starved group and near 9.1 on day 1. Panel E also puts the peak near 9. |
| main | DOI:10.1093/ismejo/wrag204; Page 9, Figure 5A, carbohydrate metabolism and lipid metabolism | supports | The marker positions in the carbohydrate panel agree with the two electron transport means in the Results. The share of prey nuclear transcripts for lipid metabolism rises with the rate per cell. |
| supplement | DOI:10.1093/ismejo/wrag204; Supplementary Figure S11, ABC transporters, and legends for S11 and S12 | supports | The five red markers in S11 agree with Figure 5A on the rate scale. The caption for S12 concerns growth. |
| models | DOI:10.1093/ismejo/wrag204; Legend to Figure 5 | supports | The authors selected which fitted curves to display using goodness of fit and cautioned that the curves need not indicate significance. |
| inventory | research/karyoklepty-electron-transport-sources-2026-12-27.json; Figure comparison, calibrated pixel positions, group means and six excerpts | supports | Readings from two scatterplots yield multipliers near 15.4 when compared with Figure 2C. The inventory preserves all three file identities for this single study. |
| lead | DOI:10.1093/ismejo/wrag204; Data availability | context_only | The article cites DOI:10.5281/zenodo.21112941 for data and analysis scripts. The citation does not establish which plot uses the intended units. |
| search | Local literature catalog and archived sources; Article identifier, archive number, strain number and species name | context_only | The article text and PDF mention the archive. No matching physiological data or scripts were identified in the material screened. |

## Limits And Additional Notes

- The three archived files report one study. Plot coordinates are approximate. The two lowest scatterplot values require a short extrapolation below the first numbered tick.
- Ratios of reported group means cannot recover replicate-level variability.
- Local product checks skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T152831Z-mesodinium-photosynthetic-estimates
kind: record
repository: CultureBotAI/TraitMech
title: What does the rise in photosynthesis tell us about retained prey nuclei?
started_at: '2026-12-27T15:16:27Z'
finished_at: '2026-12-27T15:28:31Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator verified the article text, the main figure panels
    and the original supplementary plot against the extracted means.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The per-cell estimate includes chlorophyll content. The plots agree on when
  the rate peaked but disagree about its absolute value. The association with prey
  RNA does not isolate a contribution of retained nuclei to photosynthesis.
scope:
  description: Assess the proposed connection between retained prey nuclei and photosynthesis
    in Mesodinium chamaeleon.
  selection: A previous review identified a disagreement at the peak. This comparison
    covers all five time points and the shared pigment measurement.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000630
  exclusions:
  - target: Other ciliate species and nuclear inheritance
    reason: The selected physiology series concerns a single pairing of M. chamaeleon
      and Storeatula major.
  - target: Individual replicate analysis
    reason: The matching data and scripts were unavailable in the local sources examined.
source:
  git_revision: 70b3412f88f9f705bbad905af3a9d460ffbc9456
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
    sha256: 9015e8d277aa1c19555ee42e288cfc19edf02689168720bf9259e598ae8c4938
    role: context
  - path: app/discussions/data.js
    sha256: 370130b3422ef825856e52653da05a6c016ad57c9d9cf535bb6893170bbe407c
    role: context
  - path: conf/causal_graph_audit_baseline.tsv
    sha256: ab9b75d0ea655a87588d2125cca22ad99f2109128103dcc2ccedadd0554563d5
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
    sha256: 6162d8b6506b560c2f8287274a3ee938dc3e09810df96cc7239702fca2de8087
    role: context
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: 295f55f14737755856de73cb2fd8d78d29b3658dd26704ce1a01d200a505b9ec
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
  - path: history/records/karyoklepty/2026-12-27T152201Z-codex-833664.yaml
    sha256: de696b76406b7ec4969a27913980e61059faaddfd095cbec4d348ae2be3c47d6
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
    sha256: e4b4bb7059fa2cfe0c8eb99c73138ae9c7b61813a7091a291435b3315f34bead
    role: context
  - path: pages/category/ecology.html
    sha256: 5b98ae71e4902e6c91283c4b80d7344fe0172155769e0ae035e081c3e286c45b
    role: context
  - path: pages/category/environment.html
    sha256: 6b14d8ec2b115bebeda100e9088dc1a17f835c5b3d42f3461e6520ba88bab5b3
    role: context
  - path: pages/category/genomics.html
    sha256: c0b1a05da508666b765f87fd440de86512c21aff8d491bffc7ee75e4878c9d03
    role: context
  - path: pages/category/metabolism.html
    sha256: 83ae69adeeb683bdfeb01257733942e6b1e3cda19b0ba02fde39ef9248e2f506
    role: context
  - path: pages/category/morphology.html
    sha256: f1a4713874bfaf691f481d8b5a0ac83d4e2f7db3d6953bdc8a8580376e8eb1e1
    role: context
  - path: pages/category/observation.html
    sha256: cd847ef26499e43aff99d027d402dd86ac8c8e415c096a70c91d7136b2c71bd3
    role: context
  - path: pages/category/other.html
    sha256: c6b583745ae7f2463df7a097344120b2dc7dc1f61d335fdf97d94859cbd59011
    role: context
  - path: pages/category/physiology.html
    sha256: c07c0fc21f40f8c6579a21d9fb78cdbe6d836c97bf1453e9ba21d557a0e43c2f
    role: context
  - path: pages/category/quantitative_property.html
    sha256: acba60e9cbc5759cf70c90d87a133f1a85981da2ec91342eddde41b9cf8d2454
    role: context
  - path: pages/category/upper.html
    sha256: 3b1fe99223519bc14fba1630b615570b56fc3ff33b919e861f386bc904ee0b6f
    role: context
  - path: pages/data/traits.json
    sha256: e7322b64f099fc36b6bc3593c8af1f8f5f14971962ebab9e23501882b3e33639
    role: context
  - path: pages/graph.html
    sha256: 8c34aa74403b9df79cd953d6a0212e8e1655f1876d2e78c54bce034225211197
    role: context
  - path: pages/index.html
    sha256: f74220176a94455b1e52d6715f935cf544751f3d7c73f84efa54cb27f3f6b6ab
    role: context
  - path: pages/map.html
    sha256: eef562a0734f38cb640a402536086ede51bb107764820dc29d4969298cc17418
    role: context
  - path: pages/sequence-map.html
    sha256: a6022fb86c9e3a5571c3615dbfa24780f2dd682a95c6f76f6813f044d9745218
    role: context
  - path: pages/traits/physiology/karyoklepty.html
    sha256: 4225f0955a9ccdf4c6b8ce97697cb009c321a63b834ba282e7fa12cefedb9081
    role: context
  - path: pages/umap.html
    sha256: 5d3e874a2e89872b695edacbce279a3a96af33c1e4e87adbc29bb4408b202885
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 18fbf3e37baa3a352b8215ffa47b86610aebea7d8bcb39e04b9be7fe459b91c4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 8c8f6edc8709aee4a448478509eaca85b7834a83878219acd8dd315636532438
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 6567deb201286bb38b82a3c6f358f8f5f16fb201c34137e73841e6caa17f0371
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
    sha256: c2579da8c4d5356cd19fdfb0845b7c80076c7dfc6ef19d6e23a592f3d02eae05
    role: context
  - path: research/karyoklepty-chamaeleon-research-2026-12-26.md
    sha256: 0713205cea8ac9ec4e4c8d75ab305e87dd98c0c4fdbff94a5a80d58974714c30
    role: context
  - path: research/karyoklepty-chamaeleon-sources-2026-12-26.json
    sha256: 0c20b13aeffde617dc87e938119a2557b39cac1dc413c4956ef97fd0de73d71a
    role: context
  - path: research/karyoklepty-electron-transport-research-2026-12-27.md
    sha256: f5e68abe4f87376da56b225aea6acd03827eb83b5951125043ea9bb9ec069fa2
    role: context
  - path: research/karyoklepty-electron-transport-sources-2026-12-27.json
    sha256: 29621961e3213453dab32eda91af1031ea7e2139c2e7ef5a8765134a2f25300d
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
  - path: reviews/structured/20261227T133223Z-mesodinium-prey-protein-processing/review.yaml
    sha256: 26eea58fd09ecd6cf21544d1f55ac4011a7bf9618a4c43793669a5f093d76c38
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_karyoklepty_trait.py
    sha256: 38bcef080d117b28ef30078d1296504ac83331442c2baee82c1e63d03b261c52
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
  ownership_note: Evaluate what measurements of electron transport can show about
    use of prey nuclei in Mesodinium chamaeleon. Check the units, denominators and
    sampling in the main and supplementary figures against one another. Keep the causal
    question open unless the evidence directly identifies a mechanism.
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
  summary: The UniProt audit reported no findings for 635 uses.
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
  summary: The index now reports eighteen pieces of evidence for the existing question.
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
  summary: All 398 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000630
  command: uv run --offline pytest -q --tb=short tests/test_add_karyoklepty_trait.py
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
  summary: Four earlier excerpts and two additions match the archived article. Figure
    2C and the two scatterplots agree on the order of all five times and differ in
    absolute scale.
  target_ids:
  - traitmech:000630
  command: Compare the published values, methods and three plots
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The question, rationale and eighteen evidence excerpts appear on the page.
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
  summary: All 140 recorded inputs match the local source commit.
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
  accessed_at: '2026-12-27T15:28:31Z'
  support: supports
  summary: The record distinguishes nuclear retention, prey RNA and photosynthetic
    estimates. It retains both example species and keeps the mechanism open.
  snapshot_sha256: 295f55f14737755856de73cb2fd8d78d29b3658dd26704ce1a01d200a505b9ec
- evidence_id: design
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Methods on microscopy and sampling
  accessed_at: '2026-12-27T15:28:31Z'
  support: supports
  summary: Microscopy came from a second experiment. Images of prey nuclei and RNA
    measurements cannot establish the fate or activity of an individual nucleus in
    the same cell.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: calculation
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Photosynthesis methods, conversion from a chlorophyll basis to a cellular
    basis
  accessed_at: '2026-12-27T15:28:31Z'
  support: supports
  summary: The authors used the rate per unit of chlorophyll at the growth irradiance
    and cellular chlorophyll content to estimate electron transport per cell.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: means
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Results describing Figure 2 and its legend
  accessed_at: '2026-12-27T15:28:31Z'
  support: supports
  summary: The reported chlorophyll means change from 11.37 to 50.17 pg per cell.
    Electron transport changes from 0.14 to 0.59 pmol electrons per cell per second.
    Both peak on day 1 after feeding.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: bars
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Page 6, Figure 2A, C and E
  accessed_at: '2026-12-27T15:28:31Z'
  support: supports
  summary: The chlorophyll bars match the starting and peak means. Panel C places
    the electron transport rate near 2.1 in the starved group and near 9.1 on day
    1. Panel E also puts the peak near 9.
  snapshot_sha256: 6c5b58d8cfd81602c0e771c87a8f7e586e31c8d3f850a7ba30b86a360ebbef0e
- evidence_id: main
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Page 9, Figure 5A, carbohydrate metabolism and lipid metabolism
  accessed_at: '2026-12-27T15:28:31Z'
  support: supports
  summary: The marker positions in the carbohydrate panel agree with the two electron
    transport means in the Results. The share of prey nuclear transcripts for lipid
    metabolism rises with the rate per cell.
  snapshot_sha256: 6c5b58d8cfd81602c0e771c87a8f7e586e31c8d3f850a7ba30b86a360ebbef0e
- evidence_id: supplement
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Supplementary Figure S11, ABC transporters, and legends for S11 and S12
  accessed_at: '2026-12-27T15:28:31Z'
  support: supports
  summary: The five red markers in S11 agree with Figure 5A on the rate scale. The
    caption for S12 concerns growth.
  snapshot_sha256: 2babd12ad2231fa090134fc037dd235a83d4e801ce86488acb15cbadbbb2c1da
- evidence_id: models
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Legend to Figure 5
  accessed_at: '2026-12-27T15:28:31Z'
  support: supports
  summary: The authors selected which fitted curves to display using goodness of fit
    and cautioned that the curves need not indicate significance.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: inventory
  kind: record_content
  reference: research/karyoklepty-electron-transport-sources-2026-12-27.json
  locator: Figure comparison, calibrated pixel positions, group means and six excerpts
  accessed_at: '2026-12-27T15:28:31Z'
  support: supports
  summary: Readings from two scatterplots yield multipliers near 15.4 when compared
    with Figure 2C. The inventory preserves all three file identities for this single
    study.
  snapshot_sha256: 29621961e3213453dab32eda91af1031ea7e2139c2e7ef5a8765134a2f25300d
- evidence_id: lead
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Data availability
  accessed_at: '2026-12-27T15:28:31Z'
  support: context_only
  summary: The article cites DOI:10.5281/zenodo.21112941 for data and analysis scripts.
    The citation does not establish which plot uses the intended units.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: search
  kind: search
  reference: Local literature catalog and archived sources
  locator: Article identifier, archive number, strain number and species name
  accessed_at: '2026-12-27T15:28:31Z'
  support: context_only
  summary: The article text and PDF mention the archive. No matching physiological
    data or scripts were identified in the material screened.
  snapshot_sha256: d892e1a0238b723842c9c3bf66a348291dbbd1f4fb1ecc1dcc167a9271a9a2c5
  search_scope: Checked 2,353 catalog rows and 7,401 local objects by hash, including
    ignored materials in the source archive. Examined extracted text and selected
    archive members. Some objects were uncached, too large or unsuitable for text
    extraction. No external retrieval or optical character recognition.
assessments:
- assessment_id: scope
  area: scope
  topic: Can these observations follow the contribution of a single nucleus?
  outcome: supported
  summary: The separate microscopy series supports retention. It cannot identify which
    nuclei contributed RNA or affected electron transport in the measured populations.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - design
- assessment_id: input
  area: evidence
  topic: Do the two day 1 peaks independently support control by a prey nucleus?
  outcome: supported
  summary: Chlorophyll per cell enters the rate calculation. More pigment can raise
    the estimate at constant transport per unit of pigment.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - calculation
  - means
- assessment_id: ratio
  area: evidence
  topic: What can be compared across feeding states?
  outcome: supported
  summary: Dividing the 4.21-fold change in electron transport by the 4.41-fold change
    in chlorophyll gives about 0.96. These are ratios of reported means. They cannot
    establish a decline or equivalence in efficiency.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - means
  - calculation
  - inventory
- assessment_id: scale
  area: consistency
  topic: Do all figures give the same rates?
  outcome: concern
  summary: All five observations have the same rank order. The multiplier between
    Figure 2C and either scatterplot is about 15.4. This comparison cannot explain
    the disagreement or establish a correction.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - means
  - bars
  - main
  - supplement
  - inventory
- assessment_id: function
  area: graph
  topic: Can the association with lipid metabolism justify a causal link?
  outcome: concern
  summary: Transcript shares and per-cell rates vary together. No specific gene product
    or causal contribution of nuclear retention to plastid function follows from that
    association.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - design
  - calculation
  - main
  - models
- assessment_id: origin
  area: provenance
  topic: What would resolve the absolute scale?
  outcome: supported
  summary: The article cites a data archive. The material available for review permits
    a comparison of plots but leaves the underlying conversion unresolved.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - lead
  - search
  - inventory
findings:
- finding_id: function
  issue_key: karyoklepty-control-and-inheritance-mechanism
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The contribution of retained prey nuclei to photosynthesis remains unresolved
  description: The per-cell rate includes pigment content. The plots agree on timing
    but use different scales. Neither the association with transcript composition
    nor the rise after feeding identifies a mechanism for sparing or using a prey
    nucleus.
  target_ids:
  - traitmech:000630
  field_paths:
  - causal_graphs
  - discussions#karyoklepty-control-and-inheritance-mechanism
  evidence_ids:
  - record
  - design
  - calculation
  - means
  - bars
  - main
  - supplement
  - models
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
actions:
- action_id: review-nuclear-function
  description: Keep the proposed nuclear contribution open until evidence separates
    it from changes in pigment content and links it to retention or use in a documented
    host and prey pairing.
  finding_ids:
  - function
  target_ids:
  - traitmech:000630
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify units against the underlying data and calculations before quoting an absolute
    rate as settled.
  - Distinguish per-cell and pigment-normalized measurements. Require direct support
    for a causal role in nuclear retention or use before adding a graph.
links:
- research/karyoklepty-electron-transport-sources-2026-12-27.json
- research/karyoklepty-electron-transport-research-2026-12-27.md
- history/records/karyoklepty/2026-12-27T152201Z-codex-833664.yaml
- research/karyoklepty-chamaeleon-sources-2026-12-26.json
- research/karyoklepty-physiology-sources-2026-12-27.json
- reviews/structured/20261227T133223Z-mesodinium-prey-protein-processing/review.yaml
- reviews/structured/20261227T034726Z-mesodinium-nuclear-function/review.yaml
limitations:
- The three archived files report one study. Plot coordinates are approximate. The
  two lowest scatterplot values require a short extrapolation below the first numbered
  tick.
- Ratios of reported group means cannot recover replicate-level variability.
- Local product checks skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- karyoklepty
- photosynthesis
```
