# What does Tsl1 explain about survival in yeast families?

- Review: 20261226T215954Z-yeast-growth-state-and-survival
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T21:50:28Z
- Finished UTC: 2026-12-26T21:59:54Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Reversible changes in growth and the survival advantage of slower microcolonies support risk spreading in budding yeast. Tsl1 contributes to survival after accounting for growth. The record leaves the cause of switching unresolved.

## Scope And Provenance

Check the yeast example, survival contribution, all three edges, protein identity and comparative evidence in the open discussion.

Selection: Earlier work distinguished the cause of switching from survival. A separate comparison of the main effects and their interaction tests which of these claims the protein evidence can support.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6bff4beaeed85990bebe024ebc1110c88613a0cd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000708 | data/traits/physiology/diversifying_bet_hedging.yaml | maintained | diversifying bet hedging |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000708 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000708 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000708 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000708 | The incremental audit reused checked rows including the new P38427 example verified from the archived UniProt entry. All 613 uses passed. |
| ground nodes | passed | True | traitmech:000708 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000708 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000708 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000708 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000708 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000708 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000708 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000708 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000708 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000708 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000708 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000708 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000708 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000708 | The structural canonical example audit passed with live resolution disabled. The local taxonomy comparison is recorded separately. |
| discussion and provenance tests | passed | True | traitmech:000708 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000708 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. The species example and S288c protein reference have distinct scope. |
| source check | passed | True | traitmech:000708 | Matched ten excerpts in three articles. Checked Figures 2 and 3 in the original PDF, the supplementary movie and the model comparison. Confirmed P38427 versions, sequence digest, gene, ordered locus and proteome. |
| product comparison | passed | True | traitmech:000708 | The rendered nodes, protein example, edges and evidence match the source. Graph reports reflect one additional mechanism. The discussion index reflects the open question. |
| protein snapshot | passed | True | traitmech:000708 | The repository audit checked P38427 against the retained native entry. It requested only that accession from the local archive and preserved all earlier audit rows. |
| qc | passed | True | traitmech:000708 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000708 | The 122 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000708 | The strain and parent species match the NCBI Taxonomy ontology from 12 July 2026. All 952 example IDs resolved. The same 91 label warnings occur on other records before and after this change. |
| Corpus priority tests | failed | False | traitmech:000708 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000708 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the diversifying bet hedging record changed priority, moving from graph construction to further development. |

## Scientific And Domain Assessments

### Which observations support the species example?

identity: supported. Targets: traitmech:000708.

In Saccharomyces cerevisiae wild-type cells vary in growth. The reporter lineage supplies observations in both directions, followed in a separate comparison by the growth and survival trade-off. The graph uses this clonal phenotype. It makes no assignment to every strain, and it does not use the deletion phenotype as the example.

### Which molecule does the protein node represent?

grounding: supported. Targets: traitmech:000708.

tsl1_regulatory_subunit carries a reviewed label and a taxon-specific protein example. The native reference identifies the subunit. The experimental fusion includes GFP and the complete complex contains other subunits. The paper supports its contribution through the genotype comparison.

### What does edge 1 attribute to Tsl1?

graph: supported. Targets: traitmech:000708.

Tsl1 contributes to the probability that a microcolony contains a survivor. The two main effects in the model support that conditional statement. The interaction test gives no basis for limiting the effect to slow growth or assigning a larger benefit there.

### Why does survival contribute to risk spreading in edge 2?

graph: supported. Targets: traitmech:000708.

Slower growth leaves fewer cells before stress. The microcolonies that grow more slowly more often leave a survivor after stress. Both groups in Figure 3C show this relationship. The study does not estimate the probability for each cell within the colony.

### Which evidence supports reversible change in edge 3?

graph: supported. Targets: traitmech:000708.

The growth observations and supplementary sequence illustrate opposite changes during the benign growth period. This evidence within a lineage is stronger than a comparison of population fractions alone. Environmental independence follows the interpretation in Box 1 and remains limited by the observation of local conditions.

