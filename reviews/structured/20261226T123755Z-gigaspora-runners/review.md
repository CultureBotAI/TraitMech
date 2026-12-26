# Does Gigaspora margarita need added myristate to form auxiliary cells?

- Review: 20261226T123755Z-gigaspora-runners
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T12:30:31Z
- Finished UTC: 2026-12-26T12:37:55Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

K-1 formed auxiliary cells in both groups. The report of longer runners with myristate cannot establish that swellings appeared more often. The microscopy study concerns a different isolate. The mechanism of local swelling remains open.

## Scope And Provenance

Distinguish the occurrence of auxiliary cells from hyphal extension in the reported comparison and verify the identity of each isolate.

Selection: A local search found a comparison outside the source list of the preceding microscopy review.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2e9d4cfadb267f67ed0515e6258327e8d5702275.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000671 | data/traits/morphology/fungal_auxiliary_cell_formation.yaml | maintained | fungal auxiliary cell formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000671 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000671 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000671 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000671 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000671 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000671 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000671 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000671 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000671 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000671 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000671 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000671 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000671 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000671 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000671 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000671 | The structural canonical example audit passed with live resolution disabled. The existing fungal example was unchanged. No new taxon identifier was assigned. |
| writer fixtures | passed | True | traitmech:000671 | All 20 tests passed for the original record writer and its isolated fixtures. Current evidence and the rendered record were checked separately. |
| candidate | passed | True | traitmech:000671 | Two new passages matched the archived Sugiura text. The earlier Kuga excerpt matched the PDF text after whitespace normalization. The record passed strict round-trip, graph, predicate, snippet and discussion checks. The existing canonical example passed structural checks. |
| source check | passed | True | traitmech:000671 | Verified the two source objects and the two original captures from which the Sugiura article text was extracted. Checked the methods for the isolate identifiers. |
| product comparison | passed | True | traitmech:000671 | Checked the example and source wording in the rendered page, the unchanged graph coverage, and the retained priority to build the missing graph. |
| qc | passed | True | traitmech:000671 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000671 | The 97 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which observations belong to each isolate?

identity: supported. Targets: traitmech:000671.

The growth comparison concerns K-1 (MAFF520052). The microscopy study identifies MAFF520054. Both studies concern Gigaspora margarita. Their different isolate identifiers preclude treating the microscopy as a time point in the growth comparison.

### What changed between the two groups?

scope: supported. Targets: traitmech:000671.

The authors describe longer runner hyphae with myristate. They report auxiliary cells under both conditions and no new spores in this isolate. This establishes formation without the supplement in the comparison. It does not establish equal cell numbers or an equivalent time of onset.

### Do the two studies identify the cause of local expansion?

graph: supported. Targets: traitmech:000671.

The microscopy establishes the presence of auxiliary cells on germ tubes. The separate comparison distinguishes hyphal extension from the occurrence of auxiliary cells. Neither observation traces a local change to the formation of a swelling.

## Findings

### swelling-onset: The cause of the initial swelling remains unresolved

major / open / confirmed; issue key: auxiliary-cell-formation-driver.

The K-1 comparison establishes the presence of cells without added myristate. Greater runner length does not identify a driver of local swelling. The microscopy concerned a different isolate and shows cells after formation.

## Recommended Actions And Acceptance Checks

### verify-swelling-onset

Review direct evidence of the onset of a swelling in a documented isolate when available.

- Trace a measured physical change or the activity of a verified protein to the onset of local swelling.
- Distinguish individual cells from clusters and account for total hyphal length in comparisons of frequency.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| sugiura | DOI:10.1073/pnas.2006948117; https://pmc.ncbi.nlm.nih.gov/articles/PMC7568319/ — Sugiura et al., PMC7568319. Results, archived lines 194 through 198, and Methods, line 277. | supports | The authors identify Gigaspora margarita K-1 as MAFF520052. They observed auxiliary cells in both groups and described longer runner hyphae with myristate. They saw no new spores in this isolate. The growth comparison does not measure the frequency of swelling. |
| kuga | doi:10.1111/j.1469-8137.2007.02345.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1469-8137.2007.02345.x — Kuga et al., fungal materials on pages 190 and 191 and Results on page 193. | supports | The microscopy study identifies MAFF520054 and reports auxiliary cells on germ tubes. This is a different isolate from K-1. The observations describe the cells after formation. |

