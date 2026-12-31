# Induction and activation of Gpd1 in the yeast stress response

- Review: 20261228T021624Z-yeast-stress-response-and-gpd1
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T02:05:54Z
- Finished UTC: 2026-12-28T02:16:24Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The yeast studies support separate contributions of gene expression and enzyme activation. The benefit of prior exposure depends on the readout. The original bacterial graph still needs source verification.

## Scope And Provenance

Check the new yeast example and its eight causal edges, compare the assay endpoints and verify preservation of the original bacterial branch.

Selection: The record gives a broad definition and a single bacterial graph. Independent yeast studies allow a comparison between changes in RNA and enzyme activity.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base b0e42a1419aff88a6ed77cf029ef9c12c4050852.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000078 | data/traits/physiology/stress_response.yaml | maintained | stress response |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000078 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000078 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000078 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000078 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000078 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000078 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000078 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000078 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000078 | The UniProt audit reported no findings for 656 uses. |
| ground nodes | passed | True | traitmech:000078 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000078 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000078 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000078 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000078 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000078 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000078 | The discussion index gained two open questions about the acute viability result and earlier bacterial evidence. |
| validate history | passed | True | traitmech:000078 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000078 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000078 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000078 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000078 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000078 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000078 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000078 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000078 | All 988 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000078 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000078 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | traitmech:000078 | Fifteen excerpts matched six source passages. Both plot pages matched fresh renders of the article. The key and caption in Figure 7C disagree. The source inventory preserves all ten original edges. |
| rendered | passed | True | traitmech:000078 | The generated page contains nineteen nodes, eighteen edges, four organism examples and two protein examples. The check covered the HTML, embedded graph data and evidence text. It did not exercise browser interactions. |
| taxonomy | passed | True | traitmech:000078 | All 988 examples resolved. The 88 existing label differences elsewhere are unchanged. The new example uses the species label for budding yeast. The S288c protein example has a separate taxon. |
| qc | passed | True | traitmech:000078 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000078 | All 130 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000078 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000078 | Only the stress response row changed, moving from CURATE_ROOT to ALREADY_DEEP. Both revisions yield the same 20 pH and salinity recommendations and both fail the same assertions. |

## Scientific And Domain Assessments

### Does the cellular response fit the definition?

identity: supported. Targets: traitmech:000078.

Budding yeast changes expression and enzyme activity in response to increased osmolarity. Those changes contribute to recovery. The existing definition gives one bacterial example and permits this separate yeast mechanism.

### Which enzyme and which organism were checked?

grounding: supported. Targets: traitmech:000078.

Q00055 identifies YDL022W in the S288c proteome. The paper identifies the same locus in BY4741. The canonical example names the species. This explains the absence of an exact strain match in the coverage report. The experimental allele remains unspecified.

### Does induction explain the complete change in activity?

graph: supported. Targets: traitmech:000078.

Edges 1 and 3 describe the contribution of induction. Loss of Hog1 impaired the increase in both transcript and activity. Glycerol accumulation persisted in part. The study gives no estimate of how much activity depends on the change in RNA.

### Why represent a second input to activity?

graph: supported. Targets: traitmech:000078.

Edges 2 and 4 concern removal of phosphate from Gpd1. The authors describe joint control of growth by induction and activation. Their abstract supports the direction of the effect without resolving the relative contributions.

### Does Gpd1 release free glycerol?

grounding: supported. Targets: traitmech:000078.

Edges 5 and 6 identify an NAD-dependent reaction that supplies a phosphorylated intermediate. The protein entry cites the same biochemical paper. Counting the annotation separately would overstate replication.

### Which protective effect is supported?

graph: supported. Targets: traitmech:000078.

Edges 7 and 8 concern adaptation and colony formation during continued stress. The Gpd1 comparison loses the shift seen for the parent in Figure 6B. The group averages for glycerol cannot explain the behavior of individual cells.

### Can individual viability values be assigned to prior exposure?

evidence: concern. Targets: traitmech:000078.

