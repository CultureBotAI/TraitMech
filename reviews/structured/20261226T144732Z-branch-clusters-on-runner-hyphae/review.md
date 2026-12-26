# Which features of the branch clusters can be seen in Figure 1?

- Review: 20261226T144732Z-branch-clusters-on-runner-hyphae
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T14:41:01Z
- Finished UTC: 2026-12-26T14:47:32Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Figure 1 locates clusters on the runners and distinguishes them from coils and spores. The enlargement leaves the sequence of branching unresolved. The cause of the forks remains open.

## Scope And Provenance

Review what the article and Figure 1 show about cluster position, visibility and development.

Selection: The record described the original figure as inaccessible even after the image had been archived and assessed.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 551b30e7fee0ac39b9735896bf161c4336da2596.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000665 | data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml | maintained | fungal branched absorbing structure formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000665 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000665 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000665 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000665 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000665 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000665 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000665 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000665 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000665 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000665 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000665 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000665 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000665 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000665 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000665 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000665 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000665 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000665 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000665 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000665 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000665 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000665 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000665 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000665 | The structural canonical example audit passed with live resolution disabled. The existing species example and its taxonomic identifier were unchanged. |
| discussion and provenance tests | passed | True | traitmech:000665 | All 45 additional tests passed for discussion anchors and data, curation events and offline snippet verification. |
| candidate | passed | True | traitmech:000665 | Three excerpts matched text from the archived article and figure caption. The record passed the guarded round trip and the checks for graphs, predicates, examples, evidence and discussion anchors. |
| source check | passed | True | traitmech:000665 | Checked the article DOI and the figure link, image size, scale and description of the panels. Inspected the original image at the resolution supplied by PMC. The two older citations retain their earlier assessments. |
| product comparison | passed | True | traitmech:000665 | Checked the rendered notes, figure citation and discussion, as well as the earlier evidence, species example and unchanged graph priority. |
| qc | passed | True | traitmech:000665 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000665 | The 99 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which features distinguish the clusters from nearby structures?

identity: supported. Targets: traitmech:000665.

Panel G identifies a tightly coiled mass near a spore. In J the cluster and the round spore have different labels. The short branches form groups on the runners. In L and M the authors identify groups in different parts of the mycelium.

### Can the image resolve each fork?

evidence: supported. Targets: traitmech:000665.

Panel K enlarges the group, but several branches cross. The authors describe a resemblance before adopting the label BAS. The plate shows neither a sequence of forks in one cluster nor a measurement of diameter at successive divisions.

### Does failure to recognize a cluster mean that none formed?

scope: supported. Targets: traitmech:000665.

The authors report fine branches among tangled hyphae. Recognition depends on whether the branches can be distinguished. The panels and the observations in liquid culture cannot establish absence.

### Is a causal graph for the branching pattern supported?

graph: concern. Targets: traitmech:000665.

The plots quantify growth or biomass. Uptake in existing branches and the reported change in NMT1 expression do not identify a cause of repeated branching. No local force driving each fork was established.

## Findings

### bas-protein-formation-gap: The cause of repeated branching on the runner remains open

major / open / confirmed; issue key: bas-formation-specific-protein-and-morphology-gap.

The original plate verifies where the clusters lie. Overlap obscures the forks, and the images cannot show the order of divisions within one cluster. The available evidence does not explain why the runner forms this structure.

## Recommended Actions And Acceptance Checks

### resolve-bas-formation-mechanism

Review primary observations that resolve successive forks in the same cluster and directly support a cause of this branching pattern.

