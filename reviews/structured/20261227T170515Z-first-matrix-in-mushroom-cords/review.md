# How does the first matrix differ from later maintenance in mushroom cords?

- Review: 20261227T170515Z-first-matrix-in-mushroom-cords
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T16:55:35Z
- Finished UTC: 2026-12-27T17:05:15Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

In Agaricus bisporus the first extracellular matrix holds neighboring hyphae together. The authors describe cell death as part of producing that matrix. Later production occurs after tissue differentiation. The molecular pathway and direct source of the adhesive remain open.

## Scope And Provenance

Review both upstream steps, the existing physical interaction and the distinction between early production and later maintenance.

Selection: The primary abstract distinguishes two stages in the same mushroom. The previously recorded graph described only binding.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base cdf76bb29da332ecd738b515b52cede44c2f8ab6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000669 | data/traits/morphology/fungal_mycelial_cord_formation.yaml | maintained | fungal mycelial cord formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000669 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000669 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000669 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000669 | The UniProt audit reported no findings for 637 uses. |
| ground nodes | passed | True | traitmech:000669 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000669 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000669 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000669 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000669 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000669 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000669 | The existing open discussion separates early matrix production from later maintenance. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000669 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000669 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000669 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000669 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000669 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000669 | All 442 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000669 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000669 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000669 | All 974 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000669 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000669 | The trial passed. The validator rejected a missing source reference, an invalid support value, a driver without a causal path and an unknown node type. |
| source check | passed | True | traitmech:000669 | Eleven excerpts matched their sources. The tissue account distinguishes initial production, adhesion and later maintenance. The alternative interpretation of a programmed pathway remains speculative. |
| rendered | passed | True | traitmech:000669 | All four nodes and three edges match the source record. The earlier driver still explains physical binding. Both species examples remain unchanged. |
| taxonomy | passed | True | traitmech:000669 | All 974 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000669 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000669 | All 136 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000669 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000669 | Both versions give the same 20 recommendations for pH and salinity traits. Only the row for fungal mycelial cord formation changed. The recommendation to deepen its graph remains. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which phase of cord development does the graph describe?

scope: supported. Targets: traitmech:000669.

The authors describe early tissue among vegetative filaments and contrast it with subsequent maintenance by differentiated cells. The graph concerns the first phase.

### What role does the article assign to cell death?

graph: supported. Targets: traitmech:000669.

The authors treat cell death as part of initial production of matrix. The part-of edge leaves necessity and sufficiency unresolved. No direct release of adhesive by a particular dying cell is asserted.

### What physically binds the filaments?

graph: supported. Targets: traitmech:000669.

The authors identify a semifluid material between the filaments. Its first production supplies the material for cohesion. The cause of binding remains the physical action of the matrix.

### Which process can be named precisely?

consistency: supported. Targets: traitmech:000669.

The proposed similarity to programmed death cannot identify a signaling pathway. Cell death has a broader meaning. The description of matrix production leaves the arrangement of its constituents open.

### Does colony imaging locate the origin of the material?

evidence: supported. Targets: traitmech:000669.

A wider cord covers more area. An increase in coverage does not identify a new cord or locate the first contact of two hyphae. The colony and tissue studies need not share a strain.

### Do the adjacent observations explain this material?

provenance: supported. Targets: traitmech:000669.