### What sets the chance of changing growth state?

scope: unknown. Targets: traitmech:000708.

The regression measures survival. The fluorescent marker has inconsistent growth associations under a different assay. A role in initiating switches would need evidence on transitions within families. The cause of switching and adaptive origin remain open.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/diversifying_bet_hedging.yaml; Definition, canonical example, yeast graph and second discussion | supports | The definition requires reversible changes within a clone before conditions change and different success across conditions. Survival and switching are separate contributions to the trait. |
| prior | reviews/structured/20261226T154053Z-lineage-switching-and-population-composition/review.yaml; Previous comparison of glucose withdrawal and green algal populations | context_only | The prior review asked for a cause of switching. Its distinction between the return of a mixed population and transitions within a family remains valid. Here the molecular claim concerns a different part of the trade-off. |
| growth | DOI:10.1371/journal.pbio.1001325; Levy et al., Box 1, results on growth variation, Figure 2B and Video S3 | supports | The authors describe changes in both directions under common growth conditions before stress. They interpret the changes as independent of the prevailing environment and separate that reading from the question of adaptation. They excluded closely spaced colonies in the growth analysis. |
| figures | DOI:10.1371/journal.pbio.1001325; Original article pages 6 and 7, Figures 2B, 3A–D | supports | Slowly dividing bright cells appear in growing families. Panel 3C shows more frequent survival in slower microcolonies for both genotypes. Figure 3D measures a population response with a separate control. |
| movie | DOI:10.1371/journal.pbio.1001325.s016; Video S3, frames 0, 3, 6, 9 and 11 counting from zero | supports | Dimmer cells accumulate beneath a bright group in the right microcolony. The sequence and caption support the reverse direction of growth change. Cells are grouped from the first frame and overlap later. The series cannot give reliable transition rates. |
| model | DOI:10.1371/journal.pbio.1001325; Results on heat survival and Methods on logistic regression | supports | The authors scored whether at least one cell survived. Both growth before stress and TSL1 genotype contribute to the fitted probability. Adding their interaction gave no significant improvement. This supports a protective contribution without establishing a different effect size between growth states. |
| later | DOI:10.1371/journal.pgen.1007744; Li et al., Figures 2 and 9, Results and captions | supports | The FY4 observations support variation in growth rates. In the separate wild-type TSL1-GFP group the authors report the relation between prior growth and survival in 16,528 microcolonies. It does not establish a cause of switching. |
| contrast | DOI:10.3389/fcell.2021.607628; Arabaciyan et al., tagged controls and Figure 3 | context_only | The group that grew faster after sorting by initial fluorescence differed across replicates. The authors used a different tag and selection procedure. This limits interpretation of fluorescence as a general predictor of growth. The study did not test the heat survival comparison. |
| reference | UniProtKB:P38427; Reviewed entry 211, sequence 1, gene TSL1, ordered locus YML100W, proteome UP000002311 | supports | The primary accession identifies the native S288c subunit. The 1,098 residues match the declared sequence digest. GO:0005946 denotes the complex and GO:0030234 is a broad function. The InterPro matches fail to distinguish this subunit. The native sequence lacks the experimental reporter. |
| taxon | NCBI Taxonomy ontology 2026-07-12; Species 4932, S288C strain 559292 and BY4743 strain 1266529 | supports | The species label and the parent of the reference strain agree with the record. The deletion collection background is distinct from the reference strain. The reporter is identified by its collection and fusion in the yeast study. |
| archive | Retained worktree and local catalog; TSL1, YML100W, P38427, article identifiers and yeast growth-state terms | context_only | The worktree search gave 19 matching files, including alternate representations and citations. No additional catalog text matched. Neither count measures the number of independent experiments. |

## Limits And Additional Notes