The caption and the key in Figure 7C disagree about the open and filled symbols. The authors report a benefit even without Gpd1. No numerical comparison of treatments should be inferred from the figure alone.

### How much of the original graph was verified?

provenance: concern. Targets: traitmech:000078.

The ten bacterial edges match their earlier content and still lack source passages. The study of yeast cannot verify the claims about RpoS or alarmone regulation.

### Did generation preserve the two mechanisms?

evidence: supported. Targets: traitmech:000078.

The graph data and the rendered evidence agree with the source record. The page retains both protein examples and marks both questions open.

## Findings

### bacterial-passages: The ten bacterial edges still lack supporting passages

major / open / confirmed; issue key: stress-response-bacterial-evidence.

The record retains the earlier references and notes. The corresponding passages remain unverified. One record-level evidence item also lacks an excerpt.

## Recommended Actions And Acceptance Checks

### verify-bacterial-edges

Review the earlier bacterial branch against the primary papers, separating regulation of RpoS production from transcription by RpoS.

- Match each retained assertion to a checked passage in the cited source and keep its organism and conditions explicit.
- Check the original source for the record-level statement on oxidative stress.
- Preserve the distinction between transcript abundance, enzyme activity, colony formation and acute viability in the yeast example.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/stress_response.yaml; Definition, canonical examples, both graphs and discussions | supports | The yeast graph adds eight edges to a record that already had a ten-edge bacterial graph. The bacterial edge notes lack excerpts. |
| previous | reviews/structured/20261228T014805Z-salinity-breadth-and-yeast-colonies/review.yaml; Yeast colony formation across salinities | supports | The earlier review considered breadth of growth. It distinguished the S288c protein reference from the BY4741 comparison strain. |
| background | research/traits/physiology/stress_response-deep-research-falcon.md; Stress response evidence report | supports | The provider report identifies multiple bacterial responses. It supplies context for the older graph. All new excerpts come from primary sources. |
| induction | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=8196651&amp;retmode=xml; PubMed abstract, PMID 8196651 | supports | Loss of Hog1 prevented the usual increases in RNA and enzyme activity. Glycerol still increased to some extent. Cells lacking Gpd1 made little glycerol. |
| activation | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A22988299%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json; Europe PMC abstract, PMID 22988299 | supports | The authors connect removal of phosphate to activation of Gpd1 and describe a joint effect with transcriptional induction on growth. |
| strain | https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/PMC6333755.1.xml; Methods, strain list and Results for Figures 6B and 7C | supports | The BY4741 comparison identifies YDL022W. The Results distinguish colony formation under continued stress from a viability assay following brief exposure. |
| plots | https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/PMC6333755.1.pdf; Pages 8–10, Figures 6B and 7C | supports | The shift in the parent curve is absent in the Gpd1 comparison in Figure 6B. The key in Figure 7C assigns open symbols to prior exposure. The caption assigns those same symbols to controls. |
| averages | https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/Data_Sheet_2.PDF; Supplementary Table S2, glycerol rows | supports | Glycerol content was measured separately. The table cannot identify which individual cells subsequently formed colonies. |
| protein | https://rest.uniprot.org/uniprotkb/Q00055.json; Q00055, entry 229, sequence 4, catalytic activity | supports | The reviewed S288c protein carries the locus name YDL022W and a reaction annotation linked to PMID 8196651. BY4741 is the strain used for the colony comparison. |
| go | Gene Ontology; GO:0006470, GO:0141152, GO:0006114, GO:0071474 | supports | The graph separates dephosphorylation, enzyme activity, biosynthesis and the cellular response to increased osmolarity. |
| trace | research/stress_response-yeast-sources-2026-12-28.json; Earlier claims and new evidence | supports | All earlier edges, examples and evidence are accounted for. The inventory identifies six source objects and fifteen new excerpts. |
| render | pages/traits/physiology/stress_response.html; Rendered evidence and graph data | supports | The page contains both graphs, both protein references, all four examples and the open discussion questions. |

## Limits And Additional Notes

