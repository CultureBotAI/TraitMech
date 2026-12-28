# Which microbes elicited directed nematode movement?

- Review: 20261228T080221Z-nematode-attraction-producers
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T07:50:35Z
- Finished UTC: 2026-12-28T08:02:21Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The recorded fungal culture maps to Orbilia oligospora and the bacterial name to Lacticaseibacillus paracasei. The two examples retain the reported strains and conditions. A strain shared with trap and feeding studies cannot establish a cause of directed movement.

## Scope And Provenance

Check the reported producers, their taxonomic identities and related evidence for directed movement.

Selection: The existing discussion left producer identity open. A culture designation also occurs in a separate fungal trap study with reference taxonomy.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a69b1b97945c3e118b272bdcdd1def6362c162b0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000721 | data/traits/physiology/nematode_attracting_activity.yaml | maintained | nematode-attracting activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000721 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000721 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000721 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000721 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000721 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000721 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000721 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000721 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000721 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000721 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000721 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000721 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000721 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000721 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000721 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000721 | The mechanism discussion now documents culture identity. Both questions remain open. |
| validate history | passed | True | traitmech:000721 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000721 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000721 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000721 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000721 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000721 | All 433 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000721 | All 2,064 history links passed. |
| strict recheck | passed | True | traitmech:000721 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000721 | All 1,000 examples passed structural checks. The separate taxonomy check resolved their identifiers. |
| candidate | passed | True | traitmech:000721 | The guarded writer accepted both examples. Four invalid discussion variants, a missing taxon label and an invalid taxon identifier failed validation. |
| source check | passed | True | traitmech:000721 | The three discussion excerpts matched article text. The two behavioral excerpts matched the historical verification file. Their source hashes agreed with the original review. The primary movement files were unavailable for a fresh read. |
| rendered | passed | True | traitmech:000721 | Only this record changed in the corpus export. The page identifies both species and retains the reported culture names. The discussion export includes the revised question and strain evidence. |
| taxonomy | passed | True | traitmech:000721 | All 1,000 identifiers resolved. The two new labels match. The existing 88 label differences elsewhere are unchanged. |
| qc | passed | True | traitmech:000721 | Offline QC passed with two ENIGMA license warnings. |
| committed inputs | passed | True | traitmech:000721 | All 126 inputs matched the local source commit. |
| Two previously failing priority assertions | failed | False | traitmech:000721 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | traitmech:000721 | Both rendered dashboards matched their priority tables. Only this record changed. Its score fell from 58 to 28 after the two examples were added. It still needs a graph. |
| local search | passed | True | traitmech:000721 | The initial screen covered 7,430 local objects. The follow-up checked four further objects and 2,890 catalog entries. No exact copies of the 16 historical source files and assets were found in the size and digest comparison, including hidden and ignored paths. Three discussion citations overlap with related graphs. Neither behavioral study appears on the corresponding edges. |

## Scientific And Domain Assessments

### Whose trait is this?

identity: supported. Targets: traitmech:000721.

The microorganism produces cues. The nematode moves toward them. The definition and broad phenotype parent accommodate fungal and bacterial producers without implying feeding or a general response by all hosts.

### How do the two fungal names connect?

grounding: supported. Targets: traitmech:000721.

UniProt groups the collection designations under strain 756982. NCBI identifies 2813651 as the parent species. Zhang documents a purchase for a different study. The species assignment makes no claim about transfer of cultures between laboratories.

### What does the bacterial name resolve?

grounding: supported. Targets: traitmech:000721.

The authority links the name used by Choi to species 1597. The tested strain YSM0385 stays distinct from the genus-only identification for Y091. The mapping does not independently authenticate either culture.

### Did the response target the microbe?

evidence: supported. Targets: traitmech:000721.

The two retained reports describe movement toward microbial cues with comparisons to medium. Yu measured a response to salt. Passing through a fungal ring also cannot establish preferential approach.

### Which citations establish independent observations?

consistency: supported. Targets: traitmech:000721.

Lin cites the original fungal study. The second bibliography identifies a different paper, whose primary text was unavailable for this assessment. Neither citation supplies an additional verified experiment here.

### What does the common strain establish?

scope: supported. Targets: traitmech:000721.

Taxonomic agreement between the attraction record and protein examples on other graphs helps identify the species. It cannot establish that proteins associated with traps or feeding explain directed movement.

### Which microbial process explains the direction of movement?

graph: unknown. Targets: traitmech:000721.

