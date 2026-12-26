# What does long mean in the Lamassu comparison?

- Review: 20261226T162246Z-long-lamassu-family
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T16:15:58Z
- Finished UTC: 2026-12-26T16:22:46Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The long and short families share a Lamassu parent. Their comparison supports the two subclass links. A numerical cutoff, subtype reassignment and family-wide mechanism remain unverified.

## Scope And Provenance

Check the direction, evidence and scope of the two family relationships.

Selection: The long family lacked a graph. The record distinguishes a relative comparison from a cutoff and leaves ambiguous cases open.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 50f03880c9b7ed7f5a9db9c15a536a86a64fbe33.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000571 | data/traits/genomics/long_lamassu_system.yaml | maintained | long Lamassu system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000571 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000571 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000571 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000571 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000571 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000571 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000571 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000571 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000571 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000571 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000571 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000571 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000571 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000571 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000571 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000571 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000571 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000571 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000571 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000571 | The dashboard reflects the new curation timestamp and 951 records with graphs. |
| focused tests | passed | True | traitmech:000571 | All 361 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes and the four relevant record writers. |
| history recheck | passed | True | traitmech:000571 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000571 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000571 | The structural canonical example audit passed with live resolution disabled. The existing example was preserved. |
| discussion and provenance tests | passed | True | traitmech:000571 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000571 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. Both graph relationships follow existing parent links. |
| source check | passed | True | traitmech:000571 | Compared the recorded paper passages with the same fields at introduction. Checked both family definitions, their common parent and the earlier verification notes. No original paper was retrieved. |
| product comparison | passed | True | traitmech:000571 | The rendered page preserves the two relationships, their evidence and all three grounded classes. The earlier question is linked to the long family. |
| qc | passed | True | traitmech:000571 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000571 | The 116 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What does long mean in this record?

identity: supported. Targets: traitmech:000571.

The two records compare the same regions of LmuB in the two families. A difference in typical length does not yield a numerical membership rule.

### What justifies the direction of the arrows?

graph: supported. Targets: traitmech:000571.

Both definitions identify a kind of Lamassu system and both records name the same parent. The arrows point from each narrower class to that parent. Neither family is placed below the other.

### Which passages support the comparison?

evidence: supported. Targets: traitmech:000571.

One passage describes the two clades and their main distinguishing feature. The second names the long and short groups explicitly. Both match their source records at introduction. Both are attributed to a single paper.

### Can an individual subtype be reassigned from this comparison?

scope: supported. Targets: traitmech:000571.

The SMEK discussion shows why each record needs a separate scope check. The classification supplies no new parent links for any subtype.

### Does the comparison assign organisms to mutually exclusive groups?

scope: supported. Targets: traitmech:000571.

The system families are the subjects of the comparison. Classification of a system does not show that an organism can carry only one family. The existing organism example is unchanged.

### Is a mechanism shared across the long family established?

scope: unknown. Targets: traitmech:000571.

The two cited passages address family classification. The open question about family-wide function and borderline cases remains linked to the long-family node. The primary text could not be checked independently.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| long | data/traits/genomics/long_lamassu_system.yaml; Definition, first evidence item, parent and discussion | supports | The long family is defined relative to the short family. The first excerpt ties the comparison to two clades. The discussion explicitly preserves the question of borderline cases. |
| short | data/traits/genomics/short_lamassu_system.yaml; Definition, parent and first evidence item | supports | The short record gives the reciprocal comparison with the same parent. Its repetition of the quotation cannot provide independent confirmation. |
| names | data/traits/genomics/lamassu_hnh_system.yaml; First evidence item | supports | The recorded passage uses both long Lamassu and short Lamassu when comparing groups. The family terminology is the relevant part of the excerpt. The source record is not the subject of either edge. |
| boundary | data/traits/genomics/lamassu_smek_system.yaml; First evidence item and discussion | supports | The same wording about the two families is recorded here. This discussion flags a case that remains unresolved. The names in the paper do not automatically determine the position of every modeled class. |
| original | history/records/long_lamassu_system/2026-10-03T143331Z-codex-302f25.yaml; First curation event | supports | The original curation history treats the paper and its supplement as one study. The event explicitly leaves a numerical threshold and automatic placement of other records out of scope. |
| verification | history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml; Original checks on the named groups | supports | The history documents exact matching against the article and related source material. The excerpt naming both families is unchanged from that commit. |
| availability | DOI:10.1073/pnas.2519643122; Local literature catalog and archived source files | unknown | No original article was identified in searchable local material. Both passages refer to one paper and were checked against the older curated records. |