- No full text for the two primary reports on molecular regulation was used. The available abstracts support pathway dependence and the authors’ interpretation of cooperative control.
- A reference sequence is distinct from a strain sequence. The BY4741 study measured colony formation and viability.
- No treatment-specific readings from Figure 7C. The caption and key disagree.
- The original bacterial graph and its citations await verification.
- This is author self-review of an individual record. No new source was fetched. The local product check skipped 122 entries. The optional priority failures reproduce on the parent commit.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T021624Z-yeast-stress-response-and-gpd1
kind: record
repository: CultureBotAI/TraitMech
title: Induction and activation of Gpd1 in the yeast stress response
started_at: '2026-12-28T02:05:54Z'
finished_at: '2026-12-28T02:16:24Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the primary abstracts with the article
    text and figures, checked the protein reference and inspected the committed change.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The yeast studies support separate contributions of gene expression and enzyme
  activation. The benefit of prior exposure depends on the readout. The original bacterial
  graph still needs source verification.
scope:
  description: Check the new yeast example and its eight causal edges, compare the
    assay endpoints and verify preservation of the original bacterial branch.
  selection: The record gives a broad definition and a single bacterial graph. Independent
    yeast studies allow a comparison between changes in RNA and enzyme activity.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000078
  exclusions:
  - target: Scientific verification of the bacterial branch
    reason: The earlier references and their missing passages require separate source
      review.
