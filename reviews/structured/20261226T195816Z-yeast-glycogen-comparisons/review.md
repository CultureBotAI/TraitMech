# What does the yeast comparison show about vacuolar glycogen?

- Review: 20261226T195816Z-yeast-glycogen-comparisons
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T19:48:54Z
- Finished UTC: 2026-12-26T19:58:16Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Of the three ATG45 transcript comparisons, only MATa/α versus MATα has P below 0.05. The two diploid groups differ in tagged protein abundance. The images show localization and the lysates measure total glycogen. Where the delivered material is broken down remains open.

## Scope And Provenance

Check the reported comparisons in Figure 7, their biological scope and the evidence for the site of glycogen breakdown in budding yeast.

Selection: The prior record leaves the site of cleavage unresolved. The archived figure and article allow the group comparisons to be checked directly.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c89f85d952cb4094cd4292d74f8a36fa8a41ae34.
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
| audit uniprot | passed | True | traitmech:000647 | The incremental audit reused the checked inventory. The reviewed record introduces no protein or accession. |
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
| gen qc dashboard | passed | True | traitmech:000647 | The dashboard reflects the new curation timestamp and 963 records with graphs. |
| focused tests | passed | True | traitmech:000647 | All 386 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations, rendered pages and the autophagic glycogen degradation writer. |
| history recheck | passed | True | traitmech:000647 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000647 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000647 | The structural canonical example audit passed with live resolution disabled. This record has no proposed species example. |
| discussion and provenance tests | passed | True | traitmech:000647 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000647 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The definition, hierarchy and supporting quotations are unchanged. |
| source check | passed | True | traitmech:000647 | Matched the archive identifiers and article references. Verified the six printed P values against the PDF text, group labels against XML, and the first row of the microscopy image against its label. |
| product comparison | passed | True | traitmech:000647 | The page and discussion index agree with the YAML. The priority data and graph audit remain unchanged. |
| qc | passed | True | traitmech:000647 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000647 | The 117 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What must a mechanism explain?

identity: supported. Targets: traitmech:000647.

The record requires hydrolysis of delivered glycogen. Localization or whole-cell loss alone would support only part of this claim.

### Which group comparison controls for ploidy?

evidence: supported. Targets: traitmech:000647.

The MATa/α and MATa/a groups are both diploid. Their transcript comparison does not cross the 0.05 threshold. This leaves the size of the effect uncertain. The significant comparison with MATα differs in both ploidy and mating type.

### Does the protein comparison settle the transcript question?

evidence: supported. Targets: traitmech:000647.

Tagged protein abundance differs between diploid groups. Neither panel measures a change from a baseline in the same group. The protein result cannot substitute for a transcript measurement.

### What does the separate localization image identify?

scope: supported. Targets: traitmech:000647.

The marker, region and overlap are visible. The green protein is unnamed in the figure itself. A claim that glycogen is cleaved there would also require evidence of substrate turnover.

### Where is the delivered glycogen consumed?

graph: unknown. Targets: traitmech:000647.

The observed accumulation of glycogen and its faster loss in cells lacking Atg45 are consistent with preservation of a vacuolar pool. These measurements do not establish the site of cleavage.

## Findings

### site: The site of glycogen hydrolysis remains unresolved

major / open / confirmed; issue key: autophagic-glycogen-degradation-endogenous-polymer-hydrolysis-gap.

The evidence distinguishes delivery of glycogen from its disappearance in whole-cell measurements. It leaves the site of hydrolysis and the link to the delivered material open.

## Recommended Actions And Acceptance Checks

### review-site

Review primary evidence that distinguishes breakdown of glycogen in a digestive compartment from its storage there.

