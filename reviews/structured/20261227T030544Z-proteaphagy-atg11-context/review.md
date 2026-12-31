# When does Atg11 contribute to yeast proteaphagy?

- Review: 20261227T030544Z-proteaphagy-atg11-context
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T02:57:11Z
- Finished UTC: 2026-12-27T03:05:44Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The single ATG11 deletion retains Rpn1 processing. Removing Atg11 in cells already lacking Atg17 eliminates the residual signal during nitrogen starvation. This comparison leaves cargo recognition open.

## Scope And Provenance

Review the yeast proteaphagy record and its new three-node graph in the context of the original Atg7 graph.

Selection: The two papers compare the same tagged regulatory subunit and distinguish the roles of the two scaffolds.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 71cd5d61b1820e313c3f7a495e0d71b1121b73a9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000645 | data/traits/physiology/proteaphagy.yaml | maintained | proteaphagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000645 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000645 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000645 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000645 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000645 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000645 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000645 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000645 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000645 | The maintained UniProt audit checked the merged inventory with 622 uses and no findings. An offline comparison verified the added Atg11 example against the archived responses. |
| ground nodes | passed | True | traitmech:000645 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000645 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000645 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000645 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000645 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000645 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000645 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000645 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000645 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000645 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000645 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000645 | All 386 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000645 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000645 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000645 | The structural canonical example audit passed with live resolution disabled. The single canonical yeast example remains unchanged. |
| discussion and provenance tests | passed | True | traitmech:000645 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000645 | The candidate passed strict, snippet, grounding, taxon coverage, discussion and graph checks. The new graph has three connected nodes and two edges. The earlier four-node graph is unchanged. |
| source check | passed | True | traitmech:000645 | Verified eight excerpts against the two original articles. Compared the 2016 strains in Table 1 and Figures 2 and 3, the stated background strains and Figure 4A text in 2022, and the archived protein and ontology entries. |
| product comparison | passed | True | traitmech:000645 | Verified the page, data projection, discussion entry, exactness report and graph reports. Atg11 has a family identifier. The residual turnover step has a qualified label. The trait page shows the discussion rationale and excerpts. The data projection also preserves the discussion source notes. Changes to the priority table were confined to proteaphagy. |
| qc | passed | True | traitmech:000645 | Full offline QC passed. The source audit retained two earlier licensing warnings. |
| committed inputs | passed | True | traitmech:000645 | The 122 recorded inputs matched their Git blobs. |
| local proteins | passed | True | traitmech:000645 | Used the maintained resolver with the archived Q12527 response. The new row matches the reference. The three earlier uses now report four files. All other fields on existing rows were preserved. |
| Corpus priority tests | failed | False | traitmech:000645 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000645 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Proteaphagy keeps the same priority action. Its score changes from 15 to 18 because the two separate graphs have five edges in total. |

## Scientific And Domain Assessments

### What is being degraded?

identity: supported. Targets: traitmech:000645.

The regulatory particle is cargo. Turnover of other substrates by the proteasome would answer a different question.

### How does GFP relate to turnover?

evidence: supported. Targets: traitmech:000645.

The proteolysis control separates delivery from cleavage. It supports using free GFP to track breakdown while leaving the location of each residual particle open.

### Do the two papers disagree?

graph: supported. Targets: traitmech:000645.

The single ATG11 deletion retains processing. The later double deletion tests the much smaller component left without Atg17. Dependence in that setting is compatible with the earlier result.

### How far does this comparison extend?

scope: supported. Targets: traitmech:000645.

The inference concerns nitrogen starvation, tagged Rpn1 and the tested backgrounds. A different stimulus leaves too little signal for the same conclusion. A core subunit tag can alter localization.

### Is Atg11 a demonstrated proteasome receptor?

consistency: supported. Targets: traitmech:000645.

The results support a scaffold contribution. The authors leave receptor identity open. No binding step is encoded.

### Which protein does the accession identify?

grounding: supported. Targets: traitmech:000645.

Q12527 is the S288c product of YPR049C on chromosome XVI. The reference strain belongs to the same species as the experimental yeast. The assertion does not transfer the sequence to a particular experimental strain.

### Does the route support the phenotype?

graph: supported. Targets: traitmech:000645.

The protein contributes to a specific component of regulatory-particle breakdown, which realizes the phenotype. The process label bounds the inference more tightly than a claim about selective degradation of entire particles.

