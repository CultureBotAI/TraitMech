# Growth from 4 to 8 °C in Phaeocystis pouchetii AJ 01

- Review: 20261219T050351Z-growth-span-of-phaeocystis-pouchetii-aj-01
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-18T00:42:10Z
- Finished UTC: 2026-12-19T05:03:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Temperature delta is the difference between growth endpoints. Wang and colleagues give that difference for one algal culture. No protein is needed to identify the numerical class.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c5d66c8022dc721c4d01e7e2db402fb654f3045f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000483 | data/traits/environment/temperature_delta_very_low.yaml | maintained | temperature delta very low |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000483 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000483 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1000483 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1000483 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1000483 | The source check verified the ontology, 3 retained files and 5 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1000483 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| live-abstract-attempt-1 | passed | False | METPO:1000483 | 4 unresolved, 1 absent from abstracts. Europe PMC could not resolve the four excerpts from Wang and colleagues. All four match the publisher PDF. The excerpt from the diatom comparison matches the full article and is absent from the abstract. |

## Scientific And Domain Assessments

### Identify the culture and species

identity: supported. Targets: METPO:1000483.

The authors identify AJ 01 from the Norwegian coast as Phaeocystis pouchetii. NCBI supplies the species identifier. The taxon link is at species rank and the example names the culture.

### Read the positive rates and flanking observations

graph: supported. Targets: METPO:1000483.

Growth at 4, 6 and 8 °C is bracketed by observations of no growth at 2 and 12 °C. The rate peaked at 8 °C. The reported span of 4 °C fits the 1–5 °C class.

### Separate an observed span from a species limit

graph: supported. Targets: METPO:1000483.

The authors cite growth at a lower temperature elsewhere. In the independent diatom study every strain grew at the highest temperature examined. Neither study can establish a universal endpoint.

### Source coverage and record history

provenance: supported. Targets: METPO:1000483.

All 5 excerpt occurrences matched the retained sources. The manifest covers the pinned ontology and 3 external files. External file counts are 3 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.3354/ab00256; https://www.int-res.com/articles/ab2010/9/b009p239.pdf — Page 240, origin of cultures and Page 241, Table 1, maximum growth rates and Page 246, comparison of temperature ranges | supports | The Antarctic isolate was CCMP 1871 from the Bellingshausen Sea. AJ 01 came from the Norwegian coast. Phaeocystis antarctica CCMP 1871 grew at 0, 2, 4 and 6 °C. No growth occurred at −2 or 8 °C. Phaeocystis pouchetii AJ 01 grew at 4, 6 and 8 °C. The nearest tested temperatures showing no growth were 2 and 12 °C. The authors give widths of 6 °C for the Antarctic culture and 4 °C for the Norwegian one. They also cite observations of growth at lower temperatures in other studies. |
| source-2 | source:ncbi:taxonomy-phaeocystis-pontibacterium-mangiferae-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=33657,33659,2781979,2593654&amp;retmode=xml — Taxon records 33657 and 33659 | context_only | NCBI identifies Phaeocystis antarctica and Phaeocystis pouchetii at species rank. The paper supplies the culture designations. |
| source-3 | doi:10.3389/fmicb.2021.642811; https://pmc-oa-opendata.s3.amazonaws.com/PMC8072133.1/PMC8072133.1.xml — Results, growth rates, Figure 4 and body paragraph 31 and Results, paragraph 31 and discussion, paragraph 62 | supports | The species differed in their response to temperature. Melosira nummuloides grew best at two reported temperatures. All four strains grew at the upper end of the comparison. The authors also give intervals at 80 percent of the maximum rate. Nitzschia filiformis differed from the others at the lowest temperature. The positive observations alone do not establish physiological limits. |
| release-metpo | METPO 2026-06-12; metpo.owl — METPO:1000303, METPO:1000306, METPO:1000483 | supports | METPO supplies the synonym Td_1_5 and the temperature delta parent. The definition expresses the difference between two reported temperatures. The papers establish the measurements and do not prescribe the bin boundaries. |
| release-pato | PATO releases/2025-05-14/pato.obo; pato.obo — PATO:0000146, PATO:0001492 | supports | PATO distinguishes temperature from growth rate. The rate in this study identifies the positive growth observations used to calculate the temperature span. |
| release-go | GO releases/2026-07-26; go.obo — GO:0008283, GO:0009266, GO:0009651, GO:0009767, GO:0015979, GO:0019684 | supports | Growth, photosynthesis and responses to temperature are distinct processes. None of those GO terms supplies the value of a temperature difference. |