- Distinguish the branch points and changes in diameter from overlap, coils, spores and arbuscules.
- Separate evidence of formation from bulk growth, uptake after formation and expression differences.
- For a molecular explanation, verify the functional role, the protein example and its source organism. For a physical explanation, verify the local driver and the causal path to the specific structure.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| myristate2020web | DOI:10.1073/pnas.2006948117; https://pmc.ncbi.nlm.nih.gov/articles/PMC7568319/ — Results on the morphology of the mycelium, comparison with liquid culture and Discussion of NMT1. | supports | The authors first describe a resemblance to branched absorbing structures. They then use BAS for these clusters. Tangled hyphae hindered recognition in liquid culture. The change in expression does not establish the cause of branching. |
| platepage | DOI:10.1073/pnas.2006948117; https://pmc.ncbi.nlm.nih.gov/articles/PMC7568319/figure/fig01/ — Figure 1 caption and image link, panels A–C, G and I–M. | supports | The caption assigns branching and cluster formation to J and the enlarged view to K. The plots report growth increment or biomass. The caption gives a 200 µm scale for the views in G and I–M. |
| plateimage | DOI:10.1073/pnas.2006948117; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e628/7568319/47066a80cb6d/pnas.2006948117fig01.jpg — Figure 1, original 757 by 667 pixel image. | supports | G shows a coil beside the parent spore. J distinguishes the round spore from the clusters on the runner. The branches in K overlap. The labels in L and M put clusters in views of the growing front and of spores, respectively. These panels do not trace a single structure over time. |

## Limits And Additional Notes

- The three archived objects represent one study. The text is an extraction. The figure page supplies the caption and points to the inspected image. This check did not include the full PDF or supplementary materials.
- The 1998 definition source, the 2019 species example and the corresponding taxonomic determination retain their previous assessments. They were not reverified against the original publications or a live taxonomy service.
- A static image can show where a cluster lies. It cannot show how the axes of a single cluster divide over time. The available evidence leaves the driver of this branching pattern unresolved.
- Local catalog queries by the three object identifiers and the DOI returned no entries. The historical text receipt was pending. Only lookup records were used for the two figure objects. No acquisition or registration was attempted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T144732Z-branch-clusters-on-runner-hyphae
kind: record
repository: CultureBotAI/TraitMech
title: Which features of the branch clusters can be seen in Figure 1?
started_at: '2026-12-26T14:41:01Z'
finished_at: '2026-12-26T14:47:32Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the original image with its caption, the
    wording of the Results and the two earlier source assessments.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Figure 1 locates clusters on the runners and distinguishes them from coils
  and spores. The enlargement leaves the sequence of branching unresolved. The cause
  of the forks remains open.
scope:
  description: Review what the article and Figure 1 show about cluster position, visibility
    and development.
  selection: The record described the original figure as inaccessible even after the
    image had been archived and assessed.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000665
  exclusions:
  - target: Earlier publications and species identity
    reason: The two earlier evidence items and the canonical example are unchanged.
      This review covers Sugiura and colleagues only.
  - target: Supplementary figures and measurements
    reason: The inspected materials cover the article text and Figure 1. No measurements
      of unresolvable branch points were inferred.
