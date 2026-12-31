# How urea hydrolysis can raise pH

- Review: 20261217T061247Z-urease-intermediates-and-net-chemistry
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T21:22:43Z
- Finished UTC: 2026-12-17T06:12:47Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Urease produces ammonia and carbamate. Spontaneous decomposition releases another ammonia equivalent. Proton transfer in water explains the rise in pH. Carbonic anhydrase can influence mineral formation in a separate reaction.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9b38097835626dbb2f446c50ad58669364033455.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000077 | data/traits/physiology/urease_activity.yaml | maintained | urease activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000077 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000077 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000077 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000077 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000077 | The source check verified 10 retained files and 26 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000077 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000077 | The live reference check passed for UniProtKB:P41020, UniProtKB:P41021, UniProtKB:P41022. |
| live-abstract-attempt-1 | failed | False | traitmech:000077 | 26 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | traitmech:000077 | 26 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | traitmech:000077 | 26 unresolved. The article text, chemical equations, model caption and original structure record cover information that is absent from the indexed abstracts. The old subunit quotation comes from the title of the structure paper. The live abstract service returned HTTP 503 across 3 attempts. The final check left 8 references unresolved. The independent source checks below provide the evidence for these excerpts. |

## Scientific And Domain Assessments

### Which reaction actually releases ammonia

graph: supported. Targets: traitmech:000077.

The first enzymatic step releases ammonia and carbamate. The second ammonia equivalent appears on spontaneous breakdown. The two review conventions describe the overall carbon product in different acid-base forms.

### Why hydroxide can appear in an overall equation

graph: supported. Targets: traitmech:000077.

The model in Figure 2C describes ammonia accepting a proton from water. Equation 7 in the limestone study and RHEA:20557 are compatible once water and protons are accounted for. The culture study reports a rise in pH.

### What the structure establishes

grounding: supported. Targets: traitmech:000077.

Chains A, B and C correspond to the gamma, beta and alpha subunits. The gamma sequence includes an N-terminal modification and the beta mapping begins at residue 5. Direct comparison of the alpha sequences gives eight differing positions.

### Which enzyme changes carbonate buffering

graph: supported. Targets: traitmech:000077.

Carbonic anhydrase catalyzes a separate reversible reaction. In the hydration direction the carbon comes from dissolved carbon dioxide. The mineral comparison concerns a calcium-containing system.

### How activity was measured

identity: supported. Targets: traitmech:000077.

The extract assay measures release of ammonia from urea. A change of pH in a culture is a downstream observation affected by other processes.

### Source coverage and record history

provenance: supported. Targets: traitmech:000077.

