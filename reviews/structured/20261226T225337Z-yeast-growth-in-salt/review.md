# What does Gpd1 contribute to growth in salt?

- Review: 20261226T225337Z-yeast-growth-in-salt
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T22:43:08Z
- Finished UTC: 2026-12-26T22:53:37Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The yeast study reports colony formation with and without added salt. Gpd1 contributes to sustained growth through glycerol synthesis. The acute viability comparison differs. The earlier chloride study alone could not establish both parts of the phenotype.

## Scope And Provenance

Assess the definition source, example, Gpd1 reference, each edge of the yeast graph and the interpretation of the salt controls.

Selection: The record had a general account of compatible solutes. The archived yeast study contains a separate salt comparison with an explicit control and measurements of glycerol.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 97ce5fadd5d8ac0c461e07128af7fe0e63bf01ca.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000622 | data/traits/environment/halotolerant.yaml | maintained | halotolerant |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000622 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000622 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000622 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000622 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000622 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000622 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000622 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000622 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000622 | The maintained audit reused the verified inventory. The reference entry for Gpd1 is recorded in two traits. |
| ground nodes | passed | True | METPO:1000622 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000622 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000622 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000622 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000622 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000622 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000622 | The maintained command completed successfully. |
| validate history | passed | True | METPO:1000622 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000622 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | METPO:1000622 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | METPO:1000622 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | METPO:1000622 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | METPO:1000622 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000622 | The individual record passed strict validation. |
| canonical structure | passed | True | METPO:1000622 | The structural canonical example audit passed with live resolution disabled. The separate local taxonomy check verifies the example. |
| discussion and provenance tests | passed | True | METPO:1000622 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1000622 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. The new graph links five nodes in one component. The two graphs are separate accounts. |
| source check | passed | True | METPO:1000622 | Checked the growth and acute viability panels, both supplements, the culture catalogue, the enzyme identification and the abstracts for the former example. |
| product comparison | passed | True | METPO:1000622 | The rendered page and discussion index match the source record. The new graph is connected. The audit gained one use of Q00055. All six existing snippet warnings belong to the earlier overview. |
| qc | passed | True | METPO:1000622 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | METPO:1000622 | The 93 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | METPO:1000622 | All 953 examples resolved against the local NCBI Taxonomy release. The same 91 label warnings occurred in other records. Species 4932 contains the S288c and BY4741 strain records. |
| archived protein | passed | True | METPO:1000622 | Validated the reviewed Q00055 record in the native archive against protein name, primary accession, taxon, status and entry and sequence versions. The graph distinguishes the sequence reference from the assay background. |
| Corpus priority tests | failed | False | METPO:1000622 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000622 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the halotolerance row changed. The queue counts the older overview and the new yeast graph as two components. |

## Scientific And Domain Assessments

### What distinguishes halotolerance from a high salt requirement?

identity: supported. Targets: METPO:1000622.

An organism can grow at high salinity and still require elevated salt. The additional comparison at low salinity is essential. The fungal background explicitly illustrates tolerance in organisms that grow best without added salt.

### Does the previous example meet both conditions?

evidence: supported. Targets: METPO:1000622.

The review calls Halobacillus halophilus a moderate halophile. The primary abstract describes how yield and growth rate vary with chloride and reports anion substitution. These observations leave the requirement for high total salinity unresolved. The record retains the comparison in the discussion.

### Which culture did each observation involve?

grounding: supported. Targets: METPO:1000622.

The collection identifies NCYC 87 as distillery yeast. The salt column in Table S1 reports an inhibitory endpoint for that isolate. Figure 6A compares BY4741 with derivatives and includes a control without added NaCl. The example identifies the species and keeps the two strains separate.

### Which protein supplies the intermediate for glycerol synthesis?

graph: supported. Targets: METPO:1000622.

The enzyme study assigns the cytosolic activity to Gpd1 and links its loss to lower glycerol production. The reviewed S288c entry links the same locus YDL022W and PMID:8196651 to the reaction. Glycerol 3-phosphate precedes free glycerol. The sequence reference does not specify the allele in each culture.

### What supports the link from glycerol production to growth in salt?

graph: supported. Targets: METPO:1000622.

Figure 6A shows fewer colony founders at high salt in the strain lacking Gpd1. In separate cultures at intermediate salinity the mean glycerol content was lower in that strain. The highest salinity has no corresponding value for the comparison strain. The evidence supports a contribution at population level. It cannot attribute a colony to a particular glycerol measurement.

