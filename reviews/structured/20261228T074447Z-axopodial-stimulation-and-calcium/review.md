# Triggers and calcium dependence of rapid axopodial contraction

- Review: 20261228T074447Z-axopodial-stimulation-and-calcium
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T07:32:59Z
- Finished UTC: 2026-12-28T07:44:47Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Mechanical disturbance and electrical stimulation can elicit withdrawal in Raphidocystis contractilis. Khan et al. report a requirement for extracellular calcium. The effect of stimulation remains distinct from the preservation of projections and release of kinetocyst contents.

## Scope And Provenance

Evaluate all three physical edges, the canonical species link, the calcium interval and the distinction between shortening and release during feeding.

Selection: The previous graph covered one trigger. The original study cited by the record also tested electrical stimulation and reported a calcium requirement.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dd3739e4d28802d7905d663be73ec25537babc4f.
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
| audit uniprot | passed | True | traitmech:000682 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000682 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000682 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000682 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000682 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000682 | The discussion export remains unchanged. One question remains resolved and three remain open. |
| validate history | passed | True | traitmech:000682 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000682 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000682 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000682 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000682 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000682 | All 438 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000682 | All 2,063 history links passed. |
| strict recheck | passed | True | traitmech:000682 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000682 | All 998 examples passed structural checks. The separate taxonomy check resolved their identifiers. |
| candidate | passed | True | traitmech:000682 | The guarded writer accepted the record. The physical mechanism checks rejected a missing reference, an invalid driver, a disconnected node, a protein node, a broken causal path and a missing evidence note. |
| source check | passed | True | traitmech:000682 | All 16 occurrences matched seven texts. The three Khan excerpts match both readings. The threshold interval was checked by unit conversion and six pages of the Ikeda article were inspected. |
| rendered | passed | True | traitmech:000682 | Only rapid axopodial contraction changed in the export. The page includes the two new nodes and edges, their citations and the new provenance event. |
| taxonomy | passed | True | traitmech:000682 | All 998 identifiers resolved. Both examples on this record have matching labels. The same 88 label differences on other records were present before this edit. |
| qc | passed | True | traitmech:000682 | Offline QC passed with two ENIGMA license warnings. |
| committed inputs | passed | True | traitmech:000682 | All 146 inputs matched the local source commit. |
| Two previously failing priority assertions | failed | False | traitmech:000682 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | traitmech:000682 | Only the target row changed. Its counts increased from two nodes and one edge to four nodes and three edges. The score stayed at 15. The 20 recommendations remained unchanged. |

## Scientific And Domain Assessments

### What counts as rapid axopodial contraction?

identity: supported. Targets: traitmech:000682.

Rapid shortening of the projections in a living cell satisfies the phenotype. Fixed length, stalk folding and ejection of organelle contents are distinct observations. The cellular contraction parent remains appropriate.

### What does the physical driver explain?

graph: supported. Targets: traitmech:000682.

The first edge links fluid_motion_against_raphidocystis to rapid_axopodial_contraction_trait. Figure 1 shows coordinated withdrawal. The first species example cites that study. The chamber comparison limits extrapolation to other flows.

### Can an electrical stimulus elicit contraction?

graph: supported. Targets: traitmech:000682.

Khan et al. directly report induction. The second edge states that result without assuming a common sensor or identifying a force. The abstract leaves the electrical waveform unspecified.

### What is the direction of the calcium effect?

graph: supported. Targets: traitmech:000682.

The third edge represents the limitation imposed by an extracellular concentration below the response threshold. The authors report a requirement, leaving sufficiency and membrane transport unresolved. The two boundaries of the interval convert to 0.1 and 1 micromolar.

### Does the preservation study independently test that requirement?

evidence: supported. Targets: traitmech:000682.

Figure 4 shows different outcomes with the same buffer. The authors discuss a calcium-binding reagent in the buffer. The preservation comparison cannot establish a live-cell threshold.

### Which entities are the new nodes?

identity: supported. Targets: traitmech:000682.

The electrical stimulus lies upstream of the response in GO:0051602. CHEBI:29108 denotes the ion itself. Its concentration relative to threshold is a state. GO:0070588 would imply membrane transport. Both nodes retain reviewed labels.

### Does the evidence identify a protein or explain kinetocyst release?

