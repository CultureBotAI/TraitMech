# Which record should a search for Zorya III find?

- Review: 20261226T175303Z-zorya-iii-name
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T17:44:14Z
- Finished UTC: 2026-12-26T17:53:03Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Zorya III retrieves the existing Zorya type III record. The graph places the three named types directly under Zorya. The later use of the name supplies no independent test of type III activity.

## Scope And Provenance

Review the type III name, parent links and limits of the retained evidence.

Selection: The type III record lacked a graph and quoted a shorter name that the browser could not find.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 747c54a4d1fda962f058c092891458ec70d82ee6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000576 | data/traits/genomics/zorya_type_iii_system.yaml | maintained | Zorya type III system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000576 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000576 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000576 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000576 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000576 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000576 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000576 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000576 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000576 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000576 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000576 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000576 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000576 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000576 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000576 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000576 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000576 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000576 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000576 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000576 | The dashboard reflects the new curation timestamp and 959 records with graphs. |
| focused tests | passed | True | traitmech:000576 | All 358 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes the Zorya type III writer, exact synonyms, the page renderer and browser filtering. |
| history recheck | passed | True | traitmech:000576 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000576 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000576 | The structural canonical example audit passed with live resolution disabled. The existing example was preserved. |
| discussion and provenance tests | passed | True | traitmech:000576 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000576 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. Four distinct recorded excerpts support three direct parent links. |
| source check | passed | True | traitmech:000576 | Matched four excerpts to their first committed versions. Checked the naming history, all three direct children and the earlier proposal. The original publications were unavailable for direct comparison. |
| product comparison | passed | True | traitmech:000576 | The rendered page preserves all three relationships, their evidence and all four grounded classes. The open discussion links to type III. In both the full browser and genomics table, the short form now returns the same row as the long name and identifier. The previous pages returned no match for the short form. |
| qc | passed | True | traitmech:000576 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000576 | The 116 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Does Zorya III refer to a separate class?

identity: supported. Targets: traitmech:000576.

The authors use different forms for the same distinctive composition. The short name was absent from the prior inventory of labels and synonyms. Both strings now retrieve one record. The identifier, definition and older synonym are unchanged.

### Which parts of the first paper support the name?

evidence: supported. Targets: traitmech:000576.

The earlier review records a disagreement between the Results paragraph and the Discussion and Figure 2C. The later Introduction uses the short name and agrees with the latter description. It cites Payne for the classification. No fresh full-text comparison was possible.

### What supports three branches?

graph: supported. Targets: traitmech:000576.

The individual parent assignments, the two existing sibling graphs and the history of the family agree. Each class links directly to Zorya. The numbering does not make type III a descendant of either sibling.

### How many independent accounts do the quoted passages represent?

evidence: supported. Targets: traitmech:000576.

The four quotations come from two publications. The repeated passages in the family and sibling records are copies of the same evidence. They do not create additional studies.

### Do observations on the first two types explain type III activity?

scope: unknown. Targets: traitmech:000576.

The later paper uses the type III name in its introduction. Its functional observations about types I and II cannot establish a mechanism for type III. The discussion retains that question.

### Does the example establish activity in the source strain?

scope: unknown. Targets: traitmech:000576.

