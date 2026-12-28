# When Gph1 is the cargo and when it acts on glycogen

- Review: 20261228T083455Z-yeast-gph1-cargo-and-catalysis
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T08:22:23Z
- Finished UTC: 2026-12-28T08:34:55Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The yeast graph distinguishes processing of the Gph1 protein from its role in glycogen loss. The free GFP fraction for tagged Gph1 reaches about 0.24 in cells lacking both glycogenins and 0.05 in wild type at 24 hours. A separate study implicates Gph1 in loss of glycogen stores. Neither identifies the fate of a vacuolar pool of glycogen.

## Scope And Provenance

Review the 15 nodes, 22 edges and existing Atg8 example in autophagy_glycogen_associated_gsy2. Check the three new edges, the extended synthesis comparison and their relevance to the more specific glycogen phenotype.

Selection: The apparent link between protein turnover and carbohydrate digestion depends on which molecule is being measured. Gph1 appears in both kinds of evidence.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 113a97ed78dcc188e52c737afd15401fc3b7613d.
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
| audit uniprot | passed | True | traitmech:000638 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000638 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000638 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000638 | The discussions were unchanged. |
| validate history | passed | True | traitmech:000638 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000638 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000638 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000638 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000638 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000638 | All 480 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000638 | All 2,066 history links passed. |
| strict recheck | passed | True | traitmech:000638 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000638 | All 1,000 examples passed structural checks. The separate taxonomy check resolved their identifiers. |
| candidate | passed | True | traitmech:000638 | The guarded writer accepted the record. Missing edge subject, predicate, reference and invalid graph scope each failed validation. |
| source check | passed | True | traitmech:000638 | All 38 excerpts on the 22 edges matched the archived text. The Atg8 protein evidence and the excerpts from Isoda et al. in the record also matched. |
| rendered | passed | True | traitmech:000638 | Only autophagy changed in the corpus export. All 15 nodes, 22 edges and evidence rows match. The separate Atg15 graph is unchanged. |
| taxonomy | passed | True | traitmech:000638 | All 1,000 identifiers resolved. The single yeast example has a matching label. The same 88 label differences on other records were present before this edit. |
| qc | passed | True | traitmech:000638 | Offline QC passed with two ENIGMA license warnings. |
| committed inputs | passed | True | traitmech:000638 | All 179 inputs matched the local source commit. |
| Two previously failing priority assertions | failed | False | traitmech:000638 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | traitmech:000638 | Only the node and edge counts for autophagy changed in the priority table. The recommended action, score and rendered priority page were unchanged. |
| plot reading | passed | True | traitmech:000638 | Ten Gph1 bar heights across Figure 1A and D agreed within 0.002 on the fraction scale. Each image reading used three thresholds. The readings come from one publication. |

## Scientific And Domain Assessments

### Which molecule is consumed?

identity: supported. Targets: traitmech:000638.

The input of vacuolar protein catabolism is the Gph1 fusion. The input of glycogen catabolism is the polymer. The two has input edges preserve that direction.

### How large is the difference within panel D?

quantity: supported. Targets: traitmech:000638.

At baseline both means are about 0.022. The difference increases to about 0.083 at eight hours and 0.194 at 24 hours. The estimates for the soluble controls differ by about 0.025 at 24 hours. No comparison of statistical significance across reporters is implied.

### Do the panel and caption identify the same protein?

consistency: supported. Targets: traitmech:000638.

The fourth group is Gph1 in both panels. The Glc2 and Glc3 discrepancy concerns the neighboring group. Its identity does not determine any new edge.

### What does the direction of the synthesis effect mean?

graph: supported. Targets: traitmech:000638.

The glycogenin comparison supports reduced processing in cells that make glycogen. It leaves open whether the effect occurs during capture or after delivery. The graph keeps the later Atg2, Atg17 and Atg24 observations specific to Gsy2.

### Can the two observations explain degradation inside a vacuole?

scope: supported. Targets: traitmech:000638.

Wang et al. report a partial reversal of glycogen loss. This does not identify which stores Gph1 acted on. The Gph1 reporter cannot resolve that question. The separate record for autophagic glycogen degradation remains unchanged.

