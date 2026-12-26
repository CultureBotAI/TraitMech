# Which ciliate shows haptocyst discharge?

- Review: 20261226T202159Z-ephelota-membranes
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T20:13:57Z
- Finished UTC: 2026-12-26T20:21:59Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Ephelota gemmipara is the species in which outward release was observed. The descriptions of first contact and attachment concern Acineta tuberosa. The source of the force in Ephelota and the identity of the experimental stock remain unknown.

## Scope And Provenance

Check the distinct claims about contact, membrane continuity and release and resolve the names in both studies.

Selection: The previous assessment explicitly left taxonomy and the mechanism open. The local taxonomy and original summaries allow species and event checks.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 161d252635ffb0736b5ce7b83377256e1e564fbe.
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
| audit uniprot | passed | True | traitmech:000686 | The incremental audit reused the checked inventory. The reviewed record introduces no protein or accession. |
| ground nodes | passed | True | traitmech:000686 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000686 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000686 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000686 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000686 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000686 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000686 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000686 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000686 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000686 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000686 | The dashboard reflects the new curation timestamp and 963 records with graphs. |
| focused tests | passed | True | traitmech:000686 | All 363 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000686 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000686 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000686 | The structural canonical example audit passed with live resolution disabled. The local taxonomy comparison is recorded separately. |
| discussion and provenance tests | passed | True | traitmech:000686 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000686 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The definition, hierarchy and original evidence excerpts are unchanged. |
| source check | passed | True | traitmech:000686 | Verified the NIES reproduction and the two language versions on the publisher page. Matched the names to taxonomic lineages. The DOI of the first paper follows the prior review. |
| product comparison | passed | True | traitmech:000686 | The example and excerpts appear on the record page. The discussion index reflects the new question and references. The graph audit remained unchanged. |
| qc | passed | True | traitmech:000686 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000686 | The 108 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000686 | The added species label matches the NCBI Taxonomy ontology from 12 July 2026. All 948 example IDs resolved. The same 91 label warnings occur on other records before and after this change. |
| Corpus priority tests | failed | False | traitmech:000686 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000686 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the haptocyst row changed, and it still requires a graph. |

## Scientific And Domain Assessments

### What distinguishes discharge?

identity: supported. Targets: traitmech:000686.

Internal material reaching the prey surface establishes release in the reported species. The source does not define all haptocyst release as a fusion pore process.

### Which species has a direct observation?

grounding: supported. Targets: traitmech:000686.

The title and abstract together support Ephelota gemmipara. The separate term for Acineta tuberosa resolves to a ciliate but does not supply another discharge observation.

### Does first contact identify a trigger?

evidence: supported. Targets: traitmech:000686.

The two descriptions of Acineta concern one study. Neither orders membrane changes in Ephelota or shows that contact alone is sufficient.

### What can be said about the stock?

scope: unknown. Targets: traitmech:000686.

Species identification supports a qualified species example. A culture accession, isolation site and native provenance remain unknown.

### What moves the material out?

graph: unknown. Targets: traitmech:000686.

Membrane continuity accompanies release. No direct driver or identified causal protein was established. The proposed inward transfer in a different organism cannot supply that missing step.

## Findings

### release: The cause of outward release remains unresolved

major / open / confirmed; issue key: haptocyst-discharge-release-evidence.

The summary reports a membrane transition and extracellular material in the ciliate. It does not establish what initiates discharge or moves the contents. The origin of the experimental stock remains open.

## Recommended Actions And Acceptance Checks

### trace-release

Review primary observations that identify the cause of outward release in the same species.