- The microcolony endpoint records at least one survivor. Population survival in Figure 3D is a separate measurement.
- The model supports a contribution to survival. It does not establish that the effect varies with growth rate or that Tsl1 causes switching.
- The authors infer environmental independence in their growth assay. Local cues, adaptive origin and optimality remain open.
- The species example is restricted to the reported growth and survival observations. S288c names the reference sequence. The experimental fusion and deletion backgrounds remain distinct.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T215954Z-yeast-growth-state-and-survival
kind: record
repository: CultureBotAI/TraitMech
title: What does Tsl1 explain about survival in yeast families?
started_at: '2026-12-26T21:50:28Z'
finished_at: '2026-12-26T21:59:54Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the archived articles, original figures,
    selected movie frames, protein identity and fitted model. There was no independent
    human review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Reversible changes in growth and the survival advantage of slower microcolonies
  support risk spreading in budding yeast. Tsl1 contributes to survival after accounting
  for growth. The record leaves the cause of switching unresolved.
scope:
  description: Check the yeast example, survival contribution, all three edges, protein
    identity and comparative evidence in the open discussion.
  selection: Earlier work distinguished the cause of switching from survival. A separate
    comparison of the main effects and their interaction tests which of these claims
    the protein evidence can support.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000708
  exclusions:
  - target: Earlier bacterial and algal examples and the glucose withdrawal study
    reason: None supplies an edge in the heat-survival graph. These earlier investigations
      remain separate.
  - target: Absolute switching rates and long-term adaptation
    reason: The selected figures and movie do not follow all individual transitions
      or establish the selective history of the phenotype.
