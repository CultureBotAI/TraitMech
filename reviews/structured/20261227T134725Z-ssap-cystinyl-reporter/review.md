# Which cystine arylamidase reaction can be assigned to SSAP?

- Review: 20261227T134725Z-ssap-cystinyl-reporter
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T13:34:25Z
- Finished UTC: 2026-12-27T13:47:25Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The TH-2 sequence citation and the wild-type cystinyl-pNA measurement agree on enzyme identity. The archived protein entry fails the example requirement. MicrO distinguishes the specific assay and molecular function from the broader phenotype.

## Scope And Provenance

Trace Streptomyces septatus TH-2 SSAP from the sequence citation to the wild-type reporter measurement and check the scope of the MicrO terms.

Selection: The previous reviews left the relationship between the reporter, the enzyme sequence and the diagnostic assay open.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 79ea923d621ae1a2ffc92a61c88ff04f7702ec7a.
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
| audit uniprot | passed | True | traitmech:000147 | The UniProt audit reported no findings for 634 uses. |
| ground nodes | passed | True | traitmech:000147 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000147 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000147 | The ontology question has two pieces of evidence and the protein question has seven. All 1,072 other discussions are unchanged. |
| validate history | passed | True | traitmech:000147 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000147 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000147 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000147 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000147 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000147 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000147 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000147 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000147 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000147 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000147 | The validator rejected a missing reference and an invalid support code on the new discussion evidence. The candidate passed the writer and the checks for snippets, anchors and graph integrity. |
| source check | passed | True | traitmech:000147 | Four additional excerpts and two existing ones match the archived source fields. The protein coverage audit correctly rejected the isolated unreviewed example. The assay and molecular function differ in scope from the phenotype. |
| rendered | passed | True | traitmech:000147 | Both questions, their rationales and nine discussion excerpts appear on the page. The exported data match the revised record. The priority table is unchanged. |
| taxonomy | passed | True | traitmech:000147 | All 970 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000147 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000147 | All 123 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000147 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000147 | Both versions give the same 20 recommendations for pH and salinity traits. All scores and recommendations are unchanged. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Which sequence does the evidence identify?

identity: supported. Targets: traitmech:000147.

The gene, strain and article agree across the abstract and the entry. The sequence citation identifies the enzyme. The separate 2006 experiment supplies the evidence of turnover.

### Which reaction did the wild-type enzyme catalyze?

evidence: supported. Targets: traitmech:000147.

SSAP released p-nitroaniline from cystinyl-pNA. The normalization in Table 3 places arylamide activity in the denominator. Higher rates in variant columns do not characterize wild type.

### Does either MicrO class describe the phenotype?

grounding: supported. Targets: traitmech:000147.

The function and assay both specify a particular diamide. A cell that makes an enzyme active on a different cystine arylamide can still express the phenotype. An exact cross-reference would narrow the record.

### Can the diagnostic reagent or released product be read directly from the ontology?

consistency: supported. Targets: traitmech:000147.

The related synonym does not settle monoamide versus diamide. A carboxamide class cannot serve as evidence for release of free 2-naphthylamine. The related reduced derivative requires its own substrate evidence.

### Can the TH-2 result support a graph now?

graph: concern. Targets: traitmech:000147.

The unreviewed example fails the protein requirement. Its models and the related S. griseus protein cannot supply the missing experimental structure. An eventual mechanism for cystinyl-pNA could stand on its own without an assignment to the diagnostic isolate.

### What are the limits of the search?

provenance: supported. Targets: traitmech:000147.

The identifier check rests on the archived entry and the article abstract. The 2006 table review used publisher-derived text. Neither the screen nor the candidate audit establishes that another source cannot resolve this question.

## Findings

### protein-and-reporter-gap: The TH-2 protein lacks the required supporting reference

major / open / confirmed; issue key: cystine-arylamidase-exact-protein-and-reporter-gap.

The cited sequence belongs to TH-2 and the wild-type enzyme releases p-nitroaniline. The archived entry lacks the proteome or experimental structure needed for an unreviewed example. The separate diagnostic assay also leaves the reagent structure open.

## Recommended Actions And Acceptance Checks

### resolve-protein-and-reporter

Verify a qualifying reference for the exact assayed enzyme and limit the graph to the demonstrated reporter reaction. Evaluate diagnostic equivalence separately.

