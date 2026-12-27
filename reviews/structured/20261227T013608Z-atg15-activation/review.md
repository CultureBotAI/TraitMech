# How do Pep4 and Prb1 affect Atg15 activity in yeast?

- Review: 20261227T013608Z-atg15-activation
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T01:28:07Z
- Finished UTC: 2026-12-27T01:36:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate single-mutant comparisons support both protease dependencies. Atg15 processing promotes lipase activity. The graph leaves the specific activating cut and the fate of individual cargos open.

## Scope And Provenance

Read the entire autophagy record and reviewed the seven nodes and seven edges of its yeast graph. Fresh source verification focused on the new activation branch and its two reference proteins. Retained the prior review for the whole-cell exemplar and unchanged evidence.

Selection: The original graph began with active Atg15. Its primary study includes activity measurements and processing controls that address how the enzyme acquires that activity.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9d568ea883c5551d35ae0c61a96876755c6a2b6e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000638 | data/traits/physiology/autophagy.yaml | maintained | autophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000638 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000638 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000638 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000638 | The maintained UniProt audit checked the merged inventory with 616 uses and no findings. An independent local comparison to the archived response verified all three proteins in this graph. |
| ground nodes | passed | True | traitmech:000638 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000638 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000638 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000638 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000638 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000638 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000638 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000638 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000638 | All 362 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000638 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000638 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000638 | The structural canonical example audit passed with live resolution disabled. The single canonical yeast example remains unchanged. |
| discussion and provenance tests | passed | True | traitmech:000638 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000638 | The candidate passed strict, snippet, grounding, taxon coverage, discussion and graph checks. All seven nodes are connected. The earlier four nodes and three edges remain intact. |
| source check | passed | True | traitmech:000638 | Compared seven excerpts with primary XML, matched eleven strains to the panels in Table S1 and cross-checked the relevant entries in Table S2. Verified protein accessions and versions, gene symbols, ordered loci, reference proteome, sequence checksums and ontology terms in the archived responses. |
| product comparison | passed | True | traitmech:000638 | Verified the page, data projection, discussion entry, exactness report and graph reports. The label-only residual list gained two vacuolar proteases. Changes to the priority table were confined to autophagy. |
| qc | passed | True | traitmech:000638 | Full offline QC passed. The source audit retained two earlier licensing warnings. |
| committed inputs | passed | True | traitmech:000638 | The 115 recorded inputs matched their Git blobs. |
| local proteins | passed | True | traitmech:000638 | Used the maintained resolver on the three native UniProtKB records archived together on 14 December 2026. Reproduced the previous Atg15 row. Only the two expected protease rows were added. No live request was made. |
| Corpus priority tests | failed | False | traitmech:000638 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000638 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. The autophagy action moved from CURATE_ROOT_WITH_SUBTYPES to CURATE_ROOT. |

## Scientific And Domain Assessments

### Which part of autophagy is represented?

identity: supported. Targets: traitmech:000638.

The record covers intracellular degradation through lysosomes or vacuoles. The graph represents the late opening of autophagic bodies in yeast. Its independent YPH499 example, hierarchy and definition retain their previous scope.

### Can the effects of Pep4 and Prb1 be distinguished?

graph: supported. Targets: traitmech:000638.

Each single mutant loses detectable lipase activity against the wild type. That supports two distinct positive effects on the measured activity. Neither edge assigns direct cleavage.

### What did the authors call WT in Figure 2B?

consistency: supported. Targets: traitmech:000638.

The panel label differs from the caption and strain table. The comparator SMY476 carries tagged Atg15 in a background lacking chromosomal ATG15 and APE1. The genetic evidence for the two separate dependencies comes from Figure 1F.

### Is the activation step supported?

graph: supported. Targets: traitmech:000638.

The persistent mobility difference, several processed species, membrane localization and loss of lipase activity together support the authors’ maturation model. These observations do not establish which species is active. The graph names Atg15 as the input and assigns a positive effect of processing on its phospholipase activity.

### Which proteins do the accessions identify?

grounding: supported. Targets: traitmech:000638.