source:
  git_revision: 6bff4beaeed85990bebe024ebc1110c88613a0cd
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
  - path: app/dashboard/priority.html
    sha256: 7d5be332b2049c8a99b9ed9a57cd52b48fa11c223f37ef10206e3ad6ee3670b6
    role: context
  - path: app/dashboard/priority.json
    sha256: ae9e9f6a518fc48c1eab3ccfa2bff1bb314a41468444fc11f622faa18104bff5
    role: context
  - path: app/discussions/data.js
    sha256: fa296fbb702e2ad28f156ff5e2d821ca97a803472057ee5373287f03af35cbf3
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
    sha256: a88ded58a60c976b7ee5235f397d7a1a13e748ea1eda2ff44a94f4269670f269
    role: context
  - path: dashboard/index.html
    sha256: b7a0488084fd030ea2895d3f84f2ffab97b36510b170334ead85b92a8eff6b90
    role: context
  - path: data/traits/physiology/diversifying_bet_hedging.yaml
    sha256: cbb19f31b66cd041e1c3b81208b640b311cb0d0c4e6be2320c34c8594067a430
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
  - path: history/records/diversifying_bet_hedging/2026-10-12T064244Z-codex-3115b4.yaml
    sha256: 9e01e88045a03cca375e9b289b6ec41683ba3c69eb60f8148e7610658ef610c3
    role: context
  - path: history/records/diversifying_bet_hedging/2026-10-12T070727Z-codex-919cc1.yaml
    sha256: 34a227177e9b78a6bf2ec6d4f5b8976f3e32679f7902caec47fb9b58be2ae16b
    role: context
  - path: history/records/diversifying_bet_hedging/2026-10-12T081113Z-codex-d6790f.yaml
    sha256: a9f70a34a8b280a8b3f435fc7614bffc6043e11e735c3bbcfdebdee4909972fd
    role: context
  - path: history/records/diversifying_bet_hedging/2026-12-26T153520Z-codex-062106.yaml
    sha256: 85bbe3f3507cea7e35dbaca835f3cb0fb56d3fad672fa25eec5814869ce383e4
    role: context
  - path: history/records/diversifying_bet_hedging/2026-12-26T215345Z-codex-d40a0e.yaml
    sha256: 007f84b425cbe284dd98015bf4e059474646b822fc1f3b244c30b84febcb8a2d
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
    sha256: 0b64cee980e8df9eb3e7ada971176fb921de70584b8559c46c32cdeafbcb4e0c
    role: context
  - path: pages/category/ecology.html
    sha256: aa555b71a3e4e1965db5e890a549337ce4d9b52b2de17cbea74b08ba29504431
    role: context
  - path: pages/category/environment.html
    sha256: 62608511bc57c96764c9e19b3f8a774d7af4ef1a66751941c8203f7c97ae2a2a
    role: context
  - path: pages/category/genomics.html
    sha256: 1449cc733601df05c45b00fead7e7fe9699e702d7af0a2d42d9414205701c851
    role: context
  - path: pages/category/metabolism.html
    sha256: d986f1dd9513c66e28fc0dd5ac628f1f5d93150bc57fd1b222365251c90f0601
    role: context
  - path: pages/category/morphology.html
    sha256: 92091cc635270f90ea2fb8cc9e9710f26f7b4beab00b49eeeda81864e71adc6d
    role: context
  - path: pages/category/observation.html
    sha256: 77f12d022909af05c25a9efb35d167ec428c6501a64eebd0010029c5e100dd6f
    role: context
  - path: pages/category/other.html
    sha256: 705b3b14b2cd62a494109163a14b1983c046c0e1fcbd9e629199089b1725c26c
    role: context
  - path: pages/category/physiology.html
    sha256: f50a55959c5f6a3b1039ddca73b615491247f8e5e2e961e291584d389a77787f
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 7fd58314cd469c7d88af7dd1acbcbfb9ce1d5b90fb13a93a7fb272d093a5af8f
    role: context
  - path: pages/category/upper.html
    sha256: 942f184f5d3546b90695563f0db77a4b75ba460410ac4415a9a0ea7a201eb058
    role: context
  - path: pages/data/traits.json
    sha256: 28a212779b63213064612e455c7b0bce40d4c7bb5022cd7e411cb415af0ddf8f
    role: context
  - path: pages/graph.html
    sha256: 2a64179aff6597779e7a416eec8e0a90d28f142a0eeebb538af5731478a2fccc
    role: context
  - path: pages/index.html
    sha256: 30e793d33515bed898fbf7a4f8eff281cfeef9cf72c7b72e719e9e3fd58acdb7
    role: context
  - path: pages/map.html
    sha256: 8e4858c6a7ef3f0178fbc48d9be65705d5d049e9db33107c02042d2cc2082ce9
    role: context
  - path: pages/sequence-map.html
    sha256: 66a9ba6980dc2809ab3073a4c3bf8e2a69e4be79e9e4d56ebfbda706d62d2e17
    role: context
  - path: pages/traits/physiology/diversifying_bet_hedging.html
    sha256: 5aa3e8604ef614cca4304cae2498e22b7ec71e6c83b21b10a88b6699c73ddfd2
    role: context
  - path: pages/umap.html
    sha256: 7ec243241794fd1107c2233f4fe451d357816f372bac05f9d961b8273b5ef211
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 46a20755ede800046f3b0a285c77ed266bc716b39a6059dcae3adb71db642fd7
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 97a9ec0156192b45ac7b39280875279f84247ec54a48c9b7d1f2be854b56b28c
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 27c09ed2ada9520fb2021c8ae0bac298dd612b4031e528f0717658e15fbf5e63
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 3667bb261fc6681fe14b4d98faf302632120b6154d4a9575807731e61768a3a4
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 37c8a391655754623145dd7740a065f66a3d0fd29c16b331c77f43667641ab15
    role: context
  - path: research/cue_triggered_environmental_anticipation-causal-sources-2026-12-16.json
    sha256: f1f4a8d29cbb343a0531a21b41964b5101071f9fa5938a398a8517d8144514f7
    role: context
  - path: research/diversifying_bet_hedging-lineage-research-2026-12-26.md
    sha256: 30fc4e2a886ac0f67baff7afece3094be36cb8a39face31a5736fbbb9c3298d6
    role: context
  - path: research/diversifying_bet_hedging-lineage-sources-2026-12-26.json
    sha256: 5f7931e48983ec38edc7be5c688622c7245a61779237397b5a57ba629e55f6ff
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-16.json
    sha256: 8301e262fb50ae56314cfc5dfa2bdd7590e29003a89e2c416168c38ad431e628
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-16.md
    sha256: 294fc9d73a74e00eb3ab376d8132f09cffd47ebd04fa93ded2917ca3fff67bc6
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-19.json
    sha256: fb5b6a103f556c48d3f241a78a2bcea75daaa5f33398e8db78830ee9c9c62f6b
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-19.md
    sha256: b71a529f6c8ff2ce82eac88aaf4fc66210bee1d78e4b67ab2c1132d9cfc85b8c
    role: context
  - path: research/diversifying_bet_hedging-source-assessment-2026-12-15.json
    sha256: 4b46c9d823dc3238b6d0c7fb0fe5039675f8533e471db102729a9d1a66b4678b
    role: context
  - path: research/diversifying_bet_hedging-source-assessment-2026-12-15.md
    sha256: b61228e63f19e739e58b2c784185335933682a9207e5de09dac909ebd9c88d64
    role: context
  - path: research/diversifying_bet_hedging-survival-research-2026-12-26.md
    sha256: 99bc06cda8907ec8289fc11be0311f3ffc23772331d429b893091a47548ae245
    role: context
  - path: research/diversifying_bet_hedging-survival-sources-2026-12-26.json
    sha256: 005cee142d022ab3a7ddb5a26e41919bae49b5052d16062d9979a458a260ff7f
    role: context
  - path: reviews/structured/20261226T073005Z-haematococcus-bet-hedging/review.md
    sha256: a25c9553dc037cfe18d892c5e04e0555e014234251261d4757d7ef5982cd27f9
    role: context
  - path: reviews/structured/20261226T073005Z-haematococcus-bet-hedging/review.yaml
    sha256: d33582408fb3e7ee184a2e0299d942df3d080889f1e116546e98697b4268069b
    role: context
  - path: reviews/structured/20261226T092634Z-yeast-lineage-states/review.md
    sha256: a9fc1a908864b5f9527672df97779f4f06fd31f737ae3de94231956160aeb838
    role: context
  - path: reviews/structured/20261226T092634Z-yeast-lineage-states/review.yaml
    sha256: e440974c96c27e09d185752e5a864d48c84831771927dcd831f32a567534cba9
    role: context
  - path: reviews/structured/20261226T154053Z-lineage-switching-and-population-composition/review.md
    sha256: 296772ed2428807e366fb5e75cedb92419b9d0a00547b8be4b48f67ac28093c4
    role: context
  - path: reviews/structured/20261226T154053Z-lineage-switching-and-population-composition/review.yaml
    sha256: 93290ed671449b3ea316c6f9ef3c65e8d9783c3b3dc271f38bb6f53e767331a0
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_diversifying_bet_hedging_trait.py
    sha256: 0ae53bbd87b82b91329a9e3aa7c8905b7fd0ff33f38bce9967022317aa09e38b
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
  - path: scripts/correct_bet_hedging_independence.py
    sha256: ab85551b9b8862e16dec0be4664ab2459a93e3592ce446787b925eb2679c7daf
    role: context
  - path: scripts/qualify_bet_hedging_scope.py
    sha256: 7ea82b791934c2a950eafc0782750bbf298a16364c034229d24c75cc768c06d0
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
  path: data/traits/physiology/diversifying_bet_hedging.yaml
  target_id: traitmech:000708
  label: diversifying bet hedging
  ownership_note: Test the evidence for a survival contribution in a single yeast
    study with reversible growth states. Keep the cause of switching, functional protection
    and evidence of evolutionary adaptation separate.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused checked rows including the new P38427 example
    verified from the archived UniProt entry. All 613 uses passed.
  target_ids:
  - traitmech:000708
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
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
  - traitmech:000708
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
  - traitmech:000708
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
  - traitmech:000708
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 343 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000708
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000708
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000708
  command: just validate-strict data/traits/physiology/diversifying_bet_hedging.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The local taxonomy comparison is recorded separately.
  target_ids:
  - traitmech:000708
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
  - traitmech:000708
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
    definition and hierarchy are unchanged. The species example and S288c protein
    reference have distinct scope.
  target_ids:
  - traitmech:000708
  command: .venv/bin/python .temp/causal-20261210/yeast-state-survival-m5-v1720/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Matched ten excerpts in three articles. Checked Figures 2 and 3 in the
    original PDF, the supplementary movie and the model comparison. Confirmed P38427
    versions, sequence digest, gene, ordered locus and proteome.
  target_ids:
  - traitmech:000708
  command: .venv/bin/python .temp/causal-20261210/yeast-state-survival-m5-v1720/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered nodes, protein example, edges and evidence match the source.
    Graph reports reflect one additional mechanism. The discussion index reflects
    the open question.
  target_ids:
  - traitmech:000708
  command: .venv/bin/python .temp/causal-20261210/yeast-state-survival-m5-v1720/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-snapshot
  name: protein snapshot
  status: passed
  required: true
  summary: The repository audit checked P38427 against the retained native entry.
    It requested only that accession from the local archive and preserved all earlier
    audit rows.
  target_ids:
  - traitmech:000708
  command: .venv/bin/python .temp/causal-20261210/yeast-state-survival-m5-v1720/local_protein.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000708
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 122 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000708
  command: .venv/bin/python .temp/causal-20261210/yeast-state-survival-m5-v1720/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: The strain and parent species match the NCBI Taxonomy ontology from 12
    July 2026. All 952 example IDs resolved. The same 91 label warnings occur on other
    records before and after this change.
  target_ids:
  - traitmech:000708
  command: .venv/bin/python .temp/causal-20261210/yeast-state-survival-m5-v1720/resolve.py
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
  - traitmech:000708
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the diversifying bet hedging record changed priority,
    moving from graph construction to further development.
  target_ids:
  - traitmech:000708
  command: .venv/bin/python .temp/causal-20261210/yeast-state-survival-m5-v1720/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/diversifying_bet_hedging.yaml
  locator: Definition, canonical example, yeast graph and second discussion
  accessed_at: '2026-12-26T21:59:54Z'
  support: supports
  summary: The definition requires reversible changes within a clone before conditions
    change and different success across conditions. Survival and switching are separate
    contributions to the trait.
  snapshot_sha256: cbb19f31b66cd041e1c3b81208b640b311cb0d0c4e6be2320c34c8594067a430
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T154053Z-lineage-switching-and-population-composition/review.yaml
  locator: Previous comparison of glucose withdrawal and green algal populations
  accessed_at: '2026-12-26T21:59:54Z'
  support: context_only
  summary: The prior review asked for a cause of switching. Its distinction between
    the return of a mixed population and transitions within a family remains valid.
    Here the molecular claim concerns a different part of the trade-off.
  snapshot_sha256: 93290ed671449b3ea316c6f9ef3c65e8d9783c3b3dc271f38bb6f53e767331a0
