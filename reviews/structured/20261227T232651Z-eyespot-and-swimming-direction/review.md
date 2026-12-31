# How the eyespot affects the direction of phototaxis in Chlamydomonas

- Review: 20261227T232651Z-eyespot-and-swimming-direction
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T23:16:46Z
- Finished UTC: 2026-12-27T23:26:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The rescue restored pigment levels, the visible eyespot and the wild-type response together. Three other eyespot mutants showed the reverse directional bias after redox treatment. The graph keeps the observed focusing of light separate from the proposed shielding of receptors.

## Scope And Provenance

Review all seven nodes and seven edges of phototaxis_algal_channelrhodopsins, including the two reference proteins and four new relationships.

Selection: The earlier graph covered reorientation. Its cited source for direction also reports comparisons of eyespot formation and the sign of swimming responses.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7fb865a831a8b6aa843abc990c20bebd425f1793.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000588 | data/traits/physiology/phototaxis.yaml | maintained | phototaxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000588 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000588 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000588 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000588 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000588 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000588 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000588 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000588 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000588 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000588 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000588 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000588 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000588 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000588 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000588 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000588 | The exported discussion data is unchanged. |
| validate history | passed | True | traitmech:000588 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000588 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000588 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000588 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000588 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000588 | All 396 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000588 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000588 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000588 | All 981 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000588 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000588 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | traitmech:000588 | Seven new excerpts matched exactly with two HTML parsers. All five retained excerpts from the algal edges and protein evidence matched local XML. Constructed cosine checks confirmed the direction convention and the possibility of cancellation. |
| rendered | passed | True | traitmech:000588 | All seven nodes form one component. All seven edges, their excerpts and two protein examples appear in the generated page. The Tax1 graph is unchanged. The check covered the embedded graph and HTML, without operating the interactive client. |
| taxonomy | passed | True | traitmech:000588 | All 981 examples resolve. The 88 label differences elsewhere are unchanged. Both receptor examples agree with the Chlamydomonas reinhardtii identifier in this record. |
| qc | passed | True | traitmech:000588 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000588 | All 127 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000588 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000588 | Only the node and edge counts for phototaxis changed. The priority action is unchanged. Both versions propose the same 20 pH and salinity combinations and fail the same two assertions. |

## Scientific And Domain Assessments

### Which observation counts as phototaxis?

identity: supported. Targets: traitmech:000588.

A bias in swimming headings toward or away from light meets the definition. A change in speed or a brief backward response alone cannot establish the direction of travel.

### What do the first three edges establish?

graph: supported. Targets: traitmech:000588.

Either receptor supports reorientation in CC125 under the reported conditions. A rise in ChR2 abundance when ChR1 is absent limits inference about the role of ChR2 in the parental strain. The edge to the trait refers to directed swimming.

### How does pigment synthesis enter the graph?

graph: supported. Targets: traitmech:000588.

Edges four and five link pigment synthesis to formation of a visible spot and identify the organelle as the product. The low-pigment phenotype and rescue support the sequence. The data do not isolate the contribution of each pigment or resolve how individual layers form.

### What supports an effect of the eyespot on direction?

graph: supported. Targets: traitmech:000588.

Edges six and seven distinguish participation of the organelle from the contribution of its formation to the pattern in wild type. The direction of travel returned with the rescue. Reversal in three other strains argues against attributing the result solely to the phytoene synthase allele.

### How should the sign be interpreted?

quantity: supported. Targets: traitmech:000588.

The mean cosine is a population statistic. A zero average could reflect equal numbers heading in opposite directions. Figure 2 reports 20 to 30 cells per condition and Figure 4 reports 24 to 56. The graph does not assign individual headings from a population scattering trace.

### Does the observed focusing demonstrate receptor shielding?

evidence: supported. Targets: traitmech:000588.

Both the wild type and the mutant focused light. The comparison does not measure illumination at the receptor. The graph therefore leaves shielding as a proposed explanation in its scope notes.

### Do the identifiers distinguish organelle, process and protein?

grounding: supported. Targets: traitmech:000588.

The two new GO identifiers separate biosynthesis from the eyespot. The two reference proteins match taxon 3055 and retain their distinct reviewed labels. Neither partial structure identifies the native optical path.

