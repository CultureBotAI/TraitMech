# How closely does photosynthesis track retention of prey nuclei in Mesodinium?

- Review: 20261227T034726Z-mesodinium-nuclear-function
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T03:36:31Z
- Finished UTC: 2026-12-27T03:47:26Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The fraction of M. rubrum cells with a centered nucleus began to decline before mean carbon uptake fell. In M. chamaeleon, the timing of peak electron transport is consistent across figures but the rate scales disagree. The observations leave the mechanism open.

## Scope And Provenance

Compare retention of prey nuclei with photosynthetic activity in two Mesodinium species.

Selection: The existing discussion asks about the extent of nuclear control. Two archived primary studies compared nuclear observations with physiological measurements.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8da62b153ad2fdfe7228c4544fb6b34a048384b4.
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
| audit uniprot | passed | True | traitmech:000630 | The maintained audit reused the existing protein records. This edit introduces no protein claim. |
| ground nodes | passed | True | traitmech:000630 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000630 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000630 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000630 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000630 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000630 | All 354 focused tests passed, including the karyoklepty tests, UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000630 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000630 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000630 | The structural canonical example audit passed with live resolution disabled. The two examples and their identifiers are unchanged. |
| discussion and provenance tests | passed | True | traitmech:000630 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000630 | The candidate passed the guarded round trip, anchor and excerpt checks. Only two evidence notes and the discussion of control and inheritance changed before adding curation history. |
| source check | passed | True | traitmech:000630 | Matched six excerpts to primary full texts. Checked the measurement definitions, timing and captions, and compared the heights in Figure 2C with the printed scale. |
| product comparison | passed | True | traitmech:000630 | The trait page contains the new passages and their explanations. The open question has nine evidence entries in the discussion index. Graph, protein and priority reports are unchanged. |
| qc | passed | True | traitmech:000630 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000630 | The 119 recorded inputs matched their Git blobs. |
| Corpus priority tests | failed | False | traitmech:000630 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000630 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. The priority tables are identical. The target still needs a causal graph. |

## Scientific And Domain Assessments

### Are the host and prey pairings interchangeable?

identity: supported. Targets: traitmech:000630.

The carbon measurements concern M. rubrum with Teleaulax amphioxeia. The electron transport series concerns M. chamaeleon with Storeatula major. The record distinguishes the two examples.

### What did the two assays measure?

scope: supported. Targets: traitmech:000630.

One estimates carbon uptake per cell from bulk samples. The other uses electron transport. Neither identifies the contribution of a particular retained nucleus in the cell under observation.

### Did carbon uptake fall as soon as fewer cells retained a centered nucleus?

evidence: supported. Targets: traitmech:000630.

Nuclear prevalence had fallen to about 70% by days 8–11. Uptake held steady through day 11. The series supports an association without establishing a simultaneous response. Chloroplast counts alone also miss changes in volume.

### Can the electron transport peaks be assigned an absolute value?

consistency: concern. Targets: traitmech:000630.

The Results and Figure 5A agree approximately. The original Figure 2 has a much larger scale for both conditions with the same units. The methods do not explain the difference. Retain the order of the peaks and flag the discrepancy.

### Does a fitted curve establish control of plastid function?

grounding: supported. Targets: traitmech:000630.

A higher fraction of transcripts assigned to lipid metabolism need not mean more lipid synthesis. The model display rule cannot establish significance, and the missing line for growth cannot establish absence of an effect.

### Which causal step is still missing?

graph: concern. Targets: traitmech:000630.

The population trends do not isolate the contribution of an individual retained nucleus from effects of feeding, other organelles or the host. How the host selectively retains a nucleus and which products support plastid function remain unresolved.

## Findings

### function: Population evidence leaves the role of individual retained nuclei unresolved

major / open / confirmed; issue key: karyoklepty-control-and-inheritance-mechanism.

The two studies link nuclear prevalence or transcription to physiology at the culture level. Neither establishes how a nucleus avoids digestion or identifies a causal product of that nucleus.

