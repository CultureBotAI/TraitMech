# What does the yeast Gsy2 reporter measure when cells cannot make glycogen?

- Review: 20261227T230234Z-yeast-glycogen-and-gsy2-turnover
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T22:53:13Z
- Finished UTC: 2026-12-27T23:02:34Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Glycogen-deficient cells release more GFP from tagged Gsy2 during the first day of nitrogen starvation. Atg2 and Atg17 support processing of both Gsy2 and a soluble control at 48 hours. The reporter cannot establish where the carbohydrate itself is hydrolyzed.

## Scope And Provenance

Review the 13 nodes and 19 edges of autophagy_glycogen_associated_gsy2, the five new relationships, the reference protein and the boundary with autophagic glycogen degradation.

Selection: The question of whether a tagged protein tracks polymer digestion led to a comparison with cells unable to make glycogen.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7209d5ff2faef517f4e5bdb10d9edbde34cb2e19.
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
| audit uniprot | passed | True | traitmech:000638 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000638 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000638 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000638 | The exported discussion data is unchanged. |
| validate history | passed | True | traitmech:000638 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000638 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000638 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000638 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000638 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000638 | All 406 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000638 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000638 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000638 | All 981 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000638 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000638 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | traitmech:000638 | All 31 edge excerpts match. The thirty bar readings from Figure 1D include ten at 24 hours. Reading those ten in the page image with three thresholds gave an absolute difference below 0.0015 from the PDF estimates. |
| rendered | passed | True | traitmech:000638 | Thirteen nodes form one connected component. All nineteen edges and their excerpts appear in the HTML. The embedded Atg15 graph is unchanged. The interactive client was outside this check. |
| taxonomy | passed | True | traitmech:000638 | All 981 examples resolve. The 88 label differences on other records remain unchanged. Saccharomyces cerevisiae is the immediate parent of the S288C strain in the pinned taxonomy. |
| qc | passed | True | traitmech:000638 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000638 | All 168 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000638 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000638 | Only the counts for autophagy changed. The priority action is unchanged. Both versions propose the same 20 pH and salinity combinations and fail the same two assertions. |

## Scientific And Domain Assessments

### Which cargo is degraded?

identity: supported. Targets: traitmech:000638.

Vacuolar processing of a tagged intracellular protein fits the parent definition. It still takes place in the glycogen-deficient cells. It cannot by itself satisfy the narrower definition of polymer degradation.

### Gsy2, synthesis and turnover

graph: supported. Targets: traitmech:000638.

Edges 15 and 16 connect Gsy2 to synthesis and glycogen to the output. Edge 17 captures the negative effect of synthesis on Gsy2 processing during the first day of starvation. The input edge from turnover back to Gsy2 identifies the substrate. This closed path does not imply regulatory feedback.

### What the comparison can distinguish

evidence: supported. Targets: traitmech:000638.

Removing the two glycogenins changes the polymer and can change other aspects of the cell. The results support the direction of the effect. Association with glycogen is consistent with protection from capture, but the study does not locate a single affected step.

### How to read the signals

evidence: supported. Targets: traitmech:000638.

Figure 1D reports fractions of combined signal. Figure 2D and E normalize each series to its own wild type. The bar readings therefore cannot be pooled across figures. The agreement between two extraction methods checks the readings and adds no biological replication.

### Atg2 and Atg17

graph: supported. Targets: traitmech:000638.

The separate comparisons in edges 18 and 19 support positive contributions by Atg2 and Atg17 to processing after prolonged starvation. Both affect Pgk1 as well. The overexpression panel repeats the direction of the effect without establishing an order of action.

### Process and protein identity

grounding: supported. Targets: traitmech:000638.

Glycogen synthesis and vacuolar protein catabolism have separate GO terms. The reviewed names Atg2 and Atg17 preserve the specificity of the deletion comparisons. Broad pathway or complex identifiers could not identify these individual proteins.

### Reference protein and culture provenance

grounding: supported. Targets: traitmech:000638.

The exact taxon counter stays at zero because 559292 is a strain below 4932. The strain-level Atg8 reference and the species-level laboratory example each retain their own source. Neither supplies a sequence assignment for Atg2 or Atg17.

### Limits of the graph

completeness: supported. Targets: traitmech:000638.

The graph distinguishes the first-day effect of glycogen production, longer starvation, and the sporulation observations. Identifying the site and timing of glycogen hydrolysis requires separate evidence about the polymer.

### Article identity and coverage

provenance: supported. Targets: traitmech:000638.