The curated example records where the locus originated. The reported assay used a different host. The source strain remains an example of possession only.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| third | data/traits/genomics/zorya_type_iii_system.yaml; Two published names, evidence notes, example and open discussion | supports | The earlier passage uses Zorya type III. The later one uses Zorya III for the same class. The notes identify a conflict in the earlier paper and distinguish the source strain from the assay host. |
| first | data/traits/genomics/zorya_type_i_system.yaml; Third evidence item, direct parent and final graph edge | supports | The comparison names Zorya I and II together. The existing type I graph and its parent field agree on the family. |
| second | data/traits/genomics/zorya_type_ii_system.yaml; First evidence item, direct parent and final graph edge | supports | The cited passage explicitly limits its claim to Zorya II. The direct parent and existing graph link point to the same family. |
| family | data/traits/genomics/zorya_system.yaml; Last two evidence items, curation history and open discussion | supports | The last two excerpts are also present in the two older child records. The curation history identifies all three narrower classes. |
| initial | history/records/zorya_type_iii_system/2026-10-03T191453Z-codex-1cc7b3.yaml; First type III history event | supports | The record was added as a possession trait under Zorya. The curator recorded both references at that time. |
| crosslink | history/records/zorya_system/2026-10-03T191455Z-codex-fcc021.yaml; History of the family when type III was added | supports | The same revision linked the type III class to the family while leaving the question of function open. |
| older | history/records/zorya_system/2026-09-15T134745Z-codex-bd2a11.yaml; Original family history | supports | The record of the family predates the three child records. Its original version already carries both passages about types I and II. |
| one | history/records/zorya_type_i_system/2026-10-02T201402Z-claude-code-f4783a.yaml; Creation of the first named type | supports | The separate type I entry records the original assignment under Zorya. |
| two | history/records/zorya_type_ii_system/2026-10-02T180802Z-codex-631271.yaml; Creation of the second named type | supports | The type II entry predates the type I entry in this repository. Their names do not encode the order of curation. |
| previous | proposals/metpo_traitmech_v453/metpo_proposal_classes_robot.tsv; Class row, label, exact synonym and record identifier | supports | The proposal for this identifier has the longer synonym Zorya type III. It is a record of the earlier name and supplies no separate publication evidence. |
| availability | Local search for the Zorya publications; Archived files and local literature catalog | unknown | The search yielded no local copy of the two cited papers. All four retained quotations match their first committed versions. The reported discrepancy could be checked against the original curation notes only. |

## Limits And Additional Notes

- The four quotations match the retained records. Neither original paper was available for fresh comparison. The account of the discrepancy in Payne relies on the earlier review.
- Mariano and colleagues cite Payne for type III. Their later use of the name does not supply an independent functional test of that type.
- The existing example records the strain of origin. Type III function in that strain and the roles of individual components remain unresolved. No new taxonomic or protein verification was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T175303Z-zorya-iii-name
kind: record
repository: CultureBotAI/TraitMech
title: Which record should a search for Zorya III find?
started_at: '2026-12-26T17:44:14Z'
finished_at: '2026-12-26T17:53:03Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator verified the original record versions, compared
    the three direct parent assignments and exercised the browser search against the
    old and current tables.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Zorya III retrieves the existing Zorya type III record. The graph places
  the three named types directly under Zorya. The later use of the name supplies no
  independent test of type III activity.
scope:
  description: Review the type III name, parent links and limits of the retained evidence.
  selection: The type III record lacked a graph and quoted a shorter name that the
    browser could not find.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000576
  exclusions:
  - target: Fresh publication and taxonomy checks
    reason: The papers were unavailable locally. The existing example was preserved
      without renewed taxonomic resolution.
  - target: Mechanistic interpretation and edits to related records
    reason: The other types and their family served as context only. The evidence
      for the name leaves function unresolved.