### Which measurements come from independent sources?

provenance: supported. Targets: traitmech:000638.

The XML, PDF and two sets of bar readings describe a single experiment series. The abstract from the second paper supports participation of Gph1 in glycogen consumption. It supplies no current verification of the figures in that paper.

### Does the functional term identify the protein cargo?

graph: supported. Targets: traitmech:000638.

GO:0008184 denotes a catalytic activity. The yeast protein is the material processed in the assay. It retains a reviewed label with the GPH1 symbol. GO:0005980 identifies the process in which the enzyme participates. The verified Atg8 example remains attached only to Atg8.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| graph | data/traits/physiology/autophagy.yaml; autophagy_glycogen_associated_gsy2, nodes autophagy_cargo_gph1 and autophagy_glycogen_catabolism, edges 17 and 20 to 22 in display order | supports | One process takes Gph1 as protein cargo. Another takes glycogen as the substrate of a pathway involving Gph1. The graph retains its earlier identifier. |
| review | reviews/structured/20261227T230234Z-yeast-glycogen-and-gsy2-turnover/review.yaml; First-day turnover of Gsy2 and comparisons with soluble proteins | supports | The previous graph described the Gsy2 response in Figure 1D. Its controls allow a comparison with another protein from the same panel. |
| child | data/traits/physiology/autophagic_glycogen_degradation.yaml; Definition and discussion of degradation after vacuolar delivery | supports | The narrower phenotype requires breakdown of the delivered carbohydrate. Reporter cleavage by itself does not meet that definition. |
| analysis | research/autophagy-gph1-research-2026-12-28.md; Comparison of protein and carbohydrate measurements | supports | Panel A and panel D report different starting means. The glycogenin contrast uses paired time points within panel D. |
| manifest | research/autophagy-gph1-sources-2026-12-28.json; Panel coordinates, plotted fractions and edge evidence locations | supports | The inventory gives the two axes and the two distinct papers. It links each new passage to the field it supports. |
| display | pages/traits/physiology/autophagy.html; Second graph and its 22 evidence rows | supports | The page identifies Gph1 as an input of vacuolar protein breakdown and a participant in glycogen catabolism. Each edge has a separate evidence location. |
| reader | DOI:10.1016/j.isci.2024.109810; Results, first subsection on the GFP assay | supports | The authors measure cleavage of the tagged protein by comparing resistant free GFP with the intact fusion. This does not assay the catalytic activity of Gph1. |
| role | DOI:10.1016/j.isci.2024.109810; Introduction on glycogen metabolism and Figure 1B | partial | The paper places Gph1 in cytosolic glycogenolysis and assigns debranching to Gdb1. This is context for reading the measurements. |
| first | DOI:10.1016/j.isci.2024.109810; Printed page 2, Figure 1A, fourth group and caption | supports | Wild type shows about 0.02 free GFP at eight hours and 0.05 at 24 hours. The blot and the caption agree on the Gph1 label. |
| contrast | DOI:10.1016/j.isci.2024.109810; Printed page 2, Figure 1C and D, fourth group in D | supports | At 24 hours the free fraction for Gph1 is about 0.24 without both glycogenins and 0.05 in wild type. Panel C follows Gsy2 and Pgk1 only. |
| stores | DOI:10.1128/MCB.21.17.5742-5752.2001; Scientific abstract, stationary phase and loss of GPH1 | partial | The authors attribute diminished glycogen stores to impaired synthesis and greater breakdown. Removing Gph1 partly reversed the loss. The separate pools discussed in the abstract remain a model. |
| atg8 | data/traits/physiology/autophagy.yaml; autophagy_cargo_atg8, protein example and interaction with Atg45 | supports | The graph retains UniProtKB P38182 as its yeast Atg8 example. Its evidence concerns Atg8 and Atg45. It supplies no Gph1 sequence assignment. |

## Limits And Additional Notes

