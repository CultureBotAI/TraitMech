# Where does yeast break down the glycogen delivered to a vacuole?

- Review: 20261227T130714Z-sga1-location-and-hydrolysis
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T12:57:11Z
- Finished UTC: 2026-12-27T13:07:14Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Four experimental Sga1 annotations cite three studies. Enzyme activity, protein localization and total glycogen retention leave the site of hydrolysis of the delivered pool open.

## Scope And Provenance

Assess whether the yeast protein evidence supports the missing link between delivery of glycogen and its hydrolysis.

Selection: The prior review could not distinguish preservation from digestion. The annotation references identify which assays address that question.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base bf520c757129b844d254e04b2d0e922cbc1dc385.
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
| audit uniprot | passed | True | traitmech:000647 | The UniProt audit reported no findings for 634 uses. |
| ground nodes | passed | True | traitmech:000647 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000647 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000647 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000647 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000647 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000647 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000647 | The index now reports eight pieces of evidence for the existing question. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000647 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000647 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000647 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000647 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000647 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000647 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000647 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000647 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000647 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000647 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000647 | The validator rejected a missing evidence reference and an invalid support code. The candidate passed the writer and the checks for snippets, anchors and graph integrity. |
| source check | passed | True | traitmech:000647 | Ten excerpts were checked across the four publications. Four experimental annotations cite three papers. Two distinct proteins have the same localization annotation from the same paper. |
| rendered | passed | True | traitmech:000647 | The question, rationale and eight evidence excerpts appear on the page. The exported data match the revised record. The priority table is unchanged. |
| taxonomy | passed | True | traitmech:000647 | All 970 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000647 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000647 | All 127 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000647 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000647 | Both versions give the same 20 recommendations for pH and salinity traits. All scores and recommendations are unchanged. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### What does the yeast reference establish?

grounding: supported. Targets: traitmech:000647.

The S288c entry identifies the Sga1 locus. It does not establish the sequence of a protein in the strains that Isoda et al. used to study sporulation.

### Do the assays in Pugh et al. locate the reaction in sporulating cells?

evidence: supported. Targets: traitmech:000647.

Activity in a preparation from sporulating cells and enrichment with vacuolar hydrolases in vegetative cells answer different questions. The two annotations share one paper.

### Does the localization reference identify the green fusion in panel A?

evidence: supported. Targets: traitmech:000647.

The same paper supports localization of both Sga1 and Sec3. A figure caption or other explicit panel assignment is needed to identify the green fusion. This comparison gives Sec3 no role in glycogen turnover.

### Which cells failed to maintain glycogen?

evidence: supported. Targets: traitmech:000647.

Wang et al. attribute that effect to impaired autophagy. Cells lacking Sga1 retained more glycogen very late in stationary phase. The proposed separation into two pools remains an interpretation.

### Does the catabolism annotation identify glycophagy?

scope: supported. Targets: traitmech:000647.

The annotation supplies a process broader than selective degradation of glycogen by macroautophagy. The location annotations add no evidence of selectivity.

### Where did cells consume the glycogen that reached the vacuole?

graph: unknown. Targets: traitmech:000647.

The microscopy locates glycogen in the vacuole. The whole-cell measurements leave open whether that pool was consumed there, preserved or used later elsewhere.

## Findings

### site: The site of glycogen hydrolysis remains unresolved

major / open / confirmed; issue key: autophagic-glycogen-degradation-endogenous-polymer-hydrolysis-gap.

The enzyme assays and location annotations concern different cell states and compartments. The reported effect on total glycogen does not identify where cells hydrolyze the glycogen delivered to a vacuole.

## Recommended Actions And Acceptance Checks

### review-site

Review primary evidence that distinguishes breakdown of glycogen in a digestive compartment from its storage there.

