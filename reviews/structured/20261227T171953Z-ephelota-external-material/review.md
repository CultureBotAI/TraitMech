# Which observation places haptocyst material outside Ephelota?

- Review: 20261227T171953Z-ephelota-external-material
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T17:08:53Z
- Finished UTC: 2026-12-27T17:19:53Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Benwitz locates internal haptocyst structures on the prey surface. Klauke and colleagues show that an external marker can reach trichocyst material that remains in the cell. The cause of outward movement in Ephelota remains unresolved.

## Scope And Provenance

Check the direct observation of external material and the inference from membrane continuity.

Selection: The previous review left the physical cause of release open. A comparison in another ciliate separately scores discharge and membrane fusion.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 95850a211f3e5d274f06214bfd858a45be402d72.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000686 | data/traits/physiology/haptocyst_discharge.yaml | maintained | haptocyst discharge |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000686 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000686 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000686 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000686 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000686 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000686 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000686 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000686 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000686 | The UniProt audit reported no findings for 637 uses. |
| ground nodes | passed | True | traitmech:000686 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000686 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000686 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000686 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000686 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000686 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000686 | The open discussion distinguishes external access from outward release. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000686 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000686 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000686 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000686 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000686 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000686 | All 453 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000686 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000686 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000686 | All 974 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000686 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000686 | The trial passed. The validator rejected a missing source reference, an invalid support value, an invalid discussion status and an invalid discussion kind. |
| source check | passed | True | traitmech:000686 | Six excerpts matched their archived sources. The single study of trichocysts represented by both a PDF and PubMed record remains a comparison only. |
| rendered | passed | True | traitmech:000686 | The direct observation, comparison, citation and discussion appear on the trait page. The species example and the other 1,129 records are unchanged. |
| taxonomy | passed | True | traitmech:000686 | All 974 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000686 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000686 | All 131 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000686 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000686 | Both versions give the same 20 recommendations for pH and salinity traits. All priority rows were identical. Haptocyst discharge still lacks a causal graph. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### What distinguishes this event from attachment alone?

identity: supported. Targets: traitmech:000686.

The observation follows the origin and final location of internal haptocyst material. Haptocysts at first contact in Acineta cannot establish the corresponding movement.

### Do marker binding and the fusion column provide independent evidence?

evidence: supported. Targets: traitmech:000686.

In the Klauke study the authors infer fusion from access of the marker. Treating the two readouts as independent would double count one observation.

### What do the numbers in the tables measure?

evidence: supported. Targets: traitmech:000686.

Table 1 reports cells analyzed for each row. Table 3 groups trichocyst release into intervals. The six paired rows compare conditions. They do not give six individual cells or a percentage of cells.

### Do the images track a single release event?

provenance: supported. Targets: traitmech:000686.

Figure 9 examines untriggered cells. Neither a time course for a single opening nor a sequence of events in Ephelota follows from comparing these images with the other studies.

### Does one membrane transition establish the definition of exocytosis across the class?

scope: unknown. Targets: traitmech:000686.

The membrane transition in Ephelota is compatible with an opening. The two suctorian summaries do not establish the same route in all haptocysts. The broad phenotype parent remains.

### Can the observed opening be assigned as the driver of release?

graph: unknown. Targets: traitmech:000686.

The structures reach another cell. The account does not explain what moves them there. In a different ciliate a marker reaches material that stays behind. Transferring trichocyst expansion to a haptocyst would require direct evidence.

## Findings

### release: The cause of outward release remains unresolved

major / open / confirmed; issue key: haptocyst-discharge-release-evidence.

The evidence locates internal structures on the prey surface. A change in membrane continuity alone cannot explain their movement. The origin of the stock, the initiating event and the physical or molecular cause of release in Ephelota remain open.

## Recommended Actions And Acceptance Checks

### trace-release

Review primary observations that identify the cause of outward release in the same species.

