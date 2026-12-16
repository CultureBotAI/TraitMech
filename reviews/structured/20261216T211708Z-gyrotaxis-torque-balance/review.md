# How a swimming alga turns in a velocity gradient

- Review: 20261216T211708Z-gyrotaxis-torque-balance
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T10:25:54Z
- Finished UTC: 2026-12-16T21:17:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A swimming alga can cross streamlines when flow rotates it away from its preferred vertical orientation. Radial spokes support swimming, while viscous and gravitational torques govern the direction of travel.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 799db8c1807e8b288bd17f819cb437cd4be359e8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000583 | data/traits/physiology/gyrotaxis.yaml | maintained | gyrotaxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000583 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000583 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000583 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000583 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000583 | The source check verified 35 native files and 30 excerpt occurrences. |
| candidate-science | passed | True | traitmech:000583 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000583 | The live reference check passed for UniProtKB:P12759. |
| live-abstract-attempt-1 | failed | False | traitmech:000583 | 9 absent from abstracts, 6 verified in abstracts, 1 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | traitmech:000583 | 6 absent from abstracts, 5 unresolved, 5 verified in abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | traitmech:000583 | 7 absent from abstracts, 2 unresolved, 7 verified in abstracts. The source checks matched each excerpt to the original files. The abstract comparison omits passages that only appear in full text. All three optional abstract checks exited 2 when Europe PMC returned HTTP 503 for different references. The last run missed the Science paper. Matching by locator, reference and quotation across the three attempts gives seven abstract matches and nine passages checked in full text. No individual run completed successfully. |

## Scientific And Domain Assessments

### Torque balance and orientation

identity: supported. Targets: traitmech:000583.

A tendency to recover vertical alignment can oppose rotation by the surrounding flow. The resulting swimming angle distinguishes the response from settling or a change in speed.

### Radial spokes support propulsion

graph: supported. Targets: traitmech:000583.

The pf-14 defect affects RSP3. Binding and rescue comparisons link spoke assembly to functional flagella and swimming. The swimming requirement leaves the steering mechanism open.

### Tilt into downward flow

graph: supported. Targets: traitmech:000583.

The cell distribution and separate velocity profile are consistent with a model in which rotating swimmers cross streamlines. The plume comparison alone does not measure single-cell torque.

### The wall and shear examples have different limits

evidence: supported. Targets: traitmech:000583.

The Heterosigma material distinguishes bulk reorientation from abrupt turns near a wall. The shear experiment shows that a sufficiently strong flow can disrupt vertical progress. Using the word gyrotactic alone is insufficient.

### RSP3 and the algal species

grounding: supported. Targets: traitmech:000583.

The entry and family name agree on radial spoke 3 in Chlamydomonas reinhardtii. DHC1 studies concern a different motor component. The Heterosigma search cannot justify assigning the algal reference to that species.

### Source coverage and record history

provenance: supported. Targets: traitmech:000583.