### Which original observations were available?

provenance: supported. Targets: traitmech:000645.

The 2016 text and panels were inspected together. The 2022 inference rests on the published text and legend. No estimate was taken from the unavailable image.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/proteaphagy.yaml; Atg7 and Atg11 graphs | supports | Each graph identifies its evidential scope. Atg7 concerns vacuolar delivery. Atg11 concerns the component of regulatory-particle turnover that persists without Atg17. |
| prior | reviews/structured/20261216T121824Z-proteaphagy-atg7-vacuole/review.yaml; Atg7 and regulatory-particle delivery | supports | The earlier review distinguished delivery from degradation and did not assign a receptor. Its canonical example and graph remain unchanged. |
| lanes | doi:10.1074/jbc.m115.699124; Table 1 and Results for Figure 3C | supports | The Rpn1 reporters sJR882 and sJR900 lack Atg17 and Atg11 respectively. The authors point out the small amount of processing in the first comparison. |
| single | doi:10.1074/jbc.m115.699124; Page 3245, Figure 3A and C–D | supports | In panel C the last lane in the first group shows weak free GFP. The corresponding lane in the next group shows a clear band. Panel D concerns a core subunit. Panel A shows loss of detectable Rpn1 processing in cells lacking Atg7. |
| delivery | doi:10.1074/jbc.m115.699124; Pages 3244–3245, Figures 2A, 2C and 3B | supports | Compromised proteolysis reduced reporter cleavage while vacuolar fluorescence persisted. Loss of Atg7 impaired vacuolar accumulation. The conclusions use the images and bands without interpreting the percentages as rates. |
| combined | doi:10.1016/j.jbc.2021.101494; Results and Figure 4A legend | supports | The caption identifies four groups and three independent experiments. The authors report that removing Atg11 eliminated the residual processing that occurred without Atg17 under nitrogen starvation. |
| stimulus | doi:10.1016/j.jbc.2021.101494; Results for Figure 4A, rapamycin comparison | supports | The authors could not detect free GFP in the strain lacking Atg17 in this comparison. They raise sensitivity as a possible explanation. |
| recognition | doi:10.1016/j.jbc.2021.101494; Discussion and background strains | supports | A receptor that recruits Atg11 remains hypothetical. The background strains are SUB61 and SUB62. Their mention cannot identify the precise Figure 4A stocks. |
| tags | doi:10.1038/s41598-020-75126-1; Abstract and Figure 1 text | supports | The authors report localization differences when the core subunit β5 carries a tag. The regulatory-subunit comparison therefore stays separate from the β5 result. |
| atg11 | source:uniprot:Q12527-json; Q12527 | supports | Reviewed Atg11 reference, locus, entry and sequence versions, sequence checksum, chromosome, proteome and family. |
| family | source:interpro:IPR040040-json; IPR040040 | supports | InterPro family name, identifier and entry type for Atg11. |
| proteome | source:uniprot:UP000002311-json; refproteome | supports | Reference proteome status, assembly GCA_000146045.2, strain identifier and chromosome XVI. |
| strain | source:uniprot:taxonomy-559292-json; taxonomy559292 | supports | Reference strain name and parent species identifier. |
| atg7 | source:uniprot:P38862-json; atg7entry | supports | Checked P38862 against the existing Atg7 graph. No new Atg7 assignment. |
| terms | GO; GO:0061816 | supports | The GO term specifies selective degradation by macroautophagy. The measured residual response in a defined background does not in itself establish that full scope. |
| roles | RO; RO:0004032 | supports | This relation expresses a positive effect of the gene product upstream of or within the process. It does not specify direct binding. |
| relations | mappings/predicate_grounding.tsv; The confers relation | supports | The observed turnover supplies an example of the trait. |
| proposal | proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv; METPO:2007700 | supports | The local proposal defines confers. The exactness report cannot resolve this proposed term against the upstream release. |

## Limits And Additional Notes

