# Which response changed in the slime mould habituation studies?

- Review: 20261226T183731Z-slime-mould-habituation
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T18:29:56Z
- Finished UTC: 2026-12-26T18:37:31Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The alternate repellent and recovery comparisons support a second organism example. The salt study documents different results for onset and expansion. The proposed mediator remains unconfirmed.

## Scope And Provenance

Review behavioral specificity, recovery and the limits of the salt comparison for one habituation record.

Selection: The record cited the bridge study and retained only a ciliate example. The archive also contains the species synonym and the separate salt study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ef31a7bcc87ca94bac505ae3a6fc87f6ce46259a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000714 | data/traits/physiology/behavioral_habituation.yaml | maintained | behavioral habituation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000714 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000714 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000714 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000714 | The incremental audit reused the checked inventory. The discussion introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000714 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000714 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000714 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000714 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000714 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000714 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000714 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000714 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000714 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000714 | The dashboard reflects the new curation timestamp and 961 records with graphs. |
| focused tests | passed | True | traitmech:000714 | All 364 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations, page rendering and the habituation writer. |
| history recheck | passed | True | traitmech:000714 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000714 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000714 | The structural canonical example audit passed with live resolution disabled. The archived species entry was checked separately. |
| discussion and provenance tests | passed | True | traitmech:000714 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000714 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. All four excerpts match their source pages after whitespace normalization. |
| source check | passed | True | traitmech:000714 | Verified the retained taxonomy, article identities, study groups, original figures and reported statistical comparisons. No fresh retrieval. |
| product comparison | passed | True | traitmech:000714 | The page and discussion show the new evidence in the appropriate sections. The priority data reflect two examples. The graph gap remains open. |
| qc | passed | True | traitmech:000714 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000714 | The 111 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### How do the two organism names relate?

identity: supported. Targets: traitmech:000714.

The species record explicitly pairs the names. The taxon example remains limited to the material examined. The record does not equate the cultures from different studies.

### Does general loss of movement account for the weaker response?

evidence: supported. Targets: traitmech:000714.

The strong response to the other repellent argues against that interpretation. The timing and shape measurements also distinguish entry from movement across the bridge.

### How far does recovery extend?

scope: supported. Targets: traitmech:000714.

The authors describe recovery of the response to quinine. The response to caffeine remained altered on day 9. The control and quinine photographs alone cannot establish caffeine recovery.

### Which part of exploration differed in the other study?

evidence: supported. Targets: traitmech:000714.

The significant comparison concerns expansion. Failure to detect a difference in onset does not establish equal onset. The figure caption resolves which plot pertains to this comparison.

### Does the salt result identify the mediator for the bridge response?

graph: unknown. Targets: traitmech:000714.

An effect on later expansion with a different stimulus cannot establish the causal chain for the reported habituation to quinine or caffeine. The responsible mediator remains uncertain.

### What can be carried over from the ciliate study?

scope: supported. Targets: traitmech:000714.

The behavioral concept is shared. The two organisms and their measured responses differ. The earlier open question remains specific to Stentor.

## Findings

### mediation: The link between prior exposure and a specific behavioral change remains unresolved

major / open / confirmed; issue key: habituation-response-specific-mechanism-gap.

Stimulus specificity and recovery establish a behavioral example. The separate salt comparison concerns a different stimulus and distinguishes initiation from expansion. It cannot identify what mediates the bridge response or the ciliate response.

## Recommended Actions And Acceptance Checks

### verify-mediation

Review direct evidence that a proposed mediator explains the change in a defined response in the same organism.