- Connect the cause to release with direct evidence and separate it from first contact and ingestion.
- Verify any protein identity or physical explanation independently. Attribute stock provenance only where a source identifies the stock.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/haptocyst_discharge.yaml; Definition, examples and open discussion of mechanism | supports | The class requires release to the exterior. Mere possession or attachment cannot qualify. The ID, physiological category, phenotype parent and proposed status are unchanged. |
| prior | reviews/structured/20261226T090524Z-haptocyst-membranes/review.yaml; Earlier assessment of culture provenance and membranes | context_only | The previous review left both taxonomy and stock origin unverified. The present name check only addresses the first of those gaps. |
| citation | reviews/structured/20261010T021647Z-haptocyst-discharge/review.yaml; Evidence item metadata | context_only | The initial review recorded an independent Crossref match to the 1984 paper. The NIES abstract lacks the DOI and this review did not repeat the network lookup. |
| species | DOI:10.1515/znc-1984-7-821; NIES reference 4538, article title and first sentence in Notes | supports | The title names Ephelota gemmipara. The author compares resting haptocysts with those discharging after contact. No culture identifier appears. |
| continuity | DOI:10.1515/znc-1984-7-821; English abstract, final two sentences | supports | Benwitz distinguishes organelle and tentacle membrane continuity from fusion of the two cells. Material from inside the organelle reaches the prey surface. |
| contact | DOI:10.1007/BF00331480; German Zusammenfassung, points 1 and 2 | supports | The German account identifies Acineta tuberosa and attributes first contact with the prey to haptocysts. |
| attachment | DOI:10.1007/BF00331480; English Summary, point 2 | context_only | The English account reports attachment. Neither version directly documents material leaving the haptocyst in this species. |
| inward | DOI:10.1007/BF00331480; English Summary and German Zusammenfassung, point 3 | context_only | A proposed explanation for intake concerns the inner tube. Inflow of material from prey differs in direction and substance from outward discharge. |
| taxa | NCBI Taxonomy ontology 2026-07-12; NCBITaxon:398671 and NCBITaxon:692520 through NCBITaxon:39462 | supports | Both names resolve at species rank within the ciliate subclass Suctoria. The two organisms belong to distinct orders. These labels do not identify experimental stocks. |
| homonym | NCBI Taxonomy ontology 2026-07-12; NCBITaxon:239360 and NCBITaxon:78690 | supports | Both genus records have Acineta as an exact synonym. The immediate parent of A. tuberosa is the ciliate genus. |
| boundary | data/traits/physiology/exocytosis.yaml; Exocytosis definition | context_only | The broader process record specifies a fusion pore. The summaries do not establish that feature throughout the haptocyst discharge class. |
| archive | Archived local sources and worktree; Text layers, identifiers, taxon names and spelling variants | unknown | The search recovered the same two summaries. A numeric match in an unrelated file referred to a line end position. No additional evidence linked a driver to release. |

## Limits And Additional Notes

- The two archived summaries do not identify experimental stocks or their origins. The example is limited to the species and observed event.
- The Benwitz abstract is reproduced by NIES. The DOI attribution relies on the earlier Crossref check in the original review. There was no new DOI lookup.
- The English and German summaries by Bardele and Grell concern a single study. Neither initial contact nor the proposed inward feeding route establishes the cause of discharge.
- Neither article was available here with complete methods and figures. The mechanism remains open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T202159Z-ephelota-membranes
kind: record
repository: CultureBotAI/TraitMech
title: Which ciliate shows haptocyst discharge?
started_at: '2026-12-26T20:13:57Z'
finished_at: '2026-12-26T20:21:59Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the two language versions, reread the original
    abstract reproduction, verified the taxonomy and checked the generated outputs.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Ephelota gemmipara is the species in which outward release was observed.
  The descriptions of first contact and attachment concern Acineta tuberosa. The source
  of the force in Ephelota and the identity of the experimental stock remain unknown.
scope:
  description: Check the distinct claims about contact, membrane continuity and release
    and resolve the names in both studies.
  selection: The previous assessment explicitly left taxonomy and the mechanism open.
    The local taxonomy and original summaries allow species and event checks.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000686
  exclusions:
  - target: Full methods and figure review
    reason: The archive provides summaries and metadata.
  - target: Other extrusive organelles
    reason: Sibling records inform boundaries only.