## Recommended Actions And Acceptance Checks

### review-nuclear-function

Review direct evidence about selective retention and the physiological contribution of retained prey nuclei within a documented host and prey pairing.

- Distinguish retention of a nucleus from retention of plastids and from host responses to feeding.
- Require direct support for each proposed causal step. Preserve the distinction between uptake and electron transport and resolve the rate scale before using an absolute value.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/karyoklepty.yaml; Evidence from 2017 and 2026 and the discussion of control and inheritance | supports | The notes separate the timing of nuclear retention, carbon uptake and electron transport. The discussion leaves selective retention and its functional consequences open. |
| prior | reviews/structured/20261227T001300Z-centered-prey-nuclei/review.yaml; Inheritance and replacement of prey nuclei | context_only | The prior review distinguished the fate of a centered nucleus during host division from its replacement. Here the question concerns physiological function during starvation and feeding. |
| carbon | DOI:10.3389/fmicb.2017.00423; Experiment 1, Methods for photosynthesis, Results for Figures 3C and 4 | supports | Uptake of labeled inorganic carbon was corrected for dark uptake and normalized by cell count. Uptake remained steady through day 11 despite an earlier decline in prevalence of the centered prey nucleus. Both measures were lower by day 29. |
| counts | DOI:10.3389/fmicb.2017.00423; Experiment 1, Figures 3B and 4, Results and Discussion | supports | Carbon uptake was associated with the prevalence of a centered prey nucleus across samples (r² = 0.955). The fit against chloroplast count gave r² = 0. Volume per cell declined while count was still steady. The authors leave a contribution of host nuclei open. |
| methods | DOI:10.1093/ismejo/wrag204; Methods for expansion microscopy, growth and photophysiology | supports | The investigators washed away free prey before measuring physiology. Microscopy came from a second experiment. Growth estimates use three-day windows. Electron transport serves as a proxy for photosynthesis. |
| rates | DOI:10.1093/ismejo/wrag204; Results for Figure 2 and Methods for the light response | supports | The text gives 0.14 for the starved sample and 0.59 for day 1 in pmol electrons per cell per second. The Methods describe both a maximum per unit chlorophyll and a rate at growth irradiance converted to a per-cell value. |
| axes | DOI:10.1093/ismejo/wrag204; PDF page 6, Figure 2A–E and page 9, Figure 5A | supports | In 2C and 2E the starved and day 1 values are near 2 and 9. The axes in 5A put those points near 0.14 and 0.6 with the same units. Peak mean electron transport precedes the highest mean growth estimate and PSII yield. |
| lipids | DOI:10.1093/ismejo/wrag204; Figure 5, lipid metabolism panels, retained prey nucleus in red | supports | The authors show a rising fit for the fraction of transcripts assigned to lipid metabolism against electron transport in panel A. They draw no corresponding red curve against growth in panel B. |
| fractions | DOI:10.1093/ismejo/wrag204; Methods for functional categories and legend of Figure 5 | supports | The transcript fractions have separate denominators for host and prey. Functional assignments can overlap. The authors caution against treating curves that pass the display threshold as evidence of statistical significance. |
| supplement | DOI:10.1093/ismejo/wrag204; Supplementary information document, captions of Figures S11 and S12 | supports | The pathway captions distinguish the photosynthesis and growth comparisons. Both caution that a displayed curve need not indicate significance. |
| inventory | research/karyoklepty-physiology-sources-2026-12-27.json; Comparison of per-cell rates and timing | context_only | The inventory keeps the approximate figure readings separate from the values in the text. It records six full-text passage matches and all four original file hashes. |

## Limits And Additional Notes

