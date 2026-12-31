# The heme catalase reaction and the cellular catalase phenotype

- Review: 20261226T065156Z-catalase-reaction-and-cofactor
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-20T19:33:59Z
- Finished UTC: 2026-12-26T06:51:56Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The graph distinguishes the cellular phenotype from the enzyme reaction and separates Compound I formation from its reduction. The archived yeast evidence supports enzyme activity. Direct observation of the intermediate in that yeast remains outside the evidence.

## Scope And Provenance

Review the definition, reaction, cofactor, yeast protein example and their citations in the catalase graph. Edge numbers start at one.

Selection: Resume the single catalase draft whose archived reaction and protein evidence were inspected before the handoff.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c93f07d4b9197844f93acb7c813a1883e9c5e1dc.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000075 | data/traits/physiology/catalase_activity.yaml | maintained | catalase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000075 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000075 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000075 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000075 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000075 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000075 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000075 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000075 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000075 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000075 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000075 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000075 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000075 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000075 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000075 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000075 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000075 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000075 | The product validator ran with local ontology paths and unchanged correspondence rules, exceptions and targets. The default configuration requires adapters unavailable offline. |
| audit writers | passed | True | traitmech:000075 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000075 | The dashboard reflects the new curation timestamp. |
| focused tests | passed | True | traitmech:000075 | All 163 focused tests passed. |
| history recheck | passed | True | traitmech:000075 | The history validator found zero invalid links. |
| strict recheck | passed | True | traitmech:000075 | Strict validation of the individual record passed. |
| product comparison | passed | True | traitmech:000075 | The record, history, source inventory and rendered graph agree. The search and priority data changed only for this record. All sixteen selected evidence occurrences matched archived text. |
| qc | passed | True | traitmech:000075 | The first run stopped because the connectivity and Biolink checks compared the new outputs with the previous commit. Full QC passed on the source commit, including both report comparisons. |
| committed inputs | passed | True | traitmech:000075 | The 108 recorded inputs match the committed blobs. |

## Scientific And Domain Assessments

### What does the positive phenotype represent?

identity: supported. Targets: traitmech:000075.

The definition concerns the cell producing active catalase. In the graph, GO:0004096 names the molecular function and traitmech:000075 names the phenotype it confers. The record retains its distinct identifier. The yeast observation supports the link from catalase_function to catalase_activity_trait.

### Net conversion at catalase_function

quantity: supported. Targets: traitmech:000075.

In edges 2–4, the input and both outputs account for four hydrogen atoms and four oxygen atoms on either side. Two peroxide molecules yield two water molecules and one dioxygen molecule. The equation in the indexed abstract agrees with the Ctt1 reaction and GO. The chemical identifiers distinguish the three substances from heme.

### Formation and reduction of Compound I

graph: supported. Targets: traitmech:000075.

The description and edges 12–14 of catalase_activity_h2o2_detoxification distinguish oxidation of the resting enzyme from reduction of the intermediate by further peroxide. The mechanism article describes this order and models the latter step. Neither that calculation nor the yeast activity data identify the microscopic transfer route in Ctt1.

### How does heme enter this graph?

grounding: supported. Targets: traitmech:000075.

In edges 10 and 11, the heme_biosynthesis output is catalase_heme. The catalase node includes this cofactor. The sequence comparison supports its environment and the reviewed protein record identifies heme. The biosynthesis review supports a possible source of heme b without assigning a route to a particular enzyme. Heme does not enter the net reaction as a consumed substrate.

### Ownership of the product wording

evidence: supported. Targets: traitmech:000075.

The product wording in evidence[2] occurs in the CDD description and was absent from the checked diversity abstract. The review now supports the family distinction in evidence[1]. The full diversity paper was outside this comparison.

### Family and yeast example boundaries

scope: supported. Targets: traitmech:000075.