- The two studies distinguish regulatory-particle cargo from core reporters. Neither establishes intact 26S uptake in this comparison.
- The 2016 panels support a qualitative comparison. The 2022 conclusion relies on the authors’ Results, Discussion and caption. Figure 4A pixels, supplementary strain assignments and individual replicate values were outside this reading.
- SUB61 and SUB62 are named as background strains. No stock identity is transferred between studies. The Atg11 sequence reference belongs to S288c.
- The receptor is unknown. The absence of detectable processing under another stimulus does not establish that the route is absent.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T030544Z-proteaphagy-atg11-context
kind: record
repository: CultureBotAI/TraitMech
title: When does Atg11 contribute to yeast proteaphagy?
started_at: '2026-12-27T02:57:11Z'
finished_at: '2026-12-27T03:05:44Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the archived text, 2016 panels, 2022 results
    and caption, reference proteins, ontologies and regenerated data. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The single ATG11 deletion retains Rpn1 processing. Removing Atg11 in cells
  already lacking Atg17 eliminates the residual signal during nitrogen starvation.
  This comparison leaves cargo recognition open.
scope:
  description: Review the yeast proteaphagy record and its new three-node graph in
    the context of the original Atg7 graph.
  selection: The two papers compare the same tagged regulatory subunit and distinguish
    the roles of the two scaffolds.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000645
  exclusions:
  - target: The 2022 Figure 4A image and supplement, raw files, other triggers and
      independent stock sequencing
    reason: The archived 2022 article reports the comparison in the text and caption.
      The review draws no quantitative estimate from that panel and makes no stock-level
      sequence assignment.