All 16 excerpt occurrences matched original files or indexed abstracts. The manifest covers 23 files, with 7 locally imported with publication pending, 16 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:taxonomy:3055:json; https://rest.uniprot.org/taxonomy/3055.json — UniProt taxonomy3055 and second candidate query | context_only | The native taxonomy record is active at species rank for Chlamydomonas reinhardtii and lists Chlamydomonas smithii as a synonym. It lists several laboratory strains separately, including 137c/CC-125 and CC-620/621. This does not establish identity among experimental stocks. The second all-annotation query returns zero results and spelling suggestions for other names. Those suggestions are not accepted as FAP16/TRP15 replacements. A further bounded full-locus/alias query remains separate work. |
| source-2 | source:uniprot:Q9SMH3-json; https://rest.uniprot.org/uniprotkb/Q9SMH3.json — Sequence and gene names | context_only | The 4625-residue DHC1 product is reviewed at entry version 129 and sequence version 1. PF9 and IDA1 are synonyms. Genomic links include AJ243806 and U61364. |
| source-3 | source:uniprot:3055-DHC1-PF9-IDA1-ODA2-DHC15-json; https://rest.uniprot.org/uniprotkb/search — DHC1 | context_only | The reviewed entry Q9SMH3 identifies IDA1 and PF9 as synonyms of DHC1. The 4625-residue alpha heavy chain is part of inner arm I1. The record cites PMID 10459015. |
| source-4 | doi:10.2108/zs150015; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, waveform and speed | context_only | The ida1 mutant displayed altered beat geometry. The oda2 mutant retained a normal waveform at lower frequency. Both swam at less than half the wild-type speed. |
| source-5 | doi:10.1091/mbc.8.4.607; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, mutant and assembly | context_only | The authors report a deletion within Dhc1, a null phenotype by Northern analysis and failure of pf9-3 axonemes to assemble I1 by structural and biochemical tests. |
| source-6 | doi:10.1083/jcb.146.4.801; https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.pdf — Table II | context_only | With outer arms present the table reports mean swimming velocities of 150.3 for wild type, 73.4 for pf9-2, 72.3 for pf9-3, 136.9 for G4+OA and 136.7 for E2+OA. Beat frequencies for the five groups are much closer together. The directional assay is phototaxis. |
| source-7 | doi:10.1083/jcb.146.4.801; https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.xml — Sequence analysis and rescue | context_only | The 4625-residue alpha heavy chain of inner arm I1 is encoded at the PF9/IDA1 locus. The rescue screen combined pf9-2 with an outer arm defect. Sinking of double mutants with short paralyzed flagella does not measure active gravitaxis. |
| source-8 | doi:10.1242/jeb.205989; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, model assumptions | supports | The density model assumes a spherical bottom-heavy cell with negligible flagella. The shape model includes the flagella. |
| source-9 | doi:10.1007/s11538-011-9673-1; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract | supports | The authors distinguish swimming toward downwelling fluid from a mean upward direction. Their calculations consider five beats and contributions from bottom-heaviness and sedimentation. |
| source-10 | doi:10.1007/s11538-011-9673-1; https://eprints.gla.ac.uk/53846/1/53846.pdf — Cover and section 2.1 | context_only | The repository copy was deposited in 2011. The authors model five beats. Some approximate observed flagellar sweeps or use reflections of one side of an observed asymmetric beat. |
| source-11 | doi:10.1083/jcb.123.1.183; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, assembly | supports | The paralyzed pf14 flagella lacked the spoke components. The authors identify radial spoke protein 3 as central to assembly. |
| source-12 | doi:10.1007/s40974-017-0071-x; https://link.springer.com/content/pdf/10.1007%2Fs40974-017-0071-x.pdf — Pages 289 and 291 | context_only | The authors use the term gyrotactic for the alga but record motion in a horizontal plane. The organism is attributed to the Institute of Hydrobiology, Chinese Academy of Sciences. |
| source-13 | doi:10.1126/science.1167334; https://stockerlab.ethz.ch/wp-content/uploads/2013/01/17.-DurhamKesslerStocker_Science2009.pdf — Page 1068 beneath Figure 2 | supports | The variable in the recorded excerpt is theta in the printed article. Layout extraction returns a lower-case q at that position. Figure 1A shows the two torques and the angular convention. |
| source-14 | source:uniprot:2829-flagellar-dynein-axonemal-json; https://rest.uniprot.org/uniprotkb/search — Search result | context_only | The specified taxon and three search terms returned zero entries. This search supplies no accession assignable to the GY-H24 experiment. |
| source-15 | doi:10.1083/jcb.109.1.235; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract, genetic and protein evidence | supports | The investigators identified the pf-14 mutation in the structural gene for radial spoke protein 3. The amount of mutant protein was greatly reduced. Their account refers to earlier evidence for the assembly defect. |
| source-16 | doi:10.1242/bio.015669; https://pmc-oa-opendata.s3.amazonaws.com/PMC4823988.1/PMC4823988.1.pdf — Figure 1 and text | context_only | The pf14 panels lack the circulation patterns visible in the motile cell panels. Bubbles contribute brightness at the center. The text points to panel B for a wild-type comparison, whereas the panel labels and caption identify D as the motile case with bubbles. |
| source-17 | doi:10.1242/bio.015669; https://pmc-oa-opendata.s3.amazonaws.com/PMC4823988.1/PMC4823988.1.xml — Materials and Methods and Figure 1 | supports | The authors compare swimming C. reinhardtii 137c with an immotile radial spoke mutant. The distributions differ in the bubble plume. This control tests motility as a whole. |
| source-18 | doi:10.1186/1471-2229-11-22; https://pmc-oa-opendata.s3.amazonaws.com/PMC3038898.1/PMC3038898.1.xml — Results, PSAD construct and Table 1 | supports | About forty percent of transformants showed swimming cells with the constitutive construct. Among rescued transformants the measured percentage of swimming cells averaged eighty. The paper also reports a single illustrative line separately. |
| source-19 | source:uniprot:P12759-json; https://rest.uniprot.org/uniprotkb/P12759.json — Entry and source organism | context_only | Chlamydomonas reinhardtii RSP3 is a 516-residue protein, entry version 104 and sequence version 1. Its sequence reference describes the pf-14 mutation. |
| source-20 | source:interpro:IPR009290; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR009290/ — Family and membership | context_only | InterPro classifies this as a family of radial spoke protein 3 sequences. Both the family and its Pfam member PF06098 are present on the reviewed P12759 entry. |
| source-21 | doi:10.1073/pnas.2206738119; https://pmc-oa-opendata.s3.amazonaws.com/PMC9586295.1/PMC9586295.1.pdf — Figures 5 and 6 | context_only | The trajectory diagram distinguishes upward curvature in the bulk from wall-associated turns. The bulk angular velocity changes sign with orientation. The authors fit its angular dependence to reorientation by gravity against viscous resistance. |
| source-22 | doi:10.1073/pnas.2206738119; https://pmc-oa-opendata.s3.amazonaws.com/PMC9586295.1/PMC9586295.1.xml — Introduction and Methods | supports | The paper explicitly discusses gravitational reorientation resisted by viscosity in still water. The study used Heterosigma akashiwo GY-H24 from the Zhoushan sea area. |
| source-23 | source:pmc:PMC9586295-pnas-2206738119-sapp-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC9586295.1/pnas.2206738119.sapp.pdf — Figure S9 | context_only | The authors show measured bulk angular velocity against orientation in the vertical plane and fit the gravity and viscous resistance model. The fitted timescale is about ten seconds for this setting. |