## Limits And Additional Notes

- Growth rate was estimated from chlorophyll measurements.
- The result describes AJ 01 under the conditions examined.
- The paper cites growth at 2 °C in a different study.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T050351Z-growth-span-of-phaeocystis-pouchetii-aj-01
kind: record
repository: culturebotai/TraitMech
title: Growth from 4 to 8 °C in Phaeocystis pouchetii AJ 01
started_at: '2026-12-18T00:42:10Z'
finished_at: '2026-12-19T05:03:51Z'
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
summary: Temperature delta is the difference between growth endpoints. Wang and colleagues
  give that difference for one algal culture. No protein is needed to identify the
  numerical class.
source:
  git_revision: c5d66c8022dc721c4d01e7e2db402fb654f3045f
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
    sha256: 9d42615cc2f94639e6e611bd5e500631b0e4618e432e1492c8c928053b7e22c0
    role: context
  - path: app/dashboard/priority.json
    sha256: ae266271396aace64d7a9a8e3c9462d5b8356d2c3a403ef85ac33df0c4993948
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
  - path: data/traits/environment/temperature_delta_low.yaml
    sha256: ecbff1d9f2bdb8a17f81e0a7dd458f48894e923bd49d100c877832efa2114843
    role: context
  - path: data/traits/environment/temperature_delta_mid1.yaml
    sha256: 0e2c151e306d7d796633867d918f16f04a58ad89d80a76129306ecc44f6fd7ac
    role: context
  - path: data/traits/environment/temperature_delta_mid2.yaml
    sha256: df08386714a59b5752b3826c0975667de7ec2db575d17d857264c3b26a6a209c
    role: context
  - path: data/traits/environment/temperature_delta_very_low.yaml
    sha256: a1e39a51546917c719893391657fdecee6dcdff73973cb9e2d09c9fc40d3de3b
    role: target
  - path: data/traits/environment/temperature_optimum.yaml
    sha256: 355fa6ff200b10f956725ed1f9ffc3dc742c1e26a6326e6818b873d4d891bf90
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
  - path: history/records/temperature_delta_low/2026-09-15T070758Z-codex-4f2793.yaml
    sha256: 99ee1d757aeabef188fe06ed276db702248fef41d12e2a472dac8daaa07b6b4c
    role: context
  - path: history/records/temperature_delta_mid2/2026-09-15T070758Z-codex-ad0c3d.yaml
    sha256: c1052664e16050c3173a359351a8a147a3e77750bfe98642b34b3c00893402d0
    role: context
  - path: history/records/temperature_delta_very_low/2026-09-04T090000Z-codex-fa3b24.yaml
    sha256: 8559b5b393e455e4b349d5c916f729c66435e071e32f1ef739964538f00fc5af
    role: context
  - path: history/records/temperature_delta_very_low/2026-09-04T110000Z-codex-183.yaml
    sha256: f1c20403c8ac77f63e7b27fb531020f851f4d35a3e36054c7c271b98a22bbc81
    role: context
  - path: history/records/temperature_delta_very_low/2026-12-19T035909Z-codex-d0ff71.yaml
    sha256: 2fcc7e8e285ba26539fef4fd8ac2b8d8fa032d705dd967ff28f15c594fbf765e
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: cb69d984c458b8259cdd7d91376ea84b6236bc7c1c6d57b1a7c385d7a04eb92e
    role: context
  - path: pages/category/physiology.html
    sha256: 84cfa0a50653edde85c7a66615c50e774aa5b28f5176469fc858070af5194db8
    role: context
  - path: pages/data/traits.json
    sha256: bc599a725ac6988bb722bfbe57020398cf963632e8716eb960b289182545ca09
    role: context
  - path: pages/traits/environment/temperature_delta_very_low.html
    sha256: d2886e0486f4bfb5ca7805dc81667a69b587ba69a3ff7849d0c5a287fc03f807
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 586c6e9bdf0326a9cda7237f8478f4802fe2f9b4454e1f15bfb243f893f66a13
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6ecf0ff0b59cd4713cff05de10b5e3b05dc9a6a11c6e218614ff9a81f96f4daa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 4ed3bd904d8a9ec1b21dec3264de111d2ed20ae709703b52e2fe14431ab0fe58
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: db0aa74434e73eb48701d6c0d79bbab49618af232275f0fa02224d0221f1f6d8
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: c3f4e55c4f68c32d0cfbebeaa0e16d95ca704289ed193cc60d56975437848a8f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: f7f805fb04c79109c142d0a05d2682e46ec935a24be54c65e24ac269d60da8a1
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
  - path: research/photolithoautotrophic-causal-sources-2026-12-12.json
    sha256: c6c18dc960b674f66c5498a0608502e154004366d589b7b0b77d5f0722f8434a
    role: context
  - path: research/temperature_delta_very_low-causal-research-2026-12-19.md
    sha256: 01f2a4e4fd544b3b7726f6cb1944daf6e57dce70a0478d37de86c1d9d0fdc4cd
    role: context
  - path: research/temperature_delta_very_low-causal-sources-2026-12-19.json
    sha256: e1e4e84de9e5804eba8a53e057e93b225c50296355f2724b10d67578fc6575f3
    role: context
  - path: research/traits/environment/delta_phenotype_with_numerical_limits-deep-research-falcon.md
    sha256: 597d06b40aad795251170d7b6e29c775c8e0c288cd32e155626e59950709f4e0
    role: context
  - path: research/traits/environment/facultative_psychrophilic-deep-research-falcon.md
    sha256: f8cea20600be0f81b3547240716dea12d8e931800bc5a3965a7d7fd42f195b79
    role: context
  - path: research/traits/environment/temperature_delta-deep-research-falcon.md
    sha256: a967fe62478cc5d92b0b1fbac32e4499a046ce92ee706eb65e87264a4493668f
    role: context
  - path: research/traits/environment/temperature_delta_high-deep-research-falcon.md
    sha256: 47ca735bc337b91cbc2f794e30905ecd991b5f592073658cca827d830f2fc9d8
    role: context
  - path: research/traits/environment/temperature_delta_low-deep-research-falcon.md
    sha256: fa208faf5999733a4fa73941c3baf4237f24c626bdc8c1a699579175d3bba210
    role: context
  - path: research/traits/environment/temperature_delta_mid1-deep-research-falcon.md
    sha256: e19710d9db2b50edab83b2de2d27ee2245b3fc9e938a63d2f68c08b12d910075
    role: context
  - path: research/traits/environment/temperature_delta_mid2-deep-research-falcon.md
    sha256: 00a281d08a4887fb1aabec3fa08016c646e419ed5212287f1c3ef3cdb1abbab2
    role: context
  - path: research/traits/environment/temperature_delta_very_low-deep-research-falcon.md
    sha256: 2c7f570a226e7a445884d84889c9975d982d0008cada64bdf2bff4d785aa018a
    role: context
  - path: research/traits/environment/temperature_range_very_low-deep-research-falcon.md
    sha256: ad9558548c977b094ab7df525cf28f8e341ab782994bd026e7b5b4bfe65db47e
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
  - path: scripts/add_fungal_peloton_formation_trait.py
    sha256: 0f63bcf824119de99ebea43f9445dc3e92ebf755d6a9deb3ff7c5112602fce7a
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
    sha256: f8ac4caba75febe635095e80ad0ff2583eb28512b768e6dffa2e929014d167f4
    role: context
  - path: scripts/connect_temperature_delta_high_graph_183.py
    sha256: ccbb1e6bb0e050d2975425914d6412fb3eb5812720407e1d143fbaae5a548bb7
    role: context
  - path: scripts/connect_temperature_delta_very_low_graph_183.py
    sha256: 19eb2722de2fae0c76bf4c83b5f5b13f09841b17def22cdccb86d373711bf879
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/migrate_node_type_consistency.py
    sha256: a3e7bc170e60f406a73e06c893d74f5253671028d3d40cc15ecf882b6684a69e
    role: context
  - path: scripts/normalize_homeoviscous_nodes.py
    sha256: 9b219161570aff3ca48bf79d7fac0fe0da0a629a32ce6ca60bee9b4b9d0f4bc9
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_temperature_delta_high_graph_183.py
    sha256: dcade5d2fdf07c76e06cd5d8abca898af95a8faabf70e45a62bebf951f2ae31b
    role: context
  - path: scripts/review_temperature_delta_very_low_graph_183.py
    sha256: 1ac23973b6cf54861f6ae79afefe93e39cc9382a93c73c36a8daa37b376334d0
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
  path: data/traits/environment/temperature_delta_very_low.yaml
  target_id: METPO:1000483
  label: temperature delta very low
  ownership_note: Check the four-degree growth breadth of the Norwegian Phaeocystis
    isolate. Evaluate the same temperature series for an independent interval and
    bound the claim to the reported study.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000483
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: An optimum alone cannot establish a breadth. No observation links an RNA
      helicase or a specific membrane process to this four-degree difference.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1000483
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1000483
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1000483
  command: uv run --offline python .temp/causal-20261210/inspect_pushed_batch_v114.py
    inspect_thermalwidths_final_v1.py 2d9ad84fb75096bbe64739418c5ad3cea19659eb8e0a5ebbb2931fc5aa84d0b6
    thermalwidths v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1000483
  command: uv run --offline python .temp/causal-20261210/verify_planned_index_changes_v130.py
    verify thermalwidths v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified the ontology, 3 retained files and 5 excerpt
    occurrences for this record.
  target_ids:
  - METPO:1000483
  command: uv run --offline python .temp/causal-20261210/verify_thermalwidths_environment_sources_v1.py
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
  - METPO:1000483
  command: uv run --offline python .temp/causal-20261210/check_thermalwidths_candidates_v127.py
    thermalwidths check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 4 unresolved, 1 absent from abstracts. Europe PMC could not resolve the
    four excerpts from Wang and colleagues. All four match the publisher PDF. The
    excerpt from the diatom comparison matches the full article and is absent from
    the abstract.
  target_ids:
  - METPO:1000483
  command: just verify-snippets --record .temp/causal-20261210/tdtiny-record-draft-v2.yaml
    --out .temp/causal-20261210/tdtiny-live-snippets-v2.tsv --delay 27
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.3354/ab00256
  locator: https://www.int-res.com/articles/ab2010/9/b009p239.pdf — Page 240, origin
    of cultures and Page 241, Table 1, maximum growth rates and Page 246, comparison
    of temperature ranges
  accessed_at: '2026-12-19T03:58:01.224302Z'
  support: supports
  summary: The Antarctic isolate was CCMP 1871 from the Bellingshausen Sea. AJ 01
    came from the Norwegian coast. Phaeocystis antarctica CCMP 1871 grew at 0, 2,
    4 and 6 °C. No growth occurred at −2 or 8 °C. Phaeocystis pouchetii AJ 01 grew
    at 4, 6 and 8 °C. The nearest tested temperatures showing no growth were 2 and
    12 °C. The authors give widths of 6 °C for the Antarctic culture and 4 °C for
    the Norwegian one. They also cite observations of growth at lower temperatures
    in other studies.
  snapshot_sha256: 4e7df2cc00344d5e5924da7dbf81e3870ab666798cf992c1d04d3bd98a52e4b2