P07267, P09232 and P25641 are reviewed S288c references for PEP4, PRB1 and ATG15. The experimental stocks derive from X2180-1B. The first two protein names retain explicit label-only status because a domain and a broad subtilisin family do not identify the corresponding whole proteins. The existing Atg15 family identity remains valid.

### What happens after the membrane opens?

scope: supported. Targets: traitmech:000638.

The existing graph distinguishes autophagic body disruption from subsequent digestion. Proteinase accessibility and the lipid assay cannot identify the fate of a carbohydrate such as glycogen. The cargo-specific child record remains separate.

### Can each new assertion be located?

provenance: supported. Targets: traitmech:000638.

The source inventory binds each new excerpt to the archived article. It also records the panel assignments, original reference protein metadata and limits of the new reading. The earlier review remains available for the three unchanged edges.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/autophagy.yaml; Autophagy and Atg15 activity | supports | Seven nodes separate protein requirements, maturation, phospholipid hydrolysis, membrane breakdown and the trait. |
| prior | reviews/structured/20261214T030817Z-autophagy-atg15-membrane-disassembly/review.yaml; Whole record, previous mechanism and YPH499 phenotype | context_only | The prior review checked the original isolated-body comparison and the independent evidence for the yeast phenotype. |
| lipase | doi:10.1083/jcb.202306120; Figures 1C, E and F and S1E | supports | Lanes 2–4 in Figure 1F show hydrolysis products in the wild type. Lanes 5–7 lack Prb1, 8–10 lack Pep4 and 11–13 lack both. The study reports no detectable lipase activity in those groups. Figure S1E shows the vacuolar marker for these comparisons. |
| mobility | doi:10.1083/jcb.202306120; Figure 2B, Figure S2D and their captions | supports | The control lanes carry a WT label. Both captions describe an atg15 deletion strain expressing the tagged protein. An apparent mass difference persists after removal of glycans. |
| targeting | doi:10.1083/jcb.202306120; Figures 2D–G, 3 and S2G | supports | The targeted luminal region supports activity in the presence of both proteases. In the double mutant the assay yields no detectable products. Figure 3 shows rings of tagged material around bodies in a separate double mutant. |
| forms | doi:10.1083/jcb.202306120; Results, Figures 4F and 5A–B | supports | The authors report multiple processed forms in the active preparation. Their comparison with the inactive variant supports a requirement for the catalytic activity of Atg15. |
| strains | source:autoph-kagohashi2023:table-s1; Table S1, rows 3, 4, 8, 9, 21, 26, 35, 38, 40, 41 and 46 | supports | MMY110, ScYO517 and SMY311 supply the three protease comparisons with X2180-1B. The Figure 2B strains SMY476 and SMY485 also lack APE1. KYY147 and KYY185 are separate strains. |
| constructs | source:autoph-kagohashi2023:table-s2; Table S2, rows 4, 6, 8 and 9 | supports | The table distinguishes full length, tagged full length, and tagged and untagged versions of the targeted luminal region. This distinction matters for comparing localization with activity. |
| yeast | source:uniprot:atg15-pep4-prb1-reference-proteins-20261214; referenceproteins | supports | Three reviewed S288c entries. Verified primary accessions, versions, protein names, gene symbols and loci, sequence checksums, proteome, taxon and InterPro references against the archived response. |
| domain | source:interpro:IPR033819-json; IPR033819 | supports | Saccharopepsin domain. This entry does not identify a whole Pep4 protein. |
| family | source:interpro:IPR050131-json; IPR050131 | supports | Subtilisin-like serine protease family. This term is broader than Prb1. |
| processing | source:ols:GO0016485-json; GO0016485 | supports | Protein processing. The definition specifies maturation by peptide bond cleavage. |
| function | source:ols:GO0004620-json; GO0004620 | supports | Glycerophospholipase activity. Retained the existing molecular function. |
| lipasefamily | source:interpro:IPR050805-json; IPR050805 | supports | Whole Atg15 lipase family. Retained the existing identity. |
| relations | RO; RO:0004032, RO:0002264, RO:0002213 and RO:0002233 | supports | The first relation links a material entity to a process with a positive effect. The other two edges describe regulation between processes and the input to processing. |

## Limits And Additional Notes