- Require a supported link between delivery and polymer cleavage in a compatible organism and cell state.
- Distinguish an enzyme location or protein signal from substrate turnover. Verify the organism and each proposed causal link.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/autophagic_glycogen_degradation.yaml; Definition, fourth evidence entry and open discussion | supports | The record requires degradation of glycogen delivered to a digestive compartment. It now reports the two transcript comparisons involving MATa/α separately. |
| parent | data/traits/physiology/autophagy.yaml; Autophagy definition | supports | The child specifies the cargo and retains the requirement for degradation in the lysosome or vacuole. |
| earlier | reviews/structured/20261214T021901Z-glycogen-delivery-storage-and-hydrolysis-gap/review.yaml; Earlier assessment of Figure 7D | context_only | The earlier summary omitted the significant comparison involving haploid cells. Its caution about assigning a mating-type effect needs the distinction between comparisons. |
| prior | reviews/structured/20261226T145537Z-vacuole-counts-and-glycogen-loss/review.yaml; Prior assessment of vacuolar counts and glycogen loss | context_only | The previous review explains why section counts and whole-cell abundance cannot be used to identify the fate of a particular glycogen pool. |
| groups | DOI:10.1016/j.isci.2024.109810; Results on sporulation and Figure 7 caption | supports | Isoda et al. identify MATα as haploid and the other two groups as diploid. The protein and mRNA measurements are each taken at 12 hours with three observations per group. |
| protein | DOI:10.1016/j.isci.2024.109810; Figure 7C, printed page 11, three Tukey comparisons | supports | The heterozygous diploid group has more tagged protein than the homozygous diploid group. The bracket connecting them gives P = 0.0085. All three pairwise protein comparisons have P values below 0.05. |
| transcript | DOI:10.1016/j.isci.2024.109810; Figure 7D, printed page 11, three Tukey comparisons | supports | The comparison of MATα with MATa/α gives P = 0.0342. The diploid comparison gives P = 0.1069. The remaining comparison gives P = 0.6504. The graph does not show a within-group rise from baseline. |
| location | DOI:10.1016/j.isci.2024.109810; Figure 7A and Results on glycogen localization | supports | In the wild type, some glycogen is visible in intact autophagic bodies and much is in the vacuolar fluid. Observing either pool leaves the rate of hydrolysis open. |
| lysate | DOI:10.1016/j.isci.2024.109810; Figure 7E and legend | supports | The plot is normalized by optical density and describes lysates with two observations per group. Loss of glycogen after the early maximum is faster in cells lacking Atg45. The lysates have no compartment resolution. |
| interpretation | DOI:10.1016/j.isci.2024.109810; Discussion on possible use of stored glycogen and reference 22 | context_only | The authors consider breakdown near the prospore membrane and possible preservation of glycogen in the vacuole. They do not assign hydrolysis to the vacuole from their observations. |
| image | DOI:10.1128/EC.00333-13; Figure 1A–C, first row in the original JPEG, PMC3957589 | context_only | The region is labeled as the prospore membrane. The overlay shows local overlap with RFP-Spo20. The first column gives a generic fusion label. The archived image alone cannot identify Sga1 or assign a site of glycogen hydrolysis. |
| archive | Local glycogen and compartment search; Archived text layers and local catalog objects | unknown | The two additional catalog matches concern a collection number and a unit of concentration. The study of the yeast groups is available as XML and PDF, which represent the same evidence. |

## Limits And Additional Notes

- The reported P values are transcribed from the figure. The raw observations were unavailable for reanalysis. The protein and transcript panels compare groups at a single time.
- The two representations of Isoda et al. describe the same experiments. The original supplements were outside this review.
- The Lam et al. image labels the first row and the red marker. It leaves the green protein unnamed. The previous caption reading was not independently repeated.
- The two image sets are from different papers. Neither the images nor the lysate measurements establish that the polymer delivered into a vacuole was broken down there.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T195816Z-yeast-glycogen-comparisons
kind: record
repository: CultureBotAI/TraitMech
title: What does the yeast comparison show about vacuolar glycogen?
started_at: '2026-12-26T19:48:54Z'
finished_at: '2026-12-26T19:58:16Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the figure labels, statistical brackets,
    primary article text, separate microscopy image and regenerated outputs.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Of the three ATG45 transcript comparisons, only MATa/α versus MATα has P
  below 0.05. The two diploid groups differ in tagged protein abundance. The images
  show localization and the lysates measure total glycogen. Where the delivered material
  is broken down remains open.
scope:
  description: Check the reported comparisons in Figure 7, their biological scope
    and the evidence for the site of glycogen breakdown in budding yeast.
  selection: The prior record leaves the site of cleavage unresolved. The archived
    figure and article allow the group comparisons to be checked directly.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000647
  exclusions:
  - target: Reanalysis of raw measurements
    reason: Only the reported statistics were checked.
  - target: Claims about other organisms and new protein assignments
    reason: The comparison concerns the yeast data in these papers. It does not establish
      the full mechanism in another organism.