- Require a supported link between delivery and polymer cleavage in a compatible organism and cell state.
- Distinguish an enzyme location or protein signal from substrate turnover. Verify the organism and each proposed causal link.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/autophagic_glycogen_degradation.yaml; Wang evidence and open question about assays and exemplars | supports | The record distinguishes glycogen loss in cells with impaired autophagy from greater retention late in stationary phase in cells lacking Sga1. |
| prior | reviews/structured/20261226T195816Z-yeast-glycogen-comparisons/review.yaml; Site of glycogen hydrolysis | context_only | The earlier review kept the site of polymer cleavage unresolved. It distinguished the Figure 7 measurements and questioned the identity of the green fusion in Figure 1. |
| entry | https://www.uniprot.org/uniprotkb/P08019/entry; P08019 version 194, sequence version 2, gene names and GO annotations | supports | SGA1 and SGA identify the locus YIL099W in S288c. The four experimental annotations cite Pugh, Lam and Wang through their individual GO evidence fields. |
| control | https://www.uniprot.org/uniprotkb/P33332/entry; P33332 version 198, sequence version 1, annotation for GO:0005628 | supports | Sec3 from YER008C and Sga1 from YIL099W both have HDA evidence from SGD for the prospore membrane with PMID 24390141. Neither annotation identifies an image panel. |
| enzyme | DOI:10.1016/0167-4838(89)90294-X; PubMed abstract, sources of activity in two comparisons | supports | Pugh et al. report activity on glycogen in a preparation from sporulating yeast. The fractionation comparison used vegetative cells expressing SGA. |
| storage | DOI:10.1128/MCB.21.17.5742-5752.2001; PMC abstract, retention of glycogen during stationary phase | supports | Wang et al. describe separate effects of impaired autophagy and loss of Sga1. The authors suggest that Gph1 and Sga1 could act on different glycogen pools. |
| image | DOI:10.1128/EC.00333-13; Figure 1A–C and S–U, headings and localization column | supports | The top row shows partial overlap with the red marker. The authors label that row as membrane and another as cytosolic. The heading for the green signal gives no protein name. |
| location | DOI:10.1016/j.isci.2024.109810; Results associated with Figure 7A and 7E and corresponding Discussion | supports | Isoda et al. used the SEY6210/SEY6211 background during sporulation. They saw glycogen in the vacuolar fluid and inside intact autophagic bodies. Whole-cell glycogen declined faster in the absence of Atg45. |
| citations | DOI:10.1016/j.isci.2024.109810; Bibliography entries 21, 22 and 24 | context_only | The bibliography identifies the three papers by DOI and PubMed identifier. The paper by Lam et al. also has PMCID PMC3957589, matching the archived figure. |
| scope | http://purl.obolibrary.org/obo/GO_0061723; Gene Ontology, release 2026-07-26, parents of glycophagy | supports | GO:0061723 falls under both glycogen catabolism and macroautophagy. P08019 carries GO:0005980, the broader catabolic term. |

## Limits And Additional Notes

- The two reference proteins are from S288c. They do not establish the exact protein sequence of any experimental stock.
- The Wang and Pugh evidence checked here consists of abstracts. Original plots and strain tables were outside the check.
- The Lam image lacks its caption. The shared localization annotation cannot resolve which panel shows a given protein.
- The observations span several cell states. The site of hydrolysis of glycogen delivered by autophagy remains open.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T130714Z-sga1-location-and-hydrolysis
kind: record
repository: CultureBotAI/TraitMech
title: Where does yeast break down the glycogen delivered to a vacuole?
started_at: '2026-12-27T12:57:11Z'
finished_at: '2026-12-27T13:07:14Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the reference protein annotations with
    primary study excerpts and a separate yeast protein annotated from the same localization
    study.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Four experimental Sga1 annotations cite three studies. Enzyme activity, protein
  localization and total glycogen retention leave the site of hydrolysis of the delivered
  pool open.
scope:
  description: Assess whether the yeast protein evidence supports the missing link
    between delivery of glycogen and its hydrolysis.
  selection: The prior review could not distinguish preservation from digestion. The
    annotation references identify which assays address that question.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000647
  exclusions:
  - target: Full papers by Pugh and Wang and the Lam caption
    reason: The review uses the archived abstracts and figure image for these claims.
  - target: Mechanisms in other organisms and direct stock sequence comparisons
    reason: The new evidence concerns yeast reference entries and the published cell
      states.