- Verify the taxon, stimulus, response measure and causal support for each link in one study system.
- Distinguish a causal explanation from an association, an altered movement rate or a model prediction. Retain the comparison with other stimuli and the limits on recovery.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/behavioral_habituation.yaml; First evidence entry, examples and new open discussion | supports | The original Stentor example is intact. The second example names the slime mould under its accepted taxonomy label with the source synonym. |
| previous | reviews/structured/20261226T100550Z-stentor-habituation-recovery/review.yaml; Unresolved connection between electrical response and behavior | supports | The earlier review assessed Stentor. A comparison in a different organism cannot resolve that mechanism. |
| trail | data/traits/physiology/extracellular_trail_based_spatial_memory.yaml; Species label for taxon 5791 | supports | The same identifier and name occur in the trail memory record. That behavior is distinct from habituation. |
| inventory | research/behavioral_habituation-slime-sources-2026-12-26.json; Four excerpt locators and five source hashes | supports | The source inventory traces the quotations to the printed pages. Both XML files provide metadata and abstracts only. |
| taxonomy | https://rest.uniprot.org/taxonomy/5791.json; Archived UniProt Taxonomy species entry 5791 | supports | The active species entry has the scientific name Badhamia polycephala and lists Physarum polycephalum as a synonym. |
| design | DOI:10.1098/rspb.2016.0446; Page 2, Methods, species and study groups | supports | The stated group counts add to 410, consistent with 416 starting samples and six exclusions. Test conditions subdivide those groups. |
| timing | DOI:10.1098/rspb.2016.0446; Figures 1–4 on pages 3 and 4 | supports | Contact time, crossing time, shape and area have distinct trajectories. Initial caffeine aversion is clearest in the delay before contact. |
| switch | DOI:10.1098/rspb.2016.0446; Results 3b–d on pages 4–5 and Figure 5 | supports | The alternate repellent still elicited avoidance. The authors describe recovery for quinine and incomplete recovery for caffeine. The photographs show quinine and control examples. |
| indices | DOI:10.1098/rstb.2018.0368; Page 4, definitions of response variables and statistical analyses | supports | The study separates initiation and expansion. The authors report accounting for samples derived from the same plasmodium. |
| salt | DOI:10.1098/rstb.2018.0368; Results 3c on page 6 and Figures 4 and 5 on pages 7 and 8 | supports | The authors report a difference in expansion rate and no clear difference in onset. The expansion sentence cites Figure 4. Figure 5 identifies the comparison by name. |
| interpretation | DOI:10.1098/rstb.2018.0368; Page 8, Discussion | supports | The authors consider uptake as a possible explanation. Their discussion leaves the route open and considers the possibility that additional information contributes. |

## Limits And Additional Notes

- The 2016 PDF carries a May 2016 download stamp. The current journal version and supplemental statistics were not checked. Responses are reported at group level.
- The archived species entry links the names. It does not identify a strain or show that the two studies used the same stock.
- The salt study distinguishes onset and expansion. Bulk sodium measurements and a partial behavioral effect leave the mediator uncertain. The earlier Stentor mechanism gap remains open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T183731Z-slime-mould-habituation
kind: record
repository: CultureBotAI/TraitMech
title: Which response changed in the slime mould habituation studies?
started_at: '2026-12-26T18:29:56Z'
finished_at: '2026-12-26T18:37:31Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the printed figures, Results and Methods
    with the retained text and checked the species synonym in the archived taxonomy
    response.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The alternate repellent and recovery comparisons support a second organism
  example. The salt study documents different results for onset and expansion. The
  proposed mediator remains unconfirmed.
scope:
  description: Review behavioral specificity, recovery and the limits of the salt
    comparison for one habituation record.
  selection: The record cited the bridge study and retained only a ciliate example.
    The archive also contains the species synonym and the separate salt study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000714
  exclusions:
  - target: Journal updates and supplemental analyses
    reason: The review used archived PDFs, article metadata and an archived taxonomy
      entry. It did not retrieve current journal files or repeat the statistical analyses.
  - target: Ciliate mechanisms and external identifier resolution
    reason: The earlier ciliate review remains applicable. No new ciliate source or
      live identifier lookup was included.