All 31 excerpts on the 19 edges of the reviewed graph and the Atg8 evidence matched the archived article. The PDF and XML provide two views of one study. The seven new excerpts have edge-specific locations and digests.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/autophagy.yaml; Definition, species example and graph autophagy_glycogen_associated_gsy2 | supports | Autophagy encompasses degradation of intracellular material after delivery. The second graph follows delivery of glycogen and turnover of an associated protein. |
| synthesis | https://doi.org/10.1016/j.isci.2024.109810; Introduction and Results for Figure 1 | supports | Gsy2 participates in cytosolic glycogen synthesis. The authors describe glycogen accumulation in wild type and its absence in the double glycogenin deletion. |
| separation | https://doi.org/10.1016/j.isci.2024.109810; Figure 1C and E on printed page 2 | supports | Gsy2 partitions with the pellet in wild type and is predominantly soluble in the comparison lacking glycogenins. The stain control in panel E compares two backgrounds that both lack Atg15. |
| contrasts | https://doi.org/10.1016/j.isci.2024.109810; Figure 1D, five groups of six bars on printed page 2 | supports | At 24 hours the Gsy2 signal rises from roughly 0.03 in wild type to 0.18 without the glycogenins. Pgk1 and Trp4 show smaller differences at that time. The reading for Pgk1 at eight hours cautions against a claim of identical means. |
| interpretation | https://doi.org/10.1016/j.isci.2024.109810; Results for Figure 1D and discussion of reporter reliability | supports | The authors infer that glycogen suppresses processing of the associated enzymes. Some Gsy2 molecules can be free of glycogen. GFP cleavage reports the fate of the fusion protein. |
| two-factors | https://doi.org/10.1016/j.isci.2024.109810; Figure 2D and E on printed page 4 | supports | After 48 hours without nitrogen the mean in cells lacking Atg2 is close to zero and the mean in cells lacking Atg17 is about one fifth of the corresponding wild-type signal for both Gsy2 and Pgk1. Each panel sets its own wild-type mean to one. |
| atg45 | https://doi.org/10.1016/j.isci.2024.109810; Figure 4C on printed page 7 | supports | All five groups overexpress Atg45. At 24 hours the released GFP band is much weaker in the Atg2 and Atg17 comparisons than in the reference. The panel provides no numerical estimate of the difference. |
| captions | https://doi.org/10.1016/j.isci.2024.109810; Figure 1A and D and Figure 2C captions and Results | supports | The first two captions name Glc2. Panel labels and Results name Glc3. The caption gives 52 cells for the last time point in panel 2C, while the plot gives 55. Neither issue affects the Gsy2 comparison in panel 1D. |
| calibration | research/autophagy-gsy2-control-sources-2026-12-27.json; Figure 1D bar heights, axis marks and estimated fractions | supports | The vector paths give thirty plotted means. At 24 hours, reading the top edges in the saved page image agrees to within 0.0015 for all ten means. Both readings use the same figure. |
| atg8 | UniProtKB:P38182; Reviewed entry 213 and sequence 1, organism and cross-references | supports | Atg8 belongs to the S288c reference proteome and has an InterPro link for IPR004241. The reference sequence cannot identify the exact tagged stock used in each assay. |
| taxonomy | NCBITaxon:559292; July 2026 taxonomy, direct parent | supports | The S288C taxon has the species Saccharomyces cerevisiae, taxon 4932, as its direct parent. The species example and protein use different levels of the taxonomy. |
| processes | GO; GO:0005978 and GO:0007039 in the July 2026 release | supports | The first term concerns synthesis of the polymer. The second concerns vacuolar catabolism of protein. |
| relations | RO; RO:0002305, RO:0002234 and RO:0004032 in the December 2025 release | supports | The process-to-process relation specifies a negative effect upstream. The protein relations allow participation within or upstream of the process. Neither interpretation requires direct binding. |
| child | data/traits/physiology/autophagic_glycogen_degradation.yaml; Definition and discussion of the fate of glycogen | context_only | The narrower phenotype requires carbohydrate breakdown after delivery. The protein reporter can be processed in cells lacking that carbohydrate. |

## Limits And Additional Notes