- evidence_id: growth
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.1001325
  locator: Levy et al., Box 1, results on growth variation, Figure 2B and Video S3
  accessed_at: '2026-12-26T21:59:54Z'
  support: supports
  summary: The authors describe changes in both directions under common growth conditions
    before stress. They interpret the changes as independent of the prevailing environment
    and separate that reading from the question of adaptation. They excluded closely
    spaced colonies in the growth analysis.
  snapshot_sha256: e26ebff8d5acf8fb8990aed8becce6c95b7487b62e2cc85a8e8095b9e7e792af
- evidence_id: figures
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.1001325
  locator: Original article pages 6 and 7, Figures 2B, 3A–D
  accessed_at: '2026-12-26T21:59:54Z'
  support: supports
  summary: Slowly dividing bright cells appear in growing families. Panel 3C shows
    more frequent survival in slower microcolonies for both genotypes. Figure 3D measures
    a population response with a separate control.
  snapshot_sha256: a5d05d7f5485713bbaf2bf1e3e69ed4d8c108d3f2c18616eaeeeb72b968c16c5
- evidence_id: movie
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.1001325.s016
  locator: Video S3, frames 0, 3, 6, 9 and 11 counting from zero
  accessed_at: '2026-12-26T21:59:54Z'
  support: supports
  summary: Dimmer cells accumulate beneath a bright group in the right microcolony.
    The sequence and caption support the reverse direction of growth change. Cells
    are grouped from the first frame and overlap later. The series cannot give reliable
    transition rates.
  snapshot_sha256: bf9c0b3eab4a984ec28458aac591c8f890524adb82ad6569f9d1f3fc884ba4bc
