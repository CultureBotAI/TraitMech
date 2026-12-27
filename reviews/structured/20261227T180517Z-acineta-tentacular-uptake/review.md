# What enters the feeding tentacle of Acineta tuberosa?

- Review: 20261227T180517Z-acineta-tentacular-uptake
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T17:56:53Z
- Finished UTC: 2026-12-27T18:05:17Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Bardele and Grell describe prey cytoplasm flowing into a tentacle of Acineta tuberosa. The example meets the local definition of myzocytosis. Their proposed membrane lining leaves the force behind transfer unresolved. Contact with the peduncle in Oxytoxum can precede escape as well as feeding.

## Scope And Provenance

Check the added ciliate example and distinguish attachment, conduit formation and inward movement.

Selection: The prior review left the cause of inward transfer unresolved. A ciliate paper previously cited for haptocyst attachment separately describes prey cytoplasm moving through a tentacle.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 600b1d2d3ee0c96d5ce2a26931615e10c7ff3735.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000631 | data/traits/physiology/myzocytosis.yaml | maintained | myzocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000631 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000631 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000631 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000631 | The UniProt audit reported no findings for 637 uses. |
| ground nodes | passed | True | traitmech:000631 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000631 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000631 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000631 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000631 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000631 | The open discussion distinguishes attachment from inward movement of prey material. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000631 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000631 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000631 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000631 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000631 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000631 | All 431 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000631 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000631 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000631 | All 976 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000631 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000631 | The trial passed. The validator rejected a missing source reference and an invalid support value. |
| source check | passed | True | traitmech:000631 | All six new excerpts matched three publications. The English and German summaries refer to one publication. |
| rendered | passed | True | traitmech:000631 | The direct observation, comparison, citation and discussion appear on the trait page. Both examples appear on the page. The other 1,129 records are unchanged. |
| taxonomy | passed | True | traitmech:000631 | All 976 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000631 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000631 | All 130 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000631 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000631 | Both versions give the same 20 recommendations for pH and salinity traits. Only the example count on the myzocytosis row changed. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Why include a paper that calls the process sucking?

identity: supported. Targets: traitmech:000631.

The account describes prey cytoplasm entering through a tentacle. That combination meets the operational definition. A report of attachment alone would not.

### How specific is the taxon assignment?

grounding: supported. Targets: traitmech:000631.

The publisher names a species. NCBI Taxonomy places it in the ciliate genus Acineta. The summaries give no particular strain or collection.

### Are the English and German accounts independent?

provenance: supported. Targets: traitmech:000631.

They occur in the same article. The proposed role of a lining and the description of inflow are different claims in this single study.

### Does the canal provide the same kind of evidence as the lining?

evidence: supported. Targets: traitmech:000631.

The canal surrounds the emerging dinoflagellate peduncle. The membrane described in the ciliate lies inside the tentacle. An inference about one cannot be transferred to the other.

### Is the point of contact diagnostic?

consistency: supported. Targets: traitmech:000631.

Some cryptophytes escape. The same dinoflagellate can engulf other algae at the peduncle site. The observed passage of prey contents is more informative than the contact site.

### What drives inward transfer?

graph: unknown. Targets: traitmech:000631.

The article describes a possible boundary for the moving material. It gives no causal test of the force. A current that brings prey to a different grazer cannot supply the missing evidence.

## Findings

### transfer: The cause of inward movement through the feeding connection remains open

major / open / confirmed; issue key: myzocytosis-native-feeding-mechanism.

The ciliate account identifies incoming material and proposes a role for its membrane lining. The dinoflagellate observations show approach and passage. Neither identifies a driver of inward transfer after attachment.

## Recommended Actions And Acceptance Checks

### check-transfer

Check the cause of inward movement in a named grazer. Keep the ciliate tentacle separate from the dinoflagellate peduncle.