source:
  git_revision: 71cd5d61b1820e313c3f7a495e0d71b1121b73a9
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
  - path: app/dashboard/priority.json
    sha256: 6e5690a3eef7b0e5b91d4e7bb1a5be67bf3b887dc9fb7e2c5adc71748166b0c9
    role: context
  - path: app/discussions/data.js
    sha256: f28fb9fe928ceec88a4b74e76686308863c2d2954f767873a665b2a0eb8ff84e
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
    sha256: 23772b204e7e2bd7eb4c37c6bd0264926a4dcc6186bddbe7bf8d2bfcfb4ceb31
    role: context
  - path: data/traits/physiology/aggrephagy.yaml
    sha256: 53bc2a3798884c8bc18a0ceb7a3e72c529f65248c51321de64e7b9490bd74848
    role: context
  - path: data/traits/physiology/mitophagy.yaml
    sha256: bc959c4a14a633464146f180cefbe748269ec8455e4bf14aa7f43ba9adf481c0
    role: context
  - path: data/traits/physiology/proteaphagy.yaml
    sha256: 527db82b7c7e39355f7b915f5d130d56d6751e13333f40b998cac96f58115b16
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
  - path: history/records/proteaphagy/2026-10-06T153355Z-codex-93d2b2.yaml
    sha256: 908de8bf05929b40f131927761935f1e01593e464a2959b6bee6a12d2149b52a
    role: context
  - path: history/records/proteaphagy/2026-12-16T112128Z-codex-2d2c50.yaml
    sha256: 06fe4fa147875d3fd7b3fac000a4668764f3c7536053f6d259be95300f245f65
    role: context
  - path: history/records/proteaphagy/2026-12-27T025929Z-codex-14abfa.yaml
    sha256: 1bc181cf4dcca9a38e8c808d69577c10a5b5c82cbafcf382efb95a35d9952482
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
    sha256: 8146a6da50d3be4719d0813c67f8b352b7a543177d1abbcad7e8836a1f87590a
    role: context
  - path: pages/category/ecology.html
    sha256: f8f89972ad15b3dbf189114a7151e0daa89385272ceefac3010337daa60ec2ad
    role: context
  - path: pages/category/environment.html
    sha256: 2877a2c38d832317960c923ea766fa8e2bc110a3546607ef960f8f13834bdea8
    role: context
  - path: pages/category/genomics.html
    sha256: 36ac35772c593e8e42d8d5f5f9a4f5e708883d200bedcb03009029ad30d6c5f9
    role: context
  - path: pages/category/metabolism.html
    sha256: e75a9bac4dbaf94754b1fed6b81e85f77c1e4ab5b98e39e43cca8057edaa8dad
    role: context
  - path: pages/category/morphology.html
    sha256: 7f3024554a8d218420813bf8730f544e2a581ec9e60fcfea8d8e083b15cae02d
    role: context
  - path: pages/category/observation.html
    sha256: b3fb23d78aa72e9e2bf44f10417f8e885c64c686390d1461d2e4a098aacc708a
    role: context
  - path: pages/category/other.html
    sha256: ed6f5cf64f502102ed87b3885e32be7dce6f1106fddf047e1b44b37e25be5f8b
    role: context
  - path: pages/category/physiology.html
    sha256: 3abf9f1dfb667251128052e28722b87fc5ad5d7a6cb2ed5966320399fbff414e
    role: context
  - path: pages/category/quantitative_property.html
    sha256: de79c2441e94c2fcf6041aed546713604d66d9bb77dd82506790034d1b4fdb22
    role: context
  - path: pages/category/upper.html
    sha256: bd8c4b86e27f64b14b6923d9f36e019c5955f95a5a4040704187a7ce2f7a83d4
    role: context
  - path: pages/data/traits.json
    sha256: 94c458523b9ed1d4ea1486fcc1eaa0faea523d89cf4b577290e931aa3935bcc1
    role: context
  - path: pages/graph.html
    sha256: 68eac20e0daa0bf65c890728b3b9270f438f1869b0f9b08802d40d125cdbaf59
    role: context
  - path: pages/index.html
    sha256: 3cbf340b5b9a7c2983287be8df580908abfb88ff124b58fb782d006398777b86
    role: context
  - path: pages/map.html
    sha256: 4af097aca9c9a2b8a9bc4755f18dfb7ae71860c5f1fce00242d9fce0638b7f94
    role: context
  - path: pages/sequence-map.html
    sha256: 29b0998fd41c1aac0b8dc89c7447f07b60b45eb039329124495b519fc57bc4a7
    role: context
  - path: pages/traits/physiology/proteaphagy.html
    sha256: 70eb4296d014187cb8517f04dd23750527d5e54adc4982e2f0d6d450393ba70c
    role: context
  - path: pages/umap.html
    sha256: 356e52e2351ec1808b92217dc61574902707aaf22a4cd84c37e1525aee7615e9
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d25877e135059c99ddaa11e12526dd5279f38ca419b9c3c2ff5dcc59f0caa4a5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 89c739c358957442a3e38b8b3df52c2b810f5e4dbf779fd0070ed2bdab2c1b35
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c6f81be5091f5dedee89562ead2544a3c4dada2db88ef35d0c2810666bfb50a5
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1384eb39f9b2e7d00f5b2c5fe7cbca8d831ff515e70fb0c5a7836621ff570510
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 27ec9bfe36be9ed954e23e7be0dde9340422299e4b7901be1f96df528f5db6d8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 988a20690dee37bfbc01701d0c8ed8ce53d3642c786b5f93ab5e3d218d04e56d
    role: context
  - path: research/aggrephagy-causal-sources-2026-12-13.json
    sha256: 063eae43e7cf7650b4dfaa1d6c941f22caf08e8d666fbd84ee118010814412be
    role: context
  - path: research/proteaphagy-causal-research-2026-12-16.md
    sha256: c94ea2e42ee17e4f90d60060c5e70806d0a90049e7f908f59693fc9fba8d76f1
    role: context
  - path: research/proteaphagy-causal-sources-2026-12-16.json
    sha256: d0ba9175f8da19278e67933e1f9682d50c4fb0692844f471530d31dd085d5518
    role: context
  - path: research/proteaphagy-scaffold-research-2026-12-27.md
    sha256: 3aff4a5c67a5804b0ffb3b9cd502d8f7644c77ef81fbd728830d92a73056f1b3
    role: context
  - path: research/proteaphagy-scaffold-sources-2026-12-27.json
    sha256: ce6ef2d13f771d9868ae2968c41df55cadb2ff6523bf2b201c5cfa28cca0103d
    role: context
  - path: reviews/structured/20261216T121824Z-proteaphagy-atg7-vacuole/review.md
    sha256: 918595426154dd725ee9dc12f42b7c29ab065ae64255f762c340399bbe56713f
    role: context
  - path: reviews/structured/20261216T121824Z-proteaphagy-atg7-vacuole/review.yaml
    sha256: 7d0501914e245fa68b3027ff9537c4d967c56344a7f3bf9df75425a309f3204e
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_autophagy_trait.py
    sha256: e9d60ed8f467d30eb3b1e391f76dc48a6fe6379ff98fdb17bc8f004be9862151
    role: context
  - path: scripts/add_pexophagy_trait.py
    sha256: 0cfd1750d2e0840c70e8351b5067769b0e38b432a30d792d951cacad6a17a147
    role: context
  - path: scripts/add_proteaphagy_trait.py
    sha256: 809d77a3c6541adc2cd69a4c2b8638b822c297a08d4b0845fdec88bcf3f25a09
    role: context
  - path: scripts/add_ribophagy_trait.py
    sha256: f69f39f6387ba7ff4aae412a40d809eacfbdcf68d90c9b90fef1083295151eb7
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
  - path: tests/test_add_pexophagy_trait.py
    sha256: 1ef958c26976fc0912caa07891b5620d1be48582bdc7d8bbc8810f0a6d102a45
    role: context
  - path: tests/test_add_proteaphagy_trait.py
    sha256: a1b45dbc4198f71abc00040809c56f2cb4aebb08329d3d6561ed6ab25b734ab5
    role: context
  - path: tests/test_add_ribophagy_trait.py
    sha256: 2eb9c3677a642c3527a96ed0f4118c604c2e24b5adb66c503ebe8b3af44279fb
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
  path: data/traits/physiology/proteaphagy.yaml
  target_id: traitmech:000645
  label: proteaphagy
  ownership_note: Examine the Atg11 contribution to reporter processing in yeast and
    distinguish effects of nutrient state and scaffold background. Preserve the Atg7
    delivery graph.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained UniProt audit checked the merged inventory with 622 uses
    and no findings. An offline comparison verified the added Atg11 example against
    the archived responses.
  target_ids:
  - traitmech:000645
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000645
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
  - traitmech:000645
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
  - traitmech:000645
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
  - traitmech:000645
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 386 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000645
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_proteaphagy_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000645
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000645
  command: just validate-strict data/traits/physiology/proteaphagy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The single canonical yeast example remains unchanged.
  target_ids:
  - traitmech:000645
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
  - traitmech:000645
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed strict, snippet, grounding, taxon coverage, discussion
    and graph checks. The new graph has three connected nodes and two edges. The earlier
    four-node graph is unchanged.
  target_ids:
  - traitmech:000645
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified eight excerpts against the two original articles. Compared the
    2016 strains in Table 1 and Figures 2 and 3, the stated background strains and
    Figure 4A text in 2022, and the archived protein and ontology entries.
  target_ids:
  - traitmech:000645
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Verified the page, data projection, discussion entry, exactness report
    and graph reports. Atg11 has a family identifier. The residual turnover step has
    a qualified label. The trait page shows the discussion rationale and excerpts.
    The data projection also preserves the discussion source notes. Changes to the
    priority table were confined to proteaphagy.
  target_ids:
  - traitmech:000645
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
  - traitmech:000645
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 122 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000645
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-proteins
  name: local proteins
  status: passed
  required: true
  summary: Used the maintained resolver with the archived Q12527 response. The new
    row matches the reference. The three earlier uses now report four files. All other
    fields on existing rows were preserved.
  target_ids:
  - traitmech:000645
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
  - traitmech:000645
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Proteaphagy keeps the same priority action. Its score changes
    from 15 to 18 because the two separate graphs have five edges in total.
  target_ids:
  - traitmech:000645
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/proteaphagy.yaml
  locator: Atg7 and Atg11 graphs
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: Each graph identifies its evidential scope. Atg7 concerns vacuolar delivery.
    Atg11 concerns the component of regulatory-particle turnover that persists without
    Atg17.
  snapshot_sha256: 527db82b7c7e39355f7b915f5d130d56d6751e13333f40b998cac96f58115b16
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261216T121824Z-proteaphagy-atg7-vacuole/review.yaml
  locator: Atg7 and regulatory-particle delivery
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: The earlier review distinguished delivery from degradation and did not
    assign a receptor. Its canonical example and graph remain unchanged.
  snapshot_sha256: 7d0501914e245fa68b3027ff9537c4d967c56344a7f3bf9df75425a309f3204e
