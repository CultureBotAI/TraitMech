# How common are slower growers in a yeast clone?

- Review: 20261227T165130Z-yeast-growth-rate-distribution
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T16:40:05Z
- Finished UTC: 2026-12-27T16:51:30Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Msn2 and Msn4 each contribute to the abundance of slower growers in budding yeast. The reporter comparison distinguishes these contributions. The green algal observations support renewed diversification under stated assumptions. The causes of state changes remain open.

## Scope And Provenance

Review the new distribution node and its four incident edges, both reference proteins and the interpretation of the two starting populations in the algal study.

Selection: The growth rate and fluorescence panels distinguish how common a phenotype is from whether a related cell changes state.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5008f9500d4f65153689c9adfeef0b670b5c1c10.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000708 | data/traits/physiology/diversifying_bet_hedging.yaml | maintained | diversifying bet hedging |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000708 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000708 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000708 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000708 | The UniProt audit reported no findings for 637 uses. |
| ground nodes | passed | True | traitmech:000708 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000708 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000708 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000708 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000708 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000708 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000708 | The existing open discussion distinguishes population composition from changes within lineages. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000708 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000708 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000708 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000708 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000708 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000708 | All 429 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000708 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000708 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000708 | All 974 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000708 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000708 | The trial passed. The validator rejected a missing source reference, an invalid support value, a physical driver on a molecular graph and an unknown node type. |
| source check | passed | True | traitmech:000708 | Twelve record excerpts matched the archived articles. The captions distinguish populations from families and separate fluorescence measurements from the growth distributions. |
| rendered | passed | True | traitmech:000708 | All seven nodes, six edges and three protein examples agree with the record. The first two survival edges and the canonical example are unchanged. |
| taxonomy | passed | True | traitmech:000708 | All 974 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000708 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000708 | All 139 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000708 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000708 | Both versions give the same 20 recommendations for pH and salinity traits. Only the row for diversifying bet hedging changed. The recommendation to deepen its graph remains. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### Why is variation relevant to risk spreading?

scope: supported. Targets: traitmech:000708.

Growth differences appear before the challenge. Relatives can change in both directions. Growth states differ in their prospects across conditions. The distribution alone would establish only variation.

### What do the new protein edges explain?

graph: supported. Targets: traitmech:000708.

Each contribution concerns the relative abundance of slower growers. The curves and tests address the shape of a continuous distribution. They give no threshold for classifying a particular cell and no estimate of its transition probability.

### Does the reporter explain the growth distribution?

consistency: supported. Targets: traitmech:000708.

The association of Tsl1 fluorescence with growth persists in one comparison even though the distribution changes. The graph keeps the reporter separate from the contributions to growth rate variation and from the earlier survival result.

### Which products can the two accessions identify?

provenance: supported. Targets: traitmech:000708.

The locus and gene distinguish these two reviewed reference proteins. FY4 ancestry supports using them as strain-qualified examples. Identity of the FY4 alleles is unverified.

### Can differential growth alone account for the return of a missing form?

evidence: supported. Targets: traitmech:000708.

If an initially pure population is closed, scoring is accurate and every descendant retains the founder phenotype, the other form cannot appear. Rare cells missed at the start would weaken this reasoning. Differential growth could alter proportions once both forms occur.

### What can the comparison at day ten show?

evidence: supported. Targets: traitmech:000708.