The molecular graph illustrates one monofunctional heme catalase. The diversity review and IPR018028 delimit that scope. Ctt1 activity in the study supports an example separate from the S288c reference sequence. The later UniProt entry confirms the annotation and sequence version without changing the original retrieval record.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| reaction | doi:10.1021/ja9018572; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=19653683&amp;retmode=xml (computational study) — Indexed abstract, opening equation, Compound I description and simulation scope | supports | The authors describe oxidation to Compound I and its return to the resting state in a further reaction with peroxide. Their simulations address reduction. They do not directly observe this intermediate in yeast. |
| diversity | doi:10.1007/s00018-003-3206-5; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=14745498&amp;retmode=xml (review article) — Indexed abstract, first sentence | supports | Three classes can have catalase activity. Only one is illustrated in the reaction graph. The former excerpt attributed to this article was absent from its indexed abstract. |
| domains | source:ncbi:smart01060-catalase-cdd-html; https://www.ncbi.nlm.nih.gov/Structure/cdd/smart01060 — NCBI CDD, smart01060, opening description | supports | The archived domain description contains the wording used for the product description. It is cited as a database record. |
| cttidentity | doi:10.1111/j.1432-1033.1986.tb10065.x; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=3536508&amp;retmode=xml — Indexed abstract, comparison of catalase T sequences | supports | The comparison identifies conservation around the prosthetic group. It supports the heme context for yeast catalase T. |
| cytosol | doi:10.1016/j.redox.2013.12.019; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=24563848&amp;retmode=xml — Indexed abstract, comparison of activities of Ctt1 and Cta1 | supports | The measured activities distinguish two yeast isoforms. The experimental backgrounds and the S288c reference remain distinct. |
| P06115 | source:uniprot:P06115-json; https://rest.uniprot.org/uniprotkb/P06115.json — Reviewed entry 216, sequence version 3, gene, cofactor, catalytic activity and InterPro cross-reference | supports | The CTT1 product has heme as a cofactor and RHEA:20309 as its reaction. Entry 216 corroborates the earlier pinned reference. This review leaves its recorded retrieval version intact. |
| catfamily | source:interpro:IPR018028-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR018028/ — IPR018028 name and description | supports | The entry identifies a monofunctional heme catalase family and discusses other classes of catalases. |
| heme | doi:10.3390/microorganisms10050926; https://pmc-oa-opendata.s3.amazonaws.com/PMC9145763.1/PMC9145763.1.xml (review article) — Article body, paragraph comparing routes to heme b | supports | The review describes multiple biosynthetic routes to heme b. This citation concerns the product of biosynthesis only. The graph makes no claim about a specific route in the source organism. |
| GO | GO; Release releases/2026-07-26 — GO:0004096 and GO:0006783, names and definitions | supports | The activity definition agrees with the reaction equation. Heme is the product of the biosynthetic process. |
| CHEBI | CHEBI; Release 254 — Names for CHEBI:16240, CHEBI:15377, CHEBI:15379 and CHEBI:30413 | supports | The ontology identifies the substrate, two products and cofactor. Heme is distinct from the net reactants and products. |

## Limits And Additional Notes

- The chemistry article was checked at abstract level. Its model leaves alternative microscopic routes open.
- The Ctt1 study supports the activity of a yeast enzyme. It does not establish every step of the chemical model in that yeast.
- This review covers reaction chemistry, the cofactor and the distinction between enzyme activity and the cell phenotype. The four inherited regulatory and scavenging edges, the bacterial examples, taxonomy, synonym and hierarchy were outside this review.
- Publication of the archived files is unconfirmed.
- The local catalog matched the archived CTT1 sequence article by identifier and checksum. All eight source files were verified in the worktree. Seven historical receipts showed pending publication. Library registration of the additional review article and current publication status remain unverified.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T065156Z-catalase-reaction-and-cofactor
kind: record
repository: CultureBotAI/TraitMech
title: The heme catalase reaction and the cellular catalase phenotype
started_at: '2026-12-20T19:33:59Z'
finished_at: '2026-12-26T06:51:56Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the reaction, source attribution, yeast
    example and generated outputs after editing this record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The graph distinguishes the cellular phenotype from the enzyme reaction and
  separates Compound I formation from its reduction. The archived yeast evidence supports
  enzyme activity. Direct observation of the intermediate in that yeast remains outside
  the evidence.
scope:
  description: Review the definition, reaction, cofactor, yeast protein example and
    their citations in the catalase graph. Edge numbers start at one.
  selection: Resume the single catalase draft whose archived reaction and protein
    evidence were inspected before the handoff.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000075
  exclusions:
  - target: Four retained regulatory and scavenging edges and bacterial examples
    reason: These branches have their own taxonomic contexts and citations. Their
      scientific support was not reassessed.
  - target: Synonym, hierarchy, assays and clinical applications
    reason: The selection concerns the chemistry and the distinction between a molecular
      function and a cell phenotype.