The available comparisons do not establish causation for the producer. Host sensory observations give no microbial protein assignment. The species examples supply no evidence for a physical driver.

### Which checks used original text?

provenance: supported. Targets: traitmech:000721.

All three discussion excerpts matched their local sources in a separate parse. The two behavioral excerpts and historical document digests agreed with the earlier assessment. The two source files were unavailable for direct reinspection.

## Findings

### movement: The microbial cause of directed movement remains unresolved

minor / open / confirmed; issue key: microbial-cause-of-directed-attraction.

The two named producers elicit movement in the reported settings. The related graphs do not establish which microbial process elicits this behavior.

## Recommended Actions And Acceptance Checks

### check-movement

Review local primary evidence that links the producer to a directional response. Preserve the organism and behavioral context.

- Confirm the producer identity and the behavioral comparison in the original source.
- Distinguish approach from salt orientation, ring passage and capture.
- Require direct evidence for the proposed microbial cause before adding a graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/nematode_attracting_activity.yaml; Definition, examples, evidence and open questions | supports | The microbial capability concerns directed movement by the nematode. Both original excerpts remain unchanged. The two examples are the producers. |
| previous | reviews/structured/20261226T131830Z-directed-approach/review.yaml; Directed movement and ring passage | supports | The earlier review separated passage from capture and identified the citation shared by Lin and Hsueh. |
| measurement | research/traits/physiology/nematode_attracting_activity-source-verification.json; Verification rows for Hsueh and Choi and inspection limits | partial | The retained excerpts report a response to fungal volatiles and a bacterial response that depends on medium. The Choi excerpt was checked against the Discussion, outside the indexed abstract. |
| first | reviews/structured/20261013T233841Z-nematode-attracting-activity/review.yaml; Evidence for sources 0 and 1 | partial | The earlier inspection documents variation across nematode stages and species, the medium comparisons and the distinction between YSM0385 and Y091. |
| authority | obo:ncbitaxon/2026-07-12/ncbitaxon.owl; Label, rank, parent and related synonym statements for 756982, 2813651 and 1597 | supports | NCBI places the reference strain under Orbilia oligospora. The species Lacticaseibacillus paracasei has Lactobacillus paracasei as a related synonym. |
| manifest | research/nematode_attracting_activity-producers-sources-2026-12-28.json; Taxonomy and comparison with the three fungal graphs | supports | The ten edges and thirteen supporting items in those graphs concern distinct endpoints. None of their edge citations matches either behavioral study. |
| display | pages/traits/physiology/nematode_attracting_activity.html; Examples and evidence for the open question on mechanism | supports | The two studies appear beside the species labels. The passage from the separate trap study appears in the discussion of producer identity. |
| aofig2019 | doi:10.1038/s41598-019-40493-x; Materials and Methods, Strains and growth conditions. | supports | Zhang et al. identify the source of their CBS115.81 culture. |
| proteomeUP000008784 | source:adhnet:proteomeUP000008784; Proteome taxonomy, scientificName and taxonId. | supports | ATCC 24927, CBS 115.81 and DSM 1491 share a taxonomy identifier. |
| fig2candidates | source:ftrap:uniprot-ATCC24927-AoFIG2-locus-candidates; G1WZ65 organism fields only. | supports | The organism field agrees with UP000008784. No functional inference. |
| taxonomy756982 | source:adhnet:taxonomy756982; Taxon name, rank, ParentTaxId and lineage. | supports | The parent species of this strain is Orbilia oligospora. |
| chen | doi:10.1038/s41467-023-43235-w; Results and Figure 4 caption. | context_only | Passage and capture are distinct observations. |
| lin | doi:10.1371/journal.pbio.3002400; Introduction and reference 10. | context_only | The citation points to Hsueh et al. |
| snod2012pdf | doi:10.1271/bbb.120173; Results on p. 4 and Figure 4 on p. 6. | context_only | The orientation endpoint concerns salt. |
| rings | doi:10.1128/spectrum.01872-22; Results, passage referring to Figure 2C. | context_only | Passage through the ring lacks a directional comparison in this passage. |
| xie2023bioc | doi:10.1016/j.isci.2023.107404; Bibliography entry for PMID 34526503. | context_only | Citation only. The cited article was not examined. |

## Limits And Additional Notes