source:
  git_revision: 551b30e7fee0ac39b9735896bf161c4336da2596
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
    sha256: 79dafd0107651898e038b7438bdf7c440935bb150ee56e9293a0074182f44575
    role: context
  - path: app/discussions/data.js
    sha256: b27d848dda52a2c1e5317200c959b70e28da9f1ec76c9434eac37bfa0ec09891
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
    sha256: 9306b0a6dbacb98892abc7ca8bdeaf544746bbba1f3e95cd442202556d62fa76
    role: context
  - path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    sha256: 924b40b65ff36025c5a0972a931407cf89a9c62e72a152527f665b759eba5641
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-10-07T142414Z-codex-636fb7.yaml
    sha256: 75da0e2990ce13f8cb0e4eb14c0aeee6991a807e6eb2ef5a1c8f4caf2cd86866
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-12-14T225646Z-codex-d015a7.yaml
    sha256: a7eadcfa1d89514e2f42736e53c173d5e33f7dc98a80014abdb91885109e085a
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-12-26T144216Z-codex-d0e450.yaml
    sha256: 8360aa7a873172f4043279cc3d5696cd03e41aaff500f161d3c821c487f76b59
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
    sha256: 3f66225d382e08a1b45fa7e1af3820647516c8dffa55ac86882dc686708daaa6
    role: context
  - path: pages/category/ecology.html
    sha256: cfdb21f2ecb3b3b80d4df8e1e28c47597e0f5ddabb6009e9acea423b9dd4b178
    role: context
  - path: pages/category/environment.html
    sha256: 5ef4dc892ecd08f8098933a00ea9e6d884690ef4f01f9265e4d7c3a764331472
    role: context
  - path: pages/category/genomics.html
    sha256: 6fb45896674cdead0db747ca28478ef5e380261f32fbe1b247dc8796da497dc7
    role: context
  - path: pages/category/metabolism.html
    sha256: 9d1c1df1d5e313681ce17db2190df5b07bda3e25a807cfe7eb58486191a8836e
    role: context
  - path: pages/category/morphology.html
    sha256: 313247ce10df4d352dc467b51a660083f0e7633abaf10d435a3689757a0ad066
    role: context
  - path: pages/category/observation.html
    sha256: 8a671a34d65a72e0e0d84a6d6461e04ea5590c2c6d204f95c2b4e1bff2e5ec1f
    role: context
  - path: pages/category/other.html
    sha256: 4965154abd6c7782de98e06aa5efc6ead04ed923282307d608de733940fd3e21
    role: context
  - path: pages/category/physiology.html
    sha256: 1ab08bab4189a89f0c59fcd82b96cb291bab09b45a771feb90868a30c52f1cd3
    role: context
  - path: pages/category/quantitative_property.html
    sha256: e400e0248ac1493b5cf190b3fb339719820e84df9d580e39b9c31d65241b6c5b
    role: context
  - path: pages/category/upper.html
    sha256: 353fea6b10b2ab86445b048c7d442fd717ef2f668706f11206a5f9e50de206d9
    role: context
  - path: pages/data/traits.json
    sha256: d7284e5ed83e7aa37e1969c7fb82817c9e96795eaa01ec5c56f45dfb66d697c4
    role: context
  - path: pages/graph.html
    sha256: ec15e2a2934074c0293cd67f9a3eecf861083f8aa1bb83dc905a016341540350
    role: context
  - path: pages/index.html
    sha256: 469ff8ca65be43a1d2a9c586187efed0b07d5457a40b34a538446a32b85a1f69
    role: context
  - path: pages/map.html
    sha256: b58cb5397fe8796b27c3868f882eb2ac262a2eafb40f35c7cf8122f2dff786a9
    role: context
  - path: pages/sequence-map.html
    sha256: e858fe391a01688406b4df20698580ea9fc05aeace9e165e2e10e98a2330f9f2
    role: context
  - path: pages/traits/morphology/fungal_branched_absorbing_structure_formation.html
    sha256: 694f936798ef3a5175dcf620121fe36e7532dc19caa53b3143e6a4c2d5a91ce6
    role: context
  - path: pages/umap.html
    sha256: f7594655bcfaf571b4b32e15d9c903a389d1370dd255d9fc856fb705853287d1
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 75a411ce9df2836e76c711e536c0e2f374ad28e147ae067b4864aca67920fab0
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 70d730a52d9fed5f8209094e87901d40a10865ef2df03ce2b119802511c2dd74
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-branching-research-2026-12-26.md
    sha256: a4ff4fa068c037982d64e0652d3dd5957b5171581cf5b3eb13fe4eefcacc8ff9
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-branching-sources-2026-12-26.json
    sha256: fe6f7236078e2b89a04aa1682017d377400a3689ad527823cce91e4fc53177dd
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-causal-research-2026-12-14.md
    sha256: 945857273a448c13d0f3bf9ec66a1dc9ca7001756c9294df15a1394c704c754c
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-causal-sources-2026-12-14.json
    sha256: 0f8f90aa14dfa2812c57fe775e4d6047e758f0885dbd0fc4f32e6a1b66bbab3a
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-mechanism-followup-2026-12-18.json
    sha256: df21366a0b3eb16759c50b094c71b1dbe485ebc8625025c39314a64095386124
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-mechanism-followup-2026-12-18.md
    sha256: 5966f6164f0fe8f9a0b287af214b4fabeabc51751001e5171f279181dc93bec7
    role: context
  - path: reviews/structured/20261214T231759Z-bas-formation-context-and-protein-gap/review.md
    sha256: 57d41fcf22dc23b85aae62524fd443402d86b610c4441158a6f0eff234489e49
    role: context
  - path: reviews/structured/20261214T231759Z-bas-formation-context-and-protein-gap/review.yaml
    sha256: aa249757076e62052d92092092309751c1f40a1bcf73017ca35a22ef80881342
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_fungal_branched_absorbing_structure_formation_trait.py
    sha256: 886d85e096bd9a24a3ac145a27c87c30f6c964691b8a42eb4096f8ebf77c59cd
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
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
  path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  target_id: traitmech:000665
  label: fungal branched absorbing structure formation
  ownership_note: Authorized fungal morphology research; retain precise BAS identity
    and distinguish uptake from formation.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the verified inventory. Protein use did not
    change.
  target_ids:
  - traitmech:000665
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000665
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
  - traitmech:000665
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
  - traitmech:000665
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 947 records with
    graphs.
  target_ids:
  - traitmech:000665
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 321 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation and guarded writes.
  target_ids:
  - traitmech:000665
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000665
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000665
  command: just validate-strict data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing species example and its taxonomic identifier were unchanged.
  target_ids:
  - traitmech:000665
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events and offline snippet verification.
  target_ids:
  - traitmech:000665
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: Three excerpts matched text from the archived article and figure caption.
    The record passed the guarded round trip and the checks for graphs, predicates,
    examples, evidence and discussion anchors.
  target_ids:
  - traitmech:000665
  command: .venv/bin/python .temp/causal-20261210/runner-branches-m5-v1681/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the article DOI and the figure link, image size, scale and description
    of the panels. Inspected the original image at the resolution supplied by PMC.
    The two older citations retain their earlier assessments.
  target_ids:
  - traitmech:000665
  command: .venv/bin/python .temp/causal-20261210/runner-branches-m5-v1681/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the rendered notes, figure citation and discussion, as well as
    the earlier evidence, species example and unchanged graph priority.
  target_ids:
  - traitmech:000665
  command: .venv/bin/python .temp/causal-20261210/runner-branches-m5-v1681/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed on the source commit. Two existing warnings concern upstream
    catalog licensing.
  target_ids:
  - traitmech:000665
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 99 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000665
  command: .venv/bin/python .temp/causal-20261210/runner-branches-m5-v1681/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: myristate2020web
  kind: primary_source
  reference: DOI:10.1073/pnas.2006948117
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7568319/ — Results on the morphology
    of the mycelium, comparison with liquid culture and Discussion of NMT1.
  accessed_at: '2026-12-26T14:41:02Z'
  support: supports
  summary: The authors first describe a resemblance to branched absorbing structures.
    They then use BAS for these clusters. Tangled hyphae hindered recognition in liquid
    culture. The change in expression does not establish the cause of branching.
  snapshot_sha256: 04fa251928f1993e761573386d549367ddf09643847165ec1ef8bf79c31e7f5a