### Is the same contribution established for acute survival or growth in glucose?

scope: supported. Targets: METPO:1000622.

The acute viability curves in Figure 7 show a different pattern. The comparison also changes the exposure medium. The nonionic glucose comparison has its own record. The yeast graph addresses continued growth in the presence of NaCl.

### Why does the priority dashboard count two components?

consistency: supported. Targets: METPO:1000622.

The record contains a general overview and a separate yeast mechanism. All five nodes of the new graph connect to the phenotype. The older overview retains six previously recorded missing excerpts. No evidence was transferred from its bacterial pathways to the yeast branch.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/halotolerant.yaml; Definition, canonical example and yeast graph | supports | The record distinguishes growth at high salt from a requirement for it. The general overview and the yeast mechanism have different scopes. |
| other | data/traits/other/osmotic_tolerance.yaml; Yeast graph covering growth in high glucose | context_only | The earlier graph uses the glucose arm. This review evaluates the NaCl arm separately. |
| prior | reviews/structured/20261216T171940Z-osmotic-tolerance-yeast-glycerol/review.yaml; Review of the glucose comparison | context_only | The earlier assessment distinguishes the reference protein, the laboratory background and the culture collection isolate. |
| stratford2019xml | DOI:10.3389/fmicb.2018.03238; Methods on strains and growth endpoints, Results on sustained growth and acute viability, Discussion | supports | The growth comparison identifies YDL022W in the BY4741 background. The study distinguishes chronic growth from recovery after exposure. |
| stratford2019pdf | DOI:10.3389/fmicb.2018.03238; Page 9, Figure 6A, left. Page 10, Figure 7A and 7B, left. | supports | The growth curves diverge at high salt. The acute viability comparison does not show the same effect. |
| isolatess1 | DOI:10.3389/fmicb.2018.03238; Supplementary Table S1, page 1 headings and page 9 rows for NCYC 87 and BY4741 | supports | The NaCl column reports inhibition at 2.4 M for NCYC 87 and 2.3 M for BY4741. The table and the main Methods give different observation periods. |
| glycerols2 | DOI:10.3389/fmicb.2018.03238; Supplementary Table S2, page 1, glycerol content per cell | supports | Table S2 reports duplicate cultures. The two strains have similar means without added salt. The middle row shows a lower mean in the strain lacking Gpd1. Only the parent has values in the highest salt row. |
| ncyc87 | https://www.ncyc.co.uk/catalogue/saccharomyces-cerevisiae-87; Culture number, species and habitat | supports | The catalogue identifies NCYC 87 as distillery yeast. It does not establish the mechanism. |
| gpdpubmed | DOI:10.1128/mcb.14.6.4135-4144.1994; PubMed abstract, GPD1 identity and effects on glycerol production | supports | The authors assign the cytosolic dehydrogenase and report reduced glycerol production. |
| gpd1entry | UniProtKB:Q00055; Reviewed entry, gene, locus, proteome, reaction, annotation evidence and versions | supports | The S288c reference links GO:0141152 to PMID:8196651. It is not a sequence determination for BY4741 or NCYC 87. |
| chloro | DOI:10.1186/1746-1448-4-4; PubMed abstract, description of Halobacillus halophilus | context_only | The authors review chloride dependence in a moderate halophile. |
| ionchoice | DOI:10.1128/aem.64.10.3813-3817.1998; PubMed abstract, chloride dependence of growth and anion comparison | supports | The measurements concern chloride concentration and substitution by bromide. They leave the requirement for high total salinity unresolved. |
| osmotic | DOI:10.1093/femsre/fuy009; PubMed abstract on strategies of osmotic adaptation | context_only | The abstract describes compatible solutes across taxa. It does not verify a growth interval for an individual culture. |
| saltcontrast | DOI:10.3390/genes10050381; Introduction, first paragraph | context_only | The authors explicitly distinguish salt tolerance from a need for salt in discussing fungi. |
| taxonomy | NCBI Taxonomy 2026-07-12; NCBITaxon:4932 with strains NCBITaxon:559292 and NCBITaxon:1247190 | supports | The taxonomy links both strain names to the species. It gives no basis for treating the strains as genetically identical. |
| local | Local study inventory; Salt requirement, taxon names, control strains, article identifiers, protein and locus | context_only | The search identified the yeast comparison, control data and material on chloride dependence. It did not recover an independent growth comparison supporting the earlier bacterial example. |
| catalog | Local library; Same query on additional objects | context_only | Five matches give background on names, genome listings and literature citations. They do not establish the missing growth comparison. |

