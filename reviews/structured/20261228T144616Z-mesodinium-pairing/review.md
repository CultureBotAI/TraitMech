# Do prey nuclei and plastids remain paired in Mesodinium chamaeleon?

- Review: 20261228T144616Z-mesodinium-pairing
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T14:35:37Z
- Finished UTC: 2026-12-28T14:46:16Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors observed prey nuclei close to plastids. One point in Figure S1B lies near seven plastids and eight nuclei. The counts and the day 2 bar warrant checking before inferring exact pairing or nuclear loss.

## Scope And Provenance

Evaluate the physical pairing proposed for the retained organelles in Mesodinium chamaeleon.

Selection: The record identifies a potential role for an intact organelle complex in retention and inheritance. The supplement allows a comparison of nuclear and plastid counts.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3b91668ebda0128e2d036cd140b9f760debe2991.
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
| audit uniprot | passed | True | traitmech:000630 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000630 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000630 | The discussion distinguishes close association from a fixed count of one nucleus per plastid. |
| validate history | passed | True | traitmech:000630 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000630 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000630 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000630 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000630 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000630 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000630 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000630 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000630 | All 1002 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000630 | All 45 overlapping checks passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000630 | The writer accepted the change. Two negative checks rejected a missing reference and an invalid support value. |
| source check | passed | True | traitmech:000630 | The excerpts match the primary article and its supplement. The three calibrations agree on the rounded positions. With a total of 19 and two counts fixed at three and eight, all five nonnegative splits give smaller standard errors than the plotted half-length. |
| rendered | passed | True | traitmech:000630 | The page and index preserve the evidence, its qualifications and the open question. The priority table did not change. |
| taxonomy | passed | True | traitmech:000630 | All 1002 examples resolve. The 88 label warnings on other records are identical to those before the change. Both examples on this record retain their original labels and identifiers. |
| qc | passed | True | traitmech:000630 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000630 | All 188 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000630 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000630 | Both versions give the same 20 recommendations for pH and salinity traits. All priority scores and actions agree. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which host and prey does the comparison cover?

identity: supported. Targets: traitmech:000630.

The images concern Mesodinium chamaeleon NRMC-1802 after feeding on Storeatula major. The inference does not extend to central prey nuclei in Mesodinium rubrum.

### Do the counts establish exactly one nucleus for every plastid?

evidence: supported. Targets: traitmech:000630.

The upper day 2 point lies away from the equality line. Panels A and C suggest totals of 19 and 18 if they describe the same four hosts. Counts alone leave the physical association of individual organelles open.

### Is the day 2 bar consistent with one standard error?

evidence: supported. Targets: traitmech:000630.

With four hosts totaling 19 nuclei and two counts of three and eight, one ordinary standard error cannot reach the displayed half-length. Other sampling or plotting conventions remain possible.

### How many studies do the panels represent?

provenance: supported. Targets: traitmech:000630.

The supplement and article belong to one publication. The three panels are complementary views. There is no independent replication in this comparison.

### Do the images establish the function of a particular nucleus?

scope: supported. Targets: traitmech:000630.

Microscopy and expression used separate samples. Proximity cannot link a given nucleus to the use of a specific nuclear product.

### Does a count difference show that organelles separate?

scope: supported. Targets: traitmech:000630.

An indistinguishable plastid could account for a count difference. Matching counts would also fail to identify which organelles passed together to a daughter.

### Is a physical driver of selective retention established?

graph: concern. Targets: traitmech:000630.

The evidence identifies a spatial association and a hypothesis about the fate of pairs. It leaves open the process that spares a nucleus and permits its use.

## Findings

### role: The mechanism that preserves a functional prey nucleus remains open

major / open / confirmed; issue key: karyoklepty-control-and-inheritance-mechanism.

Close association and similar numbers of nuclei and plastids do not explain selective nuclear retention. The figure does not resolve the fate of individual pairs.

## Recommended Actions And Acceptance Checks

### check-role

Check the underlying counts and review primary observations that connect selective retention to the activity of the retained nucleus.

