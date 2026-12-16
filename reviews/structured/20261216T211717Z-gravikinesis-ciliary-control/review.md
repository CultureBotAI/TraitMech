# How Paramecium adjusts active propulsion with orientation

- Review: 20261216T211717Z-gravikinesis-ciliary-control
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T11:26:15Z
- Finished UTC: 2026-12-16T21:17:17Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Orientation affects membrane potential in Paramecium. Changes in voltage can alter ciliary beating and thus swimming speed. The sign of the propulsion response depends on buoyancy and the population examined.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 799db8c1807e8b288bd17f819cb437cd4be359e8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000585 | data/traits/physiology/gravikinesis.yaml | maintained | gravikinesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000585 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000585 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000585 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000585 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000585 | The source check verified 17 native files and 12 excerpt occurrences. |
| candidate-science | passed | True | traitmech:000585 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000585 | The live reference check passed for UniProtKB:A0D7D2. |
| live-abstract-attempt-1 | failed | False | traitmech:000585 | 6 unresolved, 5 verified in abstracts, 1 absent from abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | traitmech:000585 | 4 unresolved, 8 verified in abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | passed | False | traitmech:000585 | 2 unresolved, 9 verified in abstracts, 1 absent from abstracts. The source checks matched each excerpt to the original files. The abstract comparison omits passages that only appear in full text. The two quotations from the single-cell study could not be resolved by the abstract service. Both were checked in the original publisher PDF. |

## Scientific And Domain Assessments

### Separating propulsion, direction and drift

identity: supported. Targets: traitmech:000585.

The single-cell comparison accounts for drift. The other species retains orientation sensitivity even when the sign pattern of propulsion changes. The definition accommodates both results.

### From angle to voltage and beat frequency

graph: supported. Targets: traitmech:000585.

A report of persistent voltage shifts and an independent estimate from propulsion provide different kinds of evidence. Hyperpolarization can change normal beat frequency in a separate voltage-clamp experiment.

### A candidate contribution to propulsion

graph: supported. Targets: traitmech:000585.

Perturbing LC1 reduced beat frequency and blunted the speed response to a hyperpolarizing stimulus. Applying that motor result to gravikinesis is a cross-study inference. Net load can change the sign of the response.

### Mutant sensitivity and molecular identity

evidence: supported. Targets: traitmech:000585.

The historical shape mutant has multiple phenotypes. Neither its propulsion response nor the deleted protein entry supports a unique molecular cause. The historical coding sequence does not resolve this issue.

### Resolving LC1 while retaining paralog uncertainty

grounding: supported. Targets: traitmech:000585.

A0D7D2 matches the cited transcript translation and a stock 51 protein at all positions. Another identically named candidate differs at six. This comparison identifies one product, while the reported intervention may affect related copies.

### Source coverage and record history

provenance: supported. Targets: traitmech:000585.