- One 2023 yeast study supports the new causal assertions. Its text, PDF and two workbooks describe the same experiments. The review did not reopen the underlying source data, videos or primer list.
- The UniProtKB entries document S288c reference proteins on the recorded retrieval date. The study used X2180-1B and derivatives. Sequence identity of the stocks and constructs remains unverified.
- The new edges distinguish single-mutant effects on lipase activity from the interpretation that processing activates Atg15. The identity of a direct protease, cleavage sites, processing order and the contribution of individual active forms remain open.
- The study tests access to cargo. It does not measure the fate of a particular carbohydrate after membrane opening.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T013608Z-atg15-activation
kind: record
repository: CultureBotAI/TraitMech
title: How do Pep4 and Prb1 affect Atg15 activity in yeast?
started_at: '2026-12-27T01:28:07Z'
finished_at: '2026-12-27T01:36:08Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the archived text, figures, workbooks, protein
    metadata and graph projection. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Separate single-mutant comparisons support both protease dependencies. Atg15
  processing promotes lipase activity. The graph leaves the specific activating cut
  and the fate of individual cargos open.
scope:
  description: Read the entire autophagy record and reviewed the seven nodes and seven
    edges of its yeast graph. Fresh source verification focused on the new activation
    branch and its two reference proteins. Retained the prior review for the whole-cell
    exemplar and unchanged evidence.
  selection: The original graph began with active Atg15. Its primary study includes
    activity measurements and processing controls that address how the enzyme acquires
    that activity.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000638
  exclusions:
  - target: New acquisition of earlier sources and unrelated cargo routes
    reason: Local review of the Atg15 branch. The record retains the access limits
      of its earlier evidence.