source:
  git_revision: b0e42a1419aff88a6ed77cf029ef9c12c4050852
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
    sha256: afe3288d07ebbdc016f34ac1168b3527226c7916daecc63bb6594d6c9c63f50e
    role: context
  - path: app/dashboard/priority.json
    sha256: e3eb0d01b9a2a7a7589a5a7aeb0275583f7723b3ac9a2e7552e436d1a01165ea
    role: context
  - path: app/discussions/data.js
    sha256: 79a6eecc62573e9c7c9821e6bb23ac667df2086421efee9e7b9ae0b00b197169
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
  - path: dashboard/coverage.png
    sha256: 78e1116f85a83c4e5969cbeccb62fa695ea4158176d42f4eb3a2437c7858dade
    role: context
  - path: dashboard/index.html
    sha256: bbf4ca4e98e6016eeeab70296f0cec1137a560f23eda848db49481cc0e250a18
    role: context
  - path: data/traits/environment/euryhaline.yaml
    sha256: 0c3564fd7f5399d38d9ce0a159419d03f032e0266ca320b366150e05066229a3
    role: context
  - path: data/traits/environment/halotolerant.yaml
    sha256: d5614f01af948bdc4c51b52faa6aaf61b29790ee18b019ac260fd4a074015538
    role: context
  - path: data/traits/other/osmotic_tolerance.yaml
    sha256: 2b31b5a7cdbfcb980b48fec465c33e2da46e46fb5d3509b88d0a8ca30b63c99f
    role: context
  - path: data/traits/physiology/cold_shock_response.yaml
    sha256: 5e131592cffeb87cd2081b3c70a885c3a9d667a52c02cd82537691a1ca57be61
    role: context
  - path: data/traits/physiology/heat_shock_response.yaml
    sha256: 61779b3752cfbc750611471851d6a4adb5d5e7c8c63ff12caf4ec9e57e3b69c8
    role: context
  - path: data/traits/physiology/homeoviscous_adaptation.yaml
    sha256: 0cdd365c80dcb001ae0c3d7c76f3d9a5947226ad22ae253b24a57cfc9e520ad2
    role: context
  - path: data/traits/physiology/oxidative_stress_response.yaml
    sha256: 39de6b1c21b3d0b341bcad45d03b347bb86c0273c47ce848eb3735c53a7becef
    role: context
  - path: data/traits/physiology/sos_response.yaml
    sha256: 0a4f18289d61db084439951f81f4b8486201fb14a18c19cb3c3dbf3367b3f5b8
    role: context
  - path: data/traits/physiology/stress_response.yaml
    sha256: 97999a257a451a01ecf25399c4795112ee99117aab6310abb023ededaf4bb419
    role: target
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
  - path: history/records/stress_response/2026-12-28T020924Z-codex-71b46d.yaml
    sha256: 797655ec8d92c0f761dee07449122119cf77c0cd7072781feb24a84034f6aea4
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
    sha256: 373a36c73dec392adda971b3284b4828439af716e14003ad92941de00049da16
    role: context
  - path: pages/category/ecology.html
    sha256: 5ed169d26c39dfdec5f62da7d72cf2f7d8a39352e17394e94df9a942f7a58f8a
    role: context
  - path: pages/category/environment.html
    sha256: f185c16230be9a220ae7c95b41a3d54cba7432adb8cb887804af15674886d6bb
    role: context
  - path: pages/category/genomics.html
    sha256: 09e13eae2bbf0828cd90d8326a33030d5e37608f5c1f0c59d487ef21ba10c363
    role: context
  - path: pages/category/metabolism.html
    sha256: 1268afc2b581616710624959aba297fa66a86ffc5af610f5a0ba7ce15380bf0a
    role: context
  - path: pages/category/morphology.html
    sha256: 2451cb837174b48a65bfa882dcee589dcd017e2aad8ae9ff09a34771d3283e90
    role: context
  - path: pages/category/observation.html
    sha256: 844eab8591b2f4430fab86f0f68d02e9ba2efcc6002bb51372f6dbd20c2babad
    role: context
  - path: pages/category/other.html
    sha256: 67827974b67de39e0cff54bc6248930a0a0f4b4209a5603fc340587f16b812cf
    role: context
  - path: pages/category/physiology.html
    sha256: 9276d39d0ae3eb623f44c06781483d592f62e6fa92fe2ffa5ad10a022dc4f4fb
    role: context
  - path: pages/category/quantitative_property.html
    sha256: d2731a5186e26442572e715c47ceb64d1b303f6156d59e07c22acf9484c03654
    role: context
  - path: pages/category/upper.html
    sha256: 86a28360217049a9b106cce601858719a6a365f97f33af34fcda139277687b88
    role: context
  - path: pages/data/traits.json
    sha256: a2c6e47180eb4fe3c033f1f60eb5c8cf82cf220ae8b9072db5b0ac39bb01448c
    role: context
  - path: pages/graph.html
    sha256: ec21b107b3c87c293b7da702dc0b626445ea6f3390a30f874fd94237ea9404bf
    role: context
  - path: pages/index.html
    sha256: 7cb8e03869bd8a74c7e5d08ee47243f5cac66613657f2bb84074a21da7dac225
    role: context
  - path: pages/map.html
    sha256: 483b2065b646add881d300835447b317029cfc88a56aae8cac9c96bc33d80731
    role: context
  - path: pages/sequence-map.html
    sha256: 62c9f0e51f832f52bb88955196338657015b517a0ce539fc7bfffcec76660efb
    role: context
  - path: pages/traits/physiology/stress_response.html
    sha256: 60b6182537e50239b94870e707f3b664fcea58ae88ef1eb52e93de227077a7d6
    role: context
  - path: pages/umap.html
    sha256: aa33deb2ca3198107a66f628ddff865cff255b086cb230333f4041e319c1d7df
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8bbe8688bb396fcb86935eb22ae6b6db9e7ad5691b01828e5a01e465af95087b
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 809c6eab3384f2a5ff5681be0342fa3eeffc9dd008c38f61af4cd029e738e4aa
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 8c46118e17602e986df93b7127d97e41f80f39956f3d55ba7c726047f6782b1e
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 2b667d2e0c472e94eec1ad18fbe8de390f0800355596fdb0c133d59f9fad57b8
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 5e1802e0f3564dddc12ba69fa76b9a5af90dd7fe387421621438f44e414ce4dd
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: c04498001b4822510305d123dc57008c7980e4ca32d938b3d3634e56592d0cfd
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 10cec5d1084b7818b0b6d29a443c4c39bef2b09b7d236cace4f537301af96161
    role: context
  - path: research/euryhaline-breadth-research-2026-12-28.md
    sha256: eec436db6eb395d2e198b96ccd7cfc6a86cdc9aacef3dad9b56e5f51e76bcee5
    role: context
  - path: research/euryhaline-breadth-sources-2026-12-28.json
    sha256: a73fa396adc0496a5cf60482da80665c7b073a23ee945fda1dc9cb8dc41dcd4a
    role: context
  - path: research/halotolerant-yeast-research-2026-12-26.md
    sha256: f73a8df5282fd94437367e66611e1742f8949e19f07cd3008a24ca6b8a7ae78c
    role: context
  - path: research/halotolerant-yeast-sources-2026-12-26.json
    sha256: 5918c6d540f95770b2a29874d5fb35c8138b70a00fbf74b94e9b5fd5955471d2
    role: context
  - path: research/osmotic_tolerance-causal-research-2026-12-16.md
    sha256: d5e5382a2dd66897b722f5fb6d7e33d6fc80342f180c1791fdbcb320e7447ed5
    role: context
  - path: research/osmotic_tolerance-causal-sources-2026-12-16.json
    sha256: 613132ac1c6901fbb5d97c3147a8a98768e1649998395a4691f8313057371aa7
    role: context
  - path: research/stress_response-yeast-research-2026-12-28.md
    sha256: 72b281399df6f23b178193276aac2995373cde45ae083cc5f43b7eb98103ccfd
    role: context
  - path: research/stress_response-yeast-sources-2026-12-28.json
    sha256: f1f3c95124dcdefda414af5ae35f38747bc3eec743003a202860d6a994e1640b
    role: context
  - path: research/traits/physiology/stress_response-deep-research-falcon.md
    sha256: d7aa535819fd499ce0f20ec3e03a36db59fd9b3e61de094b1de701978c19ad56
    role: context
  - path: reviews/structured/20261228T014805Z-salinity-breadth-and-yeast-colonies/review.md
    sha256: cba3cbcad57bf392df134c3c7873b0192963476633c2fc421875c727ef53eed8
    role: context
  - path: reviews/structured/20261228T014805Z-salinity-breadth-and-yeast-colonies/review.yaml
    sha256: 9322ec5b5792fd48eb10ef4e1f129b863b7dcfe6a780ff3be8d019f59cdd557d
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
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
  target_id: traitmech:000078
  path: data/traits/physiology/stress_response.yaml
  label: stress response
  ownership_note: Assess the yeast osmotic response from signal-dependent induction
    to glycerol production. Keep the bacterial branch distinct and identify unresolved
    claims.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 656 uses.
  target_ids:
  - traitmech:000078
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions about the acute viability
    result and earlier bacterial evidence.
  target_ids:
  - traitmech:000078
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000078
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
  - traitmech:000078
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
  - traitmech:000078
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000078
  command: just validate data/traits/physiology/stress_response.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000078
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 387 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000078
  command: uv run --offline pytest -q --tb=short tests/test_discussions_deep_links.py
    tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py
    tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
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
  - traitmech:000078
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000078
  command: just validate-strict data/traits/physiology/stress_response.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 988 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000078
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: A separate run passed all 45 tests on discussion anchors and data, curation
    events and offline snippet verification. Some also ran in the focused suite.
  target_ids:
  - traitmech:000078
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed graph, coverage, predicate, discussion and excerpt
    checks. Validation rejected the deletion of a subject, predicate or evidence reference
    and the use of an invalid scope.
  target_ids:
  - traitmech:000078
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Fifteen excerpts matched six source passages. Both plot pages matched fresh
    renders of the article. The key and caption in Figure 7C disagree. The source
    inventory preserves all ten original edges.
  target_ids:
  - traitmech:000078
  command: Verify the extracts, reread the plots and compare the figure captions
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page contains nineteen nodes, eighteen edges, four organism
    examples and two protein examples. The check covered the HTML, embedded graph
    data and evidence text. It did not exercise browser interactions.
  target_ids:
  - traitmech:000078
  command: Compare both rendered graphs and the discussion data with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 988 examples resolved. The 88 existing label differences elsewhere
    are unchanged. The new example uses the species label for budding yeast. The S288c
    protein example has a separate taxon.
  target_ids:
  - traitmech:000078
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000078
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 130 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000078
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
  - traitmech:000078
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the stress response row changed, moving from CURATE_ROOT to ALREADY_DEEP.
    Both revisions yield the same 20 pH and salinity recommendations and both fail
    the same assertions.
  target_ids:
  - traitmech:000078
  command: Compare the two sets of priority data and repeat both failed assertions
    on the parent and current revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/stress_response.yaml
  locator: Definition, canonical examples, both graphs and discussions
  accessed_at: '2026-12-28T02:16:24Z'
  support: supports
  summary: The yeast graph adds eight edges to a record that already had a ten-edge
    bacterial graph. The bacterial edge notes lack excerpts.
  snapshot_sha256: 97999a257a451a01ecf25399c4795112ee99117aab6310abb023ededaf4bb419
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261228T014805Z-salinity-breadth-and-yeast-colonies/review.yaml
  locator: Yeast colony formation across salinities
  accessed_at: '2026-12-28T02:16:24Z'
  support: supports
  summary: The earlier review considered breadth of growth. It distinguished the S288c
    protein reference from the BY4741 comparison strain.
  snapshot_sha256: 9322ec5b5792fd48eb10ef4e1f129b863b7dcfe6a780ff3be8d019f59cdd557d