- Verify an exact assayed protein with an active reviewed reference, a live-verifiable proteome, or the current linked experimental-structure route. Do not substitute an ortholog or predicted model.
- Inspect primary construct and substrate details, distinguish cystine from reduced cysteine, and retain WT versus mutant and assay-pH boundaries.
- Model only supported reporter cleavage and products. Do not infer full bis-amide cleavage, exact API equivalence, diagnostic isolate gene identity or native growth effects without evidence.
- Use the guarded writer, per-record and repository history, maintained product generation and full QC, followed by a new linked scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/cystine_arylamidase_activity.yaml; Evidence for SSAP and both open discussions | supports | The record distinguishes production of active enzyme by a cell from a specific assay and the molecular function it tests. Both canonical examples remain unchanged. |
| th-two | DOI:10.1016/j.bbrc.2004.03.082; PMID 15063790, abstract | partial | The authors identify SSAP and the Ssap gene in Streptomyces septatus TH-2. They report 71% identity to an aminopeptidase of S. griseus. The cached publisher XML contains only metadata, so this check used the Europe PMC abstract. |
| sequence | UniProtKB:Q75V72; Entry 46, sequence 1, citation, taxon and cross-references | supports | The single entry links TH-2, NCBITaxon:156648, AB125216 and BAD16780.1 to the 2004 sequence citation. It is unreviewed. The cross-references include AlphaFoldDB and SMR and lack Proteomes and PDB. |
| reaction | DOI:10.1128/AEM.01460-06; Publisher-derived introduction and methods, lines 86 to 96 | supports | The paper identifies SSAP as a TH-2 aminopeptidase, describes a predicted structure and specifies the oxidized cystinyl reporter. The readout measures release of p-nitroaniline. |
| wild-type | DOI:10.1128/AEM.01460-06; Publisher-derived results and Tables 1 to 3, lines 120, 139–142, 189 and 197–205 | supports | Table 1 puts the cystine and leucine reporters at 10 and 100 on the wild-type scale. They were assayed at different pH values. Table 3 gives 0.18 for the methyl ester and 6.2 for cystinyl-pNA. The heading and the arithmetic support ester divided by arylamide despite the reversed order in the text. |
| function | https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl; Definitions and restrictions for MICRO:0000674, 0001000, 0001253 and 0001254 | supports | The activity and assay specify a diamide. The name used in the diagnostic tables occurs as a related assay synonym. The assay restricts its product to CHEBI:88330 and its activity to MICRO:0001254. |
| chemistry | ChEBI release 254; OBO terms 90426, 90427, 90428, 17064, 27878 and 88330 | supports | ChEBI distinguishes the reduced substrate, cystine monoamide and cystine diamide. The MicrO product filler denotes a carboxamide class. Free 2-naphthylamine and 4-nitroaniline are distinct amines. |
| kit | research/cystine_arylamidase_activity-reagent-sources-2026-12-26.json; Earlier reagent review, 2009 instructions | partial | The earlier review records the commercial reagent name. The reading table does not give a structure or registry identifier. This check relies on that earlier reading of the insert. |
| inventory | research/cystine_arylamidase_activity-ssap-sources-2026-12-27.json; Source checksums, six evidence occurrences and comparison | supports | The source inventory distinguishes the two papers, the protein entry, the ontology assertions and the exact terms used by the assay. It records the result of checking the candidate protein example in isolation. |
| search | Local catalog and archived documents; Q75V72, AB125216, BAD16780.1, reporter names, TH-2 and associated literature | context_only | Only the archived UniProt query matched any of the three sequence identifiers in the screened units. No qualifying experimental structure or proteome link was found in that entry. |

## Limits And Additional Notes

- The expression of a cell phenotype and the substrate specificity of a purified protein need separate evidence.
- A related MicrO synonym does not establish the chemical composition of an API ZYM reagent. The product class in the assay restriction cannot establish release of free 2-naphthylamine.
- The protein check used an isolated example in memory. The stored Q75V72 record fails the unreviewed example requirement. The result describes that snapshot.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T134725Z-ssap-cystinyl-reporter
kind: record
repository: CultureBotAI/TraitMech
title: Which cystine arylamidase reaction can be assigned to SSAP?
started_at: '2026-12-27T13:34:25Z'
finished_at: '2026-12-27T13:47:25Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the archived sequence citation, reported
    wild-type activities and formal assay restrictions with the edited record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The TH-2 sequence citation and the wild-type cystinyl-pNA measurement agree
  on enzyme identity. The archived protein entry fails the example requirement. MicrO
  distinguishes the specific assay and molecular function from the broader phenotype.
