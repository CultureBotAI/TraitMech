# How does PleD activity relate to developmental flagellar ejection?

- Review: 20261227T221745Z-pled-output-and-release
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T22:08:25Z
- Finished UTC: 2026-12-27T22:17:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The graph now accounts for GTP use, stimulation of PleD by phosphorylation and inhibition by c-di-GMP in vitro. The genetic and structural observations support a role in developmental release. The effect of the messenger on release remains inferred.

## Scope And Provenance

Review the seven nodes and eight edges of the developmental ejection graph, its exemplar, and the distinction between release and inward movement.

Selection: Inspection of the graphless internalization record raised the question of which rings remain together. The related ejection graph lacked the substrate, stimulation and feedback supported by its cited paper.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f0e364d08277a61204a5609375bff3dbc6bf4d56.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000732 | data/traits/physiology/bacterial_polar_flagellar_ejection.yaml | maintained | bacterial polar flagellar ejection |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000732 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000732 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000732 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000732 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000732 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000732 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000732 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000732 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000732 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000732 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000732 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000732 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000732 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000732 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000732 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000732 | The exported discussion data is unchanged. |
| validate history | passed | True | traitmech:000732 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000732 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000732 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000732 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000732 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000732 | All 406 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000732 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000732 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000732 | All 981 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000732 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000732 | The closed schema rejected missing subject, predicate and reference fields and an invalid scope value. The candidate passed protein coverage, connectivity, predicate, anchor and excerpt checks. |
| source check | passed | True | traitmech:000732 | Both text checks matched the eleven passages. The raw PDF extraction joined four word boundaries on page 383. I checked the page visually and restored those spaces for the second comparison. The plotted control and stimulated bars give a relative height near 2.6 across three thresholds. |
| rendered | passed | True | traitmech:000732 | Seven nodes form one component. The display and its evidence rows include all eight edges. The only reciprocal pair connects the cyclase and its product. |
| taxonomy | passed | True | traitmech:000732 | The local database has the recorded file identity and ontology version. All 981 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000732 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000732 | All 107 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000732 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000732 | The ejection record alone changed priority. It has eight edges, above the threshold of six for a thin graph. The same two assertions failed on the preceding revision, which also recommended combining 20 pH and salinity records. |

## Scientific And Domain Assessments

### What is the biological example?

identity: supported. Targets: traitmech:000732.

NA1000 is the laboratory wild type in Figure 4A. The graph makes a claim about developmental release in Caulobacter. It leaves release during nutrient limitation in other bacteria outside that claim.

### Does the reference identify the catalyst?

grounding: supported. Targets: traitmech:000732.

B8GZM2 anchors the PleD example. The residue term GO:0018217 describes the modification. The activity GO:0052621 and the reference share RHEA:24898. CHEBI:37565 and CHEBI:58805 denote the two nucleotide ion forms in that annotation. They do not report measured intracellular charge.

### Does phosphorylation initiate all PleD activity?

graph: supported. Targets: traitmech:000732.

The basal rate persists in the absence of a phosphodonor and with D53N. The added edge states a positive effect on activity and allows basal catalysis.

### What supports GTP use and feedback?

evidence: supported. Targets: traitmech:000732.

Purified enzyme, the no-protein controls and the product spectrum jointly support conversion. The separate inhibition experiment supports the reverse regulatory edge. The graph assigns neither a particular binding site nor a cellular timing function to that feedback.

### How should the conflicting caption be read?

consistency: supported. Targets: traitmech:000732.

The panel key and the Results independently identify the restored control as D within the same paper. The edge records the conflicting reference to C. The qualitative comparison remains interpretable without assigning a numerical release rate.

### Is the connection from c-di-GMP to release direct?

graph: supported. Targets: traitmech:000732.

Two papers link the same output motif to enzymatic output and to retained flagella. That comparison supports a model in which c-di-GMP contributes to ejection. Neither study isolates the signal as the sole cause. The edge states this inference explicitly.

### What does the residual structure establish?

graph: supported. Targets: traitmech:000732.