## Limits And Additional Notes

- The plume measurements compare cell distributions with a separate flow measurement in water. They do not follow the torque on an individual swimmer.
- RSP3 supports motility. The evidence does not assign it a specific role in sensing flow, detecting gravity or adjusting the balance of torques.
- The still-water and wall observations concern Heterosigma. Neither the turning near a wall nor the genetic evidence from Chlamydomonas can be transferred directly between species.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T211708Z-gyrotaxis-torque-balance
kind: record
repository: culturebotai/TraitMech
title: How a swimming alga turns in a velocity gradient
started_at: '2026-12-16T10:25:54Z'
finished_at: '2026-12-16T21:17:08Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: A swimming alga can cross streamlines when flow rotates it away from its
  preferred vertical orientation. Radial spokes support swimming, while viscous and
  gravitational torques govern the direction of travel.
source:
  git_revision: 799db8c1807e8b288bd17f819cb437cd4be359e8
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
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
  - path: app/dashboard/priority.html
    sha256: 2ca3e633ebf1e35bbb1f4fd47a42e091d4b18830c75dc7c7ba4ccd29cff96896
    role: context
  - path: app/dashboard/priority.json
    sha256: 23bcab180db9c6f62a608cded02e45b968b0ec3a2dafa76c437fa0b193d1f6b6
    role: context
  - path: app/discussions/data.js
    sha256: 3ae9abfbf7010efec2ae2eabd00c7aabc580b2cba9974be846d5b5571ce28eee
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/durotaxis.yaml
    sha256: a92f8d092eda2fbf830d84e57cb271ab24999d6e82c60e990f62e617a32c1ec7
    role: context
  - path: data/traits/physiology/gravikinesis.yaml
    sha256: 33e962c8ffcc060a3ff1f13260a9ef6d891021860e2483138c83cb89fa3a9b55
    role: context
  - path: data/traits/physiology/gyrotaxis.yaml
    sha256: 47aceca2500dead956ebede4b3e1416e2b2f4f3bc9b0d4212144f847fd201e4e
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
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
  - path: history/records/durotaxis/2026-10-04T120347Z-codex-3de17e.yaml
    sha256: 517b83f700d829cbad781ea52308126f11ef4620ad2c99e7989154b8b489fe26
    role: context
  - path: history/records/durotaxis/2026-10-04T123944Z-codex-7f7b7d.yaml
    sha256: 7f1184fbf221e60d2c47f4549ff9b7126db5232a9a971b35d575f7f159af4372
    role: context
  - path: history/records/gravikinesis/2026-10-04T032415Z-codex-c847dd.yaml
    sha256: ad4d220450c2909aaf9e10d216f439c1c6c020e9e4da36ca48b5fd8c5af89412
    role: context
  - path: history/records/gyrotaxis/2026-10-04T011922Z-codex-f70d7f.yaml
    sha256: 793f651e3c937d05a6fc82c0e7e714e1c0f993c3486d8fc656d4696e95cc697b
    role: context
  - path: history/records/gyrotaxis/2026-10-04T014312Z-codex-e3aeb6.yaml
    sha256: e7ac11a433fe074a97511e16d9a10af07c2ca5f88d58105378d4f7f115570096
    role: context
  - path: history/records/gyrotaxis/2026-12-16T195326Z-codex-b6a77b.yaml
    sha256: c259c4572caf71de585e495e221e0e7c45328e0fabf0952836e29c69b865732b
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 56c324a69d2da5a5aadb2ff584805fc875fd364ec1c2cf8e619955f150963746
    role: context
  - path: pages/category/physiology.html
    sha256: e530c6c7d379cdf9bad130057d6e93f88f62472b5bdc3a269dd18c8dcac5cd16
    role: context
  - path: pages/data/traits.json
    sha256: 00b585f309fbbc96250c84cf665136ad289ef5204fba4bc9b81929ce73997667
    role: context
  - path: pages/traits/physiology/gyrotaxis.html
    sha256: da4e86d012f784df6b3843941bc7d3759bbc5c533787a8da5043cb7c0915ded4
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 863ea4b24a53520b79a4273a7bd6fe88bbab1056e3f610341f9fd09d3a7bd88f
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9e0c5738e170082cf760cd7a791576199708a99a3feee1c8bca8af925abbc48e
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 69d99c168bb1892716b167c12f16445ad2070bae318bc83d0210de9051b3f354
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 7f350ce97e76739821e9597ec8ef68c255a16344b5b6aacf55ceecec60961c0f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 65ffa92df9642e46e33a7202564cdd0b0d76e16881dad9335cd0e16b9e112f00
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 8f95e5852c7fae335f456f74b4ae16d6ae6680c0ad1f7586832111e0028593dc
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: a547bf5d11c5ce6d00aa479b39f69ec611cd9ae46938c1313f150ea796571ed2
    role: context
  - path: research/gyrotaxis-causal-research-2026-12-16.md
    sha256: 92c7145da99687ca72fa5a5d99232afcf6acf08609c1b58d3196a26856bf15eb
    role: context
  - path: research/gyrotaxis-causal-sources-2026-12-16.json
    sha256: 84d1afa31963b0932596c0acaa176d56802602994f31a27909f61d40e9e2632a
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_durotaxis_trait.py
    sha256: 297f4636637c6a9c3421a903f1fdcbb5ac3c120f343a6bb5503300b9326da9e5
    role: context
  - path: scripts/add_gravikinesis_trait.py
    sha256: e741117cd6cd899daf4d3148651fce9a7917756f63effb11dcaa1a9fd88f9866
    role: context
  - path: scripts/add_gyrotaxis_trait.py
    sha256: d099667dafb1b187fd2f394461483fd92a60b0236e22cce3d6f329f54545e25e
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/gyrotaxis.yaml
  target_id: traitmech:000583
  label: gyrotaxis
  ownership_note: Test the evidence for the balance of gravitational and viscous torques
    during swimming.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000583
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The relative torques during individual beats, the cause of abrupt turns
      near walls and any direct role of RSP3 in sensing shear remain open.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000583
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000583
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000583
  command: uv run --offline python .temp/causal-20261210/inspect_mechanics_final_v1.py
    mechanics v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000583
  command: uv run --offline python .temp/causal-20261210/verify_mechanics_products_v1.py
    mechanics v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 35 native files and 30 excerpt occurrences.
  target_ids:
  - traitmech:000583
  command: uv run --offline python .temp/causal-20261210/verify_mechanics_steering_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - traitmech:000583
  command: uv run --offline python .temp/causal-20261210/check_mechanics_candidates_v1.py
    mechanics check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P12759.
  target_ids:
  - traitmech:000583
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/gyro-canary --out .temp/causal-20261210/gyro-canary-uniprot.tsv
    --accession P12759
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 9 absent from abstracts, 6 verified in abstracts, 1 unresolved. The original-source
    checks are recorded separately.
  target_ids:
  - traitmech:000583
  command: just verify-snippets --record .temp/causal-20261210/gyro-record-draft.yaml
    --out .temp/causal-20261210/gyro-live-snippets.tsv --delay 65
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 6 absent from abstracts, 5 unresolved, 5 verified in abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - traitmech:000583
  command: just verify-snippets --record .temp/causal-20261210/gyro-record-draft.yaml
    --out .temp/causal-20261210/gyro-live-snippets-v2.tsv --delay 123
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 7 absent from abstracts, 2 unresolved, 7 verified in abstracts. The source
    checks matched each excerpt to the original files. The abstract comparison omits
    passages that only appear in full text. All three optional abstract checks exited
    2 when Europe PMC returned HTTP 503 for different references. The last run missed
    the Science paper. Matching by locator, reference and quotation across the three
    attempts gives seven abstract matches and nine passages checked in full text.
    No individual run completed successfully.
  target_ids:
  - traitmech:000583
  command: just verify-snippets --record .temp/causal-20261210/gyro-record-draft.yaml
    --out .temp/causal-20261210/gyro-live-snippets-v3.tsv --delay 215
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:taxonomy:3055:json
  locator: https://rest.uniprot.org/taxonomy/3055.json — UniProt taxonomy3055 and
    second candidate query
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The native taxonomy record is active at species rank for Chlamydomonas
    reinhardtii and lists Chlamydomonas smithii as a synonym. It lists several laboratory
    strains separately, including 137c/CC-125 and CC-620/621. This does not establish
    identity among experimental stocks. The second all-annotation query returns zero
    results and spelling suggestions for other names. Those suggestions are not accepted
    as FAP16/TRP15 replacements. A further bounded full-locus/alias query remains
    separate work.
  snapshot_sha256: 0be9844bd6667ea384bc979e24930541ec08ccd3595f0ef83d92ebd7bebac38b
