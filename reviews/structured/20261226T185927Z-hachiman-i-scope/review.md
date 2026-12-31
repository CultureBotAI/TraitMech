# How does Hachiman type I relate to its subtypes and strain example?

- Review: 20261226T185927Z-hachiman-i-scope
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T18:49:38Z
- Finished UTC: 2026-12-26T18:59:27Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The name and definition cite different papers for distinct reasons. Type I includes I-A and I-B. The example concerns MG1655 and illustrates I-B. The family record describes different strains of the same species.

## Scope And Provenance

Review the scope of the type I name, both parent links and the strain attribution.

Selection: The type I record lacked a graph and the citation roles were implicit in separate fields.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7925a8123361abb8aebae3d20223675c33adbcab.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000575 | data/traits/genomics/hachiman_type_i_system.yaml | maintained | Hachiman type I system |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000575 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000575 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000575 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000575 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000575 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000575 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000575 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000575 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000575 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000575 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000575 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000575 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000575 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000575 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000575 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000575 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000575 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000575 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000575 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000575 | The dashboard reflects the new curation timestamp and 963 records with graphs. |
| focused tests | passed | True | traitmech:000575 | All 377 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and both Hachiman subtype writers. |
| history recheck | passed | True | traitmech:000575 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000575 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000575 | The structural canonical example audit passed with live resolution disabled. The archived taxonomy response separately confirms the example label. |
| discussion and provenance tests | passed | True | traitmech:000575 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000575 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. Three distinct excerpts support the two parent links. |
| source check | passed | True | traitmech:000575 | Matched three excerpts against the original record revisions. Checked the roles of both references against the proposal and the strain name and lineage against the archived taxonomy response. |
| product comparison | passed | True | traitmech:000575 | The rendered page preserves both parent links, their evidence and all three grounded classes. The open discussion links to type I. |
| qc | passed | True | traitmech:000575 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000575 | The 118 recorded inputs matched their Git blobs. |
| Expanded suite including the corpus priority tests | failed | False | traitmech:000575 | 416 passed and two assertions failed in tests/test_trait_priority.py at lines 96 and 148. The first assumes zero recommendations to combine records. The second expects the dashboard to say Nothing lumps. Both assertions fail on the preceding revision too. |
| priority baseline | passed | True | traitmech:000575 | Compared all 1,130 records at 1ddb9ff23d2058e5b364846242e8c9d92f8238a8 with the edited corpus. Both failed assertions reproduced at the same lines. The same 20 pH and salinity rows triggered recommendations in both versions. Only the Hachiman type I priority row changed. |

## Scientific And Domain Assessments

### Why do the synonym and definition cite different papers?

identity: supported. Targets: traitmech:000575.

Payne names the original group type I. Cui credits Payne and states the membership criterion used by the record. The proposal links both references to this one class.

### Where does type I fit?

graph: supported. Targets: traitmech:000575.

The two links follow the maintained hierarchy from type I through Hachiman to phage defense system. Type II is a sibling. The numbering gives the order of description and says nothing about descent.

### Can either subtype name replace type I?

scope: supported. Targets: traitmech:000575.

I-A and I-B are narrower than the type I class. The example concerns I-B, and the name of that subtype would exclude other members of the class.

### How do the strain and species identifiers relate?

evidence: supported. Targets: traitmech:000575.

The taxonomy entry places MG1655 under K-12 and includes the species on the parent record in its lineage. Two manifests record the same response. The family example concerns other strains.

### What was checked directly?

evidence: supported. Targets: traitmech:000575.

The three quotations match the Git revisions in which the records first used them. The original taxonomy response was checked directly. Access to the publications was limited to the preserved excerpts and earlier reviews.

### Can the observations be generalized to the source strain or to every subtype?

scope: unknown. Targets: traitmech:000575.