## Limits And Additional Notes

- The two edge excerpts come from prior curation of one paper. This review checked the recorded text and its Git history. The article and its figures were unavailable for a fresh comparison in the searched local sources.
- The class definitions determine the direction of each relationship. A detector label or a length estimate alone cannot assign a borderline case.
- The existing example, historical source attribution and taxonomic identifiers were retained without a new primary or database check. The graph makes no functional prediction.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T162246Z-long-lamassu-family
kind: record
repository: CultureBotAI/TraitMech
title: What does long mean in the Lamassu comparison?
started_at: '2026-12-26T16:15:58Z'
finished_at: '2026-12-26T16:22:46Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator traced the recorded passages, compared both definitions
    and inspected the regenerated classification and review limits.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The long and short families share a Lamassu parent. Their comparison supports
  the two subclass links. A numerical cutoff, subtype reassignment and family-wide
  mechanism remain unverified.
scope:
  description: Check the direction, evidence and scope of the two family relationships.
  selection: The long family lacked a graph. The record distinguishes a relative comparison
    from a cutoff and leaves ambiguous cases open.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000571
  exclusions:
  - target: Direct source and taxon checks
    reason: The original paper and figures were unavailable for a fresh local check.
      The supplement, example and taxonomic attribution were preserved without independent
      review.
  - target: Function and borderline assignments
    reason: The graph describes a classification. These questions require separate
      evidence.