Paired rings on stalks and qualitative flagellar retention in the mutant support developmental ejection. The plug label is clear. Its identity and the site of separation remain open in that experiment. The separate rings in the internalization report do not establish the force responsible for withdrawal.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/bacterial_polar_flagellar_ejection.yaml; Definition, example and the PleD graph | supports | The record defines release of polar flagellar structures at the base. The graph addresses a developmental instance of that phenotype. It distinguishes the response regulator from its catalytic function. |
| substrate | https://doi.org/10.1101/gad.289504; Paul et al., Figure 5B and C | supports | In the four lanes with purified PleD the product spot becomes more prominent. The four control lanes without protein lack that spot. The mass spectrum labels its main peak at m/z 689. |
| activity | https://doi.org/10.1101/gad.289504; Paul et al., Figure 7A and B | supports | The relative rate rises to about 2.6 times control with DivJ and ATP together. D53N retains basal activity. The two GGDEF motif variants meet the baseline. Panel B uses different conditions and a logarithmic scale. |
| transfer | https://doi.org/10.1101/gad.289504; Paul et al., text accompanying Figure 2 and caption | supports | The D53N comparison supports an acceptor role for Asp53. The authors describe loss of donor label and weak detection of phosphorylated PleD. The comparison does not establish the fraction of PleD phosphorylated in a native cell. |
| feedback | https://doi.org/10.1101/gad.289504; Paul et al., Results on product inhibition and Figure 6A caption | supports | Added c-di-GMP inhibited formation of the labelled product. The comparison with ATP and the substrate establishes inhibition under the assay conditions. It leaves the binding site unresolved. |
| retention | https://doi.org/10.1046/j.1365-2958.1999.01358.x; Aldridge and Jenal, pages 382–383 and Figure 4 | supports | The panel key identifies NA1000 in A, the output motif deletion in B, C, E and F and the restored copy in D. Page 383 agrees with D for restoration. The last sentence of the caption points to C and conflicts with both the key and text. |
| counts | https://doi.org/10.1016/j.jmb.2021.167004; Kaplan et al. (2021), Table 1 and Results | supports | Stalked poles account for 17 of 35 remnants in the wild type. Two of three remnants across the mutant samples occur at stalked poles. The other came from a lysed cell. The authors report numbers of stalks and tomograms separately. |
| relic | https://doi.org/10.1016/j.jmb.2021.167004; Kaplan et al. (2021), Figure 1C–J | supports | The panel labels distinguish a basal body, paired P and L rings on or near a stalk and a plug in the average. The plug label marks a structure without establishing its molecular identity. |
| mutant | https://doi.org/10.1016/j.jmb.2021.167004; Kaplan et al. (2021), Figure 2 | supports | Panel A shows a flagellum on a stalk, B a basal body and C a remnant. Panel D combines views of one lysed cell at two depths. |
| withdrawal | https://doi.org/10.1038/s41564-023-01401-2; Kaplan et al. (2023), Results on attachment and Discussion on the proposed mechanism | supports | The P ring and rod accompany the displaced motor. The L ring still surrounds the filament at the junction with the sheath. A role for membrane incorporation in driving inward movement is proposed. |
| match | research/bacterial_polar_flagellar_ejection-output-sources-2026-12-27.json; Reaction, residue and reference entry comparison | supports | The NA1000 reference B8GZM2 cites PMID 15075296 at Asp53 and in its catalytic reaction. Its amino acid sequence matches that of CB15 entry Q9A5I5. The two source strains retain distinct taxon identifiers. |
| scope | data/traits/physiology/bacterial_flagellar_filament_internalization.yaml; Bacterial flagellar filament internalization | context_only | A filament inside the periplasm of its own cell has a different fate from one released externally. The record remains unchanged. |

## Limits And Additional Notes

- The activity ratio is an approximate reading of one published graph. Varying the image threshold does not add biological replicates. Figures 2 and 6 of Paul et al. were checked through text and captions.
- The supplementary methods and Figure S1 of the 2021 study were outside this check. The 2023 comparison used archived text. No individual flagellum was followed through the proposed sequence here.
- The local library catalog matched the B8GZM2 object by digest. The remaining archived files matched earlier manifests. No source acquisition or registration occurred.
- The local product validator skipped 122 entries without adapters. Two optional priority assertions fail on both revisions for the same 20 pH and salinity recommendations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T221745Z-pled-output-and-release
kind: record
repository: CultureBotAI/TraitMech
title: How does PleD activity relate to developmental flagellar ejection?
started_at: '2026-12-27T22:08:25Z'
finished_at: '2026-12-27T22:17:45Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the article text, panel keys and original
    images, rechecked the eleven edge excerpts and verified the rendered graph against
    the committed record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The graph now accounts for GTP use, stimulation of PleD by phosphorylation
  and inhibition by c-di-GMP in vitro. The genetic and structural observations support
  a role in developmental release. The effect of the messenger on release remains
  inferred.