The taxonomy check supports the strain label. The graph captures possession. The broader scope of the functional findings and activity in the original strain remain unresolved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| target | data/traits/genomics/hachiman_type_i_system.yaml; Definition source, synonym, evidence and strain example | supports | The exact synonym cites Payne. The definition and example cite Cui. The example specifies the I-B subtype in MG1655. |
| family | data/traits/genomics/hachiman_system.yaml; Fifth evidence item, parent and example | supports | The family belongs to the broader class of phage defense systems. Its example cites ECOR04, ECOR28 and ECOR31 under the species identifier. |
| parent | data/traits/genomics/phage_defense_system.yaml; Label and identifier | supports | The broader class resolves to the parent recorded on Hachiman. |
| sibling | data/traits/genomics/hachiman_type_ii_system.yaml; Direct parent and earlier classification graph | supports | Type II has the same family parent and quotes the same naming decision. This is the same observation. |
| proposal | proposals/metpo_traitmech_v452/proposal.md; Novelty, hierarchy and example | supports | The proposal distinguishes type I from I-A and I-B. It identifies MG1655 as the source of the I-B example. |
| row | proposals/metpo_traitmech_v452/metpo_proposal_classes_robot.tsv; Row for traitmech:000575 | supports | The proposal table cites both publications, lists the short synonym and uses the corrected family parent. |
| initial | history/records/hachiman_type_i_system/2026-10-03T184108Z-codex-af1a1e.yaml; Original record history | supports | The source attribution and taxon are present in the creation record. The source organism and the context for the reported measurements differ. |
| correction | history/records/hachiman_system/2026-10-03T181206Z-codex-6a024b.yaml; Family scope correction | supports | The earlier correction limits the functional account to the forms studied. |
| link | history/records/hachiman_system/2026-10-03T184110Z-codex-22ffa1.yaml; Type I link added to Hachiman | supports | The family discussion records the acceptance of type I and keeps the question about subtype mechanisms open. |
| capture | research/swimming-causal-sources-2026-12-10.json; Taxonomy entry for 511145 | supports | The earlier source inventory records the original public API response, time and digest. |
| reuse | research/chemoheterotrophic-causal-sources-2026-12-17.json; Taxonomy entry for 511145 | supports | The second inventory records the same digest and retrieval time. It documents reuse of one response. |
| taxon | https://rest.uniprot.org/taxonomy/511145.json; scientificName, taxonId, parent and lineage | supports | The preserved response names MG1655, identifies its K-12 parent and places it within the species used for the family example. This check establishes identity and lineage only. |
| availability | Local article search by family name and source identifiers; Archived sources and local literature catalog | unknown | No article text matched the search terms in the inspected local text. The quotations match the first record revisions. The archived taxonomy entry was available in the worktree. |

## Limits And Additional Notes

- All three excerpts match earlier records. Neither article was available in the searched local text for a fresh comparison.
- The taxonomy response verifies the strain name and lineage only. It does not verify the original locus assignment or activity in the organism.
- The strain example concerns I-B. Which observations extend to other subtypes or strains remains open.
- Two existing corpus priority tests fail on both revisions. They concern pH and salinity recommendations. The review leaves those classes, their scoring and the tests unchanged.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T185927Z-hachiman-i-scope
kind: record
repository: CultureBotAI/TraitMech
title: How does Hachiman type I relate to its subtypes and strain example?
started_at: '2026-12-26T18:49:38Z'
finished_at: '2026-12-26T18:59:27Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original records and proposal, verified
    the archived strain label and compared the rendered hierarchy with the maintained
    parent links.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The name and definition cite different papers for distinct reasons. Type
  I includes I-A and I-B. The example concerns MG1655 and illustrates I-B. The family
  record describes different strains of the same species.
scope:
  description: Review the scope of the type I name, both parent links and the strain
    attribution.
  selection: The type I record lacked a graph and the citation roles were implicit
    in separate fields.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000575
  exclusions:
  - target: New reading of the publications and live taxonomic resolution
    reason: The review used committed quotations, the proposal and archived taxonomy.
  - target: Functional generalization and changes to other records
    reason: The local evidence does not establish findings across all subtypes and
      strains.
