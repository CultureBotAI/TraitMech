# What evidence distinguishes ring closure from later maturation?

- Review: 20261226T173236Z-nonconstricting-ring-closure
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T17:23:42Z
- Finished UTC: 2026-12-26T17:32:36Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The study that names Dactylellina leptospora reports increases for four other species. A separate comparison shows a closed but immature constricting ring. Neither establishes how the nonconstricting ring closes.

## Scope And Provenance

Review the evidence of ring formation separately from appearance and maturity.

Selection: The record lacks a graph. Its original quoted caption concerns a completed ring, while the notes refer to a longer developmental series.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7343eb208fff787ecc37d32cef5971d62bbcc3a9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000680 | data/traits/morphology/fungal_nonconstricting_ring_trap_formation.yaml | maintained | fungal nonconstricting-ring trap formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000680 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000680 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000680 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000680 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000680 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000680 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000680 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000680 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000680 | The incremental audit reused the checked inventory. The discussion introduces no new protein or accession. |
| ground nodes | passed | True | traitmech:000680 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000680 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000680 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000680 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000680 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000680 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000680 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000680 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000680 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000680 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000680 | The dashboard reflects the new curation timestamp and 957 records with graphs. |
| focused tests | passed | True | traitmech:000680 | All 444 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes and the two ring writers and their shared parent writer. |
| history recheck | passed | True | traitmech:000680 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000680 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000680 | The structural canonical example audit passed with live resolution disabled. The existing example was preserved. |
| discussion and provenance tests | passed | True | traitmech:000680 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000680 | The dry run, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. All three new quotations match the archived text. |
| source check | passed | True | traitmech:000680 | Checked the published fungal strain list and the comparison on the preceding page. Compared the original Figure 1 with its legend. The two earlier passages remain historical. |
| product comparison | passed | True | traitmech:000680 | The page retains all three excerpts and their explanations. The species example and priority are preserved. The earlier question about the parent remains resolved. |
| qc | passed | True | traitmech:000680 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000680 | The 110 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Does the shape of an open loop identify the trait?

identity: supported. Targets: traitmech:000680.

The defining distinction concerns the behavior of the ring cells. In the comparison, an immature constricting ring also has an open center. The parent and the two ring types remain distinct.

### Which observation does the caption document?

evidence: supported. Targets: traitmech:000680.

The caption quoted in two records describes a ring in use. The earlier review attributes the developmental observations to the larger series. The shared caption supplies one observation. It cannot show the origin of the junction.

### Does the named fungus have a reported response in the comparison?

evidence: supported. Targets: traitmech:000680.

The strain list includes D. leptospora. The four reported increases concern different species. A missing result cannot establish either an increase or its absence. The new source provides no link to the TGU isolate.

### Do panels l and m follow one ring?

scope: supported. Targets: traitmech:000680.

The published figure presents separate examples of escape and capture. The images of an immature constricting ring establish why an uninflated appearance can be misleading. They cannot demonstrate the path to closure in the target class.

### Which process drives closure of the nonconstricting ring?

graph: unknown. Targets: traitmech:000680.

The historical account of tip contact leaves its cause unanswered. The new comparisons do not identify a physical driver or link a protein directly to closure in that organism.

## Findings

### closure: The cause of nonconstricting ring closure is unresolved

major / open / confirmed; issue key: nonconstricting-ring-closure-evidence.

The available observations distinguish a closed loop from a mature constricting ring. The species list provides no measurement of closure. The earlier Figure 8 caption shows the completed ring, and the original time series was unavailable for direct inspection.

## Recommended Actions And Acceptance Checks

### review-closure

Review direct observations of closure in the same identified nonconstricting ring.

