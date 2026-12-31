# What does the trehalose comparison show about free-living cells?

- Review: 20261227T145851Z-free-living-trehalose
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T14:49:32Z
- Finished UTC: 2026-12-27T14:58:51Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Intracellular trehalose contributes to osmotic tolerance in the free-living cells studied. The reported recovery varied across groups. The uptake interpretation remains an inference, and the original 2010 passage still needs independent verification.

## Scope And Provenance

Review the trehalose branch in the habitat overview and the scope of the resolved osmotic question.

Selection: The previous review flagged a historical citation. The 2021 paper also separates stress sensitivity from recovery and distinguishes plant-associated outcomes from free-living growth.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f32aebd11ab29a802124e6a3a71b65b3c4234f6a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000048 | data/traits/ecology/free_living.yaml | maintained | free-living |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000048 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000048 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000048 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000048 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000048 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000048 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000048 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000048 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000048 | The UniProt audit reported no findings for 634 uses. |
| ground nodes | passed | True | traitmech:000048 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000048 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000048 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000048 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000048 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000048 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000048 | The regenerated discussion data are unchanged. |
| validate history | passed | True | traitmech:000048 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000048 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000048 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000048 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000048 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000048 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000048 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000048 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000048 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000048 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000048 | The validator rejected a missing edge reference, an invalid support code and an invalid node type. The candidate passed the guarded writer and the graph, predicate, snippet and anchor checks. |
| source check | passed | True | traitmech:000048 | Twelve passages match the archived articles. The Figure 2 rendering reproduced by hash. The retained thirteenth passage is unchanged from its original commit and still requires independent primary verification. |
| rendered | passed | True | traitmech:000048 | The local HTML includes all 17 nodes, 20 edges and the updated discussion resolution. Pathway links are unchanged. The export contains exactly one revised record. Only its node and edge totals changed in the priority table. |
| taxonomy | passed | True | traitmech:000048 | All 970 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000048 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000048 | All 119 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000048 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000048 | Both versions give the same 20 recommendations for pH and salinity traits. All scores and recommendations are unchanged. Only the free-living node and edge counts changed. Both failures occurred on the same lines in both revisions. |

## Scientific And Domain Assessments

### What can the environmental comparison establish?

scope: supported. Targets: traitmech:000048.

The evidence concerns one bacterial stress response during growth outside a host. It leaves the broader ecological definition and the earlier heme dependence example intact.

### Which sugar and processes appear in the graph?

grounding: supported. Targets: traitmech:000048.

The stated linkage supports the alpha,alpha form. The two process identifiers distinguish formation of the sugar from its movement. The composite pathway node retains the broader survey context.

### Does the evidence concern only the synthesis pathway?

graph: supported. Targets: traitmech:000048.

The independent observation of breakdown links the osmotic response to intracellular trehalose. It complements the comparison of cells with and without the synthesis route. Neither comparison establishes that every free-living organism requires trehalose.

### How should the recovery result be represented?

evidence: supported. Targets: traitmech:000048.

The 2021 paper reports different outcomes across groups. The graph records an association with transport and identifies the inference explicitly. The authors describe the recovery experiment in the text and cite a supplementary image that was outside this review.

### Does the genome survey support the same claim?

consistency: supported. Targets: traitmech:000048.

The survey supports a broader association with stress. Only the experimental comparison directly supports the narrow role in the osmotic response. Neither establishes universal interchangeability of solutes.

### Was the second quotation independently verified?

provenance: concern. Targets: traitmech:000048.

The source identifiers and historical text agree. The original article is still needed to verify the quotation and assess the salt comparison in context.

## Findings

### retained-excerpt: One citation on the trehalose edge still needs verification

minor / open / confirmed; issue key: free-living-trehalose-retained-excerpt.

The inherited 2010 quotation is unchanged and its attribution is traceable to the original commit. Reference 48 in the 2021 paper verifies the citation. A fresh comparison with the original text and its experimental context remains open.