The observation of aerial emergence concerns another species. Tip force in an existing rhizomorph concerns a different structure. Neither explains production of the first matrix in the white button mushroom.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/fungal_mycelial_cord_formation.yaml; Physical driver and two upstream steps | supports | The matrix binds neighboring hyphae. The added edges distinguish a component of the early process from the contribution of that process to cohesion. |
| early | DOI:10.1017/s0953756297005893; Publisher abstract, sentences 4 to 6 | supports | The authors describe a role for cell death in the first production of matrix by vegetative hyphae. They link the semifluid matrix to adhesion and the appearance of minute cords. |
| later | DOI:10.1017/s0953756297005893; Publisher abstract, sentences 5 and 7 and last sentence | supports | The authors distinguish continued production by differentiated tissue. They qualify both the secretory explanation and the analogy with programmed cell death in plants and animals. |
| colony | DOI:10.1016/j.funbio.2026.101799; Indexed abstract, observations of cord area | supports | Cords appeared inside the network and in newly colonized areas. Existing cords could also widen. Area alone does not distinguish the two events. |
| front | research/fungal_mycelial_cord_formation-cohesion-research-2026-12-26.md; Earlier interpretation of the position of the growing front | context_only | The tissue study and colony imaging address different scales. The earlier comparison places some cords in an existing network and leaves the position of the first contact open. |
| aerial | DOI:10.1099/00221287-144-8-2345; Abstract on ABH3 and aerial emergence | context_only | The substitution outcome concerns aerial hyphae in a different species. It does not identify the substance that binds the first cord in Agaricus. |
| tip | DOI:10.1016/j.fgb.2009.04.005; Indexed abstract, physical measurement of growing tips | context_only | An existing rhizomorph tip exerts force. The measurement leaves the earlier assembly of the common tip open. No transfer of the cord mechanism to that tissue is justified. |
| ontology | obo:go/releases/2026-07-26/extensions/go-plus.ofn; GO:0008219, GO:0012501 and GO:0085029 | supports | Cell death fits the report. Programmed cell death involves a biochemical pathway. Assembly of matrix constituents would require a more specific observation than their production. |
| taxonomy | obo:ncbitaxon/2026-07-12/ncbitaxon.owl; NCBITaxon:5341 and NCBITaxon:194680 | supports | The two names resolve to different fungal species. The new interpretation belongs only to Agaricus bisporus. |
| prior | reviews/structured/20261226T204512Z-agaricus-cord-matrix/review.yaml; Earlier review of matrix cohesion | context_only | The original physical edge links the action of the matrix to the appearance of small cord tissue. Its driver and primary citation remain unchanged. |

## Limits And Additional Notes

- The initial matrix observation comes from one publisher abstract. Its histology and figures were not available in the material reviewed. The source describes a role for cell death without demonstrating necessity, the fate of individual cells or a specific pathway.
- The proposed contribution of differentiated cells at a later stage does not establish how the first matrix appears. The position of the first contact relative to the advancing front and the identity of the adhesive remain unresolved.
- The imaging and tissue accounts concern the same species. They do not identify a common strain or follow the same cord. The rhizomorph comparison concerns the distinction between an existing apex and a newly forming structure.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T170515Z-first-matrix-in-mushroom-cords
kind: record
repository: CultureBotAI/TraitMech
title: How does the first matrix differ from later maintenance in mushroom cords?
started_at: '2026-12-27T16:55:35Z'
finished_at: '2026-12-27T17:05:15Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the publisher abstract with the two new
    edges and checked ontology labels, taxonomy, the earlier physical driver and the
    limits of the colony measurements.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: In Agaricus bisporus the first extracellular matrix holds neighboring hyphae
  together. The authors describe cell death as part of producing that matrix. Later
  production occurs after tissue differentiation. The molecular pathway and direct
  source of the adhesive remain open.
scope:
  description: Review both upstream steps, the existing physical interaction and the
    distinction between early production and later maintenance.
  selection: The primary abstract distinguishes two stages in the same mushroom. The
    previously recorded graph described only binding.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000669
  exclusions:
  - target: Formation of a common rhizomorph apex
    reason: The pressure measurement starts with a tip already present. That formation
      question requires its own evidence.