- Separate the evidence of tip contact and union from later observations of a completed ring. Preserve the taxon and isolate limits.
- A physical explanation requires direct evidence that the proposed process closes the loop. A molecular explanation also needs verified protein identity and evidence of function for this phenotype.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/fungal_nonconstricting_ring_trap_formation.yaml; Definition, example and open question on ring closure | supports | The TGU example concerns Dactylellina leptospora. The original sources describe the completed structure and report that two trap shapes occur in another species. |
| first | history/records/fungal_nonconstricting_ring_trap_formation/2026-10-08T124442Z-codex-b0c1bd.yaml; First review of the two publications | supports | The earlier curator inspected the microscopy paper and figures. The second paper was available only as an abstract. |
| caption | research/traits/morphology/fungal_nematode_trap_formation-source-verification.json; Figure 8, page 418, verification row for Saikawa and Takahashi | supports | The earlier curator found the caption in the paper. The exact search in the native service was unresolved. The receipt distinguishes Figures 8 to 14 from the images of the other species. |
| reuse | research/fungal_nematode_trap_formation-causal-sources-2026-12-14.json; Fourth historical evidence item | supports | The parent quotes the same caption as the child. The later review records that it did not check that caption anew. |
| scope | history/records/fungal_nonconstricting_ring_trap_formation/2026-10-13T133328Z-codex-209ef5.yaml; Parent assignment | supports | The direct parent concerns trap formation. A shape alone cannot establish the defining developmental process. |
| strain | doi:10.1111/lam.12557; Page 352, end of the fungal list and Figure 1 | supports | The printed list names Dactylellina leptospora YMF1.01460. The figure concerns Arthrobotrys oligospora. |
| reported | doi:10.1111/lam.12557; Page 351, results for the eleven additional fungi | supports | Four increases are attributed to other species. The authors identify the ring example there as constricting. The list gives no separate measurement for D. leptospora. |
| legend | doi:10.1038/s41467-023-43235-w; Figure 1 legend, panels a, l and m | supports | The authors distinguish an immature constricting ring from a mature one. They identify two junctions in the series showing formation. |
| panels | source:pmc:41467_2023_43235_Fig1_HTML; Original Figure 1, panels a, l and m | supports | A loop is already closed in the frame labeled immature. The escape and capture sequences appear in separate rows. The panels cannot establish a developmental sequence for a nonconstricting ring. |
| search | Local search for the two original studies and evidence of ring formation; Local article archives, the metadata catalog, the recorded PDF digest and the two target citations | unknown | The Su paper lists the species. Three other articles mention the class in broader comparisons. The original two papers were unavailable for a fresh comparison. |

## Limits And Additional Notes

- The earlier reviewers inspected the microscopy paper. Its recorded figure caption matches the original record. Its PDF was unavailable for fresh comparison. The other original study remains abstract only.
- The species list and summary of other strains cannot determine a response in the listed isolate. The comparator images concern a different type of ring.
- No observation checked here establishes the cause of closure in the target. Protein identity, strain continuity and current taxonomy remain unverified.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T173236Z-nonconstricting-ring-closure
kind: record
repository: CultureBotAI/TraitMech
title: What evidence distinguishes ring closure from later maturation?
started_at: '2026-12-26T17:23:42Z'
finished_at: '2026-12-26T17:32:36Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the original printed pages with the strain
    list and the published figure with its caption. Both historical passages were
    checked against the earlier records.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The study that names Dactylellina leptospora reports increases for four other
  species. A separate comparison shows a closed but immature constricting ring. Neither
  establishes how the nonconstricting ring closes.
scope:
  description: Review the evidence of ring formation separately from appearance and
    maturity.
  selection: The record lacks a graph. Its original quoted caption concerns a completed
    ring, while the notes refer to a longer developmental series.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000680
  exclusions:
  - target: Original microscopy series and second publication
    reason: The two original works were unavailable. The review retains the earlier
      source limits. No renewed taxonomic resolution.
  - target: Other developmental processes, videos and raw assays
    reason: The comparison concerns interpretation of the published panels. It does
      not assess other phenotypes, measure events from the movies or assign molecular
      function.