- Verify the cell identifiers, plotted offsets and bar calculation in Figure S1 before interpreting the discrepancy.
- Check for direct evidence of a physical driver or an identified protein linking selective retention to use of prey nuclei in a documented host.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/karyoklepty.yaml; Discussion of inheritance and control, final two paragraphs and last four evidence entries | supports | The record distinguishes the observation of proximity from the proposed retention of a nucleus and a plastid together. |
| prior | reviews/structured/20261228T102755Z-mesodinium-nuclear-markers/review.yaml; Open finding on the fate of individual nuclei | context_only | Microscopy and gene detection in pooled samples cannot identify the fate of a particular nucleus. |
| proximity | DOI:10.1093/ismejo/wrag204; Results on expansion microscopy, Figure 1 and Figure S1B | supports | Jacobs and colleagues describe a prey nucleus close to each plastid. They consider a surrounding digestive vacuole likely. |
| model | DOI:10.1093/ismejo/wrag204; Discussion of the integrity and fate of sequestered organelle complexes | partial | The authors use a one-to-one ratio to support persistence of the complex. Passage to daughters remains one explanation among several for declining counts. |
| sampling | DOI:10.1093/ismejo/wrag204; Methods on expansion microscopy | supports | The imaging experiment used separate samples from the measurements of gene expression. |
| nuclear | DOI:10.1093/ismejo/wrag204; Supplementary Figure S1A and caption, day 2 | supports | The label gives four hosts. The mean is about 4.75 prey nuclei per host. The bar extends about 2.17 above and below the mean. |
| paired | DOI:10.1093/ismejo/wrag204; Supplementary Figure S1B and caption, upper day 2 point | supports | The horizontal axis counts distinguishable plastids. The upper red mark lies near seven plastids and eight nuclei. Overlap and plotting offsets limit what can be read from the other marks. |
| plastids | DOI:10.1093/ismejo/wrag204; Supplementary Figure S1C, day 2, horizontal coordinates | supports | The red marks fall near three, four, four and seven plastids. Points in the two scatterplots have no cell identifiers. |
| arithmetic | research/karyoklepty-pairing-sources-2026-12-28.json; Comparison of the three panels, tick fits and the standard error check | supports | Three calibrations and a display offset check preserve the rounded counts. At the stated total and two visible levels the largest possible ordinary sample standard error is about 1.97. |
| data | DOI:10.1093/ismejo/wrag204; Data availability, DOI 10.5281/zenodo.21112941 | context_only | The article directs readers to a separate dataset for physiological data and scripts. The underlying code was unavailable in the local sources checked. |

## Limits And Additional Notes

- The three panels belong to one study. Marker positions are approximate. The source does not establish the exact display offsets or identify individual hosts across panels.
- Nuclei and distinguishable plastids can be counted differently. The comparison does not establish a biological mismatch, selective loss or preservation of a particular nucleus.
- The original analysis scripts and individual count table were unavailable for this check. The conditional calculation cannot identify the actual error bar convention.
- Microscopy and RNA measurements came from separate experiments. The observations cannot show a physical cause of selective nuclear retention or demonstrate nuclear use in the same cell.
- Two optional priority tests failed on both the preceding and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T144616Z-mesodinium-pairing
kind: record
repository: CultureBotAI/TraitMech
title: Do prey nuclei and plastids remain paired in Mesodinium chamaeleon?
started_at: '2026-12-28T14:35:37Z'
finished_at: '2026-12-28T14:46:16Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the text, original figure, supplementary
    caption, tick marks and numerical bounds against the interpretation in the record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The authors observed prey nuclei close to plastids. One point in Figure S1B
  lies near seven plastids and eight nuclei. The counts and the day 2 bar warrant
  checking before inferring exact pairing or nuclear loss.
scope:
  description: Evaluate the physical pairing proposed for the retained organelles
    in Mesodinium chamaeleon.
  selection: The record identifies a potential role for an intact organelle complex
    in retention and inheritance. The supplement allows a comparison of nuclear and
    plastid counts.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000630
  exclusions:
  - target: Separate data deposit DOI 10.5281/zenodo.21112941
    reason: The archived article and supplement allow a check of the plotted values.
      The original scripts and per-cell measurements were unavailable for verification.