- evidence_id: model
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.1001325
  locator: Results on heat survival and Methods on logistic regression
  accessed_at: '2026-12-26T21:59:54Z'
  support: supports
  summary: The authors scored whether at least one cell survived. Both growth before
    stress and TSL1 genotype contribute to the fitted probability. Adding their interaction
    gave no significant improvement. This supports a protective contribution without
    establishing a different effect size between growth states.
  snapshot_sha256: e26ebff8d5acf8fb8990aed8becce6c95b7487b62e2cc85a8e8095b9e7e792af
- evidence_id: later
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1007744
  locator: Li et al., Figures 2 and 9, Results and captions
  accessed_at: '2026-12-26T21:59:54Z'
  support: supports
  summary: The FY4 observations support variation in growth rates. In the separate
    wild-type TSL1-GFP group the authors report the relation between prior growth
    and survival in 16,528 microcolonies. It does not establish a cause of switching.
  snapshot_sha256: baa4dc67d46607addb19c577fd6b32c4f679644855c70df222edb78755503ba5
- evidence_id: contrast
  kind: primary_source
  reference: DOI:10.3389/fcell.2021.607628
  locator: Arabaciyan et al., tagged controls and Figure 3
  accessed_at: '2026-12-26T21:59:54Z'
  support: context_only
  summary: The group that grew faster after sorting by initial fluorescence differed
    across replicates. The authors used a different tag and selection procedure. This
    limits interpretation of fluorescence as a general predictor of growth. The study
    did not test the heat survival comparison.
  snapshot_sha256: 487a1d286d0076866ff9adc83162c919d578bd2231b7777e9840c5d1052581b6
