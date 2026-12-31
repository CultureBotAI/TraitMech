# What do counts of vacuoles and changes in glycogen measure?

- Review: 20261226T145537Z-vacuole-counts-and-glycogen-loss
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T14:48:45Z
- Finished UTC: 2026-12-26T14:55:37Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The amoeba study counts vacuoles in sections of changing size and measures carbohydrate across the cell. The yeast observations distinguish enzyme activity from late changes in glycogen storage. Neither establishes the fate of glycogen after its delivery into a vacuole.

## Scope And Provenance

Review whether the available measurements identify digestion of the delivered glycogen.

Selection: The record characterized the Wang source as abstract only. Later local holdings include passages on the proposed pools and a disagreement between the table and caption. An amoeba study permits a comparison of section counts with amounts measured across cells.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 75b98affbdbde967e7e2e4e3a3b6238d2a80c37e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000647 | data/traits/physiology/autophagic_glycogen_degradation.yaml | maintained | autophagic glycogen degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000647 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000647 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000647 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000647 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000647 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000647 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000647 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000647 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000647 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000647 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000647 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000647 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000647 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000647 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000647 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000647 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000647 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000647 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000647 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000647 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000647 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000647 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000647 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000647 | The structural canonical example audit passed with live resolution disabled. No canonical example was assigned. |
| discussion and provenance tests | passed | True | traitmech:000647 | All 45 additional tests passed for discussion anchors and data, curation events and offline snippet verification. |
| candidate | passed | True | traitmech:000647 | Four excerpts matched the archived abstracts or the printed article. The record passed the guarded round trip and the checks for graphs, predicates, examples, evidence and discussion anchors. |
| source check | passed | True | traitmech:000647 | Matched article identifiers and source hashes. Compared the two indexed labels with the caption text and checked the six section means in Table I. The reported declines in carbohydrate are separate from the calculated changes in grid points. |
| product comparison | passed | True | traitmech:000647 | Checked the rendered evidence, the recorded means, the discussion and the earlier evidence entries. The graph priority and canonical example status were unchanged. |
| qc | passed | True | traitmech:000647 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000647 | The 103 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What distinguishes this phenotype from storage?

identity: supported. Targets: traitmech:000647.

The definition requires the loss of glycogen after autophagic delivery. A decline in cellular stores leaves the compartment of breakdown open. Enzyme activity in a preparation leaves the delivery route open.

### Do the images follow the same glycogen particles?

evidence: supported. Targets: traitmech:000647.

Figure 5a shows particles within a region undergoing enclosure. In 5d the enclosed cytoplasm lacks visible particles. The authors suggest digestion. The two sections cannot establish the fate of an individual particle.

### Do the vacuole counts measure the decline in glycogen?

evidence: supported. Targets: traitmech:000647.

Figure 7 counts vacuoles per cell profile. From the means in Table I, grid points over cytoplasm and nuclei per profile declined by 25.6% at one hour and 32.7% at five hours. The text reports 28.4% and 57.5% declines in the cellular carbohydrate signal. These measures cannot localize that loss.

### Which comparisons are affected by the repeated stock identifier?

scope: supported. Targets: traitmech:000647.

The archived table text distinguishes two double mutants. The indexed caption repeats one label. That prevents confident assignment of both curves to distinct stocks. The separate comparison with the single mutant still supports a late difference in glycogen retention.

### Do the enzyme data identify digestion of the delivered substrate?

graph: concern. Targets: traitmech:000647.

Pugh and colleagues tested substrate cleavage and the distribution of activity in different cell states. Wang and colleagues qualify their model of two pools. Combining the enzyme evidence with sections from another organism cannot establish an intracellular route in either species.

## Findings

### glycogen-hydrolysis-bridge: The fate of glycogen inside a vacuole remains unresolved

major / open / confirmed; issue key: autophagic-glycogen-degradation-endogenous-polymer-hydrolysis-gap.

The amoeba sections record enclosure. The biochemical measurements describe whole cells. Yeast enzyme activity and late retention of glycogen leave the site of breakdown unresolved. None of these observations tracks the same polymer through delivery and cleavage.