scope:
  description: Review the seven nodes and eight edges of the developmental ejection
    graph, its exemplar, and the distinction between release and inward movement.
  selection: Inspection of the graphless internalization record raised the question
    of which rings remain together. The related ejection graph lacked the substrate,
    stimulation and feedback supported by its cited paper.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000732
  exclusions:
  - target: Bacterial flagellar filament internalization
    reason: The second record supplies a comparison of structural endpoints. Establishing
      the force for withdrawal requires its own evidence.
source:
  git_revision: f0e364d08277a61204a5609375bff3dbc6bf4d56
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: bb2264e48efe32de7ad3ca61e44543c41dba661caec1a794ddd12631913176af
    role: context
  - path: app/dashboard/priority.json
    sha256: a69882a50ed7eb61aadc139fcc5ff3f175c5c4860f7c027bb159f8527d744627
    role: context
  - path: app/discussions/data.js
    sha256: 3eae2c2e93a7211469380ef6fec854075aa6eb71938bc6b194c104414adc9d5c
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 121436ee4c0c83c0461e7c59369d57d3c2472445962d239488dadf3f56ab1879
    role: context
  - path: data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
    sha256: b791a9c4800987bb45df8a908dec4bb9e45f3ed8cdbb6f16a45ec0758c6cfddf
    role: context
  - path: data/traits/physiology/bacterial_polar_flagellar_ejection.yaml
    sha256: dd55b722b1a076f3ddbe0b49e2cf25a85b88a7f4d7e1342fb33ecca3af514627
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
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/records/bacterial_polar_flagellar_ejection/2026-10-15T114344Z-codex-e46fbc.yaml
    sha256: 6ad09d60b79e4b1543dff6e76991415cfeba29a4293d96e0c63c403c74a5fbde
    role: context
  - path: history/records/bacterial_polar_flagellar_ejection/2026-10-15T131000Z-codex-7431f4.yaml
    sha256: dfa722dc4e1428ded3987af6b636f23680a23fede820f2c4c63c6bfe743d4398
    role: context
  - path: history/records/bacterial_polar_flagellar_ejection/2026-12-15T011659Z-codex-da9703.yaml
    sha256: 6decbc7db4ff7c1f88e87210f257e22e5d97f2569f8c425b82fa5964cbf8eee3
    role: context
  - path: history/records/bacterial_polar_flagellar_ejection/2026-12-27T221119Z-codex-ec8452.yaml
    sha256: 0f4f21161f5a752f3bbe1b24237601e1495a3ece0a07a1823d043c6c4d861adb
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: fabb18388cb222e35b06fcf99afe9b2535fc3cb5d581f98bc290159c5c5b98e0
    role: context
  - path: pages/category/ecology.html
    sha256: 5ccb6fdee1c0ca3b54a1a921f04396b1d829752843dfe9337f2e847700214510
    role: context
  - path: pages/category/environment.html
    sha256: 5df08d99e531d244c354862ba50fd0b1cd5670fdae6b4ecf0d6ff2a6d66bde6a
    role: context
  - path: pages/category/genomics.html
    sha256: 1085432d1abddd144be71fe636fb78a7074aaeb2fcbea719a9033fd4f54383c0
    role: context
  - path: pages/category/metabolism.html
    sha256: dc622e94501be39fd99db986269a160e069ebce1f72c57e46e640c666e233217
    role: context
  - path: pages/category/morphology.html
    sha256: efc35cbf4f4ac761c89f7dec704b47302de52f9999b6d74ebef86e8beb72f404
    role: context
  - path: pages/category/observation.html
    sha256: 871d938d26dd434b2c8591132240d215b134d14c544d5084c7470d04e497e96f
    role: context
  - path: pages/category/other.html
    sha256: 1a34d4d1922a882cf9848391939b7a0a43eebca37dd11e9af37079ed22ed06cb
    role: context
  - path: pages/category/physiology.html
    sha256: cb7c0fb6940fd3c695a033e339ea28c7514cd974560b59ee88af7a620c36527b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: af057dbfba715630abe9d8f6fdf4d03e119c4d2b892030e58beb6f3199b485eb
    role: context
  - path: pages/category/upper.html
    sha256: 74c2b2985b21e4a3184a91cf495ae84ee5ba49b2fa996adac3250b00afad80ae
    role: context
  - path: pages/data/traits.json
    sha256: 910362ecb5933704ffc9a9bcd3943c1ed7ed3ede8e56110d6e14822033cbe4bc
    role: context
  - path: pages/graph.html
    sha256: a40a998511470601b0bfb733429168b9ee28d4c439f3b6058798179d81e612e7
    role: context
  - path: pages/index.html
    sha256: 5be2485349e34ecbe1e70ec4603a8c46590026f7ce7b54f2f5e0e01314e0c2ea
    role: context
  - path: pages/map.html
    sha256: 560190c10dfa85ece233c1988b21c52f066edfed2e3cfa1300f69b0bc51b4bc1
    role: context
  - path: pages/sequence-map.html
    sha256: efe107a2d5741fd60d4688784a7c26510d0dac0091e70ed41933455326f56984
    role: context
  - path: pages/traits/physiology/bacterial_polar_flagellar_ejection.html
    sha256: 735b82e8b25664caca3527667f549f34703b0e9f953ea0bd1d1ff97a376ebff6
    role: context
  - path: pages/umap.html
    sha256: a7bdd2a1e890b20de57a5496fd6ea09731764a330a4cdd8bb5e5f0a76a667912
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 1bf68482bf84d8cef79dbdfc86285c8a127e4b4026067fc2c498fe35e2ce8717
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 6cf5583c730aab4b57e3080d7e6805d03123aa0183d4e624c95b4676eddde283
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ad01b9c16dff62117ca64df24f556e1b0eda1fd6dab12b1256a9df0c8c5b1910
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1046b30fb137de954acaf898f58eb3e0042c15cbdbeeaaa0aad08ae42b73749c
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
  - path: research/bacterial-polar-flagellar-ejection-causal-research-2026-12-15.md
    sha256: 45689427a77f7da8760cdf19ba241c2caaad8528f72a8dad71451175cbadbd0b
    role: context
  - path: research/bacterial-polar-flagellar-ejection-causal-sources-2026-12-15.json
    sha256: 6a04d693baebbf84d22085f4959638860006075aba0087c358225a6678f26fc8
    role: context
  - path: research/bacterial_flagellar_filament_internalization-causal-sources-2026-12-15.json
    sha256: 180721fa36792a3b0bc0c7cd69a4ee09f3371a897a986a38634ed2cccddffdf9
    role: context
  - path: research/bacterial_flagellar_filament_internalization-identity-research-2026-12-27.md
    sha256: 08890c6659832b4ac2f9fa951487783c3382b8ce5504195356db89d6d1dc4893
    role: context
  - path: research/bacterial_polar_flagellar_ejection-output-research-2026-12-27.md
    sha256: 815364d54623757e3a8e1d1f8421b4b151cc1d3e7a995c383d244993c3794e74
    role: context
  - path: research/bacterial_polar_flagellar_ejection-output-sources-2026-12-27.json
    sha256: b6a334cd50b1fb3db58067c5ff0ebf6a8d55c1f00df3804662639ccefd92cf77
    role: context
  - path: reviews/structured/20261215T013703Z-polar-flagellar-ejection-pled-development/review.md
    sha256: a8e04c6d1a2a8eb8d4be85b45a9fef7180f95af646d58f374370036aa9ac1cf9
    role: context
  - path: reviews/structured/20261215T013703Z-polar-flagellar-ejection-pled-development/review.yaml
    sha256: ef6e3c5259ed93929869c930a1c8b334f016c1cf4d3f12ec7aee415e2e489264
    role: context
  - path: reviews/structured/20261227T081359Z-filament-withdrawal-hd100/review.md
    sha256: 6bd52e26b3840420b925bb2a6f5ef2c276b858e432e76d4ed72e87b92dad0eb8
    role: context
  - path: reviews/structured/20261227T081359Z-filament-withdrawal-hd100/review.yaml
    sha256: 977958a0f7dc84d713770b706a1d1a4290caff9ad3dda7e949cba9b1b717fd5a
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_bacterial_polar_flagellar_ejection_trait.py
    sha256: 14460fdd19f508383f32c2f562b650ecdce7ba6e7c1983aeb3c5122c266d73cf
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
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_bacterial_polar_flagellar_ejection_trait.py
    sha256: af63ccfca0830c83e3094f4204d087ec797d16f8101d9d23bd732095366e2dca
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
  target_id: traitmech:000732
  path: data/traits/physiology/bacterial_polar_flagellar_ejection.yaml
  label: bacterial polar flagellar ejection
  ownership_note: Check PleD activation, GTP conversion, and the evidence connecting
    the signal to flagellar ejection. Compare the fate of the rings in bacterial filament
    internalization.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses.
  target_ids:
  - traitmech:000732
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The exported discussion data is unchanged.
  target_ids:
  - traitmech:000732
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000732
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
  - traitmech:000732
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
  - traitmech:000732
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000732
  command: just validate data/traits/physiology/bacterial_polar_flagellar_ejection.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000732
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
  - traitmech:000732
  command: uv run --offline pytest -q --tb=short tests/test_add_bacterial_polar_flagellar_ejection_trait.py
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
  - traitmech:000732
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000732
  command: just validate-strict data/traits/physiology/bacterial_polar_flagellar_ejection.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 981 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000732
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
  - traitmech:000732
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The closed schema rejected missing subject, predicate and reference fields
    and an invalid scope value. The candidate passed protein coverage, connectivity,
    predicate, anchor and excerpt checks.
  target_ids:
  - traitmech:000732
  command: Validate the proposed graph and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Both text checks matched the eleven passages. The raw PDF extraction joined
    four word boundaries on page 383. I checked the page visually and restored those
    spaces for the second comparison. The plotted control and stimulated bars give
    a relative height near 2.6 across three thresholds.
  target_ids:
  - traitmech:000732
  command: Compare all eleven edge excerpts to the article text and printed PDF pages
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Seven nodes form one component. The display and its evidence rows include
    all eight edges. The only reciprocal pair connects the cyclase and its product.
  target_ids:
  - traitmech:000732
  command: Compare the page with the record, connectivity and priority reports
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: The local database has the recorded file identity and ontology version.
    All 981 examples resolve. All 88 label differences on other records are identical
    before and after the change.
  target_ids:
  - traitmech:000732
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000732
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 107 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000732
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
  - traitmech:000732
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: The ejection record alone changed priority. It has eight edges, above the
    threshold of six for a thin graph. The same two assertions failed on the preceding
    revision, which also recommended combining 20 pH and salinity records.
  target_ids:
  - traitmech:000732
  command: Compare the two queues and repeat the two failed assertions on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/bacterial_polar_flagellar_ejection.yaml
  locator: Definition, example and the PleD graph
  accessed_at: '2026-12-27T22:17:45Z'
  support: supports
  summary: The record defines release of polar flagellar structures at the base. The
    graph addresses a developmental instance of that phenotype. It distinguishes the
    response regulator from its catalytic function.
  snapshot_sha256: dd55b722b1a076f3ddbe0b49e2cf25a85b88a7f4d7e1342fb33ecca3af514627