source:
  git_revision: c89f85d952cb4094cd4292d74f8a36fa8a41ae34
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
    sha256: 1236bda868f1ef14f13b1a0d5918d7d9b4098f971d9a4063bb2acddd10669910
    role: context
  - path: app/discussions/data.js
    sha256: a717f2eea6f0a0bfc239b84595d14b2acb5b2910fd3d2e56c89231c8f0f06a83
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
    sha256: ec0c581d6fda9c7632b079d51cf9671aa894d3b258a1e02ef0eda74f837a7a28
    role: context
  - path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    sha256: 5743b605b8a18281d73ba1bfe4d31ea6a75ef3df1a9e44ee85a7bc7494dfca3b
    role: target
  - path: data/traits/physiology/autophagy.yaml
    sha256: 14df64a3e57454d8b5fb66d8318a36d7bd54cf9f7773fc650a330028f275577d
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
  - path: history/records/autophagic_glycogen_degradation/2026-10-06T172918Z-codex-329b11.yaml
    sha256: 16a79943313201f1c71c96ed7e8df1eaa1bdb7ca3854993f11b442f356d749bd
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-14T015358Z-codex-e7af2b.yaml
    sha256: c5e887ac63aeb59fb02c60f12ae5237e67ef170d1fb29c1785181258488ab9d3
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-26T145013Z-codex-1be502.yaml
    sha256: 3ca9eeebd5a0d65788b14ce584770239b424c5e4fcc47bc5ce06e462ef491975
    role: context
  - path: history/records/autophagic_glycogen_degradation/2026-12-26T195230Z-codex-3d6a0f.yaml
    sha256: 78df6830bd984254a02bf7d39beeefc34dce8d45b7bb64869b8786cda58c5a6d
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
    sha256: 29ccc4d924a9bc61b9eb74625784f138efa1ec128018fc579081770b0eb32e59
    role: context
  - path: pages/category/ecology.html
    sha256: 8a60cfa84c8282e3114a121db7eb786b3fc048055da4b51b0080254f8d5252bf
    role: context
  - path: pages/category/environment.html
    sha256: 721ae2b14319e2b9bf1289120ab21c194708ee60613ff4deb727076b475146bd
    role: context
  - path: pages/category/genomics.html
    sha256: 022b64f05cbfe3254c8d8c803f1350680ede6f7ef54054b612b2124674880660
    role: context
  - path: pages/category/metabolism.html
    sha256: 0e1acc6ee14b1949d8667e2c23c890b7e77b32426418c100349ac42dba42afd6
    role: context
  - path: pages/category/morphology.html
    sha256: 4dbed0256af451333bbdb54cc801889b6b0156f37212f6d2215009ba7306f994
    role: context
  - path: pages/category/observation.html
    sha256: cbffb70fa5d0fbe6bcb0ad6d8c0c6bcbb5be465120bf3b373025c723550bf14f
    role: context
  - path: pages/category/other.html
    sha256: 4dd4a4de8af2d940ca6b0478b21b0129f93f976436d039f88aabaae5cd9f8f5b
    role: context
  - path: pages/category/physiology.html
    sha256: 004e9b71fe731d05b78e266c81dc41e21e5ddef9f9b55d2f33a0f8d07b2053ee
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 04fd9c139cf0e5b13af4c2280f329e503e861114ac876434b624fd197f509490
    role: context
  - path: pages/category/upper.html
    sha256: 5a12ee8951589f69d94d6ce4f9c38de92e17dfc9cd0839b75952df6fbaf424b2
    role: context
  - path: pages/data/traits.json
    sha256: 50706f8bdf2d0038a59502f1c9c6407cac77419e13e934b5efbcf5fad1ca9b58
    role: context
  - path: pages/graph.html
    sha256: 7d28e9d04e5300d7dc6b799a38398b0e51bf42d636ccdfb1d61a4a210f83a8a6
    role: context
  - path: pages/index.html
    sha256: 488de7e722760e73a1b9110d6a448da85ba3e2673457795e52c38ba3caad47e5
    role: context
  - path: pages/map.html
    sha256: 63bdf1020ecafd73dc3b3197e6fbc322d17b7d847b422dca30650846b7a17700
    role: context
  - path: pages/sequence-map.html
    sha256: ce9d2f6e8862b9c232f5854840bc5e4c94eac8dd8c72ffd7028b42f1a5c0f25f
    role: context
  - path: pages/traits/physiology/autophagic_glycogen_degradation.html
    sha256: 49519bc225d6e0f2f45b64979efb81a48199a337fb22bdbca26f7586f77da8fa
    role: context
  - path: pages/umap.html
    sha256: eaf157a38eaa6d0f90d8c7ea2531ebffe05d31105931aaca6b8982ff61868237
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
  - path: research/autophagic_glycogen_degradation-causal-research-2026-12-13.md
    sha256: cab5bb39d58cd1ba9f1fa15fe7e80b2772ed0106b1be73451d6b8a73331d4ddd
    role: context
  - path: research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
    sha256: 781f9570105a035a3a118a35b2f61ca5186bade8ed1ad42d061eecbba6f2b853
    role: context
  - path: research/autophagic_glycogen_degradation-comparisons-research-2026-12-26.md
    sha256: 0a883ee1b9b4fa0225ea5bfca4dcbebd4571f355045d4962b6931bb21b58f3b5
    role: context
  - path: research/autophagic_glycogen_degradation-comparisons-sources-2026-12-26.json
    sha256: dc661a59f7c798de4e8f8af1646448993c3021d5abd13b77e05b8b8d47794dd2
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
  - path: reviews/structured/20261226T145537Z-vacuole-counts-and-glycogen-loss/review.md
    sha256: 820144b068ff35201c42ff82192321d7ba826742e45e2d82e0061fdb97b4e8ee
    role: context
  - path: reviews/structured/20261226T145537Z-vacuole-counts-and-glycogen-loss/review.yaml
    sha256: ba1baa75e92e26ae2bee6e52a8b3a892f8131dde24e2a385b29cd3a84e151a09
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
  - path: tests/test_add_autophagic_glycogen_degradation_trait.py
    sha256: d0ee54e4e650fcb895665ed70a785535bb0599c4135daa903b6a291b94c7af1f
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
  path: data/traits/physiology/autophagic_glycogen_degradation.yaml
  target_id: traitmech:000647
  label: autophagic glycogen degradation
  ownership_note: Test whether one microbial study links glycogen delivery to a specific
    route of degradation within a vacuole. Distinguish observations of glycogen turnover
    from storage and bulk abundance.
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
  summary: The incremental audit reused the checked inventory. The reviewed record
    introduces no protein or accession.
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
  summary: The dashboard reflects the new curation timestamp and 963 records with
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
  summary: All 386 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations, rendered pages and the autophagic glycogen degradation writer.
  target_ids:
  - traitmech:000647
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_autophagic_glycogen_degradation_trait.py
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
    This record has no proposed species example.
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
    events, and offline snippet verification.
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
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The definition,
    hierarchy and supporting quotations are unchanged.
  target_ids:
  - traitmech:000647
  command: .venv/bin/python .temp/causal-20261210/glycogen-fate-m5-v1710/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Matched the archive identifiers and article references. Verified the six
    printed P values against the PDF text, group labels against XML, and the first
    row of the microscopy image against its label.
  target_ids:
  - traitmech:000647
  command: .venv/bin/python .temp/causal-20261210/glycogen-fate-m5-v1710/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The page and discussion index agree with the YAML. The priority data and
    graph audit remain unchanged.
  target_ids:
  - traitmech:000647
  command: .venv/bin/python .temp/causal-20261210/glycogen-fate-m5-v1710/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000647
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 117 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000647
  command: .venv/bin/python .temp/causal-20261210/glycogen-fate-m5-v1710/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/autophagic_glycogen_degradation.yaml
  locator: Definition, fourth evidence entry and open discussion
  accessed_at: '2026-12-26T19:58:16Z'
  support: supports
  summary: The record requires degradation of glycogen delivered to a digestive compartment.
    It now reports the two transcript comparisons involving MATa/α separately.
  snapshot_sha256: 5743b605b8a18281d73ba1bfe4d31ea6a75ef3df1a9e44ee85a7bc7494dfca3b