- Establish the feeding route and the time of movement in the same grazer.
- Distinguish delivery of prey to the grazer and deformation of material in transit from the cause of inward movement.
- If a lining is implicated, check whether its timing and effect on flow were observed independently of attachment. Distinguish a functional conduit from the source of motion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/myzocytosis.yaml; Definition, four sources, two examples and transfer discussion | supports | The definition concerns aspiration of prey contents through a local connection. The new example distinguishes incoming cytoplasm from attachment at the tentacle tip. |
| contact | DOI:10.1007/BF00331480; English and German summaries, points 1 and 2 | supports | Both summaries identify Acineta tuberosa. The German text attributes first contact to haptocysts. The English text describes attachment of the tentacle to the prey. |
| inflow | DOI:10.1007/BF00331480; English Summary, point 3 | supports | The authors describe a thin membrane forming inside the tentacle during inflow of prey cytoplasm. This specifies the material that enters the feeding cell. |
| lining | DOI:10.1007/BF00331480; Zusammenfassung, point 3, compared with point 3 in English | supports | The authors propose that a membrane makes the inner tube functional. Formation during inflow leaves the order of onset open. The two versions are one source. |
| encounter | DOI:10.1111/jeu.13050; Feeding observations and discussion of cryptophyte prey | supports | A current created by the transverse flagellum carries prey toward the feeding site. Cryptophytes sometimes escape after contact. Arrival alone is insufficient for ingestion. |
| route | DOI:10.1111/jeu.13050; Passage through the peduncle and discussion of phagocytosis | supports | Cryptophyte plastids deform in transit. The same species can engulf other prey at the same site. Material in transit distinguishes the two accounts. |
| stocks | DOI:10.1111/jeu.13050; Maintenance cultures | supports | Cooney et al. assign imaging to SPMC98 and molecular data to SPMC100. A sequence from one isolate cannot be assumed to explain the behavior of the other. |
| canal | DOI:10.1038/s41598-024-56848-y; Results on feeding and Figure 1 caption for K-AC-E10 | supports | The peduncle extends through a sulcal canal. Food passes through the peduncle. The authors distinguish the two structures in text. This comparison did not include the movie. |
| taxonomy | obo:ncbitaxon/2026-07-12/ncbitaxon.owl; NCBITaxon:692520 and NCBITaxon:160603 and their ancestors up to Alveolata | supports | The taxon check resolves Acineta tuberosa under Suctoria and Oxytoxum lohmannii under Dinophyceae. Amphidinium longum is a related name on the latter record. These species represent separate branches. |
| archive | research/myzocytosis-conduit-sources-2026-12-27.json; Taxonomy, source inventory and six excerpt locations | supports | The manifest distinguishes the three archived objects, the paired summaries, two dinoflagellate accounts and an inference about conduit function. |
| prior | reviews/structured/20261227T004514Z-contraction-and-peduncle-passage/review.yaml; Previous finding on transfer after contact | context_only | The earlier review separated changes in shape and microtubule arrangements from the force behind uptake. The question remains open. |

## Limits And Additional Notes

- Only the publisher summaries were available for the 1967 study. The original sample history, detailed observations and micrographs remain unverified.
- The comparison used article text and the Figure 1 caption. The supplementary images and movie were outside the present review.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T180517Z-acineta-tentacular-uptake
kind: record
repository: CultureBotAI/TraitMech
title: What enters the feeding tentacle of Acineta tuberosa?
started_at: '2026-12-27T17:56:53Z'
finished_at: '2026-12-27T18:05:17Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the two summaries of the ciliate study,
    the dinoflagellate passages and the species lineages against the edited record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Bardele and Grell describe prey cytoplasm flowing into a tentacle of Acineta
  tuberosa. The example meets the local definition of myzocytosis. Their proposed
  membrane lining leaves the force behind transfer unresolved. Contact with the peduncle
  in Oxytoxum can precede escape as well as feeding.
scope:
  description: Check the added ciliate example and distinguish attachment, conduit
    formation and inward movement.
  selection: The prior review left the cause of inward transfer unresolved. A ciliate
    paper previously cited for haptocyst attachment separately describes prey cytoplasm
    moving through a tentacle.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000631
  exclusions:
  - target: Other modes of feeding and haptocyst discharge
    reason: They help distinguish the direction of transfer and the site of contact.
      Their records are unchanged.