source:
  git_revision: cdf76bb29da332ecd738b515b52cede44c2f8ab6
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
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
    sha256: da6646949d0992d9dee5fa24d950ebe6f980ffd7766c6d8d7f6bfca7c16eee32
    role: context
  - path: app/dashboard/priority.html
    sha256: 837a12164f7d4f8294855cdd390e8360e40a7a86af35d3b05b28051ba9687ca6
    role: context
  - path: app/dashboard/priority.json
    sha256: 7f80a2052e3bd25924f4ae062c17fbf65b843a63b0446da8f6e75bb51be4e882
    role: context
  - path: app/discussions/data.js
    sha256: 216b4d2c424e573ddc2bf9c42f5dd65c1b4acff788af074ba0140e7f32ff9a17
    role: context
  - path: conf/causal_graph_audit_baseline.tsv
    sha256: ab9b75d0ea655a87588d2125cca22ad99f2109128103dcc2ccedadd0554563d5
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
  - path: dashboard/coverage.png
    sha256: 3f819cc121965c575dc51c1769ef8f18018db421a1eab77cd171cf19baa90cd7
    role: context
  - path: dashboard/index.html
    sha256: f129c37e2c36703772d0fedd07360bf69a7c5c6c829e348760f42f49ca02f2b4
    role: context
  - path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
    sha256: d3076ff9c8e8a7048f66803aebb9e11a7ffa37197875f9480f8ccf106077b180
    role: target
  - path: data/traits/morphology/fungal_rhizomorph_formation.yaml
    sha256: 0779de2bf6ffeb09153597426c7f1c9d5e8cbbe7405db113c79f2432fa5697f9
    role: context
  - path: data/traits/morphology/synnema_formation.yaml
    sha256: 59efaf07ef2f29fa985523f832345937e0fb3b980822ad0ca1094ba571327ac5
    role: context
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/fungal_mycelial_cord_formation/2026-10-07T221818Z-codex-4b64b2.yaml
    sha256: 56751d53427972c1ce01b00956e4c072aad716bb70c4a2609b2496133ff6d3ba
    role: context
  - path: history/records/fungal_mycelial_cord_formation/2026-12-26T134536Z-codex-e7752a.yaml
    sha256: 8400006b930ddae1944877bb7da11b10b215211b45a211900f7f38d4013db64a
    role: context
  - path: history/records/fungal_mycelial_cord_formation/2026-12-26T203938Z-codex-04e04f.yaml
    sha256: c232a712c5edb53daf860bf1c0b4439f7d50ddeec8f7788c947215fc1511dd48
    role: context
  - path: history/records/fungal_mycelial_cord_formation/2026-12-27T165908Z-codex-ebf7d1.yaml
    sha256: 87e0c01015d7d936fc8bc89078d6d5d63a2262c2171481403fe6e22447135bad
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
    sha256: dee1a282b97545cfd3e70b9cc47808893dd007c4b403bf63b07f35e8c7696532
    role: context
  - path: pages/category/ecology.html
    sha256: ad62f146de0642bd233a50093e5207a4c5e3f10d876e56db00682067b8be9b60
    role: context
  - path: pages/category/environment.html
    sha256: fa89b89f9706c36fbc56f9c500b2b643d12e0551be1e0c5d8528f865851bd473
    role: context
  - path: pages/category/genomics.html
    sha256: c4af910e0714016dd523f9276d3a93bd4f24e70fd55e1961b2cee8766939478e
    role: context
  - path: pages/category/metabolism.html
    sha256: d4c4a5b0a1cb79902645cfdfc63b165c47891525d5e2a5725a0c57ebfa340fac
    role: context
  - path: pages/category/morphology.html
    sha256: f39cc83347dfa0058b1f75f829b3651d99c10c23523dd7e2d9e649f29e28cae4
    role: context
  - path: pages/category/observation.html
    sha256: 33a251c8b70c506fa1c18f836c344772a912f70b623df8878197800f7f96a230
    role: context
  - path: pages/category/other.html
    sha256: 1e90fe95dbbafcfd6fea87bad4305a9db75bf2da2bf5153d79671a8a369beccc
    role: context
  - path: pages/category/physiology.html
    sha256: b20b70c4e5647ec44acd00119793a341dfde84e4e1f97e78c4d422364ee1f0c0
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 427acfe7cc160ac50d3ce71c9b1f214982b0d84651c5347f71e8cb02edc9830b
    role: context
  - path: pages/category/upper.html
    sha256: 95cd4be9c583e6871beaff2575178a14407441e176e4f5c42dbbfa3a45a349de
    role: context
  - path: pages/data/traits.json
    sha256: 6adb9bb1cbb6d3f31d587c1c93750a50300270849d640dca7218c403755fea64
    role: context
  - path: pages/graph.html
    sha256: 5673e93c9853a21b97dc4acdeb5882280c6de399fed8c7ad63ea863ea3d9a822
    role: context
  - path: pages/index.html
    sha256: e3fd4a37bccedfd057e29b6a345e293d91f9cda12951b6c0093ed1e874643df5
    role: context
  - path: pages/map.html
    sha256: 24910603006ba18603eb54eb06ac1494c8f20b11391185b16ff46921fc6771df
    role: context
  - path: pages/sequence-map.html
    sha256: 64335fadfb499a0a4788acb3d2731c57201675ec36bfddbcfb10f2a2757afa29
    role: context
  - path: pages/traits/morphology/fungal_mycelial_cord_formation.html
    sha256: cd733c8931e456c410259b58e3be311efd09459eb48f9f62b54aaa6d71bd6d42
    role: context
  - path: pages/umap.html
    sha256: 0f5609613b88fb9bbb9f5d8ae66dc1328ae85adeb9595b4a17b9ee6546761c63
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 63d4086923c11adf8e7a42e8802fdfe01b5de8efb85f76f3c67eeec52d5eaa86
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 34b83e11aea47f6ed9e3a84046f61c040c9e6f7ef23847503a9df73cb9e3f3fa
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: d47d0c7a1836227ef1b4bf5e0a57e8c977c1e0589b6febc76925bc296cc10fc3
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: e62eb3212d2316b622a70a59389669a1a43d275233972e19dac5de48b942433a
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 47622eafef82f5ba47e10d78172993a31cec66135965acba0de2aedb8616a7b8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 446fe9482673515406b2e0aaf45f874caa092da2b8671aadd452dfce2b556b81
    role: context
  - path: research/fungal_mycelial_cord_formation-assembly-research-2026-12-26.md
    sha256: b5b741161291746e1ceaccc6aebdce5a503ba12010d9989dec29e943d4e6706c
    role: context
  - path: research/fungal_mycelial_cord_formation-assembly-sources-2026-12-26.json
    sha256: 4d9d85764264fb772ba202c50c69a207d4552301c5219c378a5165aacb78bea7
    role: context
  - path: research/fungal_mycelial_cord_formation-cohesion-research-2026-12-26.md
    sha256: 589262852d113b55e65ff8596b8da9dc94d9323dc2cd01e362d07edabd87847e
    role: context
  - path: research/fungal_mycelial_cord_formation-cohesion-sources-2026-12-26.json
    sha256: c07cc703355033a2368f9830c8aec1b7be84866dbd4d0a32c05dc150aa4cd03f
    role: context
  - path: research/fungal_mycelial_cord_formation-initial-matrix-research-2026-12-27.md
    sha256: ea7e9891ca8ae31781ca03919d0f8739a7122c983642d32d95fa85070d566830
    role: context
  - path: research/fungal_mycelial_cord_formation-initial-matrix-sources-2026-12-27.json
    sha256: 247111077658be572152976fe32e27a9f748bf8f5a9953b709ee3990421c50f3
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.json
    sha256: a11f4cc03078d3a76302844e22e9943c8bbbac0f60d2c83efa61a19483af6703
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.md
    sha256: c1919bdc99c87c8d5a4a5bfa2a5270cc328568164a4fba543157d4a377716dc5
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-followup-2026-12-19.json
    sha256: fa276b9d697d4332d6c9c0c3868cb6221ffe1072456dcfa897886c321f8ceff2
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-followup-2026-12-19.md
    sha256: 4cf981ef0f4560093b39a4b2a112703a525bc26686bd135f09714cfd3e04724e
    role: context
  - path: research/fungal_rhizomorph_formation-field-sources-2026-12-26.json
    sha256: 3cee69952cb883431519d8a1c4324dc33f70d9bdc7eb69b01eff677224e341a1
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.json
    sha256: f1335b59ed7981f34a7d40595d10a4e0721513a04ead09f99e906553ab0405f3
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.md
    sha256: a9d4c60f99914fe7bac88c845c456b9c56d339ec87dc9bff8c4a292a2641c672
    role: context
  - path: reviews/structured/20261226T073510Z-fungal-cord-cohesion/review.md
    sha256: d6dc5c312a32e6bb07e77cbcad5c1a7d439cfc853362a7ed5d8f34a88d35517f
    role: context
  - path: reviews/structured/20261226T073510Z-fungal-cord-cohesion/review.yaml
    sha256: 84ef679b27ec5fca6dc82955f650fb0034eb8ce7cc8e40bafddf0ec7f9839ab5
    role: context
  - path: reviews/structured/20261226T135114Z-fungal-cord-assembly/review.md
    sha256: c0f5f63281391171a7e2f241f8e34d90f7f63e373235c3727e95c9df79bbeec2
    role: context
  - path: reviews/structured/20261226T135114Z-fungal-cord-assembly/review.yaml
    sha256: e021ae17be98908fc576df312172413a733b9ae9022d6dff61503ee08f34f7d8
    role: context
  - path: reviews/structured/20261226T204512Z-agaricus-cord-matrix/review.yaml
    sha256: c8b65b1e1c75aa857dc53b825d4e6e71edf26c2fcfce3b454b54cbd94ff13c82
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_fungal_mycelial_cord_formation_trait.py
    sha256: 6081f877ff92c501a82ea29eb5098ae38608af7b4211e28696e7db0ab5fd8d6e
    role: context
  - path: scripts/add_pathway_context_links.py
    sha256: 4e9ba44d2306f5d0f86b39fb8f59fc6be5cd200767854dd2987a32b39252fc24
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
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/curate_knowledge_gaps.py
    sha256: 9e0fb7e01a901d84189a28f1912a2552f28d2da8733c113589e4947359d48c73
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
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
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: tests/test_add_fungal_mycelial_cord_formation_trait.py
    sha256: 0f12ec4102ea0eb95f320140f15cc97f5f954ba42238b605a8548786b44cf338
    role: context
  - path: tests/test_add_fungal_rhizomorph_formation_trait.py
    sha256: 2c2843c669415138fb743654d50f1f3043ca2e94d70b743cf5aebc4c811ea13b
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
  - path: tests/test_discussions_deep_links.py
    sha256: 1c472d6f50561f0095d431e2910f92c80711e82c4b1b41c410d3a0b48dba29a6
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
  target_id: traitmech:000669
  path: data/traits/morphology/fungal_mycelial_cord_formation.yaml
  label: fungal mycelial cord formation
  ownership_note: Check how the first extracellular matrix forms among vegetative
    hyphae in Agaricus bisporus. Keep matrix production separate from cohesion, widening
    and the formation of a common rhizomorph apex.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 637 uses.
  target_ids:
  - traitmech:000669
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The existing open discussion separates early matrix production from later
    maintenance. All 1,073 other discussions are unchanged.
  target_ids:
  - traitmech:000669
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - traitmech:000669
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000669
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000669
  command: just validate data/traits/morphology/fungal_mycelial_cord_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000669
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 442 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000669
  command: uv run --offline pytest -q --tb=short tests/test_add_fungal_mycelial_cord_formation_trait.py
    tests/test_add_fungal_rhizomorph_formation_trait.py tests/test_discussions_deep_links.py
    tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py
    tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000669
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000669
  command: just validate-strict data/traits/morphology/fungal_mycelial_cord_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 974 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000669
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
  - traitmech:000669
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected a missing source reference, an
    invalid support value, a driver without a causal path and an unknown node type.
  target_ids:
  - traitmech:000669
  command: Validate a trial record and check four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Eleven excerpts matched their sources. The tissue account distinguishes
    initial production, adhesion and later maintenance. The alternative interpretation
    of a programmed pathway remains speculative.
  target_ids:
  - traitmech:000669
  command: Compare the record excerpts with the archived publisher and indexed abstracts
    and the anatomical review
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All four nodes and three edges match the source record. The earlier driver
    still explains physical binding. Both species examples remain unchanged.
  target_ids:
  - traitmech:000669
  command: Compare the graph and its evidence with the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 974 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000669
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000669
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 136 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000669
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. The two failed assertions expect zero recommendations
    to combine records and a message to that effect. Both fail on the preceding revision
    as well.
  target_ids:
  - traitmech:000669
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the row for fungal mycelial cord formation changed. The recommendation to
    deepen its graph remains. The two assertions failed on the same lines for both
    revisions.
  target_ids:
  - traitmech:000669
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/fungal_mycelial_cord_formation.yaml
  locator: Physical driver and two upstream steps
  accessed_at: '2026-12-27T17:05:15Z'
  support: supports
  summary: The matrix binds neighboring hyphae. The added edges distinguish a component
    of the early process from the contribution of that process to cohesion.
  snapshot_sha256: d3076ff9c8e8a7048f66803aebb9e11a7ffa37197875f9480f8ccf106077b180