- The 2017 carbon assay and the microscopy provide population summaries. They do not pair nucleus status and carbon uptake in a single cell.
- The 2026 microscopy came from a separate experiment. The electron transport rates in the Results and Figure 5A disagree in scale with Figure 2C and E. Approximate readings of the axes are for comparison only.
- A fitted trend across feeding states does not establish an effect of a particular transcript, protein or retained prey nucleus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T034726Z-mesodinium-nuclear-function
kind: record
repository: CultureBotAI/TraitMech
title: How closely does photosynthesis track retention of prey nuclei in Mesodinium?
started_at: '2026-12-27T03:36:31Z'
finished_at: '2026-12-27T03:47:26Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared primary texts, figures, supplemental captions
    and the rendered record. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The fraction of M. rubrum cells with a centered nucleus began to decline
  before mean carbon uptake fell. In M. chamaeleon, the timing of peak electron transport
  is consistent across figures but the rate scales disagree. The observations leave
  the mechanism open.
scope:
  description: Compare retention of prey nuclei with photosynthetic activity in two
    Mesodinium species.
  selection: The existing discussion asks about the extent of nuclear control. Two
    archived primary studies compared nuclear observations with physiological measurements.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000630
  exclusions:
  - target: Absolute electron transport estimates
    reason: The article reports inconsistent numerical scales for the same units.
  - target: Individual nuclear lineages
    reason: The comparisons use measurements across samples.