All 26 excerpt occurrences matched the retained sources. The manifest covers 10 files, with 10 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/mr.59.3.451-480.1995; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, first two sentences | supports | Hydrolysis yields ammonia and carbamate, followed by spontaneous production of another ammonia equivalent and inorganic carbon. |
| source-2 | doi:10.1128/mr.53.1.85-108.1989; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, first sentence and enzyme description | supports | The review names ammonia and carbon dioxide and describes nickel and multiple subunits. This is a net account including the spontaneous reaction. |
| source-3 | doi:10.1186/s12934-020-1281-z; https://pmc-oa-opendata.s3.amazonaws.com/PMC6979283.1/PMC6979283.1.xml — Measurement of intracellular urease | supports | The authors quantified ammonia liberated from urea in cell extracts. |
| source-4 | doi:10.1074/jbc.r112.446526; https://pmc.ncbi.nlm.nih.gov/articles/PMC3650357/ — Introductory reaction, paragraph 6 | supports | Urease initially produces ammonia and carbamic acid. The latter subsequently decomposes to give more ammonia and bicarbonate. |
| source-5 | doi:10.1016/s0969-2126(99)80026-4; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Reaction | supports | The authors identify enzymatic hydrolysis of urea and describe the two-nickel center. |
| source-6 | source:pdb:2UBP-cif; https://files.rcsb.org/download/2UBP.cif — Citation and chain mapping | context_only | The structure cites PMID 10368287. The database sequence mappings assign P41022 to A, P41021 to B and P41020 to C. The author site description identifies the two-nickel center. |
| source-7 | source:uniprot:2ubp-urease-three-subunits-json; https://rest.uniprot.org/uniprotkb/search — Alpha and gamma | context_only | The alpha subunit P41020 maps to C and gamma P41022 maps to A in the structure. |
| source-8 | doi:10.1371/journal.pone.0212990; https://pmc-oa-opendata.s3.amazonaws.com/PMC6467371.1/PMC6467371.1.xml — Section 3.3, equations 7 and 8 | supports | The first equation includes ammonium and hydroxide after accounting for water. The next equation describes precipitation with calcium and bicarbonate. |
| source-9 | doi:10.1128/aem.01794-22; https://pmc.ncbi.nlm.nih.gov/articles/PMC10467343/ — Figure 2B and C, model caption | supports | Ammonia accepts protons from water, increasing alkalinity. A portion of bicarbonate becomes carbonate. The authors illustrate a model for S. pasteurii. |
| source-10 | doi:10.1021/acs.est.3c06617; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, comparison of urease and carbonic anhydrase | supports | The authors report a change in bicarbonate following hydration by carbonic anhydrase and describe its buffering role. |

## Limits And Additional Notes

- The whole reaction and the individual conversions are two representations of the same chemistry. Adding their outputs would double count the products.
- The 2UBP chain assignments identify subunits. Direct positional comparison of its alpha chain with P41020 shows eight differences, including the complications of a historical sequence and a modified site.
- Calcium carbonate precipitation requires appropriate solution chemistry. The study of carbon dioxide hydration concerns its mineral phase.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261217T061247Z-urease-intermediates-and-net-chemistry
kind: record
repository: culturebotai/TraitMech
title: How urea hydrolysis can raise pH
started_at: '2026-12-16T21:22:43Z'
finished_at: '2026-12-17T06:12:47Z'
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
summary: Urease produces ammonia and carbamate. Spontaneous decomposition releases
  another ammonia equivalent. Proton transfer in water explains the rise in pH. Carbonic
  anhydrase can influence mineral formation in a separate reaction.
