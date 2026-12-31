# What evidence links Geotrichum growth to oxygen?

- Review: 20261226T193732Z-geotrichum-attribution
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T19:27:16Z
- Finished UTC: 2026-12-26T19:37:32Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Geotrichum candidum resolves to a species. The later statement about aerotropism cites the 1973 observation. Local counts of emergence and germination across the layer measure different populations. The cause of turning remains open.

## Scope And Provenance

Check the species name and the basis of the oxygen attribution in Robinson (1973) and its later citation.

Selection: The prior review left the identity and causal interpretation open. An archived taxonomy snapshot now supports a species-level check.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ccb237d3a7bb4f415a72c0269a4f62ec02d5ea33.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000601 | data/traits/physiology/aerotropism.yaml | maintained | aerotropism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000601 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000601 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000601 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000601 | The incremental audit reused the checked inventory. The reviewed record introduces no protein or accession. |
| ground nodes | passed | True | traitmech:000601 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000601 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000601 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000601 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000601 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000601 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000601 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000601 | The dashboard reflects the new curation timestamp and 963 records with graphs. |
| focused tests | passed | True | traitmech:000601 | All 350 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations, rendered pages and the aerotropism writer. |
| history recheck | passed | True | traitmech:000601 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000601 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000601 | The structural canonical example audit passed with live resolution disabled. The historical name was checked separately against a local taxonomy snapshot. |
| discussion and provenance tests | passed | True | traitmech:000601 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000601 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The definition, hierarchy and supporting quotations are unchanged. |
| source check | passed | True | traitmech:000601 | Verified both article identities, matched three passages, checked the species and genus against the local ontology and compared Table 1 with the earlier transcription. |
| product comparison | passed | True | traitmech:000601 | The page and discussion index agree with the YAML. The priority data and graph audit remain unchanged. |
| qc | passed | True | traitmech:000601 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000601 | The 112 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What would establish this phenotype?

identity: supported. Targets: traitmech:000601.

The growth response must depend on a spatial oxygen difference. Emergence at one end, subsequent turning and general capacity to germinate are distinct observations.

### How precisely can the organism be identified?

evidence: supported. Targets: traitmech:000601.

The name is a species label in the archived taxonomy. The material cannot be traced to a strain accession from that match. The records of orientation leave the cue unresolved.

### Can the germination rate and the emergence proportions be combined?

scope: supported. Targets: traitmech:000601.

They refer to different populations. The selected spores have a restricted position and orientation, whereas the germination rate covers the layer. Neither comparison measures the frequency of turning.

### Does the later paper provide an independent observation in Geotrichum?

evidence: supported. Targets: traitmech:000601.

Its stronger wording refers to the same study. It cannot turn the earlier hypothesis into direct evidence of the oxygen gradient.

### Which observation identifies the directional cue?

graph: unknown. Targets: traitmech:000601.

The proposed gradient would be consistent with growth toward the opening. The evidence checked here cannot distinguish that explanation from the alternatives or identify the cause of bending.

## Findings

### cue: The directional cue for the historical response remains unresolved

major / open / confirmed; issue key: aerotropism-oxygen-direction-molecular-gap.

A species name and repeated citation establish the attribution. The local geometry does not isolate the oxygen signal or establish a physical or molecular cause of reorientation.

## Recommended Actions And Acceptance Checks

### review-cue

Review direct primary evidence linking an oxygen gradient to a directional response in the named organism.

