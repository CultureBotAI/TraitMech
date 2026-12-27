# What does the first cystinyl reporter cleavage establish?

- Review: 20261227T223219Z-cystinyl-first-cleavage
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T22:21:48Z
- Finished UTC: 2026-12-27T22:32:19Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Wild-type SSAP releases 4-nitroaniline. One cleavage would leave a monoamide if the disulfide stays intact. The trial graph fails the protein coverage requirement and remains outside the record.

## Scope And Provenance

Examine the oxidation state and number of reporter arms, the measured product, the first cleavage and the eligibility of the TH-2 example.

Selection: The existing record left the products of the assay open. Distinguishing one cleavage from two permits testing a narrower reaction.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base aad3445f881f1dc47d330e8520d2fbe554708bb4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000147 | data/traits/physiology/cystine_arylamidase_activity.yaml | maintained | cystine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000147 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000147 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000147 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000147 | The UniProt audit reported no findings for 642 uses. |
| ground nodes | passed | True | traitmech:000147 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000147 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000147 | Of 1,076 discussion rows, only the rationale for this mechanism changed. |
| validate history | passed | True | traitmech:000147 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000147 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000147 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000147 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000147 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000147 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000147 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000147 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000147 | All 981 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000147 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | traitmech:000147 | The schema accepted the draft and rejected the four malformed variants. The separate protein audit returned one error for Q75V72. The draft remains outside the trait record. |
| source check | passed | True | traitmech:000147 | Both record excerpts and eleven proposal excerpts match the archived text. Counting atoms by two routes yields the same formulas. |
| rendered | passed | True | traitmech:000147 | The page shows the substrate discussion and all three organism examples. It contains no proposed graph. The priority queue and the graph coverage report are unchanged. |
| taxonomy | passed | True | traitmech:000147 | The local database has the recorded file identity and ontology version. All 981 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000147 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000147 | All 142 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000147 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000147 | The results are identical for both revisions. The same 20 pH and salinity recommendations account for the two failed expectations. |

## Scientific And Domain Assessments

### Which preparation supports this route?

identity: supported. Targets: traitmech:000147.

TH-2 supplies the enzyme. The assay uses purified recombinant wild-type protein. A diagnostic isolate is a separate example.

### What was detected?

evidence: supported. Targets: traitmech:000147.

The paper measures amine release. Table 3 separates the wild-type nitroanilide rate from the methyl ester result. The two variant labels help identify the reagent.

### What follows from a single cleavage?

graph: supported. Targets: traitmech:000147.

With an intact disulfide, one cut leaves the other arm attached. Two cuts on one molecule and one cut on each of two molecules can yield identical amounts of amine. The optical readout alone cannot locate the second cut.

### How specific can the reaction label be?

grounding: supported. Targets: traitmech:000147.

The proposed reaction term follows the bond being broken. The two reporter structures have inferred formulas and descriptive labels. The graph avoids a false registry match to the naphthylamides.

### Can the proposed route enter the record?

graph: concern. Targets: traitmech:000147.

The trial passes the structural checks. The protein audit rejects the unreviewed reference. The assay supplies no independent structural evidence for that protein.

### Does the result establish complete turnover?

completeness: supported. Targets: traitmech:000147.

Neither free cystine nor the predicted intermediate was independently measured in the optical assay. The evidence does not assign a catalyst in the kit isolates.

### What source versions were checked?

provenance: supported. Targets: traitmech:000147.

The substrate labels, preparation and measurements were checked in publisher-derived text and the sequence study through its abstract. The archived entry gives the strain and sequence citation.

## Findings

### protein-and-reporter-gap: The first-cleavage proposal lacks an eligible protein reference

major / open / confirmed; issue key: cystine-arylamidase-exact-protein-and-reporter-gap.

A complete trial graph for the nitroanilide reaction matches the source species. Q75V72 is unreviewed and has neither a proteome nor a qualifying experimental structure link. The monoamide is inferred. The draft remains in the source inventory.

## Recommended Actions And Acceptance Checks

### resolve-protein-and-reporter

Check for an eligible reference linked to the exact assayed protein before admitting this proposal. Preserve the distinction between detected amine and inferred monoamide.