source:
  git_revision: bf520c757129b844d254e04b2d0e922cbc1dc385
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
  - path: app/dashboard/priority.json
    sha256: 6f10cc664b3645adc8092b4f971c07797bcf1c30c1e0bedda9da4dcbb87dd8f1
    role: context
  - path: app/discussions/data.js
    sha256: e29e37de3141b5ff9a8619a49db491ae0207f76f5f2b94e249164fe810e5a11d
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
    sha256: c99132321bf5d8a729fc37b85359103858aee42e6df95c094db2451bc6a28518
    role: context
  - path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    sha256: 6ca350437207980b0de300ba74342262e831066eb8c37481a2c97c34547a8974
    role: target
  - path: data/traits/physiology/autophagy.yaml
    sha256: 829c5939a846b4d4f24bce039355b6c0d7679d6e89cc7af77a986dced7fa93de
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
  - path: history/records/autophagic_glycogen_degradation/2026-12-27T130053Z-codex-a83947.yaml
    sha256: b18c033d5043f394f3b0f4d7d4bdef9c4959f76f150167dc54c1bd4978009ede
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
    sha256: e6ec66d4ec140d9800e781e23b2e49ef1fd97d6da397345689e07b839a970473
    role: context
  - path: pages/category/ecology.html
    sha256: 159a8b8868d6c39f91ea3d2ecf8ab2257cd0d3fd938a4af1c0ea1f11e8319c3a
    role: context
  - path: pages/category/environment.html
    sha256: c53abdb31019f889af3c3b64771a2690046c7172db7617fa7a07a7f6cc3ed147
    role: context
  - path: pages/category/genomics.html
    sha256: 73b21d7e3d5b7abd69e16d9e7985a88117b641fe8f67bb71cea0177d1d0843cd
    role: context
  - path: pages/category/metabolism.html
    sha256: 73e83dde0d485cdeb366263448a5995ba83735520d345213b136a9324c3d5a19
    role: context
  - path: pages/category/morphology.html
    sha256: 6ff8a4d1750e9b598541e9c082308a3d2b8cecd29b84efa8825e0b4e7819310c
    role: context
  - path: pages/category/observation.html
    sha256: f34d3b0649d0a69d998f53bd9cd3f345b4801a6eacfec4078bfb33a1fab6548f
    role: context
  - path: pages/category/other.html
    sha256: 68526548b8c1af6585578257bd2ca559143b10625829d8c8a02c63645f6e070c
    role: context
  - path: pages/category/physiology.html
    sha256: 08c2557c63c4ff660f8bdd871199a3a728f6ca83555b2785e7cc6881caf26f74
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b3136477077853775a3ecc4d9c146a529e136556f9385b88f2425f2b11e18a5a
    role: context
  - path: pages/category/upper.html
    sha256: e2c3ece41aff4e992f54cddfef9761d39c791f71caab1670c8a92b1e9f5e0d55
    role: context
  - path: pages/data/traits.json
    sha256: 38b66256fcba904fc4987a307bbf5f2ab0381dbe7dc52af6c9cc951b0f33a193
    role: context
  - path: pages/graph.html
    sha256: da6f586e90ccb3bf5ab5f062ed272e8e3e671b81c0573f4f11f5995f75b01336
    role: context
  - path: pages/index.html
    sha256: f865c9ffb4d763addbfe11885f4033bf3bbddc0ca4f563313d222950752bfc26
    role: context
  - path: pages/map.html
    sha256: a6407398232f7678d66924cffe58fe16e88a7eabe8f1684642daa917ba75390c
    role: context
  - path: pages/sequence-map.html
    sha256: 0fba23292230d139b3d43f3e8c3932fb7e54ecc91dbbf476448e0a31afdb2b3d
    role: context
  - path: pages/traits/physiology/autophagic_glycogen_degradation.html
    sha256: e6dc615f40cd664d5c2c2499861f8dbb9431ecf58afd36573a9fc34511977ddc
    role: context
  - path: pages/umap.html
    sha256: 648bc864f4dadb998bddf35c81c9d23e73defa6af01fbe03617b01522a4295b9
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 14284f4678407cb19c5a724c5b8a35144256a6f34de61ea969144708a7b7a773
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a2a380c26ce77c1b76685c717004b7155a3cb6f5ea5aac529f5aff74d2db6053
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
  - path: reports/proposal_citation_audit.tsv
    sha256: 67f6722a7cb629175efa88d81a072f862b9d9eccfd1ceeff9e53619a42edf873
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cdbdac89d25ed7ed92c5c5c4122a60437895d34ef63b0ee56752e8f08d140e0a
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
  - path: research/autophagic_glycogen_degradation-sga1-research-2026-12-27.md
    sha256: 2921a20cd956005c1a9d1a3c1af0ffec5e08094f4d797cf7ed7d03bfe53f5971
    role: context
  - path: research/autophagic_glycogen_degradation-sga1-sources-2026-12-27.json
    sha256: cdf1e367affd0932743b3c98ae93c92b3cdbaa1a122fd4611770cd449120110d
    role: context
  - path: reviews/structured/20261226T145537Z-vacuole-counts-and-glycogen-loss/review.yaml
    sha256: ba1baa75e92e26ae2bee6e52a8b3a892f8131dde24e2a385b29cd3a84e151a09
    role: context
  - path: reviews/structured/20261226T195816Z-yeast-glycogen-comparisons/review.md
    sha256: f5d11bc18d46cba25d903a79bba3e5b559ef051cda4034c791ffd575bd416449
    role: context
  - path: reviews/structured/20261226T195816Z-yeast-glycogen-comparisons/review.yaml
    sha256: 2e9660fe72059487cb3c8d83c1bb74e3204ba420182cd69392dfdb736450e3b6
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
  target_id: traitmech:000647
  path: data/traits/physiology/autophagic_glycogen_degradation.yaml
  label: autophagic glycogen degradation
  ownership_note: Determine whether the four experimental Gene Ontology associations
    on the yeast Sga1 reference entry identify a specific step linking autophagic
    delivery and glycogen hydrolysis. Check the strain and assay behind each association.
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
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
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
  summary: The UniProt audit reported no findings for 634 uses.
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
  summary: The index now reports eight pieces of evidence for the existing question.
    All 1,073 other discussions are unchanged.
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
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - traitmech:000647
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
  - traitmech:000647
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000647
  command: just validate data/traits/physiology/autophagic_glycogen_degradation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000647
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
  - traitmech:000647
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
  - traitmech:000647
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000647
  command: just validate-strict data/traits/physiology/autophagic_glycogen_degradation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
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
  summary: The validator rejected a missing evidence reference and an invalid support
    code. The candidate passed the writer and the checks for snippets, anchors and
    graph integrity.
  target_ids:
  - traitmech:000647
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Ten excerpts were checked across the four publications. Four experimental
    annotations cite three papers. Two distinct proteins have the same localization
    annotation from the same paper.
  target_ids:
  - traitmech:000647
  command: Trace the SGD evidence codes and paper identifiers to the two abstracts,
    the article, the figure and the reference entries
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The question, rationale and eight evidence excerpts appear on the page.
    The exported data match the revised record. The priority table is unchanged.
  target_ids:
  - traitmech:000647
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
  - traitmech:000647
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000647
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 127 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000647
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
  - traitmech:000647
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
  - traitmech:000647
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/autophagic_glycogen_degradation.yaml
  locator: Wang evidence and open question about assays and exemplars
  accessed_at: '2026-12-27T13:07:14Z'
  support: supports
  summary: The record distinguishes glycogen loss in cells with impaired autophagy
    from greater retention late in stationary phase in cells lacking Sga1.
  snapshot_sha256: 6ca350437207980b0de300ba74342262e831066eb8c37481a2c97c34547a8974
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T195816Z-yeast-glycogen-comparisons/review.yaml
  locator: Site of glycogen hydrolysis
  accessed_at: '2026-12-27T13:07:14Z'
  support: context_only
  summary: The earlier review kept the site of polymer cleavage unresolved. It distinguished
    the Figure 7 measurements and questioned the identity of the green fusion in Figure
    1.
  snapshot_sha256: 2e9660fe72059487cb3c8d83c1bb74e3204ba420182cd69392dfdb736450e3b6