source:
  git_revision: 7343eb208fff787ecc37d32cef5971d62bbcc3a9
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
    sha256: a1f14278ac79efb51fed7b8aeab2a66d5af8618c7c94653a8f8d691d5c213b22
    role: context
  - path: app/discussions/data.js
    sha256: 11cb7501b44aae87c1b60bbb4eadb6ecadf05c9527a8af3b6a4077ad3a1bec25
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
    sha256: 5a147656aacafeef708a98dbb2362622a3417bf67b7af40bccc4f76b24737b52
    role: context
  - path: data/traits/morphology/fungal_adhesive_column_trap_formation.yaml
    sha256: a022b3734670b147e5390f2253e245639ce8b1792f0ff0618a82beee082dfdbe
    role: context
  - path: data/traits/morphology/fungal_adhesive_knob_trap_formation.yaml
    sha256: d831c127afa8763deab1e0a98c717382db6ecfac61ab98dbc9cdd735091725d5
    role: context
  - path: data/traits/morphology/fungal_constricting_ring_formation.yaml
    sha256: 09ce021ee0025ffd5544da9e60feab1257bd4f6f0391f30901aa01c4c7692dd9
    role: context
  - path: data/traits/morphology/fungal_nematode_trap_formation.yaml
    sha256: 78d5d0ef7799ec97128b594d26067c98bfc1779c620dcb06ad7e01b6d7dee48f
    role: context
  - path: data/traits/morphology/fungal_nonconstricting_ring_trap_formation.yaml
    sha256: 9e80618a7b3115656184be653afe5052f29b58e5e56a64cbb349ae26d0af76e1
    role: target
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
  - path: history/records/fungal_nematode_trap_formation/2026-10-13T133323Z-codex-8ec347.yaml
    sha256: d032dc1a1dd6641b3005a4a6fe408f8ae01b9df9c1e15286a73ca04c754bb7b7
    role: context
  - path: history/records/fungal_nematode_trap_formation/2026-12-14T195127Z-codex-8f7cc0.yaml
    sha256: a72da5776905cac767913f3be7f235d2d977211002ec3be34229500726ebae29
    role: context
  - path: history/records/fungal_nematode_trap_formation/2026-12-14T200029Z-codex-dae79e.yaml
    sha256: ec62e6e07019a732039a3855b8a7f9e4c071d8a268684bf185e8baf732bf5a41
    role: context
  - path: history/records/fungal_nonconstricting_ring_trap_formation/2026-10-08T124442Z-codex-b0c1bd.yaml
    sha256: 19daeafcf6702be44eec2b0851f56774da940da1c93208518fc43a2b5db576eb
    role: context
  - path: history/records/fungal_nonconstricting_ring_trap_formation/2026-10-13T133328Z-codex-209ef5.yaml
    sha256: a635d268c8e3583de127f97215a7eee6ec596a56b64b267c4fcaa5b3812e75a5
    role: context
  - path: history/records/fungal_nonconstricting_ring_trap_formation/2026-12-26T172711Z-codex-fa7562.yaml
    sha256: fdb8af731fa2958c1ff556520a5964d810140e02a91b0c9278b76f15b37005fa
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
    sha256: a05a92e82d5c7becd45a779e55a6c73e8a38efc4c46e66cb7840af694fe124d6
    role: context
  - path: pages/category/ecology.html
    sha256: 190908dc5825f93f54e4f1e3aec8341281dfddc2b6aa0d4cff4163500d2a086e
    role: context
  - path: pages/category/environment.html
    sha256: 7f1e682c252139a708b03d451ba6059bb5baca783e76a593c2f2b12412d1577e
    role: context
  - path: pages/category/genomics.html
    sha256: 375518e065a08ca0bd7a47cfbcae3f771e6fbb16cb2e8a28693b7e81b2ae85d7
    role: context
  - path: pages/category/metabolism.html
    sha256: a0635a9ece7c1c99e6598ab137f1efdaf17a3c837def7480d0127d58229eed28
    role: context
  - path: pages/category/morphology.html
    sha256: 399be5cd1e2f0a9d31ea0522b9ba9426286ace235a7b7b5553ef005b4d06a843
    role: context
  - path: pages/category/observation.html
    sha256: 6ba8d86b10d1bfeb9d32598ae58493ec2e7c9db7635c6cd4f8ec822e6052f4bd
    role: context
  - path: pages/category/other.html
    sha256: 08dbd4e162b333b10422e7ddd2373e5e25814b4f6be0f912372c4c18d7f8f811
    role: context
  - path: pages/category/physiology.html
    sha256: 17699ad4c8c9cf4cc1b52a55ef449933b62d8c324592d9adae126536445dae66
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 5023b7701ca8783319f109eb3c4bc3c6009989a81409b875ecc9dfe4201855a4
    role: context
  - path: pages/category/upper.html
    sha256: f7aeb97d4fed7a89a95d6315b7d65cfdc319702b3896d15fb47d9f2782cfa0f7
    role: context
  - path: pages/data/traits.json
    sha256: 9ebb4400119aa314e9243c365612a39c0b3ee76f09f0d8b9fc94b200c109563b
    role: context
  - path: pages/graph.html
    sha256: bf878841bb582fb91c4816839f30b140777b26247eda7e6319424b75e4fbb148
    role: context
  - path: pages/index.html
    sha256: 75e48e55394ec16c12c68d10fc2c46b07a46f547bd489a4099a4bb4b8ff8f25a
    role: context
  - path: pages/map.html
    sha256: 674e4060818cef41558668d17ded52d6a2df238d9260c0f8cac6de2e9b47e8dd
    role: context
  - path: pages/sequence-map.html
    sha256: e86615695cd845725f623c7ffb7aa7eb54bc034beed5ea5de31b590a0ce020c6
    role: context
  - path: pages/traits/morphology/fungal_nonconstricting_ring_trap_formation.html
    sha256: d4b400f5d900af07c429aec15b0bfa77975ec5941d0dcd8e1c8f43a7739075ef
    role: context
  - path: pages/umap.html
    sha256: 6a5f2eb55a1492cdf34180ff1b111924fd57d957b410b8ff5ac1f2dfa4e5686b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e61bf213feb60676b8cd2a7a991f1c12a178da6406cd2583a4c02d08188bcce2
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b740da1a2f3eecfd53732bde0b20cb04bb7ec3c1c25c2fdb726267687f93e15b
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
  - path: research/constricting-ring-causal-curation-2026-12-10.md
    sha256: 8d97b1b75914cc94910ca5fbda0ed93dfdd0ceee37d969d95c80fcb7a80d57f2
    role: context
  - path: research/constricting-ring-causal-sources-2026-12-10.json
    sha256: 5d796d24b62cb50b2e0a4d4707dd4ea8ef416c7123aa8183f91d718607273adb
    role: context
  - path: research/fungal_adhesive_column_trap_formation-causal-sources-2026-12-13.json
    sha256: ac2d4366af76ee32a0f1d72654cb80acbfd6557574fe012e26f277dd43c24ba5
    role: context
  - path: research/fungal_nematode_trap_formation-causal-sources-2026-12-14.json
    sha256: f708e6b3683fb37fe328da34361fcbdf882760f78e780b04fe7c4d3f82602443
    role: context
  - path: research/fungal_nonconstricting_ring_trap_formation-closure-research-2026-12-26.md
    sha256: 2b284fab5b082f30b5706e0e16e1164a5b07ece7510bf44d0025f6059100b316
    role: context
  - path: research/fungal_nonconstricting_ring_trap_formation-closure-sources-2026-12-26.json
    sha256: 89e42a34a67be90a72fdddbdff96eb89369c7c02cdbf1fad03fc49242a870bd5
    role: context
  - path: research/traits/morphology/fungal_nematode_trap_formation-source-verification.json
    sha256: 7916da4542f094807d479014ebbfdeacccfe061269aac6762b85a37ce5b6fc55
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_constricting_ring_trait.py
    sha256: 3862275b91d6ddc79eba5b31a7211c2985d35eb8b9ed085961bd3729211ac274
    role: context
  - path: scripts/add_fungal_nematode_trap_formation_trait.py
    sha256: df8b984d5368094578dade6774595a8cf7c62583b2820dc9054fd91b5b4e0892
    role: context
  - path: scripts/add_nonconstricting_ring_trait.py
    sha256: 9f454df79778bbbcdcb75355a9e324d6ebb8b55b2eeb3e8163596a137e367dc3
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
  - path: tests/test_add_constricting_ring_trait.py
    sha256: 9367095cb46fa50fdee917fa765709be81af6f13c39bbd9e0f38526f1ffff717
    role: context
  - path: tests/test_add_fungal_nematode_trap_formation_trait.py
    sha256: 5fd3130dc9802c1ecfa3c908780d2dc6f9ed2a1d69a139b67214427fcb4ffef0
    role: context
  - path: tests/test_add_nonconstricting_ring_trait.py
    sha256: 4f2473972e629f0a72b90058beaf20d1214899976624e205ae8a861c5808f39d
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
  path: data/traits/morphology/fungal_nonconstricting_ring_trap_formation.yaml
  target_id: traitmech:000680
  label: fungal nonconstricting-ring trap formation
  ownership_note: Review evidence of how a nonconstricting ring forms. Separate the
    observation of a complete loop from evidence for closure. Keep reports about other
    structures and taxa distinct.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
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
  - traitmech:000680
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000680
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
  - traitmech:000680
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
  - traitmech:000680
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 957 records with
    graphs.
  target_ids:
  - traitmech:000680
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 444 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes
    and the two ring writers and their shared parent writer.
  target_ids:
  - traitmech:000680
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_add_nonconstricting_ring_trait.py tests/test_add_constricting_ring_trait.py
    tests/test_add_fungal_nematode_trap_formation_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000680
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000680
  command: just validate-strict data/traits/morphology/fungal_nonconstricting_ring_trap_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing example was preserved.
  target_ids:
  - traitmech:000680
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
  - traitmech:000680
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The dry run, validated file round trip and checks for connectivity, grounding,
    example structure, excerpts and discussion anchors passed. All three new quotations
    match the archived text.
  target_ids:
  - traitmech:000680
  command: .venv/bin/python .temp/causal-20261210/ring-closure-m5-v1697/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the published fungal strain list and the comparison on the preceding
    page. Compared the original Figure 1 with its legend. The two earlier passages
    remain historical.
  target_ids:
  - traitmech:000680
  command: .venv/bin/python .temp/causal-20261210/ring-closure-m5-v1697/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The page retains all three excerpts and their explanations. The species
    example and priority are preserved. The earlier question about the parent remains
    resolved.
  target_ids:
  - traitmech:000680
  command: .venv/bin/python .temp/causal-20261210/ring-closure-m5-v1697/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000680
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 110 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000680
  command: .venv/bin/python .temp/causal-20261210/ring-closure-m5-v1697/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/fungal_nonconstricting_ring_trap_formation.yaml
  locator: Definition, example and open question on ring closure
  accessed_at: '2026-12-26T17:32:36Z'
  support: supports
  summary: The TGU example concerns Dactylellina leptospora. The original sources
    describe the completed structure and report that two trap shapes occur in another
    species.
  snapshot_sha256: 9e80618a7b3115656184be653afe5052f29b58e5e56a64cbb349ae26d0af76e1