- The two figures for wild type come from panels of one paper. Bar heights give approximate fractions. The caption reports three observations per group and standard deviations.
- Wang et al. contribute abstract evidence only. The abstract does not identify which glycogen pool was consumed.
- The evidence for processing of Gph1 does not establish its direct binding to glycogen or dependence on the same factors as Gsy2. No sequence assignment was made.
- The local search covered searchable documents, catalog metadata and archive names. Uncached items, large objects and text present only as images could be missed.
- The pinned product check skipped 122 entries without adapters. Two optional assertions about the priority dashboard failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T083455Z-yeast-gph1-cargo-and-catalysis
kind: record
repository: CultureBotAI/TraitMech
title: When Gph1 is the cargo and when it acts on glycogen
started_at: '2026-12-28T08:22:23Z'
finished_at: '2026-12-28T08:34:55Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator read the archived primary texts and figure, compared
    two ways of reading the plots and verified the graph against its source commit.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The yeast graph distinguishes processing of the Gph1 protein from its role
  in glycogen loss. The free GFP fraction for tagged Gph1 reaches about 0.24 in cells
  lacking both glycogenins and 0.05 in wild type at 24 hours. A separate study implicates
  Gph1 in loss of glycogen stores. Neither identifies the fate of a vacuolar pool
  of glycogen.
scope:
  description: Review the 15 nodes, 22 edges and existing Atg8 example in autophagy_glycogen_associated_gsy2.
    Check the three new edges, the extended synthesis comparison and their relevance
    to the more specific glycogen phenotype.
  selection: The apparent link between protein turnover and carbohydrate digestion
    depends on which molecule is being measured. Gph1 appears in both kinds of evidence.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000638
  exclusions:
  - target: Autophagic glycogen degradation
    reason: The narrower record supplies a definition for comparison. Its evidence
      does not locate breakdown of the delivered polymer.
  - target: autophagy_atg15_body_membrane_disassembly
    reason: The unchanged graph was checked for preservation only.