- evidence_id: substrate
  kind: primary_source
  reference: https://doi.org/10.1101/gad.289504
  locator: Paul et al., Figure 5B and C
  accessed_at: '2026-12-27T22:17:45Z'
  support: supports
  summary: In the four lanes with purified PleD the product spot becomes more prominent.
    The four control lanes without protein lack that spot. The mass spectrum labels
    its main peak at m/z 689.
  snapshot_sha256: 384f6e739a54913539cd5c27801e9aede190cfddb848df7d80571103035d0b13
- evidence_id: activity
  kind: primary_source
  reference: https://doi.org/10.1101/gad.289504
  locator: Paul et al., Figure 7A and B
  accessed_at: '2026-12-27T22:17:45Z'
  support: supports
  summary: The relative rate rises to about 2.6 times control with DivJ and ATP together.
    D53N retains basal activity. The two GGDEF motif variants meet the baseline. Panel
    B uses different conditions and a logarithmic scale.
  snapshot_sha256: 9ad19ff6d46b9d9df2ae36f75a9f8687fbaca177171022a6f42f0b4f3c11f8dd
- evidence_id: transfer
  kind: primary_source
  reference: https://doi.org/10.1101/gad.289504
  locator: Paul et al., text accompanying Figure 2 and caption
  accessed_at: '2026-12-27T22:17:45Z'
  support: supports
  summary: The D53N comparison supports an acceptor role for Asp53. The authors describe
    loss of donor label and weak detection of phosphorylated PleD. The comparison
    does not establish the fraction of PleD phosphorylated in a native cell.
  snapshot_sha256: ff153f3181e163e1554be83371539bbe9892417a562f88d1462b9f1c96fbaa0c