- Figure 1D gives group means and standard deviations for three observations per group. Values derived from bar heights are approximate. The original numerical observations were unavailable.
- The caption and plot disagree on a protein label in Figure 1 and a sample size in Figure 2C. The study does not isolate a specific step by which glycogen alters Gsy2 turnover.
- Processing of a protein reporter leaves the site of glycogen hydrolysis open. The cited supplementary figures were outside this check.
- The review focuses on the Gsy2 graph. The Atg15 graph was checked for preservation. The interactive client was not run.
- The local product validator skipped 122 entries without adapters. All 981 taxonomy examples resolved, with 88 unchanged label differences on other records. Two optional priority tests failed on the same 20 recommendations in the baseline and the current corpus.
- The archived article and protein record were reused locally. Only the GO file among the four items in the new inventory matched a catalog object by digest. No registration or download occurred.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T230234Z-yeast-glycogen-and-gsy2-turnover
kind: record
repository: CultureBotAI/TraitMech
title: What does the yeast Gsy2 reporter measure when cells cannot make glycogen?
started_at: '2026-12-27T22:53:13Z'
finished_at: '2026-12-27T23:02:34Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the source text, inspected the original
    figure panels, compared PDF coordinates with image readings, and verified the
    rendered evidence entries and committed inputs.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Glycogen-deficient cells release more GFP from tagged Gsy2 during the first
  day of nitrogen starvation. Atg2 and Atg17 support processing of both Gsy2 and a
  soluble control at 48 hours. The reporter cannot establish where the carbohydrate
  itself is hydrolyzed.
scope:
  description: Review the 13 nodes and 19 edges of autophagy_glycogen_associated_gsy2,
    the five new relationships, the reference protein and the boundary with autophagic
    glycogen degradation.
  selection: The question of whether a tagged protein tracks polymer digestion led
    to a comparison with cells unable to make glycogen.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000638
  exclusions:
  - target: Autophagic glycogen degradation
    reason: The comparison tests the reporter. It does not trace hydrolysis of vacuolar
      glycogen.
  - target: autophagy_atg15_body_membrane_disassembly
    reason: This separate graph is unchanged. The preservation check covers the data
      and generated graph.