## Limits And Additional Notes

- The Sugiura source is an archived extraction of article text. No original figure or supplement was examined in this follow-up. Its prior local receipt records pending publication. The offline catalog returned no matches for the two source identifiers. No new registration was attempted.
- The Kuga PDF check covered the isolate and formation on germ tubes. The two other unchanged record excerpts and the taxon label were outside the follow-up.
- The comparison establishes presence under both conditions. It cannot establish equal cell numbers, equal onset times, independence from endogenous lipids or the cause of the swelling.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T123755Z-gigaspora-runners
kind: record
repository: CultureBotAI/TraitMech
title: Does Gigaspora margarita need added myristate to form auxiliary cells?
started_at: '2026-12-26T12:30:31Z'
finished_at: '2026-12-26T12:37:55Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator matched the archived article text to both source
    captures and compared the isolate and outcome with the earlier microscopy paper.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: K-1 formed auxiliary cells in both groups. The report of longer runners with
  myristate cannot establish that swellings appeared more often. The microscopy study
  concerns a different isolate. The mechanism of local swelling remains open.
scope:
  description: Distinguish the occurrence of auxiliary cells from hyphal extension
    in the reported comparison and verify the identity of each isolate.
  selection: A local search found a comparison outside the source list of the preceding
    microscopy review.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000671
  exclusions:
  - target: Frequency or timing of formation
    reason: The comparison provides no direct counts or onset times for the two groups.
  - target: Other fungi and media
    reason: This comparison is specific to the reported conditions in K-1.