## Recommended Actions And Acceptance Checks

### resolve-polymer-degradation

Check for primary evidence that identifies the fate of glycogen delivered through autophagy in a single organism.

- Separate localization and reporter processing from direct evidence of polymer breakdown in the same compartment.
- Keep each measurement tied to its organism, physiological state and denominator. Preserve the uncertainty of the double-mutant labels unless a primary source resolves it.
- Verify the cited taxon and any proposed protein contribution against the original study and an appropriate reference before adding a mechanism.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| wang2001pmcmeta | DOI:10.1128/MCB.21.17.5742-5752.2001; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&amp;id=87294 — Scientific abstract, last part of the glycogen comparison. | supports | The abstract reports a late difference in total glycogen. It describes the existence of distinct pools as a possibility. |
| wangweb | DOI:10.1128/MCB.21.17.5742-5752.2001; https://pmc.ncbi.nlm.nih.gov/articles/PMC87294/ — Discussion excerpts on stationary phase and the model in Figure 11. | supports | The authors qualify their interpretation of two spatially distinct pools. |
| wanglabel | DOI:10.1128/MCB.21.17.5742-5752.2001; https://pmc.ncbi.nlm.nih.gov/articles/PMC87294/ — Table 1, Figure 4 caption and comparison in the Results, indexed text. | supports | The two table entries have different labels. The archived caption text repeats one label. This affects assignment of the double-mutant curves. |
| yeastsga | DOI:10.1016/0167-4838(89)90294-X; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=2493265&amp;retmode=xml — Scientific abstract, substrate use and distribution of activity. | supports | An enzyme preparation from sporulating yeast cleaved glycogen. The evidence for association with vacuolar enzymes comes from a separate comparison in growing cells. |
| discells | DOI:10.1083/jcb.75.1.218; https://pmc-oa-opendata.s3.amazonaws.com/PMC2111566.1/PMC2111566.1.pdf — Printed pages 224–225, 227–228 and 230. Figure 5, Figures 7 and 8, Table I and adjacent text. | supports | The micrographs show different sections. The vacuole counts and the grid points in Table I use cell profiles. The carbohydrate series uses the initial cellular measurement as its reference. The authors caution that the shape of the profiles affects comparisons. |

## Limits And Additional Notes

- Five archived objects represent three papers. The Wang text includes an abstract and selected passages. The original Figure 4 image and a correction of the labels were unavailable in these materials. The Pugh evidence is an abstract.
- For the amoeba paper, the check covered selected pages of the original PDF. The reported percentages and means were read directly. No individual images or samples were remeasured.
- The four earlier entries retained their source assessments. Their stored hashes and excerpts were compared to the archived check. No new scientific reading of those four papers was performed.
- Local catalog queries by the five archive identifiers and the Wang DOI returned no entries. All five earlier registration receipts were pending. There was no new acquisition or registration.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T145537Z-vacuole-counts-and-glycogen-loss
kind: record
repository: CultureBotAI/TraitMech
title: What do counts of vacuoles and changes in glycogen measure?
started_at: '2026-12-26T14:48:45Z'
finished_at: '2026-12-26T14:55:37Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the plotted series, the table of means
    and the section images, then checked the limits of the yeast enzyme and whole-cell
    observations.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The amoeba study counts vacuoles in sections of changing size and measures
  carbohydrate across the cell. The yeast observations distinguish enzyme activity
  from late changes in glycogen storage. Neither establishes the fate of glycogen
  after its delivery into a vacuole.
scope:
  description: Review whether the available measurements identify digestion of the
    delivered glycogen.
  selection: The record characterized the Wang source as abstract only. Later local
    holdings include passages on the proposed pools and a disagreement between the
    table and caption. An amoeba study permits a comparison of section counts with
    amounts measured across cells.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000647
  exclusions:
  - target: The first four evidence entries
    reason: Their text and source hashes were retained from the earlier review. The
      current scientific review concerns three other papers.
  - target: The original image of Wang Figure 4
    reason: The local evidence includes indexed text. It cannot resolve the identities
      of both stocks.