- Connect the cause to release with direct evidence and separate it from first contact and ingestion.
- Verify any protein identity or physical explanation independently. Attribute stock provenance only where a source identifies the stock.
- Identify the observation that links a change in the same haptocyst to movement of internal material beyond the surface. Distinguish external access from extrusion.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/haptocyst_discharge.yaml; Evidence for the phenotype and open question on movement | supports | The record now cites the location of structures outside Ephelota. The comparison concerns the interpretation of an opening. It supplies no new organism example. |
| endpoint | DOI:10.1515/znc-1984-7-821; Final clause in the English abstract preserved by NIES | supports | Structures previously inside a haptocyst attach to the prey surface. This locates some material outside the tentacle without establishing complete emptying or the time of perforation. |
| continuity | DOI:10.1515/znc-1984-7-821; Final two sentences in the same abstract | supports | The organelle membrane and the tentacle membrane are continuous during discharge. The author excludes fusion of the plasma membranes of the two cells. |
| contact | DOI:10.1007/BF00331480; German and English summaries, points 2 and 3 | context_only | First contact in Acineta does not locate any internal structure outside a haptocyst. The account of flow through a tube concerns movement into the tentacle. |
| counts | DOI:10.1016/s0143-4160(98)90030-6; Table 1 and notes b and d on page 352 | context_only | The three tnd1 rows show discharge absent and labeling present, with 4, 4 and 5 cells analyzed. Both tnd2 rows lack both responses. The authors use labeling to infer fusion. The two positive columns are therefore dependent. Cell counts are specific to each row. |
| release-scores | DOI:10.1016/s0143-4160(98)90030-6; Table 3 and notes b and c on page 353 | context_only | In all six paired comparisons the authors score membrane fusion in both groups. They score discharge as absent in tnd1. Three wild type rows report more than 33% through 66% of trichocysts released, and three report more than 66% through 100%. Each row describes a condition. The scores concern organelles and give neither a percentage of cells nor a count of independent trials. |
| images | DOI:10.1016/s0143-4160(98)90030-6; Figures 6 and 7 on page 354 and Figure 9 on page 356 | context_only | Fluorescent structures remain at the cortex in the tnd1 series, with some still apparent in the final panel. The surface view in 7c shows bright puncta. The authors identify these as retained tips. The wild type comparison lacks the corresponding puncta. Some retained material can be lost later. These images do not track the lifetime of an individual pore. Panels c and e show the membrane transition attributed to spontaneous fusion. These are untriggered cells. The micrographs cannot identify the fate of each fluorescent structure in Figure 6. |
| timing | PMID:7684653; Knoll et al., indexed abstract | context_only | The authors distinguish slow extrusion from subsequent resealing in Paramecium. Their study does not time either event in a haptocyst. |
| fracture | PMID:4629881; Satir et al., indexed abstract | context_only | The authors reconstruct changes in membrane geometry from different fracture faces. Some mucocysts discharged on fixation. The reconstruction does not establish a time course or natural trigger for Ephelota. |
| taxonomy | obo:ncbitaxon/2026-07-12/ncbitaxon.owl; NCBITaxon:398671, NCBITaxon:692520 and NCBITaxon:5885 | supports | Ephelota gemmipara and Acineta tuberosa belong to distinct orders of Suctoria. Paramecium caudatum belongs to a different class of ciliates. |
| archive | research/haptocyst_discharge-access-sources-2026-12-27.json; Source identities and extent of inspection | supports | Six source objects represent five studies. The PubMed record and primary PDF for Klauke and colleagues share a DOI. Only the Benwitz abstract describes internal structures reaching the prey in Ephelota. |
| prior | reviews/structured/20261226T202159Z-ephelota-membranes/review.yaml; Earlier open finding on release | context_only | The previous review resolved the species and distinguished outward release from inward flow. It left the cause of movement open. |

## Limits And Additional Notes

- For Ephelota the archived reproduction contains an abstract. The primary figures and methods were outside the material reviewed. Remaining contents, the timing of perforation, the origin of the stock and the cause of movement are unresolved.
- The two versions of the Acineta summary describe the same study. Klauke and colleagues supply one study through two sources. The trichocyst and mucocyst observations serve only to evaluate the inference from membrane continuity.
- The literature check was restricted to existing local material. A text search cannot evaluate unindexed image content. Uncached files, large archive members and other unreadable or unselected formats limit the search.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T171953Z-ephelota-external-material
kind: record
repository: CultureBotAI/TraitMech
title: Which observation places haptocyst material outside Ephelota?
started_at: '2026-12-27T17:08:53Z'
finished_at: '2026-12-27T17:19:53Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the updated excerpts with the archived
    summaries and checked the separate outcomes in the primary trichocyst tables and
    figures.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Benwitz locates internal haptocyst structures on the prey surface. Klauke
  and colleagues show that an external marker can reach trichocyst material that remains
  in the cell. The cause of outward movement in Ephelota remains unresolved.