source:
  git_revision: 50f03880c9b7ed7f5a9db9c15a536a86a64fbe33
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
    sha256: f2e0d70eb218abfd1e29928779d72b1367015520c9d7beba58f5d5d0275ec57b
    role: context
  - path: app/dashboard/priority.html
    sha256: 5ca79bc46d353bc7fa5bea66cc531d1fe627998bae22165ee18ee4c21c7414a7
    role: context
  - path: app/dashboard/priority.json
    sha256: 12d2a72a2498c3112b3a4e21c34978b053cd79f84502596ae09a12268f5cc6d5
    role: context
  - path: app/discussions/data.js
    sha256: aa8440f2d3fd6b87722bf662b2802757cef03f6ec3f963b0ce1023673db0fc8b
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
    sha256: f232ea128ea3fe2ea3d9f7663a20a9d1f109b29199149d432623e0c25e85a4ed
    role: context
  - path: data/traits/genomics/lamassu_fmo_system.yaml
    sha256: 3bd0e8d15cf27980300c8fc955ac847179283e5654b79ceb4c28874a624ba9ff
    role: context
  - path: data/traits/genomics/lamassu_hnh_system.yaml
    sha256: e39d6cc6e7b9ceafe9f9a453bcbe0a097f65fd9e2138a1fbb8d09d9ed3090c7c
    role: context
  - path: data/traits/genomics/lamassu_hydrolase_protease_system.yaml
    sha256: 8159361949372e39bcff86474dd4a389b69a827b47fa7936f93b876f69535ead
    role: context
  - path: data/traits/genomics/lamassu_smek_system.yaml
    sha256: 4d8df1f059b146bb9ca465a7f77b4689d9a813dcd338523caf4055ac376bceaf
    role: context
  - path: data/traits/genomics/lamassu_system.yaml
    sha256: ceb6fc4ef2dc65655e801efc7395e61bf43a8600308c556249d2e5f3f3d5b6ed
    role: context
  - path: data/traits/genomics/lamassu_type_ii_system.yaml
    sha256: 108c96bbece6b2f36fb36edc0fdeb8f8b07634cad295a11a982630fc48dc6a68
    role: context
  - path: data/traits/genomics/long_lamassu_system.yaml
    sha256: 14632da7817cca36c528036276d0da2492f7476e5da1a7d8c669ecf1da30666f
    role: target
  - path: data/traits/genomics/short_lamassu_system.yaml
    sha256: 060426ed387f5913bd2a8b763dac52e2b666c90e19f22d86b119f3111754ebf8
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
  - path: history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml
    sha256: fcf979a06a2fe048992062788efb472d8be96a6516fb04838cab8259b70b6d28
    role: context
  - path: history/records/lamassu_hnh_system/2026-10-03T124014Z-codex-213b36.yaml
    sha256: d20a90814d25bf25f0d0fa026481f75fd5a2e213e96479457d7f3e05e90479a4
    role: context
  - path: history/records/lamassu_hnh_system/2026-10-03T152000Z-codex-ffab92.yaml
    sha256: bf2a5de4be1695b22f5def8c0033ba7455d4f1f10566264b6942e38762a66cfa
    role: context
  - path: history/records/long_lamassu_system/2026-10-03T143331Z-codex-302f25.yaml
    sha256: 44f0badbd826331275973d709e2ebd07427b19a57577e52db7d9800732623d37
    role: context
  - path: history/records/long_lamassu_system/2026-12-26T161728Z-codex-6ddc6a.yaml
    sha256: f85aba8e799a6428041a9eab6aa67ef6f396a6c14e3bcb82115a81385a77d957
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T123955Z-codex-03d7dc.yaml
    sha256: 61140a9b5649396c71cb8f885ffa5d8fff15f291d71b2dafbb06027366d3c7ca
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T131935Z-codex-e20e84.yaml
    sha256: 6a4bc465fa8e3cb2da9e3d4d4d10ebb58c2b61cbce82bb81239589fad5c16c42
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T134416Z-codex-8cc5a0.yaml
    sha256: 4f683a10eaff10b4aa836b217dea455a6fd577bb88a799eec28f23189ca034b7
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T135828Z-codex-e2b8c0.yaml
    sha256: 3084c7a1bcf25ffa405b0fec1210eed808b8a0d62d948ed9f6348c87f5182ad2
    role: context
  - path: history/records/short_lamassu_system/2026-10-03T160130Z-codex-fe8783.yaml
    sha256: 7cf4db7af57cfccb1c13e9abd42b584153acec14df8c5c7da3b2a565d21ee42f
    role: context
  - path: history/records/short_lamassu_system/2026-12-26T160833Z-codex-1c17a5.yaml
    sha256: 6cbfbf2491bb156cc5ea567308a8d3838481fbb90c5e0717f7ed649b916b90e4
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
    sha256: 5e8e58ee01a938f85140b23c503ee470832ab015e7349f9735aad3d41c2cd8e5
    role: context
  - path: pages/category/ecology.html
    sha256: dc02cb366a7f541055a1f08631b360aa29cd1ad9f96dcb3846d7b016356c9860
    role: context
  - path: pages/category/environment.html
    sha256: 371994eda7240f7970aa19964e093a258113818bb7d4ca9675cdf362fdf79191
    role: context
  - path: pages/category/genomics.html
    sha256: 807e0a57e4c0ef6c35f76e578a6d9664635d80bd292559b76e775bd0bb2c91f5
    role: context
  - path: pages/category/metabolism.html
    sha256: 541e35eb0afafb3b19625cfbd07bda20fcbd1629fcbe127718dffbc5999f18aa
    role: context
  - path: pages/category/morphology.html
    sha256: 9c3ccf736114ded76069fdf89ecae44de670a5863b00409ce134258a997fbaa1
    role: context
  - path: pages/category/observation.html
    sha256: 440d3d169c17265d179431d9379645cce6d8c17d25b6f459bf5020bf821aae3e
    role: context
  - path: pages/category/other.html
    sha256: 3957b2a8f2cc9a6f1efd9004cfd629787e8d38e1dc94028b11447197cdd4bbd4
    role: context
  - path: pages/category/physiology.html
    sha256: 6ff36acdf52da3328203aa34df1a7d1abcafdab87b9c61ed917fd53c2a1657ba
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b33a4638a5d7d5f76fb2b5e5a789e72e3e112e91b751adcecd70789f85531624
    role: context
  - path: pages/category/upper.html
    sha256: ac97bebee1e4d75da1ef0a094952e3f8da254cbf7c4152c0762c5885edcb13af
    role: context
  - path: pages/data/traits.json
    sha256: a92fc947d29fc782935eef0daf0c45d397e9ab8f71a2a7fe4351b5b90cb8961e
    role: context
  - path: pages/graph.html
    sha256: 7e2c96f548f9aba158c5a60782aab60b341f5afe423fc2b1a3f9f68ac515cb6c
    role: context
  - path: pages/index.html
    sha256: 80c45cdbcf9d7b4e8a17eb02426ef5d01fe60e4afb526340bbb1561d379cffdd
    role: context
  - path: pages/map.html
    sha256: 50df64146f0c36cc474f03bda803f83acfb255a11f6d63100951d0e34a32691e
    role: context
  - path: pages/sequence-map.html
    sha256: b6088e0aaea088507bb804d394861bfe1815f753df584c1b928523254beefad4
    role: context
  - path: pages/traits/genomics/long_lamassu_system.html
    sha256: 37cae9f7243c8b119ea953b969b082c869184b5103817aca1bf5fb4e08de72dd
    role: context
  - path: pages/umap.html
    sha256: 5d022833af94532c70bd0b6242b509f5532790c6e96ea86a06ee3ddc5922050d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: c7fab35cb35eb6e2a4bda50f250df93ef69f70f12526747c829294e516cd4f31
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 419b93c74bd0cce2d6ca198e5974c7e665443a23a83b5c48bfbc41386d7ad3e9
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
  - path: research/long_lamassu_system-classification-research-2026-12-26.md
    sha256: f042f404085068ef4c13e137e2103a8a6a946b0165e02340fd2f373f55782fa4
    role: context
  - path: research/long_lamassu_system-classification-sources-2026-12-26.json
    sha256: 91c5ede3cc7a258943e0e156008d20d1ebaa85c8912e1c0e2ca602a0b92bc557
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_lamassu_hnh_system_trait.py
    sha256: d577b8bb6c983129e0e4a1f170c3b8799aec008d3301fcc7d2b4b834693b47bc
    role: context
  - path: scripts/add_long_lamassu_system_trait.py
    sha256: 88426809d6fad337477fef05e309156d7fb2b7c345dbfac1f33a4f27adf84eae
    role: context
  - path: scripts/add_short_lamassu_system_trait.py
    sha256: 31882f3d720022f968a65b1c9b6222bf3ed3e6e9227d2a927ef2550859d95dfb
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
  - path: tests/test_add_lamassu_hnh_system_trait.py
    sha256: d9a790d868e11f107bf56f68fa25505ea2158e6f65853b713fbbe8ee6b38ef24
    role: context
  - path: tests/test_add_lamassu_smek_system_trait.py
    sha256: 71f6a4e2d545e273ce1072bb5996dcf8b145ba4cba8bb7b60259b46e7b87eb69
    role: context
  - path: tests/test_add_long_lamassu_system_trait.py
    sha256: 14dcf3aca990909900b6d2ad794f49f93235b688274af6e60bb5a895592f807a
    role: context
  - path: tests/test_add_short_lamassu_system_trait.py
    sha256: ccdd304617d2a4d73ae5384094fb287975e39df6b9fd5690cfb76f024159db56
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
  path: data/traits/genomics/long_lamassu_system.yaml
  target_id: traitmech:000571
  label: long Lamassu system
  ownership_note: Check how the long family and the short family relate to the Lamassu
    parent. Distinguish class membership from an observation about an individual system
    or organism.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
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
  - traitmech:000571
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000571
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
  - traitmech:000571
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
  - traitmech:000571
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 951 records with
    graphs.
  target_ids:
  - traitmech:000571
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 361 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes
    and the four relevant record writers.
  target_ids:
  - traitmech:000571
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_add_short_lamassu_system_trait.py tests/test_add_lamassu_hnh_system_trait.py
    tests/test_add_long_lamassu_system_trait.py tests/test_add_lamassu_smek_system_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000571
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000571
  command: just validate-strict data/traits/genomics/long_lamassu_system.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing example was preserved.
  target_ids:
  - traitmech:000571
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
  - traitmech:000571
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The dry run, validated file round trip and checks for connectivity, grounding,
    example structure, excerpts and discussion anchors passed. Both graph relationships
    follow existing parent links.
  target_ids:
  - traitmech:000571
  command: .venv/bin/python .temp/causal-20261210/long-family-m5-v1690/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Compared the recorded paper passages with the same fields at introduction.
    Checked both family definitions, their common parent and the earlier verification
    notes. No original paper was retrieved.
  target_ids:
  - traitmech:000571
  command: .venv/bin/python .temp/causal-20261210/long-family-m5-v1690/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page preserves the two relationships, their evidence and all
    three grounded classes. The earlier question is linked to the long family.
  target_ids:
  - traitmech:000571
  command: .venv/bin/python .temp/causal-20261210/long-family-m5-v1690/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000571
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 116 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000571
  command: .venv/bin/python .temp/causal-20261210/long-family-m5-v1690/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: long
  kind: record_content
  reference: data/traits/genomics/long_lamassu_system.yaml
  locator: Definition, first evidence item, parent and discussion
  accessed_at: '2026-12-26T16:22:46Z'
  support: supports
  summary: The long family is defined relative to the short family. The first excerpt
    ties the comparison to two clades. The discussion explicitly preserves the question
    of borderline cases.
  snapshot_sha256: 14632da7817cca36c528036276d0da2492f7476e5da1a7d8c669ecf1da30666f