source:
  git_revision: 9d568ea883c5551d35ae0c61a96876755c6a2b6e
  state: git_commit
  inputs:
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
    sha256: 44dcc1f12120a418c015a92ce03e4e41921454c2671a8e570767cb805f76aff6
    role: context
  - path: app/dashboard/priority.html
    sha256: 57cab755e5886856957cd62374a2da6af6e1bca4f8704319051d9897b0d3b82e
    role: context
  - path: app/dashboard/priority.json
    sha256: e98ceeef1c215621e4a1d78060c38d91e9587fba922bcf7d19140fafab37bce7
    role: context
  - path: app/discussions/data.js
    sha256: ad0cdd8efa643e66e2723e3a4cfd01fd4b41fa67ad3b87ed0d077d7bf337d2cf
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
    sha256: e1da4e143a30b8ac70360b93b0b052ee1f123a110d60ee36158342a6eeb61923
    role: context
  - path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    sha256: 5743b605b8a18281d73ba1bfe4d31ea6a75ef3df1a9e44ee85a7bc7494dfca3b
    role: context
  - path: data/traits/physiology/autophagy.yaml
    sha256: 992360cec95d55addee7e70aec3b4c30745dda5b39e4586fd6c891c9e0c6fba7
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
  - path: history/records/autophagy/2026-10-06T090606Z-codex-00941a.yaml
    sha256: 71a11e453da5e67fbcd335cc6a79f498d394cccc6a230e86e62abfc749ca3138
    role: context
  - path: history/records/autophagy/2026-10-06T133812Z-codex-a9b1dc.yaml
    sha256: 080914fc91767fd96e3b07f149b763842e0a4b58272f9463fb01df683793e212
    role: context
  - path: history/records/autophagy/2026-12-14T024402Z-codex-48dfe4.yaml
    sha256: 7891f4daa52a501256e2a4a74d07ad2aaf74ffa8fa4fd276e5a95ca1b366037e
    role: context
  - path: history/records/autophagy/2026-12-27T012949Z-codex-9ec616.yaml
    sha256: 7d94e38559b27b30d62939238cf648ee4316f607e5724bb8bbb8f9fc3961cf69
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
    sha256: 3a3a8fe6937290838a78ca9f475800ecdd098d0a1ec112ae77669e59c490b7a3
    role: context
  - path: pages/category/ecology.html
    sha256: d649c76f9b22596c5655082a3787fe1cd743c9bff0746857135c2c98d84e60d9
    role: context
  - path: pages/category/environment.html
    sha256: e5798df7c5e8681c60303d930dafc3e3948b55f8ccc50e9b9541473aed679ca0
    role: context
  - path: pages/category/genomics.html
    sha256: cf8165c1a0535032f353710a142ab5085ec04a9ecbb6426417f9318cb15b75e6
    role: context
  - path: pages/category/metabolism.html
    sha256: f70d826f80a9fa42b335004ff5529f89b3eaa269faa2e8ba144c56d83d498c4b
    role: context
  - path: pages/category/morphology.html
    sha256: e193678068dd1a0576e8789e08c3a9fa392fcc35e60c986e1c975d30a8928542
    role: context
  - path: pages/category/observation.html
    sha256: 608f2a4e6ffc9dd8057069fd8fdeea8c7e25133a79b670e21124f1e419249a2b
    role: context
  - path: pages/category/other.html
    sha256: b82c53afe7331a2b10562e978b95497d2ac92d9107c86ca8ea7b5a722ae29ba8
    role: context
  - path: pages/category/physiology.html
    sha256: 39bfe6b90a471b18751c2d113e9bac906ed2872ad359b0d1fb44c0e1fa9a287b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: d772b0a740961290d6f274a3c07e6c615f9d9059dcb9a0aae0abadd2ec8d6f25
    role: context
  - path: pages/category/upper.html
    sha256: 6ea9136efaea2567a6a9b74820549f3b9875f7f07589f695f05d06e02ccd545f
    role: context
  - path: pages/data/traits.json
    sha256: 76b910a7d01f3e32ae6b07803d1f008d774b76e5415536810592235938db1a99
    role: context
  - path: pages/graph.html
    sha256: 497b2d53e0c73cc8041aeeced89c5413f9d2fe188bdc8b3ff5f3c0071c574325
    role: context
  - path: pages/index.html
    sha256: b1308d037ab276f5db2b63dd001f25a0245edff77d7054e56dc7e6b6f778acdb
    role: context
  - path: pages/map.html
    sha256: f1a6e45dfabaa7ff6b7f44ec88e4b3c3ccc0631d02dd5dc227a3fc6bed76acb2
    role: context
  - path: pages/sequence-map.html
    sha256: d64b45ebf48aa5434fa3bca74296bef0b27220d439868aa57f42f6997ef8493d
    role: context
  - path: pages/traits/physiology/autophagy.html
    sha256: 7fce91ad9fe4b7e529e4fb5a1881376f2f7a58ecb932b9b86c0bedb870d95bae
    role: context
  - path: pages/umap.html
    sha256: ba8525ec65f628332c242529f0bd0b6daaba7dc33bc79d58ef62dbf783f3def9
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 2605e5160f9b3b8c5d69c2f7c56a34e55a711d22e65fcb8515c431c6e41567f4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 7f3a38f6fe5267de6dd697890ae1c36535ea42b4e3709a881d1e4af5ab4926b6
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: fa12faf817303c9bb1f4f3ed40581c655613a247d99241b5a3466962a791e740
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 40136fd59548c91c261c7992f6191f0177b69e657c59bec841e1c43bec1ba76d
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 2249fcd8d498337cfdbbac15f04664400d21a44c5ee184c1a3cbb767c1587cdd
    role: context
  - path: research/autophagy-activation-research-2026-12-27.md
    sha256: 5d3feb6888754b3ca269ad78f8fa2d6a9633827ad2e21c365f779da236531c80
    role: context
  - path: research/autophagy-activation-sources-2026-12-27.json
    sha256: 187568e75c03ae3e09c9644bc875c8b172221b592e429355899979b4898e6170
    role: context
  - path: research/autophagy-causal-research-2026-12-13.md
    sha256: e9dd66232a489401a5c489d45f30604988c94df3d8491867594b5840df11f300
    role: context
  - path: research/autophagy-causal-sources-2026-12-13.json
    sha256: 7fab32e12d51e157fd5ece0e7b09ec3cda22bc59bd8729cc7315848757c7f95e
    role: context
  - path: reviews/structured/20261214T030817Z-autophagy-atg15-membrane-disassembly/review.md
    sha256: c91eae8c7fa428b826bad8e0e870ae0dc3ad3a109ca56724854b811b77b58040
    role: context
  - path: reviews/structured/20261214T030817Z-autophagy-atg15-membrane-disassembly/review.yaml
    sha256: 6f4637e6d7fb0acd506ab45662716def9d28aa822e717e7ab60d915527d0787a
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_autophagy_trait.py
    sha256: e9d60ed8f467d30eb3b1e391f76dc48a6fe6379ff98fdb17bc8f004be9862151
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_autophagy_trait.py
    sha256: 26c68cab4cefb548ef8d80924c5e622673dd6d2033a7675c28087014a1dd6527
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
  path: data/traits/physiology/autophagy.yaml
  target_id: traitmech:000638
  label: autophagy
  ownership_note: Check the roles of vacuolar proteases and protein maturation in
    yeast autophagic body breakdown. Separate lipid hydrolysis from downstream cargo
    digestion.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained UniProt audit checked the merged inventory with 616 uses
    and no findings. An independent local comparison to the archived response verified
    all three proteins in this graph.
  target_ids:
  - traitmech:000638
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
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
  - traitmech:000638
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
  - traitmech:000638
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 362 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000638
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_autophagy_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000638
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000638
  command: just validate-strict data/traits/physiology/autophagy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The single canonical yeast example remains unchanged.
  target_ids:
  - traitmech:000638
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
  - traitmech:000638
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed strict, snippet, grounding, taxon coverage, discussion
    and graph checks. All seven nodes are connected. The earlier four nodes and three
    edges remain intact.
  target_ids:
  - traitmech:000638
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Compared seven excerpts with primary XML, matched eleven strains to the
    panels in Table S1 and cross-checked the relevant entries in Table S2. Verified
    protein accessions and versions, gene symbols, ordered loci, reference proteome,
    sequence checksums and ontology terms in the archived responses.
  target_ids:
  - traitmech:000638
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Verified the page, data projection, discussion entry, exactness report
    and graph reports. The label-only residual list gained two vacuolar proteases.
    Changes to the priority table were confined to autophagy.
  target_ids:
  - traitmech:000638
  command: .venv/bin/python $REVIEW_WORK/verify_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed. The source audit retained two earlier licensing
    warnings.
  target_ids:
  - traitmech:000638
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 115 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000638
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-proteins
  name: local proteins
  status: passed
  required: true
  summary: Used the maintained resolver on the three native UniProtKB records archived
    together on 14 December 2026. Reproduced the previous Atg15 row. Only the two
    expected protease rows were added. No live request was made.
  target_ids:
  - traitmech:000638
  command: .venv/bin/python $REVIEW_WORK/local_protein.py --apply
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
  - traitmech:000638
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. The autophagy action moved from CURATE_ROOT_WITH_SUBTYPES
    to CURATE_ROOT.
  target_ids:
  - traitmech:000638
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/autophagy.yaml
  locator: Autophagy and Atg15 activity
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: Seven nodes separate protein requirements, maturation, phospholipid hydrolysis,
    membrane breakdown and the trait.
  snapshot_sha256: 992360cec95d55addee7e70aec3b4c30745dda5b39e4586fd6c891c9e0c6fba7
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261214T030817Z-autophagy-atg15-membrane-disassembly/review.yaml
  locator: Whole record, previous mechanism and YPH499 phenotype
  accessed_at: '2026-12-27T01:36:08Z'
  support: context_only
  summary: The prior review checked the original isolated-body comparison and the
    independent evidence for the yeast phenotype.
  snapshot_sha256: 6f4637e6d7fb0acd506ab45662716def9d28aa822e717e7ab60d915527d0787a