source:
  git_revision: 3b91668ebda0128e2d036cd140b9f760debe2991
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
    sha256: 4d2a36956af9a06eb25445af5be0044e96fd25c8b8971c75806595adba7650c5
    role: context
  - path: app/dashboard/priority.html
    sha256: 4912206cc4c6431000249457260525a6076fde171d48ea4d13418f51c209b901
    role: context
  - path: app/dashboard/priority.json
    sha256: 8d6fb006dcad5deed1693df69bae192ed6506ae887f55e98a90161a8962dc845
    role: context
  - path: app/discussions/data.js
    sha256: b0d0566ac3e58c432b11ccf3ecc4c2767f506da8710f487369859281fb15cf96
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
    sha256: 6166cc30cdd4bbe22f771bb3721c88546cd8929fbc1a7994f45e009ff338348e
    role: context
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: ba5c674c0d68c722168efa9c0060c0ad1785dce9d93c9eb98153cbb91e7457ad
    role: target
  - path: data/traits/physiology/kleptoplasty.yaml
    sha256: 7e6261a01f88844209b59c4e93fca34b9b39e1463dd5bb39b1712393860343f7
    role: context
  - path: data/traits/physiology/myzocytosis.yaml
    sha256: 000f45b918ba3fabcb4085f6051c18a8809e6cb75fd19ed4d750323494612169
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: 172b6dde14f39ca69840792acd44b9691ab0a66b1e52a90eb026b010fa0f4399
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
  - path: history/records/karyoklepty/2026-12-27T204044Z-codex-634cec.yaml
    sha256: 217e5afcc28ba87c028d93baf49e5f6627823a888f92a0187232247aca198665
    role: context
  - path: history/records/karyoklepty/2026-12-28T045741Z-codex-dfe745.yaml
    sha256: cd4205e495e50560a9cf7ebed4bed6dddae60e22867e235bd33c44af5fa94ed1
    role: context
  - path: history/records/karyoklepty/2026-12-28T061553Z-codex-0168ad.yaml
    sha256: b1997ffe93b972145c127931e7ecf410f67f16626462825f20e65e21c544f9eb
    role: context
  - path: history/records/karyoklepty/2026-12-28T081029Z-codex-770cb4.yaml
    sha256: 409aecb5d9a31b59401d5cd7e620efebaadf6773bc5eb44407caf266bc1934f8
    role: context
  - path: history/records/karyoklepty/2026-12-28T101942Z-codex-62a25a.yaml
    sha256: 277f2ff25a447ff20bb14e848bf03f5d35a3194d91f9da06119cac437cf7b947
    role: context
  - path: history/records/karyoklepty/2026-12-28T143953Z-codex-1e244d.yaml
    sha256: 7c5759906e4553df8786ad76ed04274b9941f35d3c9d95d76c0baa711145a742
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
    sha256: 032be2df5afecd98ceb6ffb512a6d7abbedb0bafe414b62baf9a0417e5f1eab0
    role: context
  - path: pages/category/ecology.html
    sha256: d1719114dea08f2a3245838d9a71b302050e84f5856e78dfb4ce738b10ab32e0
    role: context
  - path: pages/category/environment.html
    sha256: f0fd1a7a0565d33f3ebc36ca55dc33d241219317ff6623edf860cabf50c7dba9
    role: context
  - path: pages/category/genomics.html
    sha256: 66abe0134f73b291c537d658f909f75ba2807528d5af2135f65476aa4421c750
    role: context
  - path: pages/category/metabolism.html
    sha256: 277bc9599b80f49533867a462cfc1521783117bc914e688a7e19b8560544d617
    role: context
  - path: pages/category/morphology.html
    sha256: ee8dead7ae509adf40d40c7aac49b97f880d72b1aa2e9f968c42fa01f4a487cc
    role: context
  - path: pages/category/observation.html
    sha256: bfc3f8df376308ad06dd6aa770294132a3f17216104bb2883bd4592268decb0b
    role: context
  - path: pages/category/other.html
    sha256: 5541ce16a815853f9353df42942ce8c11bf8aef510a8f3f2ab353bdb8f24ac4c
    role: context
  - path: pages/category/physiology.html
    sha256: bffe1460e5168cf50572e53a62d390d9b37108f22418d036c66289c3e71a610e
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 0bc92f92f3bd715dda86121d2ecbb07163a8df206129dd3b6c00b90477089d44
    role: context
  - path: pages/category/upper.html
    sha256: 4fdbdc135655d062613a8300a056a554b66f40cec588df3d4674a0ab479e8ed2
    role: context
  - path: pages/data/traits.json
    sha256: 3004533a54c0c5cc796e817246920e1b3a599106179672fa92c6efcbd2828ed5
    role: context
  - path: pages/graph.html
    sha256: 5f11006a7110796538d60c748fa538379fada20491c00f1c0f67cc98f7cf746f
    role: context
  - path: pages/index.html
    sha256: 86afd5691c4eed944474554eeb153c645cd73dab2332411d4b830c9c1e6d6e98
    role: context
  - path: pages/map.html
    sha256: 1ae1b50daa718eccd685b8f7931278bff2c407bd148f22783cea3a4ebe7c0cb8
    role: context
  - path: pages/sequence-map.html
    sha256: 5e34bead41299a6dec7be694547324de6080af7704f8d470f274af29bd078153
    role: context
  - path: pages/traits/physiology/karyoklepty.html
    sha256: 4e45b7e978a0bc6c086400c716248971400c5dc0b915e8dbcc39d61a2014583e
    role: context
  - path: pages/umap.html
    sha256: a712a68a79216924436db0be4f28672220bef52a20b7681b9506764ebd9b9e6e
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: de7bb457785234c49641a43e64b5ba33717d6e2fc28bad3f0ab2f3f9e698bba4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d49cba59643e3eebfad15673212fcb6f2a995706f32a077bf77323b54fbf8cd6
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 91eb059c7e386306310e263aac934a09ae5ae619b86c99c4c1552140ff7a1a65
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
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/karyoklepty-accounting-research-2026-12-27.md
    sha256: 0d3f6d0bec491a14ecbe83fb86b354c0d264fb5d08e032bfedb61f1fe6899c1e
    role: context
  - path: research/karyoklepty-accounting-sources-2026-12-27.json
    sha256: c13d5a0bd6df3200563ec087e0e622543928f322d8c90fb6e5f27e31ac0686fd
    role: context
  - path: research/karyoklepty-chamaeleon-research-2026-12-26.md
    sha256: 0713205cea8ac9ec4e4c8d75ab305e87dd98c0c4fdbff94a5a80d58974714c30
    role: context
  - path: research/karyoklepty-chamaeleon-sources-2026-12-26.json
    sha256: 0c20b13aeffde617dc87e938119a2557b39cac1dc413c4956ef97fd0de73d71a
    role: context
  - path: research/karyoklepty-correlations-research-2026-12-28.md
    sha256: e36e30a36e5f17d959eb89875e15fc5afcadf475c67844e7c639118f9443ff60
    role: context
  - path: research/karyoklepty-correlations-sources-2026-12-28.json
    sha256: b46f71b5c89d559eebf3a81fb5c86a250b0944d43378336850c521e0dcbb6ff4
    role: context
  - path: research/karyoklepty-dilution-research-2026-12-28.md
    sha256: 2f176896055571e201fef0a19d9cdc0e6bd365535b999873700c6005183067c3
    role: context
  - path: research/karyoklepty-dilution-sources-2026-12-28.json
    sha256: f2fcdb8f6f48d9fb3090a40a9a556b9219ad81101c3ef0593867872ed660649b
    role: context
  - path: research/karyoklepty-division-research-2026-12-28.md
    sha256: eb5f36881fd8e4a779e0527d90c526362e70752f73896855fc0b8fe31cb779bf
    role: context
  - path: research/karyoklepty-division-sources-2026-12-28.json
    sha256: b4bbb582968a106deffb4b523ad1ee909d0c7b74eaf952e0cdc53cfaf6bcdd91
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
  - path: research/karyoklepty-markers-research-2026-12-28.md
    sha256: 28e307fbf078de2f1290b3459ac0814e8ce13a5dfa9f8fe1baac9ed5ccf76293
    role: context
  - path: research/karyoklepty-markers-sources-2026-12-28.json
    sha256: 681b7fa5eb0faeab1a7920f82dc9a024cd1dfe11d0e76366dd6dae7ea2d6f276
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
  - path: research/karyoklepty-pairing-research-2026-12-28.md
    sha256: baaa0daca5d7caeddd1a912a79d25e39aa6cc0349ccacd8ab942f75566844762
    role: context
  - path: research/karyoklepty-pairing-sources-2026-12-28.json
    sha256: 44066b40287352a1d1e91be9e1ee66ea3ec202930ec8ef6e9d9a6902e7ea3fe7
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
  - path: research/kleptoplasty-causal-research-2026-12-26.md
    sha256: 155623dd3b8dc8b66f6e7361626e83d2ff0a7747328f134c65e63bea7281e864
    role: context
  - path: research/kleptoplasty-causal-sources-2026-12-26.json
    sha256: 573e1c0a299a6f7866f4bcb8cff4645b0b132d686977017bac32cc644e4dba9c
    role: context
  - path: research/kleptoplasty-inheritance-research-2026-12-27.md
    sha256: ef51a603967635e39bbd33aafda5934b8854a5c3aaec31ae0ae70bdb493b993c
    role: context
  - path: research/kleptoplasty-inheritance-sources-2026-12-27.json
    sha256: b91fac5d79e493391e372127046503aa90a2ca8ea0ccb8bdfde4ededbb7f077d
    role: context
  - path: research/kleptoplasty-mechanism-assessment-2026-12-17.json
    sha256: 91187f5a6a1a80d654b71777d7a06d92849de4eda7183b430a42310a468c465e
    role: context
  - path: research/kleptoplasty-mechanism-followup-2026-12-18.json
    sha256: 74376f4a8825a570e3e56c0a7bfed0f61493e122cd2c59a7aaded20ec6c45a97
    role: context
  - path: research/kleptoplasty-sorting-research-2026-12-27.md
    sha256: f80a2aed53d2fe7474bf3f8cf706f906384d1f1bb63f545702e68de3b530a8d0
    role: context
  - path: research/kleptoplasty-sorting-sources-2026-12-27.json
    sha256: 9f9422260c184ac6cb49081901167526c70cb0b83798f57bd4d6a6b7f2b9da7e
    role: context
  - path: reviews/structured/20261227T001300Z-centered-prey-nuclei/review.md
    sha256: 38a4446090dc13649bf1690eb3a1e7f89895a2e924a08959f31e4b3b81cfe723
    role: context
  - path: reviews/structured/20261227T001300Z-centered-prey-nuclei/review.yaml
    sha256: ef3b4de3aefaf23591fc489ee8521b2d8c174c38e8d7e51217bdc435641fd382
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
  - path: reviews/structured/20261227T085534Z-rapaza-plastid-inheritance/review.md
    sha256: 40c30c764a1cc2e54a4eff8f78ca5dfa4070706d9832991690cb13507f950f95
    role: context
  - path: reviews/structured/20261227T085534Z-rapaza-plastid-inheritance/review.yaml
    sha256: 95d662d601bf7ee22fd8c417086ebfb8476284af6292acfbb74a044d3f49260e
    role: context
  - path: reviews/structured/20261227T133223Z-mesodinium-prey-protein-processing/review.md
    sha256: 058c3eb5152fa890df716048352ceb72e8559c177c85efd3efb737fd02016d72
    role: context
  - path: reviews/structured/20261227T133223Z-mesodinium-prey-protein-processing/review.yaml
    sha256: 26eea58fd09ecd6cf21544d1f55ac4011a7bf9618a4c43793669a5f093d76c38
    role: context
  - path: reviews/structured/20261227T152831Z-mesodinium-photosynthetic-estimates/review.md
    sha256: 02da543c33950f01b255d494e47ee77223fa17ddcf12fb97543ad7c4c994e352
    role: context
  - path: reviews/structured/20261227T152831Z-mesodinium-photosynthetic-estimates/review.yaml
    sha256: a7e1c6a62cc4d24eafecce129ad5f01a8e6dba9e1612a70e933dba3d8f4b45f3
    role: context
  - path: reviews/structured/20261227T204700Z-mesodinium-nuclear-counts/review.md
    sha256: da4998b904f159b54367db0dc2e23c537c8b1d134b731077687cb2dcb4395a46
    role: context
  - path: reviews/structured/20261227T204700Z-mesodinium-nuclear-counts/review.yaml
    sha256: c7d46b630e959b47cf51d1ab00744a788d972596b7b7a44ffed73246d14752a4
    role: context
  - path: reviews/structured/20261228T050353Z-mesodinium-expression-pairs/review.md
    sha256: b1f72f0c4811124a512ebe5fece4d136e3f49a3a7647f4e1c64787c55a027952
    role: context
  - path: reviews/structured/20261228T050353Z-mesodinium-expression-pairs/review.yaml
    sha256: 7b16ad82a917b6fb30f2665732b356816c4be0638cf0ac2e8774979dc831bd72
    role: context
  - path: reviews/structured/20261228T062213Z-mesodinium-division-counts/review.md
    sha256: 973a6150ff358038b3c3c0b602c7cb24253a864d41fc45f699aec0aa69b4b7a3
    role: context
  - path: reviews/structured/20261228T062213Z-mesodinium-division-counts/review.yaml
    sha256: 9e36d0a035bb7a32468e54c62caae428eeec8f032b5291a47a628c46c51d08c7
    role: context
  - path: reviews/structured/20261228T081730Z-mesodinium-nuclear-dilution/review.md
    sha256: 748c15903050ec89988f5c6eb46bdfe25e8c0d073f5b68e5d8bb78c74f0f2968
    role: context
  - path: reviews/structured/20261228T081730Z-mesodinium-nuclear-dilution/review.yaml
    sha256: 6ec141889589b63d920142206e3360f677806dde33d0424fff4b5d10c6283cb1
    role: context
  - path: reviews/structured/20261228T102755Z-mesodinium-nuclear-markers/review.md
    sha256: 509231e6f81460163e125c215b1db4e9b9d915c85833afcf5e2576625e895eb8
    role: context
  - path: reviews/structured/20261228T102755Z-mesodinium-nuclear-markers/review.yaml
    sha256: 5179e2224dd7a3632b5064aef2e83d5b0e1d1b7ba5f19206123fadbf1394850d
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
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
  - path: tests/test_new_history_record.py
    sha256: 16787978d841ab9f0090082a1c80f3c519da283bcf7d20500fa695b37121dd96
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
  - path: tests/test_validate_history_links.py
    sha256: 3292b187a91232f4d79cf96226cbb4851d481e79821270576583950323fd7d63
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
  ownership_note: Check nuclear and plastid counts in the primary Mesodinium chamaeleon
    supplement. Test obligatory pair retention and the interpretation of the uncertainty
    bars.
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
  summary: The UniProt audit reported no findings for 657 uses.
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
  summary: The discussion distinguishes close association from a fixed count of one
    nucleus per plastid.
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
  summary: All 387 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000630
  command: uv run --offline pytest -q --tb=short tests/test_discussions_deep_links.py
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
  summary: All 1002 examples passed structural checks. Taxon resolution was checked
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
  summary: All 45 overlapping checks passed for discussion anchors and data, curation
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
  summary: The writer accepted the change. Two negative checks rejected a missing
    reference and an invalid support value.
  target_ids:
  - traitmech:000630
  command: Run the guarded writer and inspect evidence and anchors
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The excerpts match the primary article and its supplement. The three calibrations
    agree on the rounded positions. With a total of 19 and two counts fixed at three
    and eight, all five nonnegative splits give smaller standard errors than the plotted
    half-length.
  target_ids:
  - traitmech:000630
  command: Verify four excerpts, the three panels of Figure S1 and possible counts
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page and index preserve the evidence, its qualifications and the open
    question. The priority table did not change.
  target_ids:
  - traitmech:000630
  command: Compare the record and discussion with their rendered versions
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 1002 examples resolve. The 88 label warnings on other records are identical
    to those before the change. Both examples on this record retain their original
    labels and identifiers.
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
  summary: All 188 recorded inputs match the local source commit.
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
    All priority scores and actions agree. The two assertions failed on the same lines
    for both revisions.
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
  locator: Discussion of inheritance and control, final two paragraphs and last four
    evidence entries
  accessed_at: '2026-12-28T14:46:16Z'
  support: supports
  summary: The record distinguishes the observation of proximity from the proposed
    retention of a nucleus and a plastid together.
  snapshot_sha256: ba5c674c0d68c722168efa9c0060c0ad1785dce9d93c9eb98153cbb91e7457ad
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261228T102755Z-mesodinium-nuclear-markers/review.yaml
  locator: Open finding on the fate of individual nuclei
  accessed_at: '2026-12-28T14:46:16Z'
  support: context_only
  summary: Microscopy and gene detection in pooled samples cannot identify the fate
    of a particular nucleus.
  snapshot_sha256: 5179e2224dd7a3632b5064aef2e83d5b0e1d1b7ba5f19206123fadbf1394850d
