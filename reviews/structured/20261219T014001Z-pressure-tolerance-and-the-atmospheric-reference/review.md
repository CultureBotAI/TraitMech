# Growth at high pressure with an atmospheric optimum

- Review: 20261219T014001Z-pressure-tolerance-and-the-atmospheric-reference
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T22:42:53Z
- Finished UTC: 2026-12-19T01:40:01Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The graph describes how to interpret the published rate comparison. Its canonical example is strain G18 of Leeuwenhoekiella nanhaiensis.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 691f77d6f6c8afc0d422ac1c997cac18d09f6053.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000003 | data/traits/environment/piezotolerant.yaml | maintained | piezotolerant |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000003 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000003 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000003 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000003 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000003 | The source check verified the ontology, 6 retained files and 11 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000003 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | passed | False | traitmech:000003 | 5 absent from abstracts, 6 verified in abstracts. Six of eleven passages matched the indexed abstracts. All eleven matched the original files, including the five checked in the full articles. |

## Scientific And Domain Assessments

### Check the direction of the rate comparison

identity: supported. Targets: traitmech:000003.

The review distinguishes elevated pressure at the growth maximum from similar or faster growth at atmospheric pressure. The G18 species account describes a piezotolerant strain with the latter optimum.

### Distinguish individual observations from a growth comparison

graph: supported. Targets: traitmech:000003.

One species description calls a strain tolerant on the basis of growth at 40 MPa. The comparison in D. salexigens shows why pressure, presence of growth and rate convey different information.

### Keep sampling depth separate from preference

graph: supported. Targets: traitmech:000003.

The pressure at isolation exceeds the reported optimum in G18. For PRT1 the authors instead report a correspondence. The taxonomy record explicitly associates G18 with L. nanhaiensis.

### Source coverage and record history

provenance: supported. Targets: traitmech:000003.

All 11 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 6 external files. External file counts are 6 awaiting receipt verification. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.3389/fmolb.2022.1058381; https://pmc-oa-opendata.s3.amazonaws.com/PMC9853057.1/PMC9853057.1.xml — Introduction, second paragraph | supports | The authors separate preferred high pressure from atmospheric growth at a similar or faster rate and from an absolute requirement for high pressure. |
| source-2 | doi:10.1099/ijsem.0.000883; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, strain G18 | supports | The authors call G18 piezotolerant and report optimal growth at 0.1 MPa, below the pressure at its depth of isolation. |
| source-3 | doi:10.3389/fmicb.2022.867340; https://pmc-oa-opendata.s3.amazonaws.com/PMC9157427.1/PMC9157427.1.xml — Results, Figure 1 | supports | The D. salexigens comparison distinguishes the fastest growth near atmospheric pressure from slower growth at higher pressure. The observed upper endpoint differs with the measurement history. |
| source-4 | doi:10.1099/ijs.0.64133-0; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Concluding sentence | supports | The description of D. abyssi MT1.1 reports growth at elevated pressure and calls the organism piezotolerant. |
| source-5 | doi:10.1128/aem.05204-11; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, observations for PRT1 | supports | The authors report an optimum above atmospheric pressure. They also distinguish the effect of pressure on growth rate at different temperatures. |
| source-6 | source:ncbi:taxonomy-colwellia-leeuwenhoekiella-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — 1513592 | context_only | The species record includes the name Colwellia sp. MTCD1. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1007070, METPO:1007071, METPO:1000059 | supports | TraitMech places the local trait under the METPO phenotype class. The two active METPO pressure definitions cover growth at elevated pressure. They do not distinguish tolerance from preference or specify a numerical optimum, interval or breadth. PATO distinguishes physical pressure from growth rate. |
| release-pato | PATO releases/2025-05-14/pato.obo; pato.obo — PATO:0000146, PATO:0001025, PATO:0001492, PATO:0040045 | supports | TraitMech places the local trait under the METPO phenotype class. The two active METPO pressure definitions cover growth at elevated pressure. They do not distinguish tolerance from preference or specify a numerical optimum, interval or breadth. PATO distinguishes physical pressure from growth rate. |

## Limits And Additional Notes

- The G18 abstract gives an optimum without the highest pressure that supports growth.
- The MT1.1 abstract reports growth at one elevated pressure. It does not specify a rate relative to atmospheric pressure.
- Depth of collection is a property of the sample and cannot determine the pressure preference.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T014001Z-pressure-tolerance-and-the-atmospheric-reference
kind: record
repository: culturebotai/TraitMech
title: Growth at high pressure with an atmospheric optimum
started_at: '2026-12-17T22:42:53Z'
finished_at: '2026-12-19T01:40:01Z'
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
summary: The graph describes how to interpret the published rate comparison. Its canonical
  example is strain G18 of Leeuwenhoekiella nanhaiensis.