scope:
  description: Check the direct observation of external material and the inference
    from membrane continuity.
  selection: The previous review left the physical cause of release open. A comparison
    in another ciliate separately scores discharge and membrane fusion.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000686
  exclusions:
  - target: Full Ephelota microscopy and methods
    reason: The archived reproduction contains the abstract.
  - target: Curation of other secretion records
    reason: The additional studies test the interpretation of a membrane opening.
source:
  git_revision: 95850a211f3e5d274f06214bfd858a45be402d72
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
    sha256: d44a566a183c0d72389b6b9b550b31121d754a29de445e87b77fc4eeb70cb209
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
  - path: dashboard/index.html
    sha256: f75edc8187abe9a3a899a64a279a547534148c547f80613f15c9ac0151c03673
    role: context
  - path: data/traits/physiology/exocytosis.yaml
    sha256: ccbd8c52cadaa7abec6567d1591b46d49109049f65c434c2bf1c3c6f367482b7
    role: context
  - path: data/traits/physiology/haptocyst_discharge.yaml
    sha256: 383b287210445fa7e77db4d9d02770800b2d6b8dd8d08289663c362a0eb49597
    role: target
  - path: data/traits/physiology/kinetocyst_discharge.yaml
    sha256: a62eed7064504f8b445a730431361084d5ef534585e9687ee3d5f588f1e51040
    role: context
  - path: data/traits/physiology/mucocyst_discharge.yaml
    sha256: 7dfaf1a798036eb1e2c08972b9447937768fd57f4064e76d18f6a95873ce7140
    role: context
  - path: data/traits/physiology/trichocyst_discharge.yaml
    sha256: 43d0d85f753adc9bd8e384ec838f328f42e9493431973506203b83e74ddc8280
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
  - path: history/records/haptocyst_discharge/2026-10-10T015213Z-codex-64152c.yaml
    sha256: 67045a9cc54ada58810e93c5ec2f93819adf70c59a59a40c576b18fa68abd66c
    role: context
  - path: history/records/haptocyst_discharge/2026-12-26T201558Z-codex-097251.yaml
    sha256: a82e2213b6b3bd6518467be86a97ab2cc299e029a840c04a6d25b9e045df92a2
    role: context
  - path: history/records/haptocyst_discharge/2026-12-27T171341Z-codex-a3356e.yaml
    sha256: b73dae18703a01c6b483fb41d8cd3d2ff51eee7b86e42b32cb0d2cafef277ea5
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
    sha256: ca769b88576fedbffc2d41051e4a60da762627bb2b68d7a992a9da4c4b580d61
    role: context
  - path: pages/category/ecology.html
    sha256: 03952b848bd94aec7d931c08b31a10b8c122aabcce7265fecc7bb0c38bf05041
    role: context
  - path: pages/category/environment.html
    sha256: 65e62b1cba58eb4d2fe4d111d4497c6a4d842868d1077cded317f6dc4bca8b0a
    role: context
  - path: pages/category/genomics.html
    sha256: 74cdd8f11be8594eeba9512ebc526cbde21300317e5f457002d1d09af88ef267
    role: context
  - path: pages/category/metabolism.html
    sha256: c359b5b6017cc76b6c6de5e8f51911794f3f87645d040b0168594daec5a49639
    role: context
  - path: pages/category/morphology.html
    sha256: a447e9a1b526aba36272e92f31f6d48ce27bb62e086a9d48b1aeafcfc08380d3
    role: context
  - path: pages/category/observation.html
    sha256: c3b90353009145f53694a61d3f4594522d39413df724130f39d2bb7bdea929d0
    role: context
  - path: pages/category/other.html
    sha256: 372829c7b796159bef8f5aadd573408b672c82e8b6e00d166bc8a40f52655e5c
    role: context
  - path: pages/category/physiology.html
    sha256: e0cece2be62ecd73c608e7690ff637ea1bb3b051408aa59be57080124421aac7
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 4431af653462d0af68ad990a7160270a878395a4a925ab5d190317fefe1429e5
    role: context
  - path: pages/category/upper.html
    sha256: 727ee5451cef1c9e2a49ef0191e403bf7e7754c5a26771bf5f1808838cf0b753
    role: context
  - path: pages/data/traits.json
    sha256: aa1ad89e73f1adb8ba3e5e647f06cdfb6221164952d9291ca2e0e04362d3ca2a
    role: context
  - path: pages/graph.html
    sha256: 139d3d42d792d3eefd464688646eed9d3624a6d4e6fd62fc027df3eac29709ca
    role: context
  - path: pages/index.html
    sha256: 9c871ae6a23439eacf1449d9fa5be7e93e04e35b112a47dadfa135e3cf8a7d83
    role: context
  - path: pages/map.html
    sha256: 899bfa4da2b426d6191c0403a16c79a502db0ce990bea86ea57d77ed5cbaa4b6
    role: context
  - path: pages/sequence-map.html
    sha256: 9ad0190c09b2ae39165060199726f08298919066e8540a6d0a2c7ab600dcacb9
    role: context
  - path: pages/traits/physiology/haptocyst_discharge.html
    sha256: ef70c9ebb85abbfef02424f0b5ac948da9318c5a0ffbca4f414b518a09b78940
    role: context
  - path: pages/umap.html
    sha256: fb2ef5c917a95a41c6a3057c73b21bbf9399b9cdd189dc7c8953f287507bdd80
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
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 47622eafef82f5ba47e10d78172993a31cec66135965acba0de2aedb8616a7b8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 446fe9482673515406b2e0aaf45f874caa092da2b8671aadd452dfce2b556b81
    role: context
  - path: research/exocytosis-causal-sources-2026-12-15.json
    sha256: 0ce1f821c34c1fd88c652cfb528ef282e2afd06f70962263791e617d5161341e
    role: context
  - path: research/haptocyst_discharge-access-research-2026-12-27.md
    sha256: d4134d7b95ff0aab53ad5aebef2636f04f8b448bfd531ce2a595b14b4f3b3c47
    role: context
  - path: research/haptocyst_discharge-access-sources-2026-12-27.json
    sha256: 7f363f0db7ab062a26a8f5810ceba5377e213c3fc9fda08a5d357e5d8d2a36bd
    role: context
  - path: research/haptocyst_discharge-mechanism-assessment-2026-12-17.json
    sha256: 24c4f8584f36846aa667d1b67a486a5f89f3f24ff6a1912f191d075db044ce5c
    role: context
  - path: research/haptocyst_discharge-mechanism-assessment-2026-12-17.md
    sha256: 1178286b5700554a6881ceaa95c14fdaf79e56ccf1b2bca5f8c38a3749fff00d
    role: context
  - path: research/haptocyst_discharge-membranes-research-2026-12-26.md
    sha256: 3be8b2277e11e693806ffa3827ee5d476c89b8053f18a9f4f286a4672e6238ca
    role: context
  - path: research/haptocyst_discharge-membranes-sources-2026-12-26.json
    sha256: 3b7eee5247bafb6be297a29eec54c281060ca196f10d95e8bad6fd8fadc24806
    role: context
  - path: research/trichocyst_discharge-expansion-sources-2026-12-27.json
    sha256: a96feeef9fbac329fe84efdb2eda0e366e784083a55f5fc0ac3d165e44eadb60
    role: context
  - path: reviews/structured/20261010T021647Z-haptocyst-discharge/review.md
    sha256: 9289dcb73273f15bc2cf3d0d30c18490d01979998ebcb7331fea085981e812a6
    role: context
  - path: reviews/structured/20261010T021647Z-haptocyst-discharge/review.yaml
    sha256: 15e7e11ec381f0b23716e92377c78ccb0aa7a4454cae4cd24076e9a8753ea976
    role: context
  - path: reviews/structured/20261226T090524Z-haptocyst-membranes/review.md
    sha256: aef21512478120167a9268f612bff34957f16ebe763c2aac1c102ba7f1f6f298
    role: context
  - path: reviews/structured/20261226T090524Z-haptocyst-membranes/review.yaml
    sha256: 1d3eecf9f6ce77d7e4bfdae27b8121864dd70c76e58eeb44aa0014215753ced1
    role: context
  - path: reviews/structured/20261226T202159Z-ephelota-membranes/review.yaml
    sha256: a5393c81f264b96d2194f7354e329674e3f2612767bdb920b1b841a3215ba013
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_haptocyst_discharge_trait.py
    sha256: cd235348e5768c1b651b28eefe00a9e9db3646ca22b3313262f0d6c4c44bed7c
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
  - path: tests/test_add_exocytosis_trait.py
    sha256: 4de4b7f54128ff3748aa81daf7e5209f81c777957dc767f727a99d1e0d2445d7
    role: context
  - path: tests/test_add_haptocyst_discharge_trait.py
    sha256: 735e222166e40c6dc37ba483be5b90043391aa8f69a52ee4414a50c75c0330c1
    role: context
  - path: tests/test_add_trichocyst_discharge_trait.py
    sha256: 3c9c89a57afb27931acf05f460b60575430c4caf155304e6c2ab2e2991efbde7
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
  target_id: traitmech:000686
  path: data/traits/physiology/haptocyst_discharge.yaml
  label: haptocyst discharge
  ownership_note: Check which observation places haptocyst material outside Ephelota.
    Test the inference from membrane continuity against independent ciliate observations
    without transferring their mechanisms.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 637 uses.
  target_ids:
  - traitmech:000686
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The open discussion distinguishes external access from outward release.
    All 1,073 other discussions are unchanged.
  target_ids:
  - traitmech:000686
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000686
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
  - traitmech:000686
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
  - traitmech:000686
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000686
  command: just validate data/traits/physiology/haptocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000686
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 453 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000686
  command: uv run --offline pytest -q --tb=short tests/test_add_haptocyst_discharge_trait.py
    tests/test_add_trichocyst_discharge_trait.py tests/test_add_exocytosis_trait.py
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
  - traitmech:000686
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000686
  command: just validate-strict data/traits/physiology/haptocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 974 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000686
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
  - traitmech:000686
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected a missing source reference, an
    invalid support value, an invalid discussion status and an invalid discussion
    kind.
  target_ids:
  - traitmech:000686
  command: Validate a trial record and check four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Six excerpts matched their archived sources. The single study of trichocysts
    represented by both a PDF and PubMed record remains a comparison only.
  target_ids:
  - traitmech:000686
  command: Compare the archived summaries, primary tables, figure panels and captions
    with the cited passages
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The direct observation, comparison, citation and discussion appear on the
    trait page. The species example and the other 1,129 records are unchanged.
  target_ids:
  - traitmech:000686
  command: Compare the rendered evidence and discussion with the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 974 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000686
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000686
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 131 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000686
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
  - traitmech:000686
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All priority rows were identical. Haptocyst discharge still lacks a causal graph.
    The two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000686
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/haptocyst_discharge.yaml
  locator: Evidence for the phenotype and open question on movement
  accessed_at: '2026-12-27T17:19:53Z'
  support: supports
  summary: The record now cites the location of structures outside Ephelota. The comparison
    concerns the interpretation of an opening. It supplies no new organism example.
  snapshot_sha256: 383b287210445fa7e77db4d9d02770800b2d6b8dd8d08289663c362a0eb49597