- evidence_id: lanes
  kind: primary_source
  reference: doi:10.1074/jbc.m115.699124
  locator: Table 1 and Results for Figure 3C
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: The Rpn1 reporters sJR882 and sJR900 lack Atg17 and Atg11 respectively.
    The authors point out the small amount of processing in the first comparison.
  snapshot_sha256: 54378f4b2bdfde699c89b949c34991c110c583188127746169ecc6bb7182a2c2
- evidence_id: single
  kind: primary_source
  reference: doi:10.1074/jbc.m115.699124
  locator: Page 3245, Figure 3A and C–D
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: In panel C the last lane in the first group shows weak free GFP. The corresponding
    lane in the next group shows a clear band. Panel D concerns a core subunit. Panel
    A shows loss of detectable Rpn1 processing in cells lacking Atg7.
  snapshot_sha256: 5f954c5f70a1ed024e9db2fdb82984dce5e94ae74f87c2cfcdfdd0e24883a153
- evidence_id: delivery
  kind: primary_source
  reference: doi:10.1074/jbc.m115.699124
  locator: Pages 3244–3245, Figures 2A, 2C and 3B
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: Compromised proteolysis reduced reporter cleavage while vacuolar fluorescence
    persisted. Loss of Atg7 impaired vacuolar accumulation. The conclusions use the
    images and bands without interpreting the percentages as rates.
  snapshot_sha256: 5f954c5f70a1ed024e9db2fdb82984dce5e94ae74f87c2cfcdfdd0e24883a153