- evidence_id: source-2
  kind: database
  reference: source:ncbi:taxonomy-phaeocystis-pontibacterium-mangiferae-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=33657,33659,2781979,2593654&retmode=xml
    — Taxon records 33657 and 33659
  accessed_at: '2026-12-19T03:58:01.224302Z'
  support: context_only
  summary: NCBI identifies Phaeocystis antarctica and Phaeocystis pouchetii at species
    rank. The paper supplies the culture designations.
  snapshot_sha256: 55506c77ea3bf955101e9832b0bbe9b0e7d7942d1e8574396a7b0524884484e6
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.3389/fmicb.2021.642811
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8072133.1/PMC8072133.1.xml
    — Results, growth rates, Figure 4 and body paragraph 31 and Results, paragraph
    31 and discussion, paragraph 62
  accessed_at: '2026-12-19T03:58:01.224302Z'
  support: supports
  summary: The species differed in their response to temperature. Melosira nummuloides
    grew best at two reported temperatures. All four strains grew at the upper end
    of the comparison. The authors also give intervals at 80 percent of the maximum
    rate. Nitzschia filiformis differed from the others at the lowest temperature.
    The positive observations alone do not establish physiological limits.
  snapshot_sha256: 5ddfc5a69ecf62dbb17ebea15234305b484a574cbfe96ae6f483ef2d1c1d8e15