All 12 excerpt occurrences matched original files or indexed abstracts. The manifest covers 17 files, with 10 awaiting receipt verification, 7 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:parameciumdb:ptetraurelia-mac-51-annotation-v2-0-protein-fa; https://paramecium.i2bc.paris-saclay.fr/files/Paramecium/tetraurelia/51/annotations/ptetraurelia_mac_51/ptetraurelia_mac_51_annotation_v2.0.protein.fa — PTET.51.1.P0890123 | context_only | The Tfdp1a translation is 229 residues. Its sequence occurs once in the file. Seventy-two translations have this length. |
| source-2 | source:uniprot:taxonomy-5885-json; https://rest.uniprot.org/taxonomy/5885.json — Taxonomic identity | context_only | Taxon 5885 represents Paramecium caudatum at species level. Its parent is taxon 5884. |
| source-3 | doi:10.1242/jeb.65.2.427; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract | supports | Voltage clamp and cinematography linked membrane hyperpolarization under constant ionic conditions to regulation of normal ciliary beat frequency. Ionic effects depended on voltage control. |
| source-4 | doi:10.1016/s0273-1177(99)00164-7; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract | supports | The estimate of about one millivolt per g at low accelerations combines measurements of propulsion in gravity with separate electrophysiological calibration. The much higher acceleration result is an extrapolation. |
| source-5 | doi:10.1007/s001140050634; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract | supports | The authors report persistent millivolt shifts with orientation relative to gravity in Paramecium and connect polarization with changes in active propulsion. They report greatest sensitivity at horizontal orientation. |
| source-6 | doi:10.1046/j.1365-2958.2001.02634.x; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, complementation | context_only | The authors cloned a determinant of cell form and cortical and nuclear organization by functional rescue. They describe a predicted cyclophilin domain and RNA recognition motif. |
| source-7 | source:uniprot:Q9BHM3-json; https://rest.uniprot.org/uniprotkb/Q9BHM3.json — Accession status | context_only | UniProtKB marks this accession as deleted because it was outside a reference proteome. It retains a UniParc cross-reference but returns no current sequence or active replacement in this response. |
| source-8 | doi:10.1242/jeb.203.6.1059; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, orientation | supports | Both populations oriented against the acceleration. The mutant showed stronger orientation. This directional observation alone cannot establish modulation of propulsion. |
| source-9 | source:uniprot:kin241-5888-json; https://rest.uniprot.org/uniprotkb/search — Name and gene query | context_only | UniProtKB returned zero results for the specified gene-name and text search in taxon 5888. The indexed mutation name does not supply the required accession. |
| source-10 | source:ena:AJ409115-embl; https://www.ebi.ac.uk/ena/browser/api/embl/AJ409115 — ENA record and coding annotation | context_only | The deposited translation CAC35733.1 is 695 residues long. The historical cross-reference points to Q9BHM3. The annotation identifies the cyclophilin and RNA binding protein. |
| source-11 | doi:10.1242/dev.115.1.319; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, cell shape and cortical organization | context_only | The mutation affects many properties, including cell shape and basal body organization. Changes in both the structure and duplication of basal bodies were observed. |
| source-12 | doi:10.1073/pnas.0601839103; https://pmc.ncbi.nlm.nih.gov/articles/PMC1559751/ — Fig 2 and passive model | supports | The authors estimate sedimentation from 120 immobilized P. caudatum cells. The directional swimming velocities fall inside the passive predictions. |
| source-13 | source:uniprot:A0D7D2-json; https://rest.uniprot.org/uniprotkb/A0D7D2.json — Sequence and accessions | context_only | This unreviewed entry is linked to the cited transcript through XP_001446346.1. Both proteins and one stock 51 translation are identical over 201 residues. The entry names GSPATT00001991001, taxon 5888 and proteome UP000000600. |
| source-14 | source:uniprot:5888-odalcandidates-json; https://rest.uniprot.org/uniprotkb/search — Query and lengths | context_only | The search returned 24 entries. Two carry a dynein axonemal light chain 1 label and have a length of 201 amino acids. |
| source-15 | doi:10.1128/EC.05279-11; https://pmc.ncbi.nlm.nih.gov/articles/PMC3346433/ — Results, locus and off-target analysis | supports | The paper identifies XM_001446309. Its analysis counts the target and two related genes in the same group of potential matches. The authors consider an unrelated candidate unlikely to contribute. |
| source-16 | source:ncbi:nuccore-XM_001446309-genbank; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — RefSeq features | context_only | The current transcript version points to XP_001446346.1, a 201-residue protein linked to A0D7D2. The source is labeled stock d4-2 and the product is uncharacterized. |
| source-17 | doi:10.2187/bss.20.44; https://www.jstage.jst.go.jp/article/bss/20/2/20_2_44/_pdf — p. 45, Fig 1 and Results | supports | Each P. caudatum cell was scored for upwards and downwards swimming. Its own passive drift after immobilization was used to estimate the ratio of propulsive speeds. |