scope: supported. Targets: traitmech:000682.

The proposed severing model and candidate sequences do not identify a causal protein. The feeding study examines a different endpoint. No mechanism is transferred to kinetocyst discharge, to Actinophrys sol or to a particular feeding response.

### What was checked in the archived material?

provenance: supported. Targets: traitmech:000682.

All 16 excerpt occurrences match seven archived texts. Two XML parsers returned the same three sentences for the new edges. The pages of the Ikeda study were checked against six fresh renderings. The Khan abstract has a single underlying source.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/rapid_axopodial_contraction.yaml; rapid_axopodial_contraction_fluid_stimulus, nodes and all three edges | supports | An external electrical stimulus and a state of insufficient extracellular calcium now have separate edges. The original fluid disturbance remains the physical driver. |
| previous | reviews/structured/20261226T212126Z-raphidocystis-flow-response/review.yaml; Earlier assessment of fluid motion in Raphidocystis | supports | The previous graph covered the fluid disturbance. It left the calcium condition in a discussion. |
| analysis | research/rapid_axopodial_contraction-calcium-research-2026-12-28.md; Living cells and preservation comparison | supports | The comparison distinguishes a permissive concentration from a stimulus and from the use of a calcium-binding reagent during fixation. |
| manifest | research/rapid_axopodial_contraction-calcium-sources-2026-12-28.json; Six archived sources and three edge evidence items | supports | The three statements come from the opening sentences of a single PubMed abstract. Two also occur elsewhere in the record. |
| display | pages/traits/physiology/rapid_axopodial_contraction.html; Graph and evidence table | supports | The rendered record retains all four nodes, three directed relations, evidence, scope and provenance. |
| stimulus | DOI:10.2108/zsj.20.1367; PMID 14624035, title and first abstract sentence | supports | The authors report induced shortening after either mechanical or electrical stimulation in the species they call Raphidiophrys contractilis. |
| calcium | DOI:10.2108/zsj.20.1367; PMID 14624035, second and third abstract sentences | supports | The response requires extracellular calcium. The abstract reports a threshold between 0.1 and 1 micromolar without giving a separate value for each type of stimulation. |
| flow | DOI:10.4467/16890027ap.20.001.12157; Ikeda et al., pp. 3–5 and 8, Figures 1 and 3 | supports | The video comparison shows coordinated shortening following disturbance. Gentle flow failed to elicit that response in the chamber. The authors attribute the stimulus to shear. |
| fixed | DOI:10.4467/16890027ap.20.001.12157; Ikeda et al., pp. 3, 5, 6 and 10, Figure 4 | supports | Panels B and D both used PHEM. Only D shows preserved length. The two panels differ in fixative. The comparison does not isolate calcium chelation. |
| model | DOI:10.4467/16890027ap.20.001.12157; Ikeda et al., pp. 8 and 10, Figures 6 and 8 | supports | The arrowheads in the fluorescence view and the arrows marking kinetocysts locate different features. The diagram proposes severing at multiple sites. |
| transcripts | DOI:10.1111/jeu.12955; PMID 36409155, abstract on microtubule dynamics | supports | The transcriptome identifies candidates. It does not demonstrate a protein acting between a stimulus and contraction. |
| ejection | https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf; Wan and Suzaki, O-BPA06, printed pages 11–12 | supports | The authors describe spreading contents and an expanding ring during feeding. The abstract leaves the trigger for ejection open. |
| names | research/rapid_axopodial_contraction-calcium-sources-2026-12-28.json; Source tax2792838 and prior manifest | supports | The active species entry lists Raphidiophrys contractilis as a synonym of Raphidocystis contractilis. Neither taxonomic identity nor a shared species name establishes a common stock. |

## Limits And Additional Notes