- evidence_id: release-metpo
  kind: authority
  reference: METPO 2026-06-12
  locator: metpo.owl — METPO:1000303, METPO:1000306, METPO:1000483
  accessed_at: '2026-12-19T03:58:01.224302Z'
  support: supports
  summary: METPO supplies the synonym Td_1_5 and the temperature delta parent. The
    definition expresses the difference between two reported temperatures. The papers
    establish the measurements and do not prescribe the bin boundaries.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: release-pato
  kind: authority
  reference: PATO releases/2025-05-14/pato.obo
  locator: pato.obo — PATO:0000146, PATO:0001492
  accessed_at: '2026-12-19T03:58:01.224302Z'
  support: supports
  summary: PATO distinguishes temperature from growth rate. The rate in this study
    identifies the positive growth observations used to calculate the temperature
    span.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: release-go
  kind: authority
  reference: GO releases/2026-07-26
  locator: go.obo — GO:0008283, GO:0009266, GO:0009651, GO:0009767, GO:0015979, GO:0019684
  accessed_at: '2026-12-19T03:58:01.224302Z'
  support: supports
  summary: Growth, photosynthesis and responses to temperature are distinct processes.
    None of those GO terms supplies the value of a temperature difference.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: isolate
  area: identity
  topic: Identify the culture and species
  outcome: supported
  summary: The authors identify AJ 01 from the Norwegian coast as Phaeocystis pouchetii.
    NCBI supplies the species identifier. The taxon link is at species rank and the
    example names the culture.
  target_ids:
  - METPO:1000483
  evidence_ids:
  - source-1
  - source-2
  - release-metpo