source:
  git_revision: 7209d5ff2faef517f4e5bdb10d9edbde34cb2e19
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
    sha256: a2d881fc7a5359c85e4bf74532ef228edad424291b72acebf9c64825bbf2163a
    role: context
  - path: app/dashboard/priority.json
    sha256: b4952b51e4f3353dc674ce9f9351580ad886bf81fb4ab1fd4c9209e9c98f91d5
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
    sha256: b8f189940a1e00589b0378a8bc0b62e086083d00b7cc15ad4f4ce498b08d9e6b
    role: context
  - path: data/traits/physiology/aggrephagy.yaml
    sha256: 53bc2a3798884c8bc18a0ceb7a3e72c529f65248c51321de64e7b9490bd74848
    role: context
  - path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    sha256: 6ca350437207980b0de300ba74342262e831066eb8c37481a2c97c34547a8974
    role: context
  - path: data/traits/physiology/autophagy.yaml
    sha256: a626ada56e6241c3227895e670b250174c9bd40d32a2a16d906b1de8b06a82ff
    role: target
  - path: data/traits/physiology/mitophagy.yaml
    sha256: 326119172d0fcb22ce7d5d534ff125e8d154cf61fc03fca3e5c6b9a1e526dcd2
    role: context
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
  - path: history/records/autophagic_glycogen_degradation/2026-10-06T172918Z-codex-329b11.yaml
    sha256: 16a79943313201f1c71c96ed7e8df1eaa1bdb7ca3854993f11b442f356d749bd
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-14T015358Z-codex-e7af2b.yaml
    sha256: c5e887ac63aeb59fb02c60f12ae5237e67ef170d1fb29c1785181258488ab9d3
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-26T145013Z-codex-1be502.yaml
    sha256: 3ca9eeebd5a0d65788b14ce584770239b424c5e4fcc47bc5ce06e462ef491975
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-26T195230Z-codex-3d6a0f.yaml
    sha256: 78df6830bd984254a02bf7d39beeefc34dce8d45b7bb64869b8786cda58c5a6d
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-27T130053Z-codex-a83947.yaml
    sha256: b18c033d5043f394f3b0f4d7d4bdef9c4959f76f150167dc54c1bd4978009ede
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
  - path: history/records/autophagy/2026-12-27T070045Z-codex-7e24e7.yaml
    sha256: e07bbfd1159644e8f6f37b6b60c14ed2de9c23f66119047791fd1412bbca60d8
    role: context
  - path: history/records/autophagy/2026-12-27T131404Z-codex-808938.yaml
    sha256: b92a457e071f50ad1c357075dd4828d775521f8e4f74b3bc2815d0542517420c
    role: context
  - path: history/records/autophagy/2026-12-27T225625Z-codex-a85e97.yaml
    sha256: 2a957daf04026c644b4e2744e6be9f2e1aed526f34db21eb3832e9a86792c2fe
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
    sha256: 88a0ab8fcd4017d507a35dd808ec795bc233bb5c8907dd08cb063f0b3f6cb35c
    role: context
  - path: pages/category/ecology.html
    sha256: 82425cd8261bfbe416c1145551215c804e5bd3b1b426c0d54806245b02c09349
    role: context
  - path: pages/category/environment.html
    sha256: d6e86ce80854237c96f4d9100477abe87e77b3ef33fc8d23e2dc89716b43ddf6
    role: context
  - path: pages/category/genomics.html
    sha256: be948a275e675306fd7d10155bb433d59bca46df6eeeb0734609b98da7c2a0c2
    role: context
  - path: pages/category/metabolism.html
    sha256: dac832298b816561bb9dc39240a9b27c99c301ea11c813fcd1d142be05057f35
    role: context
  - path: pages/category/morphology.html
    sha256: 4390c61b3791b1dce4223bc22307e3f845263427d9ba9f5179bf28796dfbf489
    role: context
  - path: pages/category/observation.html
    sha256: cd8e8950bea988507e8c715f8b63c988b1b2148a43e58fc8a44a947f006e1a5c
    role: context
  - path: pages/category/other.html
    sha256: 59d46e8cf1b719006f568ed6fc4a7ca1daefa41f876b96f8beaad70b2ee609d0
    role: context
  - path: pages/category/physiology.html
    sha256: 810397afd428fd38967810605406eeb106321ba4a1df606956aecf0eb61290c0
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 6cef93fda489305735e2ce7bec99bc0e389c7f3dad07af7d4044e58bbadf5ac1
    role: context
  - path: pages/category/upper.html
    sha256: 734a33dab91259144ab5ffd0ed90442de04568175db3747906378b88ed298b2e
    role: context
  - path: pages/data/traits.json
    sha256: bd36bd4c4ecb79c424aaffba2ec41a4360dbd7737f9231ed2d1a2696786630c8
    role: context
  - path: pages/graph.html
    sha256: 8a675feb1d268763d36fa3db827ac64f42912fce2e06ebdef5d314175b571fda
    role: context
  - path: pages/index.html
    sha256: efbf09a1f2fd2fb0522e1ff6051eecc8663603d8c52cd0d301f03a7437f43904
    role: context
  - path: pages/map.html
    sha256: e178ac8d642cd2e0333830794e1125d0fe5ceb90dec8ee6c7ed4ec1c057f79f5
    role: context
  - path: pages/sequence-map.html
    sha256: e182cfd4f3f8d88a48d26b15b3922af894d138fad56f88810a82ffdad523732b
    role: context
  - path: pages/traits/physiology/autophagic_glycogen_degradation.html
    sha256: e6dc615f40cd664d5c2c2499861f8dbb9431ecf58afd36573a9fc34511977ddc
    role: context
  - path: pages/traits/physiology/autophagy.html
    sha256: 8f8f529b2ac78da624593efb32361bd8ca24d0a39414a6f12fd53c9764fecce3
    role: context
  - path: pages/umap.html
    sha256: 021f00d62a2906bcb3603d79fcafd8e74eadb73942e433d3e2203f6bfd404f5f
    role: context
  - path: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
    sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9fef2650cfcccf5d0ca46e0b85853aadb0c800a9adf767131333378aead84e02
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a5d1e907ccce62769833ed1879e0e296fe20bc9be8558cf0caf0b026f013ab76
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 437748489b542bd80291fc6505a7e0a56c73803bde820c793e832f1ef72f769b
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 5236dc5daa894d97906f1af6fd29061b43745e7dc16560551371c4b5a9a714ef
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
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
  - path: research/autophagic_glycogen_degradation-comparisons-research-2026-12-26.md
    sha256: 0a883ee1b9b4fa0225ea5bfca4dcbebd4571f355045d4962b6931bb21b58f3b5
    role: context
  - path: research/autophagic_glycogen_degradation-comparisons-sources-2026-12-26.json
    sha256: dc661a59f7c798de4e8f8af1646448993c3021d5abd13b77e05b8b8d47794dd2
    role: context
  - path: research/autophagic_glycogen_degradation-compartment-research-2026-12-26.md
    sha256: 53c70fc7ca42d544531d619a511d536939954c3e88206c47db16e8f8397fc367
    role: context
  - path: research/autophagic_glycogen_degradation-compartment-sources-2026-12-26.json
    sha256: 04cde3ad781f54d03565ce819b0461b0a6ecea7f13451d6ee6eea884a9ccebb2
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-18.json
    sha256: 7f59c09f9e0d4c06f39bf0db4835b6c0c06986a70683d543c430db16dec8e93c
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-18.md
    sha256: 862e1d6007a55728b338dd82b50719c0d0cb205b8bfc30e0700b15e9f958ea6e
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-19.json
    sha256: 359c58e3cd22fd48839e47ed9c2dc976bb88fc957ada12a1f214eb15f7da3359
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-19.md
    sha256: 92d03dfaa8e113829d743d8c10e4af97d3604d633dabbe76f6eaaf6a6279336a
    role: context
  - path: research/autophagic_glycogen_degradation-protists-mechanism-followup-2026-12-19.json
    sha256: 4786eef39d5342c12e81af9f2ca77e5ad899c3bc85fe856cedf70530e6e96dc5
    role: context
  - path: research/autophagic_glycogen_degradation-protists-mechanism-followup-2026-12-19.md
    sha256: 73236ab174cd4a748aaa5a5eb817d22f5dde0a1ee2f45acd5e05f3efd323e6bb
    role: context
  - path: research/autophagic_glycogen_degradation-sga1-research-2026-12-27.md
    sha256: 2921a20cd956005c1a9d1a3c1af0ffec5e08094f4d797cf7ed7d03bfe53f5971
    role: context
  - path: research/autophagic_glycogen_degradation-sga1-sources-2026-12-27.json
    sha256: cdf1e367affd0932743b3c98ae93c92b3cdbaa1a122fd4611770cd449120110d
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
  - path: research/autophagy-causal-sources-2026-12-13.json
    sha256: 7fab32e12d51e157fd5ece0e7b09ec3cda22bc59bd8729cc7315848757c7f95e
    role: context
  - path: research/autophagy-glycogen-capture-research-2026-12-27.md
    sha256: 93f03da17b687d7819ee5023bd0df4c5b2d38d50e676c3a7000d19205540f856
    role: context
  - path: research/autophagy-glycogen-capture-sources-2026-12-27.json
    sha256: dc0d23a1fca9513b1fa161b48c6510e8cc75165cf4896148d1f762a760a756fe
    role: context
  - path: research/autophagy-gsy2-control-research-2026-12-27.md
    sha256: a4e5dcdd5afbb69dbeb4437bac1f6e77d08d06e44e2bd8a8835659aa940761f9
    role: context
  - path: research/autophagy-gsy2-control-sources-2026-12-27.json
    sha256: eba56c6c294bac7ae1b419bf1670bb7f3d62c28373357ff89acbfa05bdc64dec
    role: context
  - path: research/autophagy-gsy2-research-2026-12-27.md
    sha256: 03c37d747d377d04202a2369b70cb3ea81a0830984d523fffd2e46f2f78932a4
    role: context
  - path: research/autophagy-gsy2-sources-2026-12-27.json
    sha256: e6d47d1a8d3bc59938146a02be80d42313cc87e878fdd694431135206d68b1cc
    role: context
  - path: research/autophagy-vacuolar-delivery-research-2026-12-27.md
    sha256: 6d3124ded08e90b85d5a787b2e2854b03c38faedb0df53a3c90a45c7f32d35b0
    role: context
  - path: research/autophagy-vacuolar-delivery-sources-2026-12-27.json
    sha256: ba3befa1109373d58b767da6d76f0509ee9342bcd246dbc6effc4b1d26958815
    role: context
  - path: research/eukaryotic_flagellar_axoneme_internalization-routes-sources-2026-12-27.json
    sha256: 078c4f9f548a9e16e38eee7eceb8073b970f53f185ed6d0696262759943108be
    role: context
  - path: reviews/structured/20261226T145537Z-vacuole-counts-and-glycogen-loss/review.yaml
    sha256: ba1baa75e92e26ae2bee6e52a8b3a892f8131dde24e2a385b29cd3a84e151a09
    role: context
  - path: reviews/structured/20261226T195816Z-yeast-glycogen-comparisons/review.md
    sha256: f5d11bc18d46cba25d903a79bba3e5b559ef051cda4034c791ffd575bd416449
    role: context
  - path: reviews/structured/20261226T195816Z-yeast-glycogen-comparisons/review.yaml
    sha256: 2e9660fe72059487cb3c8d83c1bb74e3204ba420182cd69392dfdb736450e3b6
    role: context
  - path: reviews/structured/20261227T020300Z-gsy2-protein-turnover/review.yaml
    sha256: f5f5fb2dfcf2714193fad4400d8fd4bd8b97ea6b749fff819293a51582541d5c
    role: context
  - path: reviews/structured/20261227T070750Z-yeast-glycogen-capture/review.md
    sha256: c93951e63d5abb2619309f6448077cf2e6af6d86b9155f0ca0f9dab7c613e7f6
    role: context
  - path: reviews/structured/20261227T070750Z-yeast-glycogen-capture/review.yaml
    sha256: 19211df0a6075205274c962182c25bdb516adda9269e219a01001ba72bc6f6f9
    role: context
  - path: reviews/structured/20261227T130714Z-sga1-location-and-hydrolysis/review.md
    sha256: 9f79d83bd531be5f1e4502b73f00e4a9ce05be47501e62a8534f31bc6f9ace3f
    role: context
  - path: reviews/structured/20261227T130714Z-sga1-location-and-hydrolysis/review.yaml
    sha256: b3edcd50a6396a5aa54b6ea026f3b62fb6712c608498e9594a13276b798246a0
    role: context
  - path: reviews/structured/20261227T132017Z-yeast-vacuolar-delivery/review.md
    sha256: 9758c0e17ff7a6729f839a7cf16e36445792eb582e44c9ae8fc6f17100eb58be
    role: context
  - path: reviews/structured/20261227T132017Z-yeast-vacuolar-delivery/review.yaml
    sha256: 4134c4a22a2792048bcaf32f4adc82271ec5d2b369f0cd9d19cec09e608260bd
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_autophagic_glycogen_degradation_trait.py
    sha256: 4fc118ae460a6ad8b3e0c7bd98d3a9ed5c7a0f9cc7c96dd72e34046c4ebbe2aa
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
  - path: tests/test_add_autophagic_glycogen_degradation_trait.py
    sha256: d0ee54e4e650fcb895665ed70a785535bb0599c4135daa903b6a291b94c7af1f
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
  target_id: traitmech:000638
  path: data/traits/physiology/autophagy.yaml
  label: autophagy
  ownership_note: Test the effect of glycogen synthesis and general autophagy factors
    on turnover of tagged Gsy2 in yeast. Check whether protein cleavage identifies
    the site of carbohydrate hydrolysis.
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
  summary: The UniProt audit reported no findings for 642 uses.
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
  summary: The exported discussion data is unchanged.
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
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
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
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000638
  command: just validate data/traits/physiology/autophagy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000638
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 406 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000638
  command: uv run --offline pytest -q --tb=short tests/test_add_autophagy_trait.py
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
  - traitmech:000638
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000638
  command: just validate-strict data/traits/physiology/autophagy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 981 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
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
  - traitmech:000638
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 31 edge excerpts match. The thirty bar readings from Figure 1D include
    ten at 24 hours. Reading those ten in the page image with three thresholds gave
    an absolute difference below 0.0015 from the PDF estimates.
  target_ids:
  - traitmech:000638
  command: Match the source passages and check bar heights against a separately rendered
    page
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Thirteen nodes form one connected component. All nineteen edges and their
    excerpts appear in the HTML. The embedded Atg15 graph is unchanged. The interactive
    client was outside this check.
  target_ids:
  - traitmech:000638
  command: Inspect both embedded graphs and all evidence entries for the changed graph
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 981 examples resolve. The 88 label differences on other records remain
    unchanged. Saccharomyces cerevisiae is the immediate parent of the S288C strain
    in the pinned taxonomy.
  target_ids:
  - traitmech:000638
  command: Resolve all examples against the local NCBI taxonomy and verify the parent
    of the reference strain
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000638
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 168 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the counts for autophagy changed. The priority action is unchanged.
    Both versions propose the same 20 pH and salinity combinations and fail the same
    two assertions.
  target_ids:
  - traitmech:000638
  command: Compare the two priority tables and run the two failed assertions on both
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/autophagy.yaml
  locator: Definition, species example and graph autophagy_glycogen_associated_gsy2
  accessed_at: '2026-12-27T23:02:34Z'
  support: supports
  summary: Autophagy encompasses degradation of intracellular material after delivery.
    The second graph follows delivery of glycogen and turnover of an associated protein.
  snapshot_sha256: a626ada56e6241c3227895e670b250174c9bd40d32a2a16d906b1de8b06a82ff