source:
  git_revision: 747c54a4d1fda962f058c092891458ec70d82ee6
  state: git_commit
  inputs:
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
    sha256: 1d2863537a2e57623f1ab6acfd62ada3fb7de889897383fcd7d5db572cdad449
    role: context
  - path: app/dashboard/priority.html
    sha256: 35132f3ad0bb60d9ba2b44a946dcf44e11df373c6662289883e964f0ee4c660f
    role: context
  - path: app/dashboard/priority.json
    sha256: 022333ddbe3870188fd5af5cd26cb6d89b2b597cf5a5e6ce31f3ead4ded6b053
    role: context
  - path: app/discussions/data.js
    sha256: 009822b5bbbbde6c89e722375d7b559e70a4b888be5688e21fb2f190e2dcde46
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
    sha256: f0504e35e4a57d06d0b5da69d3b0bf816206f6127397ae7ff5156f563add92be
    role: context
  - path: data/traits/genomics/zorya_system.yaml
    sha256: 4c4f3cfaf886a83b173aac64cc89f6545abdb8ef80494ff0f0f2bb297ef74b6a
    role: context
  - path: data/traits/genomics/zorya_type_i_system.yaml
    sha256: a1281526bbf44fc4cedd108d153db3798ac49b595f4c73564e7e7ef1225b5175
    role: context
  - path: data/traits/genomics/zorya_type_ii_system.yaml
    sha256: bb108cc165416f408832d4bdf3f4f584a21e0aaafb5e6316929293c6e4f567e2
    role: context
  - path: data/traits/genomics/zorya_type_iii_system.yaml
    sha256: 7d551cb589bf86682e542b52655b50b22b1deda65668c4b2a08250fa25f1b2ee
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
  - path: history/records/zorya_system/2026-09-15T134745Z-codex-bd2a11.yaml
    sha256: e8ac8b054c92309899f23d5911ace25129b427da5c45ac301714bde39300aaa1
    role: context
  - path: history/records/zorya_system/2026-10-02T180803Z-codex-2056b6.yaml
    sha256: 6357cc5c1bc4bbce7aaeeb73948905b208e3206afceab50b3c323dfa4beb2949
    role: context
  - path: history/records/zorya_system/2026-10-02T201402Z-claude-code-87e434.yaml
    sha256: cf6c7f688bb6b46b40507a355d5c566cbc6a94564a39807d59521bcb09fb0874
    role: context
  - path: history/records/zorya_system/2026-10-03T191455Z-codex-fcc021.yaml
    sha256: b2f3925055e1ae2405adad90151766d19f29e5c2f6cc03a19d9c4cc830251cdc
    role: context
  - path: history/records/zorya_type_i_system/2026-10-02T201402Z-claude-code-f4783a.yaml
    sha256: e13a69e5476b63d80d7f24b749c75d4615e142e0cbd8433da740b0965c320995
    role: context
  - path: history/records/zorya_type_ii_system/2026-10-02T180802Z-codex-631271.yaml
    sha256: 1427d606bdc11dfaa1103d2d2ed4cdf10086bed67d913437a13440fdbeec1407
    role: context
  - path: history/records/zorya_type_iii_system/2026-10-03T191453Z-codex-1cc7b3.yaml
    sha256: 5ddde11393b50a8cf1b6507c24be0b1cc6684c2b002af38702c750940a7b2e32
    role: context
  - path: history/records/zorya_type_iii_system/2026-12-26T174729Z-codex-797a13.yaml
    sha256: f71901d63e7ebc86c44511c9c74ae4948c06d0b3be0fd0079ed03c9614f0d623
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
    sha256: 555605f8ce3fba16083e3ea8c55d7d340f8fcd1db17c4a3bbda3dc485474e823
    role: context
  - path: pages/category/ecology.html
    sha256: 4bc9b3f865560042278114435b01efb82aad37733cafd4d45218d793b7b97720
    role: context
  - path: pages/category/environment.html
    sha256: 79d35e13db4ada13834ab64c314b0235d61025fcb08402d5f6af57eb7e7f3916
    role: context
  - path: pages/category/genomics.html
    sha256: 5f204f2a42bdfe8732bf2cf934d5dcf367e48ca98305dd97a4f672741f72b723
    role: context
  - path: pages/category/metabolism.html
    sha256: 53ba51f26693d3734fe200d8bb78b234ce65df06e110bdb3d2e7c58c96645f52
    role: context
  - path: pages/category/morphology.html
    sha256: 2c5eefa0f95898af52efb377d2fefc21b59bf8a463f4c0f226e79d53964b03d5
    role: context
  - path: pages/category/observation.html
    sha256: 5fdf861831546fb7114d92d07e44667fbf1002f78df1148d56a4d39580c5b336
    role: context
  - path: pages/category/other.html
    sha256: 86086a03193749900a93215baa5313e6c4201a84ab7da64077dc8202d80f064d
    role: context
  - path: pages/category/physiology.html
    sha256: 9d30e314684594876206772da20363941d4dce8ad4f067929215275941ef5392
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 2919f43f87e1993ff755ad2b14fc7d9508988ee6ed37e8922879a785544aef50
    role: context
  - path: pages/category/upper.html
    sha256: 5b921a99d113234a5420f1fffd3e364d64cc8d9531cf9b99bb05fc16732286b4
    role: context
  - path: pages/data/traits.json
    sha256: 50149afa44c7d6e0969b112ed7f278b529f0b1d4ef12d100c65a669b7c4b4a8b
    role: context
  - path: pages/graph.html
    sha256: da785ba98a23638b4e3056709c4262dce4734f334ee5ccf2e55f83af0449a714
    role: context
  - path: pages/index.html
    sha256: cb3d8635a5ecbf8a050483b2fbf47127899a32a786b076ce758de3d13a771602
    role: context
  - path: pages/map.html
    sha256: c2167853b3b990cc2b7c3b02b1dfb9dc5ba2d5ec95cda0fe7ae02c262f23dd36
    role: context
  - path: pages/sequence-map.html
    sha256: 0fb1351fc8746e51db3f1427ffaaf8eb6b4447e641f4769e62576d8b4ea29cb7
    role: context
  - path: pages/traits/genomics/zorya_type_iii_system.html
    sha256: 33b42d7ff15190a04d18e84b5a6d3a054788e9f1a9c2d45201e8099f0ae6456f
    role: context
  - path: pages/umap.html
    sha256: 114746980fef6ea1337950cfcf82cc307d1262838c226e49c0e34ff167236f63
    role: context
  - path: proposals/metpo_traitmech_v453/metpo_proposal_classes_robot.tsv
    sha256: 06d4be2f8c2c9935a1e005e19647ef1d9b50e9492226c1f68937c2d407f87895
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: d83f520f24b4951ef6cfeb81c51695904550a456fe1b4597bdec865283c3a220
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 52de1471505fdee715baecb8d5d019334709ea80312b75ee60424782696e4078
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/zorya_type_iii_system-classification-research-2026-12-26.md
    sha256: 5d443816e493d185a1a68447d6cfbd48a467f7c6e1f2c3b919e130cedb0b0c4a
    role: context
  - path: research/zorya_type_iii_system-classification-sources-2026-12-26.json
    sha256: 5f2e1bb3b0841c60cde75d6ec5fed2c620afaf5b39ec04cf8fa9f07fcf81c922
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_zorya_system_trait.py
    sha256: 327c27ac2e1cb445205ec1448907e475806046b7a3b91e4603b4605158c0fa55
    role: context
  - path: scripts/add_zorya_type_i_system_trait.py
    sha256: 162b4da3dac47042bae9b14e04d50e88b4fa7e09a19e8cf1d86a8f1bd17b9b45
    role: context
  - path: scripts/add_zorya_type_ii_system_trait.py
    sha256: 68d8bafd082b695ebdb7279d9d1c28416e6ae3fc90ab870ad47418a2968e08a2
    role: context
  - path: scripts/add_zorya_type_iii_system_trait.py
    sha256: ca543a792f0c1b0e91a4f3202d28ac28bc20c4a67d59d803bb48162f05c8c12d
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
  - path: scripts/audit_exact_synonyms.py
    sha256: 29a1fee4cbcc52abd5568646a4b68331bb07329962e2a8c78a9e13d9e10922f3
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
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
  - path: src/traitmech/templates/record-browser.js
    sha256: f52a48788da1a202d2edf178a2d07d3f06e047d0be70b84d4ffff6054d0d1112
    role: context
  - path: src/traitmech/templates/record_table.html
    sha256: f73a337f85e209411d7eef516212ee943b694d7ee5de605f0cedbe1411d7cc45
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
  - path: tests/test_add_zorya_type_iii_system_trait.py
    sha256: 929abbdef7c42a27bbbd4efb3e363f54c71fe09601a9a0b4c6f8c030dea42167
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
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_curation_event.py
    sha256: 8cc01fdd5b6854da6d553f3da12cf5ee47cd8f7926da4154e2835901fa577714
    role: context
  - path: tests/test_exact_synonym_audit.py
    sha256: 14bee478f0617c6fcdb68c2a99e51e6a4c2948562294aaaa73d373a41275dedb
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
  - path: tests/test_record_browser.py
    sha256: a322e1c02636dba39fa6dbc3468cee9ab5ab65d8371903deee8ea7afd08f010d
    role: context
  - path: tests/test_render_trait_pages.py
    sha256: e785b78484951c64f54b00021f200169ca1280b034e18dd687e3f1cac118807a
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
  path: data/traits/genomics/zorya_type_iii_system.yaml
  target_id: traitmech:000576
  label: Zorya type III system
  ownership_note: Check how the recorded names Zorya III and Zorya type III relate
    to the family and its other two named types. Trace the reported source discrepancy
    and separate the naming evidence from claims about activity.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The classification
    introduces no new protein or accession.
  target_ids:
  - traitmech:000576
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000576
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
  - traitmech:000576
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
  - traitmech:000576
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 959 records with
    graphs.
  target_ids:
  - traitmech:000576
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 358 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes
    the Zorya type III writer, exact synonyms, the page renderer and browser filtering.
  target_ids:
  - traitmech:000576
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_exact_synonym_audit.py tests/test_record_browser.py
    tests/test_render_trait_pages.py tests/test_add_zorya_type_iii_system_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000576
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000576
  command: just validate-strict data/traits/genomics/zorya_type_iii_system.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing example was preserved.
  target_ids:
  - traitmech:000576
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
  - traitmech:000576
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The dry run, validated file round trip and checks for connectivity, grounding,
    example structure, excerpts and discussion anchors passed. Four distinct recorded
    excerpts support three direct parent links.
  target_ids:
  - traitmech:000576
  command: .venv/bin/python .temp/causal-20261210/zorya-names-m5-v1699/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Matched four excerpts to their first committed versions. Checked the naming
    history, all three direct children and the earlier proposal. The original publications
    were unavailable for direct comparison.
  target_ids:
  - traitmech:000576
  command: .venv/bin/python .temp/causal-20261210/zorya-names-m5-v1699/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page preserves all three relationships, their evidence and
    all four grounded classes. The open discussion links to type III. In both the
    full browser and genomics table, the short form now returns the same row as the
    long name and identifier. The previous pages returned no match for the short form.
  target_ids:
  - traitmech:000576
  command: .venv/bin/python .temp/causal-20261210/zorya-names-m5-v1699/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000576
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 116 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000576
  command: .venv/bin/python .temp/causal-20261210/zorya-names-m5-v1699/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: third
  kind: record_content
  reference: data/traits/genomics/zorya_type_iii_system.yaml
  locator: Two published names, evidence notes, example and open discussion
  accessed_at: '2026-12-26T17:53:03Z'
  support: supports
  summary: The earlier passage uses Zorya type III. The later one uses Zorya III for
    the same class. The notes identify a conflict in the earlier paper and distinguish
    the source strain from the assay host.
  snapshot_sha256: 7d551cb589bf86682e542b52655b50b22b1deda65668c4b2a08250fa25f1b2ee