## Limits And Additional Notes

- Colony counts do not identify the glycerol content of the individual cells that founded colonies. The cultures in Table S2 were separate.
- Figure 7 uses a different endpoint and exposure format. The study does not isolate duration as the sole explanation.
- The study reports different incubation periods in the main Methods and Table S1. A minimum inhibitory concentration is not a maximum concentration supporting growth.
- The protein example represents S288c. No sequence identity across strains is assumed.
- The 1994 enzyme study, the 1998 chloride study and the 2008 and 2018 reviews were checked at abstract level. The older bacterial overview and the separate Halomonas citation were outside the mechanistic reassessment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T225337Z-yeast-growth-in-salt
kind: record
repository: CultureBotAI/TraitMech
title: What does Gpd1 contribute to growth in salt?
started_at: '2026-12-26T22:43:08Z'
finished_at: '2026-12-26T22:53:37Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the archived figures, supplements, culture
    catalogue, taxonomy and enzyme evidence against the proposed graph. No independent
    human review took place.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The yeast study reports colony formation with and without added salt. Gpd1
  contributes to sustained growth through glycerol synthesis. The acute viability
  comparison differs. The earlier chloride study alone could not establish both parts
  of the phenotype.
scope:
  description: Assess the definition source, example, Gpd1 reference, each edge of
    the yeast graph and the interpretation of the salt controls.
  selection: The record had a general account of compatible solutes. The archived
    yeast study contains a separate salt comparison with an explicit control and measurements
    of glycerol.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1000622
  exclusions:
  - target: Legacy bacterial overview and individual Halomonas citation
    reason: The overview supplies context. Its original edges and six missing excerpts
      need separate assessment. None supplies an edge in the yeast mechanism.
  - target: Reanalysis of raw colony counts
    reason: The review used the published summaries and figures. The duplicate glycerol
      cultures cannot resolve individual founders.