## Recommended Actions And Acceptance Checks

### check-excerpt

Check the inherited passage against the cited article and review its scope on the existing edge.

- Compare the quotation and its attribution with the original passage in DOI 10.1128/AEM.02483-09. Correct or remove any unsupported text.
- Keep the experimental effect limited to the organisms and conditions supported by the source. Preserve the distinction between nutrient dependence and dependence on a host.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/ecology/free_living.yaml; Free-living habitat graph and resolution of kgscan-d5aefedf82bb | supports | The earlier question asks whether trehalose belongs in the osmotic response. The updated resolution explains why biosynthesis, availability of the sugar and transport have different evidence. The two canonical examples and all pathway links remain intact. |
| earlier | reviews/structured/20261226T141303Z-free-living-host-scope/review.yaml; Identity, organism examples and unresolved citation | context_only | The prior review distinguished growth outside a host from metabolic independence and recorded an open check for a quotation in a 2010 paper. |
| ledger | research/free_living-trehalose-sources-2026-12-27.json; Evidence occurrences, source identifiers and historical passage | supports | Twelve current passages refer to two articles. The retained 2010 passage has its own identifier, hash and historical attribution. |
| conditions | DOI:10.1128/mBio.00390-21; Figure 2 on PDF p. 5 and accompanying Results | supports | The authors report reduced viability under ionic and nonionic osmotic stress. The comparison with alkaline and oxidative stress limits the scope of that result. Figure 2 does not show recovery with external trehalose. |
| pool | DOI:10.1128/mBio.00390-21; Results, section s2.3, text referring to Figures S4 and S5A | supports | Cells in which the sugar was broken down failed to accumulate trehalose. The study reports a free-living stress phenotype similar to that of cells lacking synthesis. The two observations link protection to the intracellular pool. |
| recovery | DOI:10.1128/mBio.00390-21; Results, PDF p. 7 and section s2.3 of the XML | supports | With trehalose available outside the cell, the group lacking OtsA approached wild-type tolerance. Neither of the groups lacking otsCB improved. The authors infer transport. The free-living comparison is distinct from the host-associated endpoint in Figure 3. |
| niches | DOI:10.1371/journal.pone.0287947; Paracoccus genome comparison, including section sec006 | supports | The survey identifies genes associated with trehalose production or transport and compares compatible solutes across genomes. This does not show whether one solute substitutes for another in the cells of the 2021 study. |
| chemistry | ChEBI release 254; CHEBI:16551 and CHEBI:27082 | supports | The alpha configuration of both anomeric carbons matches the linkage specified in the introduction of the 2021 article. |
| processes | Gene Ontology release 2026-07-26; GO:0005992, GO:0015771, GO:0006970 and GO:0006950 | supports | The source gives separate names for synthesis and transport. The transport term covers movement into or out of cells and does not assert how uptake was measured. |
| pathway | conf/pathway_context_links.yaml; Free-living record, MetaCyc:TRESYN-PWY | supports | The existing E. coli cross-reference illustrates synthesis in a different species. It does not establish uptake in B. diazoefficiens. |
| retained | history/records/free_living/2026-08-31T204506Z-claude-code-ca81b1.yaml; Original edge curation on 2026-08-31 and its commit 5d7ef4b88b04891b5421c25985eb6a45b22e5d75 | context_only | The original curator reported a check of both papers. The text of the salt comparison attributed to Sugawara et al. is unchanged. This historical evidence establishes attribution only. |
| reference | DOI:10.1128/mBio.00390-21; Reference B48 and the two paragraphs citing it | context_only | The cited DOI 10.1128/AEM.02483-09, PMID 20023090 and PMC2820964 refer to the same article. The five mentions do not supply the original salt experiment or its quotation. |
| search | Local literature catalog and retained source objects; 2010 DOI, PMID, PMCID, title, authors and excerpt | context_only | The screen included ignored paths, 2,336 catalog entries and 7,400 objects checked by hash. Nine matches included the later bibliography, other studies and PMID 28209641. No original 2010 article was identified among the matches. Uncached objects, incomplete format coverage, size limits and image-only text limit this search. |
| supplement | Local catalog and archive directory search; DOI 10.1128/mBio.00390-21.6 and mBio.00390-21-sf005.pdf | context_only | The XML identifies Figure S5. An additional search of 2,341 catalog entries, 7,400 previously verified filenames and 4,589 member names in 274 ZIP containers found no matching locator. This check included ignored files and could miss files with generic names. The recovery comparison rests on the article text. |