- Khan et al. were accessible as a PubMed abstract. No individual threshold per stimulus, shared stock or force generator is inferred.
- The 2020 fixation study does not isolate chelation. Its optical sections give no timing for kinetocyst release.
- The transcriptome abstract and a protein citation title support separate leads only.
- The review covers the physical graph and its evidentiary boundaries. The studies do not resolve the source of inward force or the order of microtubule changes.
- The product check skipped 122 entries without adapters. Two optional priority assertions fail on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T074447Z-axopodial-stimulation-and-calcium
kind: record
repository: CultureBotAI/TraitMech
title: Triggers and calcium dependence of rapid axopodial contraction
started_at: '2026-12-28T07:32:59Z'
finished_at: '2026-12-28T07:44:47Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator evaluated all three edges against primary observations,
    checked the PubMed text and original figure panels, and compared the revised record
    with its prior version.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Mechanical disturbance and electrical stimulation can elicit withdrawal in
  Raphidocystis contractilis. Khan et al. report a requirement for extracellular calcium.
  The effect of stimulation remains distinct from the preservation of projections
  and release of kinetocyst contents.
scope:
  description: Evaluate all three physical edges, the canonical species link, the
    calcium interval and the distinction between shortening and release during feeding.
  selection: The previous graph covered one trigger. The original study cited by the
    record also tested electrical stimulation and reported a calcium requirement.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000682
  exclusions:
  - target: A molecular force generator and the cause of kinetocyst discharge
    reason: The paper presents a severing model and the meeting abstract describes
      ejection. Neither identifies the missing causal step.