- evidence_id: reference
  kind: authority
  reference: UniProtKB:P38427
  locator: Reviewed entry 211, sequence 1, gene TSL1, ordered locus YML100W, proteome
    UP000002311
  accessed_at: '2026-12-26T21:59:54Z'
  support: supports
  summary: The primary accession identifies the native S288c subunit. The 1,098 residues
    match the declared sequence digest. GO:0005946 denotes the complex and GO:0030234
    is a broad function. The InterPro matches fail to distinguish this subunit. The
    native sequence lacks the experimental reporter.
  snapshot_sha256: 779a10c03cf192804c1090625c1c6e133773c57f548e1793238f27f76a671996
- evidence_id: taxon
  kind: authority
  reference: NCBI Taxonomy ontology 2026-07-12
  locator: Species 4932, S288C strain 559292 and BY4743 strain 1266529
  accessed_at: '2026-12-26T21:59:54Z'
  support: supports
  summary: The species label and the parent of the reference strain agree with the
    record. The deletion collection background is distinct from the reference strain.
    The reporter is identified by its collection and fusion in the yeast study.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: archive
  kind: search
  reference: Retained worktree and local catalog
  locator: TSL1, YML100W, P38427, article identifiers and yeast growth-state terms
  accessed_at: '2026-12-26T21:59:54Z'
  support: context_only
  summary: The worktree search gave 19 matching files, including alternate representations
    and citations. No additional catalog text matched. Neither count measures the
    number of independent experiments.
  snapshot_sha256: bd72d7f883ec29ec4b64a31bc342ad308213ce11c6e61f6771e9da605982faaf
  search_scope: Screened 4,966 local text extractions including ignored paths and
    1,487 additional catalog objects. No new retrieval or OCR. Short text layers and
    unsupported objects limit coverage. The figures and movie received separate visual
    checks.