- evidence_id: proximity
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Results on expansion microscopy, Figure 1 and Figure S1B
  accessed_at: '2026-12-28T14:46:16Z'
  support: supports
  summary: Jacobs and colleagues describe a prey nucleus close to each plastid. They
    consider a surrounding digestive vacuole likely.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: model
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Discussion of the integrity and fate of sequestered organelle complexes
  accessed_at: '2026-12-28T14:46:16Z'
  support: partial
  summary: The authors use a one-to-one ratio to support persistence of the complex.
    Passage to daughters remains one explanation among several for declining counts.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: sampling
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Methods on expansion microscopy
  accessed_at: '2026-12-28T14:46:16Z'
  support: supports
  summary: The imaging experiment used separate samples from the measurements of gene
    expression.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: nuclear
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Supplementary Figure S1A and caption, day 2
  accessed_at: '2026-12-28T14:46:16Z'
  support: supports
  summary: The label gives four hosts. The mean is about 4.75 prey nuclei per host.
    The bar extends about 2.17 above and below the mean.
  snapshot_sha256: 2babd12ad2231fa090134fc037dd235a83d4e801ce86488acb15cbadbbb2c1da
- evidence_id: paired
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Supplementary Figure S1B and caption, upper day 2 point
  accessed_at: '2026-12-28T14:46:16Z'
  support: supports
  summary: The horizontal axis counts distinguishable plastids. The upper red mark
    lies near seven plastids and eight nuclei. Overlap and plotting offsets limit
    what can be read from the other marks.
  snapshot_sha256: 2babd12ad2231fa090134fc037dd235a83d4e801ce86488acb15cbadbbb2c1da