- evidence_id: lipase
  kind: primary_source
  reference: doi:10.1083/jcb.202306120
  locator: Figures 1C, E and F and S1E
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: Lanes 2–4 in Figure 1F show hydrolysis products in the wild type. Lanes
    5–7 lack Prb1, 8–10 lack Pep4 and 11–13 lack both. The study reports no detectable
    lipase activity in those groups. Figure S1E shows the vacuolar marker for these
    comparisons.
  snapshot_sha256: bca082419c36a3465f04844c8120f43bf552f9b674190bf4f05762ef87d8028c
- evidence_id: mobility
  kind: primary_source
  reference: doi:10.1083/jcb.202306120
  locator: Figure 2B, Figure S2D and their captions
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: The control lanes carry a WT label. Both captions describe an atg15 deletion
    strain expressing the tagged protein. An apparent mass difference persists after
    removal of glycans.
  snapshot_sha256: bca082419c36a3465f04844c8120f43bf552f9b674190bf4f05762ef87d8028c
- evidence_id: targeting
  kind: primary_source
  reference: doi:10.1083/jcb.202306120
  locator: Figures 2D–G, 3 and S2G
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: The targeted luminal region supports activity in the presence of both proteases.
    In the double mutant the assay yields no detectable products. Figure 3 shows rings
    of tagged material around bodies in a separate double mutant.
  snapshot_sha256: bca082419c36a3465f04844c8120f43bf552f9b674190bf4f05762ef87d8028c