- evidence_id: first
  kind: record_content
  reference: history/records/fungal_nonconstricting_ring_trap_formation/2026-10-08T124442Z-codex-b0c1bd.yaml
  locator: First review of the two publications
  accessed_at: '2026-12-26T17:32:36Z'
  support: supports
  summary: The earlier curator inspected the microscopy paper and figures. The second
    paper was available only as an abstract.
  snapshot_sha256: 19daeafcf6702be44eec2b0851f56774da940da1c93208518fc43a2b5db576eb
- evidence_id: caption
  kind: record_content
  reference: research/traits/morphology/fungal_nematode_trap_formation-source-verification.json
  locator: Figure 8, page 418, verification row for Saikawa and Takahashi
  accessed_at: '2026-12-26T17:32:36Z'
  support: supports
  summary: The earlier curator found the caption in the paper. The exact search in
    the native service was unresolved. The receipt distinguishes Figures 8 to 14 from
    the images of the other species.
  snapshot_sha256: 7916da4542f094807d479014ebbfdeacccfe061269aac6762b85a37ce5b6fc55
- evidence_id: reuse
  kind: record_content
  reference: research/fungal_nematode_trap_formation-causal-sources-2026-12-14.json
  locator: Fourth historical evidence item
  accessed_at: '2026-12-26T17:32:36Z'
  support: supports
  summary: The parent quotes the same caption as the child. The later review records
    that it did not check that caption anew.
  snapshot_sha256: f708e6b3683fb37fe328da34361fcbdf882760f78e780b04fe7c4d3f82602443