## Limits And Additional Notes

- Membrane voltage, ciliary beating and gravity-dependent propulsion were assessed in separate experiments. Connecting them is a physiological interpretation. The identity of the gravity sensor remains open.
- The ODAL1 perturbation could affect closely related copies. The reference example identifies one exact translation. It does not establish a requirement for any one protein during gravikinesis.
- The index in the single-cell experiment depends on the swimming pattern and the density of the medium. The text and Table 1 report different counts for straight swimmers, so the record does not pool them.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T211717Z-gravikinesis-ciliary-control
kind: record
repository: culturebotai/TraitMech
title: How Paramecium adjusts active propulsion with orientation
started_at: '2026-12-16T11:26:15Z'
finished_at: '2026-12-16T21:17:17Z'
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
summary: Orientation affects membrane potential in Paramecium. Changes in voltage
  can alter ciliary beating and thus swimming speed. The sign of the propulsion response
  depends on buoyancy and the population examined.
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
    role: target
  - path: data/traits/physiology/gyrotaxis.yaml
    sha256: 47aceca2500dead956ebede4b3e1416e2b2f4f3bc9b0d4212144f847fd201e4e
    role: context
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
  - path: history/records/gravikinesis/2026-12-16T195342Z-codex-608634.yaml
    sha256: 07dc3178415714c09fcdfe4257eb30543ac40febe926037d1d69108fea06e0c7
    role: context
  - path: history/records/gyrotaxis/2026-10-04T011922Z-codex-f70d7f.yaml
    sha256: 793f651e3c937d05a6fc82c0e7e714e1c0f993c3486d8fc656d4696e95cc697b
    role: context
  - path: history/records/gyrotaxis/2026-10-04T014312Z-codex-e3aeb6.yaml
    sha256: e7ac11a433fe074a97511e16d9a10af07c2ca5f88d58105378d4f7f115570096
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
  - path: pages/traits/physiology/gravikinesis.html
    sha256: d3380c4f416bc34a1d1d44806ea19302ebe52e7a555010a0697bd080e1cb3705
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
  - path: research/gravikinesis-causal-research-2026-12-16.md
    sha256: cc4274750070feeab25bb33d0eb77de20d8e8f7b570c062376f2c79ac4884fd5
    role: context
  - path: research/gravikinesis-causal-sources-2026-12-16.json
    sha256: df348dc77eb0f864c939496006fb01302c0bcfb2bdbc65851925e0a94e50cffb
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
  path: data/traits/physiology/gravikinesis.yaml
  target_id: traitmech:000585
  label: gravikinesis
  ownership_note: Check active propulsion after correction for passive drift, ciliary
    control and the limits of any molecular assignment.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000585
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The transduction pathway, requirement for any one LC1 copy and direct
      attribution of mutant responses to a specific protein remain open.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000585
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000585
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000585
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
  - traitmech:000585
  command: uv run --offline python .temp/causal-20261210/verify_mechanics_products_v1.py
    mechanics v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 17 native files and 12 excerpt occurrences.
  target_ids:
  - traitmech:000585
  command: uv run --offline python .temp/causal-20261210/verify_mechanics_propulsion_sources_v1.py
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
  - traitmech:000585
  command: uv run --offline python .temp/causal-20261210/check_mechanics_candidates_v1.py
    mechanics check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:A0D7D2.
  target_ids:
  - traitmech:000585
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/gkin-canary-v2 --out .temp/causal-20261210/gkin-canary-uniprot-v2.tsv
    --accession A0D7D2
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 6 unresolved, 5 verified in abstracts, 1 absent from abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - traitmech:000585
  command: just verify-snippets --record .temp/causal-20261210/gkin-record-draft-v2.yaml
    --out .temp/causal-20261210/gkin-live-snippets.tsv --delay 65
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 4 unresolved, 8 verified in abstracts. The original-source checks are recorded
    separately.
  target_ids:
  - traitmech:000585
  command: just verify-snippets --record .temp/causal-20261210/gkin-record-draft-v2.yaml
    --out .temp/causal-20261210/gkin-live-snippets-v2.tsv --delay 117
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: passed
  required: false
  summary: 2 unresolved, 9 verified in abstracts, 1 absent from abstracts. The source
    checks matched each excerpt to the original files. The abstract comparison omits
    passages that only appear in full text. The two quotations from the single-cell
    study could not be resolved by the abstract service. Both were checked in the
    original publisher PDF.
  target_ids:
  - traitmech:000585
  command: just verify-snippets --record .temp/causal-20261210/gkin-record-draft-v2.yaml
    --out .temp/causal-20261210/gkin-live-snippets-v3.tsv --delay 158
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:parameciumdb:ptetraurelia-mac-51-annotation-v2-0-protein-fa
  locator: https://paramecium.i2bc.paris-saclay.fr/files/Paramecium/tetraurelia/51/annotations/ptetraurelia_mac_51/ptetraurelia_mac_51_annotation_v2.0.protein.fa
    — PTET.51.1.P0890123
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: context_only
  summary: The Tfdp1a translation is 229 residues. Its sequence occurs once in the
    file. Seventy-two translations have this length.
  snapshot_sha256: 6f49ff5b4add1f25829bfa8bee5ec6f0d863685213586650e986382fd9d90f28