scope:
  description: Trace Streptomyces septatus TH-2 SSAP from the sequence citation to
    the wild-type reporter measurement and check the scope of the MicrO terms.
  selection: The previous reviews left the relationship between the reporter, the
    enzyme sequence and the diagnostic assay open.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000147
  exclusions:
  - target: Fresh registry retrieval and independent reagent analysis
    reason: The review used archived sources and existing reagent evidence.
  - target: Assignment of the yeast enzyme or of a diagnostic isolate gene
    reason: The sequence and wild-type comparisons concern SSAP from strain TH-2.
source:
  git_revision: 79ea923d621ae1a2ffc92a61c88ff04f7702ec7a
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
    sha256: 84923933651526cd5986bbc74108c2d41bedf71db7059d11b48257fafdb38431
    role: context
  - path: app/discussions/data.js
    sha256: 8aecbe869d942a62ac99a23b891feaa27e9800b92b430ca0cc8a842807665d88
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
    sha256: 007fc0df3b3cef8b26e954d7ac9ae73b22ba7aa1cdfa18b75cf8a7d0ac2badc0
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 0d66c4b8f8176a788eb54ec1b9e5b217b0c16fda72c959dfa80078a7ea1ca023
    role: target
  - path: data/traits/physiology/leucine_arylamidase_activity.yaml
    sha256: 4a82f3184d4f7d0ba7963216a0b5dbec7753a9c827686d56f2dac535600ff1f8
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
    sha256: 262ad0eb9e8d01f0671c1cdacdb42ed2f469adfbdee611cd2f6d9c8239b7ba9b
    role: context
  - path: pages/category/ecology.html
    sha256: ecbffbfd3e12bdf7e0b95c8f664d443c7cbfa026cedce215ff731dd7ad3e03e2
    role: context
  - path: pages/category/environment.html
    sha256: fcf00e11b2428d1610ace6420c052c17f3e479b9848a43f5a3b948e3ebf7d741
    role: context
  - path: pages/category/genomics.html
    sha256: 535325a475407350bc829dac8706e2a5ffa9e4df0584e8fd8ea1fb8e389286d8
    role: context
  - path: pages/category/metabolism.html
    sha256: e7b8a5522533cb40fa04e15881d0b74ba83c56cf84e57d75e198b5419ef1b442
    role: context
  - path: pages/category/morphology.html
    sha256: 17f819aaff1ae94ddce5205cd3c9531138ce5e372e56b136b9282627f5dfe532
    role: context
  - path: pages/category/observation.html
    sha256: b602f28dc8e4182615fe7fc639a874a66461b8c5a146131725e15f70b3e56bcf
    role: context
  - path: pages/category/other.html
    sha256: 7c0d9cb34751603ac49bc45167db1c91161d883363f200dd92a4a46082ce9051
    role: context
  - path: pages/category/physiology.html
    sha256: 8ae5a542ca3ba1c3799b04d3c6dc95ae67a5338c405a36132824f2480688b7e9
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 3972adc5b17a7d53720d573d89867c2029cf76e83ebe67f90955888d59367816
    role: context
  - path: pages/category/upper.html
    sha256: 25156e9834f147287b41f4405a0036eff44a21f1f326e36fa7704c1845272fce
    role: context
  - path: pages/data/traits.json
    sha256: a64fad7dc9640da1a11402e8d498280fde0daa8f7e52fedf7ec7c0e154990401
    role: context
  - path: pages/graph.html
    sha256: c1080a55aa9fe74f79844b4a9e989b83ddf2a1291e482fb6aa251d5dd9b9de3f
    role: context
  - path: pages/index.html
    sha256: 73d5d135e0633d7710489ed210309c2ad9ccb2e0943d0551f79069ffd4d9683d
    role: context
  - path: pages/map.html
    sha256: 79f6c888e28ecf80a0cb966e15ab04eed5a61bb2ca1cd3611a0f363b090473cd
    role: context
  - path: pages/sequence-map.html
    sha256: 97cbe97456b58e908b5051deabf718399270740de407efcbad4e724563569c14
    role: context
  - path: pages/traits/physiology/cystine_arylamidase_activity.html
    sha256: cd1281cf0feba182a3c61d09f78815572fd775853b7c92ccb4c77efc3174d2ca
    role: context
  - path: pages/umap.html
    sha256: e867f78e997b79dc5b497d13ae79d7b0f1d62b1b633092fd233995cdd03d28cb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d1e6d3da06de78232060154b1122c9b9afea2154e49944b7c3e137261f0a80a5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3e860df69c14493379f3da74099bb2af3a34cbeb2b3abef4e3655f68f2067f49
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c26ec1a07b71356945fcb85a7f8a1dbbbad8929cb93e2a722528ffc48e2671fc
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cdbdac89d25ed7ed92c5c5c4122a60437895d34ef63b0ee56752e8f08d140e0a
    role: context
  - path: research/cystine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 23dab9efe1824181db129651b2d8b39f931326a0eda71e29d78e3120da0909b8
    role: context
  - path: research/cystine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 6773df48b394b28245f93721674ac12f854353ce2d54485aea33b1b3116f707f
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
  - path: reviews/structured/20261226T214445Z-yscxvi-activity-and-identity/review.md
    sha256: 8e33b19594c1c02ad9f56d89c0a09ecf3c7503a3bcb88345a0e06e90122b1c56
    role: context
  - path: reviews/structured/20261226T214445Z-yscxvi-activity-and-identity/review.yaml
    sha256: 8a5780249d13cd08e78a028560da22fc714508dd0bac26b0f761308b72a38a5e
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
  ownership_note: Evaluate the wild-type Streptomyces enzyme and the substrate panel
    for the missing cystine arylamidase graph. Check the original accession, primary
    evidence, taxon and qualifying protein links independently.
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
  summary: The UniProt audit reported no findings for 634 uses.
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
  summary: The ontology question has two pieces of evidence and the protein question
    has seven. All 1,072 other discussions are unchanged.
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
  summary: All 970 examples passed structural checks. Taxon resolution was checked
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
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events, and offline snippet verification.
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
  summary: The validator rejected a missing reference and an invalid support code
    on the new discussion evidence. The candidate passed the writer and the checks
    for snippets, anchors and graph integrity.
  target_ids:
  - traitmech:000147
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Four additional excerpts and two existing ones match the archived source
    fields. The protein coverage audit correctly rejected the isolated unreviewed
    example. The assay and molecular function differ in scope from the phenotype.
  target_ids:
  - traitmech:000147
  command: Check the TH-2 sequence, wild-type table entries and assay terms
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Both questions, their rationales and nine discussion excerpts appear on
    the page. The exported data match the revised record. The priority table is unchanged.
  target_ids:
  - traitmech:000147
  command: Compare the HTML and the exported record with the guarded write
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 970 examples resolve. All 88 label differences on other records are
    identical before and after the change.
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
  summary: All 123 recorded inputs match the local source commit.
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
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All scores and recommendations are unchanged. The two assertions failed on the
    same lines for both revisions.
  target_ids:
  - traitmech:000147
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/cystine_arylamidase_activity.yaml
  locator: Evidence for SSAP and both open discussions
  accessed_at: '2026-12-27T13:47:25Z'
  support: supports
  summary: The record distinguishes production of active enzyme by a cell from a specific
    assay and the molecular function it tests. Both canonical examples remain unchanged.
  snapshot_sha256: 0d66c4b8f8176a788eb54ec1b9e5b217b0c16fda72c959dfa80078a7ea1ca023