### Can a reader trace the evidence?

provenance: supported. Targets: traitmech:000588.

The new and retained excerpts match the archived representations. The original labels vary in two places. The source record identifies these variants and uses Table 1 and the rescue paragraph for strain names. The generated page preserves all evidence entries.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/phototaxis.yaml; Definition and graph phototaxis_algal_channelrhodopsins | supports | The trait requires directed movement relative to a light source. The algal graph now distinguishes the ability to reorient from the sign of the directional response. |
| previous | reviews/structured/20261220T091911Z-phototaxis-algal-receptors/review.yaml; Scope and limits of the CC125 receptor comparison | context_only | The previous review recognized contributions from both receptors and left the intermediate motor signals unresolved. |
| receptors | https://doi.org/10.1038/s41467-022-35018-6; Results and captions for Figures 3 and 4 | supports | In the CC125 background, retaining either receptor supported reorientation. The group lacking both did not respond. Loss of ChR1 increased the abundance of ChR2. |
| background | https://doi.org/10.1073/pnas.1525538113; Table 1, wild type and CC125 entries | supports | The wild type was a progeny of CC124 and CC125 without the agg1 mutation. Its directional responses belong to this comparison. |
| rescue | https://doi.org/10.1073/pnas.1525538113; Results on the lts1-211 phenotype and rescue, Figures 2D–E and 3 | supports | The phytoene synthase mutant contained less beta-carotene and lutein. Most cells lacked a visible spot. The rescue restored normal pigment levels, visible eyespots and swimming direction together. |
| heading | https://doi.org/10.1073/pnas.1525538113; Results on sign reversal and the Figure 2B–C caption | supports | The authors grouped headings in twelve sectors and reported the mean cosine. The mutant favored the source after scavenger treatment and moved away after oxidant treatment. The wild type and rescue showed the opposite pattern. |
| other-mutants | https://doi.org/10.1073/pnas.1525538113; Figure 4 caption and associated Results and Discussion | supports | Three other strains with eyespot defects showed the reversed pattern after redox treatment. Under some other conditions these strains responded weakly or did not orient. |
| motility | https://doi.org/10.1073/pnas.1525538113; Results referring to Figures S2 and S3 | supports | The authors reported no significant difference in swimming speed or beat frequency between lts1-211 and wild type. Under weak illumination without the reagents they did not detect significant orientation in lts1-211. |
| optics | https://doi.org/10.1073/pnas.1525538113; Figures 5 and 6 captions and the accompanying Results | supports | The text describes far-side focusing and formation of an image in both strains. Figure 6 proposes that the pigment layers shield the receptors from the focused light. |
| occurrences | research/phototaxis-eyespot-sign-sources-2026-12-27.json; Evidence locations, source identities and comparison of strains | supports | The seven new excerpts trace to a single article. The archived full text and PubMed entry represent the same publication. The source record also identifies the five retained excerpts in the algal graph. |
| chr-one | UniProtKB:Q93WP2; Entry 109, sequence 1, organism and 3UG9 cross-reference | supports | The 712-residue reference belongs to taxon 3055. The X-ray entry maps only residues 24–245. The structural citation describes a chimera. |
| chr-two | UniProtKB:Q8RUT8; Entry 121, sequence 1, organism and 6EID cross-reference | supports | The 737-residue reference belongs to taxon 3055. The cross-reference maps residues 1–315 to the two chains of the structure. |
| go | GO; Pinned GO terms GO:0016117 and GO:1990413 | supports | The first term denotes carotenoid biosynthesis and the second the eyespot apparatus. The assembly process remains distinct from the organelle. |
| ro | RO; Pinned RO terms RO:0002411 and RO:0002234 | supports | The upstream relation connects processes. The output relation connects the formation process to the organelle. |
| render | pages/traits/physiology/phototaxis.html; Algal graph and its evidence list | supports | The embedded graph preserves both receptor entries. The rendered evidence includes all seven edges and the limits on interpretation of direction. |

## Limits And Additional Notes