- evidence_id: background
  kind: record_content
  reference: research/traits/physiology/stress_response-deep-research-falcon.md
  locator: Stress response evidence report
  accessed_at: '2026-12-28T02:16:24Z'
  support: supports
  summary: The provider report identifies multiple bacterial responses. It supplies
    context for the older graph. All new excerpts come from primary sources.
  snapshot_sha256: d7aa535819fd499ce0f20ec3e03a36db59fd9b3e61de094b1de701978c19ad56
- evidence_id: induction
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8196651&retmode=xml
  locator: PubMed abstract, PMID 8196651
  accessed_at: '2026-12-28T02:16:24Z'
  support: supports
  summary: Loss of Hog1 prevented the usual increases in RNA and enzyme activity.
    Glycerol still increased to some extent. Cells lacking Gpd1 made little glycerol.
  snapshot_sha256: 746af3dae49282d4d3ecadfc28a1e0b287436d23388d07a5024eb677006c0d9f
- evidence_id: activation
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A22988299%20AND%20SRC%3AMED&resultType=core&format=json
  locator: Europe PMC abstract, PMID 22988299
  accessed_at: '2026-12-28T02:16:24Z'
  support: supports
  summary: The authors connect removal of phosphate to activation of Gpd1 and describe
    a joint effect with transcriptional induction on growth.
  snapshot_sha256: b753975a8a91545a5e3d687ec8654b7a45dca518ba3cc2621cfe46334c909145