source:
  git_revision: 2e9d4cfadb267f67ed0515e6258327e8d5702275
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
    sha256: 7faade8a96a59ac7f793403fa7a86c74545811fb54cec57d251481a2cbd16976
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
    sha256: 228f62a14a36263fbe7389f7345e1eb58973baa32ddc35fc440fd9c6df0f80d6
    role: context
  - path: data/traits/morphology/fungal_arbuscule_formation.yaml
    sha256: 4057ca5a930476ebe1cfa3761294dba69072a603b77f3443d83bdba612b77c6c
    role: context
  - path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
    sha256: 89c70292118cd5d6a4090428b7a9bd228d44abe60d8a04f75e3fdafb7e7fe867
    role: target
  - path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    sha256: 7ea39406bccfa14a60ae35ddd489fc543be2857ea89c452ce8c33a66733b05f5
    role: context
  - path: data/traits/morphology/fungal_internal_mycorrhizal_vesicle_formation.yaml
    sha256: 59a79492d77b66c6afa12d376bdc5501e78ae16e89cd99f0daef9d8638addc54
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
  - path: history/records/fungal_auxiliary_cell_formation/2026-10-08T020855Z-codex-db1fc7.yaml
    sha256: f4b8b54f311407e965409b9c2ba4b4751585dff9f6b0f1a36dc3dcce57d841a1
    role: context
  - path: history/records/fungal_auxiliary_cell_formation/2026-12-26T085450Z-codex-381c14.yaml
    sha256: b16ceacdfdec56da802bb922fcc39add0fdf40b4eac254163fd4224b59c30811
    role: context
  - path: history/records/fungal_auxiliary_cell_formation/2026-12-26T123122Z-codex-6a07c5.yaml
    sha256: 4afa75233682e992019f8422213c7bbc7e07d3e4bfb3220003227d9cac581f48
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
    sha256: c27f9cc333f7a547e3b01260584fc34468fee37f24bdb2a414efa6ba07f7d9ba
    role: context
  - path: pages/category/ecology.html
    sha256: cb8dc6eac13239d734b913b539ac9d98cb17bee58396830c2af7b0da907325a6
    role: context
  - path: pages/category/environment.html
    sha256: 21b357bd77245cd50d31fde9406e822a626dae9162110a511c456f2b89c0021b
    role: context
  - path: pages/category/genomics.html
    sha256: f0d1487c0caa92657e0c75589deb21fb33e55ffb05154f85d154f67e01887606
    role: context
  - path: pages/category/metabolism.html
    sha256: f3e3b2949a05a1c535937b0858d50ea03635dc40f2a86b0a21b7ab4092128ed2
    role: context
  - path: pages/category/morphology.html
    sha256: bea1dbe6229af46f339c6cbb84b6f3a7670ddb637ef4b44eeefe1d0834973310
    role: context
  - path: pages/category/observation.html
    sha256: a0bfcf48268f0b9eb059cd8798750816e96e5486e3b685bee545390867075366
    role: context
  - path: pages/category/other.html
    sha256: 4e7c38413c166e74d5595781b6c61fbab87ce892eb20d47535219443528f233e
    role: context
  - path: pages/category/physiology.html
    sha256: 522edbef2a5edad6e6f14781ac43a18fe78dde6a641dfa3482345116bd0c2ebc
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 46311862e93f877c743cadd5824480d73dd80675cc032ea602c528c38e7b0593
    role: context
  - path: pages/category/upper.html
    sha256: e210a0e4ab55d1a1ec7386ae66b6b1d1c0193588d7aca544a5607b939f4aa37c
    role: context
  - path: pages/data/traits.json
    sha256: 87773f6e21012c1a3f69b38225614e5e930523957e5ab47ce89ac5a11a6f931a
    role: context
  - path: pages/graph.html
    sha256: 012ca9c26a6f8a1bf4183635ce79030b6c63acfc9dafda7ff91fcf95ff52a27e
    role: context
  - path: pages/index.html
    sha256: 1ecf6ab57404d007316946a8f8380447c6acc062ed7aed296ee736189f8c252b
    role: context
  - path: pages/map.html
    sha256: f8220d2ce9c867d71b877bbf74986952983b6bac6d0cd845aa9e9fcbbdbfff62
    role: context
  - path: pages/sequence-map.html
    sha256: 9e8902bae2dcf6ad3876958d2e1cb76cf8653e81c766e883bed2d452f16b854d
    role: context
  - path: pages/traits/morphology/fungal_auxiliary_cell_formation.html
    sha256: 1b1e77dd6e8f5f8930ec441b108b61b603631b3e38e53ecc80f32c8a5988ce9f
    role: context
  - path: pages/umap.html
    sha256: 1a1fb42660c7ff53948d73f7489aa9286ab32f4ffdb6f033c660d1cf890985e2
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 84f2e68d324484bd979dbcb4e2688897d9ffc339c2a123506ea80e53d2860209
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: c63cfbbaf5357d4341c13b63d4ccb179557e666c35c2c9c67a28761dd136ed50
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e827959b57901229e1ecc4da0b25f25fb9daa109074b22d5d044214c821668a5
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 256bb74788663cb9516637c879edb1ecc6e3d801ddb0c3fa9e77185362629af3
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c56a76fb7481a120b5c9fdf9b6cc717a28df39d27b473d9244da4aa41f91e5ca
    role: context
  - path: research/fungal_auxiliary_cell_formation-evidence-research-2026-12-26.md
    sha256: 56f055702693316ffb28911f2f27c1873e78898f17248571b814181965f356b1
    role: context
  - path: research/fungal_auxiliary_cell_formation-evidence-sources-2026-12-26.json
    sha256: 5cfcb30c473c0870819f7ca2a55dd9bb24e14195186620957eaeb96fceae5882
    role: context
  - path: research/fungal_auxiliary_cell_formation-mechanism-assessment-2026-12-17.json
    sha256: 01d19af9ecc6a8e41e3bc3c4a4b1087a37e7d71b751aaea8bc5ad653b96baf96
    role: context
  - path: research/fungal_auxiliary_cell_formation-mechanism-assessment-2026-12-17.md
    sha256: 36ee3bae7c728666ff69fc1c2726be5d915d1f854272636f31ef333934aa1c6e
    role: context
  - path: research/fungal_auxiliary_cell_formation-media-research-2026-12-26.md
    sha256: a35073fb2c35baf3d5de85ee862b47e9cfde457f66e427e65078e5efd98557ae
    role: context
  - path: research/fungal_auxiliary_cell_formation-media-sources-2026-12-26.json
    sha256: 49229cc143d659002289c062c9f78ebdc786de37f1390de2083e807574100e96
    role: context
  - path: reviews/structured/20261226T090102Z-gigaspora-auxiliary-cell-sections/review.md
    sha256: 4ad04d9ac8e7cd5c40a589027b9467ada17251dfcc3f460de50672d81e918b03
    role: context
  - path: reviews/structured/20261226T090102Z-gigaspora-auxiliary-cell-sections/review.yaml
    sha256: 6d53987c781c52f01cc6d8bba975d9c2cdb2c5df3b3e8443ffc3705e68fa844d
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_fungal_auxiliary_cell_formation_trait.py
    sha256: 798ef4ece0d4cfbe2372e86cb6c3eeced6f5c4aa098f8fb1ce6e8f281bb41e63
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
  - path: tests/test_add_fungal_auxiliary_cell_formation_trait.py
    sha256: ca326b50681b140555207571cc41564aac01e0859760a3c7da82b1c2c79e3078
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
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
  target_id: traitmech:000671
  label: fungal auxiliary cell formation
  ownership_note: Check which evidence concerns development of an external fungal
    swelling and which concerns internal vesicles or the contents of mature cells.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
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
  - traitmech:000671
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000671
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
  - traitmech:000671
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
  - traitmech:000671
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
  - traitmech:000671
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
  - traitmech:000671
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
  - traitmech:000671
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000671
  command: just validate-strict data/traits/morphology/fungal_auxiliary_cell_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing fungal example was unchanged. No new taxon identifier was assigned.
  target_ids:
  - traitmech:000671
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: writer-fixtures
  name: writer fixtures
  status: passed
  required: true
  summary: All 20 tests passed for the original record writer and its isolated fixtures.
    Current evidence and the rendered record were checked separately.
  target_ids:
  - traitmech:000671
  command: uv run --offline pytest -q --tb=short tests/test_add_fungal_auxiliary_cell_formation_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: Two new passages matched the archived Sugiura text. The earlier Kuga excerpt
    matched the PDF text after whitespace normalization. The record passed strict
    round-trip, graph, predicate, snippet and discussion checks. The existing canonical
    example passed structural checks.
  target_ids:
  - traitmech:000671
  command: .venv/bin/python .temp/causal-20261210/auxiliary-media-m5-v1668/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified the two source objects and the two original captures from which
    the Sugiura article text was extracted. Checked the methods for the isolate identifiers.
  target_ids:
  - traitmech:000671
  command: .venv/bin/python .temp/causal-20261210/auxiliary-media-m5-v1668/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the example and source wording in the rendered page, the unchanged
    graph coverage, and the retained priority to build the missing graph.
  target_ids:
  - traitmech:000671
  command: .venv/bin/python .temp/causal-20261210/auxiliary-media-m5-v1668/verify_products.py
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
  - traitmech:000671
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 97 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000671
  command: .venv/bin/python .temp/causal-20261210/auxiliary-media-m5-v1668/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: sugiura
  kind: primary_source
  reference: DOI:10.1073/pnas.2006948117
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7568319/ — Sugiura et al., PMC7568319.
    Results, archived lines 194 through 198, and Methods, line 277.
  accessed_at: '2026-12-26T12:30:31Z'
  support: supports
  summary: The authors identify Gigaspora margarita K-1 as MAFF520052. They observed
    auxiliary cells in both groups and described longer runner hyphae with myristate.
    They saw no new spores in this isolate. The growth comparison does not measure
    the frequency of swelling.
  snapshot_sha256: 04fa251928f1993e761573386d549367ddf09643847165ec1ef8bf79c31e7f5a