source:
  git_revision: 7925a8123361abb8aebae3d20223675c33adbcab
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
    sha256: a4dad101f9b2e05ac01c573fb291dae8e6dd4a90f8c780b08a958bb6256186e4
    role: context
  - path: app/dashboard/priority.html
    sha256: ab4266a511cfe3607f644f3d022106c223a9b763b7241fdd5aa41d82b353e4e7
    role: context
  - path: app/dashboard/priority.json
    sha256: 53f4570c192f9262908daee7ab020c6ad6b6b7091e4e10bd080e799418cc7d9d
    role: context
  - path: app/discussions/data.js
    sha256: d3c40fededba59d04559c6a816de3a046836f1af2334ed862d52aa9986907d79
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
  - path: conf/trait_priority.yaml
    sha256: ec041710b63331902ac2730fe2b0d8d2b2d28626933b56fe8441407b26b218d0
    role: context
  - path: dashboard/coverage.png
    sha256: c957ad0f0bc3331f0ca46a4d4abe50e843857842ff9c4b7920114492528bc678
    role: context
  - path: dashboard/index.html
    sha256: 2ba9b3bfb8d25322a7551da5cf4f528ab512ad9c1f8b671b7699a7f177d72be9
    role: context
  - path: data/traits/genomics/hachiman_system.yaml
    sha256: e2a8d9a722e0c52bf560662fb6c2277557ad1910c4ce4d18d32a63bee9185ba4
    role: context
  - path: data/traits/genomics/hachiman_type_i_system.yaml
    sha256: 2b626c601f821d92d7688fab5af5c8b6f14265f5bd437aafd84a02f4b2df17dc
    role: target
  - path: data/traits/genomics/hachiman_type_ii_system.yaml
    sha256: 1d4eddbabaf2cd0db9bf626aa5b43e791a324ae2685bfdc044c4634c958d8b9f
    role: context
  - path: data/traits/genomics/phage_defense_system.yaml
    sha256: 37e9acdb5482cc2ed8a9bda28cbc3d6f072008016dbc09f9cdecbd062f1856a6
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
  - path: history/records/hachiman_system/2026-09-15T145054Z-codex-da4285.yaml
    sha256: 05060a704f73ac5bdcd36de4d99c5527326597417f715f4db579ffea7acecb40
    role: context
  - path: history/records/hachiman_system/2026-10-03T181206Z-codex-6a024b.yaml
    sha256: b8e73198218e35f55fcdb55edbb7887614d39840728295fbbb1966c37d0440da
    role: context
  - path: history/records/hachiman_system/2026-10-03T184110Z-codex-22ffa1.yaml
    sha256: 4828ee5ce36ae5c38ae3e275be8fb631a81fcf98cdde43fca523a8d4a0012c77
    role: context
  - path: history/records/hachiman_type_i_system/2026-10-03T184108Z-codex-af1a1e.yaml
    sha256: 6383ca770331f53f314a5d8101ddef3a400cd4af73cd2dd541bb26d919deb7c6
    role: context
  - path: history/records/hachiman_type_i_system/2026-12-26T185125Z-codex-99e75d.yaml
    sha256: a893c7bc55d57cb0d6ceb69416cca56191c673392d1b502ef20790607a43ca45
    role: context
  - path: history/records/hachiman_type_ii_system/2026-10-03T181202Z-codex-c9268f.yaml
    sha256: e37141958873acea1aa8adcf255f72be1816739e01993163281dd5725f39eb45
    role: context
  - path: history/records/hachiman_type_ii_system/2026-10-03T184113Z-codex-60049e.yaml
    sha256: a4c9f6b540713ce48104047513d8863003a23320089c186ea4f418f964b22b4c
    role: context
  - path: history/records/hachiman_type_ii_system/2026-12-26T173624Z-codex-613d64.yaml
    sha256: 5444ddb972cf771d2c7eb142857c876b034518bdd9873f30d8a1a4f5c13c1e21
    role: context
  - path: history/records/phage_defense_system/2026-09-15T074927Z-codex-477d57.yaml
    sha256: 01f2f4f9b9c1dde2132d5688e80667a2fb0f42e17211cb93e5535a44dcde5bba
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
    sha256: 8db2b0b9533f1ffa194518fe3986d5fec2d4a587666d6592a3842753316deca2
    role: context
  - path: pages/category/ecology.html
    sha256: db01e9d18a58b8f2a42376211830b566e2f0c41f17bbeaff6e95a415bbb33515
    role: context
  - path: pages/category/environment.html
    sha256: 4357ed97bb3d23bf47ddf64e9087455df33d64ff9b168c6765893a50210857da
    role: context
  - path: pages/category/genomics.html
    sha256: 33e316a141976ce5c2f5321a42aea9b2915d91b5b26d26c57a7e67be6750c924
    role: context
  - path: pages/category/metabolism.html
    sha256: 4a91bc6d0d11404f360d9679dfcbccb9a9a5901a92155d106efbd9b9844f35d7
    role: context
  - path: pages/category/morphology.html
    sha256: 910dadefb3e54f9264e096c41d78d48b454a335c0d4443eb36360800f07fe291
    role: context
  - path: pages/category/observation.html
    sha256: fd01e8587cba1fdc22c373f3502ca225562d437f57ca967cd7f86230a8673421
    role: context
  - path: pages/category/other.html
    sha256: 308c49e39b928e28f964dfac56acb34824e6143e36fbc894906a998b248088d6
    role: context
  - path: pages/category/physiology.html
    sha256: a66fe3cd5ce3bc3626f090800794928ba83f8df19433243bbabfd8594f624dfe
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 625eca99ee57f282c5249b63d960a96d5b1a7da48288616efbf1a9a8205c00bb
    role: context
  - path: pages/category/upper.html
    sha256: 9d271774c968ee0e7c45fad4cce81110c752cbf38dc5e8dc0774d8c44b77a260
    role: context
  - path: pages/data/traits.json
    sha256: 945dde3620478ef6ff0fa2273e3d771c3cbbf4736ca0af662ccc4db79f4b1951
    role: context
  - path: pages/graph.html
    sha256: c149014184a918e4503ddc283cada98c5d715438a2b30965ac7c648d17a66e32
    role: context
  - path: pages/index.html
    sha256: 4815a2f922fc444c598dfa424086f1dcea67bf2d567222ff50a2e417c8ce51b9
    role: context
  - path: pages/map.html
    sha256: 5d30650a0029173161ff67b2bc3af0095482eb714072d1b161990c3c14616050
    role: context
  - path: pages/sequence-map.html
    sha256: d94ceef26573998de2f9313f6c34b66f1c62c8fd3df22979582bae40cd37eff2
    role: context
  - path: pages/traits/genomics/hachiman_type_i_system.html
    sha256: 29cb586ab1c7308e766f83c2b1889d99cca15958145e2e7158a43255c49107ba
    role: context
  - path: pages/umap.html
    sha256: b35eea197a8a0aabccb12b35c66598f825e4a645a84abecd99749f8e87368d5e
    role: context
  - path: proposals/metpo_traitmech_v452/metpo_proposal_classes_robot.tsv
    sha256: 39e2e37470e4f1f7968b401a5904779073e7547f343df09e87b50afc92b23a2c
    role: context
  - path: proposals/metpo_traitmech_v452/proposal.md
    sha256: 32d3d28724553579c26b059151715d96a8397ab80b83f0f5b83d9ce25d4b55f2
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 03e11e35a37433f317a245daf577195322e4039fff766c5ca39c222d68088028
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 1a6de13f57a214c362ace0b4343fd634aaf369cad5e1480a24ced3c96c0d156a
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
  - path: research/chemoheterotrophic-causal-sources-2026-12-17.json
    sha256: cb46cfc8fede45270c027ce876f061ea54c59bd36f201b4cbbf96c401ca339b5
    role: context
  - path: research/hachiman_type_i_system-classification-research-2026-12-26.md
    sha256: dfcf31a40103a7ec492f47a6417dd56bc67d2607b3bbbe3198c72965de6f6a92
    role: context
  - path: research/hachiman_type_i_system-classification-sources-2026-12-26.json
    sha256: 944d1bd8dfbbb31c6cc6faa06c6f7a8d614c98358ddc714ee770f77560e3302f
    role: context
  - path: research/hachiman_type_ii_system-classification-research-2026-12-26.md
    sha256: d3fb93ad7abaa481963f069093647a73e2a71d8218d563c2da12d642f5f1e792
    role: context
  - path: research/hachiman_type_ii_system-classification-sources-2026-12-26.json
    sha256: 8c2db6762e4fa8ec63ac618952d7443a6ab1704575201d08e248552c7780c1be
    role: context
  - path: research/swimming-causal-sources-2026-12-10.json
    sha256: 4a4cbbe825d919d2bb9b587283a11e4127d28e910c0dff1d11305f30f7532e67
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_hachiman_system_trait.py
    sha256: 8ef1ebdc4c8ac839059e60d73965f6850be37930775d29ae71180b4652d5079c
    role: context
  - path: scripts/add_hachiman_type_i_system_trait.py
    sha256: 0e72400d96ba72ae7c7bf087b8be9d9582cf04ceb9d2e659f7c235c565cb9fee
    role: context
  - path: scripts/add_hachiman_type_ii_system_trait.py
    sha256: 59cb9185f45a1941fbf56340788da802cde49a554634c309b320a3cd2bdfa31d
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
  - path: tests/test_add_hachiman_type_i_system_trait.py
    sha256: 177f0a8573c8cd9d96a6990cbd7286e0152c983b55692915317746aff729cf2d
    role: context
  - path: tests/test_add_hachiman_type_ii_system_trait.py
    sha256: 1fa0434f81da213fffa6654bee8ea5e28687c4b0f7e2151338611be94f7cde2b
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
  path: data/traits/genomics/hachiman_type_i_system.yaml
  target_id: traitmech:000575
  label: Hachiman type I system
  ownership_note: Check how Hachiman type I relates to its named subtypes and family.
    Verify the strain label separately from the assignment of the example.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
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
  - traitmech:000575
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000575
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
  - traitmech:000575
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
  - traitmech:000575
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 963 records with
    graphs.
  target_ids:
  - traitmech:000575
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 377 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and both Hachiman subtype writers.
  target_ids:
  - traitmech:000575
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_add_hachiman_type_i_system_trait.py
    tests/test_add_hachiman_type_ii_system_trait.py tests/test_audit_proposals.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000575
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000575
  command: just validate-strict data/traits/genomics/hachiman_type_i_system.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The archived taxonomy response separately confirms the example label.
  target_ids:
  - traitmech:000575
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
  - traitmech:000575
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. Three distinct
    excerpts support the two parent links.
  target_ids:
  - traitmech:000575
  command: .venv/bin/python .temp/causal-20261210/hachiman-i-scope-m5-v1705/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Matched three excerpts against the original record revisions. Checked the
    roles of both references against the proposal and the strain name and lineage
    against the archived taxonomy response.
  target_ids:
  - traitmech:000575
  command: .venv/bin/python .temp/causal-20261210/hachiman-i-scope-m5-v1705/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page preserves both parent links, their evidence and all three
    grounded classes. The open discussion links to type I.
  target_ids:
  - traitmech:000575
  command: .venv/bin/python .temp/causal-20261210/hachiman-i-scope-m5-v1705/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000575
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 118 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000575
  command: .venv/bin/python .temp/causal-20261210/hachiman-i-scope-m5-v1705/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: expanded-priority-suite
  name: Expanded suite including the corpus priority tests
  status: failed
  required: false
  summary: 416 passed and two assertions failed in tests/test_trait_priority.py at
    lines 96 and 148. The first assumes zero recommendations to combine records. The
    second expects the dashboard to say Nothing lumps. Both assertions fail on the
    preceding revision too.
  target_ids:
  - traitmech:000575
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_add_hachiman_type_i_system_trait.py
    tests/test_add_hachiman_type_ii_system_trait.py tests/test_audit_proposals.py
    tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Compared all 1,130 records at 1ddb9ff23d2058e5b364846242e8c9d92f8238a8
    with the edited corpus. Both failed assertions reproduced at the same lines. The
    same 20 pH and salinity rows triggered recommendations in both versions. Only
    the Hachiman type I priority row changed.
  target_ids:
  - traitmech:000575
  command: .venv/bin/python .temp/causal-20261210/hachiman-i-scope-m5-v1705/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: target
  kind: record_content
  reference: data/traits/genomics/hachiman_type_i_system.yaml
  locator: Definition source, synonym, evidence and strain example
  accessed_at: '2026-12-26T18:59:27Z'
  support: supports
  summary: The exact synonym cites Payne. The definition and example cite Cui. The
    example specifies the I-B subtype in MG1655.
  snapshot_sha256: 2b626c601f821d92d7688fab5af5c8b6f14265f5bd437aafd84a02f4b2df17dc