The authors detected no significant difference between the means. Equality, individual transitions and independence from a change of medium remain unresolved. The green algal observation stays in the discussion.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/diversifying_bet_hedging.yaml; Yeast growth rate distribution and the discussion of state changes | supports | The protein comparisons concern the relative abundance of slow growers. Reversible changes within families and the observed trade-off supply the context for risk spreading. |
| growth | DOI:10.1371/journal.pgen.1007744; Page 19, Figure 6A and caption | supports | The four cumulative curves differ in the low-rate tail. The square-root vertical scale enlarges differences near zero. The sample counts describe microcolonies. |
| skew | DOI:10.1371/journal.pgen.1007744; Results on growth rates and reporter fluorescence, Figure 6A and B | supports | The tests compare skew and distinguish each comparison group from FY4. Fluorescence still varies inversely with growth without Msn4. It stays near background without Msn2. The two panels have different groups and sample sizes. |
| lineages | DOI:10.1371/journal.pbio.1001325; Text accompanying Figure 2B and discussion of growth states | supports | The authors describe descendants that grow faster or slower than a founder. They interpret variation in light of the opposing prospects for growth and survival. |
| separation | DOI:10.1038/s41467-024-46297-6; Methods on microscopy, Results accompanying Figure 5b and Figure 5 legend | supports | The starting groups appeared separate by microscopy. The endpoint means differ by 2.5 percentage points. Panel c illustrates a proposed change. The observations leave the histories of individual cells unresolved. |
| ancestry | DOI:10.1371/journal.pbio.1002041; Strain description for SLYG78 | context_only | Wang et al. place FY4 in the S288C lineage. This is evidence about ancestry and gives no independent measurement of the yeast phenotype. |
| taxonomy | obo:ncbitaxon/2026-07-12/ncbitaxon.owl; NCBITaxon:4932 and NCBITaxon:559292 | supports | The reference strain belongs to the species in the canonical example. The two ranks remain distinct. |
| msn2 | UniProtKB:P33748; Entry 216, sequence 1, locus YMR037C | supports | The reviewed S288c entry identifies Zinc finger protein MSN2 in UP000002311. Both paralogs carry the same three InterPro annotations. |
| msn4 | UniProtKB:P33749; Entry 213, sequence 1, locus YKL062W | supports | The reviewed S288c entry identifies Zinc finger protein MSN4 in UP000002311. Both paralogs carry the same three InterPro annotations. |
| prior | reviews/structured/20261226T215954Z-yeast-growth-state-and-survival/review.yaml; Earlier survival review | context_only | The original Tsl1 contribution concerns survival after accounting for growth rate. Neither added protein has a new edge to that outcome. |
| open | reviews/structured/20261226T073005Z-haematococcus-bet-hedging/review.yaml; Earlier assessment of the two green forms | context_only | The earlier review left the mechanism of renewed diversification open. The microscopy qualification sharpens the inference without establishing the cause. |

## Limits And Additional Notes

- Neither skew nor a fluorescence curve counts changes of state within families. Neither reference sequence verifies an FY4 allele.
- The two green algal populations were assessed from the article text and captions. No new assessment of their image files, raw observations or supplements. Purity at the level of every cell, independence from transfer and the mechanism of diversification remain unresolved.
- The PDF and XML of the Li study describe the same experiments. Wang supplies only lineage context. Earlier work on Tsl1 survival retains its separate scope.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T165130Z-yeast-growth-rate-distribution
kind: record
repository: CultureBotAI/TraitMech
title: How common are slower growers in a yeast clone?
started_at: '2026-12-27T16:40:05Z'
finished_at: '2026-12-27T16:51:30Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared both original panels with the text, checked
    the lineage and reference entries and examined the assumptions behind the algal
    population comparison.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Msn2 and Msn4 each contribute to the abundance of slower growers in budding
  yeast. The reporter comparison distinguishes these contributions. The green algal
  observations support renewed diversification under stated assumptions. The causes
  of state changes remain open.
scope:
  description: Review the new distribution node and its four incident edges, both
    reference proteins and the interpretation of the two starting populations in the
    algal study.
  selection: The growth rate and fluorescence panels distinguish how common a phenotype
    is from whether a related cell changes state.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000708
  exclusions:
  - target: Resolving the earlier questions about the cause of individual transitions
    reason: The yeast comparisons and the algal endpoint do not supply individual
      histories linked to a cause. The earlier open questions remain in the discussion
      and prior reviews.