- evidence_id: combined
  kind: primary_source
  reference: doi:10.1016/j.jbc.2021.101494
  locator: Results and Figure 4A legend
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: The caption identifies four groups and three independent experiments. The
    authors report that removing Atg11 eliminated the residual processing that occurred
    without Atg17 under nitrogen starvation.
  snapshot_sha256: b6c36b7bc712be0747ec9da5aa5f193523131768d49b6037667fe2d8a97a91a7
- evidence_id: stimulus
  kind: primary_source
  reference: doi:10.1016/j.jbc.2021.101494
  locator: Results for Figure 4A, rapamycin comparison
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: The authors could not detect free GFP in the strain lacking Atg17 in this
    comparison. They raise sensitivity as a possible explanation.
  snapshot_sha256: b6c36b7bc712be0747ec9da5aa5f193523131768d49b6037667fe2d8a97a91a7
- evidence_id: recognition
  kind: primary_source
  reference: doi:10.1016/j.jbc.2021.101494
  locator: Discussion and background strains
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: A receptor that recruits Atg11 remains hypothetical. The background strains
    are SUB61 and SUB62. Their mention cannot identify the precise Figure 4A stocks.
  snapshot_sha256: b6c36b7bc712be0747ec9da5aa5f193523131768d49b6037667fe2d8a97a91a7
- evidence_id: tags
  kind: primary_source
  reference: doi:10.1038/s41598-020-75126-1
  locator: Abstract and Figure 1 text
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: The authors report localization differences when the core subunit β5 carries
    a tag. The regulatory-subunit comparison therefore stays separate from the β5
    result.
  snapshot_sha256: 98fc45c6733dde36c9713a13215e1499ad6d7d15d2ffe999be86085466ebada8
- evidence_id: atg11
  kind: database
  reference: source:uniprot:Q12527-json
  locator: Q12527
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: Reviewed Atg11 reference, locus, entry and sequence versions, sequence
    checksum, chromosome, proteome and family.
  snapshot_sha256: 4d46308a4cf3f92b058240629640e559e8ebb5f80f9bd133d62c8ec10c0a48d7
- evidence_id: family
  kind: database
  reference: source:interpro:IPR040040-json
  locator: IPR040040
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: InterPro family name, identifier and entry type for Atg11.
  snapshot_sha256: b42504315ac4ada43608ff13b6cab99587d03219f1ae9314449949a502546d63
- evidence_id: proteome
  kind: database
  reference: source:uniprot:UP000002311-json
  locator: refproteome
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: Reference proteome status, assembly GCA_000146045.2, strain identifier
    and chromosome XVI.
  snapshot_sha256: 8c920c3b3be88de74cd850e140e4f5dc6a5fbffd9630d719d6b319b2b2707d04
- evidence_id: strain
  kind: database
  reference: source:uniprot:taxonomy-559292-json
  locator: taxonomy559292
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: Reference strain name and parent species identifier.
  snapshot_sha256: 9ebcfe8a317cc0c25c329a3a6a7cc9eaa863bb2dfebe5eaff9a34628c6684810
- evidence_id: atg7
  kind: database
  reference: source:uniprot:P38862-json
  locator: atg7entry
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: Checked P38862 against the existing Atg7 graph. No new Atg7 assignment.
  snapshot_sha256: a7ce3da4cdff79dece3388020ad9b841c77358bf8c7aa601f4f764401a27967c