source:
  git_revision: 600b1d2d3ee0c96d5ce2a26931615e10c7ff3735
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
    sha256: 578f3b3d91e99c3fcfe68449f7aa01bf087019097ff6a829f0e4eb419c2b4443
    role: context
  - path: app/discussions/data.js
    sha256: 1d16620e0dcde14d78f5d724311ac0856b32be8b8e350249d404461b44fda07c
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
    sha256: d25b6c31a0e0410a2a24b5f399eb66bfc3e746ba03a512ef32efcab030682bb3
    role: context
  - path: data/traits/physiology/haptocyst_discharge.yaml
    sha256: 383b287210445fa7e77db4d9d02770800b2d6b8dd8d08289663c362a0eb49597
    role: context
  - path: data/traits/physiology/myzocytosis.yaml
    sha256: d5801516e4b91ee269dc05307207dbdc136d76014ed0bdbdba460fe4a807392d
    role: target
  - path: data/traits/physiology/pallium_feeding.yaml
    sha256: 8d2322a3e3c9582793652d59d6f16da3d93297d9c973a245ac2ff19071309e12
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: d6fda5fe85ff75d02ee50c61ab473ca9c299b186d5894908a0e5f98ea7cf6430
    role: context
  - path: data/traits/physiology/phagotrophy.yaml
    sha256: 18e485fd9bbadfd4331ae729ca7506b4e87f5bbbce1ca1e3376605616a54831a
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
  - path: history/records/myzocytosis/2026-10-06T005010Z-codex-1b70ed.yaml
    sha256: 0b5034b34755472339248b0e4e5439be324c655c7103b8fe645d1a68b80b1422
    role: context
  - path: history/records/myzocytosis/2026-12-26T155810Z-codex-867b1e.yaml
    sha256: b49adda68c75c7123179890bebfc90d976f9c498e57993405f963dc148c1dcf7
    role: context
  - path: history/records/myzocytosis/2026-12-27T003951Z-codex-81b8b6.yaml
    sha256: b1e7a667745036b2d8dcf03eb9bbe4d2da448bb949f9d11491c90b8aa3d9bd6e
    role: context
  - path: history/records/myzocytosis/2026-12-27T175914Z-codex-97f4fa.yaml
    sha256: e9b80c916a6eae17450d139cc0040d4754712011a1f31e1082449cc5a37374ba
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
    sha256: 6d6c20c00a6186a654e1117c3543aa1c3bff287f7c28208f347bdee97f465681
    role: context
  - path: pages/category/ecology.html
    sha256: c3528ab2129d82248c2c491309d2b0b1b6a281cd8cc174f85eb87cdafc696403
    role: context
  - path: pages/category/environment.html
    sha256: 9c27399181453df83329d4bdc394790e8c9ab46fb76c526fd38f0348558dd0de
    role: context
  - path: pages/category/genomics.html
    sha256: ff49aa554142ae76b32b0ca07fad029e4e75b76cd7f3de683a3de748551fc557
    role: context
  - path: pages/category/metabolism.html
    sha256: 62511f63c67c2c0930c7c7865ce4438976376c2b64f29182d40f04f65a23b2f1
    role: context
  - path: pages/category/morphology.html
    sha256: 6c198e4f226944532b8b34d90f9a973212fecae09faa32e264638179a8ceb898
    role: context
  - path: pages/category/observation.html
    sha256: 90d4bea9bbc56f2f10b3dfc08e057de70384c6ede35586dd814256c037c7a7eb
    role: context
  - path: pages/category/other.html
    sha256: 498de63c5003730c0e8bdf4f32e98bb98b242d2805019e9191079210ce6ebc94
    role: context
  - path: pages/category/physiology.html
    sha256: a6723b03c9bbe573498eb556274bc9d967b48d55af531a948a2b217077b70089
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b72bb915223366525c731389a3d48ebacd01333d073124ac76a29188ae66cedd
    role: context
  - path: pages/category/upper.html
    sha256: b91e0772513abab40474fb6c1b72b8956494f912a34816590a47c252c2813c6a
    role: context
  - path: pages/data/traits.json
    sha256: 0a7274fbcd3986a76a4df7c1d7784ec1c8c88ce49545dc788331469a306f58fe
    role: context
  - path: pages/graph.html
    sha256: e4ab34c5212683449941d5c2d541adb2e2e71605b01cf5292c5fb6c95f0de87a
    role: context
  - path: pages/index.html
    sha256: e53f36807e17221366b3cb2de586b67201549bec789e730e01ef5abfa68dec2c
    role: context
  - path: pages/map.html
    sha256: 0bee6afef162e415e28ca3b0843196bb2be8657683ae6aa4acb0d5f2a033c2b4
    role: context
  - path: pages/sequence-map.html
    sha256: 8114ee15a61f651a7b6891e96d7f30e86f7244910a29c98f512e5c3893adaa6d
    role: context
  - path: pages/traits/physiology/myzocytosis.html
    sha256: 5d8f9bc46128e8ef8e1075997385c924b6c1e48f0e446e7152f5382214211787
    role: context
  - path: pages/umap.html
    sha256: 332118435f90342d7a92b0af1f6aa11a89768a78840408e3cd0f021e40dff787
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 2d16aff7eacdb91d44716456d193fa065e6850c3146bfa572cd549efe4f93402
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 46e23791f60b1c9f935caab56fd538206074598c4bc2693ca750769fe5c996a3
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 391a69992c912d19d9f3fc872a512b1966c7bcfea1783bf2c171e22676224e16
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f245abceeb53d48eea57dda5bc89805e2268abbf5f10b8c98c703baae5476607
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 446fe9482673515406b2e0aaf45f874caa092da2b8671aadd452dfce2b556b81
    role: context
  - path: research/haptocyst_discharge-access-sources-2026-12-27.json
    sha256: 7f363f0db7ab062a26a8f5810ceba5377e213c3fc9fda08a5d357e5d8d2a36bd
    role: context
  - path: research/myzocytosis-conduit-research-2026-12-27.md
    sha256: 0c958e22ddad21ae5f6ed05d76bbecfaa3e123f2dcbc4ce53640427146e27fd5
    role: context
  - path: research/myzocytosis-conduit-sources-2026-12-27.json
    sha256: 4ee2c7913137ab06f05dd7d82091f269c89fbfaa45ebfca21a438116ef9d1bb9
    role: context
  - path: research/myzocytosis-geometry-research-2026-12-27.md
    sha256: 03174834bdace58368aefbac32c94efc441e2eb13da1473075e8c5cb59cb2e9d
    role: context
  - path: research/myzocytosis-geometry-sources-2026-12-27.json
    sha256: 89d45d48dd91fa5f245f203cd6596c7530d26581c11cfe5481efdad62040ae8d
    role: context
  - path: research/myzocytosis-mechanism-assessment-2026-12-17.json
    sha256: b4c671d3b252d8616271d2e623fc93192821fb61bec112adec6dabec4f60d9d4
    role: context
  - path: research/myzocytosis-mechanism-assessment-2026-12-17.md
    sha256: 4ff7b2641c1b0630a6bda84be1c6321134767fade88d1b6072dee6d797a91a65
    role: context
  - path: research/myzocytosis-passage-research-2026-12-26.md
    sha256: 130c53771654a5d5d6690295ec01d92e7d40831cf33884bc59358ef17bbc1946
    role: context
  - path: research/myzocytosis-passage-sources-2026-12-26.json
    sha256: 332c20b45ca9e390d54d1cd1a62454e2712ba35a80d4b1e300bb3e1039b57a9b
    role: context
  - path: research/pallium_feeding-causal-sources-2026-12-26.json
    sha256: 9a9e38a620ad6895dc5625a92d26e6989085d0211bc7b5bbf46b0abeee3af708
    role: context
  - path: reviews/structured/20261226T080804Z-oxytoxum-feeding-tube/review.md
    sha256: ce2c3fb886b801395cbda900c2c05fc5308fcaa73fcdaf53808de552ca3fe438
    role: context
  - path: reviews/structured/20261226T080804Z-oxytoxum-feeding-tube/review.yaml
    sha256: 7284295eff5e7a15e72bce508733e6b829ce901ce8f2de302317e00726a6d6d8
    role: context
  - path: reviews/structured/20261226T160419Z-peduncle-transfer-and-plastid-retention/review.md
    sha256: da76f4a850194ee6ea3a3d76c502e40e52b617c313288716ee1035d7f8238dd8
    role: context
  - path: reviews/structured/20261226T160419Z-peduncle-transfer-and-plastid-retention/review.yaml
    sha256: af624973ccd807b561affcf34aeaa688df338b8950b1f805cf2bc580e9405cf8
    role: context
  - path: reviews/structured/20261227T004514Z-contraction-and-peduncle-passage/review.md
    sha256: 51c14322498667cc1c9b769f5e6ae16d32f582730eed6c76371f8963b1ed845c
    role: context
  - path: reviews/structured/20261227T004514Z-contraction-and-peduncle-passage/review.yaml
    sha256: b7a24d0e390a125a86c88ba91bb57585d7a24320aaaf63cacc249a05a4f93c4a
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_myzocytosis_trait.py
    sha256: 764fedf8cb1123c5db31a849169b462efe7117495666912f77800d6309f28f59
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_haptocyst_discharge_trait.py
    sha256: 735e222166e40c6dc37ba483be5b90043391aa8f69a52ee4414a50c75c0330c1
    role: context
  - path: tests/test_add_myzocytosis_trait.py
    sha256: a2840515d12cef53bf66784b77c78fd4fb0025fb39b49468f51165c5d43dcb0a
    role: context
  - path: tests/test_add_pallium_feeding_trait.py
    sha256: 2d94a808fbbebce75f0a640a29721626f359596d96fb9a3ad40c834b86019db3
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
  target_id: traitmech:000631
  path: data/traits/physiology/myzocytosis.yaml
  label: myzocytosis
  ownership_note: Check the transfer of prey cytoplasm in Acineta tuberosa against
    the operational definition of myzocytosis. Distinguish first contact, formation
    of a conduit and the cause of inflow. Compare the two Oxytoxum accounts without
    transferring mechanics across species.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 637 uses.
  target_ids:
  - traitmech:000631
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The open discussion distinguishes attachment from inward movement of prey
    material. All 1,073 other discussions are unchanged.
  target_ids:
  - traitmech:000631
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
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
  - traitmech:000631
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
  - traitmech:000631
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000631
  command: just validate data/traits/physiology/myzocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000631
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 431 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000631
  command: uv run --offline pytest -q --tb=short tests/test_add_myzocytosis_trait.py
    tests/test_add_pallium_feeding_trait.py tests/test_add_haptocyst_discharge_trait.py
    tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py
    tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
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
  - traitmech:000631
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000631
  command: just validate-strict data/traits/physiology/myzocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 976 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000631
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
  - traitmech:000631
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected a missing source reference and
    an invalid support value.
  target_ids:
  - traitmech:000631
  command: Validate a trial record and check two invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All six new excerpts matched three publications. The English and German
    summaries refer to one publication.
  target_ids:
  - traitmech:000631
  command: Compare the publisher summaries, article text and captions with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The direct observation, comparison, citation and discussion appear on the
    trait page. Both examples appear on the page. The other 1,129 records are unchanged.
  target_ids:
  - traitmech:000631
  command: Compare the rendered evidence and discussion with the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 976 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000631
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000631
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 130 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000631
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
  - traitmech:000631
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the example count on the myzocytosis row changed. The two assertions failed
    on the same lines for both revisions.
  target_ids:
  - traitmech:000631
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/myzocytosis.yaml
  locator: Definition, four sources, two examples and transfer discussion
  accessed_at: '2026-12-27T18:05:17Z'
  support: supports
  summary: The definition concerns aspiration of prey contents through a local connection.
    The new example distinguishes incoming cytoplasm from attachment at the tentacle
    tip.
  snapshot_sha256: d5801516e4b91ee269dc05307207dbdc136d76014ed0bdbdba460fe4a807392d