## Limits And Additional Notes

- The 2010 paper is cited in the 2021 article. Its original passage remains independently unverified in this review.
- The 2021 text describes the free-living recovery comparison. The image of supplemental Figure S5A was not inspected.
- The pattern supports an inference of uptake. The cited comparison does not measure transport rates.
- The environmental survey cannot establish functional equivalence of compatible solutes.
- Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T145851Z-free-living-trehalose
kind: record
repository: CultureBotAI/TraitMech
title: What does the trehalose comparison show about free-living cells?
started_at: '2026-12-27T14:49:32Z'
finished_at: '2026-12-27T14:58:51Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the revised graph with the archived articles,
    inspected Figure 2 visually and traced the historical excerpt through the original
    commit.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Intracellular trehalose contributes to osmotic tolerance in the free-living
  cells studied. The reported recovery varied across groups. The uptake interpretation
  remains an inference, and the original 2010 passage still needs independent verification.
scope:
  description: Review the trehalose branch in the habitat overview and the scope of
    the resolved osmotic question.
  selection: The previous review flagged a historical citation. The 2021 paper also
    separates stress sensitivity from recovery and distinguishes plant-associated
    outcomes from free-living growth.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000048
  exclusions:
  - target: The other habitat examples, primary inspection of the 2010 article and
      the supplemental image for Figure S5A
    reason: The ecological examples retain the previous assessment. The local sources
      support the 2021 article text and Figure 2. The two other originals remain outside
      the verified material.