source:
  git_revision: 691f77d6f6c8afc0d422ac1c997cac18d09f6053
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
    sha256: 55b24d7f24ad377241732e556ee52cd99d674d734397bdb6706df29dd5011557
    role: context
  - path: app/dashboard/priority.json
    sha256: f5e80948fd925784e267a9c90251e009fb2e0015f71eddb2d598eb3234146d9f
    role: context
  - path: app/discussions/data.js
    sha256: a05b41b9da1c73b32fa8811449949f1325af4a8818279405ee7b038f619a57aa
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/environment/piezophilic.yaml
    sha256: 0edad9841c5e012f65a6669cf51317763fbf6f0ce246fef0438f40d8f4f139fe
    role: context
  - path: data/traits/environment/piezotolerant.yaml
    sha256: aac699ada5292a651a854e420acfd56ea00b775b1ce9288500d2b14c3498bf83
    role: target
  - path: data/traits/environment/pressure_delta.yaml
    sha256: 968a4e0b32ced8e55174eef9855262b4fdb76a3de59dc179b03c07def974fb91
    role: context
  - path: data/traits/environment/pressure_optimum.yaml
    sha256: 93c1a143054d5f4baf8de4550b8b34f5b68962798e8a3aadd093e6a23a7e4d7f
    role: context
  - path: data/traits/environment/pressure_range.yaml
    sha256: a77a563c46d25f055b87ef688487ffbfaa933483cb3724d739f00546eca01dad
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
  - path: history/records/piezotolerant/2026-12-19T004913Z-codex-615fc9.yaml
    sha256: c48bd61d55ccba4f90deb0cde247acb050ee9ad323469c3003d61b6e98e340d0
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 97438a8b7fbad54d195cfe60480a8da3571a40cc345b880875ebff074647a34b
    role: context
  - path: pages/category/physiology.html
    sha256: 0c23500aa08f52400b37bfbc9a639130f9cb9cb30ea6131e44bed9fe690123f2
    role: context
  - path: pages/data/traits.json
    sha256: bbd99397fc09bb935a8256c6acfe0d46a42b31723ce5654c6850c613eba82146
    role: context
  - path: pages/traits/environment/piezotolerant.html
    sha256: 881204e032359dd50a9f4dcbe35da619975ff1f4570b3f433c53ca38dc79e925
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 71d98b95d62f0fdf0712f65443f570aa36c27803ea573dd3a70b9d13edc8761f
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ecf0ff0b59cd4713cff05de10b5e3b05dc9a6a11c6e218614ff9a81f96f4daa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a282b227a5210d9544a59021fab99924c350ce5078bbea7abb27bbd47d7b58cd
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 270baa4d3afe53a9b1ddf7a689fd6b180e293d55c6123021fd9a9f2206d0b45d
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 7d8800ece925308d6d2a7ae2a9b5258e0419fd19c2f0c4b142a5914dafd120ed
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 09da3dfecfec8644ab3dd7f39f96a36bf7c26e623de0a535deec43fdee41435f
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9950d9e5e89a4b893e67715b3a7c5ae261b2856637438f893586f22fbe0b9680
    role: context
  - path: research/piezotolerant-causal-research-2026-12-19.md
    sha256: fff49d495f9038f5af40dd4c3ed959e68ac8e4e79ff71c8dc5594329208d7a26
    role: context
  - path: research/piezotolerant-causal-sources-2026-12-19.json
    sha256: 0b4f3dae9b9308f21dbe798e8b5d3c8ce57811a15760a5f953345f35b3319c37
    role: context
  - path: research/traits/environment/delta_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 597d06b40aad795251170d7b6e29c775c8e0c288cd32e155626e59950709f4e0
    role: context
  - path: research/traits/environment/hyperthermophilic-deep-research-falcon.md
    sha256: 67c1af157531cb2532335a5f209fafc5cc8cdc750abe6496f399ab8157eade75
    role: context
  - path: research/traits/environment/obligately_piezophilic-deep-research-falcon.md
    sha256: 19afa1ac2602289b67121c5f5864bff39a631dc70c1f1ff219eadd5188fe5ca9
    role: context
  - path: research/traits/environment/piezophilic-deep-research-falcon.md
    sha256: a1ed25abd5b0fd2326b46f93d3a46f6c9188367f2e5c98a0a89b990e278c0f99
    role: context
  - path: research/traits/environment/piezotolerant-deep-research-falcon.md
    sha256: 51ccdfe0b44c4d0337f66f0260a500314de63b6871eb2b9f4e78434841013d46
    role: context
  - path: research/traits/environment/pressure_delta-deep-research-falcon.md
    sha256: 85a621a42f5ffe966fbcf65a53d2008502bf92e931970e0e5240d478e0be3cab
    role: context
  - path: research/traits/environment/pressure_optimum-deep-research-falcon.md
    sha256: 4c121014ca66405fd3064c948b6be8e78960bec3b098ee232908b490addc8695
    role: context
  - path: research/traits/environment/pressure_range-deep-research-falcon.md
    sha256: 576cf6186ce796fee7d0b91187549b77f133c3de12d9fa13f449066e936fef9a
    role: context
  - path: research/traits/environment/psychrophilic-deep-research-falcon.md
    sha256: 5561249c368f27cb8eb7c15dc94519d64b5de6844324fb86faf0258e49bbbe96
    role: context
  - path: research/traits/environment/temperature_optimum_high-deep-research-falcon.md
    sha256: bdcb409d66de87d71e6dd844f794cedcd82e46833d9d2bd8aaf3bf73c599bf1c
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
  - path: scripts/backfill_canonical_examples_444.py
    sha256: 4725eff3656bacc93bf520fee5855aed1b6738b7b71f3fa56423ae06a8020522
    role: context
  - path: scripts/finalize_metpo_2026_06_12_review.py
    sha256: b850b386183b2d86647dada43f7f157059017dbb881f7e1fb2e220ae697d3bea
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/migrate_enables_range_edges.py
    sha256: 3d0d1bddcaa76baef5833973e2e979e4fee1f834c67d1abcc69a8d866ecb8f32
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_obligately_piezophilic_graph_183.py
    sha256: d8fcbbb725162212cfce96bed9800e2cf08374170b7d929a1928248178111efb
    role: context
  - path: scripts/verify_metpo_proposal.py
    sha256: f58355151f7d6a807bb50dc8b732184994b0d6145d3c57f54e29fd0bb76268b6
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
  path: data/traits/environment/piezotolerant.yaml
  target_id: traitmech:000003
  label: piezotolerant
  ownership_note: Check for growth at elevated pressure in strains that grow as well
    or better at atmospheric pressure. Distinguish an explicit rate comparison from
    an observation of survival.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000003
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The previous record used a high optimum to support tolerance and attached
      broad claims about membranes and proteins. A high optimum supports pressure
      preference. The updated example explicitly combines the label and the pressure
      of fastest growth.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000003
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000003
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000003
  command: uv run --offline python .temp/causal-20261210/inspect_pressures_final_v1.py
    pressures v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000003
  command: uv run --offline python .temp/causal-20261210/verify_pressures_products_v1.py
    pressures v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 6 retained files and 11 excerpt
    occurrences for this record.
  target_ids:
  - traitmech:000003
  command: uv run --offline python .temp/causal-20261210/verify_pressures_environment_sources_v1.py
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
  - traitmech:000003
  command: uv run --offline python .temp/causal-20261210/check_pressures_candidates_v1.py
    pressures check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 5 absent from abstracts, 6 verified in abstracts. Six of eleven passages
    matched the indexed abstracts. All eleven matched the original files, including
    the five checked in the full articles.
  target_ids:
  - traitmech:000003
  command: just verify-snippets --record .temp/causal-20261210/presstol-record-draft-v2.yaml
    --out .temp/causal-20261210/presstol-live-snippets.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: authority
  reference: doi:10.3389/fmolb.2022.1058381
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9853057.1/PMC9853057.1.xml
    — Introduction, second paragraph
  accessed_at: '2026-12-19T00:47:55.669387Z'
  support: supports
  summary: The authors separate preferred high pressure from atmospheric growth at
    a similar or faster rate and from an absolute requirement for high pressure.
  snapshot_sha256: fea56f20a9f4193dfeca6d5b2ba446fb983d630890600a8a100a04822abb68af
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1099/ijsem.0.000883
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, strain
    G18
  accessed_at: '2026-12-19T00:47:55.669387Z'
  support: supports
  summary: The authors call G18 piezotolerant and report optimal growth at 0.1 MPa,
    below the pressure at its depth of isolation.
  snapshot_sha256: 8c7bc7fc5040bf276e6fbdfe4f629d8579dc67cfc606d1b367d92199f64a9b63
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.3389/fmicb.2022.867340
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9157427.1/PMC9157427.1.xml
    — Results, Figure 1
  accessed_at: '2026-12-19T00:47:55.669387Z'
  support: supports
  summary: The D. salexigens comparison distinguishes the fastest growth near atmospheric
    pressure from slower growth at higher pressure. The observed upper endpoint differs
    with the measurement history.
  snapshot_sha256: 1e4c5a3452eac1d1f3b721ea066ac02356b8a66b3105c3670522bab9a61b819f
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1099/ijs.0.64133-0
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Concluding
    sentence
  accessed_at: '2026-12-19T00:47:55.669387Z'
  support: supports
  summary: The description of D. abyssi MT1.1 reports growth at elevated pressure
    and calls the organism piezotolerant.
  snapshot_sha256: 8ebbfc8479cab425da5e7c1a63c61edc69744ad87367de087622f9ff2a7ffeea
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/aem.05204-11
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, observations
    for PRT1
  accessed_at: '2026-12-19T00:47:55.669387Z'
  support: supports
  summary: The authors report an optimum above atmospheric pressure. They also distinguish
    the effect of pressure on growth rate at different temperatures.
  snapshot_sha256: 2967382dcf3f4428c6898cd73b9d9a7e6b6832662a7c912a4860866566594e84