- evidence_id: strain
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/PMC6333755.1.xml
  locator: Methods, strain list and Results for Figures 6B and 7C
  accessed_at: '2026-12-28T02:16:24Z'
  support: supports
  summary: The BY4741 comparison identifies YDL022W. The Results distinguish colony
    formation under continued stress from a viability assay following brief exposure.
  snapshot_sha256: f99200d393e7c8e24cd2ba38081129729038a8847d2b02a4a44fa762e74dacf7
- evidence_id: plots
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/PMC6333755.1.pdf
  locator: Pages 8–10, Figures 6B and 7C
  accessed_at: '2026-12-28T02:16:24Z'
  support: supports
  summary: The shift in the parent curve is absent in the Gpd1 comparison in Figure
    6B. The key in Figure 7C assigns open symbols to prior exposure. The caption assigns
    those same symbols to controls.
  snapshot_sha256: d89ab70a2bd14f98948715ec767c9d851bef9735995c3da30f7ecf5d84173650
- evidence_id: averages
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/Data_Sheet_2.PDF
  locator: Supplementary Table S2, glycerol rows
  accessed_at: '2026-12-28T02:16:24Z'
  support: supports
  summary: Glycerol content was measured separately. The table cannot identify which
    individual cells subsequently formed colonies.
  snapshot_sha256: f9d8f9efdcabaca738fc8858abdbbdd84a393cbe908ae245b898618a2e980bce