- evidence_id: short
  kind: record_content
  reference: data/traits/genomics/short_lamassu_system.yaml
  locator: Definition, parent and first evidence item
  accessed_at: '2026-12-26T16:22:46Z'
  support: supports
  summary: The short record gives the reciprocal comparison with the same parent.
    Its repetition of the quotation cannot provide independent confirmation.
  snapshot_sha256: 060426ed387f5913bd2a8b763dac52e2b666c90e19f22d86b119f3111754ebf8
- evidence_id: names
  kind: record_content
  reference: data/traits/genomics/lamassu_hnh_system.yaml
  locator: First evidence item
  accessed_at: '2026-12-26T16:22:46Z'
  support: supports
  summary: The recorded passage uses both long Lamassu and short Lamassu when comparing
    groups. The family terminology is the relevant part of the excerpt. The source
    record is not the subject of either edge.
  snapshot_sha256: e39d6cc6e7b9ceafe9f9a453bcbe0a097f65fd9e2138a1fbb8d09d9ed3090c7c
- evidence_id: boundary
  kind: record_content
  reference: data/traits/genomics/lamassu_smek_system.yaml
  locator: First evidence item and discussion
  accessed_at: '2026-12-26T16:22:46Z'
  support: supports
  summary: The same wording about the two families is recorded here. This discussion
    flags a case that remains unresolved. The names in the paper do not automatically
    determine the position of every modeled class.
  snapshot_sha256: 4d8df1f059b146bb9ca465a7f77b4689d9a813dcd338523caf4055ac376bceaf