- evidence_id: feedback
  kind: primary_source
  reference: https://doi.org/10.1101/gad.289504
  locator: Paul et al., Results on product inhibition and Figure 6A caption
  accessed_at: '2026-12-27T22:17:45Z'
  support: supports
  summary: Added c-di-GMP inhibited formation of the labelled product. The comparison
    with ATP and the substrate establishes inhibition under the assay conditions.
    It leaves the binding site unresolved.
  snapshot_sha256: ff153f3181e163e1554be83371539bbe9892417a562f88d1462b9f1c96fbaa0c
- evidence_id: retention
  kind: primary_source
  reference: https://doi.org/10.1046/j.1365-2958.1999.01358.x
  locator: Aldridge and Jenal, pages 382–383 and Figure 4
  accessed_at: '2026-12-27T22:17:45Z'
  support: supports
  summary: The panel key identifies NA1000 in A, the output motif deletion in B, C,
    E and F and the restored copy in D. Page 383 agrees with D for restoration. The
    last sentence of the caption points to C and conflicts with both the key and text.
  snapshot_sha256: 8e69bac2859d7f0c3200d87604a73e6b4501cf62250e087b6233f0ca36909c98
- evidence_id: counts
  kind: primary_source
  reference: https://doi.org/10.1016/j.jmb.2021.167004
  locator: Kaplan et al. (2021), Table 1 and Results
  accessed_at: '2026-12-27T22:17:45Z'
  support: supports
  summary: Stalked poles account for 17 of 35 remnants in the wild type. Two of three
    remnants across the mutant samples occur at stalked poles. The other came from
    a lysed cell. The authors report numbers of stalks and tomograms separately.
  snapshot_sha256: f649a12634655b8d94d38a8b84683e64c4b1096c53fa08963c929be14654b47d