source:
  git_revision: 75b98affbdbde967e7e2e4e3a3b6238d2a80c37e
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
    sha256: edf4f1d41d694bd1f3d6ac49e99f2e99ecebc641fbb0e88d609f20a1d766d9b7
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
    sha256: b3217f66130645711cefd21d4be986c359f3e8ddacabd0d14b2f31ea1ddbebb4
    role: context
  - path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    sha256: 651f3bb80a904ca84bf2d9b322ae6b25818ca8cf8939a30d0bac1cfce3b63bd0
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-10-06T172918Z-codex-329b11.yaml
    sha256: 16a79943313201f1c71c96ed7e8df1eaa1bdb7ca3854993f11b442f356d749bd
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-14T015358Z-codex-e7af2b.yaml
    sha256: c5e887ac63aeb59fb02c60f12ae5237e67ef170d1fb29c1785181258488ab9d3
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-26T145013Z-codex-1be502.yaml
    sha256: 3ca9eeebd5a0d65788b14ce584770239b424c5e4fcc47bc5ce06e462ef491975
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
    sha256: 79fa6222e634780f23a836bd88596a878587ead5b93208d7da91f5b3dd48179d
    role: context
  - path: pages/category/ecology.html
    sha256: 9590d2ec98e991f293a5b24fd5442bbd6f60b2471bccd27e9c966539e08c2454
    role: context
  - path: pages/category/environment.html
    sha256: 1fc4ab427062cd9fb2fc855bf340664847dad690ac822b3a0d4e862bdfc90a6c
    role: context
  - path: pages/category/genomics.html
    sha256: f4abc2b8be7c64ab12b2e8b9c02dad7a1cec900c0f8a6d0e87e16cef2d8fbbcb
    role: context
  - path: pages/category/metabolism.html
    sha256: 25297a34d762f62dddb4d1375787d798cba3840f3b165c7e4d984a6d977a0350
    role: context
  - path: pages/category/morphology.html
    sha256: 1e077a5755d12c5c5252fb8f4306362d98bd2043dde3ba962ba1ee5c3ad1aba6
    role: context
  - path: pages/category/observation.html
    sha256: 1529def2fe2b029a83d2dbff01a1d754b72d9e0ca54b68b80f137c6aaefcda25
    role: context
  - path: pages/category/other.html
    sha256: ca03eb0f738ec783a4536a72baa0ac71ecb19d43db287680c3533d36f017fdcb
    role: context
  - path: pages/category/physiology.html
    sha256: 45404dc799ef055f8472f3e51d5d845061edfbac1aad944e90438f13d1ed4f1b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: a63a8047eb2abe24b91759b3cb35d51b5af3823102045554f75c4dbf397109e9
    role: context
  - path: pages/category/upper.html
    sha256: 11d434fb7561d94dbdedbd78c881d9d0fea6adb21388b8efc49944f48d0d9dc8
    role: context
  - path: pages/data/traits.json
    sha256: 2dd3683c49af124dd096a9d33c2c24076d14aff610e6aab600d0853facb546f0
    role: context
  - path: pages/graph.html
    sha256: fd87ccca0781357a20e3d85a25526dda41b3033916ad9578d024c330036ac279
    role: context
  - path: pages/index.html
    sha256: 0516375707843e2ce6e6e8dd70eb5da5776d7358ee427e9b7dfa96411bcc7f5e
    role: context
  - path: pages/map.html
    sha256: 799eee691b2379fa79ee12f9b6d190ca07d8048026fefbb9cb9e7d137307a65d
    role: context
  - path: pages/sequence-map.html
    sha256: 831e59161417659eeda0252d5bd67610aeadd0f596e1eb63eccf60a2c20c135c
    role: context
  - path: pages/traits/physiology/autophagic_glycogen_degradation.html
    sha256: fd1f2f9a122e37c43e02256fda876a84e56d766b068eaabda0fd469e19c0c597
    role: context
  - path: pages/umap.html
    sha256: 9f5901b495811c97f8b75e6810b02c9cdd85cae2d7f542ea8cef21bd28b2aa93
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 75a411ce9df2836e76c711e536c0e2f374ad28e147ae067b4864aca67920fab0
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 70d730a52d9fed5f8209094e87901d40a10865ef2df03ce2b119802511c2dd74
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
  - path: research/autophagic_glycogen_degradation-causal-research-2026-12-13.md
    sha256: cab5bb39d58cd1ba9f1fa15fe7e80b2772ed0106b1be73451d6b8a73331d4ddd
    role: context
  - path: research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
    sha256: 781f9570105a035a3a118a35b2f61ca5186bade8ed1ad42d061eecbba6f2b853
    role: context
  - path: research/autophagic_glycogen_degradation-compartment-research-2026-12-26.md
    sha256: 53c70fc7ca42d544531d619a511d536939954c3e88206c47db16e8f8397fc367
    role: context
  - path: research/autophagic_glycogen_degradation-compartment-sources-2026-12-26.json
    sha256: 04cde3ad781f54d03565ce819b0461b0a6ecea7f13451d6ee6eea884a9ccebb2
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-18.json
    sha256: 7f59c09f9e0d4c06f39bf0db4835b6c0c06986a70683d543c430db16dec8e93c
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-18.md
    sha256: 862e1d6007a55728b338dd82b50719c0d0cb205b8bfc30e0700b15e9f958ea6e
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-19.json
    sha256: 359c58e3cd22fd48839e47ed9c2dc976bb88fc957ada12a1f214eb15f7da3359
    role: context
  - path: research/autophagic_glycogen_degradation-mechanism-followup-2026-12-19.md
    sha256: 92d03dfaa8e113829d743d8c10e4af97d3604d633dabbe76f6eaaf6a6279336a
    role: context
  - path: research/autophagic_glycogen_degradation-protists-mechanism-followup-2026-12-19.json
    sha256: 4786eef39d5342c12e81af9f2ca77e5ad899c3bc85fe856cedf70530e6e96dc5
    role: context
  - path: research/autophagic_glycogen_degradation-protists-mechanism-followup-2026-12-19.md
    sha256: 73236ab174cd4a748aaa5a5eb817d22f5dde0a1ee2f45acd5e05f3efd323e6bb
    role: context
  - path: reviews/structured/20261214T021901Z-glycogen-delivery-storage-and-hydrolysis-gap/review.md
    sha256: 1d6b1e31acbf30c2f52b3e203cad9604478282dc34514643f840e4a294540c55
    role: context
  - path: reviews/structured/20261214T021901Z-glycogen-delivery-storage-and-hydrolysis-gap/review.yaml
    sha256: 8b486e4f25de1942195ae4d39769fb0697f891dc5e15eb7374f5e9ae5e33a24c
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_autophagic_glycogen_degradation_trait.py
    sha256: 4fc118ae460a6ad8b3e0c7bd98d3a9ed5c7a0f9cc7c96dd72e34046c4ebbe2aa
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
  path: data/traits/physiology/autophagic_glycogen_degradation.yaml
  target_id: traitmech:000647
  label: autophagic glycogen degradation
  ownership_note: Review what cellular carbohydrate measurements and images of vacuoles
    can establish about the fate of glycogen in yeast and amoebae.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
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
  - traitmech:000647
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000647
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
  - traitmech:000647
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
  - traitmech:000647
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
  - traitmech:000647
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
  - traitmech:000647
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
  - traitmech:000647
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000647
  command: just validate-strict data/traits/physiology/autophagic_glycogen_degradation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    No canonical example was assigned.
  target_ids:
  - traitmech:000647
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events and offline snippet verification.
  target_ids:
  - traitmech:000647
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: Four excerpts matched the archived abstracts or the printed article. The
    record passed the guarded round trip and the checks for graphs, predicates, examples,
    evidence and discussion anchors.
  target_ids:
  - traitmech:000647
  command: .venv/bin/python .temp/causal-20261210/glycogen-compartments-m5-v1682/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Matched article identifiers and source hashes. Compared the two indexed
    labels with the caption text and checked the six section means in Table I. The
    reported declines in carbohydrate are separate from the calculated changes in
    grid points.
  target_ids:
  - traitmech:000647
  command: .venv/bin/python .temp/causal-20261210/glycogen-compartments-m5-v1682/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the rendered evidence, the recorded means, the discussion and the
    earlier evidence entries. The graph priority and canonical example status were
    unchanged.
  target_ids:
  - traitmech:000647
  command: .venv/bin/python .temp/causal-20261210/glycogen-compartments-m5-v1682/verify_products.py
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
  - traitmech:000647
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 103 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000647
  command: .venv/bin/python .temp/causal-20261210/glycogen-compartments-m5-v1682/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: wang2001pmcmeta
  kind: primary_source
  reference: DOI:10.1128/MCB.21.17.5742-5752.2001
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=87294
    — Scientific abstract, last part of the glycogen comparison.
  accessed_at: '2026-12-26T14:48:45Z'
  support: supports
  summary: The abstract reports a late difference in total glycogen. It describes
    the existence of distinct pools as a possibility.
  snapshot_sha256: b6d6251f67a72d36aff90cb90b9df5689d8a6c413c8cc305b778074edcaa89b5