- evidence_id: endpoint
  kind: primary_source
  reference: DOI:10.1515/znc-1984-7-821
  locator: Final clause in the English abstract preserved by NIES
  accessed_at: '2026-12-27T17:19:53Z'
  support: supports
  summary: Structures previously inside a haptocyst attach to the prey surface. This
    locates some material outside the tentacle without establishing complete emptying
    or the time of perforation.
  snapshot_sha256: 07392bb9d5b8d34d6567f010635cbf325becb3d65de80c4a3a46d8911dc1a6be
- evidence_id: continuity
  kind: primary_source
  reference: DOI:10.1515/znc-1984-7-821
  locator: Final two sentences in the same abstract
  accessed_at: '2026-12-27T17:19:53Z'
  support: supports
  summary: The organelle membrane and the tentacle membrane are continuous during
    discharge. The author excludes fusion of the plasma membranes of the two cells.
  snapshot_sha256: 07392bb9d5b8d34d6567f010635cbf325becb3d65de80c4a3a46d8911dc1a6be
- evidence_id: contact
  kind: primary_source
  reference: DOI:10.1007/BF00331480
  locator: German and English summaries, points 2 and 3
  accessed_at: '2026-12-27T17:19:53Z'
  support: context_only
  summary: First contact in Acineta does not locate any internal structure outside
    a haptocyst. The account of flow through a tube concerns movement into the tentacle.
  snapshot_sha256: 0dd85c62b9e3416c69dc43e813b88266ed4eaa760323688ce3e475595a9b6b2f