- evidence_id: family
  kind: record_content
  reference: data/traits/genomics/hachiman_system.yaml
  locator: Fifth evidence item, parent and example
  accessed_at: '2026-12-26T18:59:27Z'
  support: supports
  summary: The family belongs to the broader class of phage defense systems. Its example
    cites ECOR04, ECOR28 and ECOR31 under the species identifier.
  snapshot_sha256: e2a8d9a722e0c52bf560662fb6c2277557ad1910c4ce4d18d32a63bee9185ba4
- evidence_id: parent
  kind: record_content
  reference: data/traits/genomics/phage_defense_system.yaml
  locator: Label and identifier
  accessed_at: '2026-12-26T18:59:27Z'
  support: supports
  summary: The broader class resolves to the parent recorded on Hachiman.
  snapshot_sha256: 37e9acdb5482cc2ed8a9bda28cbc3d6f072008016dbc09f9cdecbd062f1856a6
- evidence_id: sibling
  kind: record_content
  reference: data/traits/genomics/hachiman_type_ii_system.yaml
  locator: Direct parent and earlier classification graph
  accessed_at: '2026-12-26T18:59:27Z'
  support: supports
  summary: Type II has the same family parent and quotes the same naming decision.
    This is the same observation.
  snapshot_sha256: 1d4eddbabaf2cd0db9bf626aa5b43e791a324ae2685bfdc044c4634c958d8b9f