source:
  git_revision: 5008f9500d4f65153689c9adfeef0b670b5c1c10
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
    sha256: 837a12164f7d4f8294855cdd390e8360e40a7a86af35d3b05b28051ba9687ca6
    role: context
  - path: app/dashboard/priority.json
    sha256: 26227d694ae96ae47343b7d4cc32e509e2d5960c9c9c188564b8b0dcbbd55ac2
    role: context
  - path: app/discussions/data.js
    sha256: d1648d43842b1e00b7693efc21482535cf5d73ec9254016261cf16d24706c113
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
    sha256: 3f819cc121965c575dc51c1769ef8f18018db421a1eab77cd171cf19baa90cd7
    role: context
  - path: dashboard/index.html
    sha256: 765798ce6428848072cfa7b2a29c92c1e476b92a02ac155c5522ef371b25e45d
    role: context
  - path: data/traits/physiology/diversifying_bet_hedging.yaml
    sha256: 0baaefdb20fe443d2612993d9fee32f74ccb5ec6322dc2e2e2c5d013d2061149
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
  - path: history/records/diversifying_bet_hedging/2026-10-12T064244Z-codex-3115b4.yaml
    sha256: 9e01e88045a03cca375e9b289b6ec41683ba3c69eb60f8148e7610658ef610c3
    role: context
  - path: history/records/diversifying_bet_hedging/2026-10-12T070727Z-codex-919cc1.yaml
    sha256: 34a227177e9b78a6bf2ec6d4f5b8976f3e32679f7902caec47fb9b58be2ae16b
    role: context
  - path: history/records/diversifying_bet_hedging/2026-10-12T081113Z-codex-d6790f.yaml
    sha256: a9f70a34a8b280a8b3f435fc7614bffc6043e11e735c3bbcfdebdee4909972fd
    role: context
  - path: history/records/diversifying_bet_hedging/2026-12-26T153520Z-codex-062106.yaml
    sha256: 85bbe3f3507cea7e35dbaca835f3cb0fb56d3fad672fa25eec5814869ce383e4
    role: context
  - path: history/records/diversifying_bet_hedging/2026-12-26T215345Z-codex-d40a0e.yaml
    sha256: 007f84b425cbe284dd98015bf4e059474646b822fc1f3b244c30b84febcb8a2d
    role: context
  - path: history/records/diversifying_bet_hedging/2026-12-27T164449Z-codex-e7f282.yaml
    sha256: 27ad737da426f46a7150dda601fb5b2db66884f696de4001ec20e1b07bdef9e8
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
    sha256: fc3daaccf2f9812bdf0964802918f4abc4b6822fb3b5dcd701385fcff00ef7da
    role: context
  - path: pages/category/ecology.html
    sha256: ad608e7b97fd196dd07d51d064a1192cefcf01d8e35a674e3c4bea14b749c45d
    role: context
  - path: pages/category/environment.html
    sha256: 78b8cff30a0e34bd97c2095d91ad58232ee99c7b05c2e0b2a7397970c5a6ebb5
    role: context
  - path: pages/category/genomics.html
    sha256: 6320d7104d08e6e61ad8a7311ad4e9a4cfadb412a0fdc773018e1701cae1cec2
    role: context
  - path: pages/category/metabolism.html
    sha256: 89c0cd8675e927ed8371ffd4ef77f4026eeb7ad129332b5a1674822e2ddfd56f
    role: context
  - path: pages/category/morphology.html
    sha256: 6172647457b34ce02b5fe8b48a22da406181dfa085d16e34591a512c80784753
    role: context
  - path: pages/category/observation.html
    sha256: e0f639b4af4bdfb2f78dd4ab16aac565fd79d2c3c58220c95b33c68b95d1e416
    role: context
  - path: pages/category/other.html
    sha256: eedcacf65d9c74442e09a0e8a6e524fb3b3cfc72958a7bca7ca7df9c3601252a
    role: context
  - path: pages/category/physiology.html
    sha256: b9ff93c2852fae21b8e5f5e3bcda2084ec7e3eaa089206a30712de5f3fe2a18d
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 8047c2366e9c6790d6f954e6e17b8469492f5a00f72f120d1f3419b2dc847526
    role: context
  - path: pages/category/upper.html
    sha256: 1e27377df7d30c01319826e524067dda11bbeb19fb41e1624d4a97fd3e92a66a
    role: context
  - path: pages/data/traits.json
    sha256: aced6329eeea8e6b71069606524ed23e3b703a823aab0f007e70654305a54a6f
    role: context
  - path: pages/graph.html
    sha256: a73ac8ce759861f42ec6480ae11114d530513e00aa33f0ea64db812f101e3c73
    role: context
  - path: pages/index.html
    sha256: 054321dabf234b2d668aef39f3dd0c51cb7e26ab7b352b67a1e98841435e5ae4
    role: context
  - path: pages/map.html
    sha256: 5f0e13f50f8c19c4e624976af8af1dbaf3ed49bfcb960cca646cf669fb467197
    role: context
  - path: pages/sequence-map.html
    sha256: 460f1f02153f4b45fa52add4b2c6ad691e532baa8c64fc45a2d3a3823f51d456
    role: context
  - path: pages/traits/physiology/diversifying_bet_hedging.html
    sha256: 63c7c84e6db6e12e135c0e40f3fcbb799f067c5dc010b23c6f6859b8804e552f
    role: context
  - path: pages/umap.html
    sha256: 6cef1774ee31ff78d0efa944a34f92c758e0ab8c0fefd9b8ba49f0006037e5c7
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 0265935b4533b9208f10748ef97160862b2d986dfc1faa225abb94fe364a1bce
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 9e8518362d53767615c802b3e737e648cd6d52e6ec0d8c6665b6a0d8f5a2cdb2
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: d47d0c7a1836227ef1b4bf5e0a57e8c977c1e0589b6febc76925bc296cc10fc3
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 376e8d7fe59c1bf08e2bb819c780de4216442e7e4dd4d48d4c23c782cb5be6ed
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 446fe9482673515406b2e0aaf45f874caa092da2b8671aadd452dfce2b556b81
    role: context
  - path: research/cue_triggered_environmental_anticipation-causal-sources-2026-12-16.json
    sha256: f1f4a8d29cbb343a0531a21b41964b5101071f9fa5938a398a8517d8144514f7
    role: context
  - path: research/diversifying_bet_hedging-distribution-research-2026-12-27.md
    sha256: 3069bc08f1348c781778f4ea0a2b69cee94716dca3e6dda30a8c55e5cb977b9f
    role: context
  - path: research/diversifying_bet_hedging-distribution-sources-2026-12-27.json
    sha256: e387e5de8cb5459f34566174c28b20b2307ca44f8ad960688d1390333b14069a
    role: context
  - path: research/diversifying_bet_hedging-lineage-research-2026-12-26.md
    sha256: 30fc4e2a886ac0f67baff7afece3094be36cb8a39face31a5736fbbb9c3298d6
    role: context
  - path: research/diversifying_bet_hedging-lineage-sources-2026-12-26.json
    sha256: 5f7931e48983ec38edc7be5c688622c7245a61779237397b5a57ba629e55f6ff
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-16.json
    sha256: 8301e262fb50ae56314cfc5dfa2bdd7590e29003a89e2c416168c38ad431e628
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-16.md
    sha256: 294fc9d73a74e00eb3ab376d8132f09cffd47ebd04fa93ded2917ca3fff67bc6
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-19.json
    sha256: fb5b6a103f556c48d3f241a78a2bcea75daaa5f33398e8db78830ee9c9c62f6b
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-19.md
    sha256: b71a529f6c8ff2ce82eac88aaf4fc66210bee1d78e4b67ab2c1132d9cfc85b8c
    role: context
  - path: research/diversifying_bet_hedging-source-assessment-2026-12-15.json
    sha256: 4b46c9d823dc3238b6d0c7fb0fe5039675f8533e471db102729a9d1a66b4678b
    role: context
  - path: research/diversifying_bet_hedging-source-assessment-2026-12-15.md
    sha256: b61228e63f19e739e58b2c784185335933682a9207e5de09dac909ebd9c88d64
    role: context
  - path: research/diversifying_bet_hedging-survival-research-2026-12-26.md
    sha256: 99bc06cda8907ec8289fc11be0311f3ffc23772331d429b893091a47548ae245
    role: context
  - path: research/diversifying_bet_hedging-survival-sources-2026-12-26.json
    sha256: 005cee142d022ab3a7ddb5a26e41919bae49b5052d16062d9979a458a260ff7f
    role: context
  - path: reviews/structured/20261226T073005Z-haematococcus-bet-hedging/review.md
    sha256: a25c9553dc037cfe18d892c5e04e0555e014234251261d4757d7ef5982cd27f9
    role: context
  - path: reviews/structured/20261226T073005Z-haematococcus-bet-hedging/review.yaml
    sha256: d33582408fb3e7ee184a2e0299d942df3d080889f1e116546e98697b4268069b
    role: context
  - path: reviews/structured/20261226T092634Z-yeast-lineage-states/review.md
    sha256: a9fc1a908864b5f9527672df97779f4f06fd31f737ae3de94231956160aeb838
    role: context
  - path: reviews/structured/20261226T092634Z-yeast-lineage-states/review.yaml
    sha256: e440974c96c27e09d185752e5a864d48c84831771927dcd831f32a567534cba9
    role: context
  - path: reviews/structured/20261226T154053Z-lineage-switching-and-population-composition/review.md
    sha256: 296772ed2428807e366fb5e75cedb92419b9d0a00547b8be4b48f67ac28093c4
    role: context
  - path: reviews/structured/20261226T154053Z-lineage-switching-and-population-composition/review.yaml
    sha256: 93290ed671449b3ea316c6f9ef3c65e8d9783c3b3dc271f38bb6f53e767331a0
    role: context
  - path: reviews/structured/20261226T215954Z-yeast-growth-state-and-survival/review.yaml
    sha256: 686cc4156c970306781e93c93da8b6681d004469484115f45bdff485eba48d7c
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_diversifying_bet_hedging_trait.py
    sha256: 0ae53bbd87b82b91329a9e3aa7c8905b7fd0ff33f38bce9967022317aa09e38b
    role: context
  - path: scripts/add_pathway_context_links.py
    sha256: 4e9ba44d2306f5d0f86b39fb8f59fc6be5cd200767854dd2987a32b39252fc24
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
  - path: scripts/correct_bet_hedging_independence.py
    sha256: ab85551b9b8862e16dec0be4664ab2459a93e3592ce446787b925eb2679c7daf
    role: context
  - path: scripts/curate_knowledge_gaps.py
    sha256: 9e0fb7e01a901d84189a28f1912a2552f28d2da8733c113589e4947359d48c73
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/qualify_bet_hedging_scope.py
    sha256: 7ea82b791934c2a950eafc0782750bbf298a16364c034229d24c75cc768c06d0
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
  - path: tests/test_add_diversifying_bet_hedging_trait.py
    sha256: c29195b998c24d993b54fc995242089f24444bb450208f6657e4945f97df5f2d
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
  - path: tests/test_correct_bet_hedging_independence.py
    sha256: 801242fe70c0782cde99c5164a68715d055ceb95d9a0e99c56747396fe123835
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
  - path: tests/test_qualify_bet_hedging_scope.py
    sha256: 39296fb637bc4b3f51e1c4df9777a9cc9f29cf9af088aa3127de04fac9b659ae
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
  target_id: traitmech:000708
  path: data/traits/physiology/diversifying_bet_hedging.yaml
  label: diversifying bet hedging
  ownership_note: Distinguish the shape of the yeast growth distribution from the
    rate at which relatives change state. Check how the two starting populations affect
    the interpretation of the algal endpoint.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 637 uses.
  target_ids:
  - traitmech:000708
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The existing open discussion distinguishes population composition from
    changes within lineages. All 1,073 other discussions are unchanged.
  target_ids:
  - traitmech:000708
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000708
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
  - traitmech:000708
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
  - traitmech:000708
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000708
  command: just validate data/traits/physiology/diversifying_bet_hedging.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000708
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 429 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000708
  command: uv run --offline pytest -q --tb=short tests/test_add_diversifying_bet_hedging_trait.py
    tests/test_correct_bet_hedging_independence.py tests/test_qualify_bet_hedging_scope.py
    tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py
    tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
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
  - traitmech:000708
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000708
  command: just validate-strict data/traits/physiology/diversifying_bet_hedging.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 974 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000708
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
  - traitmech:000708
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected a missing source reference, an
    invalid support value, a physical driver on a molecular graph and an unknown node
    type.
  target_ids:
  - traitmech:000708
  command: Validate a trial record and check four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Twelve record excerpts matched the archived articles. The captions distinguish
    populations from families and separate fluorescence measurements from the growth
    distributions.
  target_ids:
  - traitmech:000708
  command: Read Figure 6 in the original Li PDF and compare the article XML for Li,
    Levy, Tang and Wang
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All seven nodes, six edges and three protein examples agree with the record.
    The first two survival edges and the canonical example are unchanged.
  target_ids:
  - traitmech:000708
  command: Compare the rendered page with the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 974 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000708
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000708
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 139 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000708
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
  - traitmech:000708
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the row for diversifying bet hedging changed. The recommendation to deepen
    its graph remains. The two assertions failed on the same lines for both revisions.
  target_ids:
  - traitmech:000708
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/diversifying_bet_hedging.yaml
  locator: Yeast growth rate distribution and the discussion of state changes
  accessed_at: '2026-12-27T16:51:30Z'
  support: supports
  summary: The protein comparisons concern the relative abundance of slow growers.
    Reversible changes within families and the observed trade-off supply the context
    for risk spreading.
  snapshot_sha256: 0baaefdb20fe443d2612993d9fee32f74ccb5ec6322dc2e2e2c5d013d2061149