- evidence_id: platepage
  kind: primary_source
  reference: DOI:10.1073/pnas.2006948117
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7568319/figure/fig01/ — Figure
    1 caption and image link, panels A–C, G and I–M.
  accessed_at: '2026-12-26T14:41:02Z'
  support: supports
  summary: The caption assigns branching and cluster formation to J and the enlarged
    view to K. The plots report growth increment or biomass. The caption gives a 200
    µm scale for the views in G and I–M.
  snapshot_sha256: f2663280324f9123320aea7a71aae994757987cd88e5349accac64e24dceebfa
- evidence_id: plateimage
  kind: primary_source
  reference: DOI:10.1073/pnas.2006948117
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e628/7568319/47066a80cb6d/pnas.2006948117fig01.jpg
    — Figure 1, original 757 by 667 pixel image.
  accessed_at: '2026-12-26T14:41:02Z'
  support: supports
  summary: G shows a coil beside the parent spore. J distinguishes the round spore
    from the clusters on the runner. The branches in K overlap. The labels in L and
    M put clusters in views of the growing front and of spores, respectively. These
    panels do not trace a single structure over time.
  snapshot_sha256: 6db903c146566fd2856c3ad0eb03106a0b661ef74698ed0789aeed21eebdf778
assessments:
- assessment_id: position
  area: identity
  topic: Which features distinguish the clusters from nearby structures?
  outcome: supported
  summary: Panel G identifies a tightly coiled mass near a spore. In J the cluster
    and the round spore have different labels. The short branches form groups on the
    runners. In L and M the authors identify groups in different parts of the mycelium.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - platepage
  - plateimage