- evidence_id: early
  kind: primary_source
  reference: DOI:10.1017/s0953756297005893
  locator: Publisher abstract, sentences 4 to 6
  accessed_at: '2026-12-27T17:05:15Z'
  support: supports
  summary: The authors describe a role for cell death in the first production of matrix
    by vegetative hyphae. They link the semifluid matrix to adhesion and the appearance
    of minute cords.
  snapshot_sha256: 15123c9cab393eae3223f77a18ccea919d7e26e70f823985f48f9fac437c1f6f
- evidence_id: later
  kind: primary_source
  reference: DOI:10.1017/s0953756297005893
  locator: Publisher abstract, sentences 5 and 7 and last sentence
  accessed_at: '2026-12-27T17:05:15Z'
  support: supports
  summary: The authors distinguish continued production by differentiated tissue.
    They qualify both the secretory explanation and the analogy with programmed cell
    death in plants and animals.
  snapshot_sha256: 15123c9cab393eae3223f77a18ccea919d7e26e70f823985f48f9fac437c1f6f
- evidence_id: colony
  kind: primary_source
  reference: DOI:10.1016/j.funbio.2026.101799
  locator: Indexed abstract, observations of cord area
  accessed_at: '2026-12-27T17:05:15Z'
  support: supports
  summary: Cords appeared inside the network and in newly colonized areas. Existing
    cords could also widen. Area alone does not distinguish the two events.
  snapshot_sha256: 742a59f1f5c60ff9eb96a8260b4550672b21b395f4b858af2399ca9104bacdba