- evidence_id: protein
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q00055.json
  locator: Q00055, entry 229, sequence 4, catalytic activity
  accessed_at: '2026-12-28T02:16:24Z'
  support: supports
  summary: The reviewed S288c protein carries the locus name YDL022W and a reaction
    annotation linked to PMID 8196651. BY4741 is the strain used for the colony comparison.
  snapshot_sha256: a87da4ce0188584719d216b3899bb491d398bd2c3ff11ff0462f72954c447834
- evidence_id: go
  kind: database
  reference: Gene Ontology
  locator: GO:0006470, GO:0141152, GO:0006114, GO:0071474
  accessed_at: '2026-12-28T02:16:24Z'
  support: supports
  summary: The graph separates dephosphorylation, enzyme activity, biosynthesis and
    the cellular response to increased osmolarity.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: trace
  kind: record_content
  reference: research/stress_response-yeast-sources-2026-12-28.json
  locator: Earlier claims and new evidence
  accessed_at: '2026-12-28T02:16:24Z'
  support: supports
  summary: All earlier edges, examples and evidence are accounted for. The inventory
    identifies six source objects and fifteen new excerpts.
  snapshot_sha256: f1f3c95124dcdefda414af5ae35f38747bc3eec743003a202860d6a994e1640b
- evidence_id: render
  kind: record_content
  reference: pages/traits/physiology/stress_response.html
  locator: Rendered evidence and graph data
  accessed_at: '2026-12-28T02:16:24Z'
  support: supports
  summary: The page contains both graphs, both protein references, all four examples
    and the open discussion questions.
  snapshot_sha256: 60b6182537e50239b94870e707f3b664fcea58ae88ef1eb52e93de227077a7d6
assessments:
- assessment_id: identity
  area: identity
  topic: Does the cellular response fit the definition?
  outcome: supported
  summary: Budding yeast changes expression and enzyme activity in response to increased
    osmolarity. Those changes contribute to recovery. The existing definition gives
    one bacterial example and permits this separate yeast mechanism.
  target_ids:
  - traitmech:000078
  evidence_ids:
  - record
  - induction
  - activation
- assessment_id: identity-gpd
  area: grounding
  topic: Which enzyme and which organism were checked?
  outcome: supported
  summary: Q00055 identifies YDL022W in the S288c proteome. The paper identifies the
    same locus in BY4741. The canonical example names the species. This explains the
    absence of an exact strain match in the coverage report. The experimental allele
    remains unspecified.
  target_ids:
  - traitmech:000078
  evidence_ids:
  - record
  - protein
  - strain
  - previous
- assessment_id: induction-route
  area: graph
  topic: Does induction explain the complete change in activity?
  outcome: supported
  summary: Edges 1 and 3 describe the contribution of induction. Loss of Hog1 impaired
    the increase in both transcript and activity. Glycerol accumulation persisted
    in part. The study gives no estimate of how much activity depends on the change
    in RNA.
  target_ids:
  - traitmech:000078
  evidence_ids:
  - induction
  - activation
  - record
- assessment_id: activation-route
  area: graph
  topic: Why represent a second input to activity?
  outcome: supported
  summary: Edges 2 and 4 concern removal of phosphate from Gpd1. The authors describe
    joint control of growth by induction and activation. Their abstract supports the
    direction of the effect without resolving the relative contributions.
  target_ids:
  - traitmech:000078
  evidence_ids:
  - activation
  - go
  - record
- assessment_id: reaction
  area: grounding
  topic: Does Gpd1 release free glycerol?
  outcome: supported
  summary: Edges 5 and 6 identify an NAD-dependent reaction that supplies a phosphorylated
    intermediate. The protein entry cites the same biochemical paper. Counting the
    annotation separately would overstate replication.
  target_ids:
  - traitmech:000078
  evidence_ids:
  - protein
  - induction
  - go