- evidence_id: plastids
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Supplementary Figure S1C, day 2, horizontal coordinates
  accessed_at: '2026-12-28T14:46:16Z'
  support: supports
  summary: The red marks fall near three, four, four and seven plastids. Points in
    the two scatterplots have no cell identifiers.
  snapshot_sha256: 2babd12ad2231fa090134fc037dd235a83d4e801ce86488acb15cbadbbb2c1da
- evidence_id: arithmetic
  kind: record_content
  reference: research/karyoklepty-pairing-sources-2026-12-28.json
  locator: Comparison of the three panels, tick fits and the standard error check
  accessed_at: '2026-12-28T14:46:16Z'
  support: supports
  summary: Three calibrations and a display offset check preserve the rounded counts.
    At the stated total and two visible levels the largest possible ordinary sample
    standard error is about 1.97.
  snapshot_sha256: 44066b40287352a1d1e91be9e1ee66ea3ec202930ec8ef6e9d9a6902e7ea3fe7
- evidence_id: data
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Data availability, DOI 10.5281/zenodo.21112941
  accessed_at: '2026-12-28T14:46:16Z'
  support: context_only
  summary: The article directs readers to a separate dataset for physiological data
    and scripts. The underlying code was unavailable in the local sources checked.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
assessments:
- assessment_id: identity
  area: identity
  topic: Which host and prey does the comparison cover?
  outcome: supported
  summary: The images concern Mesodinium chamaeleon NRMC-1802 after feeding on Storeatula
    major. The inference does not extend to central prey nuclei in Mesodinium rubrum.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - proximity
  - sampling