- evidence_id: first
  kind: record_content
  reference: data/traits/genomics/zorya_type_i_system.yaml
  locator: Third evidence item, direct parent and final graph edge
  accessed_at: '2026-12-26T17:53:03Z'
  support: supports
  summary: The comparison names Zorya I and II together. The existing type I graph
    and its parent field agree on the family.
  snapshot_sha256: a1281526bbf44fc4cedd108d153db3798ac49b595f4c73564e7e7ef1225b5175
- evidence_id: second
  kind: record_content
  reference: data/traits/genomics/zorya_type_ii_system.yaml
  locator: First evidence item, direct parent and final graph edge
  accessed_at: '2026-12-26T17:53:03Z'
  support: supports
  summary: The cited passage explicitly limits its claim to Zorya II. The direct parent
    and existing graph link point to the same family.
  snapshot_sha256: bb108cc165416f408832d4bdf3f4f584a21e0aaafb5e6316929293c6e4f567e2
- evidence_id: family
  kind: record_content
  reference: data/traits/genomics/zorya_system.yaml
  locator: Last two evidence items, curation history and open discussion
  accessed_at: '2026-12-26T17:53:03Z'
  support: supports
  summary: The last two excerpts are also present in the two older child records.
    The curation history identifies all three narrower classes.
  snapshot_sha256: 4c4f3cfaf886a83b173aac64cc89f6545abdb8ef80494ff0f0f2bb297ef74b6a