- evidence_id: parent
  kind: record_content
  reference: data/traits/physiology/autophagy.yaml
  locator: Autophagy definition
  accessed_at: '2026-12-26T19:58:16Z'
  support: supports
  summary: The child specifies the cargo and retains the requirement for degradation
    in the lysosome or vacuole.
  snapshot_sha256: 14df64a3e57454d8b5fb66d8318a36d7bd54cf9f7773fc650a330028f275577d
- evidence_id: earlier
  kind: record_content
  reference: reviews/structured/20261214T021901Z-glycogen-delivery-storage-and-hydrolysis-gap/review.yaml
  locator: Earlier assessment of Figure 7D
  accessed_at: '2026-12-26T19:58:16Z'
  support: context_only
  summary: The earlier summary omitted the significant comparison involving haploid
    cells. Its caution about assigning a mating-type effect needs the distinction
    between comparisons.
  snapshot_sha256: 8b486e4f25de1942195ae4d39769fb0697f891dc5e15eb7374f5e9ae5e33a24c
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261226T145537Z-vacuole-counts-and-glycogen-loss/review.yaml
  locator: Prior assessment of vacuolar counts and glycogen loss
  accessed_at: '2026-12-26T19:58:16Z'
  support: context_only
  summary: The previous review explains why section counts and whole-cell abundance
    cannot be used to identify the fate of a particular glycogen pool.
  snapshot_sha256: ba1baa75e92e26ae2bee6e52a8b3a892f8131dde24e2a385b29cd3a84e151a09