- Verify an exact assayed protein with an active reviewed reference, a live-verifiable proteome, or the current linked experimental-structure route. Do not substitute an ortholog or predicted model.
- Inspect primary construct and substrate details, distinguish cystine from reduced cysteine, and retain WT versus mutant and assay-pH boundaries.
- Model only supported reporter cleavage and products. Do not infer full bis-amide cleavage, exact API equivalence, diagnostic isolate gene identity or native growth effects without evidence.
- Use the guarded writer, per-record and repository history, maintained product generation and full QC, followed by a new linked scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/cystine_arylamidase_activity.yaml; Evidence item 4 and the second discussion | supports | The record distinguishes a measured amine from a predicted monoamide. It keeps the three examples, including the source species for SSAP. |
| source | https://doi.org/10.1016/j.bbrc.2004.03.082; Arima et al. (2004), abstract | supports | The authors identified the secreted enzyme from TH-2 and described cloning the Ssap gene. |
| reagent | https://doi.org/10.1128/AEM.01460-06; Methods and Table 1, two rows with a maximum on cystine | supports | The Methods describe the oxidized cysteine derivative. Two variant rows specify pNA-CysCys-pNA. This clarifies the substrate in the shared column. Those two rates cannot be assigned to wild-type SSAP. |
| readout | https://doi.org/10.1128/AEM.01460-06; Table 1, footnote d and wild-type row | supports | The authors tracked 4-nitroaniline at 405 nm. The cystine relative activity is 10 on a scale with leucine at 100. The pH differed, limiting a comparison of specificity. |
| kinetics | https://doi.org/10.1128/AEM.01460-06; Table 2, wild-type cystinyl-pNA row and footnote a | supports | The turnover number is 3.71 per second. Dividing by the displayed 0.11 mM gives 33.73 per millimolar per second. A denominator that rounds to 0.11 can account for the reported value of 32.9. This check does not recover the fitted parameters. |
| rates | https://doi.org/10.1128/AEM.01460-06; Table 3, last two rows | supports | The wild-type preparation gave 6.2 ± 0.2 micromoles per minute per milligram with the nitroanilide. The corresponding methyl ester reading was 0.18 ± 0.04. These substrates differ in their leaving groups. |
| protein | https://www.uniprot.org/uniprotkb/Q75V72/entry; Entry 46, sequence 1, citation and database cross-references | supports | The strain comment identifies TH-2. The sequence record links AB125216 and BAD16780.1 to a member of the SGAP-like M28 family. It lacks a Proteomes or PDB link. The GO aminopeptidase annotation is electronic. |
| chemistry | https://www.ebi.ac.uk/chebi/CHEBI:17376; ChEBI release 254, entries 17376, 15377, 17064, 27878, 90427 and 90428 | supports | The neutral references for water, cystine and the free amine give the same inferred formulas as exchanging the aromatic groups in the naphthylamide formulas. The two nitroanilides remain without exact registry assignments. |
| terms | https://amigo.geneontology.org/amigo/term/GO:0016811; GO release of 26 July 2026, terms 0016811 and 0004177 | supports | The former describes cleavage of a non-peptide linear amide. The latter concerns a polypeptide substrate. The proposal uses the reporter bond to classify this reaction. |
| proposal | research/cystine_arylamidase_activity-first-cleavage-sources-2026-12-27.json; Proposed mechanism, six edges, first-cleavage balance and protein audit | supports | The draft has one connected component. Its taxon matches the cited example. The protein requirement remains unmet, so the draft has no coverage credit. |
| prior | reviews/structured/20261227T183405Z-ssap-source-taxon/review.yaml; Prior assessment of the sequence citation and source organism | context_only | The preceding review established the source example and left eligibility open. It did not establish activity on the diagnostic substrate. |

## Limits And Additional Notes