- evidence_id: source-2
  kind: database
  reference: source:uniprot:Q9SMH3-json
  locator: https://rest.uniprot.org/uniprotkb/Q9SMH3.json — Sequence and gene names
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The 4625-residue DHC1 product is reviewed at entry version 129 and sequence
    version 1. PF9 and IDA1 are synonyms. Genomic links include AJ243806 and U61364.
  snapshot_sha256: 00ef23a156b891dbf6d8ee098bb8158ea51beaeb2d239f626ceccbee509357c6
- evidence_id: source-3
  kind: database
  reference: source:uniprot:3055-DHC1-PF9-IDA1-ODA2-DHC15-json
  locator: https://rest.uniprot.org/uniprotkb/search — DHC1
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The reviewed entry Q9SMH3 identifies IDA1 and PF9 as synonyms of DHC1.
    The 4625-residue alpha heavy chain is part of inner arm I1. The record cites PMID
    10459015.
  snapshot_sha256: 99c64fad18293db1f223d7cd04a0ad47aa11b9ffe31fbf1c12ebdffb2795e25f
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.2108/zs150015
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, waveform
    and speed
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The ida1 mutant displayed altered beat geometry. The oda2 mutant retained
    a normal waveform at lower frequency. Both swam at less than half the wild-type
    speed.
  snapshot_sha256: fd4550f1c9f0110f4f13c201a60630843b956a78846d8760ab9ed5013c37f354
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1091/mbc.8.4.607
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, mutant
    and assembly
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The authors report a deletion within Dhc1, a null phenotype by Northern
    analysis and failure of pf9-3 axonemes to assemble I1 by structural and biochemical
    tests.
  snapshot_sha256: 83ebff660ddf9b762159c1c0c7470580f4224ea9e61b773cf88dc919ed68a92b
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1083/jcb.146.4.801
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.pdf
    — Table II
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: With outer arms present the table reports mean swimming velocities of 150.3
    for wild type, 73.4 for pf9-2, 72.3 for pf9-3, 136.9 for G4+OA and 136.7 for E2+OA.
    Beat frequencies for the five groups are much closer together. The directional
    assay is phototaxis.
  snapshot_sha256: 259ad17becf59c63fa738c06796498f8dc7ac360c4b7c9136addac9de81b27fe
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1083/jcb.146.4.801
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2156140.1/PMC2156140.1.xml
    — Sequence analysis and rescue
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The 4625-residue alpha heavy chain of inner arm I1 is encoded at the PF9/IDA1
    locus. The rescue screen combined pf9-2 with an outer arm defect. Sinking of double
    mutants with short paralyzed flagella does not measure active gravitaxis.
  snapshot_sha256: 55ddabac60b4f08565aa844ba37a6dc573351e58a92ecc51685f0478a17a53f8
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1242/jeb.205989
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, model
    assumptions
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: The density model assumes a spherical bottom-heavy cell with negligible
    flagella. The shape model includes the flagella.
  snapshot_sha256: 18041260f8c2a3efffbc3fcf5190ddbdd5b095262053c9a753d151e675d4b25f
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1007/s11538-011-9673-1
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: The authors distinguish swimming toward downwelling fluid from a mean upward
    direction. Their calculations consider five beats and contributions from bottom-heaviness
    and sedimentation.
  snapshot_sha256: 1d389da104993ac54bc60866c5a22b7494f4d2543ced1ac09d834a4ccf5cd77f
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1007/s11538-011-9673-1
  locator: https://eprints.gla.ac.uk/53846/1/53846.pdf — Cover and section 2.1
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The repository copy was deposited in 2011. The authors model five beats.
    Some approximate observed flagellar sweeps or use reflections of one side of an
    observed asymmetric beat.
  snapshot_sha256: f8def2513219f006fe45457d3cf0934b13ad0fe4fb7c306740fab56cbacfe25b
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1083/jcb.123.1.183
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, assembly
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: The paralyzed pf14 flagella lacked the spoke components. The authors identify
    radial spoke protein 3 as central to assembly.
  snapshot_sha256: f5bbe1bc462ce2be9c7408bd9f90e71b2752098371af5c49b1d93a9da39a45a9
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1007/s40974-017-0071-x
  locator: https://link.springer.com/content/pdf/10.1007%2Fs40974-017-0071-x.pdf —
    Pages 289 and 291
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The authors use the term gyrotactic for the alga but record motion in a
    horizontal plane. The organism is attributed to the Institute of Hydrobiology,
    Chinese Academy of Sciences.
  snapshot_sha256: cc2e06aaddf0f031e13425e53058ee2caf1e34104e0ce159da1c111e84355921
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1126/science.1167334
  locator: https://stockerlab.ethz.ch/wp-content/uploads/2013/01/17.-DurhamKesslerStocker_Science2009.pdf
    — Page 1068 beneath Figure 2
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: The variable in the recorded excerpt is theta in the printed article. Layout
    extraction returns a lower-case q at that position. Figure 1A shows the two torques
    and the angular convention.
  snapshot_sha256: 2438c9c9e619afa145a934a9aefc257e66658cd102b8a42da2d57835e8f76e40