source:
  git_revision: 113a97ed78dcc188e52c737afd15401fc3b7613d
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
    sha256: 83f15102edcff7662df8fd4a9e2c3f466da2d8c1b29842c78c3e93769ee77011
    role: context
  - path: app/dashboard/priority.json
    sha256: 6131ee90fc7a7d242f7afcb77d57838bb256e852037bc9c6839c7612bc2e9481
    role: context
  - path: app/discussions/data.js
    sha256: c036be13110cac10ac34255610c2a7a0b97af3615e4a9bea499d7d9d7136e301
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
    sha256: bc145c59c72db8ccd11e0594624e19ea0eb09d1ec0d369bd0f1bdf35bb471ba3
    role: context
  - path: data/traits/physiology/aggrephagy.yaml
    sha256: 53bc2a3798884c8bc18a0ceb7a3e72c529f65248c51321de64e7b9490bd74848
    role: context
  - path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    sha256: 618733238f00a49a6241995df39e40911bd5144ea25d6869332c064ed9a75bfd
    role: context
  - path: data/traits/physiology/autophagy.yaml
    sha256: 2e121e9c109358e21546237ab0db6a4738f1711ce9e5dab3090a4077187832af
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
  - path: history/records/autophagy/2026-12-28T082730Z-codex-1137c8.yaml
    sha256: e8f9c0b66949e1a673c24122392a0b9b3d9abac505b104ef0d97b4e62b6ac17d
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
    sha256: 47fadebf0edab0a679f2951eb115bcc44d180c35e46fb38b91798dc21a7987c2
    role: context
  - path: pages/category/ecology.html
    sha256: 9f64e9c86c3bdf2e50c00f4f6d44858d7067f7b16af9eb73d61ed64a4642e526
    role: context
  - path: pages/category/environment.html
    sha256: f413140e0c99d3bf13487101fe82da58245643cc0d73876b451521ebc60f36a4
    role: context
  - path: pages/category/genomics.html
    sha256: 81910c4bc1cb6b87e9ea9e5979aba4160ae33a1033299cb69fa005fd6c220b6d
    role: context
  - path: pages/category/metabolism.html
    sha256: d05be918c56461c1488d8132af9f21ebd9b8b1c0c11c5a816fc38a479b28c5ef
    role: context
  - path: pages/category/morphology.html
    sha256: a53d037ad4a55832f970d1e1764241921419ed6a3796e1d2a6f6f51741681b02
    role: context
  - path: pages/category/observation.html
    sha256: bf76fa26284e1924d5e1e5623d8b4e6bcedd7650ff529889b099e90f1dc4771f
    role: context
  - path: pages/category/other.html
    sha256: f7411319ec5b5caaacd1d5871c2d7cfd20436e7002dc2302c0f1e9680df444b9
    role: context
  - path: pages/category/physiology.html
    sha256: 146af1d13ef7f35d9886bfb5a1de339c4f28d072a5ec6f1c83c3421180796241
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 1e9b8daae6fd85b42fd7031e305dd024fc028abfad34071a88b2f1bf6bcb1947
    role: context
  - path: pages/category/upper.html
    sha256: a3cfd7e58a5cb357c4e26f7336dc8378e94c4a1054d53e19d0fd8a57e9eb4d56
    role: context
  - path: pages/data/traits.json
    sha256: a6a17e9eef1390934595e2da0145d5878cbd32843675b0baa27c5f14cec42a3d
    role: context
  - path: pages/graph.html
    sha256: 52e7266da3192ae236f0fa50e8253e235b4db06f76d3ddc7ad4ac3621567c00f
    role: context
  - path: pages/index.html
    sha256: 8399ad37df0398aeb3923551c72cb7d3e8564814d1dd3f509a278efeaddcec09
    role: context
  - path: pages/map.html
    sha256: 5454b827a005eab00bdba4da14564aee380b67aa5deb85f81b15289f7f65e396
    role: context
  - path: pages/sequence-map.html
    sha256: c740a75f9d3dc4d2ac2e3469909f6eca40a58a77b148fd0e240666791d1940bd
    role: context
  - path: pages/traits/physiology/autophagic_glycogen_degradation.html
    sha256: 64a358018822a7bbd65cd795d0e1c7f757708ce118f43131e83e00fe71b9919f
    role: context
  - path: pages/traits/physiology/autophagy.html
    sha256: c2e290b48fadf43641b269c349a8a2cda88c20e684d40a7b8e76f97cc9d9e7c1
    role: context
  - path: pages/umap.html
    sha256: 51fc19737fd73187d8a10d025611da7e0d13aa0cca63c09fc98ea5596a1bc012
    role: context
  - path: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
    sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: c7226030256ea03b916e772260cbbc9bf11e937b2bbe9b504799d0f7380e7d4f
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 0ad193b16868872f717e71f04c7d69e2dd4673509b903372d51806187b367a7b
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 9a3fa640a575e49fd8f1c39ae9141fcfc59c4265bfda2c25f39eeb4a3fe7a7ea
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: d8ad6daa98b4f078145db8e50bd6054fb6cb7da6afb5616f5b15ee526bb7f1ec
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 846cb385e30985b15aabf677479ea42df3857973a03d11ae6a64ab07b73aba59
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
  - path: research/autophagic_glycogen_degradation-time-course-research-2026-12-28.md
    sha256: a44ff5519177ed16d2129825f3ef053c28f45f3bf31eda55a3444bad9aaae65d
    role: context
  - path: research/autophagic_glycogen_degradation-time-course-sources-2026-12-28.json
    sha256: 11b783c90e0790522429bd8730556d90850f3724b8782747ac16bc8c98e9b2d9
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
  - path: research/autophagy-gph1-research-2026-12-28.md
    sha256: 91066ac5c8eb495652f2fb37a57fa8ecb7ff77895f030d06352aa9bc5d498a1a
    role: context
  - path: research/autophagy-gph1-sources-2026-12-28.json
    sha256: 24418b0bc4d36ece11c41e9cef4baf86a9e49ddff30926bf51fbf5d849b87b1b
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
  - path: reviews/structured/20261227T230234Z-yeast-glycogen-and-gsy2-turnover/review.md
    sha256: c0924bab1bbcc38d3a527c84dd22703f9becdc2de2efd450ce1c44e1b52155ce
    role: context
  - path: reviews/structured/20261227T230234Z-yeast-glycogen-and-gsy2-turnover/review.yaml
    sha256: bf43affb9f66e042cc629f5c365f46ab79fd8e30164e0bfa803563280e822c03
    role: context
  - path: reviews/structured/20261228T044103Z-yeast-glycogen-loss-over-time/review.md
    sha256: 078e115805040baf5b3a110a28aac0119a6357164e5960f6c0ebb7feb3d9b2e7
    role: context
  - path: reviews/structured/20261228T044103Z-yeast-glycogen-loss-over-time/review.yaml
    sha256: 80b714b7920bb00b5a59585f37abb0cf98fc8bb0242ae0d74b0ad87068f6647a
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
  target_id: traitmech:000638
  path: data/traits/physiology/autophagy.yaml
  label: autophagy
  ownership_note: Distinguish the fate of different proteins from glycogen cleavage
    during yeast autophagy. Check the evidence for selective delivery and the limits
    of reporter comparisons.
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
  summary: The UniProt audit reported no findings for 657 uses.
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
  summary: The discussions were unchanged.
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
  summary: All 480 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000638
  command: uv run --offline pytest -q --tb=short tests/test_add_autophagy_trait.py
    tests/test_add_autophagic_glycogen_degradation_trait.py tests/test_curation_event.py
    tests/test_new_history_record.py tests/test_validate_history_links.py tests/test_discussions_deep_links.py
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
  summary: All 2,066 history links passed.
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
  summary: All 1,000 examples passed structural checks. The separate taxonomy check
    resolved their identifiers.
  target_ids:
  - traitmech:000638
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The guarded writer accepted the record. Missing edge subject, predicate,
    reference and invalid graph scope each failed validation.
  target_ids:
  - traitmech:000638
  command: Validate the candidate and four invalid versions
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 38 excerpts on the 22 edges matched the archived text. The Atg8 protein
    evidence and the excerpts from Isoda et al. in the record also matched.
  target_ids:
  - traitmech:000638
  command: Compare evidence with the full article and the second abstract
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only autophagy changed in the corpus export. All 15 nodes, 22 edges and
    evidence rows match. The separate Atg15 graph is unchanged.
  target_ids:
  - traitmech:000638
  command: Compare exported data and rendered graph with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 1,000 identifiers resolved. The single yeast example has a matching
    label. The same 88 label differences on other records were present before this
    edit.
  target_ids:
  - traitmech:000638
  command: Check canonical examples against the local taxonomy release
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Offline QC passed with two ENIGMA license warnings.
  target_ids:
  - traitmech:000638
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 179 inputs matched the local source commit.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the node and edge counts for autophagy changed in the priority table.
    The recommended action, score and rendered priority page were unchanged.
  target_ids:
  - traitmech:000638
  command: Compare priority rows and both HTML views with the source data
  exit_code: 0
  expected_exit_code: 0