- evidence_id: growth
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1007744
  locator: Page 19, Figure 6A and caption
  accessed_at: '2026-12-27T16:51:30Z'
  support: supports
  summary: The four cumulative curves differ in the low-rate tail. The square-root
    vertical scale enlarges differences near zero. The sample counts describe microcolonies.
  snapshot_sha256: 9be51fd0d0acd7fbf2e596188a3514a17f14b5ab355779565bf99eec491a255e
- evidence_id: skew
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1007744
  locator: Results on growth rates and reporter fluorescence, Figure 6A and B
  accessed_at: '2026-12-27T16:51:30Z'
  support: supports
  summary: The tests compare skew and distinguish each comparison group from FY4.
    Fluorescence still varies inversely with growth without Msn4. It stays near background
    without Msn2. The two panels have different groups and sample sizes.
  snapshot_sha256: baa4dc67d46607addb19c577fd6b32c4f679644855c70df222edb78755503ba5
- evidence_id: lineages
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.1001325
  locator: Text accompanying Figure 2B and discussion of growth states
  accessed_at: '2026-12-27T16:51:30Z'
  support: supports
  summary: The authors describe descendants that grow faster or slower than a founder.
    They interpret variation in light of the opposing prospects for growth and survival.
  snapshot_sha256: e26ebff8d5acf8fb8990aed8becce6c95b7487b62e2cc85a8e8095b9e7e792af