- This review used the archived article text and captions. The linked images were outside this reading. No primary measurements were digitized.
- The studies involve different backgrounds and readouts. The redox comparisons do not determine the sign of each CC125 trajectory.
- The authors propose receptor shielding. The intervening optical and motor steps remain unresolved.
- The offline product check skipped 122 entries without adapters. The optional priority suite has two failures reproduced on the parent commit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T232651Z-eyespot-and-swimming-direction
kind: record
repository: CultureBotAI/TraitMech
title: How the eyespot affects the direction of phototaxis in Chlamydomonas
started_at: '2026-12-27T23:16:46Z'
finished_at: '2026-12-27T23:26:51Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the source text, checked the record against
    the source extracts using a second parser and verified the committed inputs and
    rendered page.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The rescue restored pigment levels, the visible eyespot and the wild-type
  response together. Three other eyespot mutants showed the reverse directional bias
  after redox treatment. The graph keeps the observed focusing of light separate from
  the proposed shielding of receptors.
scope:
  description: Review all seven nodes and seven edges of phototaxis_algal_channelrhodopsins,
    including the two reference proteins and four new relationships.
  selection: The earlier graph covered reorientation. Its cited source for direction
    also reports comparisons of eyespot formation and the sign of swimming responses.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000588
  exclusions:
  - target: phototaxis_tax1_phosphotransfer_orientation
    reason: The separate cyanobacterial graph is unchanged. This review checked preservation
      of its record and rendered graph.