- check_id: plot-reading
  name: plot reading
  status: passed
  required: true
  summary: Ten Gph1 bar heights across Figure 1A and D agreed within 0.002 on the
    fraction scale. Each image reading used three thresholds. The readings come from
    one publication.
  target_ids:
  - traitmech:000638
  command: Compare calibrated bar paths with measurements from the page image
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: graph
  kind: record_content
  reference: data/traits/physiology/autophagy.yaml
  locator: autophagy_glycogen_associated_gsy2, nodes autophagy_cargo_gph1 and autophagy_glycogen_catabolism,
    edges 17 and 20 to 22 in display order
  accessed_at: '2026-12-28T08:34:55Z'
  support: supports
  summary: One process takes Gph1 as protein cargo. Another takes glycogen as the
    substrate of a pathway involving Gph1. The graph retains its earlier identifier.
  snapshot_sha256: 2e121e9c109358e21546237ab0db6a4738f1711ce9e5dab3090a4077187832af
- evidence_id: review
  kind: prior_review
  reference: reviews/structured/20261227T230234Z-yeast-glycogen-and-gsy2-turnover/review.yaml
  locator: First-day turnover of Gsy2 and comparisons with soluble proteins
  accessed_at: '2026-12-28T08:34:55Z'
  support: supports
  summary: The previous graph described the Gsy2 response in Figure 1D. Its controls
    allow a comparison with another protein from the same panel.
  snapshot_sha256: bf43affb9f66e042cc629f5c365f46ab79fd8e30164e0bfa803563280e822c03