source:
  git_revision: ef31a7bcc87ca94bac505ae3a6fc87f6ce46259a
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
    sha256: c352941339d69ad8e14e6e344131131c348b93ebdb8e9b5a9e8d273c9a416c9e
    role: context
  - path: app/dashboard/priority.json
    sha256: 7cb7b492d43e296266d7e42429de8f748e36eac93deb7f554116729ee824ff0c
    role: context
  - path: app/discussions/data.js
    sha256: 72005c15f995a9b6a890dc9418e55844c3b94ba4ce63510acf6f31a11d46f471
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
    sha256: a6f0a507c89e1c4eac4e569dd1b89776ca2b5a3e253d9ef6f319bbb63ce1dfb2
    role: context
  - path: data/traits/physiology/behavioral_habituation.yaml
    sha256: 786654d5b4ebe3a1b2988a8b64a7b5a3350c5ee4abe6294ec58a59adea2c1f1c
    role: target
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: c1c20a84087a4a2a011a538a0ff5ba870d4a1db2915420a0c83e5fc7a6cbe4b8
    role: context
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: f05e6d39f7a8e7cf0922d0065a9ab82c642ad36f6a8f5bd6608a52da103ad289
    role: context
  - path: data/traits/physiology/extracellular_trail_based_spatial_memory.yaml
    sha256: f482b18fe3e1514b38f96f743cc7d06bd8c1f4ac13b98d3d1809896eec25a9b8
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
  - path: history/records/behavioral_habituation/2026-10-13T044851Z-codex-a7c22a.yaml
    sha256: 9fbc5acc85558262c7ffa9aaaf68ea8aba4f2f0808682be080dc8fab1c5cc386
    role: context
  - path: history/records/behavioral_habituation/2026-12-16T005411Z-codex-6c22a0.yaml
    sha256: 4c67b13f585117b427bcc4e5f2223826304e40f80242edb68796badde45f09b4
    role: context
  - path: history/records/behavioral_habituation/2026-12-26T100003Z-codex-b49716.yaml
    sha256: 508d28c9534af27aa2a7e8d0ac37c6c59638e274c974bef3c7f64994d299850a
    role: context
  - path: history/records/behavioral_habituation/2026-12-26T183203Z-codex-d4d2c6.yaml
    sha256: 38774d3c805609cc4f56fae8f9a23f6f7334e71855d004f6cf44a35978f87ccc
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
    sha256: af49f613ef731729a1de874c71025102dbeb3989103673806aa3ed31054a6f7a
    role: context
  - path: pages/category/ecology.html
    sha256: f34ae873c7d4ce4c28e274a85f5e149fcdec28a39073565c5fd2ff728eef4f5d
    role: context
  - path: pages/category/environment.html
    sha256: f3a1c5a2139d5daabd18b2836728ce0743dc59616488f1ce24f6709c9a113c4e
    role: context
  - path: pages/category/genomics.html
    sha256: 31f087ac0a19237741ee51258b8d916767724ec46ece284d96ac9b2296a2b421
    role: context
  - path: pages/category/metabolism.html
    sha256: f819bbb9d3f8c329f7124cf44c0b13f31a01cce909db6d9009aef2400d6b9a90
    role: context
  - path: pages/category/morphology.html
    sha256: 0b94a8bb18d230c3e3de21cbb8dc852bf37a6c184d6de9fb46bec545a8294c57
    role: context
  - path: pages/category/observation.html
    sha256: baaa6094019c03b2f99bba33414357c7b14f0883c880a37675db2bef9c7835f9
    role: context
  - path: pages/category/other.html
    sha256: a27fd02d6ce59f7e39278bcf6426e68143e11a5269d3c58edeb8f1c78c827707
    role: context
  - path: pages/category/physiology.html
    sha256: c04d64cdf2e48c3a5fb71429ff1fe7e784fd9d6ae8f4c81c3b75620b2ed2683a
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 273c4677d6576b509d0790ca7c2bb300fc41ec17aba1ec493efcc144565ca142
    role: context
  - path: pages/category/upper.html
    sha256: dd5fe763c4cba8eaf9db5eaf4aad7bb6828bf7983ffb09c656b7a910cae39870
    role: context
  - path: pages/data/traits.json
    sha256: 128c35013e8d08e63e2212fbb88fac1119c9e62fd564d6e7690812e37211d7cc
    role: context
  - path: pages/graph.html
    sha256: 1290f2edfba2589efc4b4e93f44e4fb6e02ab3b4aa255db6d0fe29d6e29307d8
    role: context
  - path: pages/index.html
    sha256: e5756f2a9450afacc2f12bfffbf5c97162588c1a0c0b2a9d780d661504892287
    role: context
  - path: pages/map.html
    sha256: 4a360ccfcb0b250b4660ca7ee9290b5ac74b2b47a61f18c48eb3ed4564211bb8
    role: context
  - path: pages/sequence-map.html
    sha256: c87006fbd44dda5f7ff22e74eb33b31329dade9b843fee21535bd27de3c18561
    role: context
  - path: pages/traits/physiology/behavioral_habituation.html
    sha256: 3abb4204704fdfad7cfe270cf625981cad7b0a07803617530aa19a2196f4648a
    role: context
  - path: pages/umap.html
    sha256: ba008633541263e3b9166765eb90d6325b938a024e7becf2b726f125e5b59ca4
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f9dde1a5ae5ac9d0c2f39c468ea8c41a23daca7956714650c9480a9c256656fd
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 52d62d2d8d37e6f63a463a4c754a0e8598c2923947669c8b6a634884a2c856f9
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
  - path: research/behavioral_habituation-causal-research-2026-12-15.md
    sha256: c01ee2fe0c677bb80969e6f8a6dd8db2645937fc5a921e4ab1b2bf3e40bf0e44
    role: context
  - path: research/behavioral_habituation-causal-sources-2026-12-15.json
    sha256: 6ec51a08ed772f2cac1bf478359099091b5eded6123519c1476fbe9eadedb6bf
    role: context
  - path: research/behavioral_habituation-example-research-2026-12-26.md
    sha256: c3719ba8c9d630c1fbfb4cbc91c78dcb2491168e7a02a13b72e5508de0867837
    role: context
  - path: research/behavioral_habituation-example-sources-2026-12-26.json
    sha256: 2d0461b3bfcfe8c65a3bc271d9feda9a69fecafad420bd0de0c5e14e8deedb14
    role: context
  - path: research/behavioral_habituation-mechanism-followup-2026-12-18.json
    sha256: 14b7707fd767c5b265adffbfd1a72f5c262281729b075e92b9882ee298b66e0f
    role: context
  - path: research/behavioral_habituation-mechanism-followup-2026-12-18.md
    sha256: cbb933982e8ea30f3a46d087c5177c23b7f87f82611b4aeedb6c65fae9c5f615
    role: context
  - path: research/behavioral_habituation-mechanism-followup-2026-12-19.json
    sha256: 10092448a50178e9be5f809b41ca86110a6fbc75af268d89eb2f49af3cd0d42d
    role: context
  - path: research/behavioral_habituation-mechanism-followup-2026-12-19.md
    sha256: 24230ba25a4bfbf9426ccfc5ab7baa8417726b28fc5e4d1b7aee6a10b0a50c40
    role: context
  - path: research/behavioral_habituation-slime-research-2026-12-26.md
    sha256: 52c86429becfafedf8f40fa6a9b00e4586df2fa2f25eefadf9531888a109c630
    role: context
  - path: research/behavioral_habituation-slime-sources-2026-12-26.json
    sha256: a7059b0d9ba51438e147aea61f348525265af08da610dc84f16969b56cd6f9e7
    role: context
  - path: research/cell_body_contraction-causal-sources-2026-12-15.json
    sha256: e375577b7437ab965b53228b590e56a8ab5459accac7d5ec2aa3c4c639bf0581
    role: context
  - path: research/cellular_contraction-causal-research-2026-12-26.md
    sha256: 5b09b8ae16455b3629b5f9f865d4f00eece1d1815d2155e1f4f5a215e08b1875
    role: context
  - path: research/extracellular_trail_based_spatial_memory-causal-sources-2026-12-16.json
    sha256: 2ea301272b6e8bfaebc9b16c160aee78cb4a717b2ca0225eedfa5a9890136361
    role: context
  - path: research/traits/physiology/behavioral_habituation-source-verification.json
    sha256: 5749d4d2e44321b842d568bcfcba14a560881a840e8d88f5fbd2f263d2b438f0
    role: context
  - path: reviews/structured/20261216T014646Z-behavioral-habituation-physiology-and-molecular-gap/review.md
    sha256: a8074b3b707ceac8443e9405c22d248ee98e07440b5ff847f53a20d0cda2f3a5
    role: context
  - path: reviews/structured/20261216T014646Z-behavioral-habituation-physiology-and-molecular-gap/review.yaml
    sha256: 7c827c99e4778b44c6e84ba40a46b620e0584da965fc6ce3000961ed2234718c
    role: context
  - path: reviews/structured/20261226T100550Z-stentor-habituation-recovery/review.md
    sha256: a169d6fd65bc4e025ffed6844e945784fd8fb4aa51ab64218937433fb711db0d
    role: context
  - path: reviews/structured/20261226T100550Z-stentor-habituation-recovery/review.yaml
    sha256: 708431e063d448ad9b40a051756e85e72647aeef32b5dca17c0edf864917fccd
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_behavioral_habituation_trait.py
    sha256: d10694ecc93aa91cf26c8e082573e67b28d0d8cb111b0deae762684da8d4b43a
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
  - path: tests/test_add_behavioral_habituation_trait.py
    sha256: 96a88e1b7625fb9de122755692f7990d4d06664d78e8953fab320da3d0259f89
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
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
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/behavioral_habituation.yaml
  target_id: traitmech:000714
  label: behavioral habituation
  ownership_note: Check the specificity and recovery controls in the slime mould study,
    the taxonomy of the organism, and what the separate sodium study can establish
    about the mechanism.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The discussion introduces
    no new protein or accession.
  target_ids:
  - traitmech:000714
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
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
  - traitmech:000714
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
  - traitmech:000714
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 961 records with
    graphs.
  target_ids:
  - traitmech:000714
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 364 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations, page rendering and the habituation writer.
  target_ids:
  - traitmech:000714
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_behavioral_habituation_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000714
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000714
  command: just validate-strict data/traits/physiology/behavioral_habituation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The archived species entry was checked separately.
  target_ids:
  - traitmech:000714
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
  - traitmech:000714
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The dry run, validated file round trip and checks for connectivity, grounding,
    example structure, excerpts and discussion anchors passed. All four excerpts match
    their source pages after whitespace normalization.
  target_ids:
  - traitmech:000714
  command: .venv/bin/python .temp/causal-20261210/habituation-slime-m5-v1703/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified the retained taxonomy, article identities, study groups, original
    figures and reported statistical comparisons. No fresh retrieval.
  target_ids:
  - traitmech:000714
  command: .venv/bin/python .temp/causal-20261210/habituation-slime-m5-v1703/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The page and discussion show the new evidence in the appropriate sections.
    The priority data reflect two examples. The graph gap remains open.
  target_ids:
  - traitmech:000714
  command: .venv/bin/python .temp/causal-20261210/habituation-slime-m5-v1703/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000714
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 111 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000714
  command: .venv/bin/python .temp/causal-20261210/habituation-slime-m5-v1703/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/behavioral_habituation.yaml
  locator: First evidence entry, examples and new open discussion
  accessed_at: '2026-12-26T18:37:31Z'
  support: supports
  summary: The original Stentor example is intact. The second example names the slime
    mould under its accepted taxonomy label with the source synonym.
  snapshot_sha256: 786654d5b4ebe3a1b2988a8b64a7b5a3350c5ee4abe6294ec58a59adea2c1f1c