- evidence_id: separation
  kind: primary_source
  reference: DOI:10.1038/s41467-024-46297-6
  locator: Methods on microscopy, Results accompanying Figure 5b and Figure 5 legend
  accessed_at: '2026-12-27T16:51:30Z'
  support: supports
  summary: The starting groups appeared separate by microscopy. The endpoint means
    differ by 2.5 percentage points. Panel c illustrates a proposed change. The observations
    leave the histories of individual cells unresolved.
  snapshot_sha256: d292fb2bebaa9335ff5589b2ac5301ae40049abc637350c12edd1b953b1e9bbd
- evidence_id: ancestry
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.1002041
  locator: Strain description for SLYG78
  accessed_at: '2026-12-27T16:51:30Z'
  support: context_only
  summary: Wang et al. place FY4 in the S288C lineage. This is evidence about ancestry
    and gives no independent measurement of the yeast phenotype.
  snapshot_sha256: 6d29d3f5c63714994e0b7a11dbaa6a0bd081f2868f7162b4f65f0ca1e32f6502
- evidence_id: taxonomy
  kind: database
  reference: obo:ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: NCBITaxon:4932 and NCBITaxon:559292
  accessed_at: '2026-12-27T16:51:30Z'
  support: supports
  summary: The reference strain belongs to the species in the canonical example. The
    two ranks remain distinct.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: msn2
  kind: database
  reference: UniProtKB:P33748
  locator: Entry 216, sequence 1, locus YMR037C
  accessed_at: '2026-12-27T16:51:30Z'
  support: supports
  summary: The reviewed S288c entry identifies Zinc finger protein MSN2 in UP000002311.
    Both paralogs carry the same three InterPro annotations.
  snapshot_sha256: c4bc9189eb5410e21cf751fa77e57038fcdb377f14d6a9aaeed6acb8c74890a0