- assessment_id: counts
  area: evidence
  topic: Do the counts establish exactly one nucleus for every plastid?
  outcome: supported
  summary: The upper day 2 point lies away from the equality line. Panels A and C
    suggest totals of 19 and 18 if they describe the same four hosts. Counts alone
    leave the physical association of individual organelles open.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - nuclear
  - paired
  - plastids
  - arithmetic
- assessment_id: scale
  area: evidence
  topic: Is the day 2 bar consistent with one standard error?
  outcome: supported
  summary: With four hosts totaling 19 nuclei and two counts of three and eight, one
    ordinary standard error cannot reach the displayed half-length. Other sampling
    or plotting conventions remain possible.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - nuclear
  - paired
  - arithmetic
  - data
- assessment_id: independence
  area: provenance
  topic: How many studies do the panels represent?
  outcome: supported
  summary: The supplement and article belong to one publication. The three panels
    are complementary views. There is no independent replication in this comparison.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - sampling
  - paired
  - nuclear
  - plastids
- assessment_id: viability
  area: scope
  topic: Do the images establish the function of a particular nucleus?
  outcome: supported
  summary: Microscopy and expression used separate samples. Proximity cannot link
    a given nucleus to the use of a specific nuclear product.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - proximity
  - prior
  - sampling
- assessment_id: partition
  area: scope
  topic: Does a count difference show that organelles separate?
  outcome: supported
  summary: An indistinguishable plastid could account for a count difference. Matching
    counts would also fail to identify which organelles passed together to a daughter.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - paired
  - model
  - plastids