- evidence_id: child
  kind: record_content
  reference: data/traits/physiology/autophagic_glycogen_degradation.yaml
  locator: Definition and discussion of degradation after vacuolar delivery
  accessed_at: '2026-12-28T08:34:55Z'
  support: supports
  summary: The narrower phenotype requires breakdown of the delivered carbohydrate.
    Reporter cleavage by itself does not meet that definition.
  snapshot_sha256: 618733238f00a49a6241995df39e40911bd5144ea25d6869332c064ed9a75bfd
- evidence_id: analysis
  kind: record_content
  reference: research/autophagy-gph1-research-2026-12-28.md
  locator: Comparison of protein and carbohydrate measurements
  accessed_at: '2026-12-28T08:34:55Z'
  support: supports
  summary: Panel A and panel D report different starting means. The glycogenin contrast
    uses paired time points within panel D.
  snapshot_sha256: 91066ac5c8eb495652f2fb37a57fa8ecb7ff77895f030d06352aa9bc5d498a1a
- evidence_id: manifest
  kind: record_content
  reference: research/autophagy-gph1-sources-2026-12-28.json
  locator: Panel coordinates, plotted fractions and edge evidence locations
  accessed_at: '2026-12-28T08:34:55Z'
  support: supports
  summary: The inventory gives the two axes and the two distinct papers. It links
    each new passage to the field it supports.
  snapshot_sha256: 24418b0bc4d36ece11c41e9cef4baf86a9e49ddff30926bf51fbf5d849b87b1b
- evidence_id: display
  kind: record_content
  reference: pages/traits/physiology/autophagy.html
  locator: Second graph and its 22 evidence rows
  accessed_at: '2026-12-28T08:34:55Z'
  support: supports
  summary: The page identifies Gph1 as an input of vacuolar protein breakdown and
    a participant in glycogen catabolism. Each edge has a separate evidence location.
  snapshot_sha256: c2e290b48fadf43641b269c349a8a2cda88c20e684d40a7b8e76f97cc9d9e7c1
- evidence_id: reader
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Results, first subsection on the GFP assay
  accessed_at: '2026-12-28T08:34:55Z'
  support: supports
  summary: The authors measure cleavage of the tagged protein by comparing resistant
    free GFP with the intact fusion. This does not assay the catalytic activity of
    Gph1.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: role
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Introduction on glycogen metabolism and Figure 1B
  accessed_at: '2026-12-28T08:34:55Z'
  support: partial
  summary: The paper places Gph1 in cytosolic glycogenolysis and assigns debranching
    to Gdb1. This is context for reading the measurements.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: first
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Printed page 2, Figure 1A, fourth group and caption
  accessed_at: '2026-12-28T08:34:55Z'
  support: supports
  summary: Wild type shows about 0.02 free GFP at eight hours and 0.05 at 24 hours.
    The blot and the caption agree on the Gph1 label.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: contrast
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Printed page 2, Figure 1C and D, fourth group in D
  accessed_at: '2026-12-28T08:34:55Z'
  support: supports
  summary: At 24 hours the free fraction for Gph1 is about 0.24 without both glycogenins
    and 0.05 in wild type. Panel C follows Gsy2 and Pgk1 only.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: stores
  kind: primary_source
  reference: DOI:10.1128/MCB.21.17.5742-5752.2001
  locator: Scientific abstract, stationary phase and loss of GPH1
  accessed_at: '2026-12-28T08:34:55Z'
  support: partial
  summary: The authors attribute diminished glycogen stores to impaired synthesis
    and greater breakdown. Removing Gph1 partly reversed the loss. The separate pools
    discussed in the abstract remain a model.
  snapshot_sha256: b6d6251f67a72d36aff90cb90b9df5689d8a6c413c8cc305b778074edcaa89b5