- evidence_id: entry
  kind: authority
  reference: https://www.uniprot.org/uniprotkb/P08019/entry
  locator: P08019 version 194, sequence version 2, gene names and GO annotations
  accessed_at: '2026-12-27T13:07:14Z'
  support: supports
  summary: SGA1 and SGA identify the locus YIL099W in S288c. The four experimental
    annotations cite Pugh, Lam and Wang through their individual GO evidence fields.
  snapshot_sha256: 3c01f0dc83aebed30250e38e3c9b209235e213d3e1fa405e76d64be396b47bc9
- evidence_id: control
  kind: authority
  reference: https://www.uniprot.org/uniprotkb/P33332/entry
  locator: P33332 version 198, sequence version 1, annotation for GO:0005628
  accessed_at: '2026-12-27T13:07:14Z'
  support: supports
  summary: Sec3 from YER008C and Sga1 from YIL099W both have HDA evidence from SGD
    for the prospore membrane with PMID 24390141. Neither annotation identifies an
    image panel.
  snapshot_sha256: 41841c605e9a5435817cff97cd757e81054098056ab2bad46d66ae3bafc8a8a8
- evidence_id: enzyme
  kind: primary_source
  reference: DOI:10.1016/0167-4838(89)90294-X
  locator: PubMed abstract, sources of activity in two comparisons
  accessed_at: '2026-12-27T13:07:14Z'
  support: supports
  summary: Pugh et al. report activity on glycogen in a preparation from sporulating
    yeast. The fractionation comparison used vegetative cells expressing SGA.
  snapshot_sha256: b5432deb4947d6c20fc17fa6e771fae4077c09defa74bd952d01d6aa1965decc