- evidence_id: synthesis
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2024.109810
  locator: Introduction and Results for Figure 1
  accessed_at: '2026-12-27T23:02:34Z'
  support: supports
  summary: Gsy2 participates in cytosolic glycogen synthesis. The authors describe
    glycogen accumulation in wild type and its absence in the double glycogenin deletion.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: separation
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2024.109810
  locator: Figure 1C and E on printed page 2
  accessed_at: '2026-12-27T23:02:34Z'
  support: supports
  summary: Gsy2 partitions with the pellet in wild type and is predominantly soluble
    in the comparison lacking glycogenins. The stain control in panel E compares two
    backgrounds that both lack Atg15.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: contrasts
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2024.109810
  locator: Figure 1D, five groups of six bars on printed page 2
  accessed_at: '2026-12-27T23:02:34Z'
  support: supports
  summary: At 24 hours the Gsy2 signal rises from roughly 0.03 in wild type to 0.18
    without the glycogenins. Pgk1 and Trp4 show smaller differences at that time.
    The reading for Pgk1 at eight hours cautions against a claim of identical means.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: interpretation
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2024.109810
  locator: Results for Figure 1D and discussion of reporter reliability
  accessed_at: '2026-12-27T23:02:34Z'
  support: supports
  summary: The authors infer that glycogen suppresses processing of the associated
    enzymes. Some Gsy2 molecules can be free of glycogen. GFP cleavage reports the
    fate of the fusion protein.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: two-factors
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2024.109810
  locator: Figure 2D and E on printed page 4
  accessed_at: '2026-12-27T23:02:34Z'
  support: supports
  summary: After 48 hours without nitrogen the mean in cells lacking Atg2 is close
    to zero and the mean in cells lacking Atg17 is about one fifth of the corresponding
    wild-type signal for both Gsy2 and Pgk1. Each panel sets its own wild-type mean
    to one.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: atg45
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2024.109810
  locator: Figure 4C on printed page 7
  accessed_at: '2026-12-27T23:02:34Z'
  support: supports
  summary: All five groups overexpress Atg45. At 24 hours the released GFP band is
    much weaker in the Atg2 and Atg17 comparisons than in the reference. The panel
    provides no numerical estimate of the difference.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: captions
  kind: primary_source
  reference: https://doi.org/10.1016/j.isci.2024.109810
  locator: Figure 1A and D and Figure 2C captions and Results
  accessed_at: '2026-12-27T23:02:34Z'
  support: supports
  summary: The first two captions name Glc2. Panel labels and Results name Glc3. The
    caption gives 52 cells for the last time point in panel 2C, while the plot gives
    55. Neither issue affects the Gsy2 comparison in panel 1D.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: calibration
  kind: record_content
  reference: research/autophagy-gsy2-control-sources-2026-12-27.json
  locator: Figure 1D bar heights, axis marks and estimated fractions
  accessed_at: '2026-12-27T23:02:34Z'
  support: supports
  summary: The vector paths give thirty plotted means. At 24 hours, reading the top
    edges in the saved page image agrees to within 0.0015 for all ten means. Both
    readings use the same figure.
  snapshot_sha256: eba56c6c294bac7ae1b419bf1670bb7f3d62c28373357ff89acbfa05bdc64dec