- evidence_id: proposal
  kind: record_content
  reference: proposals/metpo_traitmech_v452/proposal.md
  locator: Novelty, hierarchy and example
  accessed_at: '2026-12-26T18:59:27Z'
  support: supports
  summary: The proposal distinguishes type I from I-A and I-B. It identifies MG1655
    as the source of the I-B example.
  snapshot_sha256: 32d3d28724553579c26b059151715d96a8397ab80b83f0f5b83d9ce25d4b55f2
- evidence_id: row
  kind: record_content
  reference: proposals/metpo_traitmech_v452/metpo_proposal_classes_robot.tsv
  locator: Row for traitmech:000575
  accessed_at: '2026-12-26T18:59:27Z'
  support: supports
  summary: The proposal table cites both publications, lists the short synonym and
    uses the corrected family parent.
  snapshot_sha256: 39e2e37470e4f1f7968b401a5904779073e7547f343df09e87b50afc92b23a2c
- evidence_id: initial
  kind: record_content
  reference: history/records/hachiman_type_i_system/2026-10-03T184108Z-codex-af1a1e.yaml
  locator: Original record history
  accessed_at: '2026-12-26T18:59:27Z'
  support: supports
  summary: The source attribution and taxon are present in the creation record. The
    source organism and the context for the reported measurements differ.
  snapshot_sha256: 6383ca770331f53f314a5d8101ddef3a400cd4af73cd2dd541bb26d919deb7c6