- evidence_id: msn4
  kind: database
  reference: UniProtKB:P33749
  locator: Entry 213, sequence 1, locus YKL062W
  accessed_at: '2026-12-27T16:51:30Z'
  support: supports
  summary: The reviewed S288c entry identifies Zinc finger protein MSN4 in UP000002311.
    Both paralogs carry the same three InterPro annotations.
  snapshot_sha256: 85837b27560487e3a82878d1324ea59410e0ae2bc64dd8e5fef1f78022a39182
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261226T215954Z-yeast-growth-state-and-survival/review.yaml
  locator: Earlier survival review
  accessed_at: '2026-12-27T16:51:30Z'
  support: context_only
  summary: The original Tsl1 contribution concerns survival after accounting for growth
    rate. Neither added protein has a new edge to that outcome.
  snapshot_sha256: 686cc4156c970306781e93c93da8b6681d004469484115f45bdff485eba48d7c
- evidence_id: open
  kind: record_content
  reference: reviews/structured/20261226T073005Z-haematococcus-bet-hedging/review.yaml
  locator: Earlier assessment of the two green forms
  accessed_at: '2026-12-27T16:51:30Z'
  support: context_only
  summary: The earlier review left the mechanism of renewed diversification open.
    The microscopy qualification sharpens the inference without establishing the cause.
  snapshot_sha256: d33582408fb3e7ee184a2e0299d942df3d080889f1e116546e98697b4268069b