- evidence_id: contact
  kind: primary_source
  reference: DOI:10.1007/BF00331480
  locator: English and German summaries, points 1 and 2
  accessed_at: '2026-12-27T18:05:17Z'
  support: supports
  summary: Both summaries identify Acineta tuberosa. The German text attributes first
    contact to haptocysts. The English text describes attachment of the tentacle to
    the prey.
  snapshot_sha256: 0dd85c62b9e3416c69dc43e813b88266ed4eaa760323688ce3e475595a9b6b2f
- evidence_id: inflow
  kind: primary_source
  reference: DOI:10.1007/BF00331480
  locator: English Summary, point 3
  accessed_at: '2026-12-27T18:05:17Z'
  support: supports
  summary: The authors describe a thin membrane forming inside the tentacle during
    inflow of prey cytoplasm. This specifies the material that enters the feeding
    cell.
  snapshot_sha256: 0dd85c62b9e3416c69dc43e813b88266ed4eaa760323688ce3e475595a9b6b2f
- evidence_id: lining
  kind: primary_source
  reference: DOI:10.1007/BF00331480
  locator: Zusammenfassung, point 3, compared with point 3 in English
  accessed_at: '2026-12-27T18:05:17Z'
  support: supports
  summary: The authors propose that a membrane makes the inner tube functional. Formation
    during inflow leaves the order of onset open. The two versions are one source.
  snapshot_sha256: 0dd85c62b9e3416c69dc43e813b88266ed4eaa760323688ce3e475595a9b6b2f