source:
  git_revision: c93f07d4b9197844f93acb7c813a1883e9c5e1dc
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
  - path: app/dashboard/priority.html
    sha256: fe35fcecd1fe4a5acdf986e85cd666075e753dee7606eeae44161db78099e8c7
    role: context
  - path: app/dashboard/priority.json
    sha256: a42373411d9329ddd2d1a9f8a836f113c55fd4735b16abd680c69a7ff834d117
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
    sha256: 7d9bbda0554e315ceb56b696a698184f3616407001efaa9320ec246ca1e46270
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/physiology/catalase_activity.yaml
    sha256: 8068ad3a503dce98468f8135767201d5a5ec1b0a07c4c5abb3e972c14340ca08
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
  - path: history/records/catalase_activity/2026-10-05T175622Z-codex-6ba7c0.yaml
    sha256: 31b93b83a34985b2b653f8fe1308f0517d7d1b3a17c68783409ddb44ba1cdc6f
    role: context
  - path: history/records/catalase_activity/2026-12-20T193538Z-codex-736e58.yaml
    sha256: b8dd5366ac033098d7c5a44d4d85010e18e555136fa502e48259d039966e650d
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
    sha256: c9e2c0f133405ed76d48abdc5081420d7ddd41a0979815de3ad4864a220d5e86
    role: context
  - path: pages/category/ecology.html
    sha256: d411cc0df3c48da5f65b4c0b1a9fdd689953cea248f93ff6a34320aabafde585
    role: context
  - path: pages/category/environment.html
    sha256: e6d9fab12e6f514fbcb4eb28c724d61798a3f60abcf7e5421c93bc526b62d5c5
    role: context
  - path: pages/category/genomics.html
    sha256: ead053c25c8c744d184a5c72b69a0ae8ced6ee75f6a0395fa22d9a374e883c2e
    role: context
  - path: pages/category/metabolism.html
    sha256: b679eefa1d66f0d88eb02b6b32216c2c1d8985dab4c0e6fc4c06dbae306d05d2
    role: context
  - path: pages/category/morphology.html
    sha256: 9528691851e8222564c9d13aea28bbc0141b56d69a09b2d248381f35df73234f
    role: context
  - path: pages/category/observation.html
    sha256: 3f4bfb4cd8af379245e3abbdc36d69d4d12459488a295cddb64864a34cb75638
    role: context
  - path: pages/category/other.html
    sha256: abd85fd53fe367d52d6ed462420e314ef0bfacd64d1539f9603cbd8be52f4c81
    role: context
  - path: pages/category/physiology.html
    sha256: e9ad0ebdf6c771cf1402ee6f2d0574d30f743ebd3e131f0e113cdff6c1029d4c
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 51be98f9e4dbc853bd053c2a10c604074cfd91282da7f4e15bff30a0b567680b
    role: context
  - path: pages/category/upper.html
    sha256: 04dfb4fea8386bd392339a7e87e7fe952e8ffdde065bccf34d5686b53cb8e872
    role: context
  - path: pages/data/traits.json
    sha256: 224c7073f66dfd65f555d4779bfc464f2aa1062ab9cfe2065a2c60f011262703
    role: context
  - path: pages/graph.html
    sha256: 6e84f7afd41f86ed99485523e3abc9336149adfcc279df26c9d841b52f357425
    role: context
  - path: pages/index.html
    sha256: 5efeef29ee1e24d48dcf4d073e839c0b7d74349b43797e31c96ff9a28778edcb
    role: context
  - path: pages/map.html
    sha256: 5d53dd6b6837440fd981eaf7dcd6c7d41cae824e914d65a99939613daa9a413b
    role: context
  - path: pages/sequence-map.html
    sha256: 6a8c44d5ec7a67ab5807baab05025df931096bb78cf020b7d9211aa3d5c21dc9
    role: context
  - path: pages/traits/physiology/catalase_activity.html
    sha256: 5a193d8fd4a1c8e040273259c2fdaacbc258a18924fd549dce9f796193051b7d
    role: context
  - path: pages/umap.html
    sha256: b926b6645b44385d09aec98fbd11a9ea9fb54d926db567f496927964879da9e8
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 9d77b5514c31bdd2361edecd54203e94c1769898c33a5d084ca58c9e1429c5e6
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b5871041574bf786efa13e06d493164bd0f137f31e132db43119019cead362a8
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3abbcc6c85444f208dff5c2bddca70aa63f100007273334ad365404ee0d3f495
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 834b7eb41aed73209d7a7004f580b139e838a03938028883d1574dfc4dc5815c
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 119441efc284e8a3fce1fa204ea7b28ba536e8e8bd225717d3e0f510533caeee
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 6059b2d295fde19b8a2ba48c980b9c739bf643371d18dd168995b52afa2c7ddc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/acquired_stress_resistance_memory-causal-sources-2026-12-13.json
    sha256: 253db112736cadf063d712d200aa22999e0c4696d4015d1cd3056d5d9a4ba55b
    role: context
  - path: research/catalase_activity-causal-research-2026-12-20.md
    sha256: d249c41990f4c3eb9a646e2401f1feddbf797e6621f68e987713574e9f7f8216
    role: context
  - path: research/catalase_activity-causal-sources-2026-12-20.json
    sha256: 440da1c8e7869def23706831a26097e66306bbe88defe1b3fdb036690381870f
    role: context
  - path: research/pathway_context_sources.json
    sha256: 1b665f1707db14d41c5fb1abb99e88edfad65eb3dc2c7de4dc5fbe165f0f8f30
    role: context
  - path: research/traits/physiology/catalase_activity-deep-research-falcon.md
    sha256: fa1f4637a3058972cadc7d6450a6721fef0f9afe184e99f5694feac96516f3ed
    role: context
  - path: research/traits/physiology/oxidative_stress_response-deep-research-falcon.md
    sha256: db2484fede3c7fb2440df1b5e2d64a2f628814b3e1c9462d7c4711fcff6b9886
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261025T214500Z-cycle5-stage5-remediated-records-review/review.yaml
    sha256: dc770e7aeed301cb5442ebff05a9289a8a930a5e83944d044874455e75144a0b
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_pathway_context_links.py
    sha256: 4e9ba44d2306f5d0f86b39fb8f59fc6be5cd200767854dd2987a32b39252fc24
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
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/document_evidence_reference_churn.py
    sha256: 84f8638faa59e3909cdde0ccf2efbdf98521c8c423367fa78c139726ea545669
    role: context
  - path: scripts/finalize_metpo_2026_06_12_review.py
    sha256: b850b386183b2d86647dada43f7f157059017dbb881f7e1fb2e220ae697d3bea
    role: context
  - path: scripts/migrate_disposition_typing.py
    sha256: ebafdd145fc0729d32f3b8a45f570d97a8e001838afadd698e2b246cb8950714
    role: context
  - path: scripts/migrate_protein_vs_activity.py
    sha256: 0b183248ff22d3d8aa66b35aece40c53b516684ca499cf73b7714206031dad49
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/review_oxidative_stress_response_graph_183.py
    sha256: 1b4f7e4494b777859a4f209ec765864b644f5df5a3e93f016679f4d3d490d417
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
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
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_pathway_context_links.py
    sha256: 31b54cd0dd1b484229938b8c6e96639850765c9cdadb4ac1b0dfc6ea1a7fbc4d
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
  path: data/traits/physiology/catalase_activity.yaml
  target_id: traitmech:000075
  label: catalase activity
  ownership_note: Check the molecular attribution and balance of the catalase reaction
    and the existing yeast example. Exclude regulatory engineering, stress adaptation,
    clinical claims and experimental procedures.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000075
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The product validator ran with local ontology paths and unchanged correspondence
    rules, exceptions and targets. The default configuration requires adapters unavailable
    offline.
  target_ids:
  - traitmech:000075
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
  - traitmech:000075
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp.
  target_ids:
  - traitmech:000075
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 163 focused tests passed.
  target_ids:
  - traitmech:000075
  command: uv run --offline pytest -q --tb=short tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: The history validator found zero invalid links.
  target_ids:
  - traitmech:000075
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Strict validation of the individual record passed.
  target_ids:
  - traitmech:000075
  command: just validate-strict data/traits/physiology/catalase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The record, history, source inventory and rendered graph agree. The search
    and priority data changed only for this record. All sixteen selected evidence
    occurrences matched archived text.
  target_ids:
  - traitmech:000075
  command: .venv/bin/python .temp/causal-20261210/catcore-m5-v1626/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The first run stopped because the connectivity and Biolink checks compared
    the new outputs with the previous commit. Full QC passed on the source commit,
    including both report comparisons.
  target_ids:
  - traitmech:000075
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 108 recorded inputs match the committed blobs.
  target_ids:
  - traitmech:000075
  command: .venv/bin/python .temp/causal-20261210/catcore-m5-v1626/inspect_final2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: reaction
  kind: primary_source
  reference: doi:10.1021/ja9018572
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=19653683&retmode=xml
    (computational study) — Indexed abstract, opening equation, Compound I description
    and simulation scope
  accessed_at: '2026-12-26T06:51:56Z'
  support: supports
  summary: The authors describe oxidation to Compound I and its return to the resting
    state in a further reaction with peroxide. Their simulations address reduction.
    They do not directly observe this intermediate in yeast.
  snapshot_sha256: f06a64af5379a28fb1abb36f7da2963cbc864ca9c1c3e5b87953552af5b2de75