- assessment_id: outcome
  area: graph
  topic: Which protective effect is supported?
  outcome: supported
  summary: Edges 7 and 8 concern adaptation and colony formation during continued
    stress. The Gpd1 comparison loses the shift seen for the parent in Figure 6B.
    The group averages for glycerol cannot explain the behavior of individual cells.
  target_ids:
  - traitmech:000078
  evidence_ids:
  - activation
  - strain
  - plots
  - averages
- assessment_id: acute
  area: evidence
  topic: Can individual viability values be assigned to prior exposure?
  outcome: concern
  summary: The caption and the key in Figure 7C disagree about the open and filled
    symbols. The authors report a benefit even without Gpd1. No numerical comparison
    of treatments should be inferred from the figure alone.
  target_ids:
  - traitmech:000078
  evidence_ids:
  - strain
  - plots
  - record
- assessment_id: bacterial
  area: provenance
  topic: How much of the original graph was verified?
  outcome: concern
  summary: The ten bacterial edges match their earlier content and still lack source
    passages. The study of yeast cannot verify the claims about RpoS or alarmone regulation.
  target_ids:
  - traitmech:000078
  evidence_ids:
  - record
  - trace
  - background
- assessment_id: display
  area: evidence
  topic: Did generation preserve the two mechanisms?
  outcome: supported
  summary: The graph data and the rendered evidence agree with the source record.
    The page retains both protein examples and marks both questions open.
  target_ids:
  - traitmech:000078
  evidence_ids:
  - render
  - record
  - trace
findings:
- finding_id: bacterial-passages
  issue_key: stress-response-bacterial-evidence
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The ten bacterial edges still lack supporting passages
  description: The record retains the earlier references and notes. The corresponding
    passages remain unverified. One record-level evidence item also lacks an excerpt.
  target_ids:
  - traitmech:000078
  field_paths:
  - causal_graphs
  - evidence
  - discussions#stress-response-bacterial-sources
  evidence_ids:
  - record
  - trace
  - background
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/stress_response.yaml
    role: authoritative trait record
actions:
- action_id: verify-bacterial-edges
  description: Review the earlier bacterial branch against the primary papers, separating
    regulation of RpoS production from transcription by RpoS.
  finding_ids:
  - bacterial-passages
  target_ids:
  - traitmech:000078
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/stress_response.yaml
    role: authoritative trait record
  acceptance_checks:
  - Match each retained assertion to a checked passage in the cited source and keep
    its organism and conditions explicit.
  - Check the original source for the record-level statement on oxidative stress.
  - Preserve the distinction between transcript abundance, enzyme activity, colony
    formation and acute viability in the yeast example.
links:
- research/stress_response-yeast-sources-2026-12-28.json
- research/stress_response-yeast-research-2026-12-28.md
- history/records/stress_response/2026-12-28T020924Z-codex-71b46d.yaml
- data/traits/environment/euryhaline.yaml
- research/euryhaline-breadth-sources-2026-12-28.json
- research/traits/physiology/stress_response-deep-research-falcon.md
- reviews/structured/20261228T014805Z-salinity-breadth-and-yeast-colonies/review.yaml
- research/euryhaline-breadth-research-2026-12-28.md
- research/osmotic_tolerance-causal-sources-2026-12-16.json
limitations:
- No full text for the two primary reports on molecular regulation was used. The available
  abstracts support pathway dependence and the authors’ interpretation of cooperative
  control.
- A reference sequence is distinct from a strain sequence. The BY4741 study measured
  colony formation and viability.
- No treatment-specific readings from Figure 7C. The caption and key disagree.
- The original bacterial graph and its citations await verification.
- This is author self-review of an individual record. No new source was fetched. The
  local product check skipped 122 entries. The optional priority failures reproduce
  on the parent commit.
tags:
- microbiology
- yeast
- stress-response
- glycerol
```