source:
  git_revision: 8da62b153ad2fdfe7228c4544fb6b34a048384b4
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
  - path: app/discussions/data.js
    sha256: 79866d115b794e0b7b7eab6f659a7b22f156b53cc893ea2d30f4aa3c6fac7ee4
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
    sha256: 84cd4b2be66695b45a9a377296b1465b1b3336a8164ed6180f44dea7e768741b
    role: context
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: e37d52e16d9ebcd5829be9e76af82e2da4e91ee4c34ebc4bf44607f15557c224
    role: target
  - path: data/traits/physiology/kleptoplasty.yaml
    sha256: 0c0ccce140c8dc87adafeb644cdb9ad0230a2d554ca56f4d7f2627b0532c10e6
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: d6fda5fe85ff75d02ee50c61ab473ca9c299b186d5894908a0e5f98ea7cf6430
    role: context
  - path: data/traits/physiology/phototrophic.yaml
    sha256: d3d1e0753b809ac806d81a163e38a059a90ca0c05a1cf6ddae1941ed6a36c91a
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
    sha256: af5fca9a72394a517d326c5d5b23bba5b74049280ed7640522fc71f20c85a268
    role: context
  - path: pages/category/ecology.html
    sha256: b5397abbb985fda085ee1bae50eb0dbc183455a6251422bc08b8565b51e7674f
    role: context
  - path: pages/category/environment.html
    sha256: a60a99cfe748629a1c7002332eed8d37679099f6c9b06e87175298e283e08da4
    role: context
  - path: pages/category/genomics.html
    sha256: 9c12c34ea4b850b0ec0f36d4cdd605ac652e0cdec9e2be665a14adaf43b53d38
    role: context
  - path: pages/category/metabolism.html
    sha256: 3bb711bd7374203345e2442eb4f0c0f3c664861a51c8fb1d6138efc4cb91b9a1
    role: context
  - path: pages/category/morphology.html
    sha256: 93aaa7a68fb729ecf498068d6a553ff526e2b176217ba1ed74017ea0e75a055a
    role: context
  - path: pages/category/observation.html
    sha256: fb1259440e3bb4a93e17cdf29457d5782e7859cbcea912b5a66f27d293db0242
    role: context
  - path: pages/category/other.html
    sha256: b9c90fdd18a53152c2394088fd78223113546533151d5ea03f8cc4b29349521e
    role: context
  - path: pages/category/physiology.html
    sha256: b494d38694dfdff8e1ee45cb94d28cb78462a530d83b6e6233a10dabf7eeae20
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 2342074645e64c60b6f1c4dfc00172fbe1106afc3cf25cf36d87588e0d960713
    role: context
  - path: pages/category/upper.html
    sha256: 19b46817ab5382a706aa1899d305a2f76cef13ba461ae4f5bce63223d3021423
    role: context
  - path: pages/data/traits.json
    sha256: 38ce689bc59bf207dac74fa9c93fd5350785ba9ed29160b2dc3f73e8100e716a
    role: context
  - path: pages/graph.html
    sha256: 6d88526118aea5799e88c675714b40e41067a9775ae9215e378bf10f8f0feeed
    role: context
  - path: pages/index.html
    sha256: 57a7e21873443abfac6fb24639a2020e66cabb4c6601e8e7ec64a8a1e562245f
    role: context
  - path: pages/map.html
    sha256: 3738696e85c093e5a128ef58bfc870c33ec46d9a34ee274d4cccc0c1fae30983
    role: context
  - path: pages/sequence-map.html
    sha256: 8064dcce84ee52edd4cc666df7bdad283b5ccc4e53abb1cc6d4ab50d13abb3e4
    role: context
  - path: pages/traits/physiology/karyoklepty.html
    sha256: aeaaad32f9723368b05e01c0698bce8cdff39745fdc35bb4a4b608bd6349f42a
    role: context
  - path: pages/umap.html
    sha256: b7e60d252086b82fd6fe27c5853f4c62100a4cc59f09ee77a1be2b4ca42766a3
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: a32366215e27c4237d25e241a3226ba8bc9e4ae78d48f8aca3c5c743484b95a6
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 9ef42055317dec9a25169facb11e7bc5f21aff287523647399a6cab6933f3600
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: fd8849b82085fa1bac2b1c083a31fc599b20b4e15fa9370d9c34392d7b452418
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 5c7ffca6881e5c0c2fcc24fc21c78e22de122226666e1c14bfc69f6f614e35b8
    role: context
  - path: research/karyoklepty-chamaeleon-research-2026-12-26.md
    sha256: 0713205cea8ac9ec4e4c8d75ab305e87dd98c0c4fdbff94a5a80d58974714c30
    role: context
  - path: research/karyoklepty-chamaeleon-sources-2026-12-26.json
    sha256: 0c20b13aeffde617dc87e938119a2557b39cac1dc413c4956ef97fd0de73d71a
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
  - path: research/karyoklepty-physiology-research-2026-12-27.md
    sha256: b40c11835564c1ef2950e6325b53ad5e52345bb840aa3c850912e256058d2227
    role: context
  - path: research/karyoklepty-physiology-sources-2026-12-27.json
    sha256: 58ce916cef95c5fce0d43477e290becad77cb734784f3a6858042b3207e879d4
    role: context
  - path: research/karyoklepty-transcription-research-2026-12-26.md
    sha256: a0a02b700be1b554e73547e76694e1228598272f0dd931241143ca6261499fe7
    role: context
  - path: research/karyoklepty-transcription-sources-2026-12-26.json
    sha256: 8320ff8514425742d424ff7bfbd09bd1462d854e2e9bb917c282cf549e24f30a
    role: context
  - path: research/kleptoplasty-causal-research-2026-12-26.md
    sha256: 155623dd3b8dc8b66f6e7361626e83d2ff0a7747328f134c65e63bea7281e864
    role: context
  - path: research/kleptoplasty-causal-sources-2026-12-26.json
    sha256: 573e1c0a299a6f7866f4bcb8cff4645b0b132d686977017bac32cc644e4dba9c
    role: context
  - path: reviews/structured/20261226T075637Z-mesodinium-prey-nuclear-fate/review.md
    sha256: 007c754886fada3175ff64b0d4b808aa8a17f9e8fba439b4e431ed2d2ec98a1f
    role: context
  - path: reviews/structured/20261226T075637Z-mesodinium-prey-nuclear-fate/review.yaml
    sha256: b808a7220ff89c29ee2f2946d2c8d583be6fb1a17329a8b2dcac09311fa4c85a
    role: context
  - path: reviews/structured/20261226T125707Z-mesodinium-transcripts/review.md
    sha256: 35b32f476124a4b9630d253ae9bad3ac14581885f1da2eefa79516160dd346da
    role: context
  - path: reviews/structured/20261226T125707Z-mesodinium-transcripts/review.yaml
    sha256: 26238ddf156e5e1d235b869f41397133126a4e282598b241a7dca38afe59fa22
    role: context
  - path: reviews/structured/20261226T221944Z-mesodinium-chamaeleon-prey-nuclei/review.md
    sha256: 6941f15ea87cd9cf0d365200452891b559f9ab21e5795b777ce89618d9d8bfc4
    role: context
  - path: reviews/structured/20261226T221944Z-mesodinium-chamaeleon-prey-nuclei/review.yaml
    sha256: 404672827e1860ca03220b172bc93a11a2d72d8896031506c14447ea7f09e760
    role: context
  - path: reviews/structured/20261227T001300Z-centered-prey-nuclei/review.md
    sha256: 38a4446090dc13649bf1690eb3a1e7f89895a2e924a08959f31e4b3b81cfe723
    role: context
  - path: reviews/structured/20261227T001300Z-centered-prey-nuclei/review.yaml
    sha256: ef3b4de3aefaf23591fc489ee8521b2d8c174c38e8d7e51217bdc435641fd382
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_karyoklepty_trait.py
    sha256: 38bcef080d117b28ef30078d1296504ac83331442c2baee82c1e63d03b261c52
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
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/karyoklepty.yaml
  target_id: traitmech:000630
  label: karyoklepty
  ownership_note: Compare the measured contribution of retained prey nuclei to photosynthetic
    function in two ciliate species. Keep nuclear counts and RNA separate from evidence
    for a mechanism.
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
  summary: The maintained audit reused the existing protein records. This edit introduces
    no protein claim.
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
  summary: The maintained command completed successfully.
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
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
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
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 969 records with
    graphs.
  target_ids:
  - traitmech:000630
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 354 focused tests passed, including the karyoklepty tests, UniProt
    grounding, graph connectivity, predicate domains, evidence, protein examples,
    strict validation, guarded writes, proposal citations and rendered pages.
  target_ids:
  - traitmech:000630
  command: uv run --offline pytest -q --tb=short tests/test_add_karyoklepty_trait.py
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
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000630
  command: just validate-strict data/traits/physiology/karyoklepty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The two examples and their identifiers are unchanged.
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
  summary: The candidate passed the guarded round trip, anchor and excerpt checks.
    Only two evidence notes and the discussion of control and inheritance changed
    before adding curation history.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Matched six excerpts to primary full texts. Checked the measurement definitions,
    timing and captions, and compared the heights in Figure 2C with the printed scale.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The trait page contains the new passages and their explanations. The open
    question has nine evidence entries in the discussion index. Graph, protein and
    priority reports are unchanged.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python $REVIEW_WORK/verify_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000630
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 119 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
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
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. The priority tables are identical. The target still needs
    a causal graph.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/karyoklepty.yaml
  locator: Evidence from 2017 and 2026 and the discussion of control and inheritance
  accessed_at: '2026-12-27T03:47:26Z'
  support: supports
  summary: The notes separate the timing of nuclear retention, carbon uptake and electron
    transport. The discussion leaves selective retention and its functional consequences
    open.
  snapshot_sha256: e37d52e16d9ebcd5829be9e76af82e2da4e91ee4c34ebc4bf44607f15557c224
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T001300Z-centered-prey-nuclei/review.yaml
  locator: Inheritance and replacement of prey nuclei
  accessed_at: '2026-12-27T03:47:26Z'
  support: context_only
  summary: The prior review distinguished the fate of a centered nucleus during host
    division from its replacement. Here the question concerns physiological function
    during starvation and feeding.
  snapshot_sha256: ef3b4de3aefaf23591fc489ee8521b2d8c174c38e8d7e51217bdc435641fd382