- evidence_id: original
  kind: record_content
  reference: history/records/long_lamassu_system/2026-10-03T143331Z-codex-302f25.yaml
  locator: First curation event
  accessed_at: '2026-12-26T16:22:46Z'
  support: supports
  summary: The original curation history treats the paper and its supplement as one
    study. The event explicitly leaves a numerical threshold and automatic placement
    of other records out of scope.
  snapshot_sha256: 44f0badbd826331275973d709e2ebd07427b19a57577e52db7d9800732623d37
- evidence_id: verification
  kind: record_content
  reference: history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml
  locator: Original checks on the named groups
  accessed_at: '2026-12-26T16:22:46Z'
  support: supports
  summary: The history documents exact matching against the article and related source
    material. The excerpt naming both families is unchanged from that commit.
  snapshot_sha256: fcf979a06a2fe048992062788efb472d8be96a6516fb04838cab8259b70b6d28
- evidence_id: availability
  kind: search
  reference: DOI:10.1073/pnas.2519643122
  locator: Local literature catalog and archived source files
  accessed_at: '2026-12-26T16:16:33Z'
  support: unknown
  summary: No original article was identified in searchable local material. Both passages
    refer to one paper and were checked against the older curated records.
  snapshot_sha256: c38163dd6349450fd8d8aea616e57fc8fba72c957d082c2979141273c326da6b
  search_scope: Revalidated the unchanged catalog and the hashes of 4,966 files and
    1,464 additional objects from the family search by name and publication identifier.
    The search includes ignored paths. Checked text from one additional large PDF
    and raw files that had failed PDF extraction. Unavailable objects, unsupported
    formats, images and short text layers limit this search. No external retrieval.