- evidence_id: source-14
  kind: database
  reference: source:uniprot:2829-flagellar-dynein-axonemal-json
  locator: https://rest.uniprot.org/uniprotkb/search — Search result
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The specified taxon and three search terms returned zero entries. This
    search supplies no accession assignable to the GY-H24 experiment.
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1083/jcb.109.1.235
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract,
    genetic and protein evidence
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: The investigators identified the pf-14 mutation in the structural gene
    for radial spoke protein 3. The amount of mutant protein was greatly reduced.
    Their account refers to earlier evidence for the assembly defect.
  snapshot_sha256: 3f8e64f250a783f429533f2f2b9fb013bc8e73c112dca8a577b8add0ac9891c6
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1242/bio.015669
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4823988.1/PMC4823988.1.pdf
    — Figure 1 and text
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The pf14 panels lack the circulation patterns visible in the motile cell
    panels. Bubbles contribute brightness at the center. The text points to panel
    B for a wild-type comparison, whereas the panel labels and caption identify D
    as the motile case with bubbles.
  snapshot_sha256: 60f0a65476aaa983f44b531b44f1506cd8167cb6a0edd1996438d638d34e7457
- evidence_id: source-17
  kind: primary_source
  reference: doi:10.1242/bio.015669
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4823988.1/PMC4823988.1.xml
    — Materials and Methods and Figure 1
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: The authors compare swimming C. reinhardtii 137c with an immotile radial
    spoke mutant. The distributions differ in the bubble plume. This control tests
    motility as a whole.
  snapshot_sha256: f900dcaf5cd65d01bf7faaf1acb4e09394280a58fbcb8184df1da80166e0051d