- evidence_id: wangweb
  kind: primary_source
  reference: DOI:10.1128/MCB.21.17.5742-5752.2001
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC87294/ — Discussion excerpts on
    stationary phase and the model in Figure 11.
  accessed_at: '2026-12-26T14:48:45Z'
  support: supports
  summary: The authors qualify their interpretation of two spatially distinct pools.
  snapshot_sha256: 312f05c7b509328cfb9d202d345ba18c560f498b78e06c0e4f02a1b699045467
- evidence_id: wanglabel
  kind: primary_source
  reference: DOI:10.1128/MCB.21.17.5742-5752.2001
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC87294/ — Table 1, Figure 4 caption
    and comparison in the Results, indexed text.
  accessed_at: '2026-12-26T14:48:45Z'
  support: supports
  summary: The two table entries have different labels. The archived caption text
    repeats one label. This affects assignment of the double-mutant curves.
  snapshot_sha256: b9ca5e490723ad7652bef199a9e1966d2eea00c0fa23fb953bf4fe9d31732896
- evidence_id: yeastsga
  kind: primary_source
  reference: DOI:10.1016/0167-4838(89)90294-X
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=2493265&retmode=xml
    — Scientific abstract, substrate use and distribution of activity.
  accessed_at: '2026-12-26T14:48:45Z'
  support: supports
  summary: An enzyme preparation from sporulating yeast cleaved glycogen. The evidence
    for association with vacuolar enzymes comes from a separate comparison in growing
    cells.
  snapshot_sha256: b5432deb4947d6c20fc17fa6e771fae4077c09defa74bd952d01d6aa1965decc