- evidence_id: encounter
  kind: primary_source
  reference: DOI:10.1111/jeu.13050
  locator: Feeding observations and discussion of cryptophyte prey
  accessed_at: '2026-12-27T18:05:17Z'
  support: supports
  summary: A current created by the transverse flagellum carries prey toward the feeding
    site. Cryptophytes sometimes escape after contact. Arrival alone is insufficient
    for ingestion.
  snapshot_sha256: 452bd2e74f96c24cf3b79ae82281681dd624cf6d5e18d999d16a3f32e1f40e97
- evidence_id: route
  kind: primary_source
  reference: DOI:10.1111/jeu.13050
  locator: Passage through the peduncle and discussion of phagocytosis
  accessed_at: '2026-12-27T18:05:17Z'
  support: supports
  summary: Cryptophyte plastids deform in transit. The same species can engulf other
    prey at the same site. Material in transit distinguishes the two accounts.
  snapshot_sha256: 452bd2e74f96c24cf3b79ae82281681dd624cf6d5e18d999d16a3f32e1f40e97
- evidence_id: stocks
  kind: primary_source
  reference: DOI:10.1111/jeu.13050
  locator: Maintenance cultures
  accessed_at: '2026-12-27T18:05:17Z'
  support: supports
  summary: Cooney et al. assign imaging to SPMC98 and molecular data to SPMC100. A
    sequence from one isolate cannot be assumed to explain the behavior of the other.
  snapshot_sha256: 452bd2e74f96c24cf3b79ae82281681dd624cf6d5e18d999d16a3f32e1f40e97