source:
  git_revision: 7fb865a831a8b6aa843abc990c20bebd425f1793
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
    sha256: 98b4231760d9a04ba6b5730a2289a873f1a1d5ec9af3b7bcb784cd0b8f6c2bff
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
    sha256: 9a9a498f41ba893512e9f48f5f3c9082dfb18e465898b94950c95650af0317fe
    role: context
  - path: data/traits/physiology/phototaxis.yaml
    sha256: 1e9dde7cdc3d577024b35ece7acc6af79f08cfc7aa78ab5e62cd3cdeb24e719f
    role: target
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
  - path: history/records/phototaxis/2026-10-04T052318Z-codex-f6ccac.yaml
    sha256: 988e77bcb17cedf6c37f43e9e65a288bd897cd899949526a00caed0cd9c8fc09
    role: context
  - path: history/records/phototaxis/2026-12-10T120459Z-claude-code-3caabe.yaml
    sha256: 73523d1397f3067d53d8d551e022b1e47b5cd793d59b2b0a8e78a68156daf36e
    role: context
  - path: history/records/phototaxis/2026-12-10T120545Z-codex-3c9899.yaml
    sha256: e9fa974bd5c533b518e845e2dd31e21acf092500dc51c00890d79bac2806f91f
    role: context
  - path: history/records/phototaxis/2026-12-20T081704Z-codex-0ee7ac.yaml
    sha256: 19a270caaa2eeb038bb4296b418e32bcdef236a2a4187f5ea9c82ba157d96fa9
    role: context
  - path: history/records/phototaxis/2026-12-27T232035Z-codex-5c0473.yaml
    sha256: 847170b08efe89cf5aae5ee4ec34825280775e7460b583b136e2421ea4c6fef9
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
    sha256: 2f9b2a29a3ab47e6376400a26b00a7aa34254289099da1594c6ccb206faec466
    role: context
  - path: pages/category/ecology.html
    sha256: 9607589431c536692c78998d70f0851eb322675f4bc02e42013af539e5f7dd80
    role: context
  - path: pages/category/environment.html
    sha256: f2c35a6672a5b19ce1a6d11d1f3265c4946ecd6bd813d83c7febdd064aa03051
    role: context
  - path: pages/category/genomics.html
    sha256: 936c99ad28a7de5e031c8ec6a48380f1a04ddf60fd92a81c4f0aa8ed69a5f35d
    role: context
  - path: pages/category/metabolism.html
    sha256: fab6eebfbe443ae76faef2e5acdda8176b8c149f9c011fd433aaf3a08ce50e9d
    role: context
  - path: pages/category/morphology.html
    sha256: d6a118786bf5a4e2811dcaab68a9465246f030282a0037ff6c3ff65573b82d63
    role: context
  - path: pages/category/observation.html
    sha256: 3102e710105d04222f4c91071dc18611404a094317b993e27980ef304c5ba8c3
    role: context
  - path: pages/category/other.html
    sha256: 342c9f946b3266fcdbd0af12c0082178dad5688209b198b87f7d5a3d166cdfda
    role: context
  - path: pages/category/physiology.html
    sha256: 672d2cd83177437fbd9cb727bf34a873ffbac785db51f4fd90ecf9add5552df4
    role: context
  - path: pages/category/quantitative_property.html
    sha256: cbf799235f79971ca3fa4ff0a12342c4e8447ff8ca7e1e8b65bee927cd6c9c59
    role: context
  - path: pages/category/upper.html
    sha256: 97b73b52f84a3a395ff1f695cddd7349f27daa24f724f4d560737f51484548b8
    role: context
  - path: pages/data/traits.json
    sha256: 7746ec0ae1708af6ad3aaee21489195c80e0ab6e4198fa32de332973ab3d9bcd
    role: context
  - path: pages/graph.html
    sha256: 0f87d3759b1b69fb80b89c46beaefd8d45adbd5b15d73b815a3cd3807296d6f1
    role: context
  - path: pages/index.html
    sha256: c61e58f6432fe617a9cf3f95e9c971907f71730be17eea886ec812afa1baf849
    role: context
  - path: pages/map.html
    sha256: 4cff37e6d524633f95685e883480795136c3077a3d8ca725e3f919c1752f564e
    role: context
  - path: pages/sequence-map.html
    sha256: 870b5409366cdd5759c7d6eed6a71e31b27530c432ac971c01e389084ed958dc
    role: context
  - path: pages/traits/physiology/phototaxis.html
    sha256: 3191f1baa5cb998570300026f0c91f340e615ebf4ebebf218ff8a008f29448e8
    role: context
  - path: pages/umap.html
    sha256: 7ed386b9f55bfff39331273d0cfb9fc131c5c3a5d9ca30e4bde6fe9f2d92ab85
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: e0e644f8b402a26f1a3469ea237a9b56298c28c060d9f8837fc0d402c09d5314
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 235f33aecb1781c1b93b58ed0f76b1960631113e97ff4ef64b1d030f74f38272
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 437748489b542bd80291fc6505a7e0a56c73803bde820c793e832f1ef72f769b
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 50c5a1f378050f85616c716c7d8f5ffe563d02bc129d8e683800d5bfa90f907f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/phototaxis-causal-curation-2026-12-10.md
    sha256: 1082f855482d232fb461d1144cff427c604b3bf3d579b8f79426d0cd8ad8b8da
    role: context
  - path: research/phototaxis-causal-research-2026-12-20.md
    sha256: 92c4c57afc9b8801441f1adf6acabbbf003ccfe6cfe5e0da735580fba0ef397b
    role: context
  - path: research/phototaxis-causal-sources-2026-12-10.json
    sha256: ade99d9e584f1e1258380a5ffd5fd274418df82c6c7b2c8495a97f6638203ce4
    role: context
  - path: research/phototaxis-causal-sources-2026-12-20.json
    sha256: 05b029694d7a4174551f5f987ff9d36321c25ee07a083b3ecc06dc87a25a4d42
    role: context
  - path: research/phototaxis-eyespot-sign-research-2026-12-27.md
    sha256: 203b5794afc7593827e90e26d7a1110d1c6f88b2e00b92e4db8ddbcf3ce44f1d
    role: context
  - path: research/phototaxis-eyespot-sign-sources-2026-12-27.json
    sha256: 642c390ae124bfd014461ec4ffa28b7105995f764a9234907d97ae6d6030869c
    role: context
  - path: reviews/structured/20261210T122524Z-phototaxis-causal-graph/review.md
    sha256: c1d16363893852b0c11ecd4f34933047a540cb220743e33795127f87ca156db6
    role: context
  - path: reviews/structured/20261210T122524Z-phototaxis-causal-graph/review.yaml
    sha256: 6bc3c806e29b12db7b0fbef34e1f69f3d36d4938795614d0da077dbe99be094e
    role: context
  - path: reviews/structured/20261210T173235Z-process-regulation-grounding-followup/review.yaml
    sha256: dfcd11654e8d12ad4d4e9bff90465b37977a0edd4509f5d26753ba278b491511
    role: context
  - path: reviews/structured/20261220T091911Z-phototaxis-algal-receptors/review.md
    sha256: 7e9b2c17bf2c483bf07be1164dc5891ad56c47e2d2d59cadffa61dfdff5e4c0c
    role: context
  - path: reviews/structured/20261220T091911Z-phototaxis-algal-receptors/review.yaml
    sha256: f3b2a696179a64eebfa286d454f2cf5e20f40d97418dc1f32e870643500714dc
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_phototaxis_trait.py
    sha256: c13aa0a8d85f43fc8b20a44b38e7b92255e236b3c1e0d595e4c8f2439b7e5fd7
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
  - path: tests/test_add_phototaxis_trait.py
    sha256: 5fdcc98e13a847ec95873394dad5999f8c9b2b2bcaad8c0155d4d294418d0d43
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
  target_id: traitmech:000588
  path: data/traits/physiology/phototaxis.yaml
  label: phototaxis
  ownership_note: Assess evidence for optical focusing, eyespot pigmentation and the
    sign of phototaxis in Chlamydomonas. Separate direct observation from the proposed
    optical explanation and from the CC125 receptor comparison.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses.
  target_ids:
  - traitmech:000588
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The exported discussion data is unchanged.
  target_ids:
  - traitmech:000588
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000588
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
  - traitmech:000588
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
  - traitmech:000588
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000588
  command: just validate data/traits/physiology/phototaxis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000588
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 396 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000588
  command: uv run --offline pytest -q --tb=short tests/test_add_phototaxis_trait.py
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
  - traitmech:000588
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000588
  command: just validate-strict data/traits/physiology/phototaxis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 981 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000588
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
  - traitmech:000588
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
  - traitmech:000588
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Seven new excerpts matched exactly with two HTML parsers. All five retained
    excerpts from the algal edges and protein evidence matched local XML. Constructed
    cosine checks confirmed the direction convention and the possibility of cancellation.
  target_ids:
  - traitmech:000588
  command: Compare retained and new excerpts with local primary sources and independently
    parse the article
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All seven nodes form one component. All seven edges, their excerpts and
    two protein examples appear in the generated page. The Tax1 graph is unchanged.
    The check covered the embedded graph and HTML, without operating the interactive
    client.
  target_ids:
  - traitmech:000588
  command: Compare the rendered graphs and read every evidence entry in the algal
    graph
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 981 examples resolve. The 88 label differences elsewhere are unchanged.
    Both receptor examples agree with the Chlamydomonas reinhardtii identifier in
    this record.
  target_ids:
  - traitmech:000588
  command: Resolve the complete example list against the pinned local taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000588
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 127 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000588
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
  - traitmech:000588
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the node and edge counts for phototaxis changed. The priority action
    is unchanged. Both versions propose the same 20 pH and salinity combinations and
    fail the same two assertions.
  target_ids:
  - traitmech:000588
  command: Compare the two priority tables and run the two failed assertions on both
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/phototaxis.yaml
  locator: Definition and graph phototaxis_algal_channelrhodopsins
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: The trait requires directed movement relative to a light source. The algal
    graph now distinguishes the ability to reorient from the sign of the directional
    response.
  snapshot_sha256: 1e9dde7cdc3d577024b35ece7acc6af79f08cfc7aa78ab5e62cd3cdeb24e719f
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261220T091911Z-phototaxis-algal-receptors/review.yaml
  locator: Scope and limits of the CC125 receptor comparison
  accessed_at: '2026-12-27T23:26:51Z'
  support: context_only
  summary: The previous review recognized contributions from both receptors and left
    the intermediate motor signals unresolved.
  snapshot_sha256: f3b2a696179a64eebfa286d454f2cf5e20f40d97418dc1f32e870643500714dc