- evidence_id: discells
  kind: primary_source
  reference: DOI:10.1083/jcb.75.1.218
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2111566.1/PMC2111566.1.pdf
    — Printed pages 224–225, 227–228 and 230. Figure 5, Figures 7 and 8, Table I and
    adjacent text.
  accessed_at: '2026-12-26T14:48:45Z'
  support: supports
  summary: The micrographs show different sections. The vacuole counts and the grid
    points in Table I use cell profiles. The carbohydrate series uses the initial
    cellular measurement as its reference. The authors caution that the shape of the
    profiles affects comparisons.
  snapshot_sha256: 875feebd8942abc245c8ccd19180287452437cecebd948eb7a4deb37a917842a
assessments:
- assessment_id: definition
  area: identity
  topic: What distinguishes this phenotype from storage?
  outcome: supported
  summary: The definition requires the loss of glycogen after autophagic delivery.
    A decline in cellular stores leaves the compartment of breakdown open. Enzyme
    activity in a preparation leaves the delivery route open.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - wang2001pmcmeta
  - yeastsga
- assessment_id: microscopy
  area: evidence
  topic: Do the images follow the same glycogen particles?
  outcome: supported
  summary: Figure 5a shows particles within a region undergoing enclosure. In 5d the
    enclosed cytoplasm lacks visible particles. The authors suggest digestion. The
    two sections cannot establish the fate of an individual particle.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - discells