source:
  git_revision: 9b38097835626dbb2f446c50ad58669364033455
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
    sha256: 84e73bdec339579d02f42446fdcc0c1b667530b196576567af7a36ac2dff23f8
    role: context
  - path: app/dashboard/priority.json
    sha256: 6dbb0f403012b7b6cb4851eebf4ca5e204d0d1681b38bc0e2738fba162f94750
    role: context
  - path: app/discussions/data.js
    sha256: 0a60357cf457212c00f69da4e82d52622c18b0ad3af0fe2d9bd5cda891151dcb
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/cellulolysis.yaml
    sha256: 55c30b7b633fae1b67a24e8045c60ee44c2c963bcd8b8e49d230b1306236a671
    role: context
  - path: data/traits/morphology/fungal_internal_mycorrhizal_vesicle_formation.yaml
    sha256: 59a79492d77b66c6afa12d376bdc5501e78ae16e89cd99f0daef9d8638addc54
    role: context
  - path: data/traits/morphology/fungal_peloton_formation.yaml
    sha256: d8e284aa2ef14f6117f7363b96a5478ffe7570591719d5fbe73b219687fc81b1
    role: context
  - path: data/traits/other/rhizoid_colony.yaml
    sha256: e1610002faf41335d34914d00ecdc127d48c0d68c0915804890352776eee1644
    role: context
  - path: data/traits/physiology/bioluminescence.yaml
    sha256: 936cb8429469d66798b26d3a9867b48fcb6dab793734b8bd015e53d01b314862
    role: context
  - path: data/traits/physiology/oxidase_activity.yaml
    sha256: feafad171e89a9ae22d862232c934fa1ea03443717f760e50e3174662ab5ca12
    role: context
  - path: data/traits/physiology/urease_activity.yaml
    sha256: 16998b754fb3bb6a62d1eefa735214c24ac636dedcf2823476b72b95f492eefa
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
  - path: history/records/fungal_internal_mycorrhizal_vesicle_formation/2026-10-07T231455Z-codex-a36f36.yaml
    sha256: cce57499480dd9790cbd44d543c3fc4dc51d9e6a1859286d87a78fa63431b7af
    role: context
  - path: history/records/fungal_peloton_formation/2026-10-07T154401Z-codex-7975cf.yaml
    sha256: 5e49a26dafc49d06ee9f95b3f31935dd27d563959841e3482d1d146c6431d80a
    role: context
  - path: history/records/oxidase_activity/2026-08-31T104604Z-codex-b42a98.yaml
    sha256: ede186f78ed030bdf5364a17ba1d59133e9dadfe3da17f99c70f859cfeb2955f
    role: context
  - path: history/records/rhizoid_colony/2026-09-11T124801Z-codex-6fa972.yaml
    sha256: e729c6f13e4fb5cfed534e6b47f393f2c0b9fde219a62cc267594bbefff2fe05
    role: context
  - path: history/records/urease_activity/2026-12-17T050905Z-codex-f5f189.yaml
    sha256: 308cd95d0c8146541b7b5e9f153f974b64debf8ba2eb19204119d6eba9c252dd
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: d7d3056028ae91ae28e650818fb71caf48587d91720127b9903d0072517852ca
    role: context
  - path: pages/category/physiology.html
    sha256: 7c1a2684acd4e38aca59d09b966d4d71fa9806f2eb6ad6e729a4e5619c26dac3
    role: context
  - path: pages/data/traits.json
    sha256: c13209d95e1a03b016f77425c90ac063823d2d199a3895a938731bd51641a18e
    role: context
  - path: pages/traits/physiology/urease_activity.html
    sha256: ce805c10b484271dbdd702658fafa07342db4d2865dc16684b4af4e8d01c9230
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 804dab7ec9ffdc413b1c83c7ac0559530ab4236a1316555e41274e710985f291
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 8e14a20c16025db892ecaede08c900ee52d3118867f04f3b9c2481513822d0d4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 4886a099f06b84ffbefa20a8b106fcac2148675da57b1842512ba1fd1a41f943
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 3ee73f144b62087e122689a4d3f5baf2b48abce383211f2bd773cb8e63d8d158
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1219c4d12c2dc1ba3b1cfac4de8b524e338ed39a8f9cb8061b9780cb0c24bc02
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 44b94f4b024c76632e003cdab2a7b9937585c302577f999358e6e16cf6d4f2f7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 422caca5e405c81c92732cedebf3ec653e2325352982e3fc783c25e791f9a1b9
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 2bf38a05b2a617b06ddb4b506e40227a38cd540d3311299a337992d6a48b1f19
    role: context
  - path: research/acid_phosphatase_activity-causal-sources-2026-12-12.json
    sha256: 5fd95bf71d587e98884319e55e69487fe04ef8e715f57eae25d2cc6430ed95df
    role: context
  - path: research/aerobic-causal-sources-2026-12-12.json
    sha256: 700a2750e6a2be31cd994f9d7327e441a45008259e2dd66d0b4e4dabf9b1855f
    role: context
  - path: research/alkaline_phosphatase_activity-causal-sources-2026-12-13.json
    sha256: 441117d8f1a401ec1b9c54aac6544e44e5701cc32ae641652c0db60fe0faed46
    role: context
  - path: research/beta_glucosidase_activity-causal-sources-2026-12-13.json
    sha256: d81e94283f19b56bdb88adfdc512289e96ce26402095d50a1ce815a5c15216eb
    role: context
  - path: research/chemotropism-causal-sources-2026-12-14.json
    sha256: 6370d21ca7e9042e8fa7e664d548a02fe42a82cae30dd5a958ef474f1d261e8e
    role: context
  - path: research/filamentous_colony-causal-sources-2026-12-13.json
    sha256: d14f599e796748ade4ec01f7a042f75af153e81223ecfac95bc40e7ef8588e1e
    role: context
  - path: research/fungal_arbuscule_formation-causal-sources-2026-12-14.json
    sha256: ed50cd5c8d89ebe66286015fc36b4f11e96e662bb9014b0bf22c94e6aa015e7b
    role: context
  - path: research/gravitropism-causal-sources-2026-12-16.json
    sha256: 1e37391c5db10a15b0c0de0765c6bb3abdce3d142bf0422c041f2f2da706ccee
    role: context
  - path: research/iodate-causal-sources-2026-12-11.json
    sha256: 2e68d166faf7048a6976107a8b73eb7f69880290b144cefb7c0ff6d604fa5800
    role: context
  - path: research/iron-oxidation-causal-sources-2026-12-11.json
    sha256: 8f27f9270f12fe548c65529b673194fd001357ec60c614a597bf071259fa45d1
    role: context
  - path: research/leucine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: b309afe0524a1245304b2ccb27a69d08e29c27415d97bd9842e9133186c1c84a
    role: context
  - path: research/manganese-oxidation-causal-research-2026-12-11.md
    sha256: d902479253d129407e2a51240a8e6923eabe649df3e1a407cfc6c8f368e87196
    role: context
  - path: research/metabolism-causal-sources-2026-12-12.json
    sha256: ea343eb1acd0a92cc76677dabc6620cc4d8992bae52d8c9dd2d5a730ee483c82
    role: context
  - path: research/oxphos-causal-sources-2026-12-12.json
    sha256: 74f727546e7e07e6dc6e4c5ab89207739cf5eb3eee229939d1d90091a1930ee4
    role: context
  - path: research/respiration-causal-sources-2026-12-12.json
    sha256: ef1ea67fd2e881b26ce045060509c396bdb750c0a2791845baf1149846e0438c
    role: context
  - path: research/traits/ecology/animal_pathogen-deep-research-falcon.md
    sha256: fafcaa4b0e0df39997876ace93df196db8b9a5ead69d923d377ad827f299b340
    role: context
  - path: research/traits/ecology/pathogenic_to_host-deep-research-falcon.md
    sha256: 1ed6a9dfdfdab722d0fb1a21da184cbbb32191332120aea4651fed3d27096a6a
    role: context
  - path: research/traits/environment/aerotolerant-deep-research-falcon.md
    sha256: 6d95564ab53550b2e9fa6173be208f68ed0f085d4432d5a569931d12695d8a35
    role: context
  - path: research/traits/environment/alkaphilic-deep-research-falcon.md
    sha256: a0d748c9153accca56f4603846f603906cd5fc136e0de345f55157b777025f0f
    role: context
  - path: research/traits/environment/copper_tolerant-deep-research-falcon.md
    sha256: a13f3a85b8bf51a8148e9b13f033409c2e837800c9d47ab1ac0faaf746960d4d
    role: context
  - path: research/traits/environment/facultatively_alkaphilic-deep-research-falcon.md
    sha256: 9431f3d5ff996985b719c667a6923851d310b588245b7c1076d4e251c54e4468
    role: context
  - path: research/traits/environment/halotolerant-deep-research-falcon.md
    sha256: 21918dcda47254d435804be36612295c0c6052677007c87b14853c07e18cc08f
    role: context
  - path: research/traits/environment/oxygen_preference-deep-research-falcon.md
    sha256: 7652f996d6e0d4e3df5588844ec6858738265684d5ac3024a95b820d595c524a
    role: context
  - path: research/traits/environment/ph_delta-deep-research-falcon.md
    sha256: 0fe1ac9cfc13a0d0d4e96a68367dc9066a84554eb8369b11349da29b836dc069
    role: context
  - path: research/traits/environment/ph_delta_high-deep-research-falcon.md
    sha256: 456653650b85e51c03f46c9bf8f45470f010d35745b5a2f5dbf54e0856b05e9b
    role: context
  - path: research/traits/environment/ph_growth_preference-deep-research-falcon.md
    sha256: 5aebb2859d000bff184a51d7096da9ffbfd9719e595a0c07e919314ad4c44cda
    role: context
  - path: research/traits/environment/ph_range-deep-research-falcon.md
    sha256: 0d3610a41b925db710c92320b754237bed4f8c435f3b0608d3198c3fdd9e21dc
    role: context
  - path: research/traits/environment/ph_range_low-deep-research-falcon.md
    sha256: a9d2d36a3b7e1cbe5d6cb6dab50577315df72fc835514366d60c0f087238ab13
    role: context
  - path: research/traits/metabolism/aerobic_respiration-deep-research-falcon.md
    sha256: e2e3062f2c310e5f438c01eea2cdc0b4e34326ab0e47e00a8f50d38e28c4b8ef
    role: context
  - path: research/traits/metabolism/biopolymer_degradation-deep-research-falcon.md
    sha256: 1176a9ec1d56849c655e4c14ae3d159bdca9b1f013aefea20f976bfa474a005c
    role: context
  - path: research/traits/metabolism/cellulolysis-deep-research-codex.md
    sha256: aaceaf88c5a6e4be31e0c67ef0d06bc0adfb4718cd394d11974c9afc6505fd1f
    role: context
  - path: research/traits/metabolism/cellulolysis-deep-research-falcon.md
    sha256: 3a0efac818030dfc8d47176be71fbcb393cc257da4f6cdd9ad5cdba28dfd534a
    role: context
  - path: research/traits/metabolism/electron_transfer-deep-research-falcon.md
    sha256: 796bd8d89fcdf7933dccf1d1beeb55c811e39ebaaedd2282629413f3ed159aa4
    role: context
  - path: research/traits/metabolism/lignin_degradation-deep-research-falcon.md
    sha256: 6175a1f3fd53b8a262307c38d1c7d2464756de7def9f76a8fcbd1c180375437f
    role: context
  - path: research/traits/metabolism/nitrogen_fixation-deep-research-falcon.md
    sha256: e6c9f9990f039ef2a98ad249cb34467c3b6fbd81f8f2e4b0c339e75331346e52
    role: context
  - path: research/traits/metabolism/respiration-deep-research-falcon.md
    sha256: d7e48eecdfc2ed624424f1218c566f1c74921789aa13cf540372678d7ddcf57f
    role: context
  - path: research/traits/morphology/pigmentation-deep-research-falcon.md
    sha256: 6cf45098ce80fa55247394aa7cc236b8178cb8f7a83877648507b817426945cf
    role: context
  - path: research/traits/physiology/bioluminescence-deep-research-falcon.md
    sha256: fdb87b4bafc7c54fb47e7c77d44cd7c46ff5217d8f47eb34e60ac59c9c7c36d9
    role: context
  - path: research/traits/physiology/catalase_activity-deep-research-falcon.md
    sha256: fa1f4637a3058972cadc7d6450a6721fef0f9afe184e99f5694feac96516f3ed
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/dormancy-deep-research-falcon.md
    sha256: 9ceda2bc5429e20d987cd362bd194047f54c964327a01a0ce25ef2bb0b232f45
    role: context
  - path: research/traits/physiology/oxidase_activity-deep-research-falcon.md
    sha256: abde5ccb0056197c952d77c72069d4aaea4bc9aae1aa1f9e6b219be8e9fc103b
    role: context
  - path: research/traits/physiology/quorum_sensing-deep-research-falcon.md
    sha256: e1afb3afacf2785c6b7b1f21c8fee1a63a048d33e6931cbd717d73909f56239c
    role: context
  - path: research/traits/physiology/urease_activity-deep-research-falcon.md
    sha256: b8086c28e2142144e4caf87dedf036396f470ddf8555ec8bb32d0c8ab53c3c93
    role: context
  - path: research/urease_activity-causal-research-2026-12-17.md
    sha256: 225139e51454685d5a7fb5a3993914e7ca0da11a05bbccbeadc2eaa9cca0861b
    role: context
  - path: research/urease_activity-causal-sources-2026-12-17.json
    sha256: dd764b8e3df6a1465161955d9f58bfe34279643768d4c607e9428c4c1effc412
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T161000Z-cycle2-stage5-remediated-records-review/review.yaml
    sha256: 82013a9eaa4b6c8ca7c8a3c87e1dff18d3069939291a8e1ead35398471d16e48
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261024T025000Z-cycle3-stage5-remediated-records-review/review.yaml
    sha256: e5a486426c0e12e65be815867ce7eb2a06e6f5604967b5124d0ea5ba1e33df1c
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
  - path: reviews/structured/20261104T111500Z-cycle9-stage5-remediated-records-review/review.yaml
    sha256: cc58671a23dca008db287b36cc5f4253bc25d48319c06e79d520d6f0ebfc8135
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: reviews/structured/20261216T031247Z-colony-shape-evidence-boundaries/review.yaml
    sha256: 3a1d3ec739eda3f577f02ef8828fd3f00c3e007794784fa9b29a25ded762b3a0
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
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
  - path: scripts/fulltext_access.py
    sha256: f03026be6bc017fa4b765dc056098dd306b82bbb4719b4b415b1c832c5bec54b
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
  path: data/traits/physiology/urease_activity.yaml
  target_id: traitmech:000077
  label: urease activity
  ownership_note: Distinguish the catalytic reaction of urease from the subsequent
    change in pH and any downstream mineral formation. Check the basis for each link.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000077
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The graph does not make mineral precipitation a requirement for urease
      activity or equate a pH change with a direct measurement of enzyme concentration.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000077
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000077
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000077
  command: uv run --offline python .temp/causal-20261210/inspect_activities_final_v1.py
    activities v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000077
  command: uv run --offline python .temp/causal-20261210/verify_activities_products_v1.py
    activities v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 10 retained files and 26 excerpt occurrences
    for this record.
  target_ids:
  - traitmech:000077
  command: uv run --offline python .temp/causal-20261210/verify_activities_hydrolysis_sources_v1.py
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
  - traitmech:000077
  command: uv run --offline python .temp/causal-20261210/check_activities_candidates_v1.py
    activities check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P41020, UniProtKB:P41021,
    UniProtKB:P41022.
  target_ids:
  - traitmech:000077
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/ureact-canary --out .temp/causal-20261210/ureact-canary-uniprot.tsv
    --accession P41020 --accession P41021 --accession P41022
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 26 unresolved. The original-source checks are recorded separately.
  target_ids:
  - traitmech:000077
  command: just verify-snippets --record .temp/causal-20261210/ureact-record-draft.yaml
    --out .temp/causal-20261210/ureact-live-snippets.tsv --delay 121
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 26 unresolved. The original-source checks are recorded separately.
  target_ids:
  - traitmech:000077
  command: just verify-snippets --record .temp/causal-20261210/ureact-record-draft.yaml
    --out .temp/causal-20261210/ureact-live-snippets-v2.tsv --delay 250
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 26 unresolved. The article text, chemical equations, model caption and
    original structure record cover information that is absent from the indexed abstracts.
    The old subunit quotation comes from the title of the structure paper. The live
    abstract service returned HTTP 503 across 3 attempts. The final check left 8 references
    unresolved. The independent source checks below provide the evidence for these
    excerpts.
  target_ids:
  - traitmech:000077
  command: just verify-snippets --record .temp/causal-20261210/ureact-record-draft.yaml
    --out .temp/causal-20261210/ureact-live-snippets-v3.tsv --delay 379
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: authority
  reference: doi:10.1128/mr.59.3.451-480.1995
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, first
    two sentences
  accessed_at: '2026-12-17T05:02:14.881148Z'
  support: supports
  summary: Hydrolysis yields ammonia and carbamate, followed by spontaneous production
    of another ammonia equivalent and inorganic carbon.
  snapshot_sha256: a31116115230a45cad871cd16f01fda4d35b305c20ef8f2e9973a9ffeac13b37