- Distinguish initial polarity from later bending and assess the sampling frame of each measure.
- Require causal evidence in the relevant taxon for each proposed graph link. Verify protein or physical evidence under the applicable scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/aerotropism.yaml; Definition and open evidence discussion | supports | The record requires a directional growth response to a spatial oxygen gradient. The attribution in the historical paper is now qualified explicitly. |
| parent | data/traits/physiology/chemotropism.yaml; Definition of chemotropism | supports | An oxygen-specific explanation must identify the stimulus behind a change in growth direction. |
| previous | reviews/structured/20261226T142308Z-aerotropism-emergence-and-turning/review.yaml; Prior finding and evidence limits | context_only | The earlier review distinguished emergence from later turning and left an identifier for the fungus unresolved. |
| manifest | research/aerotropism-orientation-sources-2026-12-26.json; Source entries for Robinson and Aoki | supports | Both article files match the earlier source inventory. |
| summary | DOI:10.1111/j.1469-8137.1973.tb02113.x; Page 1349, Summary | supports | Robinson offers a possible explanation involving oxygen for responses previously attributed to other compounds. |
| name | DOI:10.1111/j.1469-8137.1973.tb02113.x; Page 1350, opening of Materials and Methods | supports | Robinson identifies the culture by species name. The passage gives no culture collection number. |
| geometry | DOI:10.1111/j.1469-8137.1973.tb02113.x; Pages 1351–1352, Figure 2 and Table 1 | supports | The sample includes radial and tangential spores near the opening. The near end and the two near corners represent different sites. The third and fifth rows differ by 37 and 48 percentage points respectively. |
| whole | DOI:10.1111/j.1469-8137.1973.tb02113.x; Page 1354, text above and below Figure 3 | supports | One germination proportion applies to uncovered material. Another concerns the whole test layer. Neither is a count of spore orientation in the ring. |
| profile | DOI:10.1111/j.1469-8137.1973.tb02113.x; Page 1354, Figure 3 and caption | supports | The author presents the spatial profile and the path from unequal respiration to polarized growth as a hypothesis. |
| citation | DOI:10.1007/BF02464003; Page 237, discussion of Robinson (1973) | context_only | Aoki and colleagues characterize the Geotrichum response as positive aerotropism. They attribute it to Robinson. This is evidence of their interpretation only. |
| taxonomy | http://purl.obolibrary.org/obo/ncbitaxon/2026-07-12/ncbitaxon.owl; NCBITaxon:1173061 and NCBITaxon:43987 | supports | The species label matches Geotrichum candidum exactly. The genus is Geotrichum. Galactomyces candidus is a related synonym in this snapshot. This check does not identify a particular stock. |
| search | Local aerotropism and species name search; Archived worktree text and additional local literature objects | unknown | The search located the retrospective account. The reviewed material does not independently establish a causal oxygen profile for the historical Geotrichum culture. |

## Limits And Additional Notes

- The 1973 paper names the fungus. The species label does not identify its stock culture.
- The two groups in Table 1 differ in geometry and use different definitions of emergence toward the opening. The whole-layer germination percentage cannot supply their local denominators.
- Aoki et al. cite the Robinson observation. Their description cannot add an independent observation of Geotrichum. The review of that paper here is limited to this attribution.
- The local archive lacks complete coverage. This comparison does not rule out evidence in other publications.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T193732Z-geotrichum-attribution
kind: record
repository: CultureBotAI/TraitMech
title: What evidence links Geotrichum growth to oxygen?
started_at: '2026-12-26T19:27:16Z'
finished_at: '2026-12-26T19:37:32Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original scan, the citation on page
    237 of the later paper, the archived taxonomy, and the regenerated discussion
    and page.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Geotrichum candidum resolves to a species. The later statement about aerotropism
  cites the 1973 observation. Local counts of emergence and germination across the
  layer measure different populations. The cause of turning remains open.
scope:
  description: Check the species name and the basis of the oxygen attribution in Robinson
    (1973) and its later citation.
  selection: The prior review left the identity and causal interpretation open. An
    archived taxonomy snapshot now supports a species-level check.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000601
  exclusions:
  - target: Other organisms and attribution of a specific strain
    reason: The historical species name does not resolve the stock. The comparison
      in the later article concerns its citation of Robinson.
  - target: New interpretation of other experimental systems
    reason: This assessment is limited to the historical Geotrichum claim and earlier
      evidence remains qualified.