- evidence_id: relic
  kind: primary_source
  reference: https://doi.org/10.1016/j.jmb.2021.167004
  locator: Kaplan et al. (2021), Figure 1C–J
  accessed_at: '2026-12-27T22:17:45Z'
  support: supports
  summary: The panel labels distinguish a basal body, paired P and L rings on or near
    a stalk and a plug in the average. The plug label marks a structure without establishing
    its molecular identity.
  snapshot_sha256: 57c5507ada175314ae7a71ac730e13890fd226767275d7bcb123a6f6ebb112ef
- evidence_id: mutant
  kind: primary_source
  reference: https://doi.org/10.1016/j.jmb.2021.167004
  locator: Kaplan et al. (2021), Figure 2
  accessed_at: '2026-12-27T22:17:45Z'
  support: supports
  summary: Panel A shows a flagellum on a stalk, B a basal body and C a remnant. Panel
    D combines views of one lysed cell at two depths.
  snapshot_sha256: e8ad9886577c8b7161bce5cbf58dca25ceafd7ad8a2fdd1607d3b3e58af023b1
- evidence_id: withdrawal
  kind: primary_source
  reference: https://doi.org/10.1038/s41564-023-01401-2
  locator: Kaplan et al. (2023), Results on attachment and Discussion on the proposed
    mechanism
  accessed_at: '2026-12-27T22:17:45Z'
  support: supports
  summary: The P ring and rod accompany the displaced motor. The L ring still surrounds
    the filament at the junction with the sheath. A role for membrane incorporation
    in driving inward movement is proposed.
  snapshot_sha256: 55647502b44500d195a015a8c97fa8812a7529c9b43e99afd2d26361f4e9ea7a
- evidence_id: match
  kind: record_content
  reference: research/bacterial_polar_flagellar_ejection-output-sources-2026-12-27.json
  locator: Reaction, residue and reference entry comparison
  accessed_at: '2026-12-27T22:17:45Z'
  support: supports
  summary: The NA1000 reference B8GZM2 cites PMID 15075296 at Asp53 and in its catalytic
    reaction. Its amino acid sequence matches that of CB15 entry Q9A5I5. The two source
    strains retain distinct taxon identifiers.
  snapshot_sha256: b6a334cd50b1fb3db58067c5ff0ebf6a8d55c1f00df3804662639ccefd92cf77
- evidence_id: scope
  kind: record_content
  reference: data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
  locator: Bacterial flagellar filament internalization
  accessed_at: '2026-12-27T22:17:45Z'
  support: context_only
  summary: A filament inside the periplasm of its own cell has a different fate from
    one released externally. The record remains unchanged.
  snapshot_sha256: b791a9c4800987bb45df8a908dec4bb9e45f3ed8cdbb6f16a45ec0758c6cfddf