- evidence_id: source-2
  kind: authority
  reference: doi:10.1128/mr.53.1.85-108.1989
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, first
    sentence and enzyme description
  accessed_at: '2026-12-17T05:02:14.881148Z'
  support: supports
  summary: The review names ammonia and carbon dioxide and describes nickel and multiple
    subunits. This is a net account including the spontaneous reaction.
  snapshot_sha256: f8096ec6f4e1d96fcb6b1e413eccfd4b87effed304486637327fdf42d239547e
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1186/s12934-020-1281-z
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6979283.1/PMC6979283.1.xml
    — Measurement of intracellular urease
  accessed_at: '2026-12-17T05:02:14.881148Z'
  support: supports
  summary: The authors quantified ammonia liberated from urea in cell extracts.
  snapshot_sha256: 51ada0e88afbb24a63647f38b2c416e0f753d4414c068b75f72a6a18aee9c1cb
- evidence_id: source-4
  kind: authority
  reference: doi:10.1074/jbc.r112.446526
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3650357/ — Introductory reaction,
    paragraph 6
  accessed_at: '2026-12-17T05:02:14.881148Z'
  support: supports
  summary: Urease initially produces ammonia and carbamic acid. The latter subsequently
    decomposes to give more ammonia and bicarbonate.
  snapshot_sha256: a71c6c37a132b1f6c130f747b845738a3f5ff74854fc81e4f6e5a3e667764586
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1016/s0969-2126(99)80026-4
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Reaction
  accessed_at: '2026-12-17T05:02:14.881148Z'
  support: supports
  summary: The authors identify enzymatic hydrolysis of urea and describe the two-nickel
    center.
  snapshot_sha256: 886fbad3424672ded665408f24ce3f6c8b7228a026a5d402e872d181361d963d