- evidence_id: diversity
  kind: authority
  reference: doi:10.1007/s00018-003-3206-5
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=14745498&retmode=xml
    (review article) — Indexed abstract, first sentence
  accessed_at: '2026-12-26T06:51:56Z'
  support: supports
  summary: Three classes can have catalase activity. Only one is illustrated in the
    reaction graph. The former excerpt attributed to this article was absent from
    its indexed abstract.
  snapshot_sha256: 26e15db24bc3b8d37dad3f2eab8c73deca7430bf91a2692b28a38bd53ae0d5c1
- evidence_id: domains
  kind: database
  reference: source:ncbi:smart01060-catalase-cdd-html
  locator: https://www.ncbi.nlm.nih.gov/Structure/cdd/smart01060 — NCBI CDD, smart01060,
    opening description
  accessed_at: '2026-12-26T06:51:56Z'
  support: supports
  summary: The archived domain description contains the wording used for the product
    description. It is cited as a database record.
  snapshot_sha256: 4b03d888c27983c1a73d425d6df2e8f637f9be060a852f302a5b718ecc52f7a6
- evidence_id: cttidentity
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1986.tb10065.x
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=3536508&retmode=xml
    — Indexed abstract, comparison of catalase T sequences
  accessed_at: '2026-12-26T06:51:56Z'
  support: supports
  summary: The comparison identifies conservation around the prosthetic group. It
    supports the heme context for yeast catalase T.
  snapshot_sha256: a38c3e37da9f31bf7dc1de2bcf4c0e4c68e1238180ac4039aed68f5ff49f22be