- Both behavioral excerpts were checked against archived verification and review records. The primary files were unavailable for a fresh read.
- Identity links document names and collection aliases. They do not authenticate individual cultures.
- The bibliography entry for PMID 34526503 is a lead only.
- The local search included ignored and hidden files. Uncached items, nontext objects, large archive members and unrecognized image text may contain additional evidence.
- The label check for products skipped 122 entries without adapters. Two optional priority assertions fail on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T080221Z-nematode-attraction-producers
kind: record
repository: CultureBotAI/TraitMech
title: Which microbes elicited directed nematode movement?
started_at: '2026-12-28T07:50:35Z'
finished_at: '2026-12-28T08:02:21Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the archived verification records with
    the taxonomy sources and separately parsed the three discussion passages.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The recorded fungal culture maps to Orbilia oligospora and the bacterial
  name to Lacticaseibacillus paracasei. The two examples retain the reported strains
  and conditions. A strain shared with trap and feeding studies cannot establish a
  cause of directed movement.
scope:
  description: Check the reported producers, their taxonomic identities and related
    evidence for directed movement.
  selection: The existing discussion left producer identity open. A culture designation
    also occurs in a separate fungal trap study with reference taxonomy.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000721
  exclusions:
  - target: Independent authentication of the tested cultures
    reason: Collection aliases and earlier evidence checks resolve the reported names
      only.