source:
  git_revision: dd3739e4d28802d7905d663be73ec25537babc4f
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
    sha256: 4b8e7143d8825b32768cd6477b3fc93ee8023385802408a449e02f7917428a5a
    role: context
  - path: app/dashboard/priority.json
    sha256: 0c450feb7d6707f866ba0ea8f3021d76a014924df73a7b1d6b07775a889da3f9
    role: context
  - path: app/discussions/data.js
    sha256: a2571c44b503610f35aaa7fd70fd11b04298e9250ce2701242b26c6aa73a10cf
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
    sha256: ef4b27815fb6842f530712e4732eba6db24dda7c96751c02cdd5574617624e6d
    role: context
  - path: dashboard/index.html
    sha256: f04a8949df2b3ce707605fb7a0770fbf68ea50968a42083e7a0840bc104bb22f
    role: context
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: 226ca7e5d99aa031a9366309917e0c11b9d900731259e00a992c916e73152edf
    role: context
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: 7f63aefce5c5392c4282ad06e76a395084a3423dbf1581c7d110d110c1306ef8
    role: context
  - path: data/traits/physiology/kinetocyst_discharge.yaml
    sha256: cb19d6a13271472dd007a36e1389b16665377317a59fc8cf2165ae5007c1b631
    role: context
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 14d3c98515af0e9a2d30468db06ca669269b6d21aa2fe8f1ca4d8f1faeb6f57e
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
  - path: history/records/rapid_axopodial_contraction/2026-12-28T073632Z-codex-68201f.yaml
    sha256: 57e74ac6d1f648b81bb27ee3cf86b8cff784f4903a205a214b855ddf8ec3c217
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
    sha256: 3a3eafdf81bf64cc1cc4e812251396f290c887d4756585af99641128e19cd357
    role: context
  - path: pages/category/ecology.html
    sha256: 365ade638c62ade0d54e48a110cae167bbdf76dd2a7988b8b1a982c005bebc27
    role: context
  - path: pages/category/environment.html
    sha256: fdb938f0c1fc4c796bf69f27a24cc24ef1f2f31483e225beac0e0c79b79a9ee6
    role: context
  - path: pages/category/genomics.html
    sha256: bfccbdd99bf592cc049388e0809993bc1d7b62120f1b0f8846d7140683ded933
    role: context
  - path: pages/category/metabolism.html
    sha256: c8ce37f9be32f0f62190bb986a3d07a313427497b6087c4f27efdf01d126dc04
    role: context
  - path: pages/category/morphology.html
    sha256: e5adb2be3fcb996e2f7ef06f1ce494981ef05bfefad506688104f49c63bb152c
    role: context
  - path: pages/category/observation.html
    sha256: cd6cd4e168097a6914f5cbc5e6c30642d22ef0379278392b5597506be3c9b12c
    role: context
  - path: pages/category/other.html
    sha256: 6d44dcd5aa6479d15876247875e832b2362f045e37f0a20de7e143741956ce7b
    role: context
  - path: pages/category/physiology.html
    sha256: cd8abe4c9303dd88d4c0b556a68d1d1b771325b59867d975b726feb99faf1c3b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 05dd36f6d9b8bf97f4f705dd14962fcda3ff2ac4574d690dc2f36fb57a85e3aa
    role: context
  - path: pages/category/upper.html
    sha256: 4767cbacf907073d29ca7f4cc643d5ec208bd0cbf3320fee1d9cc3c0e389a6c6
    role: context
  - path: pages/data/traits.json
    sha256: 532049c14a1f5f07c98ae42d98c8d5afb60272a9a8e176b1609d5d3e51e26538
    role: context
  - path: pages/graph.html
    sha256: dcc3b9f64280ad2c45a53e4b28142d6f1a0bfcb16d4536df1f307b05bccfc9ff
    role: context
  - path: pages/index.html
    sha256: 3bb35a04864496c5ca1df298c3facf4df8ba2fb3d1b1317fb49cb1a41b82b01d
    role: context
  - path: pages/map.html
    sha256: 59298bab460c67c87d461cefd6ad40ab0ab3c26345f52b5048f077ae9c34e006
    role: context
  - path: pages/sequence-map.html
    sha256: ee40573e95a36da9e5a0cad70159c5f6ea97b3d67b40435ab76b4769b4b61a7f
    role: context
  - path: pages/traits/physiology/rapid_axopodial_contraction.html
    sha256: 41896f5063c597427bb551fb745c6a5e02e88b4ca72dad0293ced3c1fd08acfb
    role: context
  - path: pages/umap.html
    sha256: 5f0830b570d5dea803efb8875166da8921139057c97d589cc6de8fcd24d5da63
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 171e6c696c34d3d2ee4c573f05545659449587d11beb37f771a70db6cc4a5c43
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 34784a043ba95d66fb3e7d192230274ec7667eaf358e99db38cf3fc6d214ba8e
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: be3000f51085f349d30a003fc37d5a83415eb4b9840e1e3407070dc9d5c4e36b
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 41fec4efcce1fade363eaccdd6ee64ffdacb627eabbd51355ae206df30d2e34d
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 06b01efdfdf4cca17b5e2ee832da1ad5d68495caa9cdaaed9c2f4d76a9ce081b
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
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
  - path: research/kinetocyst_discharge-localization-research-2026-12-27.md
    sha256: 54b83fb67a8503707c957163467d52364a1b5ac9029e729fd30260a1a151157a
    role: context
  - path: research/kinetocyst_discharge-localization-sources-2026-12-27.json
    sha256: f6b325da226c2ea398b09397a5cdc790dd2b959be58f379dc7dc66a79486f32d
    role: context
  - path: research/rapid_axopodial_contraction-calcium-research-2026-12-28.md
    sha256: 32f88abb163b08b4b0dd5f3480dc3ee178a537f7213f1afe7d3d4607f0048d1e
    role: context
  - path: research/rapid_axopodial_contraction-calcium-sources-2026-12-28.json
    sha256: 80ff672c24019c02373cdc391ddd81383434e3275d3b0c4b5e0288e4770ec498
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
  - path: reviews/structured/20261226T212126Z-raphidocystis-flow-response/review.md
    sha256: 49944c1a952e43138fc78eb872b9ffe934ea2e39d3bacfb1b13cd7f36fddbcef
    role: context
  - path: reviews/structured/20261226T212126Z-raphidocystis-flow-response/review.yaml
    sha256: ea8806ae29cd4be2d61ad121f800f1adc34cba712b113de3a776894969eb7d56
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
  target_id: traitmech:000682
  path: data/traits/physiology/rapid_axopodial_contraction.yaml
  label: rapid axopodial contraction
  ownership_note: Distinguish physical stimulation from extracellular calcium dependence
    of rapid withdrawal in Raphidocystis contractilis. Check the limits of the evidence
    for kinetocyst release in the same species.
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
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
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
  summary: The UniProt audit reported no findings for 657 uses.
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
  summary: The discussion export remains unchanged. One question remains resolved
    and three remain open.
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
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - traitmech:000682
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
  - traitmech:000682
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000682
  command: just validate data/traits/physiology/rapid_axopodial_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000682
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 438 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000682
  command: uv run --offline pytest -q --tb=short tests/test_add_axopodial_contraction_trait.py
    tests/test_curation_event.py tests/test_new_history_record.py tests/test_validate_history_links.py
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
  summary: All 2,063 history links passed.
  target_ids:
  - traitmech:000682
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000682
  command: just validate-strict data/traits/physiology/rapid_axopodial_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 998 examples passed structural checks. The separate taxonomy check
    resolved their identifiers.
  target_ids:
  - traitmech:000682
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The guarded writer accepted the record. The physical mechanism checks rejected
    a missing reference, an invalid driver, a disconnected node, a protein node, a
    broken causal path and a missing evidence note.
  target_ids:
  - traitmech:000682
  command: Test the candidate and six invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 16 occurrences matched seven texts. The three Khan excerpts match both
    readings. The threshold interval was checked by unit conversion and six pages
    of the Ikeda article were inspected.
  target_ids:
  - traitmech:000682
  command: Check each excerpt against its source and compare two XML parsers on the
    three passages from Khan et al.
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only rapid axopodial contraction changed in the export. The page includes
    the two new nodes and edges, their citations and the new provenance event.
  target_ids:
  - traitmech:000682
  command: Compare the exported records and page with the source version
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 998 identifiers resolved. Both examples on this record have matching
    labels. The same 88 label differences on other records were present before this
    edit.
  target_ids:
  - traitmech:000682
  command: Check canonical examples against the local taxonomy release
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Offline QC passed with two ENIGMA license warnings.
  target_ids:
  - traitmech:000682
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 146 inputs matched the local source commit.
  target_ids:
  - traitmech:000682
  command: Compare review inputs with Git objects
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-assertions
  name: Two previously failing priority assertions
  status: failed
  required: false
  summary: Both tests expect zero recommendations to combine records. They fail on
    the source parent and on this revision, with the same 20 recommendations concerning
    salt and pH.
  target_ids:
  - traitmech:000682
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the target row changed. Its counts increased from two nodes and one
    edge to four nodes and three edges. The score stayed at 15. The 20 recommendations
    remained unchanged.
  target_ids:
  - traitmech:000682
  command: Compare both priority tables and rendered dashboards with their source
    records
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/rapid_axopodial_contraction.yaml
  locator: rapid_axopodial_contraction_fluid_stimulus, nodes and all three edges
  accessed_at: '2026-12-28T07:44:47Z'
  support: supports
  summary: An external electrical stimulus and a state of insufficient extracellular
    calcium now have separate edges. The original fluid disturbance remains the physical
    driver.
  snapshot_sha256: 14d3c98515af0e9a2d30468db06ca669269b6d21aa2fe8f1ca4d8f1faeb6f57e
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261226T212126Z-raphidocystis-flow-response/review.yaml
  locator: Earlier assessment of fluid motion in Raphidocystis
  accessed_at: '2026-12-28T07:44:47Z'
  support: supports
  summary: The previous graph covered the fluid disturbance. It left the calcium condition
    in a discussion.
  snapshot_sha256: ea8806ae29cd4be2d61ad121f800f1adc34cba712b113de3a776894969eb7d56