- evidence_id: terms
  kind: authority
  reference: GO
  locator: GO:0061816
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: The GO term specifies selective degradation by macroautophagy. The measured
    residual response in a defined background does not in itself establish that full
    scope.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: roles
  kind: authority
  reference: RO
  locator: RO:0004032
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: This relation expresses a positive effect of the gene product upstream
    of or within the process. It does not specify direct binding.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: relations
  kind: authority
  reference: mappings/predicate_grounding.tsv
  locator: The confers relation
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: The observed turnover supplies an example of the trait.
  snapshot_sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
- evidence_id: proposal
  kind: authority
  reference: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
  locator: METPO:2007700
  accessed_at: '2026-12-27T03:05:44Z'
  support: supports
  summary: The local proposal defines confers. The exactness report cannot resolve
    this proposed term against the upstream release.
  snapshot_sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
assessments:
- assessment_id: identity
  area: identity
  topic: What is being degraded?
  outcome: supported
  summary: The regulatory particle is cargo. Turnover of other substrates by the proteasome
    would answer a different question.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - record
  - prior
  - lanes
- assessment_id: measurement
  area: evidence
  topic: How does GFP relate to turnover?
  outcome: supported
  summary: The proteolysis control separates delivery from cleavage. It supports using
    free GFP to track breakdown while leaving the location of each residual particle
    open.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - delivery
  - single
- assessment_id: conditional
  area: graph
  topic: Do the two papers disagree?
  outcome: supported
  summary: The single ATG11 deletion retains processing. The later double deletion
    tests the much smaller component left without Atg17. Dependence in that setting
    is compatible with the earlier result.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - lanes
  - single
  - combined
- assessment_id: limits
  area: scope
  topic: How far does this comparison extend?
  outcome: supported
  summary: The inference concerns nitrogen starvation, tagged Rpn1 and the tested
    backgrounds. A different stimulus leaves too little signal for the same conclusion.
    A core subunit tag can alter localization.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - stimulus
  - tags
  - combined
- assessment_id: binding
  area: consistency
  topic: Is Atg11 a demonstrated proteasome receptor?
  outcome: supported
  summary: The results support a scaffold contribution. The authors leave receptor
    identity open. No binding step is encoded.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - combined
  - recognition
  - roles
- assessment_id: reference
  area: grounding
  topic: Which protein does the accession identify?
  outcome: supported
  summary: Q12527 is the S288c product of YPR049C on chromosome XVI. The reference
    strain belongs to the same species as the experimental yeast. The assertion does
    not transfer the sequence to a particular experimental strain.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - atg11
  - family
  - proteome
  - strain
  - recognition
  - atg7
- assessment_id: reach
  area: graph
  topic: Does the route support the phenotype?
  outcome: supported
  summary: The protein contributes to a specific component of regulatory-particle
    breakdown, which realizes the phenotype. The process label bounds the inference
    more tightly than a claim about selective degradation of entire particles.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - record
  - terms
  - roles
  - relations
  - proposal
- assessment_id: sources
  area: provenance
  topic: Which original observations were available?
  outcome: supported
  summary: The 2016 text and panels were inspected together. The 2022 inference rests
    on the published text and legend. No estimate was taken from the unavailable image.
  target_ids:
  - traitmech:000645
  evidence_ids:
  - lanes
  - single
  - delivery
  - combined
  - recognition
findings: []
actions: []
links:
- research/proteaphagy-scaffold-sources-2026-12-27.json
- research/proteaphagy-scaffold-research-2026-12-27.md
- history/records/proteaphagy/2026-12-27T025929Z-codex-14abfa.yaml
- reviews/structured/20261216T121824Z-proteaphagy-atg7-vacuole/review.yaml
limitations:
- The two studies distinguish regulatory-particle cargo from core reporters. Neither
  establishes intact 26S uptake in this comparison.
- The 2016 panels support a qualitative comparison. The 2022 conclusion relies on
  the authors’ Results, Discussion and caption. Figure 4A pixels, supplementary strain
  assignments and individual replicate values were outside this reading.
- SUB61 and SUB62 are named as background strains. No stock identity is transferred
  between studies. The Atg11 sequence reference belongs to S288c.
- The receptor is unknown. The absence of detectable processing under another stimulus
  does not establish that the route is absent.
tags:
- microbiology
- autophagy
- proteins
```