- evidence_id: front
  kind: record_content
  reference: research/fungal_mycelial_cord_formation-cohesion-research-2026-12-26.md
  locator: Earlier interpretation of the position of the growing front
  accessed_at: '2026-12-27T17:05:15Z'
  support: context_only
  summary: The tissue study and colony imaging address different scales. The earlier
    comparison places some cords in an existing network and leaves the position of
    the first contact open.
  snapshot_sha256: 589262852d113b55e65ff8596b8da9dc94d9323dc2cd01e362d07edabd87847e
- evidence_id: aerial
  kind: primary_source
  reference: DOI:10.1099/00221287-144-8-2345
  locator: Abstract on ABH3 and aerial emergence
  accessed_at: '2026-12-27T17:05:15Z'
  support: context_only
  summary: The substitution outcome concerns aerial hyphae in a different species.
    It does not identify the substance that binds the first cord in Agaricus.
  snapshot_sha256: 7075cba94e89d784d17b528e766be3e7028d20873449acc96a57a9546729e18f
- evidence_id: tip
  kind: primary_source
  reference: DOI:10.1016/j.fgb.2009.04.005
  locator: Indexed abstract, physical measurement of growing tips
  accessed_at: '2026-12-27T17:05:15Z'
  support: context_only
  summary: An existing rhizomorph tip exerts force. The measurement leaves the earlier
    assembly of the common tip open. No transfer of the cord mechanism to that tissue
    is justified.
  snapshot_sha256: 91a2e8d6825fe2550f647cda8509614c7690b50eca3e2164b216ac91ba3c6e1f