source:
  git_revision: ccb237d3a7bb4f415a72c0269a4f62ec02d5ea33
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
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
    sha256: a4dad101f9b2e05ac01c573fb291dae8e6dd4a90f8c780b08a958bb6256186e4
    role: context
  - path: app/dashboard/priority.json
    sha256: 5271217db4faf88e8e8cf353f00eab150dbc3a06c4ed61797ef153194b8461b4
    role: context
  - path: app/discussions/data.js
    sha256: 45a0fb35c7f6b7a43e0208bbc069c4ae4fe8e71283165c4e078bb08843f0aed2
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
    sha256: ceb8bcd64f0ac3630867a569536394ff4daf74da699c4040c2e41e83cf97cfda
    role: context
  - path: data/traits/physiology/aerotropism.yaml
    sha256: 26e788070748e7d51be470d8f0a4dcb3c722bc29e6736706015a1e6458d9a788
    role: target
  - path: data/traits/physiology/chemotropism.yaml
    sha256: d46e47b9ddf101e0270fc5d1262641bb22eec5c89b204a231c5d34740fb7db8a
    role: context
  - path: data/traits/physiology/rheotropism.yaml
    sha256: af7dc5cf1d8ca0e5435f3f415e2a8acd7e5d27ad297e405c2b5ba855bf8da6df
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
  - path: history/records/aerotropism/2026-10-04T173758Z-codex-bc6cda.yaml
    sha256: 3dbda15462f784120e88ead2a0fabffda629f4a827743504dafe96b5056fe0c7
    role: context
  - path: history/records/aerotropism/2026-10-04T174444Z-codex-d4063c.yaml
    sha256: 2b729d7f431fb418a8cf0727f3e91765e50fb2a86836f9324e2ac81ad72abbb4
    role: context
  - path: history/records/aerotropism/2026-10-04T180339Z-codex-a40156.yaml
    sha256: ded432253fd8cccb4043116ca88771615aedc42058a7fb3965b5851590e5a3a4
    role: context
  - path: history/records/aerotropism/2026-10-04T183005Z-codex-a94090.yaml
    sha256: 59581f05633612f1e85574796596626b0a94d36984d7e38319712288192fcb51
    role: context
  - path: history/records/aerotropism/2026-12-15T014434Z-codex-53d4d7.yaml
    sha256: 93f7fabf530f6533dc57845dc50e9b75d090bdcdccde3dab80b8f4a339312b45
    role: context
  - path: history/records/aerotropism/2026-12-26T141734Z-codex-e05772.yaml
    sha256: a93b1e6df0b046b7446e15196de463487a5039c1a35cad29e5b12d8f1aa7cc4d
    role: context
  - path: history/records/aerotropism/2026-12-26T193039Z-codex-f78e81.yaml
    sha256: a15a2d95dc0cd74c8bf904d9908eb6f996c1cfb41e0242d3e1bce752ef07846f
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
    sha256: a114a7c5b9bd67f6341eb39d3a5110fbbda8836ac12068c2b1da31a02a289b4f
    role: context
  - path: pages/category/ecology.html
    sha256: cef7b42590c8ef3ed9b86ae998984df47dd7857c5acfed38465ca04bbaf521eb
    role: context
  - path: pages/category/environment.html
    sha256: 82fb242cbaec5d51431cf984dcbcc2897631c55fa59b676ab5c07b16a749ced4
    role: context
  - path: pages/category/genomics.html
    sha256: 1b14f8f4312c96c9a4e4de6074bdc30d088ad004c416d49fa834b083156761d4
    role: context
  - path: pages/category/metabolism.html
    sha256: de217b4a9bd10753941bd8d74e75e3f638f7ea5192e6eee2d90227fe411fb8b1
    role: context
  - path: pages/category/morphology.html
    sha256: 7bfcc8da7d9b90fb9e0e7b943b3a6a39a0efb403d355f7e95243fc26ea46a2c4
    role: context
  - path: pages/category/observation.html
    sha256: 29ffcb3880230829dbe518174d2df81d1b7ec3bf6409a3b0aa91ce5cbe2ae6f2
    role: context
  - path: pages/category/other.html
    sha256: 033878a3d372f4ee8cbaa5cfd7087b65b4df4ae683a686c5399721f82bb402a0
    role: context
  - path: pages/category/physiology.html
    sha256: 05bfea165abd4d7e348b07c1c3e067e6f4d69fde47c67fcefa93b4a25a9c5b38
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 3a4f50601e8c2ddc71969cca36121721aec773f5d2575fed1d40697dbe858708
    role: context
  - path: pages/category/upper.html
    sha256: 7d4a163e6eb14961f6843d077f1c9f8969f52695bf34d71eb0b3f2e0aac725db
    role: context
  - path: pages/data/traits.json
    sha256: ea6a8cc1a9050ec44f0bcc85aebe56e2e1dd7f3ca23acfc77ce22ab37a1a79cc
    role: context
  - path: pages/graph.html
    sha256: 61b6c55e3b2f3bfd3c8be83754e362b7f7dd62976a49237d2b3dff427e09f581
    role: context
  - path: pages/index.html
    sha256: 247856dce3b03cd15d35a92b0e823ee44c52ab5ad52bc0b427f5dd136981f3d9
    role: context
  - path: pages/map.html
    sha256: 8ee543c38b1ed74024ab6a09e5971961fd02b3943db86101ab9475c8be75653e
    role: context
  - path: pages/sequence-map.html
    sha256: 0bb44cacb40f91f396b76a4e17f48c33e6b3c4e962d5a6a5090aef6f93d40c47
    role: context
  - path: pages/traits/physiology/aerotropism.html
    sha256: feb7b169118c490a08679b58acb23a3eadbc979869e5c007c5f9b36582075faa
    role: context
  - path: pages/umap.html
    sha256: 4ce168a56c2686e10c7ffaa5833b99228ad8d93d18b86693e77c33fd21e394c6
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
  - path: reports/proposal_citation_audit.tsv
    sha256: ec26c3c3c32a3b004a52235547066e8815e2d5748645458ad6920e579b0ec672
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/aerotropism-attribution-research-2026-12-26.md
    sha256: 18dcc113d14e4510b0fed3897e76f7ccf6c0cbc69de93c9753216606cdf7d0fd
    role: context
  - path: research/aerotropism-attribution-sources-2026-12-26.json
    sha256: 432e8b9b26ab65cc6f414bb51bf7e41ddb1603d033376d95b9d4bb56c1770206
    role: context
  - path: research/aerotropism-causal-research-2026-12-15.md
    sha256: e34a5588e0298842137895c229e6e24d3453ba599d6eb84f6e2c7e0773b95783
    role: context
  - path: research/aerotropism-causal-sources-2026-12-15.json
    sha256: d81232fbdf2cf251049533ae78ab7054c0ea1872e8b8766593a8c82e6a5dad98
    role: context
  - path: research/aerotropism-orientation-research-2026-12-26.md
    sha256: ef1b5b97dceacacf7fba5894808fcb4e9aa75034520b3101985eb8d979c9afdc
    role: context
  - path: research/aerotropism-orientation-sources-2026-12-26.json
    sha256: 6c0bf2b774fcf0a0d437108d3719b38282a2d7b5dc5efc3df146ea19ab3cbda7
    role: context
  - path: reviews/structured/20261215T020521Z-aerotropism-primary-evidence-and-molecular-gap/review.md
    sha256: 07b08a44d8ca4a42c0b452084ab01f7d037a34a34572676734764a66d85d5805
    role: context
  - path: reviews/structured/20261215T020521Z-aerotropism-primary-evidence-and-molecular-gap/review.yaml
    sha256: 74d7711cf6d738aa06511c326b593f63203d1a72b4ea2c293b5313a1258bcfa7
    role: context
  - path: reviews/structured/20261226T142308Z-aerotropism-emergence-and-turning/review.md
    sha256: 22d4788ae9283731fd4d9953da5df363407722c227bd14c78c32036c0237138c
    role: context
  - path: reviews/structured/20261226T142308Z-aerotropism-emergence-and-turning/review.yaml
    sha256: 2b972542258a13f3309a57f366eca90cf9d313bb07d5bc25062688fa91310b76
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_aerotropism_trait.py
    sha256: 65a3a7a7ca3c039c05b5d7653a5d13e3f066c79f7ef3e4e8d3a7d349aadde1b3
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
  - path: tests/test_add_aerotropism_trait.py
    sha256: 9b2db771a3254cbc4bc9f4d14312ae55b12d2c00332d6f519029d89fbdb05436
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
  path: data/traits/physiology/aerotropism.yaml
  target_id: traitmech:000601
  label: aerotropism
  ownership_note: Check the historical fungal name, provenance of the material and
    evidence for directional growth in the oxygen study. Keep physical observations
    distinct from the proposed mechanism.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The reviewed record
    introduces no protein or accession.
  target_ids:
  - traitmech:000601
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000601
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
  - traitmech:000601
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
  - traitmech:000601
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
  - traitmech:000601
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 350 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations, rendered pages and the aerotropism writer.
  target_ids:
  - traitmech:000601
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_aerotropism_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000601
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000601
  command: just validate-strict data/traits/physiology/aerotropism.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The historical name was checked separately against a local taxonomy snapshot.
  target_ids:
  - traitmech:000601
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
  - traitmech:000601
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The definition,
    hierarchy and supporting quotations are unchanged.
  target_ids:
  - traitmech:000601
  command: .venv/bin/python .temp/causal-20261210/aerotropism-species-m5-v1708/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified both article identities, matched three passages, checked the species
    and genus against the local ontology and compared Table 1 with the earlier transcription.
  target_ids:
  - traitmech:000601
  command: .venv/bin/python .temp/causal-20261210/aerotropism-species-m5-v1708/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The page and discussion index agree with the YAML. The priority data and
    graph audit remain unchanged.
  target_ids:
  - traitmech:000601
  command: .venv/bin/python .temp/causal-20261210/aerotropism-species-m5-v1708/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000601
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 112 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000601
  command: .venv/bin/python .temp/causal-20261210/aerotropism-species-m5-v1708/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/aerotropism.yaml
  locator: Definition and open evidence discussion
  accessed_at: '2026-12-26T19:37:32Z'
  support: supports
  summary: The record requires a directional growth response to a spatial oxygen gradient.
    The attribution in the historical paper is now qualified explicitly.
  snapshot_sha256: 26e788070748e7d51be470d8f0a4dcb3c722bc29e6736706015a1e6458d9a788