- assessment_id: role
  area: graph
  topic: Is a physical driver of selective retention established?
  outcome: concern
  summary: The evidence identifies a spatial association and a hypothesis about the
    fate of pairs. It leaves open the process that spares a nucleus and permits its
    use.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - prior
  - record
  - model
  - paired
findings:
- finding_id: role
  issue_key: karyoklepty-control-and-inheritance-mechanism
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The mechanism that preserves a functional prey nucleus remains open
  description: Close association and similar numbers of nuclei and plastids do not
    explain selective nuclear retention. The figure does not resolve the fate of individual
    pairs.
  target_ids:
  - traitmech:000630
  field_paths:
  - causal_graphs
  - discussions#karyoklepty-control-and-inheritance-mechanism
  evidence_ids:
  - record
  - prior
  - proximity
  - model
  - paired
  - arithmetic
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
actions:
- action_id: check-role
  description: Check the underlying counts and review primary observations that connect
    selective retention to the activity of the retained nucleus.
  finding_ids:
  - role
  target_ids:
  - traitmech:000630
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the cell identifiers, plotted offsets and bar calculation in Figure S1
    before interpreting the discrepancy.
  - Check for direct evidence of a physical driver or an identified protein linking
    selective retention to use of prey nuclei in a documented host.
links:
- research/karyoklepty-pairing-sources-2026-12-28.json
- research/karyoklepty-pairing-research-2026-12-28.md
- history/records/karyoklepty/2026-12-28T143953Z-codex-1e244d.yaml
- reviews/structured/20261228T102755Z-mesodinium-nuclear-markers/review.yaml
- research/karyoklepty-chamaeleon-sources-2026-12-26.json
- research/karyoklepty-dilution-sources-2026-12-28.json
limitations:
- The three panels belong to one study. Marker positions are approximate. The source
  does not establish the exact display offsets or identify individual hosts across
  panels.
- Nuclei and distinguishable plastids can be counted differently. The comparison does
  not establish a biological mismatch, selective loss or preservation of a particular
  nucleus.
- The original analysis scripts and individual count table were unavailable for this
  check. The conditional calculation cannot identify the actual error bar convention.
- Microscopy and RNA measurements came from separate experiments. The observations
  cannot show a physical cause of selective nuclear retention or demonstrate nuclear
  use in the same cell.
- Two optional priority tests failed on both the preceding and revised corpus.
tags:
- microbiology
- ciliates
- karyoklepty
```