- evidence_id: previous
  kind: record_content
  reference: reviews/structured/20261226T100550Z-stentor-habituation-recovery/review.yaml
  locator: Unresolved connection between electrical response and behavior
  accessed_at: '2026-12-26T18:37:31Z'
  support: supports
  summary: The earlier review assessed Stentor. A comparison in a different organism
    cannot resolve that mechanism.
  snapshot_sha256: 708431e063d448ad9b40a051756e85e72647aeef32b5dca17c0edf864917fccd
- evidence_id: trail
  kind: record_content
  reference: data/traits/physiology/extracellular_trail_based_spatial_memory.yaml
  locator: Species label for taxon 5791
  accessed_at: '2026-12-26T18:37:31Z'
  support: supports
  summary: The same identifier and name occur in the trail memory record. That behavior
    is distinct from habituation.
  snapshot_sha256: f482b18fe3e1514b38f96f743cc7d06bd8c1f4ac13b98d3d1809896eec25a9b8
- evidence_id: inventory
  kind: record_content
  reference: research/behavioral_habituation-slime-sources-2026-12-26.json
  locator: Four excerpt locators and five source hashes
  accessed_at: '2026-12-26T18:37:31Z'
  support: supports
  summary: The source inventory traces the quotations to the printed pages. Both XML
    files provide metadata and abstracts only.
  snapshot_sha256: a7059b0d9ba51438e147aea61f348525265af08da610dc84f16969b56cd6f9e7