- evidence_id: source-2
  kind: database
  reference: source:uniprot:taxonomy-5885-json
  locator: https://rest.uniprot.org/taxonomy/5885.json — Taxonomic identity
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: context_only
  summary: Taxon 5885 represents Paramecium caudatum at species level. Its parent
    is taxon 5884.
  snapshot_sha256: d36b550ff9718645ed7a8ec756c7e679ef5c317ab32e684f2d9133f666393a46
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1242/jeb.65.2.427
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: supports
  summary: Voltage clamp and cinematography linked membrane hyperpolarization under
    constant ionic conditions to regulation of normal ciliary beat frequency. Ionic
    effects depended on voltage control.
  snapshot_sha256: 67168ec656ed5ac53810233d73dd1f424bf4c969f857dbbdc447fffbe19ef5dd
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1016/s0273-1177(99)00164-7
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: supports
  summary: The estimate of about one millivolt per g at low accelerations combines
    measurements of propulsion in gravity with separate electrophysiological calibration.
    The much higher acceleration result is an extrapolation.
  snapshot_sha256: 28c9240d6f85b0e5bd9843f2fac1a4441434bade5638c8e937a064fab6d716ae
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1007/s001140050634
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Scientific abstract
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: supports
  summary: The authors report persistent millivolt shifts with orientation relative
    to gravity in Paramecium and connect polarization with changes in active propulsion.
    They report greatest sensitivity at horizontal orientation.
  snapshot_sha256: 12f42fac3d7f5aded7a19742d918424c1d0500e805a33f76a6c89d57a3113426
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1046/j.1365-2958.2001.02634.x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, complementation
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: context_only
  summary: The authors cloned a determinant of cell form and cortical and nuclear
    organization by functional rescue. They describe a predicted cyclophilin domain
    and RNA recognition motif.
  snapshot_sha256: 937ceac8069df27b9bcad712b80918f287270503e71babc435b37f1807e679da
- evidence_id: source-7
  kind: database
  reference: source:uniprot:Q9BHM3-json
  locator: https://rest.uniprot.org/uniprotkb/Q9BHM3.json — Accession status
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: context_only
  summary: UniProtKB marks this accession as deleted because it was outside a reference
    proteome. It retains a UniParc cross-reference but returns no current sequence
    or active replacement in this response.
  snapshot_sha256: 3a7194d50c7e8f107b6eb3bb322da77746bf0e98e46902d306f4a4719346538f
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1242/jeb.203.6.1059
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, orientation
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: supports
  summary: Both populations oriented against the acceleration. The mutant showed stronger
    orientation. This directional observation alone cannot establish modulation of
    propulsion.
  snapshot_sha256: 9d12514d59c1cde31b23169284d55d9d7d97c27bcbbd63c47be76d7f36a4a9ce