source:
  git_revision: 97ce5fadd5d8ac0c461e07128af7fe0e63bf01ca
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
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
    sha256: ed0d07766dee91d567c2aec884368f58bf9c28c1f2e5bdf5d2f571050f5cddc2
    role: context
  - path: app/dashboard/priority.json
    sha256: 20ae29c9c76bd8386cd74f8fa73abcb0cd618f1c95162da411084d1d560cc3d0
    role: context
  - path: app/discussions/data.js
    sha256: 7c1566c903a23e05fbeabf006c95edd577cd0580de07666341b6b819ab928002
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/coverage.png
    sha256: 10cc08a7432a51af0b2f3295483c4eecb76ccb2bea0d495d00f87a4cf3bdc666
    role: context
  - path: dashboard/index.html
    sha256: 02872903d5dba7b0953db2a0cdc8cc6c0b1ac82f7e8e6cd48e259f685b5d60ae
    role: context
  - path: data/traits/environment/halophilic.yaml
    sha256: 68be1a6259fcc0fe64db3da79a5d924b2930de1bf3a1a5ae42751f66dd641db2
    role: context
  - path: data/traits/environment/halophily_preference.yaml
    sha256: 3c478a6fc62a966b490ddb3ab315f1a70c64fd1e38cba2dd1e2d215c1c461f9e
    role: context
  - path: data/traits/environment/halotolerant.yaml
    sha256: d5614f01af948bdc4c51b52faa6aaf61b29790ee18b019ac260fd4a074015538
    role: target
  - path: data/traits/environment/nacl_range.yaml
    sha256: 91d05d0176baec1c5c9455fab5e88d521fed53cba51d9a8c4e8b50761b6d1344
    role: context
  - path: data/traits/other/osmotic_tolerance.yaml
    sha256: 2b31b5a7cdbfcb980b48fec465c33e2da46e46fb5d3509b88d0a8ca30b63c99f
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
  - path: history/records/halotolerant/2026-12-26T224653Z-codex-c84dcf.yaml
    sha256: 6029170600fda30340201939512abbf739cceab621cbdd90823032aa4ef4eb76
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
    sha256: 2999895aa62dc2a84b0be55e7ba6c7b5e52f9bee09fe120959bd00956ad93573
    role: context
  - path: pages/category/ecology.html
    sha256: 02198df9ec318023e477b93820948e364dd11e0131e9963515c3d194eaf174a8
    role: context
  - path: pages/category/environment.html
    sha256: 4fda0fc21c52e789079395a49e79ba4f278db544bdb69ec0ed8fdf37e4f9ffaf
    role: context
  - path: pages/category/genomics.html
    sha256: 46b72cfbb1771115535bd8dcb76b0c399acd8cc818abc806d5e1d3715132f725
    role: context
  - path: pages/category/metabolism.html
    sha256: 1f710eeecde245e543c75062c675e92391a39ffdf2ed2a649094ceee75e4b6f5
    role: context
  - path: pages/category/morphology.html
    sha256: 26cb428194db1bba4b120fda327f30488ac5b3ff8aa7a06e3f8e33e0fb01020f
    role: context
  - path: pages/category/observation.html
    sha256: bd4e3a6c71da15170a45b4a80a5b6ce75d83a4903cbe8b8f1a603cb58bebd99a
    role: context
  - path: pages/category/other.html
    sha256: e3dab092ef62029b399de2bdcab553da437d1d61aa6e005f11216cbd70611b5f
    role: context
  - path: pages/category/physiology.html
    sha256: 4472b251f795305156942d3e5fa5f23e05589c66d57a334b93bd79ffc65c88b7
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 6406da2aa3c44ce89588ed1c5207824b65889e892bca2ed783407113a0ec0d22
    role: context
  - path: pages/category/upper.html
    sha256: a2c261d30c1d14c6aca2673bdbbb0dcdd2f4fdc2aecc06c74b2f4cc836c11235
    role: context
  - path: pages/data/traits.json
    sha256: cd0b0c628f9b99e1c0255a786f4d2e83edd4cba226d2cfefbcd7cada9f711890
    role: context
  - path: pages/graph.html
    sha256: 94edbd428de268dcd8027c1dd4f94997af4304861029207004be3f3f18ee0e77
    role: context
  - path: pages/index.html
    sha256: 72663f1c2c7c23376b58534bd660b6ed04fa39839c07dafd6735330f1736814f
    role: context
  - path: pages/map.html
    sha256: 3039d83e5f785919126d60564066088161b45fe14dac1abb7520d8bfe976b84d
    role: context
  - path: pages/sequence-map.html
    sha256: 4360143b7fba68b42cf63335aa4b8bcda3e7712836e0677fabe0a8bcc33b2c91
    role: context
  - path: pages/traits/environment/halotolerant.html
    sha256: 007a64912e11b7bf30d7d7173e6a16914675a8465572963d055a58590cf1121b
    role: context
  - path: pages/umap.html
    sha256: d792ac575fde627b019f54193bdc88a8ff9accd7a75e69f9066642628ffc841d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 5d9fb91e7240d9d1acffbcca3e74754a75c19584b83f9368dd753252f244183a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 8e1ffcffec9e71704354c6d7e9bac73b7201f5194a994e389b29152258a5b540
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 643fa8473bad0c42d8844ebc270225035a948fff1cea718e0d3b5dc4fabe4206
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 191c3cdb3ddda91b8c6864f16135f7f47290cb37208c82f75a7d84bb5c13b0bd
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3939ff4913d828233fefea5ccd456538d00bd5efbef1d85751ecb333b0a249b0
    role: context
  - path: research/halophily_preference-causal-research-2026-12-20.md
    sha256: aaad8eff019b8ced87735a2c853081417a3802b47bb625a865108fea6d1e8fdd
    role: context
  - path: research/halophily_preference-causal-sources-2026-12-20.json
    sha256: 3d4fb61350c27eb513aaafbfef94f7f3112a69fa861a2276c03a75be7674cc9f
    role: context
  - path: research/halotolerant-yeast-research-2026-12-26.md
    sha256: f73a8df5282fd94437367e66611e1742f8949e19f07cd3008a24ca6b8a7ae78c
    role: context
  - path: research/halotolerant-yeast-sources-2026-12-26.json
    sha256: 5918c6d540f95770b2a29874d5fb35c8138b70a00fbf74b94e9b5fd5955471d2
    role: context
  - path: research/nacl_range-causal-research-2026-12-19.md
    sha256: 906143993be65a02ade4347641bacb46238917b3519f79605528f2d98ed4e748
    role: context
  - path: research/nacl_range-causal-sources-2026-12-19.json
    sha256: d274660001e177e55e64cc58cdb28c85a9e271bbb17fd76ad1c445f4061e4fe0
    role: context
  - path: research/osmotic_tolerance-causal-research-2026-12-16.md
    sha256: d5e5382a2dd66897b722f5fb6d7e33d6fc80342f180c1791fdbcb320e7447ed5
    role: context
  - path: research/osmotic_tolerance-causal-sources-2026-12-16.json
    sha256: 613132ac1c6901fbb5d97c3147a8a98768e1649998395a4691f8313057371aa7
    role: context
  - path: reviews/structured/20261216T171940Z-osmotic-tolerance-yeast-glycerol/review.md
    sha256: e335be743a304f98418a404da996affddf66cdab8b8b6190041f5d13dd7fc51f
    role: context
  - path: reviews/structured/20261216T171940Z-osmotic-tolerance-yeast-glycerol/review.yaml
    sha256: 0b110b34256280d15314f0290105c98e1bf169297ad76a01cff2f8835584ae64
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/audit_canonical_examples.py
    sha256: 3b334e4ec3a5ee2b1c8af589354d400a8ae7c3fbc0d66f574b74345546147701
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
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
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 3edb22561072ab9ff56ca349ed8b0d3f7a7a65f6f76b232d7ef8d86545249a08
    role: context
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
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
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/environment/halotolerant.yaml
  target_id: METPO:1000622
  label: halotolerant
  ownership_note: Review growth with and without added salt in yeast. Check the Gpd1
    assignment, distinguish viability from colony formation and reassess the chloride-dependent
    example.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained audit reused the verified inventory. The reference entry
    for Gpd1 is recorded in two traits.
  target_ids:
  - METPO:1000622
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000622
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
  - METPO:1000622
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
  - METPO:1000622
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 969 records with
    graphs.
  target_ids:
  - METPO:1000622
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 343 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - METPO:1000622
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - METPO:1000622
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - METPO:1000622
  command: just validate-strict data/traits/environment/halotolerant.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The separate local taxonomy check verifies the example.
  target_ids:
  - METPO:1000622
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
  - METPO:1000622
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The trait
    definition and hierarchy are unchanged. The new graph links five nodes in one
    component. The two graphs are separate accounts.
  target_ids:
  - METPO:1000622
  command: .venv/bin/python .temp/causal-20261210/yeast-salt-growth-m5-v1728/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the growth and acute viability panels, both supplements, the culture
    catalogue, the enzyme identification and the abstracts for the former example.
  target_ids:
  - METPO:1000622
  command: .venv/bin/python .temp/causal-20261210/yeast-salt-growth-m5-v1728/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page and discussion index match the source record. The new
    graph is connected. The audit gained one use of Q00055. All six existing snippet
    warnings belong to the earlier overview.
  target_ids:
  - METPO:1000622
  command: .venv/bin/python .temp/causal-20261210/yeast-salt-growth-m5-v1728/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - METPO:1000622
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 93 recorded inputs matched their Git blobs.
  target_ids:
  - METPO:1000622
  command: .venv/bin/python .temp/causal-20261210/yeast-salt-growth-m5-v1728/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: All 953 examples resolved against the local NCBI Taxonomy release. The
    same 91 label warnings occurred in other records. Species 4932 contains the S288c
    and BY4741 strain records.
  target_ids:
  - METPO:1000622
  command: .venv/bin/python .temp/causal-20261210/yeast-salt-growth-m5-v1728/resolve.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: archived-protein
  name: archived protein
  status: passed
  required: true
  summary: Validated the reviewed Q00055 record in the native archive against protein
    name, primary accession, taxon, status and entry and sequence versions. The graph
    distinguishes the sequence reference from the assay background.
  target_ids:
  - METPO:1000622
  command: .venv/bin/python .temp/causal-20261210/yeast-salt-growth-m5-v1728/local_protein.py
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
  - METPO:1000622
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the halotolerance row changed. The queue counts the
    older overview and the new yeast graph as two components.
  target_ids:
  - METPO:1000622
  command: .venv/bin/python .temp/causal-20261210/yeast-salt-growth-m5-v1728/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/halotolerant.yaml
  locator: Definition, canonical example and yeast graph
  accessed_at: '2026-12-26T22:53:37Z'
  support: supports
  summary: The record distinguishes growth at high salt from a requirement for it.
    The general overview and the yeast mechanism have different scopes.
  snapshot_sha256: d5614f01af948bdc4c51b52faa6aaf61b29790ee18b019ac260fd4a074015538