- evidence_id: initial
  kind: record_content
  reference: history/records/zorya_type_iii_system/2026-10-03T191453Z-codex-1cc7b3.yaml
  locator: First type III history event
  accessed_at: '2026-12-26T17:53:03Z'
  support: supports
  summary: The record was added as a possession trait under Zorya. The curator recorded
    both references at that time.
  snapshot_sha256: 5ddde11393b50a8cf1b6507c24be0b1cc6684c2b002af38702c750940a7b2e32
- evidence_id: crosslink
  kind: record_content
  reference: history/records/zorya_system/2026-10-03T191455Z-codex-fcc021.yaml
  locator: History of the family when type III was added
  accessed_at: '2026-12-26T17:53:03Z'
  support: supports
  summary: The same revision linked the type III class to the family while leaving
    the question of function open.
  snapshot_sha256: b2f3925055e1ae2405adad90151766d19f29e5c2f6cc03a19d9c4cc830251cdc
- evidence_id: older
  kind: record_content
  reference: history/records/zorya_system/2026-09-15T134745Z-codex-bd2a11.yaml
  locator: Original family history
  accessed_at: '2026-12-26T17:53:03Z'
  support: supports
  summary: The record of the family predates the three child records. Its original
    version already carries both passages about types I and II.
  snapshot_sha256: e8ac8b054c92309899f23d5911ace25129b427da5c45ac301714bde39300aaa1