- evidence_id: scope
  kind: record_content
  reference: history/records/fungal_nonconstricting_ring_trap_formation/2026-10-13T133328Z-codex-209ef5.yaml
  locator: Parent assignment
  accessed_at: '2026-12-26T17:32:36Z'
  support: supports
  summary: The direct parent concerns trap formation. A shape alone cannot establish
    the defining developmental process.
  snapshot_sha256: a635d268c8e3583de127f97215a7eee6ec596a56b64b267c4fcaa5b3812e75a5
- evidence_id: strain
  kind: primary_source
  reference: doi:10.1111/lam.12557
  locator: Page 352, end of the fungal list and Figure 1
  accessed_at: '2026-12-26T17:27:09Z'
  support: supports
  summary: The printed list names Dactylellina leptospora YMF1.01460. The figure concerns
    Arthrobotrys oligospora.
  snapshot_sha256: 515880bfe9b8c3f78a540c8ce031b869f9926458845ca45474149256a6eb5737
- evidence_id: reported
  kind: primary_source
  reference: doi:10.1111/lam.12557
  locator: Page 351, results for the eleven additional fungi
  accessed_at: '2026-12-26T17:27:09Z'
  support: supports
  summary: Four increases are attributed to other species. The authors identify the
    ring example there as constricting. The list gives no separate measurement for
    D. leptospora.
  snapshot_sha256: 515880bfe9b8c3f78a540c8ce031b869f9926458845ca45474149256a6eb5737