- evidence_id: source-9
  kind: database
  reference: source:uniprot:kin241-5888-json
  locator: https://rest.uniprot.org/uniprotkb/search — Name and gene query
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: context_only
  summary: UniProtKB returned zero results for the specified gene-name and text search
    in taxon 5888. The indexed mutation name does not supply the required accession.
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-10
  kind: database
  reference: source:ena:AJ409115-embl
  locator: https://www.ebi.ac.uk/ena/browser/api/embl/AJ409115 — ENA record and coding
    annotation
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: context_only
  summary: The deposited translation CAC35733.1 is 695 residues long. The historical
    cross-reference points to Q9BHM3. The annotation identifies the cyclophilin and
    RNA binding protein.
  snapshot_sha256: b80d0ff4f033d8ea206620d5b77f8b9c7fa553b161460dc1158fe739b86f460f
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1242/dev.115.1.319
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, cell
    shape and cortical organization
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: context_only
  summary: The mutation affects many properties, including cell shape and basal body
    organization. Changes in both the structure and duplication of basal bodies were
    observed.
  snapshot_sha256: af5074dec91af216183851b1a3702b4a9841993f2bc1843466d73ec84c823832
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1073/pnas.0601839103
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1559751/ — Fig 2 and passive model
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: supports
  summary: The authors estimate sedimentation from 120 immobilized P. caudatum cells.
    The directional swimming velocities fall inside the passive predictions.
  snapshot_sha256: ae042483c4ac018eb42c21d785e73031080ec3b07d4fc2ecd717c7a638768fe8
- evidence_id: source-13
  kind: database
  reference: source:uniprot:A0D7D2-json
  locator: https://rest.uniprot.org/uniprotkb/A0D7D2.json — Sequence and accessions
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: context_only
  summary: This unreviewed entry is linked to the cited transcript through XP_001446346.1.
    Both proteins and one stock 51 translation are identical over 201 residues. The
    entry names GSPATT00001991001, taxon 5888 and proteome UP000000600.
  snapshot_sha256: 4e675e8df6d160e7fb0ecfff204eab152dbf9e564eca293dd980c7cc65e918b0
- evidence_id: source-14
  kind: database
  reference: source:uniprot:5888-odalcandidates-json
  locator: https://rest.uniprot.org/uniprotkb/search — Query and lengths
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: context_only
  summary: The search returned 24 entries. Two carry a dynein axonemal light chain
    1 label and have a length of 201 amino acids.
  snapshot_sha256: a8aee98cc5d19d361d18b0d8c25d178a387a059e34166464483a763832332b94
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1128/EC.05279-11
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3346433/ — Results, locus and
    off-target analysis
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: supports
  summary: The paper identifies XM_001446309. Its analysis counts the target and two
    related genes in the same group of potential matches. The authors consider an
    unrelated candidate unlikely to contribute.
  snapshot_sha256: 21b8da18b7bad4f466ca685de5db952850432e4f07ae7662701f32379cd955c7
- evidence_id: source-16
  kind: database
  reference: source:ncbi:nuccore-XM_001446309-genbank
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — RefSeq features
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: context_only
  summary: The current transcript version points to XP_001446346.1, a 201-residue
    protein linked to A0D7D2. The source is labeled stock d4-2 and the product is
    uncharacterized.
  snapshot_sha256: b2556c596a64576225383ad40f8da73af0f7e8fd8bef2c6cd214f82840f7b41b