- evidence_id: one
  kind: record_content
  reference: history/records/zorya_type_i_system/2026-10-02T201402Z-claude-code-f4783a.yaml
  locator: Creation of the first named type
  accessed_at: '2026-12-26T17:53:03Z'
  support: supports
  summary: The separate type I entry records the original assignment under Zorya.
  snapshot_sha256: e13a69e5476b63d80d7f24b749c75d4615e142e0cbd8433da740b0965c320995
- evidence_id: two
  kind: record_content
  reference: history/records/zorya_type_ii_system/2026-10-02T180802Z-codex-631271.yaml
  locator: Creation of the second named type
  accessed_at: '2026-12-26T17:53:03Z'
  support: supports
  summary: The type II entry predates the type I entry in this repository. Their names
    do not encode the order of curation.
  snapshot_sha256: 1427d606bdc11dfaa1103d2d2ed4cdf10086bed67d913437a13440fdbeec1407
- evidence_id: previous
  kind: record_content
  reference: proposals/metpo_traitmech_v453/metpo_proposal_classes_robot.tsv
  locator: Class row, label, exact synonym and record identifier
  accessed_at: '2026-12-26T17:53:03Z'
  support: supports
  summary: The proposal for this identifier has the longer synonym Zorya type III.
    It is a record of the earlier name and supplies no separate publication evidence.
  snapshot_sha256: 06d4be2f8c2c9935a1e005e19647ef1d9b50e9492226c1f68937c2d407f87895
- evidence_id: availability
  kind: search
  reference: Local search for the Zorya publications
  locator: Archived files and local literature catalog
  accessed_at: '2026-12-26T17:45:18Z'
  support: unknown
  summary: The search yielded no local copy of the two cited papers. All four retained
    quotations match their first committed versions. The reported discrepancy could
    be checked against the original curation notes only.
  snapshot_sha256: 4984c1c7d1209b4a1a3113447d6f656168619ff760f244343a01b1d3fd652448
  search_scope: Checked 4,966 archived files including ignored paths and 1,486 other
    library objects including 22 spreadsheets. Checked catalog metadata, one large
    PDF and raw content for 68 failed PDF extractions. The search excludes 160 uncached
    objects, two binary images and unsupported formats. Text layers can be incomplete.
    No OCR or external retrieval.