- evidence_id: taxonomy
  kind: primary_source
  reference: https://rest.uniprot.org/taxonomy/5791.json
  locator: Archived UniProt Taxonomy species entry 5791
  accessed_at: '2026-12-26T18:37:31Z'
  support: supports
  summary: The active species entry has the scientific name Badhamia polycephala and
    lists Physarum polycephalum as a synonym.
  snapshot_sha256: b29cf2c3f7c700669ec05b129e0e30ea04db6eaaba4f7a48991fbdc72bd27b07
- evidence_id: design
  kind: primary_source
  reference: DOI:10.1098/rspb.2016.0446
  locator: Page 2, Methods, species and study groups
  accessed_at: '2026-12-26T18:37:31Z'
  support: supports
  summary: The stated group counts add to 410, consistent with 416 starting samples
    and six exclusions. Test conditions subdivide those groups.
  snapshot_sha256: f55fba2887435eaf344a06cf5e26f57ae96f23884f955fef73590b7fd311eadb
- evidence_id: timing
  kind: primary_source
  reference: DOI:10.1098/rspb.2016.0446
  locator: Figures 1–4 on pages 3 and 4
  accessed_at: '2026-12-26T18:37:31Z'
  support: supports
  summary: Contact time, crossing time, shape and area have distinct trajectories.
    Initial caffeine aversion is clearest in the delay before contact.
  snapshot_sha256: f55fba2887435eaf344a06cf5e26f57ae96f23884f955fef73590b7fd311eadb