- evidence_id: source-6
  kind: database
  reference: source:pdb:2UBP-cif
  locator: https://files.rcsb.org/download/2UBP.cif — Citation and chain mapping
  accessed_at: '2026-12-17T05:02:14.881148Z'
  support: context_only
  summary: The structure cites PMID 10368287. The database sequence mappings assign
    P41022 to A, P41021 to B and P41020 to C. The author site description identifies
    the two-nickel center.
  snapshot_sha256: daa6c30a9c6ddd203d6b8f90179087ad3ec30bdb6b77e0dade864df47441237d
- evidence_id: source-7
  kind: database
  reference: source:uniprot:2ubp-urease-three-subunits-json
  locator: https://rest.uniprot.org/uniprotkb/search — Alpha and gamma
  accessed_at: '2026-12-17T05:02:14.881148Z'
  support: context_only
  summary: The alpha subunit P41020 maps to C and gamma P41022 maps to A in the structure.
  snapshot_sha256: dc41241acdd653a593835443ab5a6816294cb36a72b085398152aff7da60cf4a
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1371/journal.pone.0212990
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6467371.1/PMC6467371.1.xml
    — Section 3.3, equations 7 and 8
  accessed_at: '2026-12-17T05:02:14.881148Z'
  support: supports
  summary: The first equation includes ammonium and hydroxide after accounting for
    water. The next equation describes precipitation with calcium and bicarbonate.
  snapshot_sha256: df815a4d2e0c56a2ba0ef7ac16756cdaf05683a4248b0218bc8dbce475f55ff6