- evidence_id: source-18
  kind: primary_source
  reference: doi:10.1186/1471-2229-11-22
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC3038898.1/PMC3038898.1.xml
    — Results, PSAD construct and Table 1
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: About forty percent of transformants showed swimming cells with the constitutive
    construct. Among rescued transformants the measured percentage of swimming cells
    averaged eighty. The paper also reports a single illustrative line separately.
  snapshot_sha256: f2ac0a0683f8d49e82a1d10ef669e55252c9b57b5e63f5bef37d483b5b2b7095
- evidence_id: source-19
  kind: database
  reference: source:uniprot:P12759-json
  locator: https://rest.uniprot.org/uniprotkb/P12759.json — Entry and source organism
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: Chlamydomonas reinhardtii RSP3 is a 516-residue protein, entry version
    104 and sequence version 1. Its sequence reference describes the pf-14 mutation.
  snapshot_sha256: 6e4ade5497c6470385189f4510d884ad5e593b41d2f0ea1cba81266c1a886afc
- evidence_id: source-20
  kind: database
  reference: source:interpro:IPR009290
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR009290/ — Family and
    membership
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: InterPro classifies this as a family of radial spoke protein 3 sequences.
    Both the family and its Pfam member PF06098 are present on the reviewed P12759
    entry.
  snapshot_sha256: 2ef1191d466ae7103cccbd5188aa4f046db31232c982443fb07cd15376949df8