- evidence_id: switch
  kind: primary_source
  reference: DOI:10.1098/rspb.2016.0446
  locator: Results 3b–d on pages 4–5 and Figure 5
  accessed_at: '2026-12-26T18:37:31Z'
  support: supports
  summary: The alternate repellent still elicited avoidance. The authors describe
    recovery for quinine and incomplete recovery for caffeine. The photographs show
    quinine and control examples.
  snapshot_sha256: f55fba2887435eaf344a06cf5e26f57ae96f23884f955fef73590b7fd311eadb
- evidence_id: indices
  kind: primary_source
  reference: DOI:10.1098/rstb.2018.0368
  locator: Page 4, definitions of response variables and statistical analyses
  accessed_at: '2026-12-26T18:37:31Z'
  support: supports
  summary: The study separates initiation and expansion. The authors report accounting
    for samples derived from the same plasmodium.
  snapshot_sha256: 75c7bc5218b78c3527ceaee379599f5ef76b5f9f2307ba356b26788fa55645a7
- evidence_id: salt
  kind: primary_source
  reference: DOI:10.1098/rstb.2018.0368
  locator: Results 3c on page 6 and Figures 4 and 5 on pages 7 and 8
  accessed_at: '2026-12-26T18:37:31Z'
  support: supports
  summary: The authors report a difference in expansion rate and no clear difference
    in onset. The expansion sentence cites Figure 4. Figure 5 identifies the comparison
    by name.
  snapshot_sha256: 75c7bc5218b78c3527ceaee379599f5ef76b5f9f2307ba356b26788fa55645a7
- evidence_id: interpretation
  kind: primary_source
  reference: DOI:10.1098/rstb.2018.0368
  locator: Page 8, Discussion
  accessed_at: '2026-12-26T18:37:31Z'
  support: supports
  summary: The authors consider uptake as a possible explanation. Their discussion
    leaves the route open and considers the possibility that additional information
    contributes.
  snapshot_sha256: 75c7bc5218b78c3527ceaee379599f5ef76b5f9f2307ba356b26788fa55645a7