- The proposed graph is an isolated eligibility test. The curated record has no graph. Q75V72 lacks a verified proteome and a qualifying structural reference.
- The assay paper was available as a publisher text extraction. The 2004 sequence paper was checked through its abstract. The two variant row labels describe the substrate and supply no rates for wild-type SSAP.
- The neutral formulas assume a disulfide that remains intact. A chemical balance cannot establish the lifetime of the monoamide, a second cleavage, or stoichiometric yield.
- Only the GO snapshot matched the local library by digest. This check reused existing material.
- The local product check skipped 122 entries without adapters. The optional priority suite has two pre-existing failures. This was a self-review of the TH-2 reaction. The other organism examples were outside the source assessment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T223219Z-cystinyl-first-cleavage
kind: record
repository: CultureBotAI/TraitMech
title: What does the first cystinyl reporter cleavage establish?
started_at: '2026-12-27T22:21:48Z'
finished_at: '2026-12-27T22:32:19Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator repeated the chemical balance using a second set
    of reference structures, checked the archived passages and tested the proposed
    graph in isolation.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Wild-type SSAP releases 4-nitroaniline. One cleavage would leave a monoamide
  if the disulfide stays intact. The trial graph fails the protein coverage requirement
  and remains outside the record.
scope:
  description: Examine the oxidation state and number of reporter arms, the measured
    product, the first cleavage and the eligibility of the TH-2 example.
  selection: The existing record left the products of the assay open. Distinguishing
    one cleavage from two permits testing a narrower reaction.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000147
  exclusions:
  - target: Other organisms and the diagnostic kit
    reason: The first-cut proposal concerns the nitroanilide assayed with the TH-2
      enzyme.