- evidence_id: parent
  kind: record_content
  reference: data/traits/physiology/chemotropism.yaml
  locator: Definition of chemotropism
  accessed_at: '2026-12-26T19:37:32Z'
  support: supports
  summary: An oxygen-specific explanation must identify the stimulus behind a change
    in growth direction.
  snapshot_sha256: d46e47b9ddf101e0270fc5d1262641bb22eec5c89b204a231c5d34740fb7db8a
- evidence_id: previous
  kind: record_content
  reference: reviews/structured/20261226T142308Z-aerotropism-emergence-and-turning/review.yaml
  locator: Prior finding and evidence limits
  accessed_at: '2026-12-26T19:37:32Z'
  support: context_only
  summary: The earlier review distinguished emergence from later turning and left
    an identifier for the fungus unresolved.
  snapshot_sha256: 2b972542258a13f3309a57f366eca90cf9d313bb07d5bc25062688fa91310b76
- evidence_id: manifest
  kind: record_content
  reference: research/aerotropism-orientation-sources-2026-12-26.json
  locator: Source entries for Robinson and Aoki
  accessed_at: '2026-12-26T19:37:32Z'
  support: supports
  summary: Both article files match the earlier source inventory.
  snapshot_sha256: 6c0bf2b774fcf0a0d437108d3719b38282a2d7b5dc5efc3df146ea19ab3cbda7