- assessment_id: counts
  area: evidence
  topic: Do the vacuole counts measure the decline in glycogen?
  outcome: supported
  summary: Figure 7 counts vacuoles per cell profile. From the means in Table I, grid
    points over cytoplasm and nuclei per profile declined by 25.6% at one hour and
    32.7% at five hours. The text reports 28.4% and 57.5% declines in the cellular
    carbohydrate signal. These measures cannot localize that loss.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - discells
- assessment_id: labels
  area: scope
  topic: Which comparisons are affected by the repeated stock identifier?
  outcome: supported
  summary: The archived table text distinguishes two double mutants. The indexed caption
    repeats one label. That prevents confident assignment of both curves to distinct
    stocks. The separate comparison with the single mutant still supports a late difference
    in glycogen retention.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - wang2001pmcmeta
  - wanglabel
- assessment_id: mechanism
  area: graph
  topic: Do the enzyme data identify digestion of the delivered substrate?
  outcome: concern
  summary: Pugh and colleagues tested substrate cleavage and the distribution of activity
    in different cell states. Wang and colleagues qualify their model of two pools.
    Combining the enzyme evidence with sections from another organism cannot establish
    an intracellular route in either species.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - yeastsga
  - wangweb
  - discells
findings:
- finding_id: glycogen-hydrolysis-bridge
  issue_key: autophagic-glycogen-degradation-endogenous-polymer-hydrolysis-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The fate of glycogen inside a vacuole remains unresolved
  description: The amoeba sections record enclosure. The biochemical measurements
    describe whole cells. Yeast enzyme activity and late retention of glycogen leave
    the site of breakdown unresolved. None of these observations tracks the same polymer
    through delivery and cleavage.
  target_ids:
  - traitmech:000647
  field_paths:
  - causal_graphs
  - discussions#autophagic-glycogen-degradation-assays-and-exemplars
  evidence_ids:
  - wang2001pmcmeta
  - wangweb
  - wanglabel
  - yeastsga
  - discells
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    role: authoritative trait record
actions:
- action_id: resolve-polymer-degradation
  description: Check for primary evidence that identifies the fate of glycogen delivered
    through autophagy in a single organism.
  finding_ids:
  - glycogen-hydrolysis-bridge
  target_ids:
  - traitmech:000647
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Separate localization and reporter processing from direct evidence of polymer
    breakdown in the same compartment.
  - Keep each measurement tied to its organism, physiological state and denominator.
    Preserve the uncertainty of the double-mutant labels unless a primary source resolves
    it.
  - Verify the cited taxon and any proposed protein contribution against the original
    study and an appropriate reference before adding a mechanism.
links:
- research/autophagic_glycogen_degradation-compartment-sources-2026-12-26.json
- research/autophagic_glycogen_degradation-compartment-research-2026-12-26.md
- history/records/autophagic_glycogen_degradation/2026-12-26T145013Z-codex-1be502.yaml
- reviews/structured/20261214T021901Z-glycogen-delivery-storage-and-hydrolysis-gap/review.yaml
- research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
- research/autophagic_glycogen_degradation-mechanism-followup-2026-12-18.json
- research/autophagic_glycogen_degradation-mechanism-followup-2026-12-19.json
- research/autophagic_glycogen_degradation-protists-mechanism-followup-2026-12-19.json
- research/autophagic_glycogen_degradation-mechanism-followup-2026-12-18.md
- research/autophagic_glycogen_degradation-mechanism-followup-2026-12-19.md
- research/autophagic_glycogen_degradation-protists-mechanism-followup-2026-12-19.md
limitations:
- Five archived objects represent three papers. The Wang text includes an abstract
  and selected passages. The original Figure 4 image and a correction of the labels
  were unavailable in these materials. The Pugh evidence is an abstract.
- For the amoeba paper, the check covered selected pages of the original PDF. The
  reported percentages and means were read directly. No individual images or samples
  were remeasured.
- The four earlier entries retained their source assessments. Their stored hashes
  and excerpts were compared to the archived check. No new scientific reading of those
  four papers was performed.
- Local catalog queries by the five archive identifiers and the Wang DOI returned
  no entries. All five earlier registration receipts were pending. There was no new
  acquisition or registration.
tags:
- microbiology
- autophagy
- glycogen
```