- evidence_id: kuga
  kind: primary_source
  reference: doi:10.1111/j.1469-8137.2007.02345.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1469-8137.2007.02345.x
    — Kuga et al., fungal materials on pages 190 and 191 and Results on page 193.
  accessed_at: '2026-12-26T12:30:31Z'
  support: supports
  summary: The microscopy study identifies MAFF520054 and reports auxiliary cells
    on germ tubes. This is a different isolate from K-1. The observations describe
    the cells after formation.
  snapshot_sha256: d8d77381b708645d2d27f2e5228ac6fa09d66821e0c9c67f4e761fc2f8649a01
assessments:
- assessment_id: isolates
  area: identity
  topic: Which observations belong to each isolate?
  outcome: supported
  summary: The growth comparison concerns K-1 (MAFF520052). The microscopy study identifies
    MAFF520054. Both studies concern Gigaspora margarita. Their different isolate
    identifiers preclude treating the microscopy as a time point in the growth comparison.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - sugiura
  - kuga
- assessment_id: outcome
  area: scope
  topic: What changed between the two groups?
  outcome: supported
  summary: The authors describe longer runner hyphae with myristate. They report auxiliary
    cells under both conditions and no new spores in this isolate. This establishes
    formation without the supplement in the comparison. It does not establish equal
    cell numbers or an equivalent time of onset.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - sugiura