source:
  git_revision: f32aebd11ab29a802124e6a3a71b65b3c4234f6a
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
    sha256: c750a9400a6487d4812f1fcda2e29bc9a2c757a0eaf014434cf74738df9acd0c
    role: context
  - path: app/discussions/data.js
    sha256: dae8d8ba75eb02c5620d164d677d28018957f7ba5220d899019d43c12e8a07a8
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
  - path: dashboard/index.html
    sha256: 389ac8f8f776e66a44ea15d13ff4b9b0429ee6a5907dc5e2035c18cf4b4efb66
    role: context
  - path: data/traits/ecology/free_living.yaml
    sha256: e6488b062c1d70e771313093547bb56286bae3e74ec46a8ea2bb3a92b32a6af2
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
  - path: history/records/free_living/2026-08-31T204506Z-claude-code-ca81b1.yaml
    sha256: 0c2d8296d829bf97b806e44163c6138eac07431dbedc34e99a70bcbb191c7fe4
    role: context
  - path: history/records/free_living/2026-12-26T140717Z-codex-3cdddc.yaml
    sha256: e771f993be6d7edb573a7dca04942c147c6f66bf1fb4d1ae27d38845b9d3b232
    role: context
  - path: history/records/free_living/2026-12-27T145211Z-codex-099f82.yaml
    sha256: 552549ef13f99769eae7943e892939714b51d6cdcf34b98418b1369a647b047c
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
    sha256: cd4a877cc651d69f99edc04d2a8d0cecd167f6afcb3a2ac4a993292070fe9a68
    role: context
  - path: pages/category/ecology.html
    sha256: 83bc133e6550747f78038eef3d9f81a08e5bf39f875e46813fde51f52383b1b1
    role: context
  - path: pages/category/environment.html
    sha256: 12d29fa533729344a957d8ba30f811bf13b891fd1fc5bd5d0925064a644ec1ca
    role: context
  - path: pages/category/genomics.html
    sha256: 0af73e41356209851c23583daaa2ec24623346d7c5524f477427dc807ec5c2a2
    role: context
  - path: pages/category/metabolism.html
    sha256: c573046f9c8a9e796d957667dc59cf186481247d575c3e1b47c4ad46b767e6d7
    role: context
  - path: pages/category/morphology.html
    sha256: b89e565db932d4e3c8e88ecaa750b6ea943dbdd21a94c210b01dfa4f84845dd6
    role: context
  - path: pages/category/observation.html
    sha256: ecc64c77dd6235ab8f706a96ac46f7c60822919a821eb16bbb51b57c908bbe53
    role: context
  - path: pages/category/other.html
    sha256: c70ccc2785a47844e105c3f561449514d5f0d0ced595e18b2b2a7e161340164b
    role: context
  - path: pages/category/physiology.html
    sha256: 3aa010542966a19261d6749eca6dc5b255a63b5ec31402423359622dd861a8f5
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 67115ea3b31bbde093b5a8423daa45d4a4689dac29b90f77e128a5ec4c9ee24e
    role: context
  - path: pages/category/upper.html
    sha256: f64d791e370d9f6a6594a640c0bcf1889da8a9fcb08aede0bc90f65397b85204
    role: context
  - path: pages/data/traits.json
    sha256: 552025902e4ff8bd8c5910125c46bc12e0b907597de753b33079ab34ea24e7d9
    role: context
  - path: pages/graph.html
    sha256: 89e88b8c0f652f342b7fa602fa1836674dd42268c3d30825cf282192ad4c54a3
    role: context
  - path: pages/index.html
    sha256: dd684c7e9143cca33bc7fbd8f86013cb9d0aa7007b92c41cddf2b80273541c63
    role: context
  - path: pages/map.html
    sha256: 678793550adecb3cc41a26369983b4aa5b8c0eb0b5c1e17ccf7194f5fbedbf0e
    role: context
  - path: pages/sequence-map.html
    sha256: e7195e89ef1b8e71532e2374b50a1cdd7d74b9b5a94ca8e5f371de3087e7e282
    role: context
  - path: pages/traits/ecology/free_living.html
    sha256: 32ddfc58b19efaa21ad7ab726b6e1f2f27dc7c9979dfad3b8cd8f29ed61b8e33
    role: context
  - path: pages/umap.html
    sha256: 9c3cbc1306ee06fd32fc74d73708a91fe42f99cc77a3725e7794291bf8c83619
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3c29b45b3b2de1a6cedd95a5d4a9bfe515af977215ee5ac6b85760edf77279c9
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d1e6d3da06de78232060154b1122c9b9afea2154e49944b7c3e137261f0a80a5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: aba731099f3ccdf34fd436fe9c50e90295747716f5c4e65d0883b55118d76af7
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 6935ef3ed283a8cdd794afde4ab68485146687cf04d2e88ab737712f7a87662c
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1b7932183e55ce4f4301953b1eb84f1f9af70bb5b3b812271f194f31731d94e8
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 4d91deddcd11aff99c77875d1a09663e8cea610a8ea68f09717d04fc02838107
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cdbdac89d25ed7ed92c5c5c4122a60437895d34ef63b0ee56752e8f08d140e0a
    role: context
  - path: research/free_living-habitat-research-2026-12-26.md
    sha256: ee96a881a75a728a7007f8761a92202902b12510ea813c8bb5c1526621b3b6e4
    role: context
  - path: research/free_living-habitat-sources-2026-12-26.json
    sha256: 707ee4cc198b8d59789b97ecdb8359ee3470190d3c2594072c23aef846ae68aa
    role: context
  - path: research/free_living-trehalose-research-2026-12-27.md
    sha256: b8106df407a3bf12b734bacd015a7822ae70577663597aea1312b069e49205ec
    role: context
  - path: research/free_living-trehalose-sources-2026-12-27.json
    sha256: 7b7e82983715937c631510bc12463561f05748af1827ebd3078121753a73a9f5
    role: context
  - path: research/osmotic_tolerance-causal-sources-2026-12-16.json
    sha256: 613132ac1c6901fbb5d97c3147a8a98768e1649998395a4691f8313057371aa7
    role: context
  - path: reviews/structured/20261226T141303Z-free-living-host-scope/review.md
    sha256: 53773f56b93600b1e849dc9ca5c61645d3d1be3c838cc2c1883c663b2bea85f4
    role: context
  - path: reviews/structured/20261226T141303Z-free-living-host-scope/review.yaml
    sha256: fc88f801b8613c3c11ea5e73782e75f2ba97b2391eb7ae70239b745efb35a3ed
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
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
  - path: scripts/check_pathway_links.py
    sha256: 208abc567fe7036a181eea579ae0e4c686949af2c7f11f09547111791cf5ad4a
    role: context
  - path: scripts/connect_free_living_trehalose_osmotic.py
    sha256: 7b39fbf6fdae76a319dd88115888ac66137c1cbc5e798d1aaaaa35692df26252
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
  target_id: traitmech:000048
  path: data/traits/ecology/free_living.yaml
  label: free-living
  ownership_note: Review the osmotic response in free-living cells. Separate endogenous
    synthesis, transport inference and intracellular protection. Preserve the historical
    source attribution.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 634 uses.
  target_ids:
  - traitmech:000048
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The regenerated discussion data are unchanged.
  target_ids:
  - traitmech:000048
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000048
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
  - traitmech:000048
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
  - traitmech:000048
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000048
  command: just validate data/traits/ecology/free_living.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000048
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
  - traitmech:000048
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
  - traitmech:000048
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000048
  command: just validate-strict data/traits/ecology/free_living.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000048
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
  - traitmech:000048
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The validator rejected a missing edge reference, an invalid support code
    and an invalid node type. The candidate passed the guarded writer and the graph,
    predicate, snippet and anchor checks.
  target_ids:
  - traitmech:000048
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Twelve passages match the archived articles. The Figure 2 rendering reproduced
    by hash. The retained thirteenth passage is unchanged from its original commit
    and still requires independent primary verification.
  target_ids:
  - traitmech:000048
  command: Compare the XML and PDF, inspect Figure 2 and distinguish the 2010 reference
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The local HTML includes all 17 nodes, 20 edges and the updated discussion
    resolution. Pathway links are unchanged. The export contains exactly one revised
    record. Only its node and edge totals changed in the priority table.
  target_ids:
  - traitmech:000048
  command: Compare the HTML and exported data with the validated record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 970 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000048
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000048
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 119 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000048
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
  - traitmech:000048
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All scores and recommendations are unchanged. Only the free-living node and edge
    counts changed. Both failures occurred on the same lines in both revisions.
  target_ids:
  - traitmech:000048
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/ecology/free_living.yaml
  locator: Free-living habitat graph and resolution of kgscan-d5aefedf82bb
  accessed_at: '2026-12-27T14:58:51Z'
  support: supports
  summary: The earlier question asks whether trehalose belongs in the osmotic response.
    The updated resolution explains why biosynthesis, availability of the sugar and
    transport have different evidence. The two canonical examples and all pathway
    links remain intact.
  snapshot_sha256: e6488b062c1d70e771313093547bb56286bae3e74ec46a8ea2bb3a92b32a6af2
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261226T141303Z-free-living-host-scope/review.yaml
  locator: Identity, organism examples and unresolved citation
  accessed_at: '2026-12-27T14:58:51Z'
  support: context_only
  summary: The prior review distinguished growth outside a host from metabolic independence
    and recorded an open check for a quotation in a 2010 paper.
  snapshot_sha256: fc88f801b8613c3c11ea5e73782e75f2ba97b2391eb7ae70239b745efb35a3ed