- evidence_id: carbon
  kind: primary_source
  reference: DOI:10.3389/fmicb.2017.00423
  locator: Experiment 1, Methods for photosynthesis, Results for Figures 3C and 4
  accessed_at: '2026-12-27T03:47:26Z'
  support: supports
  summary: Uptake of labeled inorganic carbon was corrected for dark uptake and normalized
    by cell count. Uptake remained steady through day 11 despite an earlier decline
    in prevalence of the centered prey nucleus. Both measures were lower by day 29.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: counts
  kind: primary_source
  reference: DOI:10.3389/fmicb.2017.00423
  locator: Experiment 1, Figures 3B and 4, Results and Discussion
  accessed_at: '2026-12-27T03:47:26Z'
  support: supports
  summary: Carbon uptake was associated with the prevalence of a centered prey nucleus
    across samples (r² = 0.955). The fit against chloroplast count gave r² = 0. Volume
    per cell declined while count was still steady. The authors leave a contribution
    of host nuclei open.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: methods
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Methods for expansion microscopy, growth and photophysiology
  accessed_at: '2026-12-27T03:47:26Z'
  support: supports
  summary: The investigators washed away free prey before measuring physiology. Microscopy
    came from a second experiment. Growth estimates use three-day windows. Electron
    transport serves as a proxy for photosynthesis.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: rates
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Results for Figure 2 and Methods for the light response
  accessed_at: '2026-12-27T03:47:26Z'
  support: supports
  summary: The text gives 0.14 for the starved sample and 0.59 for day 1 in pmol electrons
    per cell per second. The Methods describe both a maximum per unit chlorophyll
    and a rate at growth irradiance converted to a per-cell value.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: axes
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: PDF page 6, Figure 2A–E and page 9, Figure 5A
  accessed_at: '2026-12-27T03:47:26Z'
  support: supports
  summary: In 2C and 2E the starved and day 1 values are near 2 and 9. The axes in
    5A put those points near 0.14 and 0.6 with the same units. Peak mean electron
    transport precedes the highest mean growth estimate and PSII yield.
  snapshot_sha256: 6c5b58d8cfd81602c0e771c87a8f7e586e31c8d3f850a7ba30b86a360ebbef0e