- evidence_id: source-17
  kind: primary_source
  reference: doi:10.2187/bss.20.44
  locator: https://www.jstage.jst.go.jp/article/bss/20/2/20_2_44/_pdf — p. 45, Fig
    1 and Results
  accessed_at: '2026-12-16T19:50:59.410089Z'
  support: supports
  summary: Each P. caudatum cell was scored for upwards and downwards swimming. Its
    own passive drift after immobilization was used to estimate the ratio of propulsive
    speeds.
  snapshot_sha256: 3205423ac8e5d09a9ec845fcdad04b0b3427385645171f8c264605ea1a67d0af
assessments:
- assessment_id: definition
  area: identity
  topic: Separating propulsion, direction and drift
  outcome: supported
  summary: The single-cell comparison accounts for drift. The other species retains
    orientation sensitivity even when the sign pattern of propulsion changes. The
    definition accommodates both results.
  target_ids:
  - traitmech:000585
  evidence_ids:
  - source-17
  - source-8
- assessment_id: voltage
  area: graph
  topic: From angle to voltage and beat frequency
  outcome: supported
  summary: A report of persistent voltage shifts and an independent estimate from
    propulsion provide different kinds of evidence. Hyperpolarization can change normal
    beat frequency in a separate voltage-clamp experiment.
  target_ids:
  - traitmech:000585
  evidence_ids:
  - source-5
  - source-4
  - source-3
- assessment_id: motor
  area: graph
  topic: A candidate contribution to propulsion
  outcome: supported
  summary: Perturbing LC1 reduced beat frequency and blunted the speed response to
    a hyperpolarizing stimulus. Applying that motor result to gravikinesis is a cross-study
    inference. Net load can change the sign of the response.
  target_ids:
  - traitmech:000585
  evidence_ids:
  - source-15
  - source-3
  - source-12
- assessment_id: scope
  area: evidence
  topic: Mutant sensitivity and molecular identity
  outcome: supported
  summary: The historical shape mutant has multiple phenotypes. Neither its propulsion
    response nor the deleted protein entry supports a unique molecular cause. The
    historical coding sequence does not resolve this issue.
  target_ids:
  - traitmech:000585
  evidence_ids:
  - source-8
  - source-11
  - source-6
  - source-10
  - source-7
  - source-9
- assessment_id: reference
  area: grounding
  topic: Resolving LC1 while retaining paralog uncertainty
  outcome: supported
  summary: A0D7D2 matches the cited transcript translation and a stock 51 protein
    at all positions. Another identically named candidate differs at six. This comparison
    identifies one product, while the reported intervention may affect related copies.
  target_ids:
  - traitmech:000585
  evidence_ids:
  - source-15
  - source-13
  - source-16
  - source-14
  - source-1
  - source-2
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 12 excerpt occurrences matched original files or indexed abstracts.
    The manifest covers 17 files, with 10 awaiting receipt verification, 7 locally
    imported with publication pending. Each record has its own event history and a
    linked source revision. The check compared generated pages and search entries
    with the written records.
  target_ids:
  - traitmech:000585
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
findings: []
actions: []
links:
- research/gravikinesis-causal-sources-2026-12-16.json
- research/gravikinesis-causal-research-2026-12-16.md
- history/records/gravikinesis/2026-12-16T195342Z-codex-608634.yaml
limitations:
- Membrane voltage, ciliary beating and gravity-dependent propulsion were assessed
  in separate experiments. Connecting them is a physiological interpretation. The
  identity of the gravity sensor remains open.
- The ODAL1 perturbation could affect closely related copies. The reference example
  identifies one exact translation. It does not establish a requirement for any one
  protein during gravikinesis.
- The index in the single-cell experiment depends on the swimming pattern and the
  density of the medium. The text and Table 1 report different counts for straight
  swimmers, so the record does not pool them.
tags:
- microbiology
- microbial-motility
- gravikinesis
- primary-evidence
```