- evidence_id: th-two
  kind: primary_source
  reference: DOI:10.1016/j.bbrc.2004.03.082
  locator: PMID 15063790, abstract
  accessed_at: '2026-12-27T13:47:25Z'
  support: partial
  summary: The authors identify SSAP and the Ssap gene in Streptomyces septatus TH-2.
    They report 71% identity to an aminopeptidase of S. griseus. The cached publisher
    XML contains only metadata, so this check used the Europe PMC abstract.
  snapshot_sha256: 949718ec4974d2807b9bb8e6b9d7a523a642e200984c71348878f233b32895f1
- evidence_id: sequence
  kind: database
  reference: UniProtKB:Q75V72
  locator: Entry 46, sequence 1, citation, taxon and cross-references
  accessed_at: '2026-12-27T13:47:25Z'
  support: supports
  summary: The single entry links TH-2, NCBITaxon:156648, AB125216 and BAD16780.1
    to the 2004 sequence citation. It is unreviewed. The cross-references include
    AlphaFoldDB and SMR and lack Proteomes and PDB.
  snapshot_sha256: d10182920200ab09800f7ccc80f7dff6056e8eef198ff508d5e729d7fa46bc6b
- evidence_id: reaction
  kind: primary_source
  reference: DOI:10.1128/AEM.01460-06
  locator: Publisher-derived introduction and methods, lines 86 to 96
  accessed_at: '2026-12-27T13:47:25Z'
  support: supports
  summary: The paper identifies SSAP as a TH-2 aminopeptidase, describes a predicted
    structure and specifies the oxidized cystinyl reporter. The readout measures release
    of p-nitroaniline.
  snapshot_sha256: a606e3282d359e34f30745c00c9a92e62f8f581b30536250a1fff88109de6921