assessments:
- assessment_id: name
  area: identity
  topic: How do the two organism names relate?
  outcome: supported
  summary: The species record explicitly pairs the names. The taxon example remains
    limited to the material examined. The record does not equate the cultures from
    different studies.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - record
  - taxonomy
  - design
  - trail
- assessment_id: controls
  area: evidence
  topic: Does general loss of movement account for the weaker response?
  outcome: supported
  summary: The strong response to the other repellent argues against that interpretation.
    The timing and shape measurements also distinguish entry from movement across
    the bridge.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - design
  - timing
  - switch
- assessment_id: return
  area: scope
  topic: How far does recovery extend?
  outcome: supported
  summary: The authors describe recovery of the response to quinine. The response
    to caffeine remained altered on day 9. The control and quinine photographs alone
    cannot establish caffeine recovery.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - timing
  - switch
- assessment_id: salt-effect
  area: evidence
  topic: Which part of exploration differed in the other study?
  outcome: supported
  summary: The significant comparison concerns expansion. Failure to detect a difference
    in onset does not establish equal onset. The figure caption resolves which plot
    pertains to this comparison.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - indices
  - salt
  - inventory
- assessment_id: mechanism
  area: graph
  topic: Does the salt result identify the mediator for the bridge response?
  outcome: unknown
  summary: An effect on later expansion with a different stimulus cannot establish
    the causal chain for the reported habituation to quinine or caffeine. The responsible
    mediator remains uncertain.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - salt
  - switch
  - interpretation
- assessment_id: transfer
  area: scope
  topic: What can be carried over from the ciliate study?
  outcome: supported
  summary: The behavioral concept is shared. The two organisms and their measured
    responses differ. The earlier open question remains specific to Stentor.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - previous
  - record
  - design
findings:
- finding_id: mediation
  issue_key: habituation-response-specific-mechanism-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The link between prior exposure and a specific behavioral change remains
    unresolved
  description: Stimulus specificity and recovery establish a behavioral example. The
    separate salt comparison concerns a different stimulus and distinguishes initiation
    from expansion. It cannot identify what mediates the bridge response or the ciliate
    response.
  target_ids:
  - traitmech:000714
  field_paths:
  - causal_graphs
  - discussions#habituation-slime-mould-responses
  evidence_ids:
  - previous
  - timing
  - switch
  - salt
  - interpretation
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/behavioral_habituation.yaml
    role: authoritative trait record
actions:
- action_id: verify-mediation
  description: Review direct evidence that a proposed mediator explains the change
    in a defined response in the same organism.
  finding_ids:
  - mediation
  target_ids:
  - traitmech:000714
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/behavioral_habituation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the taxon, stimulus, response measure and causal support for each link
    in one study system.
  - Distinguish a causal explanation from an association, an altered movement rate
    or a model prediction. Retain the comparison with other stimuli and the limits
    on recovery.
links:
- research/behavioral_habituation-slime-sources-2026-12-26.json
- research/behavioral_habituation-slime-research-2026-12-26.md
- history/records/behavioral_habituation/2026-12-26T183203Z-codex-d4d2c6.yaml
- research/behavioral_habituation-example-sources-2026-12-26.json
- research/behavioral_habituation-example-research-2026-12-26.md
- reviews/structured/20261226T100550Z-stentor-habituation-recovery/review.yaml
- history/records/behavioral_habituation/2026-12-26T100003Z-codex-b49716.yaml
- research/behavioral_habituation-causal-sources-2026-12-15.json
- research/extracellular_trail_based_spatial_memory-causal-sources-2026-12-16.json
limitations:
- The 2016 PDF carries a May 2016 download stamp. The current journal version and
  supplemental statistics were not checked. Responses are reported at group level.
- The archived species entry links the names. It does not identify a strain or show
  that the two studies used the same stock.
- The salt study distinguishes onset and expansion. Bulk sodium measurements and a
  partial behavioral effect leave the mediator uncertain. The earlier Stentor mechanism
  gap remains open.
tags:
- microbiology
- behavior
- habituation
- physiology
```