source:
  git_revision: 161d252635ffb0736b5ce7b83377256e1e564fbe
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
  - path: app/dashboard/priority.html
    sha256: 0a8efc9eb20ef191212030b59111d4d47c342b5dbe570bfb77a1c0ce547d35d5
    role: context
  - path: app/dashboard/priority.json
    sha256: 9927bf6fd4becbba26badfa7f219947b5fe405f21785bc5e03d62e2d3997e582
    role: context
  - path: app/discussions/data.js
    sha256: 0191bea08ebfb3d65c4abc8e36d244a1ab1b17fbef4bfef41e46f0d1cc252fbf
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
    sha256: 0d1b2d2ea2db576774159625651d96966c568fbddc783f3b08083d58cbaaa877
    role: context
  - path: data/traits/physiology/exocytosis.yaml
    sha256: ccbd8c52cadaa7abec6567d1591b46d49109049f65c434c2bf1c3c6f367482b7
    role: context
  - path: data/traits/physiology/haptocyst_discharge.yaml
    sha256: 10cda5738e472d2121fc8296a433362979634a734cc928adbacaf0531d8fbbad
    role: target
  - path: data/traits/physiology/kinetocyst_discharge.yaml
    sha256: 0e7c6d1b1f72d413f845a0bb2a10a8b60821e1dbb9cd9758b064c1691bea80a0
    role: context
  - path: data/traits/physiology/mucocyst_discharge.yaml
    sha256: 01fa93d47af8678cb058c0b4e4218978b7efc8c487bd2ce4c8ca29aa36038bd4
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
    sha256: fc393990fae4b133acb009ae3c376637ee2ae8b7d76dc16335349a019be2619a
    role: context
  - path: pages/category/ecology.html
    sha256: 1d2573c9d0aa70c7faa61ee92bb1f3e7b017c669bf4ce3d78b1e1bf138d906c8
    role: context
  - path: pages/category/environment.html
    sha256: 90e1d3d9eb7947fd383df557c4189ab4b7ef53841a08aa021b738fe074276d75
    role: context
  - path: pages/category/genomics.html
    sha256: dc468a9dfff9401ee38455677b20f504e1a6b1ad5153936c4b7f6ab0ab199364
    role: context
  - path: pages/category/metabolism.html
    sha256: 1f4b4f5ea341aec4ad55c8389186f7befd90a3497d2c6b2994eaf3ec9c7fe1e9
    role: context
  - path: pages/category/morphology.html
    sha256: aee8efbfcef78d51a330b13334b42785761e6548cf7bb4be3c9560a82c4affb3
    role: context
  - path: pages/category/observation.html
    sha256: 91aa9fcf9bf8a720977eacaafc4630876f81c00809b3597a59aaf6d3330156cf
    role: context
  - path: pages/category/other.html
    sha256: 374717b9613f53a67cef54cb7c22e9fa1d70fc07a8edf8ea2393bcff22f66041
    role: context
  - path: pages/category/physiology.html
    sha256: a87f5798cd3bb6bdb0ad4da12148ce780c51a904dcc1773cb6b22deccd113003
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 8430794cedf824d51ae69df1cea4f89c9b80dcf73a3459d933a23118b4afe46a
    role: context
  - path: pages/category/upper.html
    sha256: e9bc188027e5d6afdabdc984e56f9df19aba6b9e7cad8fbfb759af221f95f189
    role: context
  - path: pages/data/traits.json
    sha256: 9338ac6adacda559e9efad5b2b98a6aea644e0e8f9f8d0148d0a8d00d4438934
    role: context
  - path: pages/graph.html
    sha256: 62cc4c0320cd45cdd23c49c084fe014ca2509fc26bf205c98d09f8b0dd200e9f
    role: context
  - path: pages/index.html
    sha256: a72da746bae8863f433ddd32268744d7bffeee7a6dd3d96713aa82810ac3773a
    role: context
  - path: pages/map.html
    sha256: 68eb95600290688141768b3732ceebe5920e082317d4d0f838153f6df60876b8
    role: context
  - path: pages/sequence-map.html
    sha256: 4d91395caf5d92ed29524a140be7f15c17573b0be4b69588aefc2a1653c43bb4
    role: context
  - path: pages/traits/physiology/haptocyst_discharge.html
    sha256: b734e7d6058f190750d6520eeebbc7879d093819ac3213073f069ff1b02f79ae
    role: context
  - path: pages/umap.html
    sha256: fa029a4c1074722c1e852dc54be7865f1c08be8e8a3680cae222e9a2b3f29db6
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
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_haptocyst_discharge_trait.py
    sha256: cd235348e5768c1b651b28eefe00a9e9db3646ca22b3313262f0d6c4c44bed7c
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
  - path: tests/test_add_haptocyst_discharge_trait.py
    sha256: 735e222166e40c6dc37ba483be5b90043391aa8f69a52ee4414a50c75c0330c1
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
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
  path: data/traits/physiology/haptocyst_discharge.yaml
  target_id: traitmech:000686
  label: haptocyst discharge
  ownership_note: Resolve the two species and compare the original statements about
    first contact, outward release and membrane continuity. Assess the cause of release
    in the same organism.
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
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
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
  summary: The incremental audit reused the checked inventory. The reviewed record
    introduces no protein or accession.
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
  summary: The maintained command completed successfully.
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
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000686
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
  - traitmech:000686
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
  - traitmech:000686
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 363 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000686
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_haptocyst_discharge_trait.py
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
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000686
  command: just validate-strict data/traits/physiology/haptocyst_discharge.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The local taxonomy comparison is recorded separately.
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
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The definition,
    hierarchy and original evidence excerpts are unchanged.
  target_ids:
  - traitmech:000686
  command: .venv/bin/python .temp/causal-20261210/haptocyst-taxa-m5-v1712/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified the NIES reproduction and the two language versions on the publisher
    page. Matched the names to taxonomic lineages. The DOI of the first paper follows
    the prior review.
  target_ids:
  - traitmech:000686
  command: .venv/bin/python .temp/causal-20261210/haptocyst-taxa-m5-v1712/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The example and excerpts appear on the record page. The discussion index
    reflects the new question and references. The graph audit remained unchanged.
  target_ids:
  - traitmech:000686
  command: .venv/bin/python .temp/causal-20261210/haptocyst-taxa-m5-v1712/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000686
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 108 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000686
  command: .venv/bin/python .temp/causal-20261210/haptocyst-taxa-m5-v1712/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: The added species label matches the NCBI Taxonomy ontology from 12 July
    2026. All 948 example IDs resolved. The same 91 label warnings occur on other
    records before and after this change.
  target_ids:
  - traitmech:000686
  command: .venv/bin/python .temp/causal-20261210/haptocyst-taxa-m5-v1712/resolve.py
    --apply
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
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the haptocyst row changed, and it still requires a graph.
  target_ids:
  - traitmech:000686
  command: .venv/bin/python .temp/causal-20261210/haptocyst-taxa-m5-v1712/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/haptocyst_discharge.yaml
  locator: Definition, examples and open discussion of mechanism
  accessed_at: '2026-12-26T20:21:59Z'
  support: supports
  summary: The class requires release to the exterior. Mere possession or attachment
    cannot qualify. The ID, physiological category, phenotype parent and proposed
    status are unchanged.
  snapshot_sha256: 10cda5738e472d2121fc8296a433362979634a734cc928adbacaf0531d8fbbad
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T090524Z-haptocyst-membranes/review.yaml
  locator: Earlier assessment of culture provenance and membranes
  accessed_at: '2026-12-26T20:21:59Z'
  support: context_only
  summary: The previous review left both taxonomy and stock origin unverified. The
    present name check only addresses the first of those gaps.
  snapshot_sha256: 1d3eecf9f6ce77d7e4bfdae27b8121864dd70c76e58eeb44aa0014215753ced1