- evidence_id: groups
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Results on sporulation and Figure 7 caption
  accessed_at: '2026-12-26T19:58:16Z'
  support: supports
  summary: Isoda et al. identify MATα as haploid and the other two groups as diploid.
    The protein and mRNA measurements are each taken at 12 hours with three observations
    per group.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: protein
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Figure 7C, printed page 11, three Tukey comparisons
  accessed_at: '2026-12-26T19:58:16Z'
  support: supports
  summary: The heterozygous diploid group has more tagged protein than the homozygous
    diploid group. The bracket connecting them gives P = 0.0085. All three pairwise
    protein comparisons have P values below 0.05.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: transcript
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Figure 7D, printed page 11, three Tukey comparisons
  accessed_at: '2026-12-26T19:58:16Z'
  support: supports
  summary: The comparison of MATα with MATa/α gives P = 0.0342. The diploid comparison
    gives P = 0.1069. The remaining comparison gives P = 0.6504. The graph does not
    show a within-group rise from baseline.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: location
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Figure 7A and Results on glycogen localization
  accessed_at: '2026-12-26T19:58:16Z'
  support: supports
  summary: In the wild type, some glycogen is visible in intact autophagic bodies
    and much is in the vacuolar fluid. Observing either pool leaves the rate of hydrolysis
    open.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: lysate
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Figure 7E and legend
  accessed_at: '2026-12-26T19:58:16Z'
  support: supports
  summary: The plot is normalized by optical density and describes lysates with two
    observations per group. Loss of glycogen after the early maximum is faster in
    cells lacking Atg45. The lysates have no compartment resolution.
  snapshot_sha256: 4dab5c5753e7b96feac2484f1162c03fcc575288ddc1270d6c4701244fe1f190
- evidence_id: interpretation
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Discussion on possible use of stored glycogen and reference 22
  accessed_at: '2026-12-26T19:58:16Z'
  support: context_only
  summary: The authors consider breakdown near the prospore membrane and possible
    preservation of glycogen in the vacuole. They do not assign hydrolysis to the
    vacuole from their observations.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: image
  kind: primary_source
  reference: DOI:10.1128/EC.00333-13
  locator: Figure 1A–C, first row in the original JPEG, PMC3957589
  accessed_at: '2026-12-26T19:58:16Z'
  support: context_only
  summary: The region is labeled as the prospore membrane. The overlay shows local
    overlap with RFP-Spo20. The first column gives a generic fusion label. The archived
    image alone cannot identify Sga1 or assign a site of glycogen hydrolysis.
  snapshot_sha256: 2f65976e9f0f00aceee4f69402f7f7903f9d999710315f1e0d5e359a9baccbaf
- evidence_id: archive
  kind: search
  reference: Local glycogen and compartment search
  locator: Archived text layers and local catalog objects
  accessed_at: '2026-12-26T19:58:16Z'
  support: unknown
  summary: The two additional catalog matches concern a collection number and a unit
    of concentration. The study of the yeast groups is available as XML and PDF, which
    represent the same evidence.
  snapshot_sha256: de8d078fceac5a43076df083f1af5f5088641f4d77c35463cced7284c664f056
  search_scope: Searched 4,966 worktree text extractions, including ignored files,
    and 1,486 additional local catalog objects by publication identifiers, yeast protein
    names, glycogen and compartment terms. Scans, text conversion limits, large files,
    unsupported formats and uncached objects limit coverage. The Lam image was checked
    separately.