source:
  git_revision: a69b1b97945c3e118b272bdcdd1def6362c162b0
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
    sha256: 4d2a36956af9a06eb25445af5be0044e96fd25c8b8971c75806595adba7650c5
    role: context
  - path: app/dashboard/priority.html
    sha256: 83f15102edcff7662df8fd4a9e2c3f466da2d8c1b29842c78c3e93769ee77011
    role: context
  - path: app/dashboard/priority.json
    sha256: 8e612912622313681bfbbac311aa6868100ea43b2bd42202289e21e05c335014
    role: context
  - path: app/discussions/data.js
    sha256: 43d28251007e82654f49d81a7794fa4638ff065783368f86ec9693e2993a14ca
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
    sha256: bc47588689274a8c0f6b0478eaf8166b4afdc1e78266cf2487c4f7a2c2e3d06a
    role: context
  - path: data/traits/ecology/fungal_nematophagy.yaml
    sha256: 88f08ee48b19c205a409c7df01ef103aa08f6927f28575c5ec9c9c6713af9d0d
    role: context
  - path: data/traits/morphology/fungal_adhesive_net_trap_formation.yaml
    sha256: c9e841977179d81cb05871681552547a155ff17210a48f903707f78807001218
    role: context
  - path: data/traits/morphology/fungal_constricting_ring_formation.yaml
    sha256: 09ce021ee0025ffd5544da9e60feab1257bd4f6f0391f30901aa01c4c7692dd9
    role: context
  - path: data/traits/morphology/fungal_nematode_trap_formation.yaml
    sha256: 78d5d0ef7799ec97128b594d26067c98bfc1779c620dcb06ad7e01b6d7dee48f
    role: context
  - path: data/traits/physiology/nematode_attracting_activity.yaml
    sha256: f162c836630c6814cf513ba13d02fd930b5a69e05ea5bfe86181a1d2604522ad
    role: target
  - path: data/traits/physiology/nematode_repelling_activity.yaml
    sha256: f3d2243fb03220651479607c556f5d4e33c6defd6aa7dd56dcb5e12426eda82f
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
  - path: history/records/nematode_attracting_activity/2026-10-13T230410Z-codex-4535c3.yaml
    sha256: 7a541594eb59d40bc3bb57c70cd4069034a6c5de7d88fa49431fb9ececfff0ec
    role: context
  - path: history/records/nematode_attracting_activity/2026-12-26T131133Z-codex-976a34.yaml
    sha256: 67cbd8bc184ae5cb506f899bc97eb985dda5e4352dfb0cd3b37bceab3dae0285
    role: context
  - path: history/records/nematode_attracting_activity/2026-12-28T075425Z-codex-c30ce9.yaml
    sha256: 63148b55f3608bcf4a0392f58d8f6bebec66eeb584ddbd178fa77da868267ed6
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
    sha256: 5dd92b2ac964bd4281628b3992dde1591f64800b1c8fe4bad5e24be688ee1d95
    role: context
  - path: pages/category/ecology.html
    sha256: f9dacde41c28bd34d23794783837ece347b44668a6f9e3cd447a8f5e52fdb1f3
    role: context
  - path: pages/category/environment.html
    sha256: ec2ed8c91bdb3e9ad06e0caf823085f3769e1de0c0a6d5b278078a418f63c539
    role: context
  - path: pages/category/genomics.html
    sha256: 2cfcc4014f6eb324eb63dfe73705460f96c2a668c6ddfc7c4cd1e2e9376b0551
    role: context
  - path: pages/category/metabolism.html
    sha256: c88c1f8770236008e2ea975e7bd8cef1f799c6d8a4a9388d17cc7f60f64ef9aa
    role: context
  - path: pages/category/morphology.html
    sha256: 0f59a5539e873579d14dcb38c198d36a8b1da442c10a3eefc0a9d2c874f832eb
    role: context
  - path: pages/category/observation.html
    sha256: c424772ce72499d43c1ab36f2251f5ad164d51f3c58df30fe8ff70b88d97c906
    role: context
  - path: pages/category/other.html
    sha256: c2f9793e008061b41da100672449c09a4f93fc18f81a5dafcefb0631ee7190f6
    role: context
  - path: pages/category/physiology.html
    sha256: 872e1e6d9ebed2065fad96470c6e03f202c0d65ca6763370c6f5da796311ed0a
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 1c9e6ee2b6f3590784bd71715a1888ba88880673e756cdc27ae018da8c4f2c6f
    role: context
  - path: pages/category/upper.html
    sha256: ac5f2a7063c435c18b63f2615e7e8fd47ee398c17bee6def634121b1863443e1
    role: context
  - path: pages/data/traits.json
    sha256: c0b2374dddfaba4c51fe3637509f0a0a004f23c0097785bc3dca85e8b02e52bb
    role: context
  - path: pages/graph.html
    sha256: e977916ba2fd8147f4499a1bf94ca66ebc9b0bd733459446ffab8fffcbe353de
    role: context
  - path: pages/index.html
    sha256: d664ba8a1aa6605998c35e8d886fbf36a4b321a9104ef1c1e3c72340da460925
    role: context
  - path: pages/map.html
    sha256: e6d7e749b6fcdd4462027e45e6de039b1bdc31aa5454038626eaeab4122b9e20
    role: context
  - path: pages/sequence-map.html
    sha256: 008bfa71acc22de48143ac26ed455ba32ecc39ed52224e79926acfc198895d89
    role: context
  - path: pages/traits/physiology/nematode_attracting_activity.html
    sha256: 45a48633d25652f655009a623ed76853024c66fdd31655825a6464f43a4ff73c
    role: context
  - path: pages/umap.html
    sha256: 447af38d20b5c3f847c9221dd43d29392c8ab657382a76f44659cf19fe224e6e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 171e6c696c34d3d2ee4c573f05545659449587d11beb37f771a70db6cc4a5c43
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 34784a043ba95d66fb3e7d192230274ec7667eaf358e99db38cf3fc6d214ba8e
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: be3000f51085f349d30a003fc37d5a83415eb4b9840e1e3407070dc9d5c4e36b
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/constricting-ring-causal-sources-2026-12-10.json
    sha256: 5d796d24b62cb50b2e0a4d4707dd4ea8ef416c7123aa8183f91d718607273adb
    role: context
  - path: research/fungal_adhesive_column_trap_formation-causal-sources-2026-12-13.json
    sha256: ac2d4366af76ee32a0f1d72654cb80acbfd6557574fe012e26f277dd43c24ba5
    role: context
  - path: research/fungal_adhesive_net_trap_formation-causal-sources-2026-12-14.json
    sha256: 55d5715f61614bc74e7572a34418fc989374aa3f3c67df577ca756f313a1861b
    role: context
  - path: research/fungal_nematode_trap_formation-causal-sources-2026-12-14.json
    sha256: f708e6b3683fb37fe328da34361fcbdf882760f78e780b04fe7c4d3f82602443
    role: context
  - path: research/fungal_nematophagy-causal-sources-2026-12-14.json
    sha256: 41203757f41e478caed2821f4d10ec5ea29aa91311fe1502b936ab56cae51e7f
    role: context
  - path: research/nematode_attracting_activity-movement-research-2026-12-26.md
    sha256: ea5dcb04de28b828020fae1116ba09b63175d316dc9365bc28e2d1bd23c801b7
    role: context
  - path: research/nematode_attracting_activity-movement-sources-2026-12-26.json
    sha256: de988df82e82105dab507fa83fdf93fbceda2f2e805af2576c483968fb1c4d7f
    role: context
  - path: research/nematode_attracting_activity-producers-research-2026-12-28.md
    sha256: 745782f09944c4037f1f1465d04f470713234855591e8a7233b0dad4cb0baa78
    role: context
  - path: research/nematode_attracting_activity-producers-sources-2026-12-28.json
    sha256: 7a82720abce20cf4640847b49a0cf5fd8a484356732f7af9233dfa6bbbd95d81
    role: context
  - path: research/traits/physiology/nematode_attracting_activity-source-verification.json
    sha256: e8066e22c88fef112236a4dbd503ccc84678b95a32a0ccb0d2d8a050bbaa9b38
    role: context
  - path: reviews/structured/20261013T233841Z-nematode-attracting-activity/review.md
    sha256: f9f36ce46f31c3866725de021ebe9c8fbac5f90b499a9f9a65ab29c8c6c584ed
    role: context
  - path: reviews/structured/20261013T233841Z-nematode-attracting-activity/review.yaml
    sha256: ff7ab949f2a473669d5084d75613bcf4aa96e3ddf47ce0767f94be991d185d7f
    role: context
  - path: reviews/structured/20261226T131830Z-directed-approach/review.md
    sha256: d9fb463030921c7300fcc4ed481df81a2f39262fa700cdd8848f7d897f2492ea
    role: context
  - path: reviews/structured/20261226T131830Z-directed-approach/review.yaml
    sha256: 112391a8835363cc7b0b9e6d3654ba8a86e205f4f898cfa0ae89bddc57a8ee7f
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_nematode_attracting_activity_trait.py
    sha256: ee11e45b440a273feba30876a0bfde9b6917cdae99d4edf39cf30b906b5d5dc6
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
  - path: tests/test_add_nematode_attracting_activity_trait.py
    sha256: 59b571f0ea1f25da72b06c913fdb43b40cde1ca6e66420394faa9aa1f5638ca5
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
  - path: tests/test_new_history_record.py
    sha256: 16787978d841ab9f0090082a1c80f3c519da283bcf7d20500fa695b37121dd96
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
  - path: tests/test_validate_history_links.py
    sha256: 3292b187a91232f4d79cf96226cbb4851d481e79821270576583950323fd7d63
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
  target_id: traitmech:000721
  path: data/traits/physiology/nematode_attracting_activity.yaml
  label: nematode-attracting activity
  ownership_note: Check producer identities against the reported movement observations
    and determine whether the same organism has causal evidence for attraction in
    the related records.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - traitmech:000721
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The mechanism discussion now documents culture identity. Both questions
    remain open.
  target_ids:
  - traitmech:000721
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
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
  - traitmech:000721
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
  - traitmech:000721
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000721
  command: just validate data/traits/physiology/nematode_attracting_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000721
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 433 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000721
  command: uv run --offline pytest -q --tb=short tests/test_add_nematode_attracting_activity_trait.py
    tests/test_curation_event.py tests/test_new_history_record.py tests/test_validate_history_links.py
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
  summary: All 2,064 history links passed.
  target_ids:
  - traitmech:000721
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000721
  command: just validate-strict data/traits/physiology/nematode_attracting_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 1,000 examples passed structural checks. The separate taxonomy check
    resolved their identifiers.
  target_ids:
  - traitmech:000721
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The guarded writer accepted both examples. Four invalid discussion variants,
    a missing taxon label and an invalid taxon identifier failed validation.
  target_ids:
  - traitmech:000721
  command: Validate the candidate and six invalid versions
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The three discussion excerpts matched article text. The two behavioral
    excerpts matched the historical verification file. Their source hashes agreed
    with the original review. The primary movement files were unavailable for a fresh
    read.
  target_ids:
  - traitmech:000721
  command: Compare archived source files, prior verification and taxonomy labels
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only this record changed in the corpus export. The page identifies both
    species and retains the reported culture names. The discussion export includes
    the revised question and strain evidence.
  target_ids:
  - traitmech:000721
  command: Compare the record with the exported corpus, discussion and trait page
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 1,000 identifiers resolved. The two new labels match. The existing
    88 label differences elsewhere are unchanged.
  target_ids:
  - traitmech:000721
  command: Check species examples against the pinned taxonomy release
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Offline QC passed with two ENIGMA license warnings.
  target_ids:
  - traitmech:000721
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 126 inputs matched the local source commit.
  target_ids:
  - traitmech:000721
  command: Compare review inputs with Git objects
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-assertions
  name: Two previously failing priority assertions
  status: failed
  required: false
  summary: Both tests expect zero recommendations to combine records. They fail on
    the source parent and on this revision, with the same 20 recommendations concerning
    salt and pH.
  target_ids:
  - traitmech:000721
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both rendered dashboards matched their priority tables. Only this record
    changed. Its score fell from 58 to 28 after the two examples were added. It still
    needs a graph.
  target_ids:
  - traitmech:000721
  command: Compare the two prioritization tables and rendered HTML against their sources
  exit_code: 0
  expected_exit_code: 0