- evidence_id: analysis
  kind: record_content
  reference: research/rapid_axopodial_contraction-calcium-research-2026-12-28.md
  locator: Living cells and preservation comparison
  accessed_at: '2026-12-28T07:44:47Z'
  support: supports
  summary: The comparison distinguishes a permissive concentration from a stimulus
    and from the use of a calcium-binding reagent during fixation.
  snapshot_sha256: 32f88abb163b08b4b0dd5f3480dc3ee178a537f7213f1afe7d3d4607f0048d1e
- evidence_id: manifest
  kind: record_content
  reference: research/rapid_axopodial_contraction-calcium-sources-2026-12-28.json
  locator: Six archived sources and three edge evidence items
  accessed_at: '2026-12-28T07:44:47Z'
  support: supports
  summary: The three statements come from the opening sentences of a single PubMed
    abstract. Two also occur elsewhere in the record.
  snapshot_sha256: 80ff672c24019c02373cdc391ddd81383434e3275d3b0c4b5e0288e4770ec498
- evidence_id: display
  kind: record_content
  reference: pages/traits/physiology/rapid_axopodial_contraction.html
  locator: Graph and evidence table
  accessed_at: '2026-12-28T07:44:47Z'
  support: supports
  summary: The rendered record retains all four nodes, three directed relations, evidence,
    scope and provenance.
  snapshot_sha256: 41896f5063c597427bb551fb745c6a5e02e88b4ca72dad0293ced3c1fd08acfb