- evidence_id: canal
  kind: primary_source
  reference: DOI:10.1038/s41598-024-56848-y
  locator: Results on feeding and Figure 1 caption for K-AC-E10
  accessed_at: '2026-12-27T18:05:17Z'
  support: supports
  summary: The peduncle extends through a sulcal canal. Food passes through the peduncle.
    The authors distinguish the two structures in text. This comparison did not include
    the movie.
  snapshot_sha256: 6290ce61e2c2e61bb1d31e5c3e71a445551c6a1cc0d7db49622e30206614559b
- evidence_id: taxonomy
  kind: database
  reference: obo:ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: NCBITaxon:692520 and NCBITaxon:160603 and their ancestors up to Alveolata
  accessed_at: '2026-12-27T18:05:17Z'
  support: supports
  summary: The taxon check resolves Acineta tuberosa under Suctoria and Oxytoxum lohmannii
    under Dinophyceae. Amphidinium longum is a related name on the latter record.
    These species represent separate branches.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: archive
  kind: record_content
  reference: research/myzocytosis-conduit-sources-2026-12-27.json
  locator: Taxonomy, source inventory and six excerpt locations
  accessed_at: '2026-12-27T18:05:17Z'
  support: supports
  summary: The manifest distinguishes the three archived objects, the paired summaries,
    two dinoflagellate accounts and an inference about conduit function.
  snapshot_sha256: 4ee2c7913137ab06f05dd7d82091f269c89fbfaa45ebfca21a438116ef9d1bb9
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261227T004514Z-contraction-and-peduncle-passage/review.yaml
  locator: Previous finding on transfer after contact
  accessed_at: '2026-12-27T18:05:17Z'
  support: context_only
  summary: The earlier review separated changes in shape and microtubule arrangements
    from the force behind uptake. The question remains open.
  snapshot_sha256: b7a24d0e390a125a86c88ba91bb57585d7a24320aaaf63cacc249a05a4f93c4a