- evidence_id: atg8
  kind: record_content
  reference: data/traits/physiology/autophagy.yaml
  locator: autophagy_cargo_atg8, protein example and interaction with Atg45
  accessed_at: '2026-12-28T08:34:55Z'
  support: supports
  summary: The graph retains UniProtKB P38182 as its yeast Atg8 example. Its evidence
    concerns Atg8 and Atg45. It supplies no Gph1 sequence assignment.
  snapshot_sha256: 2e121e9c109358e21546237ab0db6a4738f1711ce9e5dab3090a4077187832af
assessments:
- assessment_id: two-inputs
  area: identity
  topic: Which molecule is consumed?
  outcome: supported
  summary: The input of vacuolar protein catabolism is the Gph1 fusion. The input
    of glycogen catabolism is the polymer. The two has input edges preserve that direction.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - graph
  - display
  - role
  - reader
- assessment_id: contrast
  area: quantity
  topic: How large is the difference within panel D?
  outcome: supported
  summary: At baseline both means are about 0.022. The difference increases to about
    0.083 at eight hours and 0.194 at 24 hours. The estimates for the soluble controls
    differ by about 0.025 at 24 hours. No comparison of statistical significance across
    reporters is implied.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - contrast
  - analysis
  - manifest
- assessment_id: labels
  area: consistency
  topic: Do the panel and caption identify the same protein?
  outcome: supported
  summary: The fourth group is Gph1 in both panels. The Glc2 and Glc3 discrepancy
    concerns the neighboring group. Its identity does not determine any new edge.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - first
  - contrast
  - reader
- assessment_id: causal
  area: graph
  topic: What does the direction of the synthesis effect mean?
  outcome: supported
  summary: The glycogenin comparison supports reduced processing in cells that make
    glycogen. It leaves open whether the effect occurs during capture or after delivery.
    The graph keeps the later Atg2, Atg17 and Atg24 observations specific to Gsy2.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - graph
  - contrast
  - review
- assessment_id: pools
  area: scope
  topic: Can the two observations explain degradation inside a vacuole?
  outcome: supported
  summary: Wang et al. report a partial reversal of glycogen loss. This does not identify
    which stores Gph1 acted on. The Gph1 reporter cannot resolve that question. The
    separate record for autophagic glycogen degradation remains unchanged.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - child
  - stores
  - role
  - reader
- assessment_id: source
  area: provenance
  topic: Which measurements come from independent sources?
  outcome: supported
  summary: The XML, PDF and two sets of bar readings describe a single experiment
    series. The abstract from the second paper supports participation of Gph1 in glycogen
    consumption. It supplies no current verification of the figures in that paper.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - manifest
  - contrast
  - stores
- assessment_id: molecule
  area: graph
  topic: Does the functional term identify the protein cargo?
  outcome: supported
  summary: GO:0008184 denotes a catalytic activity. The yeast protein is the material
    processed in the assay. It retains a reviewed label with the GPH1 symbol. GO:0005980
    identifies the process in which the enzyme participates. The verified Atg8 example
    remains attached only to Atg8.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - graph
  - atg8
  - role
findings: []
actions: []
links:
- research/autophagy-gph1-sources-2026-12-28.json
- research/autophagy-gph1-research-2026-12-28.md
- history/records/autophagy/2026-12-28T082730Z-codex-1137c8.yaml
- research/autophagy-glycogen-capture-sources-2026-12-27.json
- research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
- data/traits/physiology/autophagic_glycogen_degradation.yaml
- reviews/structured/20261227T230234Z-yeast-glycogen-and-gsy2-turnover/review.yaml
- research/autophagy-gsy2-control-sources-2026-12-27.json
limitations:
- The two figures for wild type come from panels of one paper. Bar heights give approximate
  fractions. The caption reports three observations per group and standard deviations.
- Wang et al. contribute abstract evidence only. The abstract does not identify which
  glycogen pool was consumed.
- The evidence for processing of Gph1 does not establish its direct binding to glycogen
  or dependence on the same factors as Gsy2. No sequence assignment was made.
- The local search covered searchable documents, catalog metadata and archive names.
  Uncached items, large objects and text present only as images could be missed.
- The pinned product check skipped 122 entries without adapters. Two optional assertions
  about the priority dashboard failed on both revisions.
tags:
- microbiology
- yeast
- autophagy
- glycogen
- phosphorylase
```