- evidence_id: correction
  kind: record_content
  reference: history/records/hachiman_system/2026-10-03T181206Z-codex-6a024b.yaml
  locator: Family scope correction
  accessed_at: '2026-12-26T18:59:27Z'
  support: supports
  summary: The earlier correction limits the functional account to the forms studied.
  snapshot_sha256: b8e73198218e35f55fcdb55edbb7887614d39840728295fbbb1966c37d0440da
- evidence_id: link
  kind: record_content
  reference: history/records/hachiman_system/2026-10-03T184110Z-codex-22ffa1.yaml
  locator: Type I link added to Hachiman
  accessed_at: '2026-12-26T18:59:27Z'
  support: supports
  summary: The family discussion records the acceptance of type I and keeps the question
    about subtype mechanisms open.
  snapshot_sha256: 4828ee5ce36ae5c38ae3e275be8fb631a81fcf98cdde43fca523a8d4a0012c77
- evidence_id: capture
  kind: record_content
  reference: research/swimming-causal-sources-2026-12-10.json
  locator: Taxonomy entry for 511145
  accessed_at: '2026-12-26T18:59:27Z'
  support: supports
  summary: The earlier source inventory records the original public API response,
    time and digest.
  snapshot_sha256: 4a4cbbe825d919d2bb9b587283a11e4127d28e910c0dff1d11305f30f7532e67
- evidence_id: reuse
  kind: record_content
  reference: research/chemoheterotrophic-causal-sources-2026-12-17.json
  locator: Taxonomy entry for 511145
  accessed_at: '2026-12-26T18:59:27Z'
  support: supports
  summary: The second inventory records the same digest and retrieval time. It documents
    reuse of one response.
  snapshot_sha256: cb46cfc8fede45270c027ce876f061ea54c59bd36f201b4cbbf96c401ca339b5
- evidence_id: taxon
  kind: database
  reference: https://rest.uniprot.org/taxonomy/511145.json
  locator: scientificName, taxonId, parent and lineage
  accessed_at: '2026-12-26T18:59:27Z'
  support: supports
  summary: The preserved response names MG1655, identifies its K-12 parent and places
    it within the species used for the family example. This check establishes identity
    and lineage only.
  snapshot_sha256: 8c7240ff98ba3f1a09ede2ff2d6f6f3e61d4b7de276f8126112586f92685c931