- evidence_id: citation
  kind: prior_review
  reference: reviews/structured/20261010T021647Z-haptocyst-discharge/review.yaml
  locator: Evidence item metadata
  accessed_at: '2026-12-26T20:21:59Z'
  support: context_only
  summary: The initial review recorded an independent Crossref match to the 1984 paper.
    The NIES abstract lacks the DOI and this review did not repeat the network lookup.
  snapshot_sha256: 15e7e11ec381f0b23716e92377c78ccb0aa7a4454cae4cd24076e9a8753ea976
- evidence_id: species
  kind: primary_source
  reference: DOI:10.1515/znc-1984-7-821
  locator: NIES reference 4538, article title and first sentence in Notes
  accessed_at: '2026-12-26T20:21:59Z'
  support: supports
  summary: The title names Ephelota gemmipara. The author compares resting haptocysts
    with those discharging after contact. No culture identifier appears.
  snapshot_sha256: 07392bb9d5b8d34d6567f010635cbf325becb3d65de80c4a3a46d8911dc1a6be
- evidence_id: continuity
  kind: primary_source
  reference: DOI:10.1515/znc-1984-7-821
  locator: English abstract, final two sentences
  accessed_at: '2026-12-26T20:21:59Z'
  support: supports
  summary: Benwitz distinguishes organelle and tentacle membrane continuity from fusion
    of the two cells. Material from inside the organelle reaches the prey surface.
  snapshot_sha256: 07392bb9d5b8d34d6567f010635cbf325becb3d65de80c4a3a46d8911dc1a6be