- evidence_id: stimulus
  kind: primary_source
  reference: DOI:10.2108/zsj.20.1367
  locator: PMID 14624035, title and first abstract sentence
  accessed_at: '2026-12-28T07:44:47Z'
  support: supports
  summary: The authors report induced shortening after either mechanical or electrical
    stimulation in the species they call Raphidiophrys contractilis.
  snapshot_sha256: f593a184330271a335cdf4c8de934254f80be97dfaa692959a6901024c7509da
- evidence_id: calcium
  kind: primary_source
  reference: DOI:10.2108/zsj.20.1367
  locator: PMID 14624035, second and third abstract sentences
  accessed_at: '2026-12-28T07:44:47Z'
  support: supports
  summary: The response requires extracellular calcium. The abstract reports a threshold
    between 0.1 and 1 micromolar without giving a separate value for each type of
    stimulation.
  snapshot_sha256: f593a184330271a335cdf4c8de934254f80be97dfaa692959a6901024c7509da
- evidence_id: flow
  kind: primary_source
  reference: DOI:10.4467/16890027ap.20.001.12157
  locator: Ikeda et al., pp. 3–5 and 8, Figures 1 and 3
  accessed_at: '2026-12-28T07:44:47Z'
  support: supports
  summary: The video comparison shows coordinated shortening following disturbance.
    Gentle flow failed to elicit that response in the chamber. The authors attribute
    the stimulus to shear.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: fixed
  kind: primary_source
  reference: DOI:10.4467/16890027ap.20.001.12157
  locator: Ikeda et al., pp. 3, 5, 6 and 10, Figure 4
  accessed_at: '2026-12-28T07:44:47Z'
  support: supports
  summary: Panels B and D both used PHEM. Only D shows preserved length. The two panels
    differ in fixative. The comparison does not isolate calcium chelation.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: model
  kind: primary_source
  reference: DOI:10.4467/16890027ap.20.001.12157
  locator: Ikeda et al., pp. 8 and 10, Figures 6 and 8
  accessed_at: '2026-12-28T07:44:47Z'
  support: supports
  summary: The arrowheads in the fluorescence view and the arrows marking kinetocysts
    locate different features. The diagram proposes severing at multiple sites.
  snapshot_sha256: cae34e7a6c0f5bcb2e9c9a1d4ac5c526b1e101c1ae25f16c7ae88ceb254c3ce9
- evidence_id: transcripts
  kind: primary_source
  reference: DOI:10.1111/jeu.12955
  locator: PMID 36409155, abstract on microtubule dynamics
  accessed_at: '2026-12-28T07:44:47Z'
  support: supports
  summary: The transcriptome identifies candidates. It does not demonstrate a protein
    acting between a stimulus and contraction.
  snapshot_sha256: 8b020728603b4b920d434b47773a7f61f977f06c8020afe237e895fb085ae62d
- evidence_id: ejection
  kind: primary_source
  reference: https://protistology.jp/journal/congress_ab/53th_kobe/Abstract%20Book%20Kobe2020.pdf
  locator: Wan and Suzaki, O-BPA06, printed pages 11–12
  accessed_at: '2026-12-28T07:44:47Z'
  support: supports
  summary: The authors describe spreading contents and an expanding ring during feeding.
    The abstract leaves the trigger for ejection open.
  snapshot_sha256: e839a6d6159d92fcf2fff46eaa3dff72546e9ba18d41960f93d1181eadb3e5b8
- evidence_id: names
  kind: record_content
  reference: research/rapid_axopodial_contraction-calcium-sources-2026-12-28.json
  locator: Source tax2792838 and prior manifest
  accessed_at: '2026-12-28T07:44:47Z'
  support: supports
  summary: The active species entry lists Raphidiophrys contractilis as a synonym
    of Raphidocystis contractilis. Neither taxonomic identity nor a shared species
    name establishes a common stock.
  snapshot_sha256: 80ff672c24019c02373cdc391ddd81383434e3275d3b0c4b5e0288e4770ec498