- evidence_id: atg8
  kind: database
  reference: UniProtKB:P38182
  locator: Reviewed entry 213 and sequence 1, organism and cross-references
  accessed_at: '2026-12-27T23:02:34Z'
  support: supports
  summary: Atg8 belongs to the S288c reference proteome and has an InterPro link for
    IPR004241. The reference sequence cannot identify the exact tagged stock used
    in each assay.
  snapshot_sha256: 28b258b5e4564bd1e58b6ab3fa3b967cc33ea10a8c80722bcf1718033228b4ae
- evidence_id: taxonomy
  kind: database
  reference: NCBITaxon:559292
  locator: July 2026 taxonomy, direct parent
  accessed_at: '2026-12-27T23:02:34Z'
  support: supports
  summary: The S288C taxon has the species Saccharomyces cerevisiae, taxon 4932, as
    its direct parent. The species example and protein use different levels of the
    taxonomy.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: processes
  kind: database
  reference: GO
  locator: GO:0005978 and GO:0007039 in the July 2026 release
  accessed_at: '2026-12-27T23:02:34Z'
  support: supports
  summary: The first term concerns synthesis of the polymer. The second concerns vacuolar
    catabolism of protein.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: relations
  kind: database
  reference: RO
  locator: RO:0002305, RO:0002234 and RO:0004032 in the December 2025 release
  accessed_at: '2026-12-27T23:02:34Z'
  support: supports
  summary: The process-to-process relation specifies a negative effect upstream. The
    protein relations allow participation within or upstream of the process. Neither
    interpretation requires direct binding.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: child
  kind: record_content
  reference: data/traits/physiology/autophagic_glycogen_degradation.yaml
  locator: Definition and discussion of the fate of glycogen
  accessed_at: '2026-12-27T23:02:34Z'
  support: context_only
  summary: The narrower phenotype requires carbohydrate breakdown after delivery.
    The protein reporter can be processed in cells lacking that carbohydrate.
  snapshot_sha256: 6ca350437207980b0de300ba74342262e831066eb8c37481a2c97c34547a8974