- evidence_id: storage
  kind: primary_source
  reference: DOI:10.1128/MCB.21.17.5742-5752.2001
  locator: PMC abstract, retention of glycogen during stationary phase
  accessed_at: '2026-12-27T13:07:14Z'
  support: supports
  summary: Wang et al. describe separate effects of impaired autophagy and loss of
    Sga1. The authors suggest that Gph1 and Sga1 could act on different glycogen pools.
  snapshot_sha256: b6d6251f67a72d36aff90cb90b9df5689d8a6c413c8cc305b778074edcaa89b5
- evidence_id: image
  kind: primary_source
  reference: DOI:10.1128/EC.00333-13
  locator: Figure 1A–C and S–U, headings and localization column
  accessed_at: '2026-12-27T13:07:14Z'
  support: supports
  summary: The top row shows partial overlap with the red marker. The authors label
    that row as membrane and another as cytosolic. The heading for the green signal
    gives no protein name.
  snapshot_sha256: 2f65976e9f0f00aceee4f69402f7f7903f9d999710315f1e0d5e359a9baccbaf
- evidence_id: location
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Results associated with Figure 7A and 7E and corresponding Discussion
  accessed_at: '2026-12-27T13:07:14Z'
  support: supports
  summary: Isoda et al. used the SEY6210/SEY6211 background during sporulation. They
    saw glycogen in the vacuolar fluid and inside intact autophagic bodies. Whole-cell
    glycogen declined faster in the absence of Atg45.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: citations
  kind: primary_source
  reference: DOI:10.1016/j.isci.2024.109810
  locator: Bibliography entries 21, 22 and 24
  accessed_at: '2026-12-27T13:07:14Z'
  support: context_only
  summary: The bibliography identifies the three papers by DOI and PubMed identifier.
    The paper by Lam et al. also has PMCID PMC3957589, matching the archived figure.
  snapshot_sha256: 5e139e98f25ec110d596be472872e394a42fcd62b2b03a49a488fe8eafce3544