- evidence_id: receptors
  kind: primary_source
  reference: https://doi.org/10.1038/s41467-022-35018-6
  locator: Results and captions for Figures 3 and 4
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: In the CC125 background, retaining either receptor supported reorientation.
    The group lacking both did not respond. Loss of ChR1 increased the abundance of
    ChR2.
  snapshot_sha256: 56263da980055e05151a59a0d765c402f7576ddb3df4a9375c22e2592fb6c06b
- evidence_id: background
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1525538113
  locator: Table 1, wild type and CC125 entries
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: The wild type was a progeny of CC124 and CC125 without the agg1 mutation.
    Its directional responses belong to this comparison.
  snapshot_sha256: 48b82ad034976da49df1eff86a039af217def6e3872b66d32848362fb9629e38
- evidence_id: rescue
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1525538113
  locator: Results on the lts1-211 phenotype and rescue, Figures 2D–E and 3
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: The phytoene synthase mutant contained less beta-carotene and lutein. Most
    cells lacked a visible spot. The rescue restored normal pigment levels, visible
    eyespots and swimming direction together.
  snapshot_sha256: 48b82ad034976da49df1eff86a039af217def6e3872b66d32848362fb9629e38
- evidence_id: heading
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1525538113
  locator: Results on sign reversal and the Figure 2B–C caption
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: The authors grouped headings in twelve sectors and reported the mean cosine.
    The mutant favored the source after scavenger treatment and moved away after oxidant
    treatment. The wild type and rescue showed the opposite pattern.
  snapshot_sha256: 48b82ad034976da49df1eff86a039af217def6e3872b66d32848362fb9629e38