- evidence_id: legend
  kind: primary_source
  reference: doi:10.1038/s41467-023-43235-w
  locator: Figure 1 legend, panels a, l and m
  accessed_at: '2026-12-26T17:27:09Z'
  support: supports
  summary: The authors distinguish an immature constricting ring from a mature one.
    They identify two junctions in the series showing formation.
  snapshot_sha256: 1ce0e0542810db786f54a407da9b8bdfee1ebaae2d16e01d67e33a5edc7780e2
- evidence_id: panels
  kind: primary_source
  reference: source:pmc:41467_2023_43235_Fig1_HTML
  locator: Original Figure 1, panels a, l and m
  accessed_at: '2026-12-26T17:27:09Z'
  support: supports
  summary: A loop is already closed in the frame labeled immature. The escape and
    capture sequences appear in separate rows. The panels cannot establish a developmental
    sequence for a nonconstricting ring.
  snapshot_sha256: 860bdc9a01bf4d77ae76b575bdf87fc9efb31de95be0609219a5ced29ae389fe
- evidence_id: search
  kind: search
  reference: Local search for the two original studies and evidence of ring formation
  locator: Local article archives, the metadata catalog, the recorded PDF digest and
    the two target citations
  accessed_at: '2026-12-26T17:25:47Z'
  support: unknown
  summary: The Su paper lists the species. Three other articles mention the class
    in broader comparisons. The original two papers were unavailable for a fresh comparison.
  snapshot_sha256: b64690c7cc31a8e44f3037122bc65c35c3416a76e5837eabc4440b12a909706c
  search_scope: Searched 4,966 archived files including ignored paths and 1,486 additional
    library objects. Also checked metadata, 68 files without usable PDF extraction,
    one large PDF and an extra text file. Compared the historical PDF digest with
    the library catalog and files of the recorded size across the worktree. Uncached
    objects, text layer gaps, images and unsupported formats limit the search. No
    external retrieval.
assessments:
- assessment_id: identity
  area: identity
  topic: Does the shape of an open loop identify the trait?
  outcome: supported
  summary: The defining distinction concerns the behavior of the ring cells. In the
    comparison, an immature constricting ring also has an open center. The parent
    and the two ring types remain distinct.
  target_ids:
  - traitmech:000680
  evidence_ids:
  - record
  - scope
  - legend
  - panels