- evidence_id: wild-type
  kind: primary_source
  reference: DOI:10.1128/AEM.01460-06
  locator: Publisher-derived results and Tables 1 to 3, lines 120, 139–142, 189 and
    197–205
  accessed_at: '2026-12-27T13:47:25Z'
  support: supports
  summary: Table 1 puts the cystine and leucine reporters at 10 and 100 on the wild-type
    scale. They were assayed at different pH values. Table 3 gives 0.18 for the methyl
    ester and 6.2 for cystinyl-pNA. The heading and the arithmetic support ester divided
    by arylamide despite the reversed order in the text.
  snapshot_sha256: a606e3282d359e34f30745c00c9a92e62f8f581b30536250a1fff88109de6921
- evidence_id: function
  kind: authority
  reference: https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl
  locator: Definitions and restrictions for MICRO:0000674, 0001000, 0001253 and 0001254
  accessed_at: '2026-12-27T13:47:25Z'
  support: supports
  summary: The activity and assay specify a diamide. The name used in the diagnostic
    tables occurs as a related assay synonym. The assay restricts its product to CHEBI:88330
    and its activity to MICRO:0001254.
  snapshot_sha256: ef21dbfab755143a9c390ad274d4e1405f344f6a8dbfbd749de09af0b4b54910
- evidence_id: chemistry
  kind: authority
  reference: ChEBI release 254
  locator: OBO terms 90426, 90427, 90428, 17064, 27878 and 88330
  accessed_at: '2026-12-27T13:47:25Z'
  support: supports
  summary: ChEBI distinguishes the reduced substrate, cystine monoamide and cystine
    diamide. The MicrO product filler denotes a carboxamide class. Free 2-naphthylamine
    and 4-nitroaniline are distinct amines.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: kit
  kind: record_content
  reference: research/cystine_arylamidase_activity-reagent-sources-2026-12-26.json
  locator: Earlier reagent review, 2009 instructions
  accessed_at: '2026-12-27T13:47:25Z'
  support: partial
  summary: The earlier review records the commercial reagent name. The reading table
    does not give a structure or registry identifier. This check relies on that earlier
    reading of the insert.
  snapshot_sha256: 826a21391956b82c5b720e657c914dcfd8cbe718db138899e166613c6c3eb20d
- evidence_id: inventory
  kind: record_content
  reference: research/cystine_arylamidase_activity-ssap-sources-2026-12-27.json
  locator: Source checksums, six evidence occurrences and comparison
  accessed_at: '2026-12-27T13:47:25Z'
  support: supports
  summary: The source inventory distinguishes the two papers, the protein entry, the
    ontology assertions and the exact terms used by the assay. It records the result
    of checking the candidate protein example in isolation.
  snapshot_sha256: f6311be955d9675a3185bc0192f786d03d2c7658934fd2e63e873cbb6f3112c4
- evidence_id: search
  kind: search
  reference: Local catalog and archived documents
  locator: Q75V72, AB125216, BAD16780.1, reporter names, TH-2 and associated literature
  accessed_at: '2026-12-27T13:47:25Z'
  support: context_only
  summary: Only the archived UniProt query matched any of the three sequence identifiers
    in the screened units. No qualifying experimental structure or proteome link was
    found in that entry.
  snapshot_sha256: 7dc67261d20b7660a6d92014efdf1bc6074717e2647f058334fe38daab372d37
  search_scope: Searched 2,295 catalog entries and checked 7,399 local objects by
    hash, including ignored sources. The screen used PDF text and selected archive
    members. Uncached objects, size limits and the absence of optical character recognition
    restrict the result to the checked material. A second snapshot of 2,303 catalog
    entries yielded no additional hit for this search in the new metadata or accessible
    text.