- evidence_id: other
  kind: record_content
  reference: data/traits/other/osmotic_tolerance.yaml
  locator: Yeast graph covering growth in high glucose
  accessed_at: '2026-12-26T22:53:37Z'
  support: context_only
  summary: The earlier graph uses the glucose arm. This review evaluates the NaCl
    arm separately.
  snapshot_sha256: 2b31b5a7cdbfcb980b48fec465c33e2da46e46fb5d3509b88d0a8ca30b63c99f
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261216T171940Z-osmotic-tolerance-yeast-glycerol/review.yaml
  locator: Review of the glucose comparison
  accessed_at: '2026-12-26T22:53:37Z'
  support: context_only
  summary: The earlier assessment distinguishes the reference protein, the laboratory
    background and the culture collection isolate.
  snapshot_sha256: 0b110b34256280d15314f0290105c98e1bf169297ad76a01cff2f8835584ae64
- evidence_id: stratford2019xml
  kind: primary_source
  reference: DOI:10.3389/fmicb.2018.03238
  locator: Methods on strains and growth endpoints, Results on sustained growth and
    acute viability, Discussion
  accessed_at: '2026-12-26T22:53:37Z'
  support: supports
  summary: The growth comparison identifies YDL022W in the BY4741 background. The
    study distinguishes chronic growth from recovery after exposure.
  snapshot_sha256: f99200d393e7c8e24cd2ba38081129729038a8847d2b02a4a44fa762e74dacf7