- assessment_id: observation
  area: evidence
  topic: Which observation does the caption document?
  outcome: supported
  summary: The caption quoted in two records describes a ring in use. The earlier
    review attributes the developmental observations to the larger series. The shared
    caption supplies one observation. It cannot show the origin of the junction.
  target_ids:
  - traitmech:000680
  evidence_ids:
  - record
  - first
  - caption
  - reuse
- assessment_id: strain
  area: evidence
  topic: Does the named fungus have a reported response in the comparison?
  outcome: supported
  summary: The strain list includes D. leptospora. The four reported increases concern
    different species. A missing result cannot establish either an increase or its
    absence. The new source provides no link to the TGU isolate.
  target_ids:
  - traitmech:000680
  evidence_ids:
  - strain
  - reported
  - record
- assessment_id: imaging
  area: scope
  topic: Do panels l and m follow one ring?
  outcome: supported
  summary: The published figure presents separate examples of escape and capture.
    The images of an immature constricting ring establish why an uninflated appearance
    can be misleading. They cannot demonstrate the path to closure in the target class.
  target_ids:
  - traitmech:000680
  evidence_ids:
  - legend
  - panels
- assessment_id: cause
  area: graph
  topic: Which process drives closure of the nonconstricting ring?
  outcome: unknown
  summary: The historical account of tip contact leaves its cause unanswered. The
    new comparisons do not identify a physical driver or link a protein directly to
    closure in that organism.
  target_ids:
  - traitmech:000680
  evidence_ids:
  - record
  - caption
  - strain
  - reported
  - panels
  - search
findings:
- finding_id: closure
  issue_key: nonconstricting-ring-closure-evidence
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cause of nonconstricting ring closure is unresolved
  description: The available observations distinguish a closed loop from a mature
    constricting ring. The species list provides no measurement of closure. The earlier
    Figure 8 caption shows the completed ring, and the original time series was unavailable
    for direct inspection.
  target_ids:
  - traitmech:000680
  field_paths:
  - causal_graphs
  - discussions#nonconstricting-ring-mechanism
  evidence_ids:
  - record
  - caption
  - reported
  - legend
  - panels
  - search
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_nonconstricting_ring_trap_formation.yaml
    role: authoritative trait record
actions:
- action_id: review-closure
  description: Review direct observations of closure in the same identified nonconstricting
    ring.
  finding_ids:
  - closure
  target_ids:
  - traitmech:000680
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_nonconstricting_ring_trap_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Separate the evidence of tip contact and union from later observations of a completed
    ring. Preserve the taxon and isolate limits.
  - A physical explanation requires direct evidence that the proposed process closes
    the loop. A molecular explanation also needs verified protein identity and evidence
    of function for this phenotype.
links:
- research/fungal_nonconstricting_ring_trap_formation-closure-sources-2026-12-26.json
- research/fungal_nonconstricting_ring_trap_formation-closure-research-2026-12-26.md
- history/records/fungal_nonconstricting_ring_trap_formation/2026-12-26T172711Z-codex-fa7562.yaml
- history/records/fungal_nonconstricting_ring_trap_formation/2026-10-08T124442Z-codex-b0c1bd.yaml
- history/records/fungal_nonconstricting_ring_trap_formation/2026-10-13T133328Z-codex-209ef5.yaml
- research/traits/morphology/fungal_nematode_trap_formation-source-verification.json
- research/fungal_nematode_trap_formation-causal-sources-2026-12-14.json
- research/fungal_adhesive_column_trap_formation-causal-sources-2026-12-13.json
- research/constricting-ring-causal-sources-2026-12-10.json
limitations:
- The earlier reviewers inspected the microscopy paper. Its recorded figure caption
  matches the original record. Its PDF was unavailable for fresh comparison. The other
  original study remains abstract only.
- The species list and summary of other strains cannot determine a response in the
  listed isolate. The comparator images concern a different type of ring.
- No observation checked here establishes the cause of closure in the target. Protein
  identity, strain continuity and current taxonomy remain unverified.
tags:
- microbiology
- morphology
- fungi
```