- evidence_id: counts
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Table 1 and notes b and d on page 352
  accessed_at: '2026-12-27T17:19:53Z'
  support: context_only
  summary: The three tnd1 rows show discharge absent and labeling present, with 4,
    4 and 5 cells analyzed. Both tnd2 rows lack both responses. The authors use labeling
    to infer fusion. The two positive columns are therefore dependent. Cell counts
    are specific to each row.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: release-scores
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Table 3 and notes b and c on page 353
  accessed_at: '2026-12-27T17:19:53Z'
  support: context_only
  summary: In all six paired comparisons the authors score membrane fusion in both
    groups. They score discharge as absent in tnd1. Three wild type rows report more
    than 33% through 66% of trichocysts released, and three report more than 66% through
    100%. Each row describes a condition. The scores concern organelles and give neither
    a percentage of cells nor a count of independent trials.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: images
  kind: primary_source
  reference: DOI:10.1016/s0143-4160(98)90030-6
  locator: Figures 6 and 7 on page 354 and Figure 9 on page 356
  accessed_at: '2026-12-27T17:19:53Z'
  support: context_only
  summary: Fluorescent structures remain at the cortex in the tnd1 series, with some
    still apparent in the final panel. The surface view in 7c shows bright puncta.
    The authors identify these as retained tips. The wild type comparison lacks the
    corresponding puncta. Some retained material can be lost later. These images do
    not track the lifetime of an individual pore. Panels c and e show the membrane
    transition attributed to spontaneous fusion. These are untriggered cells. The
    micrographs cannot identify the fate of each fluorescent structure in Figure 6.
  snapshot_sha256: 89f41f0564bd60886f481964ebc059bf8e15f6e91d2c2e3c3db8a62c807bbe69