- evidence_id: contact
  kind: primary_source
  reference: DOI:10.1007/BF00331480
  locator: German Zusammenfassung, points 1 and 2
  accessed_at: '2026-12-26T20:21:59Z'
  support: supports
  summary: The German account identifies Acineta tuberosa and attributes first contact
    with the prey to haptocysts.
  snapshot_sha256: 0dd85c62b9e3416c69dc43e813b88266ed4eaa760323688ce3e475595a9b6b2f
- evidence_id: attachment
  kind: primary_source
  reference: DOI:10.1007/BF00331480
  locator: English Summary, point 2
  accessed_at: '2026-12-26T20:21:59Z'
  support: context_only
  summary: The English account reports attachment. Neither version directly documents
    material leaving the haptocyst in this species.
  snapshot_sha256: 0dd85c62b9e3416c69dc43e813b88266ed4eaa760323688ce3e475595a9b6b2f
- evidence_id: inward
  kind: primary_source
  reference: DOI:10.1007/BF00331480
  locator: English Summary and German Zusammenfassung, point 3
  accessed_at: '2026-12-26T20:21:59Z'
  support: context_only
  summary: A proposed explanation for intake concerns the inner tube. Inflow of material
    from prey differs in direction and substance from outward discharge.
  snapshot_sha256: 0dd85c62b9e3416c69dc43e813b88266ed4eaa760323688ce3e475595a9b6b2f
- evidence_id: taxa
  kind: authority
  reference: NCBI Taxonomy ontology 2026-07-12
  locator: NCBITaxon:398671 and NCBITaxon:692520 through NCBITaxon:39462
  accessed_at: '2026-12-26T20:21:59Z'
  support: supports
  summary: Both names resolve at species rank within the ciliate subclass Suctoria.
    The two organisms belong to distinct orders. These labels do not identify experimental
    stocks.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: homonym
  kind: authority
  reference: NCBI Taxonomy ontology 2026-07-12
  locator: NCBITaxon:239360 and NCBITaxon:78690
  accessed_at: '2026-12-26T20:21:59Z'
  support: supports
  summary: Both genus records have Acineta as an exact synonym. The immediate parent
    of A. tuberosa is the ciliate genus.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: boundary
  kind: record_content
  reference: data/traits/physiology/exocytosis.yaml
  locator: Exocytosis definition
  accessed_at: '2026-12-26T20:21:59Z'
  support: context_only
  summary: The broader process record specifies a fusion pore. The summaries do not
    establish that feature throughout the haptocyst discharge class.
  snapshot_sha256: ccbd8c52cadaa7abec6567d1591b46d49109049f65c434c2bf1c3c6f367482b7