assessments:
- assessment_id: identity
  area: identity
  topic: What counts as rapid axopodial contraction?
  outcome: supported
  summary: Rapid shortening of the projections in a living cell satisfies the phenotype.
    Fixed length, stalk folding and ejection of organelle contents are distinct observations.
    The cellular contraction parent remains appropriate.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - record
  - flow
  - fixed
  - ejection
- assessment_id: driver
  area: graph
  topic: What does the physical driver explain?
  outcome: supported
  summary: The first edge links fluid_motion_against_raphidocystis to rapid_axopodial_contraction_trait.
    Figure 1 shows coordinated withdrawal. The first species example cites that study.
    The chamber comparison limits extrapolation to other flows.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - flow
  - previous
  - record
- assessment_id: electric
  area: graph
  topic: Can an electrical stimulus elicit contraction?
  outcome: supported
  summary: Khan et al. directly report induction. The second edge states that result
    without assuming a common sensor or identifying a force. The abstract leaves the
    electrical waveform unspecified.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - stimulus
  - names
  - record
- assessment_id: limit
  area: graph
  topic: What is the direction of the calcium effect?
  outcome: supported
  summary: The third edge represents the limitation imposed by an extracellular concentration
    below the response threshold. The authors report a requirement, leaving sufficiency
    and membrane transport unresolved. The two boundaries of the interval convert
    to 0.1 and 1 micromolar.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - calcium
  - stimulus
  - analysis
- assessment_id: fixation
  area: evidence
  topic: Does the preservation study independently test that requirement?
  outcome: supported
  summary: Figure 4 shows different outcomes with the same buffer. The authors discuss
    a calcium-binding reagent in the buffer. The preservation comparison cannot establish
    a live-cell threshold.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - fixed
  - calcium
- assessment_id: groundings
  area: identity
  topic: Which entities are the new nodes?
  outcome: supported
  summary: The electrical stimulus lies upstream of the response in GO:0051602. CHEBI:29108
    denotes the ion itself. Its concentration relative to threshold is a state. GO:0070588
    would imply membrane transport. Both nodes retain reviewed labels.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - record
  - analysis
  - manifest
- assessment_id: scope
  area: scope
  topic: Does the evidence identify a protein or explain kinetocyst release?
  outcome: supported
  summary: The proposed severing model and candidate sequences do not identify a causal
    protein. The feeding study examines a different endpoint. No mechanism is transferred
    to kinetocyst discharge, to Actinophrys sol or to a particular feeding response.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - transcripts
  - model
  - ejection
  - names
- assessment_id: verification
  area: provenance
  topic: What was checked in the archived material?
  outcome: supported
  summary: All 16 excerpt occurrences match seven archived texts. Two XML parsers
    returned the same three sentences for the new edges. The pages of the Ikeda study
    were checked against six fresh renderings. The Khan abstract has a single underlying
    source.
  target_ids:
  - traitmech:000682
  evidence_ids:
  - manifest
  - previous
  - analysis
  - display
findings: []
actions: []
links:
- research/rapid_axopodial_contraction-calcium-sources-2026-12-28.json
- research/rapid_axopodial_contraction-calcium-research-2026-12-28.md
- history/records/rapid_axopodial_contraction/2026-12-28T073632Z-codex-68201f.yaml
- research/rapid_axopodial_contraction-flow-sources-2026-12-26.json
- research/rapid_axopodial_contraction-flow-research-2026-12-26.md
- research/kinetocyst_discharge-localization-sources-2026-12-27.json
- research/rapid_axopodial_contraction-mechanism-assessment-2026-12-17.json
- reviews/structured/20261226T212126Z-raphidocystis-flow-response/review.yaml
limitations:
- Khan et al. were accessible as a PubMed abstract. No individual threshold per stimulus,
  shared stock or force generator is inferred.
- The 2020 fixation study does not isolate chelation. Its optical sections give no
  timing for kinetocyst release.
- The transcriptome abstract and a protein citation title support separate leads only.
- The review covers the physical graph and its evidentiary boundaries. The studies
  do not resolve the source of inward force or the order of microtubule changes.
- The product check skipped 122 entries without adapters. Two optional priority assertions
  fail on both revisions.
tags:
- microbiology
- heliozoa
- axopodia
- calcium
```