assessments:
- assessment_id: species
  area: identity
  topic: What is the biological example?
  outcome: supported
  summary: NA1000 is the laboratory wild type in Figure 4A. The graph makes a claim
    about developmental release in Caulobacter. It leaves release during nutrient
    limitation in other bacteria outside that claim.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - record
  - retention
- assessment_id: protein
  area: grounding
  topic: Does the reference identify the catalyst?
  outcome: supported
  summary: B8GZM2 anchors the PleD example. The residue term GO:0018217 describes
    the modification. The activity GO:0052621 and the reference share RHEA:24898.
    CHEBI:37565 and CHEBI:58805 denote the two nucleotide ion forms in that annotation.
    They do not report measured intracellular charge.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - match
  - substrate
  - transfer
- assessment_id: regulation
  area: graph
  topic: Does phosphorylation initiate all PleD activity?
  outcome: supported
  summary: The basal rate persists in the absence of a phosphodonor and with D53N.
    The added edge states a positive effect on activity and allows basal catalysis.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - transfer
  - activity
- assessment_id: conversion
  area: evidence
  topic: What supports GTP use and feedback?
  outcome: supported
  summary: Purified enzyme, the no-protein controls and the product spectrum jointly
    support conversion. The separate inhibition experiment supports the reverse regulatory
    edge. The graph assigns neither a particular binding site nor a cellular timing
    function to that feedback.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - substrate
  - feedback
  - match
- assessment_id: caption
  area: consistency
  topic: How should the conflicting caption be read?
  outcome: supported
  summary: The panel key and the Results independently identify the restored control
    as D within the same paper. The edge records the conflicting reference to C. The
    qualitative comparison remains interpretable without assigning a numerical release
    rate.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - retention
- assessment_id: inference
  area: graph
  topic: Is the connection from c-di-GMP to release direct?
  outcome: supported
  summary: Two papers link the same output motif to enzymatic output and to retained
    flagella. That comparison supports a model in which c-di-GMP contributes to ejection.
    Neither study isolates the signal as the sole cause. The edge states this inference
    explicitly.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - activity
  - retention
  - counts
  - mutant
- assessment_id: fate
  area: graph
  topic: What does the residual structure establish?
  outcome: supported
  summary: Paired rings on stalks and qualitative flagellar retention in the mutant
    support developmental ejection. The plug label is clear. Its identity and the
    site of separation remain open in that experiment. The separate rings in the internalization
    report do not establish the force responsible for withdrawal.
  target_ids:
  - traitmech:000732
  evidence_ids:
  - relic
  - counts
  - mutant
  - withdrawal
  - scope
findings: []
actions: []
links:
- research/bacterial_polar_flagellar_ejection-output-sources-2026-12-27.json
- research/bacterial_polar_flagellar_ejection-output-research-2026-12-27.md
- history/records/bacterial_polar_flagellar_ejection/2026-12-27T221119Z-codex-ec8452.yaml
- research/bacterial-polar-flagellar-ejection-causal-sources-2026-12-15.json
- research/bacterial_flagellar_filament_internalization-causal-sources-2026-12-15.json
- data/traits/physiology/bacterial_flagellar_filament_internalization.yaml
- data/traits/upper/phenotype.yaml
- reviews/structured/20261215T013703Z-polar-flagellar-ejection-pled-development/review.yaml
- research/bacterial_flagellar_filament_internalization-identity-research-2026-12-27.md
- research/bacterial-polar-flagellar-ejection-causal-research-2026-12-15.md
limitations:
- The activity ratio is an approximate reading of one published graph. Varying the
  image threshold does not add biological replicates. Figures 2 and 6 of Paul et al.
  were checked through text and captions.
- The supplementary methods and Figure S1 of the 2021 study were outside this check.
  The 2023 comparison used archived text. No individual flagellum was followed through
  the proposed sequence here.
- The local library catalog matched the B8GZM2 object by digest. The remaining archived
  files matched earlier manifests. No source acquisition or registration occurred.
- The local product validator skipped 122 entries without adapters. Two optional priority
  assertions fail on both revisions for the same 20 pH and salinity recommendations.
tags:
- microbiology
- flagellar-ejection
- cyclic-di-GMP
```