- evidence_id: source-21
  kind: primary_source
  reference: doi:10.1073/pnas.2206738119
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9586295.1/PMC9586295.1.pdf
    — Figures 5 and 6
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The trajectory diagram distinguishes upward curvature in the bulk from
    wall-associated turns. The bulk angular velocity changes sign with orientation.
    The authors fit its angular dependence to reorientation by gravity against viscous
    resistance.
  snapshot_sha256: de02f601be8041237ff76ab6d4ec2d1748ad2cb901cc0426efb971bb883a797a
- evidence_id: source-22
  kind: primary_source
  reference: doi:10.1073/pnas.2206738119
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9586295.1/PMC9586295.1.xml
    — Introduction and Methods
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: supports
  summary: The paper explicitly discusses gravitational reorientation resisted by
    viscosity in still water. The study used Heterosigma akashiwo GY-H24 from the
    Zhoushan sea area.
  snapshot_sha256: 2e20f9cd8901f4587510eda58b471bcf084a4d61cfe46b27a3c5580f3d620f18
- evidence_id: source-23
  kind: primary_source
  reference: source:pmc:PMC9586295-pnas-2206738119-sapp-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9586295.1/pnas.2206738119.sapp.pdf
    — Figure S9
  accessed_at: '2026-12-16T19:50:00.908262Z'
  support: context_only
  summary: The authors show measured bulk angular velocity against orientation in
    the vertical plane and fit the gravity and viscous resistance model. The fitted
    timescale is about ten seconds for this setting.
  snapshot_sha256: 6ae3c56121e44a79aeefc51fe570c4d6ef0c24144457ee2db3a76ced78a73ff3