assessments:
- assessment_id: scope
  area: scope
  topic: Why is variation relevant to risk spreading?
  outcome: supported
  summary: Growth differences appear before the challenge. Relatives can change in
    both directions. Growth states differ in their prospects across conditions. The
    distribution alone would establish only variation.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - record
  - lineages
  - prior
- assessment_id: shape
  area: graph
  topic: What do the new protein edges explain?
  outcome: supported
  summary: Each contribution concerns the relative abundance of slower growers. The
    curves and tests address the shape of a continuous distribution. They give no
    threshold for classifying a particular cell and no estimate of its transition
    probability.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - growth
  - skew
  - record
- assessment_id: reporter
  area: consistency
  topic: Does the reporter explain the growth distribution?
  outcome: supported
  summary: The association of Tsl1 fluorescence with growth persists in one comparison
    even though the distribution changes. The graph keeps the reporter separate from
    the contributions to growth rate variation and from the earlier survival result.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - skew
  - prior
- assessment_id: identity
  area: provenance
  topic: Which products can the two accessions identify?
  outcome: supported
  summary: The locus and gene distinguish these two reviewed reference proteins. FY4
    ancestry supports using them as strain-qualified examples. Identity of the FY4
    alleles is unverified.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - msn2
  - msn4
  - ancestry
  - taxonomy
- assessment_id: purity
  area: evidence
  topic: Can differential growth alone account for the return of a missing form?
  outcome: supported
  summary: If an initially pure population is closed, scoring is accurate and every
    descendant retains the founder phenotype, the other form cannot appear. Rare cells
    missed at the start would weaken this reasoning. Differential growth could alter
    proportions once both forms occur.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - separation
  - open
- assessment_id: endpoint
  area: evidence
  topic: What can the comparison at day ten show?
  outcome: supported
  summary: The authors detected no significant difference between the means. Equality,
    individual transitions and independence from a change of medium remain unresolved.
    The green algal observation stays in the discussion.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - separation
  - record
  - open
findings: []
actions: []
links:
- research/diversifying_bet_hedging-distribution-sources-2026-12-27.json
- research/diversifying_bet_hedging-distribution-research-2026-12-27.md
- history/records/diversifying_bet_hedging/2026-12-27T164449Z-codex-e7f282.yaml
- research/diversifying_bet_hedging-survival-sources-2026-12-26.json
- research/diversifying_bet_hedging-survival-research-2026-12-26.md
- research/diversifying_bet_hedging-lineage-sources-2026-12-26.json
- research/cue_triggered_environmental_anticipation-causal-sources-2026-12-16.json
- data/traits/upper/phenotype.yaml
- reviews/structured/20261226T215954Z-yeast-growth-state-and-survival/review.yaml
- reviews/structured/20261226T154053Z-lineage-switching-and-population-composition/review.yaml
- reviews/structured/20261226T073005Z-haematococcus-bet-hedging/review.yaml
limitations:
- Neither skew nor a fluorescence curve counts changes of state within families. Neither
  reference sequence verifies an FY4 allele.
- The two green algal populations were assessed from the article text and captions.
  No new assessment of their image files, raw observations or supplements. Purity
  at the level of every cell, independence from transfer and the mechanism of diversification
  remain unresolved.
- The PDF and XML of the Li study describe the same experiments. Wang supplies only
  lineage context. Earlier work on Tsl1 survival retains its separate scope.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- yeast
- bet-hedging
```