assessments:
- assessment_id: boundary
  area: identity
  topic: Why include a paper that calls the process sucking?
  outcome: supported
  summary: The account describes prey cytoplasm entering through a tentacle. That
    combination meets the operational definition. A report of attachment alone would
    not.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - record
  - contact
  - inflow
- assessment_id: taxon
  area: grounding
  topic: How specific is the taxon assignment?
  outcome: supported
  summary: The publisher names a species. NCBI Taxonomy places it in the ciliate genus
    Acineta. The summaries give no particular strain or collection.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - contact
  - taxonomy
- assessment_id: independence
  area: provenance
  topic: Are the English and German accounts independent?
  outcome: supported
  summary: They occur in the same article. The proposed role of a lining and the description
    of inflow are different claims in this single study.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - contact
  - inflow
  - lining
  - archive
- assessment_id: opening
  area: evidence
  topic: Does the canal provide the same kind of evidence as the lining?
  outcome: supported
  summary: The canal surrounds the emerging dinoflagellate peduncle. The membrane
    described in the ciliate lies inside the tentacle. An inference about one cannot
    be transferred to the other.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - lining
  - canal
  - taxonomy
- assessment_id: capture
  area: consistency
  topic: Is the point of contact diagnostic?
  outcome: supported
  summary: Some cryptophytes escape. The same dinoflagellate can engulf other algae
    at the peduncle site. The observed passage of prey contents is more informative
    than the contact site.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - encounter
  - route
  - stocks
- assessment_id: cause
  area: graph
  topic: What drives inward transfer?
  outcome: unknown
  summary: The article describes a possible boundary for the moving material. It gives
    no causal test of the force. A current that brings prey to a different grazer
    cannot supply the missing evidence.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - inflow
  - lining
  - encounter
  - canal
  - prior
findings:
- finding_id: transfer
  issue_key: myzocytosis-native-feeding-mechanism
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cause of inward movement through the feeding connection remains open
  description: The ciliate account identifies incoming material and proposes a role
    for its membrane lining. The dinoflagellate observations show approach and passage.
    Neither identifies a driver of inward transfer after attachment.
  target_ids:
  - traitmech:000631
  field_paths:
  - causal_graphs
  - discussions#myzocytosis-native-feeding-mechanism
  evidence_ids:
  - record
  - contact
  - inflow
  - lining
  - encounter
  - route
  - canal
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/myzocytosis.yaml
    role: authoritative trait record
actions:
- action_id: check-transfer
  description: Check the cause of inward movement in a named grazer. Keep the ciliate
    tentacle separate from the dinoflagellate peduncle.
  finding_ids:
  - transfer
  target_ids:
  - traitmech:000631
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/myzocytosis.yaml
    role: authoritative trait record
  acceptance_checks:
  - Establish the feeding route and the time of movement in the same grazer.
  - Distinguish delivery of prey to the grazer and deformation of material in transit
    from the cause of inward movement.
  - If a lining is implicated, check whether its timing and effect on flow were observed
    independently of attachment. Distinguish a functional conduit from the source
    of motion.
links:
- research/myzocytosis-conduit-sources-2026-12-27.json
- research/myzocytosis-conduit-research-2026-12-27.md
- history/records/myzocytosis/2026-12-27T175914Z-codex-97f4fa.yaml
- research/myzocytosis-geometry-sources-2026-12-27.json
- research/myzocytosis-geometry-research-2026-12-27.md
- research/myzocytosis-mechanism-assessment-2026-12-17.json
- research/myzocytosis-passage-sources-2026-12-26.json
- data/traits/upper/phenotype.yaml
- data/traits/physiology/haptocyst_discharge.yaml
- data/traits/physiology/pallium_feeding.yaml
- research/haptocyst_discharge-access-sources-2026-12-27.json
- reviews/structured/20261227T004514Z-contraction-and-peduncle-passage/review.yaml
- reviews/structured/20261226T160419Z-peduncle-transfer-and-plastid-retention/review.yaml
- reviews/structured/20261226T080804Z-oxytoxum-feeding-tube/review.yaml
limitations:
- Only the publisher summaries were available for the 1967 study. The original sample
  history, detailed observations and micrographs remain unverified.
- The comparison used article text and the Figure 1 caption. The supplementary images
  and movie were outside the present review.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- ciliates
- myzocytosis
```