- evidence_id: ontology
  kind: database
  reference: obo:go/releases/2026-07-26/extensions/go-plus.ofn
  locator: GO:0008219, GO:0012501 and GO:0085029
  accessed_at: '2026-12-27T17:05:15Z'
  support: supports
  summary: Cell death fits the report. Programmed cell death involves a biochemical
    pathway. Assembly of matrix constituents would require a more specific observation
    than their production.
  snapshot_sha256: 018a7ef0a5bd1c0767abc3d71b413264a25be7579533daf5349f739cd9a122cd
- evidence_id: taxonomy
  kind: database
  reference: obo:ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: NCBITaxon:5341 and NCBITaxon:194680
  accessed_at: '2026-12-27T17:05:15Z'
  support: supports
  summary: The two names resolve to different fungal species. The new interpretation
    belongs only to Agaricus bisporus.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261226T204512Z-agaricus-cord-matrix/review.yaml
  locator: Earlier review of matrix cohesion
  accessed_at: '2026-12-27T17:05:15Z'
  support: context_only
  summary: The original physical edge links the action of the matrix to the appearance
    of small cord tissue. Its driver and primary citation remain unchanged.
  snapshot_sha256: c8b65b1e1c75aa857dc53b825d4e6e71edf26c2fcfce3b454b54cbd94ff13c82