- assessment_id: onset
  area: graph
  topic: Do the two studies identify the cause of local expansion?
  outcome: supported
  summary: The microscopy establishes the presence of auxiliary cells on germ tubes.
    The separate comparison distinguishes hyphal extension from the occurrence of
    auxiliary cells. Neither observation traces a local change to the formation of
    a swelling.
  target_ids:
  - traitmech:000671
  evidence_ids:
  - kuga
  - sugiura
findings:
- finding_id: swelling-onset
  issue_key: auxiliary-cell-formation-driver
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cause of the initial swelling remains unresolved
  description: The K-1 comparison establishes the presence of cells without added
    myristate. Greater runner length does not identify a driver of local swelling.
    The microscopy concerned a different isolate and shows cells after formation.
  target_ids:
  - traitmech:000671
  field_paths:
  - causal_graphs
  - discussions#fungal-auxiliary-cell-function
  evidence_ids:
  - sugiura
  - kuga
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
    role: authoritative trait record
actions:
- action_id: verify-swelling-onset
  description: Review direct evidence of the onset of a swelling in a documented isolate
    when available.
  finding_ids:
  - swelling-onset
  target_ids:
  - traitmech:000671
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Trace a measured physical change or the activity of a verified protein to the
    onset of local swelling.
  - Distinguish individual cells from clusters and account for total hyphal length
    in comparisons of frequency.
links:
- research/fungal_auxiliary_cell_formation-media-sources-2026-12-26.json
- research/fungal_auxiliary_cell_formation-media-research-2026-12-26.md
- history/records/fungal_auxiliary_cell_formation/2026-12-26T123122Z-codex-6a07c5.yaml
- reviews/structured/20261226T090102Z-gigaspora-auxiliary-cell-sections/review.yaml
- research/fungal_auxiliary_cell_formation-evidence-sources-2026-12-26.json
- research/fungal_auxiliary_cell_formation-evidence-research-2026-12-26.md
limitations:
- The Sugiura source is an archived extraction of article text. No original figure
  or supplement was examined in this follow-up. Its prior local receipt records pending
  publication. The offline catalog returned no matches for the two source identifiers.
  No new registration was attempted.
- The Kuga PDF check covered the isolate and formation on germ tubes. The two other
  unchanged record excerpts and the taxon label were outside the follow-up.
- The comparison establishes presence under both conditions. It cannot establish equal
  cell numbers, equal onset times, independence from endogenous lipids or the cause
  of the swelling.
tags:
- microbiology
- morphology
- mycorrhiza
```