- evidence_id: source-6
  kind: database
  reference: source:ncbi:taxonomy-colwellia-leeuwenhoekiella-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — 1513592
  accessed_at: '2026-12-19T00:47:55.669387Z'
  support: context_only
  summary: The species record includes the name Colwellia sp. MTCD1.
  snapshot_sha256: 2d49c2af51051ef1071fd541b4f703b12cf6837dace43e57520ed081e8bb4f11
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1007070, METPO:1007071, METPO:1000059
  accessed_at: '2026-12-19T00:47:55.669387Z'
  support: supports
  summary: TraitMech places the local trait under the METPO phenotype class. The two
    active METPO pressure definitions cover growth at elevated pressure. They do not
    distinguish tolerance from preference or specify a numerical optimum, interval
    or breadth. PATO distinguishes physical pressure from growth rate.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: pato.obo — PATO:0000146, PATO:0001025, PATO:0001492, PATO:0040045
  accessed_at: '2026-12-19T00:47:55.669387Z'
  support: supports
  summary: TraitMech places the local trait under the METPO phenotype class. The two
    active METPO pressure definitions cover growth at elevated pressure. They do not
    distinguish tolerance from preference or specify a numerical optimum, interval
    or breadth. PATO distinguishes physical pressure from growth rate.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
assessments:
- assessment_id: criterion
  area: identity
  topic: Check the direction of the rate comparison
  outcome: supported
  summary: The review distinguishes elevated pressure at the growth maximum from similar
    or faster growth at atmospheric pressure. The G18 species account describes a
    piezotolerant strain with the latter optimum.
  target_ids:
  - traitmech:000003
  evidence_ids:
  - source-1
  - source-2
  - release-pato
  - release-metpo