- evidence_id: timing
  kind: primary_source
  reference: PMID:7684653
  locator: Knoll et al., indexed abstract
  accessed_at: '2026-12-27T17:19:53Z'
  support: context_only
  summary: The authors distinguish slow extrusion from subsequent resealing in Paramecium.
    Their study does not time either event in a haptocyst.
  snapshot_sha256: 1773e536b9661f1b7df754e923d13ad57b9053d566547065eb4289a6e874cc42
- evidence_id: fracture
  kind: primary_source
  reference: PMID:4629881
  locator: Satir et al., indexed abstract
  accessed_at: '2026-12-27T17:19:53Z'
  support: context_only
  summary: The authors reconstruct changes in membrane geometry from different fracture
    faces. Some mucocysts discharged on fixation. The reconstruction does not establish
    a time course or natural trigger for Ephelota.
  snapshot_sha256: ad1e5b7644e6097406813fe8790dd5aa37c6b9dd4b437a66f5babc29a9a75809
- evidence_id: taxonomy
  kind: database
  reference: obo:ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: NCBITaxon:398671, NCBITaxon:692520 and NCBITaxon:5885
  accessed_at: '2026-12-27T17:19:53Z'
  support: supports
  summary: Ephelota gemmipara and Acineta tuberosa belong to distinct orders of Suctoria.
    Paramecium caudatum belongs to a different class of ciliates.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: archive
  kind: record_content
  reference: research/haptocyst_discharge-access-sources-2026-12-27.json
  locator: Source identities and extent of inspection
  accessed_at: '2026-12-27T17:19:53Z'
  support: supports
  summary: Six source objects represent five studies. The PubMed record and primary
    PDF for Klauke and colleagues share a DOI. Only the Benwitz abstract describes
    internal structures reaching the prey in Ephelota.
  snapshot_sha256: 7f363f0db7ab062a26a8f5810ceba5377e213c3fc9fda08a5d357e5d8d2a36bd
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261226T202159Z-ephelota-membranes/review.yaml
  locator: Earlier open finding on release
  accessed_at: '2026-12-27T17:19:53Z'
  support: context_only
  summary: The previous review resolved the species and distinguished outward release
    from inward flow. It left the cause of movement open.
  snapshot_sha256: a5393c81f264b96d2194f7354e329674e3f2612767bdb920b1b841a3215ba013
assessments:
- assessment_id: event
  area: identity
  topic: What distinguishes this event from attachment alone?
  outcome: supported
  summary: The observation follows the origin and final location of internal haptocyst
    material. Haptocysts at first contact in Acineta cannot establish the corresponding
    movement.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - record
  - endpoint
  - contact
  - taxonomy