assessments:
- assessment_id: scope
  area: scope
  topic: Which phase of cord development does the graph describe?
  outcome: supported
  summary: The authors describe early tissue among vegetative filaments and contrast
    it with subsequent maintenance by differentiated cells. The graph concerns the
    first phase.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - record
  - early
  - later
- assessment_id: part
  area: graph
  topic: What role does the article assign to cell death?
  outcome: supported
  summary: The authors treat cell death as part of initial production of matrix. The
    part-of edge leaves necessity and sufficiency unresolved. No direct release of
    adhesive by a particular dying cell is asserted.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - record
  - early
- assessment_id: binding
  area: graph
  topic: What physically binds the filaments?
  outcome: supported
  summary: The authors identify a semifluid material between the filaments. Its first
    production supplies the material for cohesion. The cause of binding remains the
    physical action of the matrix.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - early
  - record
  - prior
- assessment_id: terms
  area: consistency
  topic: Which process can be named precisely?
  outcome: supported
  summary: The proposed similarity to programmed death cannot identify a signaling
    pathway. Cell death has a broader meaning. The description of matrix production
    leaves the arrangement of its constituents open.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - early
  - later
  - ontology
- assessment_id: scale
  area: evidence
  topic: Does colony imaging locate the origin of the material?
  outcome: supported
  summary: A wider cord covers more area. An increase in coverage does not identify
    a new cord or locate the first contact of two hyphae. The colony and tissue studies
    need not share a strain.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - colony
  - early
  - front
  - taxonomy
- assessment_id: boundary
  area: provenance
  topic: Do the adjacent observations explain this material?
  outcome: supported
  summary: The observation of aerial emergence concerns another species. Tip force
    in an existing rhizomorph concerns a different structure. Neither explains production
    of the first matrix in the white button mushroom.
  target_ids:
  - traitmech:000669
  evidence_ids:
  - aerial
  - tip
  - taxonomy
findings: []
actions: []
links:
- research/fungal_mycelial_cord_formation-initial-matrix-sources-2026-12-27.json
- research/fungal_mycelial_cord_formation-initial-matrix-research-2026-12-27.md
- history/records/fungal_mycelial_cord_formation/2026-12-27T165908Z-codex-ebf7d1.yaml
- research/fungal_mycelial_cord_formation-cohesion-sources-2026-12-26.json
- research/fungal_mycelial_cord_formation-cohesion-research-2026-12-26.md
- research/fungal_mycelial_cord_formation-assembly-sources-2026-12-26.json
- research/fungal_rhizomorph_formation-field-sources-2026-12-26.json
- data/traits/upper/phenotype.yaml
- data/traits/morphology/fungal_rhizomorph_formation.yaml
- reviews/structured/20261226T204512Z-agaricus-cord-matrix/review.yaml
- reviews/structured/20261226T135114Z-fungal-cord-assembly/review.yaml
- reviews/structured/20261226T073510Z-fungal-cord-cohesion/review.yaml
limitations:
- The initial matrix observation comes from one publisher abstract. Its histology
  and figures were not available in the material reviewed. The source describes a
  role for cell death without demonstrating necessity, the fate of individual cells
  or a specific pathway.
- The proposed contribution of differentiated cells at a later stage does not establish
  how the first matrix appears. The position of the first contact relative to the
  advancing front and the identity of the adhesive remain unresolved.
- The imaging and tissue accounts concern the same species. They do not identify a
  common strain or follow the same cord. The rhizomorph comparison concerns the distinction
  between an existing apex and a newly forming structure.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- fungi
- mycelial-cords
```