- assessment_id: forks
  area: evidence
  topic: Can the image resolve each fork?
  outcome: supported
  summary: Panel K enlarges the group, but several branches cross. The authors describe
    a resemblance before adopting the label BAS. The plate shows neither a sequence
    of forks in one cluster nor a measurement of diameter at successive divisions.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - myristate2020web
  - platepage
  - plateimage
- assessment_id: visibility
  area: scope
  topic: Does failure to recognize a cluster mean that none formed?
  outcome: supported
  summary: The authors report fine branches among tangled hyphae. Recognition depends
    on whether the branches can be distinguished. The panels and the observations
    in liquid culture cannot establish absence.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - myristate2020web
  - plateimage
- assessment_id: formation
  area: graph
  topic: Is a causal graph for the branching pattern supported?
  outcome: concern
  summary: The plots quantify growth or biomass. Uptake in existing branches and the
    reported change in NMT1 expression do not identify a cause of repeated branching.
    No local force driving each fork was established.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - myristate2020web
  - platepage
  - plateimage
findings:
- finding_id: bas-protein-formation-gap
  issue_key: bas-formation-specific-protein-and-morphology-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cause of repeated branching on the runner remains open
  description: The original plate verifies where the clusters lie. Overlap obscures
    the forks, and the images cannot show the order of divisions within one cluster.
    The available evidence does not explain why the runner forms this structure.
  target_ids:
  - traitmech:000665
  field_paths:
  - causal_graphs
  - discussions#fungal-bas-formation-and-function
  evidence_ids:
  - myristate2020web
  - platepage
  - plateimage
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    role: authoritative trait record
actions:
- action_id: resolve-bas-formation-mechanism
  description: Review primary observations that resolve successive forks in the same
    cluster and directly support a cause of this branching pattern.
  finding_ids:
  - bas-protein-formation-gap
  target_ids:
  - traitmech:000665
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish the branch points and changes in diameter from overlap, coils, spores
    and arbuscules.
  - Separate evidence of formation from bulk growth, uptake after formation and expression
    differences.
  - For a molecular explanation, verify the functional role, the protein example and
    its source organism. For a physical explanation, verify the local driver and the
    causal path to the specific structure.
links:
- research/fungal_branched_absorbing_structure_formation-branching-sources-2026-12-26.json
- research/fungal_branched_absorbing_structure_formation-branching-research-2026-12-26.md
- history/records/fungal_branched_absorbing_structure_formation/2026-12-26T144216Z-codex-d0e450.yaml
- reviews/structured/20261214T231759Z-bas-formation-context-and-protein-gap/review.yaml
- research/fungal_branched_absorbing_structure_formation-causal-sources-2026-12-14.json
- research/fungal_branched_absorbing_structure_formation-mechanism-followup-2026-12-18.json
- research/fungal_branched_absorbing_structure_formation-mechanism-followup-2026-12-18.md
limitations:
- The three archived objects represent one study. The text is an extraction. The figure
  page supplies the caption and points to the inspected image. This check did not
  include the full PDF or supplementary materials.
- The 1998 definition source, the 2019 species example and the corresponding taxonomic
  determination retain their previous assessments. They were not reverified against
  the original publications or a live taxonomy service.
- A static image can show where a cluster lies. It cannot show how the axes of a single
  cluster divide over time. The available evidence leaves the driver of this branching
  pattern unresolved.
- Local catalog queries by the three object identifiers and the DOI returned no entries.
  The historical text receipt was pending. Only lookup records were used for the two
  figure objects. No acquisition or registration was attempted.
tags:
- microbiology
- fungi
- morphology
```