assessments:
- assessment_id: scope
  area: identity
  topic: What must a mechanism explain?
  outcome: supported
  summary: The record requires hydrolysis of delivered glycogen. Localization or whole-cell
    loss alone would support only part of this claim.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - record
  - parent
  - prior
- assessment_id: comparison
  area: evidence
  topic: Which group comparison controls for ploidy?
  outcome: supported
  summary: The MATa/α and MATa/a groups are both diploid. Their transcript comparison
    does not cross the 0.05 threshold. This leaves the size of the effect uncertain.
    The significant comparison with MATα differs in both ploidy and mating type.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - earlier
  - groups
  - transcript
- assessment_id: protein-level
  area: evidence
  topic: Does the protein comparison settle the transcript question?
  outcome: supported
  summary: Tagged protein abundance differs between diploid groups. Neither panel
    measures a change from a baseline in the same group. The protein result cannot
    substitute for a transcript measurement.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - protein
  - transcript
  - groups
- assessment_id: image-scope
  area: scope
  topic: What does the separate localization image identify?
  outcome: supported
  summary: The marker, region and overlap are visible. The green protein is unnamed
    in the figure itself. A claim that glycogen is cleaved there would also require
    evidence of substrate turnover.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - image
  - interpretation
- assessment_id: mechanism
  area: graph
  topic: Where is the delivered glycogen consumed?
  outcome: unknown
  summary: The observed accumulation of glycogen and its faster loss in cells lacking
    Atg45 are consistent with preservation of a vacuolar pool. These measurements
    do not establish the site of cleavage.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - location
  - lysate
  - interpretation
  - archive
findings:
- finding_id: site
  issue_key: autophagic-glycogen-degradation-endogenous-polymer-hydrolysis-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The site of glycogen hydrolysis remains unresolved
  description: The evidence distinguishes delivery of glycogen from its disappearance
    in whole-cell measurements. It leaves the site of hydrolysis and the link to the
    delivered material open.
  target_ids:
  - traitmech:000647
  field_paths:
  - causal_graphs
  - discussions#autophagic-glycogen-degradation-assays-and-exemplars
  evidence_ids:
  - location
  - lysate
  - interpretation
  - image
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    role: authoritative trait record
actions:
- action_id: review-site
  description: Review primary evidence that distinguishes breakdown of glycogen in
    a digestive compartment from its storage there.
  finding_ids:
  - site
  target_ids:
  - traitmech:000647
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Require a supported link between delivery and polymer cleavage in a compatible
    organism and cell state.
  - Distinguish an enzyme location or protein signal from substrate turnover. Verify
    the organism and each proposed causal link.
links:
- research/autophagic_glycogen_degradation-comparisons-sources-2026-12-26.json
- research/autophagic_glycogen_degradation-comparisons-research-2026-12-26.md
- history/records/autophagic_glycogen_degradation/2026-12-26T195230Z-codex-3d6a0f.yaml
- history/records/autophagic_glycogen_degradation/2026-12-14T015358Z-codex-e7af2b.yaml
- research/autophagic_glycogen_degradation-causal-sources-2026-12-13.json
- reviews/structured/20261214T021901Z-glycogen-delivery-storage-and-hydrolysis-gap/review.yaml
- research/autophagic_glycogen_degradation-compartment-sources-2026-12-26.json
- reviews/structured/20261226T145537Z-vacuole-counts-and-glycogen-loss/review.yaml
- data/traits/physiology/autophagy.yaml
limitations:
- The reported P values are transcribed from the figure. The raw observations were
  unavailable for reanalysis. The protein and transcript panels compare groups at
  a single time.
- The two representations of Isoda et al. describe the same experiments. The original
  supplements were outside this review.
- The Lam et al. image labels the first row and the red marker. It leaves the green
  protein unnamed. The previous caption reading was not independently repeated.
- The two image sets are from different papers. Neither the images nor the lysate
  measurements establish that the polymer delivered into a vacuole was broken down
  there.
tags:
- microbiology
- yeast
- autophagy
- glycogen
```