- evidence_id: other-mutants
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1525538113
  locator: Figure 4 caption and associated Results and Discussion
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: Three other strains with eyespot defects showed the reversed pattern after
    redox treatment. Under some other conditions these strains responded weakly or
    did not orient.
  snapshot_sha256: 48b82ad034976da49df1eff86a039af217def6e3872b66d32848362fb9629e38
- evidence_id: motility
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1525538113
  locator: Results referring to Figures S2 and S3
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: The authors reported no significant difference in swimming speed or beat
    frequency between lts1-211 and wild type. Under weak illumination without the
    reagents they did not detect significant orientation in lts1-211.
  snapshot_sha256: 48b82ad034976da49df1eff86a039af217def6e3872b66d32848362fb9629e38
- evidence_id: optics
  kind: primary_source
  reference: https://doi.org/10.1073/pnas.1525538113
  locator: Figures 5 and 6 captions and the accompanying Results
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: The text describes far-side focusing and formation of an image in both
    strains. Figure 6 proposes that the pigment layers shield the receptors from the
    focused light.
  snapshot_sha256: 48b82ad034976da49df1eff86a039af217def6e3872b66d32848362fb9629e38
- evidence_id: occurrences
  kind: record_content
  reference: research/phototaxis-eyespot-sign-sources-2026-12-27.json
  locator: Evidence locations, source identities and comparison of strains
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: The seven new excerpts trace to a single article. The archived full text
    and PubMed entry represent the same publication. The source record also identifies
    the five retained excerpts in the algal graph.
  snapshot_sha256: 642c390ae124bfd014461ec4ffa28b7105995f764a9234907d97ae6d6030869c
- evidence_id: chr-one
  kind: database
  reference: UniProtKB:Q93WP2
  locator: Entry 109, sequence 1, organism and 3UG9 cross-reference
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: The 712-residue reference belongs to taxon 3055. The X-ray entry maps only
    residues 24–245. The structural citation describes a chimera.
  snapshot_sha256: d2121fc4afaa52e464bf8c14784ae46f5124eb60907003f21525ae150d90009e
- evidence_id: chr-two
  kind: database
  reference: UniProtKB:Q8RUT8
  locator: Entry 121, sequence 1, organism and 6EID cross-reference
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: The 737-residue reference belongs to taxon 3055. The cross-reference maps
    residues 1–315 to the two chains of the structure.
  snapshot_sha256: 7307f9683f0e9a5c5e49bc3689bdf62811572095f11bf46a2a6375a5fb8cc121
- evidence_id: go
  kind: database
  reference: GO
  locator: Pinned GO terms GO:0016117 and GO:1990413
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: The first term denotes carotenoid biosynthesis and the second the eyespot
    apparatus. The assembly process remains distinct from the organelle.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: ro
  kind: database
  reference: RO
  locator: Pinned RO terms RO:0002411 and RO:0002234
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: The upstream relation connects processes. The output relation connects
    the formation process to the organelle.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: render
  kind: record_content
  reference: pages/traits/physiology/phototaxis.html
  locator: Algal graph and its evidence list
  accessed_at: '2026-12-27T23:26:51Z'
  support: supports
  summary: The embedded graph preserves both receptor entries. The rendered evidence
    includes all seven edges and the limits on interpretation of direction.
  snapshot_sha256: 3191f1baa5cb998570300026f0c91f340e615ebf4ebebf218ff8a008f29448e8