- evidence_id: stratford2019pdf
  kind: primary_source
  reference: DOI:10.3389/fmicb.2018.03238
  locator: Page 9, Figure 6A, left. Page 10, Figure 7A and 7B, left.
  accessed_at: '2026-12-26T22:53:37Z'
  support: supports
  summary: The growth curves diverge at high salt. The acute viability comparison
    does not show the same effect.
  snapshot_sha256: d89ab70a2bd14f98948715ec767c9d851bef9735995c3da30f7ecf5d84173650
- evidence_id: isolatess1
  kind: primary_source
  reference: DOI:10.3389/fmicb.2018.03238
  locator: Supplementary Table S1, page 1 headings and page 9 rows for NCYC 87 and
    BY4741
  accessed_at: '2026-12-26T22:53:37Z'
  support: supports
  summary: The NaCl column reports inhibition at 2.4 M for NCYC 87 and 2.3 M for BY4741.
    The table and the main Methods give different observation periods.
  snapshot_sha256: b040d0e006d4a324556ee7421da57ecf71429a9bc7bc929de89f28921cd4acdd
- evidence_id: glycerols2
  kind: primary_source
  reference: DOI:10.3389/fmicb.2018.03238
  locator: Supplementary Table S2, page 1, glycerol content per cell
  accessed_at: '2026-12-26T22:53:37Z'
  support: supports
  summary: Table S2 reports duplicate cultures. The two strains have similar means
    without added salt. The middle row shows a lower mean in the strain lacking Gpd1.
    Only the parent has values in the highest salt row.
  snapshot_sha256: f9d8f9efdcabaca738fc8858abdbbdd84a393cbe908ae245b898618a2e980bce
- evidence_id: ncyc87
  kind: authority
  reference: https://www.ncyc.co.uk/catalogue/saccharomyces-cerevisiae-87
  locator: Culture number, species and habitat
  accessed_at: '2026-12-26T22:53:37Z'
  support: supports
  summary: The catalogue identifies NCYC 87 as distillery yeast. It does not establish
    the mechanism.
  snapshot_sha256: ca6778a589f2d9a8813715cba3462415c62eb40496a880754429260b90ff2c38
- evidence_id: gpdpubmed
  kind: primary_source
  reference: DOI:10.1128/mcb.14.6.4135-4144.1994
  locator: PubMed abstract, GPD1 identity and effects on glycerol production
  accessed_at: '2026-12-26T22:53:37Z'
  support: supports
  summary: The authors assign the cytosolic dehydrogenase and report reduced glycerol
    production.
  snapshot_sha256: 746af3dae49282d4d3ecadfc28a1e0b287436d23388d07a5024eb677006c0d9f