- assessment_id: limits
  area: graph
  topic: Read the positive rates and flanking observations
  outcome: supported
  summary: Growth at 4, 6 and 8 °C is bracketed by observations of no growth at 2
    and 12 °C. The rate peaked at 8 °C. The reported span of 4 °C fits the 1–5 °C
    class.
  target_ids:
  - METPO:1000483
  evidence_ids:
  - source-1
  - release-metpo
  - release-pato
- assessment_id: scope
  area: graph
  topic: Separate an observed span from a species limit
  outcome: supported
  summary: The authors cite growth at a lower temperature elsewhere. In the independent
    diatom study every strain grew at the highest temperature examined. Neither study
    can establish a universal endpoint.
  target_ids:
  - METPO:1000483
  evidence_ids:
  - source-1
  - source-3
  - release-metpo
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 5 excerpt occurrences matched the retained sources. The manifest covers
    the pinned ontology and 3 external files. External file counts are 3 locally imported
    with publication pending. Each record has its own event history and a linked source
    revision. The check compared generated pages and search entries with the written
    records.
  target_ids:
  - METPO:1000483
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - release-metpo
  - release-pato
  - release-go
findings: []
actions: []
links:
- research/temperature_delta_very_low-causal-sources-2026-12-19.json
- research/temperature_delta_very_low-causal-research-2026-12-19.md
- history/records/temperature_delta_very_low/2026-12-19T035909Z-codex-d0ff71.yaml
limitations:
- Growth rate was estimated from chlorophyll measurements.
- The result describes AJ 01 under the conditions examined.
- The paper cites growth at 2 °C in a different study.
tags:
- microbiology
- microbial-physiology
- temperature_delta_very_low
- primary-evidence
```