- evidence_id: ledger
  kind: record_content
  reference: research/free_living-trehalose-sources-2026-12-27.json
  locator: Evidence occurrences, source identifiers and historical passage
  accessed_at: '2026-12-27T14:58:51Z'
  support: supports
  summary: Twelve current passages refer to two articles. The retained 2010 passage
    has its own identifier, hash and historical attribution.
  snapshot_sha256: 7b7e82983715937c631510bc12463561f05748af1827ebd3078121753a73a9f5
- evidence_id: conditions
  kind: primary_source
  reference: DOI:10.1128/mBio.00390-21
  locator: Figure 2 on PDF p. 5 and accompanying Results
  accessed_at: '2026-12-27T14:58:51Z'
  support: supports
  summary: The authors report reduced viability under ionic and nonionic osmotic stress.
    The comparison with alkaline and oxidative stress limits the scope of that result.
    Figure 2 does not show recovery with external trehalose.
  snapshot_sha256: 22805b6d5ea1e2629f324840d949508642fe39c060ae5a0e5ab197bf494e0236
- evidence_id: pool
  kind: primary_source
  reference: DOI:10.1128/mBio.00390-21
  locator: Results, section s2.3, text referring to Figures S4 and S5A
  accessed_at: '2026-12-27T14:58:51Z'
  support: supports
  summary: Cells in which the sugar was broken down failed to accumulate trehalose.
    The study reports a free-living stress phenotype similar to that of cells lacking
    synthesis. The two observations link protection to the intracellular pool.
  snapshot_sha256: aee2f8c4b7cfe0078e486489d31f83620de096561bb21c4821f4d96295d0a653