- evidence_id: lipids
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Figure 5, lipid metabolism panels, retained prey nucleus in red
  accessed_at: '2026-12-27T03:47:26Z'
  support: supports
  summary: The authors show a rising fit for the fraction of transcripts assigned
    to lipid metabolism against electron transport in panel A. They draw no corresponding
    red curve against growth in panel B.
  snapshot_sha256: 6c5b58d8cfd81602c0e771c87a8f7e586e31c8d3f850a7ba30b86a360ebbef0e
- evidence_id: fractions
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Methods for functional categories and legend of Figure 5
  accessed_at: '2026-12-27T03:47:26Z'
  support: supports
  summary: The transcript fractions have separate denominators for host and prey.
    Functional assignments can overlap. The authors caution against treating curves
    that pass the display threshold as evidence of statistical significance.
  snapshot_sha256: d8b048e341bdd47f6398803731d2a27b74c08ed7d6d4b85fd78ecf6a73fcf342
- evidence_id: supplement
  kind: primary_source
  reference: DOI:10.1093/ismejo/wrag204
  locator: Supplementary information document, captions of Figures S11 and S12
  accessed_at: '2026-12-27T03:47:26Z'
  support: supports
  summary: The pathway captions distinguish the photosynthesis and growth comparisons.
    Both caution that a displayed curve need not indicate significance.
  snapshot_sha256: 2babd12ad2231fa090134fc037dd235a83d4e801ce86488acb15cbadbbb2c1da
- evidence_id: inventory
  kind: record_content
  reference: research/karyoklepty-physiology-sources-2026-12-27.json
  locator: Comparison of per-cell rates and timing
  accessed_at: '2026-12-27T03:47:26Z'
  support: context_only
  summary: The inventory keeps the approximate figure readings separate from the values
    in the text. It records six full-text passage matches and all four original file
    hashes.
  snapshot_sha256: 58ce916cef95c5fce0d43477e290becad77cb734784f3a6858042b3207e879d4