assessments:
- assessment_id: relative
  area: identity
  topic: What does long mean in this record?
  outcome: supported
  summary: The two records compare the same regions of LmuB in the two families. A
    difference in typical length does not yield a numerical membership rule.
  target_ids:
  - traitmech:000571
  evidence_ids:
  - long
  - short
  - original
- assessment_id: parent
  area: graph
  topic: What justifies the direction of the arrows?
  outcome: supported
  summary: Both definitions identify a kind of Lamassu system and both records name
    the same parent. The arrows point from each narrower class to that parent. Neither
    family is placed below the other.
  target_ids:
  - traitmech:000571
  evidence_ids:
  - long
  - short
  - names
- assessment_id: wording
  area: evidence
  topic: Which passages support the comparison?
  outcome: supported
  summary: One passage describes the two clades and their main distinguishing feature.
    The second names the long and short groups explicitly. Both match their source
    records at introduction. Both are attributed to a single paper.
  target_ids:
  - traitmech:000571
  evidence_ids:
  - long
  - names
  - original
  - verification
- assessment_id: limits
  area: scope
  topic: Can an individual subtype be reassigned from this comparison?
  outcome: supported
  summary: The SMEK discussion shows why each record needs a separate scope check.
    The classification supplies no new parent links for any subtype.
  target_ids:
  - traitmech:000571
  evidence_ids:
  - names
  - boundary
  - long
- assessment_id: possession
  area: scope
  topic: Does the comparison assign organisms to mutually exclusive groups?
  outcome: supported
  summary: The system families are the subjects of the comparison. Classification
    of a system does not show that an organism can carry only one family. The existing
    organism example is unchanged.
  target_ids:
  - traitmech:000571
  evidence_ids:
  - long
  - short
  - original
- assessment_id: function
  area: scope
  topic: Is a mechanism shared across the long family established?
  outcome: unknown
  summary: The two cited passages address family classification. The open question
    about family-wide function and borderline cases remains linked to the long-family
    node. The primary text could not be checked independently.
  target_ids:
  - traitmech:000571
  evidence_ids:
  - long
  - availability
findings: []
actions: []
links:
- research/long_lamassu_system-classification-sources-2026-12-26.json
- research/long_lamassu_system-classification-research-2026-12-26.md
- history/records/long_lamassu_system/2026-12-26T161728Z-codex-6ddc6a.yaml
- history/records/long_lamassu_system/2026-10-03T143331Z-codex-302f25.yaml
- history/records/lamassu_hnh_system/2026-10-03T103557Z-codex-d9a448.yaml
- history/records/short_lamassu_system/2026-10-03T134416Z-codex-8cc5a0.yaml
limitations:
- The two edge excerpts come from prior curation of one paper. This review checked
  the recorded text and its Git history. The article and its figures were unavailable
  for a fresh comparison in the searched local sources.
- The class definitions determine the direction of each relationship. A detector label
  or a length estimate alone cannot assign a borderline case.
- The existing example, historical source attribution and taxonomic identifiers were
  retained without a new primary or database check. The graph makes no functional
  prediction.
tags:
- microbiology
- classification
- genomics
```