- check_id: local-search
  name: local search
  status: passed
  required: true
  summary: The initial screen covered 7,430 local objects. The follow-up checked four
    further objects and 2,890 catalog entries. No exact copies of the 16 historical
    source files and assets were found in the size and digest comparison, including
    hidden and ignored paths. Three discussion citations overlap with related graphs.
    Neither behavioral study appears on the corresponding edges.
  target_ids:
  - traitmech:000721
  command: Check the local catalog and archived text for the attraction studies and
    citation lead
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/nematode_attracting_activity.yaml
  locator: Definition, examples, evidence and open questions
  accessed_at: '2026-12-28T08:02:21Z'
  support: supports
  summary: The microbial capability concerns directed movement by the nematode. Both
    original excerpts remain unchanged. The two examples are the producers.
  snapshot_sha256: f162c836630c6814cf513ba13d02fd930b5a69e05ea5bfe86181a1d2604522ad
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261226T131830Z-directed-approach/review.yaml
  locator: Directed movement and ring passage
  accessed_at: '2026-12-28T08:02:21Z'
  support: supports
  summary: The earlier review separated passage from capture and identified the citation
    shared by Lin and Hsueh.
  snapshot_sha256: 112391a8835363cc7b0b9e6d3654ba8a86e205f4f898cfa0ae89bddc57a8ee7f