assessments:
- assessment_id: species
  area: identity
  topic: Are the host and prey pairings interchangeable?
  outcome: supported
  summary: The carbon measurements concern M. rubrum with Teleaulax amphioxeia. The
    electron transport series concerns M. chamaeleon with Storeatula major. The record
    distinguishes the two examples.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - carbon
  - methods
- assessment_id: measurement
  area: scope
  topic: What did the two assays measure?
  outcome: supported
  summary: One estimates carbon uptake per cell from bulk samples. The other uses
    electron transport. Neither identifies the contribution of a particular retained
    nucleus in the cell under observation.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - carbon
  - methods
- assessment_id: timing
  area: evidence
  topic: Did carbon uptake fall as soon as fewer cells retained a centered nucleus?
  outcome: supported
  summary: Nuclear prevalence had fallen to about 70% by days 8–11. Uptake held steady
    through day 11. The series supports an association without establishing a simultaneous
    response. Chloroplast counts alone also miss changes in volume.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - carbon
  - counts
- assessment_id: units
  area: consistency
  topic: Can the electron transport peaks be assigned an absolute value?
  outcome: concern
  summary: The Results and Figure 5A agree approximately. The original Figure 2 has
    a much larger scale for both conditions with the same units. The methods do not
    explain the difference. Retain the order of the peaks and flag the discrepancy.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - rates
  - axes
  - inventory
- assessment_id: expression
  area: grounding
  topic: Does a fitted curve establish control of plastid function?
  outcome: supported
  summary: A higher fraction of transcripts assigned to lipid metabolism need not
    mean more lipid synthesis. The model display rule cannot establish significance,
    and the missing line for growth cannot establish absence of an effect.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - lipids
  - fractions
  - supplement
- assessment_id: control
  area: graph
  topic: Which causal step is still missing?
  outcome: concern
  summary: The population trends do not isolate the contribution of an individual
    retained nucleus from effects of feeding, other organelles or the host. How the
    host selectively retains a nucleus and which products support plastid function
    remain unresolved.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - prior
  - methods
  - carbon
  - lipids
findings:
- finding_id: function
  issue_key: karyoklepty-control-and-inheritance-mechanism
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Population evidence leaves the role of individual retained nuclei unresolved
  description: The two studies link nuclear prevalence or transcription to physiology
    at the culture level. Neither establishes how a nucleus avoids digestion or identifies
    a causal product of that nucleus.
  target_ids:
  - traitmech:000630
  field_paths:
  - causal_graphs
  - discussions#karyoklepty-control-and-inheritance-mechanism
  evidence_ids:
  - record
  - carbon
  - counts
  - methods
  - axes
  - lipids
  - fractions
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
actions:
- action_id: review-nuclear-function
  description: Review direct evidence about selective retention and the physiological
    contribution of retained prey nuclei within a documented host and prey pairing.
  finding_ids:
  - function
  target_ids:
  - traitmech:000630
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish retention of a nucleus from retention of plastids and from host responses
    to feeding.
  - Require direct support for each proposed causal step. Preserve the distinction
    between uptake and electron transport and resolve the rate scale before using
    an absolute value.
links:
- research/karyoklepty-physiology-sources-2026-12-27.json
- research/karyoklepty-physiology-research-2026-12-27.md
- history/records/karyoklepty/2026-12-27T034035Z-codex-f3ca7c.yaml
- reviews/structured/20261227T001300Z-centered-prey-nuclei/review.yaml
limitations:
- The 2017 carbon assay and the microscopy provide population summaries. They do not
  pair nucleus status and carbon uptake in a single cell.
- The 2026 microscopy came from a separate experiment. The electron transport rates
  in the Results and Figure 5A disagree in scale with Figure 2C and E. Approximate
  readings of the axes are for comparison only.
- A fitted trend across feeding states does not establish an effect of a particular
  transcript, protein or retained prey nucleus.
tags:
- microbiology
- karyoklepty
- ciliates
```