assessments:
- assessment_id: identity
  area: identity
  topic: Which sequence does the evidence identify?
  outcome: supported
  summary: The gene, strain and article agree across the abstract and the entry. The
    sequence citation identifies the enzyme. The separate 2006 experiment supplies
    the evidence of turnover.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - th-two
  - sequence
  - reaction
- assessment_id: direction
  area: evidence
  topic: Which reaction did the wild-type enzyme catalyze?
  outcome: supported
  summary: SSAP released p-nitroaniline from cystinyl-pNA. The normalization in Table
    3 places arylamide activity in the denominator. Higher rates in variant columns
    do not characterize wild type.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - reaction
  - wild-type
  - inventory
- assessment_id: mapping
  area: grounding
  topic: Does either MicrO class describe the phenotype?
  outcome: supported
  summary: The function and assay both specify a particular diamide. A cell that makes
    an enzyme active on a different cystine arylamide can still express the phenotype.
    An exact cross-reference would narrow the record.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - record
  - function
  - kit
- assessment_id: products
  area: consistency
  topic: Can the diagnostic reagent or released product be read directly from the
    ontology?
  outcome: supported
  summary: The related synonym does not settle monoamide versus diamide. A carboxamide
    class cannot serve as evidence for release of free 2-naphthylamine. The related
    reduced derivative requires its own substrate evidence.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - kit
  - function
  - chemistry
- assessment_id: admission
  area: graph
  topic: Can the TH-2 result support a graph now?
  outcome: concern
  summary: The unreviewed example fails the protein requirement. Its models and the
    related S. griseus protein cannot supply the missing experimental structure. An
    eventual mechanism for cystinyl-pNA could stand on its own without an assignment
    to the diagnostic isolate.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - record
  - th-two
  - sequence
  - reaction
  - wild-type
  - inventory
- assessment_id: bounds
  area: provenance
  topic: What are the limits of the search?
  outcome: supported
  summary: The identifier check rests on the archived entry and the article abstract.
    The 2006 table review used publisher-derived text. Neither the screen nor the
    candidate audit establishes that another source cannot resolve this question.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - search
  - inventory
  - sequence
  - th-two
findings:
- finding_id: protein-and-reporter-gap
  issue_key: cystine-arylamidase-exact-protein-and-reporter-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The TH-2 protein lacks the required supporting reference
  description: The cited sequence belongs to TH-2 and the wild-type enzyme releases
    p-nitroaniline. The archived entry lacks the proteome or experimental structure
    needed for an unreviewed example. The separate diagnostic assay also leaves the
    reagent structure open.
  target_ids:
  - traitmech:000147
  field_paths:
  - causal_graphs
  - discussions#cystine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - th-two
  - sequence
  - reaction
  - wild-type
  - function
  - chemistry
  - kit
  - inventory
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: resolve-protein-and-reporter
  description: Verify a qualifying reference for the exact assayed enzyme and limit
    the graph to the demonstrated reporter reaction. Evaluate diagnostic equivalence
    separately.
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
- research/cystine_arylamidase_activity-ssap-sources-2026-12-27.json
- research/cystine_arylamidase_activity-ssap-research-2026-12-27.md
- history/records/cystine_arylamidase_activity/2026-12-27T134044Z-codex-ae2917.yaml
- research/cystine_arylamidase_activity-causal-sources-2026-12-13.json
- research/cystine_arylamidase_activity-causal-research-2026-12-13.md
- data/traits/physiology/leucine_arylamidase_activity.yaml
- reviews/structured/20261226T214445Z-yscxvi-activity-and-identity/review.yaml
- reviews/structured/20261213T101711Z-cystine-arylamidase-protein-and-reporter-gap/review.yaml
- research/cystine_arylamidase_activity-mechanism-followup-2026-12-19.json
- research/cystine_arylamidase_activity-reagent-sources-2026-12-26.json
limitations:
- The expression of a cell phenotype and the substrate specificity of a purified protein
  need separate evidence.
- A related MicrO synonym does not establish the chemical composition of an API ZYM
  reagent. The product class in the assay restriction cannot establish release of
  free 2-naphthylamine.
- The protein check used an isolated example in memory. The stored Q75V72 record fails
  the unreviewed example requirement. The result describes that snapshot.
- Two optional priority assertions failed on the original and revised corpus.
tags:
- microbiology
- aminopeptidase
- reporter
```