- evidence_id: source-9
  kind: authority
  reference: doi:10.1128/aem.01794-22
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC10467343/ — Figure 2B and C, model
    caption
  accessed_at: '2026-12-17T05:02:14.881148Z'
  support: supports
  summary: Ammonia accepts protons from water, increasing alkalinity. A portion of
    bicarbonate becomes carbonate. The authors illustrate a model for S. pasteurii.
  snapshot_sha256: bf6240f50fc994363485a6c13046bee6bf9ec5c25e5dddd09f04102e98cf0796
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1021/acs.est.3c06617
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, comparison
    of urease and carbonic anhydrase
  accessed_at: '2026-12-17T05:02:14.881148Z'
  support: supports
  summary: The authors report a change in bicarbonate following hydration by carbonic
    anhydrase and describe its buffering role.
  snapshot_sha256: cddf0d0a414143f48a1164813e6fceca2d2c97ab8bb95a184768c47826479d80
assessments:
- assessment_id: products
  area: graph
  topic: Which reaction actually releases ammonia
  outcome: supported
  summary: The first enzymatic step releases ammonia and carbamate. The second ammonia
    equivalent appears on spontaneous breakdown. The two review conventions describe
    the overall carbon product in different acid-base forms.
  target_ids:
  - traitmech:000077
  evidence_ids:
  - source-1
  - source-2
  - source-4