assessments:
- assessment_id: identity
  area: identity
  topic: Which observations support the species example?
  outcome: supported
  summary: In Saccharomyces cerevisiae wild-type cells vary in growth. The reporter
    lineage supplies observations in both directions, followed in a separate comparison
    by the growth and survival trade-off. The graph uses this clonal phenotype. It
    makes no assignment to every strain, and it does not use the deletion phenotype
    as the example.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - record
  - growth
  - figures
  - movie
  - later
  - taxon
- assessment_id: subunit
  area: grounding
  topic: Which molecule does the protein node represent?
  outcome: supported
  summary: tsl1_regulatory_subunit carries a reviewed label and a taxon-specific protein
    example. The native reference identifies the subunit. The experimental fusion
    includes GFP and the complete complex contains other subunits. The paper supports
    its contribution through the genotype comparison.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - reference
  - taxon
  - model
- assessment_id: survival
  area: graph
  topic: What does edge 1 attribute to Tsl1?
  outcome: supported
  summary: Tsl1 contributes to the probability that a microcolony contains a survivor.
    The two main effects in the model support that conditional statement. The interaction
    test gives no basis for limiting the effect to slow growth or assigning a larger
    benefit there.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - model
  - figures
  - reference
- assessment_id: trade
  area: graph
  topic: Why does survival contribute to risk spreading in edge 2?
  outcome: supported
  summary: Slower growth leaves fewer cells before stress. The microcolonies that
    grow more slowly more often leave a survivor after stress. Both groups in Figure
    3C show this relationship. The study does not estimate the probability for each
    cell within the colony.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - record
  - figures
  - model
  - later
- assessment_id: switch
  area: graph
  topic: Which evidence supports reversible change in edge 3?
  outcome: supported
  summary: The growth observations and supplementary sequence illustrate opposite
    changes during the benign growth period. This evidence within a lineage is stronger
    than a comparison of population fractions alone. Environmental independence follows
    the interpretation in Box 1 and remains limited by the observation of local conditions.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - prior
  - growth
  - movie
  - figures
- assessment_id: cause
  area: scope
  topic: What sets the chance of changing growth state?
  outcome: unknown
  summary: The regression measures survival. The fluorescent marker has inconsistent
    growth associations under a different assay. A role in initiating switches would
    need evidence on transitions within families. The cause of switching and adaptive
    origin remain open.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - prior
  - contrast
  - model
  - archive
findings: []
actions: []
links:
- research/diversifying_bet_hedging-survival-sources-2026-12-26.json
- research/diversifying_bet_hedging-survival-research-2026-12-26.md
- history/records/diversifying_bet_hedging/2026-12-26T215345Z-codex-d40a0e.yaml
- reviews/structured/20261226T154053Z-lineage-switching-and-population-composition/review.yaml
- reviews/structured/20261226T092634Z-yeast-lineage-states/review.yaml
limitations:
- The microcolony endpoint records at least one survivor. Population survival in Figure
  3D is a separate measurement.
- The model supports a contribution to survival. It does not establish that the effect
  varies with growth rate or that Tsl1 causes switching.
- The authors infer environmental independence in their growth assay. Local cues,
  adaptive origin and optimality remain open.
- The species example is restricted to the reported growth and survival observations.
  S288c names the reference sequence. The experimental fusion and deletion backgrounds
  remain distinct.
tags:
- microbiology
- yeast
- bet-hedging
- survival
```