assessments:
- assessment_id: definition
  area: identity
  topic: Torque balance and orientation
  outcome: supported
  summary: A tendency to recover vertical alignment can oppose rotation by the surrounding
    flow. The resulting swimming angle distinguishes the response from settling or
    a change in speed.
  target_ids:
  - traitmech:000583
  evidence_ids:
  - source-22
  - source-13
  - source-9
- assessment_id: motility
  area: graph
  topic: Radial spokes support propulsion
  outcome: supported
  summary: The pf-14 defect affects RSP3. Binding and rescue comparisons link spoke
    assembly to functional flagella and swimming. The swimming requirement leaves
    the steering mechanism open.
  target_ids:
  - traitmech:000583
  evidence_ids:
  - source-15
  - source-11
  - source-18
  - source-16
- assessment_id: direction
  area: graph
  topic: Tilt into downward flow
  outcome: supported
  summary: The cell distribution and separate velocity profile are consistent with
    a model in which rotating swimmers cross streamlines. The plume comparison alone
    does not measure single-cell torque.
  target_ids:
  - traitmech:000583
  evidence_ids:
  - source-17
  - source-16
  - source-10
  - source-8
- assessment_id: scope
  area: evidence
  topic: The wall and shear examples have different limits
  outcome: supported
  summary: The Heterosigma material distinguishes bulk reorientation from abrupt turns
    near a wall. The shear experiment shows that a sufficiently strong flow can disrupt
    vertical progress. Using the word gyrotactic alone is insufficient.
  target_ids:
  - traitmech:000583
  evidence_ids:
  - source-23
  - source-21
  - source-13
  - source-12
- assessment_id: reference
  area: grounding
  topic: RSP3 and the algal species
  outcome: supported
  summary: The entry and family name agree on radial spoke 3 in Chlamydomonas reinhardtii.
    DHC1 studies concern a different motor component. The Heterosigma search cannot
    justify assigning the algal reference to that species.
  target_ids:
  - traitmech:000583
  evidence_ids:
  - source-19
  - source-20
  - source-1
  - source-2
  - source-14
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 16 excerpt occurrences matched original files or indexed abstracts.
    The manifest covers 23 files, with 7 locally imported with publication pending,
    16 awaiting receipt verification. Each record has its own event history and a
    linked source revision. The check compared generated pages and search entries
    with the written records.
  target_ids:
  - traitmech:000583
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - source-18
  - source-19
  - source-20
  - source-21
  - source-22
  - source-23
findings: []
actions: []
links:
- research/gyrotaxis-causal-sources-2026-12-16.json
- research/gyrotaxis-causal-research-2026-12-16.md
- history/records/gyrotaxis/2026-12-16T195326Z-codex-b6a77b.yaml
limitations:
- The plume measurements compare cell distributions with a separate flow measurement
  in water. They do not follow the torque on an individual swimmer.
- RSP3 supports motility. The evidence does not assign it a specific role in sensing
  flow, detecting gravity or adjusting the balance of torques.
- The still-water and wall observations concern Heterosigma. Neither the turning near
  a wall nor the genetic evidence from Chlamydomonas can be transferred directly between
  species.
tags:
- microbiology
- microbial-motility
- gyrotaxis
- primary-evidence
```