assessments:
- assessment_id: identity
  area: identity
  topic: Which cargo is degraded?
  outcome: supported
  summary: Vacuolar processing of a tagged intracellular protein fits the parent definition.
    It still takes place in the glycogen-deficient cells. It cannot by itself satisfy
    the narrower definition of polymer degradation.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - record
  - child
  - interpretation
  - contrasts
- assessment_id: branch
  area: graph
  topic: Gsy2, synthesis and turnover
  outcome: supported
  summary: Edges 15 and 16 connect Gsy2 to synthesis and glycogen to the output. Edge
    17 captures the negative effect of synthesis on Gsy2 processing during the first
    day of starvation. The input edge from turnover back to Gsy2 identifies the substrate.
    This closed path does not imply regulatory feedback.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - synthesis
  - separation
  - interpretation
  - contrasts
  - relations
- assessment_id: genetics
  area: evidence
  topic: What the comparison can distinguish
  outcome: supported
  summary: Removing the two glycogenins changes the polymer and can change other aspects
    of the cell. The results support the direction of the effect. Association with
    glycogen is consistent with protection from capture, but the study does not locate
    a single affected step.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - synthesis
  - separation
  - contrasts
  - interpretation
- assessment_id: scale
  area: evidence
  topic: How to read the signals
  outcome: supported
  summary: Figure 1D reports fractions of combined signal. Figure 2D and E normalize
    each series to its own wild type. The bar readings therefore cannot be pooled
    across figures. The agreement between two extraction methods checks the readings
    and adds no biological replication.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - calibration
  - contrasts
  - two-factors
  - captions