- evidence_id: measurement
  kind: prior_review
  reference: research/traits/physiology/nematode_attracting_activity-source-verification.json
  locator: Verification rows for Hsueh and Choi and inspection limits
  accessed_at: '2026-12-28T08:02:21Z'
  support: partial
  summary: The retained excerpts report a response to fungal volatiles and a bacterial
    response that depends on medium. The Choi excerpt was checked against the Discussion,
    outside the indexed abstract.
  snapshot_sha256: e8066e22c88fef112236a4dbd503ccc84678b95a32a0ccb0d2d8a050bbaa9b38
- evidence_id: first
  kind: prior_review
  reference: reviews/structured/20261013T233841Z-nematode-attracting-activity/review.yaml
  locator: Evidence for sources 0 and 1
  accessed_at: '2026-12-28T08:02:21Z'
  support: partial
  summary: The earlier inspection documents variation across nematode stages and species,
    the medium comparisons and the distinction between YSM0385 and Y091.
  snapshot_sha256: ff7ab949f2a473669d5084d75613bcf4aa96e3ddf47ce0767f94be991d185d7f
- evidence_id: authority
  kind: authority
  reference: obo:ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: Label, rank, parent and related synonym statements for 756982, 2813651
    and 1597
  accessed_at: '2026-12-28T08:02:21Z'
  support: supports
  summary: NCBI places the reference strain under Orbilia oligospora. The species
    Lacticaseibacillus paracasei has Lactobacillus paracasei as a related synonym.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: manifest
  kind: record_content
  reference: research/nematode_attracting_activity-producers-sources-2026-12-28.json
  locator: Taxonomy and comparison with the three fungal graphs
  accessed_at: '2026-12-28T08:02:21Z'
  support: supports
  summary: The ten edges and thirteen supporting items in those graphs concern distinct
    endpoints. None of their edge citations matches either behavioral study.
  snapshot_sha256: 7a82720abce20cf4640847b49a0cf5fd8a484356732f7af9233dfa6bbbd95d81
- evidence_id: display
  kind: record_content
  reference: pages/traits/physiology/nematode_attracting_activity.html
  locator: Examples and evidence for the open question on mechanism
  accessed_at: '2026-12-28T08:02:21Z'
  support: supports
  summary: The two studies appear beside the species labels. The passage from the
    separate trap study appears in the discussion of producer identity.
  snapshot_sha256: 45a48633d25652f655009a623ed76853024c66fdd31655825a6464f43a4ff73c
- evidence_id: aofig2019
  kind: primary_source
  reference: doi:10.1038/s41598-019-40493-x
  locator: Materials and Methods, Strains and growth conditions.
  accessed_at: '2026-12-28T08:02:21Z'
  support: supports
  summary: Zhang et al. identify the source of their CBS115.81 culture.
  snapshot_sha256: 6342d472b92bfcd248f12dbdbcfa8076db328678c1fc26e06f7ac586f94a5cb8