- evidence_id: summary
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Page 1349, Summary
  accessed_at: '2026-12-26T19:37:32Z'
  support: supports
  summary: Robinson offers a possible explanation involving oxygen for responses previously
    attributed to other compounds.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: name
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Page 1350, opening of Materials and Methods
  accessed_at: '2026-12-26T19:37:32Z'
  support: supports
  summary: Robinson identifies the culture by species name. The passage gives no culture
    collection number.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: geometry
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Pages 1351–1352, Figure 2 and Table 1
  accessed_at: '2026-12-26T19:37:32Z'
  support: supports
  summary: The sample includes radial and tangential spores near the opening. The
    near end and the two near corners represent different sites. The third and fifth
    rows differ by 37 and 48 percentage points respectively.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: whole
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Page 1354, text above and below Figure 3
  accessed_at: '2026-12-26T19:37:32Z'
  support: supports
  summary: One germination proportion applies to uncovered material. Another concerns
    the whole test layer. Neither is a count of spore orientation in the ring.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: profile
  kind: primary_source
  reference: DOI:10.1111/j.1469-8137.1973.tb02113.x
  locator: Page 1354, Figure 3 and caption
  accessed_at: '2026-12-26T19:37:32Z'
  support: supports
  summary: The author presents the spatial profile and the path from unequal respiration
    to polarized growth as a hypothesis.
  snapshot_sha256: 1aa384048e3fb35600345e7c0273d4bca9196c12355b9ab6f8084fd3b43d7b8f
- evidence_id: citation
  kind: primary_source
  reference: DOI:10.1007/BF02464003
  locator: Page 237, discussion of Robinson (1973)
  accessed_at: '2026-12-26T19:37:32Z'
  support: context_only
  summary: Aoki and colleagues characterize the Geotrichum response as positive aerotropism.
    They attribute it to Robinson. This is evidence of their interpretation only.
  snapshot_sha256: 99840d4ccf077ad7d788c0c6bdbc0327297ab9a7537ba6b5e80e018ae6219b89