source:
  git_revision: aad3445f881f1dc47d330e8520d2fbe554708bb4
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
    sha256: bb2264e48efe32de7ad3ca61e44543c41dba661caec1a794ddd12631913176af
    role: context
  - path: app/dashboard/priority.json
    sha256: a69882a50ed7eb61aadc139fcc5ff3f175c5c4860f7c027bb159f8527d744627
    role: context
  - path: app/discussions/data.js
    sha256: db55dc08a06d6b7b094c8947508e383d3257c91e761125cd81a4e617ba19b8d8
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
    sha256: 86b433aa74aa4c64b87212a165c7f31d92b60de3ecf634733c067c2843a67f9b
    role: context
  - path: data/traits/physiology/alanine_arylamidase_activity.yaml
    sha256: ec8cbc50c765f3e6c3cca346040c515b4d614f468b13aef6a128e52a2cf25308
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 1b73448bb34c8827115910207ba85aa8e66206d2747a62298d5938b2248f8201
    role: target
  - path: data/traits/physiology/glycine_arylamidase_activity.yaml
    sha256: 2cf6a8bd5dae86e6683e2811435dad94cdb4f35a5cec50a9652142930a9e480c
    role: context
  - path: data/traits/physiology/leucine_arylamidase_activity.yaml
    sha256: 4a82f3184d4f7d0ba7963216a0b5dbec7753a9c827686d56f2dac535600ff1f8
    role: context
  - path: data/traits/physiology/pyrrolidonyl_arylamidase_activity.yaml
    sha256: 38e8b96fe5202e27966e7dbc4ace8f710cd1ed06cf7dbab27f064a2f20733f34
    role: context
  - path: data/traits/physiology/valine_arylamidase_activity.yaml
    sha256: 285a67a225912d9e5856a459e1717fad69b104bce2f43e4a6e1c674c43305506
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
  - path: history/records/cystine_arylamidase_activity/2026-09-11T192027Z-codex-d3c55e.yaml
    sha256: 01001bd758dbef51c6afb1c6bfe81c3ca239a1e60c5018251b285c591daa6aba
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-13T095452Z-codex-08e924.yaml
    sha256: dd64b864f85bc94ba76df1415be1c758a28f5748ba1b5c2b029ff09a804f342d
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-26T114146Z-codex-f0c68d.yaml
    sha256: bc26aee15bcdcba8330b76f5b91b2c9d621582c4dcc1f0a936d9b7046b185438
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-26T175944Z-codex-cf76aa.yaml
    sha256: 2792ba80a1f9506058d74df3c8c83bd9ad0e2e3c3189e58a4015d275ddda886f
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-26T213922Z-codex-6bd626.yaml
    sha256: 1b9c3dd81b95b2b9cdbff38a719c4e9d22aad517db0a3aacc71325e0ba95c2bd
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-27T134044Z-codex-ae2917.yaml
    sha256: eb2d89f33aa156a0296c87177f84b844131fc42bb896fb26317f686304a32180
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-27T182744Z-codex-264799.yaml
    sha256: 71331d753cf93e4f494643f387c78b7fdd2453f94725e0dc129143b52d5d544e
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-27T222542Z-codex-bbdba3.yaml
    sha256: dc003e02e73ebca73f6e236061e83abf0365b5bfed77404ea4b9983972dd9515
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
    sha256: 1575478e04408c997148bf950e1721c6d322cd6f02506cdb9cd50ddab1294672
    role: context
  - path: pages/category/ecology.html
    sha256: 60771aa52adb140882dd2ca0b1ae5f0b2eb5f88a750cac6b081c7e8187234762
    role: context
  - path: pages/category/environment.html
    sha256: f0c7fbcf8fcd755e246c1cbfcb13f571cdc1004008fc4d1915fe74bc36a852d2
    role: context
  - path: pages/category/genomics.html
    sha256: 8a9cd9153a8b97e8b8c1d92facd83a2b726c3621d56e8473e64b3768b6baaea0
    role: context
  - path: pages/category/metabolism.html
    sha256: d0da6147091af9736a5aa37792d1040d468a8e85d8b85b477dbf2db28e71c011
    role: context
  - path: pages/category/morphology.html
    sha256: 29814e2011be44d224b0695d78730990dcd76451df773eb9ce60ad5756fabadd
    role: context
  - path: pages/category/observation.html
    sha256: 5da592a0b75807c173347d1bef08caf41f61d3b1055b132be5b62139d6dddbf2
    role: context
  - path: pages/category/other.html
    sha256: d24d5dfb7097ccec8119eb1960c778fabc7060f702b1f1765b2b529f80a6ea09
    role: context
  - path: pages/category/physiology.html
    sha256: 9b93a515be33fa41948fa4bbf37af15afd989797fe8fefa738df412da5be8197
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 5069f40a29d32f910871120cd9a8356e0809b56d25c9705f331d019ae8750112
    role: context
  - path: pages/category/upper.html
    sha256: 2c0446990f2c9f6073a913d36ca130f550ac63ccb7a65526a623f6a37dc30796
    role: context
  - path: pages/data/traits.json
    sha256: e955b79790f82385739b3df574e03adbce661bf4380ed7cbccc334b5c983f2fe
    role: context
  - path: pages/graph.html
    sha256: 0c5e99deb39dceb64d6ef5376eeab6e02975d230deb6c6774455a9a58cbba3a5
    role: context
  - path: pages/index.html
    sha256: 2a8b1aaaf3c52de0f83e9243848be92bca18c0444a30c0ff2bfdcf8e735036f6
    role: context
  - path: pages/map.html
    sha256: 83947e442f25f14ee442bcb53684c646dc827d6704bfa620cc010a2423b8e406
    role: context
  - path: pages/sequence-map.html
    sha256: 46660e490ad6674588411e4b76d58f68e826cc47dcca9868aa918b46e600e0fd
    role: context
  - path: pages/traits/physiology/cystine_arylamidase_activity.html
    sha256: 2a09b46236f3939ea78ac515d279dbe3c885656a562c8f977b7c3bbc880679f2
    role: context
  - path: pages/umap.html
    sha256: e8996f5b6932f4154765bedf2f5fc7ff8e0edd16b29fe2cb7b6ead194417c9ad
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 1bf68482bf84d8cef79dbdfc86285c8a127e4b4026067fc2c498fe35e2ce8717
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 6cf5583c730aab4b57e3080d7e6805d03123aa0183d4e624c95b4676eddde283
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ad01b9c16dff62117ca64df24f556e1b0eda1fd6dab12b1256a9df0c8c5b1910
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3dc8515398a30dec17c4d119df424aa8b8c2be9f5d256faa66757ca91eeedda1
    role: context
  - path: research/cystine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 23dab9efe1824181db129651b2d8b39f931326a0eda71e29d78e3120da0909b8
    role: context
  - path: research/cystine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 6773df48b394b28245f93721674ac12f854353ce2d54485aea33b1b3116f707f
    role: context
  - path: research/cystine_arylamidase_activity-first-cleavage-research-2026-12-27.md
    sha256: 294fb47b35a9339f05fc16bd087721bdb06606c8c292ed84cba721fc820a5506
    role: context
  - path: research/cystine_arylamidase_activity-first-cleavage-sources-2026-12-27.json
    sha256: 8a3a9fed4de15173c2180086d3aa40d3cc6a8c1b6124b1d614ef08954d5a8be2
    role: context
  - path: research/cystine_arylamidase_activity-mechanism-followup-2026-12-19.json
    sha256: 157dc3b1464d16acde478ef211cc8fd4e4dd88e18232106e0433d9e150a7cfee
    role: context
  - path: research/cystine_arylamidase_activity-mechanism-followup-2026-12-19.md
    sha256: c6ed05527c0ee355fbcfd6bcd0cc5d575c8c934f55a7806a093c494db735685f
    role: context
  - path: research/cystine_arylamidase_activity-reagent-research-2026-12-26.md
    sha256: 82103102b767d9d380a594d170f54a0ab439c105ba96fe49789e1c8a9efa4663
    role: context
  - path: research/cystine_arylamidase_activity-reagent-sources-2026-12-26.json
    sha256: 826a21391956b82c5b720e657c914dcfd8cbe718db138899e166613c6c3eb20d
    role: context
  - path: research/cystine_arylamidase_activity-reporter-research-2026-12-26.md
    sha256: 3741845c6cbc8157662c08908eee487edfc88970435e29e5ff6760155ea6f111
    role: context
  - path: research/cystine_arylamidase_activity-reporter-sources-2026-12-26.json
    sha256: 3e2d3c65cfae3f9464de13e07dd037fee1d716cc928d39021cee795f2418fce6
    role: context
  - path: research/cystine_arylamidase_activity-source-research-2026-12-27.md
    sha256: 859826ffc757628afb9b74ee5e18e25b1b6f1ca9e5ac083cc9696d49eb4f6579
    role: context
  - path: research/cystine_arylamidase_activity-source-sources-2026-12-27.json
    sha256: 2e4626bccdc3b9c00e8f4bd8069fa0cf44963b85f0f8bacb3947ceb384b0d506
    role: context
  - path: research/cystine_arylamidase_activity-ssap-research-2026-12-27.md
    sha256: 71f454cfe5a1efc745ff5f69039f91e1d55abe7abb1830d92bbb4bea7f85e4f8
    role: context
  - path: research/cystine_arylamidase_activity-ssap-sources-2026-12-27.json
    sha256: f6311be955d9675a3185bc0192f786d03d2c7658934fd2e63e873cbb6f3112c4
    role: context
  - path: research/cystine_arylamidase_activity-yscxvi-research-2026-12-26.md
    sha256: c945b5ac33a2c4c35ce105f33d14671b5c6ae3136c9f19d5385d280a389bc590
    role: context
  - path: research/cystine_arylamidase_activity-yscxvi-sources-2026-12-26.json
    sha256: d33048eafdf46e5980f29f81a399a5c5077b36b6cc62e0f03e7a58ab5f73a754
    role: context
  - path: reviews/structured/20261213T101711Z-cystine-arylamidase-protein-and-reporter-gap/review.yaml
    sha256: e93f41f6bbdc7e0effabded259804dd01ed350f10432c63bd8bc0aa681c3d4fb
    role: context
  - path: reviews/structured/20261226T180509Z-cystine-reagent-evidence/review.yaml
    sha256: ec9dede91909ce1af9a2c4b4b3740ce47a1630c395d9facc930230f3caacd7e8
    role: context
  - path: reviews/structured/20261226T214445Z-yscxvi-activity-and-identity/review.md
    sha256: 8e33b19594c1c02ad9f56d89c0a09ecf3c7503a3bcb88345a0e06e90122b1c56
    role: context
  - path: reviews/structured/20261226T214445Z-yscxvi-activity-and-identity/review.yaml
    sha256: 8a5780249d13cd08e78a028560da22fc714508dd0bac26b0f761308b72a38a5e
    role: context
  - path: reviews/structured/20261227T134725Z-ssap-cystinyl-reporter/review.md
    sha256: bdebb6583b6aa01c6815e862c627f87344103079680167fd1a92c36bdce7e479
    role: context
  - path: reviews/structured/20261227T134725Z-ssap-cystinyl-reporter/review.yaml
    sha256: 612d86009618ca051bc8dac4e99e98f97b28a5425ccf49ed6f5d960632d62157
    role: context
  - path: reviews/structured/20261227T183405Z-ssap-source-taxon/review.md
    sha256: e3cc73617eeb7b5cbc5eab91fb4b00ff980671d65d3ffee26f918849f6e6bd3c
    role: context
  - path: reviews/structured/20261227T183405Z-ssap-source-taxon/review.yaml
    sha256: 43a537edef3c8dbe22b67a397ff558c8cd3d20a7140e0f96e7adce87f10edd6e
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_cystine_arylamidase_activity_trait.py
    sha256: e14b298a0e556211b04811b1e3b5483c91f10b69ea87e72edbf8882ae9795a39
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
  target_id: traitmech:000147
  path: data/traits/physiology/cystine_arylamidase_activity.yaml
  label: cystine arylamidase activity
  ownership_note: Test the first cleavage of a bis-nitroanilide by the TH-2 aminopeptidase.
    Check the reporter stoichiometry and the eligibility of a complete proposed graph.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 642 uses.
  target_ids:
  - traitmech:000147
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: Of 1,076 discussion rows, only the rationale for this mechanism changed.
  target_ids:
  - traitmech:000147
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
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
  - traitmech:000147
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
  - traitmech:000147
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000147
  command: just validate data/traits/physiology/cystine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000147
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
  - traitmech:000147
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
  - traitmech:000147
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000147
  command: just validate-strict data/traits/physiology/cystine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 981 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000147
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
  - traitmech:000147
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The schema accepted the draft and rejected the four malformed variants.
    The separate protein audit returned one error for Q75V72. The draft remains outside
    the trait record.
  target_ids:
  - traitmech:000147
  command: Inspect the proposed graph in isolation and check four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Both record excerpts and eleven proposal excerpts match the archived text.
    Counting atoms by two routes yields the same formulas.
  target_ids:
  - traitmech:000147
  command: Recheck the assay text, sequence citation and the two independent formula
    calculations
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The page shows the substrate discussion and all three organism examples.
    It contains no proposed graph. The priority queue and the graph coverage report
    are unchanged.
  target_ids:
  - traitmech:000147
  command: Compare the page and discussion export with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: The local database has the recorded file identity and ontology version.
    All 981 examples resolve. All 88 label differences on other records are identical
    before and after the change.
  target_ids:
  - traitmech:000147
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000147
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 142 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000147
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
  - traitmech:000147
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: The results are identical for both revisions. The same 20 pH and salinity
    recommendations account for the two failed expectations.
  target_ids:
  - traitmech:000147
  command: Derive both priority tables and repeat both failed assertions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/cystine_arylamidase_activity.yaml
  locator: Evidence item 4 and the second discussion
  accessed_at: '2026-12-27T22:32:19Z'
  support: supports
  summary: The record distinguishes a measured amine from a predicted monoamide. It
    keeps the three examples, including the source species for SSAP.
  snapshot_sha256: 1b73448bb34c8827115910207ba85aa8e66206d2747a62298d5938b2248f8201