- evidence_id: proteomeUP000008784
  kind: database
  reference: source:adhnet:proteomeUP000008784
  locator: Proteome taxonomy, scientificName and taxonId.
  accessed_at: '2026-12-28T08:02:21Z'
  support: supports
  summary: ATCC 24927, CBS 115.81 and DSM 1491 share a taxonomy identifier.
  snapshot_sha256: 631a63cd17ccc62aebf1910d03dd3766d1e2c10ac6860593ef78acf8cd5e8117
- evidence_id: fig2candidates
  kind: database
  reference: source:ftrap:uniprot-ATCC24927-AoFIG2-locus-candidates
  locator: G1WZ65 organism fields only.
  accessed_at: '2026-12-28T08:02:21Z'
  support: supports
  summary: The organism field agrees with UP000008784. No functional inference.
  snapshot_sha256: a7203135c35659c52a6d0219f2dc85923ffd4a52727c824e0dadd71047b37e42
- evidence_id: taxonomy756982
  kind: database
  reference: source:adhnet:taxonomy756982
  locator: Taxon name, rank, ParentTaxId and lineage.
  accessed_at: '2026-12-28T08:02:21Z'
  support: supports
  summary: The parent species of this strain is Orbilia oligospora.
  snapshot_sha256: 998667f2b474286f73e0e528eabbfe27d3a179cd740a0974d274390ced4b66f1
- evidence_id: chen
  kind: primary_source
  reference: doi:10.1038/s41467-023-43235-w
  locator: Results and Figure 4 caption.
  accessed_at: '2026-12-28T08:02:21Z'
  support: context_only
  summary: Passage and capture are distinct observations.
  snapshot_sha256: 1ce0e0542810db786f54a407da9b8bdfee1ebaae2d16e01d67e33a5edc7780e2
- evidence_id: lin
  kind: primary_source
  reference: doi:10.1371/journal.pbio.3002400
  locator: Introduction and reference 10.
  accessed_at: '2026-12-28T08:02:21Z'
  support: context_only
  summary: The citation points to Hsueh et al.
  snapshot_sha256: b3248b3dd4be8c3aa405882d0d530c28964bccee3156a2c48862be34fa5e1eee
- evidence_id: snod2012pdf
  kind: primary_source
  reference: doi:10.1271/bbb.120173
  locator: Results on p. 4 and Figure 4 on p. 6.
  accessed_at: '2026-12-28T08:02:21Z'
  support: context_only
  summary: The orientation endpoint concerns salt.
  snapshot_sha256: 25a6de38dc02581d6b9b771d494fac3550fd36bb2d3a15bcb2a7fdc5498911df
- evidence_id: rings
  kind: primary_source
  reference: doi:10.1128/spectrum.01872-22
  locator: Results, passage referring to Figure 2C.
  accessed_at: '2026-12-28T08:02:21Z'
  support: context_only
  summary: Passage through the ring lacks a directional comparison in this passage.
  snapshot_sha256: 4db429d216fe5f5d9a5b547b202a0eb7ef94adb6e622bce4040acd89ea1c7dfb
- evidence_id: xie2023bioc
  kind: primary_source
  reference: doi:10.1016/j.isci.2023.107404
  locator: Bibliography entry for PMID 34526503.
  accessed_at: '2026-12-28T08:02:21Z'
  support: context_only
  summary: Citation only. The cited article was not examined.
  snapshot_sha256: 7f4622775aa1fdb3b23adcf391fa3a24dcd05921bc87e8c12ae3516169138dda
assessments:
- assessment_id: identity
  area: identity
  topic: Whose trait is this?
  outcome: supported
  summary: The microorganism produces cues. The nematode moves toward them. The definition
    and broad phenotype parent accommodate fungal and bacterial producers without
    implying feeding or a general response by all hosts.
  target_ids:
  - traitmech:000721
  evidence_ids:
  - record
  - measurement
  - first
- assessment_id: fungus
  area: grounding
  topic: How do the two fungal names connect?
  outcome: supported
  summary: UniProt groups the collection designations under strain 756982. NCBI identifies
    2813651 as the parent species. Zhang documents a purchase for a different study.
    The species assignment makes no claim about transfer of cultures between laboratories.
  target_ids:
  - traitmech:000721
  evidence_ids:
  - record
  - proteomeUP000008784
  - taxonomy756982
  - fig2candidates
  - authority
  - aofig2019