- assessment_id: contrast
  area: graph
  topic: Distinguish individual observations from a growth comparison
  outcome: supported
  summary: One species description calls a strain tolerant on the basis of growth
    at 40 MPa. The comparison in D. salexigens shows why pressure, presence of growth
    and rate convey different information.
  target_ids:
  - traitmech:000003
  evidence_ids:
  - source-4
  - source-3
  - release-metpo
- assessment_id: depth
  area: graph
  topic: Keep sampling depth separate from preference
  outcome: supported
  summary: The pressure at isolation exceeds the reported optimum in G18. For PRT1
    the authors instead report a correspondence. The taxonomy record explicitly associates
    G18 with L. nanhaiensis.
  target_ids:
  - traitmech:000003
  evidence_ids:
  - source-2
  - source-5
  - source-6
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 11 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 6 external files. External file counts are 6 awaiting
    receipt verification. Each record has its own event history and a linked source
    revision. The check compared generated pages and search entries with the written
    records.
  target_ids:
  - traitmech:000003
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - release-metpo
  - release-pato
findings: []
actions: []
links:
- research/piezotolerant-causal-sources-2026-12-19.json
- research/piezotolerant-causal-research-2026-12-19.md
- history/records/piezotolerant/2026-12-19T004913Z-codex-615fc9.yaml
limitations:
- The G18 abstract gives an optimum without the highest pressure that supports growth.
- The MT1.1 abstract reports growth at one elevated pressure. It does not specify
  a rate relative to atmospheric pressure.
- Depth of collection is a property of the sample and cannot determine the pressure
  preference.
tags:
- microbiology
- microbial-physiology
- piezotolerant
- primary-evidence
```