- evidence_id: cytosol
  kind: primary_source
  reference: doi:10.1016/j.redox.2013.12.019
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24563848&retmode=xml
    — Indexed abstract, comparison of activities of Ctt1 and Cta1
  accessed_at: '2026-12-26T06:51:56Z'
  support: supports
  summary: The measured activities distinguish two yeast isoforms. The experimental
    backgrounds and the S288c reference remain distinct.
  snapshot_sha256: ff908ec241e7b374e0510ddf4619d1f77addfbf169be12002647dd73807cca18
- evidence_id: P06115
  kind: database
  reference: source:uniprot:P06115-json
  locator: https://rest.uniprot.org/uniprotkb/P06115.json — Reviewed entry 216, sequence
    version 3, gene, cofactor, catalytic activity and InterPro cross-reference
  accessed_at: '2026-12-26T06:51:56Z'
  support: supports
  summary: The CTT1 product has heme as a cofactor and RHEA:20309 as its reaction.
    Entry 216 corroborates the earlier pinned reference. This review leaves its recorded
    retrieval version intact.
  snapshot_sha256: 910b5e6ba61e22dca0d3d0302bb62d65668d2214d7478891502f5c5d0ff7000c
- evidence_id: catfamily
  kind: database
  reference: source:interpro:IPR018028-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR018028/ — IPR018028
    name and description
  accessed_at: '2026-12-26T06:51:56Z'
  support: supports
  summary: The entry identifies a monofunctional heme catalase family and discusses
    other classes of catalases.
  snapshot_sha256: cadcbdc06f02ca70cb38240df907e2b138d9c8ac9c4002cb20b0423b22a615ec
- evidence_id: heme
  kind: authority
  reference: doi:10.3390/microorganisms10050926
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9145763.1/PMC9145763.1.xml
    (review article) — Article body, paragraph comparing routes to heme b
  accessed_at: '2026-12-26T06:51:56Z'
  support: supports
  summary: The review describes multiple biosynthetic routes to heme b. This citation
    concerns the product of biosynthesis only. The graph makes no claim about a specific
    route in the source organism.
  snapshot_sha256: 391fe1ea18ffbc946d1d4767f1de9bfa2868e9355488553cf0a4f9de257414a0