assessments:
- assessment_id: identity
  area: identity
  topic: Does Zorya III refer to a separate class?
  outcome: supported
  summary: The authors use different forms for the same distinctive composition. The
    short name was absent from the prior inventory of labels and synonyms. Both strings
    now retrieve one record. The identifier, definition and older synonym are unchanged.
  target_ids:
  - traitmech:000576
  evidence_ids:
  - third
  - initial
  - previous
- assessment_id: discrepancy
  area: evidence
  topic: Which parts of the first paper support the name?
  outcome: supported
  summary: The earlier review records a disagreement between the Results paragraph
    and the Discussion and Figure 2C. The later Introduction uses the short name and
    agrees with the latter description. It cites Payne for the classification. No
    fresh full-text comparison was possible.
  target_ids:
  - traitmech:000576
  evidence_ids:
  - third
  - initial
  - crosslink
  - availability
- assessment_id: placement
  area: graph
  topic: What supports three branches?
  outcome: supported
  summary: The individual parent assignments, the two existing sibling graphs and
    the history of the family agree. Each class links directly to Zorya. The numbering
    does not make type III a descendant of either sibling.
  target_ids:
  - traitmech:000576
  evidence_ids:
  - family
  - third
  - first
  - second
  - one
  - two
  - crosslink
- assessment_id: repetition
  area: evidence
  topic: How many independent accounts do the quoted passages represent?
  outcome: supported
  summary: The four quotations come from two publications. The repeated passages in
    the family and sibling records are copies of the same evidence. They do not create
    additional studies.
  target_ids:
  - traitmech:000576
  evidence_ids:
  - first
  - second
  - family
  - older
  - third
- assessment_id: activity
  area: scope
  topic: Do observations on the first two types explain type III activity?
  outcome: unknown
  summary: The later paper uses the type III name in its introduction. Its functional
    observations about types I and II cannot establish a mechanism for type III. The
    discussion retains that question.
  target_ids:
  - traitmech:000576
  evidence_ids:
  - first
  - second
  - third
  - family
- assessment_id: example
  area: scope
  topic: Does the example establish activity in the source strain?
  outcome: unknown
  summary: The curated example records where the locus originated. The reported assay
    used a different host. The source strain remains an example of possession only.
  target_ids:
  - traitmech:000576
  evidence_ids:
  - third
  - initial
findings: []
actions: []
links:
- research/zorya_type_iii_system-classification-sources-2026-12-26.json
- research/zorya_type_iii_system-classification-research-2026-12-26.md
- history/records/zorya_type_iii_system/2026-12-26T174729Z-codex-797a13.yaml
- history/records/zorya_system/2026-09-15T134745Z-codex-bd2a11.yaml
- history/records/zorya_system/2026-10-02T201402Z-claude-code-87e434.yaml
- history/records/zorya_system/2026-10-02T180803Z-codex-2056b6.yaml
- history/records/zorya_system/2026-10-03T191455Z-codex-fcc021.yaml
- history/records/zorya_type_i_system/2026-10-02T201402Z-claude-code-f4783a.yaml
- history/records/zorya_type_ii_system/2026-10-02T180802Z-codex-631271.yaml
- history/records/zorya_type_iii_system/2026-10-03T191453Z-codex-1cc7b3.yaml
- proposals/metpo_traitmech_v453/metpo_proposal_classes_robot.tsv
limitations:
- The four quotations match the retained records. Neither original paper was available
  for fresh comparison. The account of the discrepancy in Payne relies on the earlier
  review.
- Mariano and colleagues cite Payne for type III. Their later use of the name does
  not supply an independent functional test of that type.
- The existing example records the strain of origin. Type III function in that strain
  and the roles of individual components remain unresolved. No new taxonomic or protein
  verification was performed.
tags:
- microbiology
- classification
- genomics
- synonyms
```