- evidence_id: recovery
  kind: primary_source
  reference: DOI:10.1128/mBio.00390-21
  locator: Results, PDF p. 7 and section s2.3 of the XML
  accessed_at: '2026-12-27T14:58:51Z'
  support: supports
  summary: With trehalose available outside the cell, the group lacking OtsA approached
    wild-type tolerance. Neither of the groups lacking otsCB improved. The authors
    infer transport. The free-living comparison is distinct from the host-associated
    endpoint in Figure 3.
  snapshot_sha256: aee2f8c4b7cfe0078e486489d31f83620de096561bb21c4821f4d96295d0a653
- evidence_id: niches
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0287947
  locator: Paracoccus genome comparison, including section sec006
  accessed_at: '2026-12-27T14:58:51Z'
  support: supports
  summary: The survey identifies genes associated with trehalose production or transport
    and compares compatible solutes across genomes. This does not show whether one
    solute substitutes for another in the cells of the 2021 study.
  snapshot_sha256: da95c030eac759a87d2877c204556401717e57cee3b056400b0cfe6f0b961533
- evidence_id: chemistry
  kind: authority
  reference: ChEBI release 254
  locator: CHEBI:16551 and CHEBI:27082
  accessed_at: '2026-12-27T14:58:51Z'
  support: supports
  summary: The alpha configuration of both anomeric carbons matches the linkage specified
    in the introduction of the 2021 article.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: processes
  kind: authority
  reference: Gene Ontology release 2026-07-26
  locator: GO:0005992, GO:0015771, GO:0006970 and GO:0006950
  accessed_at: '2026-12-27T14:58:51Z'
  support: supports
  summary: The source gives separate names for synthesis and transport. The transport
    term covers movement into or out of cells and does not assert how uptake was measured.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: pathway
  kind: record_content
  reference: conf/pathway_context_links.yaml
  locator: Free-living record, MetaCyc:TRESYN-PWY
  accessed_at: '2026-12-27T14:58:51Z'
  support: supports
  summary: The existing E. coli cross-reference illustrates synthesis in a different
    species. It does not establish uptake in B. diazoefficiens.
  snapshot_sha256: a2e6c31765f8fffb5a0992d5878de99b4550e76046e01d8e1011f46762145393