- evidence_id: forms
  kind: primary_source
  reference: doi:10.1083/jcb.202306120
  locator: Results, Figures 4F and 5A–B
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: The authors report multiple processed forms in the active preparation.
    Their comparison with the inactive variant supports a requirement for the catalytic
    activity of Atg15.
  snapshot_sha256: 671e2176450d8d4cb951d532adbc6cd827a4d621813bec9ce2e7d1bf686637ab
- evidence_id: strains
  kind: primary_source
  reference: source:autoph-kagohashi2023:table-s1
  locator: Table S1, rows 3, 4, 8, 9, 21, 26, 35, 38, 40, 41 and 46
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: MMY110, ScYO517 and SMY311 supply the three protease comparisons with X2180-1B.
    The Figure 2B strains SMY476 and SMY485 also lack APE1. KYY147 and KYY185 are
    separate strains.
  snapshot_sha256: 9dae5ac243097b0f32379adcb1a2b535551678609b0f92b9bc70eccf3a42dc50
- evidence_id: constructs
  kind: primary_source
  reference: source:autoph-kagohashi2023:table-s2
  locator: Table S2, rows 4, 6, 8 and 9
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: The table distinguishes full length, tagged full length, and tagged and
    untagged versions of the targeted luminal region. This distinction matters for
    comparing localization with activity.
  snapshot_sha256: 2256e13c01276b941119cdf32b6d0de2e4e0c7b7b95ecc702c3727bbe94b63db
- evidence_id: yeast
  kind: database
  reference: source:uniprot:atg15-pep4-prb1-reference-proteins-20261214
  locator: referenceproteins
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: Three reviewed S288c entries. Verified primary accessions, versions, protein
    names, gene symbols and loci, sequence checksums, proteome, taxon and InterPro
    references against the archived response.
  snapshot_sha256: 18a9bd76f4416103488dd7293438e8212dad4f7027e013976cee613338ec9d58
- evidence_id: domain
  kind: database
  reference: source:interpro:IPR033819-json
  locator: IPR033819
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: Saccharopepsin domain. This entry does not identify a whole Pep4 protein.
  snapshot_sha256: 4fd407af8ac033df799704c461560e19c5b1bc3ab021e296d2dec08f1fe5a970
- evidence_id: family
  kind: database
  reference: source:interpro:IPR050131-json
  locator: IPR050131
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: Subtilisin-like serine protease family. This term is broader than Prb1.
  snapshot_sha256: 0982001fb872da29ebab1f41bc2fa62abfc93e86bdacccd5c465458cb2b6edf4
- evidence_id: processing
  kind: database
  reference: source:ols:GO0016485-json
  locator: GO0016485
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: Protein processing. The definition specifies maturation by peptide bond
    cleavage.
  snapshot_sha256: 31544ed6c91601f8a49c089925329dc5f679778205ed67211a874ed015cbf835
- evidence_id: function
  kind: database
  reference: source:ols:GO0004620-json
  locator: GO0004620
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: Glycerophospholipase activity. Retained the existing molecular function.
  snapshot_sha256: c1b20777c5028125df91f6a179ec5164cbb03570855f57c0886da2464de725c3
- evidence_id: lipasefamily
  kind: database
  reference: source:interpro:IPR050805-json
  locator: IPR050805
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: Whole Atg15 lipase family. Retained the existing identity.
  snapshot_sha256: 8a806eed0d40abcb8decdd39335c810f35b4c379f3557e04db038e582be8b136