- assessment_id: solution
  area: graph
  topic: Why hydroxide can appear in an overall equation
  outcome: supported
  summary: The model in Figure 2C describes ammonia accepting a proton from water.
    Equation 7 in the limestone study and RHEA:20557 are compatible once water and
    protons are accounted for. The culture study reports a rise in pH.
  target_ids:
  - traitmech:000077
  evidence_ids:
  - source-9
  - source-8
  - source-3
  - source-7
- assessment_id: identity
  area: grounding
  topic: What the structure establishes
  outcome: supported
  summary: Chains A, B and C correspond to the gamma, beta and alpha subunits. The
    gamma sequence includes an N-terminal modification and the beta mapping begins
    at residue 5. Direct comparison of the alpha sequences gives eight differing positions.
  target_ids:
  - traitmech:000077
  evidence_ids:
  - source-6
  - source-5
  - source-7
- assessment_id: mineral
  area: graph
  topic: Which enzyme changes carbonate buffering
  outcome: supported
  summary: Carbonic anhydrase catalyzes a separate reversible reaction. In the hydration
    direction the carbon comes from dissolved carbon dioxide. The mineral comparison
    concerns a calcium-containing system.
  target_ids:
  - traitmech:000077
  evidence_ids:
  - source-10
  - source-8
- assessment_id: readout
  area: identity
  topic: How activity was measured
  outcome: supported
  summary: The extract assay measures release of ammonia from urea. A change of pH
    in a culture is a downstream observation affected by other processes.
  target_ids:
  - traitmech:000077
  evidence_ids:
  - source-3
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 26 excerpt occurrences matched the retained sources. The manifest covers
    10 files, with 10 awaiting receipt verification. Each record has its own event
    history and a linked source revision. The check compared generated pages and search
    entries with the written records.
  target_ids:
  - traitmech:000077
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
findings: []
actions: []
links:
- research/urease_activity-causal-sources-2026-12-17.json
- research/urease_activity-causal-research-2026-12-17.md
- history/records/urease_activity/2026-12-17T050905Z-codex-f5f189.yaml
limitations:
- The whole reaction and the individual conversions are two representations of the
  same chemistry. Adding their outputs would double count the products.
- The 2UBP chain assignments identify subunits. Direct positional comparison of its
  alpha chain with P41020 shows eight differences, including the complications of
  a historical sequence and a modified site.
- Calcium carbonate precipitation requires appropriate solution chemistry. The study
  of carbon dioxide hydration concerns its mineral phase.
tags:
- microbiology
- microbial-physiology
- urease_activity
- primary-evidence
```