- assessment_id: machinery
  area: graph
  topic: Atg2 and Atg17
  outcome: supported
  summary: The separate comparisons in edges 18 and 19 support positive contributions
    by Atg2 and Atg17 to processing after prolonged starvation. Both affect Pgk1 as
    well. The overexpression panel repeats the direction of the effect without establishing
    an order of action.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - two-factors
  - atg45
  - relations
- assessment_id: terms
  area: grounding
  topic: Process and protein identity
  outcome: supported
  summary: Glycogen synthesis and vacuolar protein catabolism have separate GO terms.
    The reviewed names Atg2 and Atg17 preserve the specificity of the deletion comparisons.
    Broad pathway or complex identifiers could not identify these individual proteins.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - processes
  - relations
  - two-factors
- assessment_id: example
  area: grounding
  topic: Reference protein and culture provenance
  outcome: supported
  summary: The exact taxon counter stays at zero because 559292 is a strain below
    4932. The strain-level Atg8 reference and the species-level laboratory example
    each retain their own source. Neither supplies a sequence assignment for Atg2
    or Atg17.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - atg8
  - taxonomy
  - record
- assessment_id: scope
  area: completeness
  topic: Limits of the graph
  outcome: supported
  summary: The graph distinguishes the first-day effect of glycogen production, longer
    starvation, and the sporulation observations. Identifying the site and timing
    of glycogen hydrolysis requires separate evidence about the polymer.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - record
  - child
  - interpretation
  - two-factors
- assessment_id: trace
  area: provenance
  topic: Article identity and coverage
  outcome: supported
  summary: All 31 excerpts on the 19 edges of the reviewed graph and the Atg8 evidence
    matched the archived article. The PDF and XML provide two views of one study.
    The seven new excerpts have edge-specific locations and digests.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - atg8
  - calibration
  - captions
  - record
findings: []
actions: []
links:
- research/autophagy-gsy2-control-sources-2026-12-27.json
- research/autophagy-gsy2-control-research-2026-12-27.md
- history/records/autophagy/2026-12-27T225625Z-codex-a85e97.yaml
- research/autophagy-glycogen-capture-sources-2026-12-27.json
- research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
- data/traits/physiology/autophagic_glycogen_degradation.yaml
- reviews/structured/20261227T132017Z-yeast-vacuolar-delivery/review.yaml
- research/autophagy-gsy2-sources-2026-12-27.json
- research/autophagic_glycogen_degradation-sga1-research-2026-12-27.md
- research/autophagy-glycogen-capture-research-2026-12-27.md
limitations:
- Figure 1D gives group means and standard deviations for three observations per group.
  Values derived from bar heights are approximate. The original numerical observations
  were unavailable.
- The caption and plot disagree on a protein label in Figure 1 and a sample size in
  Figure 2C. The study does not isolate a specific step by which glycogen alters Gsy2
  turnover.
- Processing of a protein reporter leaves the site of glycogen hydrolysis open. The
  cited supplementary figures were outside this check.
- The review focuses on the Gsy2 graph. The Atg15 graph was checked for preservation.
  The interactive client was not run.
- The local product validator skipped 122 entries without adapters. All 981 taxonomy
  examples resolved, with 88 unchanged label differences on other records. Two optional
  priority tests failed on the same 20 recommendations in the baseline and the current
  corpus.
- The archived article and protein record were reused locally. Only the GO file among
  the four items in the new inventory matched a catalog object by digest. No registration
  or download occurred.
tags:
- microbiology
- yeast
- autophagy
- glycogen
```