- evidence_id: source
  kind: primary_source
  reference: https://doi.org/10.1016/j.bbrc.2004.03.082
  locator: Arima et al. (2004), abstract
  accessed_at: '2026-12-27T22:32:19Z'
  support: supports
  summary: The authors identified the secreted enzyme from TH-2 and described cloning
    the Ssap gene.
  snapshot_sha256: 949718ec4974d2807b9bb8e6b9d7a523a642e200984c71348878f233b32895f1
- evidence_id: reagent
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.01460-06
  locator: Methods and Table 1, two rows with a maximum on cystine
  accessed_at: '2026-12-27T22:32:19Z'
  support: supports
  summary: The Methods describe the oxidized cysteine derivative. Two variant rows
    specify pNA-CysCys-pNA. This clarifies the substrate in the shared column. Those
    two rates cannot be assigned to wild-type SSAP.
  snapshot_sha256: a606e3282d359e34f30745c00c9a92e62f8f581b30536250a1fff88109de6921
- evidence_id: readout
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.01460-06
  locator: Table 1, footnote d and wild-type row
  accessed_at: '2026-12-27T22:32:19Z'
  support: supports
  summary: The authors tracked 4-nitroaniline at 405 nm. The cystine relative activity
    is 10 on a scale with leucine at 100. The pH differed, limiting a comparison of
    specificity.
  snapshot_sha256: a606e3282d359e34f30745c00c9a92e62f8f581b30536250a1fff88109de6921