- evidence_id: archive
  kind: search
  reference: Archived local sources and worktree
  locator: Text layers, identifiers, taxon names and spelling variants
  accessed_at: '2026-12-26T20:21:59Z'
  support: unknown
  summary: The search recovered the same two summaries. A numeric match in an unrelated
    file referred to a line end position. No additional evidence linked a driver to
    release.
  snapshot_sha256: 2f7a4e5f4f49ef9fd225aff6b42d005b8fbd172b0196616bcc379fbfea50840f
  search_scope: Read 4,966 local extractions including ignored paths and 1,486 additional
    local catalog objects. Searched names including Podophrya gemmipara, organelle
    terms and spelling variants, taxon identifiers and publication identifiers. Coverage
    excludes uncached files, unsupported formats, images and incomplete text layers.
assessments:
- assessment_id: scope
  area: identity
  topic: What distinguishes discharge?
  outcome: supported
  summary: Internal material reaching the prey surface establishes release in the
    reported species. The source does not define all haptocyst release as a fusion
    pore process.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - record
  - continuity
  - boundary
- assessment_id: taxon
  area: grounding
  topic: Which species has a direct observation?
  outcome: supported
  summary: The title and abstract together support Ephelota gemmipara. The separate
    term for Acineta tuberosa resolves to a ciliate but does not supply another discharge
    observation.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - taxa
  - homonym
  - contact
  - species
- assessment_id: timing
  area: evidence
  topic: Does first contact identify a trigger?
  outcome: supported
  summary: The two descriptions of Acineta concern one study. Neither orders membrane
    changes in Ephelota or shows that contact alone is sufficient.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - contact
  - attachment
  - species
- assessment_id: origin
  area: scope
  topic: What can be said about the stock?
  outcome: unknown
  summary: Species identification supports a qualified species example. A culture
    accession, isolation site and native provenance remain unknown.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - species
  - taxa
  - prior
- assessment_id: mechanism
  area: graph
  topic: What moves the material out?
  outcome: unknown
  summary: Membrane continuity accompanies release. No direct driver or identified
    causal protein was established. The proposed inward transfer in a different organism
    cannot supply that missing step.
  target_ids:
  - traitmech:000686
  evidence_ids:
  - continuity
  - inward
  - archive
findings:
- finding_id: release
  issue_key: haptocyst-discharge-release-evidence
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cause of outward release remains unresolved
  description: The summary reports a membrane transition and extracellular material
    in the ciliate. It does not establish what initiates discharge or moves the contents.
    The origin of the experimental stock remains open.
  target_ids:
  - traitmech:000686
  field_paths:
  - causal_graphs
  - discussions#haptocyst-discharge-provenance-and-mechanism
  evidence_ids:
  - species
  - continuity
  - contact
  - inward
  - archive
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
links:
- research/haptocyst_discharge-membranes-sources-2026-12-26.json
- research/haptocyst_discharge-membranes-research-2026-12-26.md
- history/records/haptocyst_discharge/2026-12-26T201558Z-codex-097251.yaml
- reviews/structured/20261010T021647Z-haptocyst-discharge/review.yaml
- research/haptocyst_discharge-mechanism-assessment-2026-12-17.json
- reviews/structured/20261226T090524Z-haptocyst-membranes/review.yaml
limitations:
- The two archived summaries do not identify experimental stocks or their origins.
  The example is limited to the species and observed event.
- The Benwitz abstract is reproduced by NIES. The DOI attribution relies on the earlier
  Crossref check in the original review. There was no new DOI lookup.
- The English and German summaries by Bardele and Grell concern a single study. Neither
  initial contact nor the proposed inward feeding route establishes the cause of discharge.
- Neither article was available here with complete methods and figures. The mechanism
  remains open.
tags:
- microbiology
- ciliates
- taxonomy
- haptocysts
```