- evidence_id: availability
  kind: search
  reference: Local article search by family name and source identifiers
  locator: Archived sources and local literature catalog
  accessed_at: '2026-12-26T18:50:34Z'
  support: unknown
  summary: No article text matched the search terms in the inspected local text. The
    quotations match the first record revisions. The archived taxonomy entry was available
    in the worktree.
  snapshot_sha256: 07f08d15228be698900bc8a9588fe6dd1cdc4e5303df6267506715ae5fae92be
  search_scope: Searched 4,966 archived files including ignored paths and 1,486 additional
    local library objects, including 22 spreadsheets. Checked catalog metadata, one
    large PDF and raw files from 68 unsuccessful PDF extractions. Uncached objects,
    two binary files, unsupported formats and incomplete text layers limit coverage.
    No OCR or remote retrieval.
assessments:
- assessment_id: identity
  area: identity
  topic: Why do the synonym and definition cite different papers?
  outcome: supported
  summary: Payne names the original group type I. Cui credits Payne and states the
    membership criterion used by the record. The proposal links both references to
    this one class.
  target_ids:
  - traitmech:000575
  evidence_ids:
  - target
  - row
  - proposal
  - initial
- assessment_id: hierarchy
  area: graph
  topic: Where does type I fit?
  outcome: supported
  summary: The two links follow the maintained hierarchy from type I through Hachiman
    to phage defense system. Type II is a sibling. The numbering gives the order of
    description and says nothing about descent.
  target_ids:
  - traitmech:000575
  evidence_ids:
  - target
  - family
  - sibling
  - parent
  - link
- assessment_id: subtypes
  area: scope
  topic: Can either subtype name replace type I?
  outcome: supported
  summary: I-A and I-B are narrower than the type I class. The example concerns I-B,
    and the name of that subtype would exclude other members of the class.
  target_ids:
  - traitmech:000575
  evidence_ids:
  - target
  - proposal
  - initial
- assessment_id: labels
  area: evidence
  topic: How do the strain and species identifiers relate?
  outcome: supported
  summary: The taxonomy entry places MG1655 under K-12 and includes the species on
    the parent record in its lineage. Two manifests record the same response. The
    family example concerns other strains.
  target_ids:
  - traitmech:000575
  evidence_ids:
  - target
  - family
  - taxon
  - capture
  - reuse
- assessment_id: attribution
  area: evidence
  topic: What was checked directly?
  outcome: supported
  summary: The three quotations match the Git revisions in which the records first
    used them. The original taxonomy response was checked directly. Access to the
    publications was limited to the preserved excerpts and earlier reviews.
  target_ids:
  - traitmech:000575
  evidence_ids:
  - target
  - family
  - initial
  - availability
  - taxon
- assessment_id: function
  area: scope
  topic: Can the observations be generalized to the source strain or to every subtype?
  outcome: unknown
  summary: The taxonomy check supports the strain label. The graph captures possession.
    The broader scope of the functional findings and activity in the original strain
    remain unresolved.
  target_ids:
  - traitmech:000575
  evidence_ids:
  - target
  - family
  - proposal
  - correction
  - taxon
findings: []
actions: []
links:
- research/hachiman_type_i_system-classification-sources-2026-12-26.json
- research/hachiman_type_i_system-classification-research-2026-12-26.md
- history/records/hachiman_type_i_system/2026-12-26T185125Z-codex-99e75d.yaml
- proposals/metpo_traitmech_v452/proposal.md
- proposals/metpo_traitmech_v452/metpo_proposal_classes_robot.tsv
- history/records/hachiman_type_i_system/2026-10-03T184108Z-codex-af1a1e.yaml
- history/records/hachiman_system/2026-10-03T181206Z-codex-6a024b.yaml
- history/records/hachiman_system/2026-10-03T184110Z-codex-22ffa1.yaml
- research/swimming-causal-sources-2026-12-10.json
- research/chemoheterotrophic-causal-sources-2026-12-17.json
limitations:
- All three excerpts match earlier records. Neither article was available in the searched
  local text for a fresh comparison.
- The taxonomy response verifies the strain name and lineage only. It does not verify
  the original locus assignment or activity in the organism.
- The strain example concerns I-B. Which observations extend to other subtypes or
  strains remains open.
- Two existing corpus priority tests fail on both revisions. They concern pH and salinity
  recommendations. The review leaves those classes, their scoring and the tests unchanged.
tags:
- microbiology
- classification
- genomics
```