- evidence_id: kinetics
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.01460-06
  locator: Table 2, wild-type cystinyl-pNA row and footnote a
  accessed_at: '2026-12-27T22:32:19Z'
  support: supports
  summary: The turnover number is 3.71 per second. Dividing by the displayed 0.11
    mM gives 33.73 per millimolar per second. A denominator that rounds to 0.11 can
    account for the reported value of 32.9. This check does not recover the fitted
    parameters.
  snapshot_sha256: a606e3282d359e34f30745c00c9a92e62f8f581b30536250a1fff88109de6921
- evidence_id: rates
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.01460-06
  locator: Table 3, last two rows
  accessed_at: '2026-12-27T22:32:19Z'
  support: supports
  summary: The wild-type preparation gave 6.2 ± 0.2 micromoles per minute per milligram
    with the nitroanilide. The corresponding methyl ester reading was 0.18 ± 0.04.
    These substrates differ in their leaving groups.
  snapshot_sha256: a606e3282d359e34f30745c00c9a92e62f8f581b30536250a1fff88109de6921
- evidence_id: protein
  kind: database
  reference: https://www.uniprot.org/uniprotkb/Q75V72/entry
  locator: Entry 46, sequence 1, citation and database cross-references
  accessed_at: '2026-12-27T22:32:19Z'
  support: supports
  summary: The strain comment identifies TH-2. The sequence record links AB125216
    and BAD16780.1 to a member of the SGAP-like M28 family. It lacks a Proteomes or
    PDB link. The GO aminopeptidase annotation is electronic.
  snapshot_sha256: d10182920200ab09800f7ccc80f7dff6056e8eef198ff508d5e729d7fa46bc6b