- evidence_id: GO
  kind: authority
  reference: GO
  locator: Release releases/2026-07-26 — GO:0004096 and GO:0006783, names and definitions
  accessed_at: '2026-12-26T06:51:56Z'
  support: supports
  summary: The activity definition agrees with the reaction equation. Heme is the
    product of the biosynthetic process.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: CHEBI
  kind: authority
  reference: CHEBI
  locator: Release 254 — Names for CHEBI:16240, CHEBI:15377, CHEBI:15379 and CHEBI:30413
  accessed_at: '2026-12-26T06:51:56Z'
  support: supports
  summary: The ontology identifies the substrate, two products and cofactor. Heme
    is distinct from the net reactants and products.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
assessments:
- assessment_id: identity
  area: identity
  topic: What does the positive phenotype represent?
  outcome: supported
  summary: The definition concerns the cell producing active catalase. In the graph,
    GO:0004096 names the molecular function and traitmech:000075 names the phenotype
    it confers. The record retains its distinct identifier. The yeast observation
    supports the link from catalase_function to catalase_activity_trait.
  target_ids:
  - traitmech:000075
  evidence_ids:
  - GO
  - cytosol
  - reaction
- assessment_id: balance
  area: quantity
  topic: Net conversion at catalase_function
  outcome: supported
  summary: In edges 2–4, the input and both outputs account for four hydrogen atoms
    and four oxygen atoms on either side. Two peroxide molecules yield two water molecules
    and one dioxygen molecule. The equation in the indexed abstract agrees with the
    Ctt1 reaction and GO. The chemical identifiers distinguish the three substances
    from heme.
  target_ids:
  - traitmech:000075
  evidence_ids:
  - reaction
  - P06115
  - GO
  - CHEBI
- assessment_id: cycle
  area: graph
  topic: Formation and reduction of Compound I
  outcome: supported
  summary: The description and edges 12–14 of catalase_activity_h2o2_detoxification
    distinguish oxidation of the resting enzyme from reduction of the intermediate
    by further peroxide. The mechanism article describes this order and models the
    latter step. Neither that calculation nor the yeast activity data identify the
    microscopic transfer route in Ctt1.
  target_ids:
  - traitmech:000075
  evidence_ids:
  - reaction
  - cytosol
- assessment_id: cofactor
  area: grounding
  topic: How does heme enter this graph?
  outcome: supported
  summary: In edges 10 and 11, the heme_biosynthesis output is catalase_heme. The
    catalase node includes this cofactor. The sequence comparison supports its environment
    and the reviewed protein record identifies heme. The biosynthesis review supports
    a possible source of heme b without assigning a route to a particular enzyme.
    Heme does not enter the net reaction as a consumed substrate.
  target_ids:
  - traitmech:000075
  evidence_ids:
  - cttidentity
  - P06115
  - heme
  - GO
  - CHEBI
- assessment_id: attribution
  area: evidence
  topic: Ownership of the product wording
  outcome: supported
  summary: The product wording in evidence[2] occurs in the CDD description and was
    absent from the checked diversity abstract. The review now supports the family
    distinction in evidence[1]. The full diversity paper was outside this comparison.
  target_ids:
  - traitmech:000075
  evidence_ids:
  - domains
  - diversity
- assessment_id: range
  area: scope
  topic: Family and yeast example boundaries
  outcome: supported
  summary: The molecular graph illustrates one monofunctional heme catalase. The diversity
    review and IPR018028 delimit that scope. Ctt1 activity in the study supports an
    example separate from the S288c reference sequence. The later UniProt entry confirms
    the annotation and sequence version without changing the original retrieval record.
  target_ids:
  - traitmech:000075
  evidence_ids:
  - diversity
  - catfamily
  - P06115
  - cytosol
  - cttidentity
findings: []
actions: []
links:
- research/catalase_activity-causal-sources-2026-12-20.json
- research/catalase_activity-causal-research-2026-12-20.md
- history/records/catalase_activity/2026-12-20T193538Z-codex-736e58.yaml
limitations:
- The chemistry article was checked at abstract level. Its model leaves alternative
  microscopic routes open.
- The Ctt1 study supports the activity of a yeast enzyme. It does not establish every
  step of the chemical model in that yeast.
- This review covers reaction chemistry, the cofactor and the distinction between
  enzyme activity and the cell phenotype. The four inherited regulatory and scavenging
  edges, the bacterial examples, taxonomy, synonym and hierarchy were outside this
  review.
- Publication of the archived files is unconfirmed.
- The local catalog matched the archived CTT1 sequence article by identifier and checksum.
  All eight source files were verified in the worktree. Seven historical receipts
  showed pending publication. Library registration of the additional review article
  and current publication status remain unverified.
tags:
- microbiology
- catalase
- enzyme-activity
```