- evidence_id: scope
  kind: authority
  reference: http://purl.obolibrary.org/obo/GO_0061723
  locator: Gene Ontology, release 2026-07-26, parents of glycophagy
  accessed_at: '2026-12-27T13:07:14Z'
  support: supports
  summary: GO:0061723 falls under both glycogen catabolism and macroautophagy. P08019
    carries GO:0005980, the broader catabolic term.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: reference
  area: grounding
  topic: What does the yeast reference establish?
  outcome: supported
  summary: The S288c entry identifies the Sga1 locus. It does not establish the sequence
    of a protein in the strains that Isoda et al. used to study sporulation.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - entry
  - location
- assessment_id: state
  area: evidence
  topic: Do the assays in Pugh et al. locate the reaction in sporulating cells?
  outcome: supported
  summary: Activity in a preparation from sporulating cells and enrichment with vacuolar
    hydrolases in vegetative cells answer different questions. The two annotations
    share one paper.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - entry
  - enzyme
  - citations
- assessment_id: panel
  area: evidence
  topic: Does the localization reference identify the green fusion in panel A?
  outcome: supported
  summary: The same paper supports localization of both Sga1 and Sec3. A figure caption
    or other explicit panel assignment is needed to identify the green fusion. This
    comparison gives Sec3 no role in glycogen turnover.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - entry
  - control
  - image
  - citations
- assessment_id: timing
  area: evidence
  topic: Which cells failed to maintain glycogen?
  outcome: supported
  summary: Wang et al. attribute that effect to impaired autophagy. Cells lacking
    Sga1 retained more glycogen very late in stationary phase. The proposed separation
    into two pools remains an interpretation.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - record
  - storage
- assessment_id: route
  area: scope
  topic: Does the catabolism annotation identify glycophagy?
  outcome: supported
  summary: The annotation supplies a process broader than selective degradation of
    glycogen by macroautophagy. The location annotations add no evidence of selectivity.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - entry
  - scope
- assessment_id: site
  area: graph
  topic: Where did cells consume the glycogen that reached the vacuole?
  outcome: unknown
  summary: The microscopy locates glycogen in the vacuole. The whole-cell measurements
    leave open whether that pool was consumed there, preserved or used later elsewhere.
  target_ids:
  - traitmech:000647
  evidence_ids:
  - location
  - storage
  - enzyme
  - prior
findings:
- finding_id: site
  issue_key: autophagic-glycogen-degradation-endogenous-polymer-hydrolysis-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The site of glycogen hydrolysis remains unresolved
  description: The enzyme assays and location annotations concern different cell states
    and compartments. The reported effect on total glycogen does not identify where
    cells hydrolyze the glycogen delivered to a vacuole.
  target_ids:
  - traitmech:000647
  field_paths:
  - causal_graphs
  - discussions#autophagic-glycogen-degradation-assays-and-exemplars
  evidence_ids:
  - record
  - entry
  - enzyme
  - storage
  - image
  - location
  - control
  - scope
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
- research/autophagic_glycogen_degradation-sga1-sources-2026-12-27.json
- research/autophagic_glycogen_degradation-sga1-research-2026-12-27.md
- history/records/autophagic_glycogen_degradation/2026-12-27T130053Z-codex-a83947.yaml
- research/autophagic_glycogen_degradation-comparisons-sources-2026-12-26.json
- research/autophagic_glycogen_degradation-comparisons-research-2026-12-26.md
- data/traits/physiology/autophagy.yaml
- reviews/structured/20261226T195816Z-yeast-glycogen-comparisons/review.yaml
- reviews/structured/20261226T145537Z-vacuole-counts-and-glycogen-loss/review.yaml
- research/autophagic_glycogen_degradation-mechanism-followup-2026-12-18.json
- research/autophagic_glycogen_degradation-mechanism-followup-2026-12-19.json
limitations:
- The two reference proteins are from S288c. They do not establish the exact protein
  sequence of any experimental stock.
- The Wang and Pugh evidence checked here consists of abstracts. Original plots and
  strain tables were outside the check.
- The Lam image lacks its caption. The shared localization annotation cannot resolve
  which panel shows a given protein.
- The observations span several cell states. The site of hydrolysis of glycogen delivered
  by autophagy remains open.
- Two optional priority assertions failed on the original and revised corpus.
tags:
- microbiology
- autophagy
- glycogen
```