- evidence_id: chemistry
  kind: database
  reference: https://www.ebi.ac.uk/chebi/CHEBI:17376
  locator: ChEBI release 254, entries 17376, 15377, 17064, 27878, 90427 and 90428
  accessed_at: '2026-12-27T22:32:19Z'
  support: supports
  summary: The neutral references for water, cystine and the free amine give the same
    inferred formulas as exchanging the aromatic groups in the naphthylamide formulas.
    The two nitroanilides remain without exact registry assignments.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: terms
  kind: database
  reference: https://amigo.geneontology.org/amigo/term/GO:0016811
  locator: GO release of 26 July 2026, terms 0016811 and 0004177
  accessed_at: '2026-12-27T22:32:19Z'
  support: supports
  summary: The former describes cleavage of a non-peptide linear amide. The latter
    concerns a polypeptide substrate. The proposal uses the reporter bond to classify
    this reaction.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: proposal
  kind: record_content
  reference: research/cystine_arylamidase_activity-first-cleavage-sources-2026-12-27.json
  locator: Proposed mechanism, six edges, first-cleavage balance and protein audit
  accessed_at: '2026-12-27T22:32:19Z'
  support: supports
  summary: The draft has one connected component. Its taxon matches the cited example.
    The protein requirement remains unmet, so the draft has no coverage credit.
  snapshot_sha256: 8a3a9fed4de15173c2180086d3aa40d3cc6a8c1b6124b1d614ef08954d5a8be2
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261227T183405Z-ssap-source-taxon/review.yaml
  locator: Prior assessment of the sequence citation and source organism
  accessed_at: '2026-12-27T22:32:19Z'
  support: context_only
  summary: The preceding review established the source example and left eligibility
    open. It did not establish activity on the diagnostic substrate.
  snapshot_sha256: 43a537edef3c8dbe22b67a397ff558c8cd3d20a7140e0f96e7adce87f10edd6e
assessments:
- assessment_id: scope
  area: identity
  topic: Which preparation supports this route?
  outcome: supported
  summary: TH-2 supplies the enzyme. The assay uses purified recombinant wild-type
    protein. A diagnostic isolate is a separate example.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - source
  - record
  - prior
- assessment_id: readout
  area: evidence
  topic: What was detected?
  outcome: supported
  summary: The paper measures amine release. Table 3 separates the wild-type nitroanilide
    rate from the methyl ester result. The two variant labels help identify the reagent.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - reagent
  - readout
  - kinetics
  - rates
- assessment_id: balance
  area: graph
  topic: What follows from a single cleavage?
  outcome: supported
  summary: With an intact disulfide, one cut leaves the other arm attached. Two cuts
    on one molecule and one cut on each of two molecules can yield identical amounts
    of amine. The optical readout alone cannot locate the second cut.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - reagent
  - chemistry
  - readout
  - proposal