- evidence_id: gpd1entry
  kind: authority
  reference: UniProtKB:Q00055
  locator: Reviewed entry, gene, locus, proteome, reaction, annotation evidence and
    versions
  accessed_at: '2026-12-26T22:53:37Z'
  support: supports
  summary: The S288c reference links GO:0141152 to PMID:8196651. It is not a sequence
    determination for BY4741 or NCYC 87.
  snapshot_sha256: a87da4ce0188584719d216b3899bb491d398bd2c3ff11ff0462f72954c447834
- evidence_id: chloro
  kind: primary_source
  reference: DOI:10.1186/1746-1448-4-4
  locator: PubMed abstract, description of Halobacillus halophilus
  accessed_at: '2026-12-26T22:53:37Z'
  support: context_only
  summary: The authors review chloride dependence in a moderate halophile.
  snapshot_sha256: 47595cda083a331b9cbabed3c27263fb1f3bd9beeb4b342790e508043c179910
- evidence_id: ionchoice
  kind: primary_source
  reference: DOI:10.1128/aem.64.10.3813-3817.1998
  locator: PubMed abstract, chloride dependence of growth and anion comparison
  accessed_at: '2026-12-26T22:53:37Z'
  support: supports
  summary: The measurements concern chloride concentration and substitution by bromide.
    They leave the requirement for high total salinity unresolved.
  snapshot_sha256: c3be432bfc5b681361ab3a3628088532ed6e24b202410efddeb19b01e421b999
- evidence_id: osmotic
  kind: primary_source
  reference: DOI:10.1093/femsre/fuy009
  locator: PubMed abstract on strategies of osmotic adaptation
  accessed_at: '2026-12-26T22:53:37Z'
  support: context_only
  summary: The abstract describes compatible solutes across taxa. It does not verify
    a growth interval for an individual culture.
  snapshot_sha256: 134fb6c1adf489db9a2520d1af05c83af59fcabd84721fe4a9c7837b3496ff07
- evidence_id: saltcontrast
  kind: primary_source
  reference: DOI:10.3390/genes10050381
  locator: Introduction, first paragraph
  accessed_at: '2026-12-26T22:53:37Z'
  support: context_only
  summary: The authors explicitly distinguish salt tolerance from a need for salt
    in discussing fungi.
  snapshot_sha256: 6fb335164ddbca85f90da9e5521caa906e173abb0ee94b45dbdce8d5225b069f
- evidence_id: taxonomy
  kind: authority
  reference: NCBI Taxonomy 2026-07-12
  locator: NCBITaxon:4932 with strains NCBITaxon:559292 and NCBITaxon:1247190
  accessed_at: '2026-12-26T22:53:37Z'
  support: supports
  summary: The taxonomy links both strain names to the species. It gives no basis
    for treating the strains as genetically identical.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: local
  kind: search
  reference: Local study inventory
  locator: Salt requirement, taxon names, control strains, article identifiers, protein
    and locus
  accessed_at: '2026-12-26T22:53:37Z'
  support: context_only
  summary: The search identified the yeast comparison, control data and material on
    chloride dependence. It did not recover an independent growth comparison supporting
    the earlier bacterial example.
  snapshot_sha256: fb0249702ed313416d040b01172e0fc4617691d29d9a7a4ac01ad7b6d60860a8
  search_scope: Examined 4,966 text layers including hidden and ignored paths. The
    43 matches include references, short text and repeated representations. No OCR
    or retrieval.
- evidence_id: catalog
  kind: search
  reference: Local library
  locator: Same query on additional objects
  accessed_at: '2026-12-26T22:53:37Z'
  support: context_only
  summary: Five matches give background on names, genome listings and literature citations.
    They do not establish the missing growth comparison.
  snapshot_sha256: 6ce0163e7720c03be7a8de096af7da9d0fe8dc7d029aa1270448949be6b4a284
  search_scope: Read 1,487 additional cached text layers. Excluded 175 uncached objects,
    245 objects in other formats and 82 duplicates of worktree sources.
assessments:
- assessment_id: distinction
  area: identity
  topic: What distinguishes halotolerance from a high salt requirement?
  outcome: supported
  summary: An organism can grow at high salinity and still require elevated salt.
    The additional comparison at low salinity is essential. The fungal background
    explicitly illustrates tolerance in organisms that grow best without added salt.
  target_ids:
  - METPO:1000622
  evidence_ids:
  - record
  - saltcontrast
  - osmotic