- evidence_id: retained
  kind: record_content
  reference: history/records/free_living/2026-08-31T204506Z-claude-code-ca81b1.yaml
  locator: Original edge curation on 2026-08-31 and its commit 5d7ef4b88b04891b5421c25985eb6a45b22e5d75
  accessed_at: '2026-12-27T14:58:51Z'
  support: context_only
  summary: The original curator reported a check of both papers. The text of the salt
    comparison attributed to Sugawara et al. is unchanged. This historical evidence
    establishes attribution only.
  snapshot_sha256: 0c2d8296d829bf97b806e44163c6138eac07431dbedc34e99a70bcbb191c7fe4
- evidence_id: reference
  kind: primary_source
  reference: DOI:10.1128/mBio.00390-21
  locator: Reference B48 and the two paragraphs citing it
  accessed_at: '2026-12-27T14:58:51Z'
  support: context_only
  summary: The cited DOI 10.1128/AEM.02483-09, PMID 20023090 and PMC2820964 refer
    to the same article. The five mentions do not supply the original salt experiment
    or its quotation.
  snapshot_sha256: aee2f8c4b7cfe0078e486489d31f83620de096561bb21c4821f4d96295d0a653
- evidence_id: search
  kind: search
  reference: Local literature catalog and retained source objects
  locator: 2010 DOI, PMID, PMCID, title, authors and excerpt
  accessed_at: '2026-12-27T14:58:51Z'
  support: context_only
  summary: The screen included ignored paths, 2,336 catalog entries and 7,400 objects
    checked by hash. Nine matches included the later bibliography, other studies and
    PMID 28209641. No original 2010 article was identified among the matches. Uncached
    objects, incomplete format coverage, size limits and image-only text limit this
    search.
  snapshot_sha256: 44b97f1174081618fd951cc1b61751cfeda5db7bb0537802069e92f6b4ba53eb
  search_scope: Checked local catalog metadata and available archived text for the
    2010 title, authors, identifiers and wording. Included ignored source paths, PDF
    text and selected archive members. No retrieval or registration.
- evidence_id: supplement
  kind: search
  reference: Local catalog and archive directory search
  locator: DOI 10.1128/mBio.00390-21.6 and mBio.00390-21-sf005.pdf
  accessed_at: '2026-12-27T14:58:51Z'
  support: context_only
  summary: The XML identifies Figure S5. An additional search of 2,341 catalog entries,
    7,400 previously verified filenames and 4,589 member names in 274 ZIP containers
    found no matching locator. This check included ignored files and could miss files
    with generic names. The recovery comparison rests on the article text.
  snapshot_sha256: 82ba0b0be1101a04a955cd23f789ea34fd408ba93a788bd5e1530abfc621d0b0
  search_scope: Checked identifiers and names in local catalog metadata, cached object
    filenames and ZIP directories. Included ignored source paths in the retained inventory.
    Generic filenames and uncached records limit this check.
assessments:
- assessment_id: scope
  area: scope
  topic: What can the environmental comparison establish?
  outcome: supported
  summary: The evidence concerns one bacterial stress response during growth outside
    a host. It leaves the broader ecological definition and the earlier heme dependence
    example intact.
  target_ids:
  - traitmech:000048
  evidence_ids:
  - earlier
  - record
  - conditions
  - niches
- assessment_id: chemistry
  area: grounding
  topic: Which sugar and processes appear in the graph?
  outcome: supported
  summary: The stated linkage supports the alpha,alpha form. The two process identifiers
    distinguish formation of the sugar from its movement. The composite pathway node
    retains the broader survey context.
  target_ids:
  - traitmech:000048
  evidence_ids:
  - processes
  - chemistry
  - pathway
  - ledger