- assessment_id: grounding
  area: grounding
  topic: How specific can the reaction label be?
  outcome: supported
  summary: The proposed reaction term follows the bond being broken. The two reporter
    structures have inferred formulas and descriptive labels. The graph avoids a false
    registry match to the naphthylamides.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - terms
  - chemistry
  - proposal
- assessment_id: gate
  area: graph
  topic: Can the proposed route enter the record?
  outcome: concern
  summary: The trial passes the structural checks. The protein audit rejects the unreviewed
    reference. The assay supplies no independent structural evidence for that protein.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - protein
  - source
  - proposal
- assessment_id: scope-limit
  area: completeness
  topic: Does the result establish complete turnover?
  outcome: supported
  summary: Neither free cystine nor the predicted intermediate was independently measured
    in the optical assay. The evidence does not assign a catalyst in the kit isolates.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - record
  - chemistry
  - readout
  - rates
- assessment_id: archive
  area: provenance
  topic: What source versions were checked?
  outcome: supported
  summary: The substrate labels, preparation and measurements were checked in publisher-derived
    text and the sequence study through its abstract. The archived entry gives the
    strain and sequence citation.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - source
  - reagent
  - protein
  - prior
findings:
- finding_id: protein-and-reporter-gap
  issue_key: cystine-arylamidase-exact-protein-and-reporter-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The first-cleavage proposal lacks an eligible protein reference
  description: A complete trial graph for the nitroanilide reaction matches the source
    species. Q75V72 is unreviewed and has neither a proteome nor a qualifying experimental
    structure link. The monoamide is inferred. The draft remains in the source inventory.
  target_ids:
  - traitmech:000147
  field_paths:
  - causal_graphs
  - discussions#cystine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - source
  - reagent
  - readout
  - protein
  - chemistry
  - proposal
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: resolve-protein-and-reporter
  description: Check for an eligible reference linked to the exact assayed protein
    before admitting this proposal. Preserve the distinction between detected amine
    and inferred monoamide.
  finding_ids:
  - protein-and-reporter-gap
  target_ids:
  - traitmech:000147
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify an exact assayed protein with an active reviewed reference, a live-verifiable
    proteome, or the current linked experimental-structure route. Do not substitute
    an ortholog or predicted model.
  - Inspect primary construct and substrate details, distinguish cystine from reduced
    cysteine, and retain WT versus mutant and assay-pH boundaries.
  - Model only supported reporter cleavage and products. Do not infer full bis-amide
    cleavage, exact API equivalence, diagnostic isolate gene identity or native growth
    effects without evidence.
  - Use the guarded writer, per-record and repository history, maintained product
    generation and full QC, followed by a new linked scientific review.
links:
- research/cystine_arylamidase_activity-first-cleavage-sources-2026-12-27.json
- research/cystine_arylamidase_activity-first-cleavage-research-2026-12-27.md
- history/records/cystine_arylamidase_activity/2026-12-27T222542Z-codex-bbdba3.yaml
- research/cystine_arylamidase_activity-ssap-sources-2026-12-27.json
- research/cystine_arylamidase_activity-causal-sources-2026-12-13.json
- reviews/structured/20261227T183405Z-ssap-source-taxon/review.yaml
- research/cystine_arylamidase_activity-source-research-2026-12-27.md
- research/cystine_arylamidase_activity-ssap-research-2026-12-27.md
limitations:
- The proposed graph is an isolated eligibility test. The curated record has no graph.
  Q75V72 lacks a verified proteome and a qualifying structural reference.
- The assay paper was available as a publisher text extraction. The 2004 sequence
  paper was checked through its abstract. The two variant row labels describe the
  substrate and supply no rates for wild-type SSAP.
- The neutral formulas assume a disulfide that remains intact. A chemical balance
  cannot establish the lifetime of the monoamide, a second cleavage, or stoichiometric
  yield.
- Only the GO snapshot matched the local library by digest. This check reused existing
  material.
- The local product check skipped 122 entries without adapters. The optional priority
  suite has two pre-existing failures. This was a self-review of the TH-2 reaction.
  The other organism examples were outside the source assessment.
tags:
- microbiology
- arylamidase
- substrate-specificity
```