- evidence_id: taxonomy
  kind: database
  reference: http://purl.obolibrary.org/obo/ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: NCBITaxon:1173061 and NCBITaxon:43987
  accessed_at: '2026-12-26T19:37:32Z'
  support: supports
  summary: The species label matches Geotrichum candidum exactly. The genus is Geotrichum.
    Galactomyces candidus is a related synonym in this snapshot. This check does not
    identify a particular stock.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: search
  kind: search
  reference: Local aerotropism and species name search
  locator: Archived worktree text and additional local literature objects
  accessed_at: '2026-12-26T19:37:32Z'
  support: unknown
  summary: The search located the retrospective account. The reviewed material does
    not independently establish a causal oxygen profile for the historical Geotrichum
    culture.
  snapshot_sha256: 518efbc82cd2e16db7a1e1935dcb02ebca69c5608ff4a1a78cda020be180c5f7
  search_scope: Searched 4,966 archived text extractions including ignored files and
    1,486 additional catalog objects using growth terminology, source identifiers
    and taxonomic names. Some text layers are incomplete. Binary files, inaccessible
    text, size limits and absent local objects limit coverage. The existing Robinson
    scan was read separately.
assessments:
- assessment_id: identity
  area: identity
  topic: What would establish this phenotype?
  outcome: supported
  summary: The growth response must depend on a spatial oxygen difference. Emergence
    at one end, subsequent turning and general capacity to germinate are distinct
    observations.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - record
  - parent
  - geometry
- assessment_id: organism
  area: evidence
  topic: How precisely can the organism be identified?
  outcome: supported
  summary: The name is a species label in the archived taxonomy. The material cannot
    be traced to a strain accession from that match. The records of orientation leave
    the cue unresolved.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - name
  - taxonomy
  - previous
- assessment_id: sample
  area: scope
  topic: Can the germination rate and the emergence proportions be combined?
  outcome: supported
  summary: They refer to different populations. The selected spores have a restricted
    position and orientation, whereas the germination rate covers the layer. Neither
    comparison measures the frequency of turning.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - geometry
  - whole
- assessment_id: reference
  area: evidence
  topic: Does the later paper provide an independent observation in Geotrichum?
  outcome: supported
  summary: Its stronger wording refers to the same study. It cannot turn the earlier
    hypothesis into direct evidence of the oxygen gradient.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - citation
  - summary
  - manifest
- assessment_id: mechanism
  area: graph
  topic: Which observation identifies the directional cue?
  outcome: unknown
  summary: The proposed gradient would be consistent with growth toward the opening.
    The evidence checked here cannot distinguish that explanation from the alternatives
    or identify the cause of bending.
  target_ids:
  - traitmech:000601
  evidence_ids:
  - summary
  - profile
  - search
  - record
findings:
- finding_id: cue
  issue_key: aerotropism-oxygen-direction-molecular-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The directional cue for the historical response remains unresolved
  description: A species name and repeated citation establish the attribution. The
    local geometry does not isolate the oxygen signal or establish a physical or molecular
    cause of reorientation.
  target_ids:
  - traitmech:000601
  field_paths:
  - causal_graphs
  - discussions#aerotropism-controls-and-native-mechanism
  evidence_ids:
  - summary
  - geometry
  - whole
  - profile
  - citation
  - taxonomy
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/aerotropism.yaml
    role: authoritative trait record
actions:
- action_id: review-cue
  description: Review direct primary evidence linking an oxygen gradient to a directional
    response in the named organism.
  finding_ids:
  - cue
  target_ids:
  - traitmech:000601
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/aerotropism.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish initial polarity from later bending and assess the sampling frame
    of each measure.
  - Require causal evidence in the relevant taxon for each proposed graph link. Verify
    protein or physical evidence under the applicable scope.
links:
- research/aerotropism-attribution-sources-2026-12-26.json
- research/aerotropism-attribution-research-2026-12-26.md
- history/records/aerotropism/2026-12-26T193039Z-codex-f78e81.yaml
- research/aerotropism-causal-sources-2026-12-15.json
- research/aerotropism-orientation-sources-2026-12-26.json
- reviews/structured/20261226T142308Z-aerotropism-emergence-and-turning/review.yaml
- data/traits/physiology/chemotropism.yaml
limitations:
- The 1973 paper names the fungus. The species label does not identify its stock culture.
- The two groups in Table 1 differ in geometry and use different definitions of emergence
  toward the opening. The whole-layer germination percentage cannot supply their local
  denominators.
- Aoki et al. cite the Robinson observation. Their description cannot add an independent
  observation of Geotrichum. The review of that paper here is limited to this attribution.
- The local archive lacks complete coverage. This comparison does not rule out evidence
  in other publications.
tags:
- microbiology
- aerotropism
- fungi
```