- evidence_id: relations
  kind: authority
  reference: RO
  locator: RO:0004032, RO:0002264, RO:0002213 and RO:0002233
  accessed_at: '2026-12-27T01:36:08Z'
  support: supports
  summary: The first relation links a material entity to a process with a positive
    effect. The other two edges describe regulation between processes and the input
    to processing.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
assessments:
- assessment_id: identity
  area: identity
  topic: Which part of autophagy is represented?
  outcome: supported
  summary: The record covers intracellular degradation through lysosomes or vacuoles.
    The graph represents the late opening of autophagic bodies in yeast. Its independent
    YPH499 example, hierarchy and definition retain their previous scope.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - record
  - prior
- assessment_id: single
  area: graph
  topic: Can the effects of Pep4 and Prb1 be distinguished?
  outcome: supported
  summary: Each single mutant loses detectable lipase activity against the wild type.
    That supports two distinct positive effects on the measured activity. Neither
    edge assigns direct cleavage.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - lipase
  - strains
  - relations
- assessment_id: control
  area: consistency
  topic: What did the authors call WT in Figure 2B?
  outcome: supported
  summary: The panel label differs from the caption and strain table. The comparator
    SMY476 carries tagged Atg15 in a background lacking chromosomal ATG15 and APE1.
    The genetic evidence for the two separate dependencies comes from Figure 1F.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - mobility
  - strains
  - constructs
  - lipase
- assessment_id: process
  area: graph
  topic: Is the activation step supported?
  outcome: supported
  summary: The persistent mobility difference, several processed species, membrane
    localization and loss of lipase activity together support the authors’ maturation
    model. These observations do not establish which species is active. The graph
    names Atg15 as the input and assigns a positive effect of processing on its phospholipase
    activity.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - forms
  - mobility
  - targeting
  - processing
  - relations
  - constructs
  - function
- assessment_id: references
  area: grounding
  topic: Which proteins do the accessions identify?
  outcome: supported
  summary: P07267, P09232 and P25641 are reviewed S288c references for PEP4, PRB1
    and ATG15. The experimental stocks derive from X2180-1B. The first two protein
    names retain explicit label-only status because a domain and a broad subtilisin
    family do not identify the corresponding whole proteins. The existing Atg15 family
    identity remains valid.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - yeast
  - domain
  - family
  - lipasefamily
  - strains
- assessment_id: cargo
  area: scope
  topic: What happens after the membrane opens?
  outcome: supported
  summary: The existing graph distinguishes autophagic body disruption from subsequent
    digestion. Proteinase accessibility and the lipid assay cannot identify the fate
    of a carbohydrate such as glycogen. The cargo-specific child record remains separate.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - prior
  - record
  - lipase
- assessment_id: trace
  area: provenance
  topic: Can each new assertion be located?
  outcome: supported
  summary: The source inventory binds each new excerpt to the archived article. It
    also records the panel assignments, original reference protein metadata and limits
    of the new reading. The earlier review remains available for the three unchanged
    edges.
  target_ids:
  - traitmech:000638
  evidence_ids:
  - prior
  - strains
  - constructs
  - record
  - forms
findings: []
actions: []
links:
- research/autophagy-activation-sources-2026-12-27.json
- research/autophagy-activation-research-2026-12-27.md
- history/records/autophagy/2026-12-27T012949Z-codex-9ec616.yaml
- reviews/structured/20261214T030817Z-autophagy-atg15-membrane-disassembly/review.yaml
limitations:
- One 2023 yeast study supports the new causal assertions. Its text, PDF and two workbooks
  describe the same experiments. The review did not reopen the underlying source data,
  videos or primer list.
- The UniProtKB entries document S288c reference proteins on the recorded retrieval
  date. The study used X2180-1B and derivatives. Sequence identity of the stocks and
  constructs remains unverified.
- The new edges distinguish single-mutant effects on lipase activity from the interpretation
  that processing activates Atg15. The identity of a direct protease, cleavage sites,
  processing order and the contribution of individual active forms remain open.
- The study tests access to cargo. It does not measure the fate of a particular carbohydrate
  after membrane opening.
tags:
- microbiology
- autophagy
- proteins
```