- assessment_id: access
  area: evidence
  topic: Do marker binding and the fusion column provide independent evidence?
  outcome: supported
  summary: In the Klauke study the authors infer fusion from access of the marker.
    Treating the two readouts as independent would double count one observation.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - counts
  - release-scores
- assessment_id: scale
  area: evidence
  topic: What do the numbers in the tables measure?
  outcome: supported
  summary: Table 1 reports cells analyzed for each row. Table 3 groups trichocyst
    release into intervals. The six paired rows compare conditions. They do not give
    six individual cells or a percentage of cells.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - counts
  - release-scores
  - images
- assessment_id: time
  area: provenance
  topic: Do the images track a single release event?
  outcome: supported
  summary: Figure 9 examines untriggered cells. Neither a time course for a single
    opening nor a sequence of events in Ephelota follows from comparing these images
    with the other studies.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - images
  - timing
  - fracture
  - archive
- assessment_id: scope
  area: scope
  topic: Does one membrane transition establish the definition of exocytosis across
    the class?
  outcome: unknown
  summary: The membrane transition in Ephelota is compatible with an opening. The
    two suctorian summaries do not establish the same route in all haptocysts. The
    broad phenotype parent remains.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - continuity
  - contact
  - record
- assessment_id: cause
  area: graph
  topic: Can the observed opening be assigned as the driver of release?
  outcome: unknown
  summary: The structures reach another cell. The account does not explain what moves
    them there. In a different ciliate a marker reaches material that stays behind.
    Transferring trichocyst expansion to a haptocyst would require direct evidence.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - record
  - endpoint
  - continuity
  - images
  - release-scores
  - prior
findings:
- finding_id: release
  issue_key: haptocyst-discharge-release-evidence
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cause of outward release remains unresolved
  description: The evidence locates internal structures on the prey surface. A change
    in membrane continuity alone cannot explain their movement. The origin of the
    stock, the initiating event and the physical or molecular cause of release in
    Ephelota remain open.
  target_ids:
  - traitmech:000686
  field_paths:
  - causal_graphs
  - discussions#haptocyst-discharge-provenance-and-mechanism
  evidence_ids:
  - endpoint
  - continuity
  - images
  - release-scores
  - archive
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/haptocyst_discharge.yaml
    role: authoritative trait record
actions:
- action_id: trace-release
  description: Review primary observations that identify the cause of outward release
    in the same species.
  finding_ids:
  - release
  target_ids:
  - traitmech:000686
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/haptocyst_discharge.yaml
    role: authoritative trait record
  acceptance_checks:
  - Connect the cause to release with direct evidence and separate it from first contact
    and ingestion.
  - Verify any protein identity or physical explanation independently. Attribute stock
    provenance only where a source identifies the stock.
  - Identify the observation that links a change in the same haptocyst to movement
    of internal material beyond the surface. Distinguish external access from extrusion.
links:
- research/haptocyst_discharge-access-sources-2026-12-27.json
- research/haptocyst_discharge-access-research-2026-12-27.md
- history/records/haptocyst_discharge/2026-12-27T171341Z-codex-a3356e.yaml
- research/haptocyst_discharge-membranes-sources-2026-12-26.json
- research/haptocyst_discharge-membranes-research-2026-12-26.md
- research/trichocyst_discharge-expansion-sources-2026-12-27.json
- research/exocytosis-causal-sources-2026-12-15.json
- data/traits/upper/phenotype.yaml
- data/traits/physiology/trichocyst_discharge.yaml
- data/traits/physiology/exocytosis.yaml
- reviews/structured/20261226T202159Z-ephelota-membranes/review.yaml
- reviews/structured/20261226T090524Z-haptocyst-membranes/review.yaml
- reviews/structured/20261010T021647Z-haptocyst-discharge/review.yaml
limitations:
- For Ephelota the archived reproduction contains an abstract. The primary figures
  and methods were outside the material reviewed. Remaining contents, the timing of
  perforation, the origin of the stock and the cause of movement are unresolved.
- The two versions of the Acineta summary describe the same study. Klauke and colleagues
  supply one study through two sources. The trichocyst and mucocyst observations serve
  only to evaluate the inference from membrane continuity.
- The literature check was restricted to existing local material. A text search cannot
  evaluate unindexed image content. Uncached files, large archive members and other
  unreadable or unselected formats limit the search.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- ciliates
- haptocysts
```