- assessment_id: replacement
  area: evidence
  topic: Does the previous example meet both conditions?
  outcome: supported
  summary: The review calls Halobacillus halophilus a moderate halophile. The primary
    abstract describes how yield and growth rate vary with chloride and reports anion
    substitution. These observations leave the requirement for high total salinity
    unresolved. The record retains the comparison in the discussion.
  target_ids:
  - METPO:1000622
  evidence_ids:
  - chloro
  - ionchoice
  - local
  - catalog
- assessment_id: isolate
  area: grounding
  topic: Which culture did each observation involve?
  outcome: supported
  summary: The collection identifies NCYC 87 as distillery yeast. The salt column
    in Table S1 reports an inhibitory endpoint for that isolate. Figure 6A compares
    BY4741 with derivatives and includes a control without added NaCl. The example
    identifies the species and keeps the two strains separate.
  target_ids:
  - METPO:1000622
  evidence_ids:
  - isolatess1
  - ncyc87
  - stratford2019pdf
  - stratford2019xml
  - taxonomy
- assessment_id: activity
  area: graph
  topic: Which protein supplies the intermediate for glycerol synthesis?
  outcome: supported
  summary: The enzyme study assigns the cytosolic activity to Gpd1 and links its loss
    to lower glycerol production. The reviewed S288c entry links the same locus YDL022W
    and PMID:8196651 to the reaction. Glycerol 3-phosphate precedes free glycerol.
    The sequence reference does not specify the allele in each culture.
  target_ids:
  - METPO:1000622
  evidence_ids:
  - gpdpubmed
  - gpd1entry
  - taxonomy
  - stratford2019xml
- assessment_id: growth
  area: graph
  topic: What supports the link from glycerol production to growth in salt?
  outcome: supported
  summary: Figure 6A shows fewer colony founders at high salt in the strain lacking
    Gpd1. In separate cultures at intermediate salinity the mean glycerol content
    was lower in that strain. The highest salinity has no corresponding value for
    the comparison strain. The evidence supports a contribution at population level.
    It cannot attribute a colony to a particular glycerol measurement.
  target_ids:
  - METPO:1000622
  evidence_ids:
  - stratford2019xml
  - stratford2019pdf
  - glycerols2
  - gpdpubmed
- assessment_id: specificity
  area: scope
  topic: Is the same contribution established for acute survival or growth in glucose?
  outcome: supported
  summary: The acute viability curves in Figure 7 show a different pattern. The comparison
    also changes the exposure medium. The nonionic glucose comparison has its own
    record. The yeast graph addresses continued growth in the presence of NaCl.
  target_ids:
  - METPO:1000622
  evidence_ids:
  - stratford2019pdf
  - stratford2019xml
  - other
  - prior
- assessment_id: structure
  area: consistency
  topic: Why does the priority dashboard count two components?
  outcome: supported
  summary: The record contains a general overview and a separate yeast mechanism.
    All five nodes of the new graph connect to the phenotype. The older overview retains
    six previously recorded missing excerpts. No evidence was transferred from its
    bacterial pathways to the yeast branch.
  target_ids:
  - METPO:1000622
  evidence_ids:
  - record
  - other
findings: []
actions: []
links:
- research/halotolerant-yeast-sources-2026-12-26.json
- research/halotolerant-yeast-research-2026-12-26.md
- history/records/halotolerant/2026-12-26T224653Z-codex-c84dcf.yaml
- data/traits/other/osmotic_tolerance.yaml
- reviews/structured/20261216T171940Z-osmotic-tolerance-yeast-glycerol/review.yaml
limitations:
- Colony counts do not identify the glycerol content of the individual cells that
  founded colonies. The cultures in Table S2 were separate.
- Figure 7 uses a different endpoint and exposure format. The study does not isolate
  duration as the sole explanation.
- The study reports different incubation periods in the main Methods and Table S1.
  A minimum inhibitory concentration is not a maximum concentration supporting growth.
- The protein example represents S288c. No sequence identity across strains is assumed.
- The 1994 enzyme study, the 1998 chloride study and the 2008 and 2018 reviews were
  checked at abstract level. The older bacterial overview and the separate Halomonas
  citation were outside the mechanistic reassessment.
tags:
- microbiology
- yeast
- halotolerance
- growth
```