- assessment_id: pool
  area: graph
  topic: Does the evidence concern only the synthesis pathway?
  outcome: supported
  summary: The independent observation of breakdown links the osmotic response to
    intracellular trehalose. It complements the comparison of cells with and without
    the synthesis route. Neither comparison establishes that every free-living organism
    requires trehalose.
  target_ids:
  - traitmech:000048
  evidence_ids:
  - pool
  - conditions
  - record
- assessment_id: transport
  area: evidence
  topic: How should the recovery result be represented?
  outcome: supported
  summary: The 2021 paper reports different outcomes across groups. The graph records
    an association with transport and identifies the inference explicitly. The authors
    describe the recovery experiment in the text and cite a supplementary image that
    was outside this review.
  target_ids:
  - traitmech:000048
  evidence_ids:
  - recovery
  - supplement
  - conditions
- assessment_id: survey
  area: consistency
  topic: Does the genome survey support the same claim?
  outcome: supported
  summary: The survey supports a broader association with stress. Only the experimental
    comparison directly supports the narrow role in the osmotic response. Neither
    establishes universal interchangeability of solutes.
  target_ids:
  - traitmech:000048
  evidence_ids:
  - niches
  - record
  - recovery
- assessment_id: historical
  area: provenance
  topic: Was the second quotation independently verified?
  outcome: concern
  summary: The source identifiers and historical text agree. The original article
    is still needed to verify the quotation and assess the salt comparison in context.
  target_ids:
  - traitmech:000048
  evidence_ids:
  - retained
  - reference
  - search
  - ledger
findings:
- finding_id: retained-excerpt
  issue_key: free-living-trehalose-retained-excerpt
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: One citation on the trehalose edge still needs verification
  description: The inherited 2010 quotation is unchanged and its attribution is traceable
    to the original commit. Reference 48 in the 2021 paper verifies the citation.
    A fresh comparison with the original text and its experimental context remains
    open.
  target_ids:
  - traitmech:000048
  field_paths:
  - causal_graphs#free_living_environmental_habitat
  evidence_ids:
  - reference
  - search
  - retained
  - ledger
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/ecology/free_living.yaml
    role: authoritative trait record
actions:
- action_id: check-excerpt
  description: Check the inherited passage against the cited article and review its
    scope on the existing edge.
  finding_ids:
  - retained-excerpt
  target_ids:
  - traitmech:000048
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/ecology/free_living.yaml
    role: authoritative trait record
  acceptance_checks:
  - Compare the quotation and its attribution with the original passage in DOI 10.1128/AEM.02483-09.
    Correct or remove any unsupported text.
  - Keep the experimental effect limited to the organisms and conditions supported
    by the source. Preserve the distinction between nutrient dependence and dependence
    on a host.
links:
- research/free_living-trehalose-sources-2026-12-27.json
- research/free_living-trehalose-research-2026-12-27.md
- history/records/free_living/2026-12-27T145211Z-codex-099f82.yaml
- history/records/free_living/2026-08-31T204506Z-claude-code-ca81b1.yaml
- research/free_living-habitat-sources-2026-12-26.json
- research/osmotic_tolerance-causal-sources-2026-12-16.json
- reviews/structured/20261226T141303Z-free-living-host-scope/review.yaml
limitations:
- The 2010 paper is cited in the 2021 article. Its original passage remains independently
  unverified in this review.
- The 2021 text describes the free-living recovery comparison. The image of supplemental
  Figure S5A was not inspected.
- The pattern supports an inference of uptake. The cited comparison does not measure
  transport rates.
- The environmental survey cannot establish functional equivalence of compatible solutes.
- Two optional priority assertions failed on both revisions.
tags:
- microbiology
- ecology
- trehalose
- osmotic-stress
```