assessments:
- assessment_id: identity
  area: identity
  topic: Which observation counts as phototaxis?
  outcome: supported
  summary: A bias in swimming headings toward or away from light meets the definition.
    A change in speed or a brief backward response alone cannot establish the direction
    of travel.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - record
  - heading
  - motility
- assessment_id: receptor
  area: graph
  topic: What do the first three edges establish?
  outcome: supported
  summary: Either receptor supports reorientation in CC125 under the reported conditions.
    A rise in ChR2 abundance when ChR1 is absent limits inference about the role of
    ChR2 in the parental strain. The edge to the trait refers to directed swimming.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - record
  - previous
  - receptors
  - background
- assessment_id: assembly
  area: graph
  topic: How does pigment synthesis enter the graph?
  outcome: supported
  summary: Edges four and five link pigment synthesis to formation of a visible spot
    and identify the organelle as the product. The low-pigment phenotype and rescue
    support the sequence. The data do not isolate the contribution of each pigment
    or resolve how individual layers form.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - record
  - rescue
  - go
  - ro
- assessment_id: direction
  area: graph
  topic: What supports an effect of the eyespot on direction?
  outcome: supported
  summary: Edges six and seven distinguish participation of the organelle from the
    contribution of its formation to the pattern in wild type. The direction of travel
    returned with the rescue. Reversal in three other strains argues against attributing
    the result solely to the phytoene synthase allele.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - heading
  - rescue
  - other-mutants
  - motility
- assessment_id: index
  area: quantity
  topic: How should the sign be interpreted?
  outcome: supported
  summary: The mean cosine is a population statistic. A zero average could reflect
    equal numbers heading in opposite directions. Figure 2 reports 20 to 30 cells
    per condition and Figure 4 reports 24 to 56. The graph does not assign individual
    headings from a population scattering trace.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - heading
  - other-mutants
  - receptors
- assessment_id: optical
  area: evidence
  topic: Does the observed focusing demonstrate receptor shielding?
  outcome: supported
  summary: Both the wild type and the mutant focused light. The comparison does not
    measure illumination at the receptor. The graph therefore leaves shielding as
    a proposed explanation in its scope notes.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - optics
  - record
- assessment_id: grounding
  area: grounding
  topic: Do the identifiers distinguish organelle, process and protein?
  outcome: supported
  summary: The two new GO identifiers separate biosynthesis from the eyespot. The
    two reference proteins match taxon 3055 and retain their distinct reviewed labels.
    Neither partial structure identifies the native optical path.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - go
  - ro
  - chr-one
  - chr-two
  - record
- assessment_id: source
  area: provenance
  topic: Can a reader trace the evidence?
  outcome: supported
  summary: The new and retained excerpts match the archived representations. The original
    labels vary in two places. The source record identifies these variants and uses
    Table 1 and the rescue paragraph for strain names. The generated page preserves
    all evidence entries.
  target_ids:
  - traitmech:000588
  evidence_ids:
  - background
  - occurrences
  - render
findings: []
actions: []
links:
- research/phototaxis-eyespot-sign-sources-2026-12-27.json
- research/phototaxis-eyespot-sign-research-2026-12-27.md
- history/records/phototaxis/2026-12-27T232035Z-codex-5c0473.yaml
- research/phototaxis-causal-sources-2026-12-20.json
- research/phototaxis-causal-sources-2026-12-10.json
- reviews/structured/20261220T091911Z-phototaxis-algal-receptors/review.yaml
- research/phototaxis-causal-curation-2026-12-10.md
- research/phototaxis-causal-research-2026-12-20.md
limitations:
- This review used the archived article text and captions. The linked images were
  outside this reading. No primary measurements were digitized.
- The studies involve different backgrounds and readouts. The redox comparisons do
  not determine the sign of each CC125 trajectory.
- The authors propose receptor shielding. The intervening optical and motor steps
  remain unresolved.
- The offline product check skipped 122 entries without adapters. The optional priority
  suite has two failures reproduced on the parent commit.
tags:
- microbiology
- phototaxis
- eyespot
```