- assessment_id: bacterium
  area: grounding
  topic: What does the bacterial name resolve?
  outcome: supported
  summary: The authority links the name used by Choi to species 1597. The tested strain
    YSM0385 stays distinct from the genus-only identification for Y091. The mapping
    does not independently authenticate either culture.
  target_ids:
  - traitmech:000721
  evidence_ids:
  - record
  - measurement
  - first
  - authority
- assessment_id: directions
  area: evidence
  topic: Did the response target the microbe?
  outcome: supported
  summary: The two retained reports describe movement toward microbial cues with comparisons
    to medium. Yu measured a response to salt. Passing through a fungal ring also
    cannot establish preferential approach.
  target_ids:
  - traitmech:000721
  evidence_ids:
  - measurement
  - first
  - snod2012pdf
  - rings
  - chen
  - previous
- assessment_id: references
  area: consistency
  topic: Which citations establish independent observations?
  outcome: supported
  summary: Lin cites the original fungal study. The second bibliography identifies
    a different paper, whose primary text was unavailable for this assessment. Neither
    citation supplies an additional verified experiment here.
  target_ids:
  - traitmech:000721
  evidence_ids:
  - previous
  - lin
  - xie2023bioc
- assessment_id: endpoint
  area: scope
  topic: What does the common strain establish?
  outcome: supported
  summary: Taxonomic agreement between the attraction record and protein examples
    on other graphs helps identify the species. It cannot establish that proteins
    associated with traps or feeding explain directed movement.
  target_ids:
  - traitmech:000721
  evidence_ids:
  - manifest
  - record
  - aofig2019
  - taxonomy756982
- assessment_id: mechanism
  area: graph
  topic: Which microbial process explains the direction of movement?
  outcome: unknown
  summary: The available comparisons do not establish causation for the producer.
    Host sensory observations give no microbial protein assignment. The species examples
    supply no evidence for a physical driver.
  target_ids:
  - traitmech:000721
  evidence_ids:
  - record
  - first
  - manifest
  - snod2012pdf
  - rings
- assessment_id: trace
  area: provenance
  topic: Which checks used original text?
  outcome: supported
  summary: All three discussion excerpts matched their local sources in a separate
    parse. The two behavioral excerpts and historical document digests agreed with
    the earlier assessment. The two source files were unavailable for direct reinspection.
  target_ids:
  - traitmech:000721
  evidence_ids:
  - display
  - manifest
  - measurement
  - first
  - lin
  - chen
  - aofig2019
findings:
- finding_id: movement
  issue_key: microbial-cause-of-directed-attraction
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: The microbial cause of directed movement remains unresolved
  description: The two named producers elicit movement in the reported settings. The
    related graphs do not establish which microbial process elicits this behavior.
  target_ids:
  - traitmech:000721
  field_paths:
  - causal_graphs
  - discussions#nematode-attraction-source-and-mechanism-limits
  evidence_ids:
  - record
  - manifest
  - measurement
  - snod2012pdf
  - rings
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/nematode_attracting_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-movement
  description: Review local primary evidence that links the producer to a directional
    response. Preserve the organism and behavioral context.
  finding_ids:
  - movement
  target_ids:
  - traitmech:000721
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/nematode_attracting_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Confirm the producer identity and the behavioral comparison in the original source.
  - Distinguish approach from salt orientation, ring passage and capture.
  - Require direct evidence for the proposed microbial cause before adding a graph.
links:
- research/nematode_attracting_activity-producers-sources-2026-12-28.json
- research/nematode_attracting_activity-producers-research-2026-12-28.md
- history/records/nematode_attracting_activity/2026-12-28T075425Z-codex-c30ce9.yaml
- research/nematode_attracting_activity-movement-sources-2026-12-26.json
- research/nematode_attracting_activity-movement-research-2026-12-26.md
- reviews/structured/20261226T131830Z-directed-approach/review.yaml
- research/traits/physiology/nematode_attracting_activity-source-verification.json
limitations:
- Both behavioral excerpts were checked against archived verification and review records.
  The primary files were unavailable for a fresh read.
- Identity links document names and collection aliases. They do not authenticate individual
  cultures.
- The bibliography entry for PMID 34526503 is a lead only.
- The local search included ignored and hidden files. Uncached items, nontext objects,
  large archive members and unrecognized image text may contain additional evidence.
- The label check for products skipped 122 entries without adapters. Two optional
  priority assertions fail on both revisions.
tags:
- microbiology
- behavior
- nematodes
- taxonomy
```
