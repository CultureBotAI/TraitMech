# How does ubiquitin on Rpl25 regulate yeast ribophagy?

- Review: 20261227T021554Z-ribophagy-large-subunit
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T02:07:25Z
- Finished UTC: 2026-12-27T02:15:54Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The second ribophagy graph describes opposing effects of Ubp3 and Ltn1 on yeast 60S turnover. The Rpl25 comparison supports partial rescue and leaves direct substrate chemistry open.

## Scope And Provenance

Reviewed the ribophagy record and the new seven-node, six-edge graph. The Rpl12 graph is unchanged. The previous review supplies its detailed assessment.

Selection: The large-subunit experiments identify a regulatory mechanism that can be represented without assuming an order relative to Rpl12.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0097d0e35226970110e73f5736431af13b7a653e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000641 | data/traits/physiology/ribophagy.yaml | maintained | ribophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000641 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000641 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000641 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000641 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000641 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000641 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000641 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000641 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000641 | The maintained UniProt audit checked the merged inventory with 619 uses and no findings. An offline comparison verified both yeast entries against the archived responses. |
| ground nodes | passed | True | traitmech:000641 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000641 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000641 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000641 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000641 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000641 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000641 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000641 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000641 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000641 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000641 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000641 | All 365 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000641 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000641 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000641 | The structural canonical example audit passed with live resolution disabled. The single canonical yeast example remains unchanged. |
| discussion and provenance tests | passed | True | traitmech:000641 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000641 | The candidate passed strict, snippet, grounding, taxon coverage, discussion and graph checks. The new graph has seven connected nodes and six edges. The earlier four-node graph is unchanged. |
| source check | passed | True | traitmech:000641 | Verified thirteen excerpts against archived text. Checked Figures 1 to 3 and S1 to S3 in the 2014 study and Figure 3 of the 2010 study. Verified the Ubp3 and Ltn1 entries, protein identities, taxa, versions and sequence checksums. |
| product comparison | passed | True | traitmech:000641 | Verified the page, data projection, discussion entry, exactness report and graph reports. Ubp3 has a reviewed label and Ltn1 has a family identifier. The trait page shows the discussion rationale and excerpts. The data projection also preserves the discussion source notes. Changes to the priority table were confined to ribophagy. |
| qc | passed | True | traitmech:000641 | Full offline QC passed. The source audit retained two earlier licensing warnings. |
| committed inputs | passed | True | traitmech:000641 | The 116 recorded inputs matched their Git blobs. |
| local proteins | passed | True | traitmech:000641 | Applied the maintained resolver to the two archived entries. The new rows match Q01477 and Q04781. All earlier rows are unchanged. |
| Corpus priority tests | failed | False | traitmech:000641 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000641 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Ribophagy keeps the same priority action. Its score changes from 15 to 6 as two internally connected graphs replace the single three-edge graph. |

## Scientific And Domain Assessments

### Which phenotype do the yeast comparisons support?

identity: supported. Targets: traitmech:000641.

Selective autophagic turnover of the large subunit is sufficient for ribophagy. The data do not require the same response for 40S subunits. The earlier Rpl12 example remains intact.

### Can bulk autophagy account for every observation?

scope: supported. Targets: traitmech:000641.

The Hog1 comparison and preservation of general autophagy support a selective contribution alongside bulk turnover. Neither control quantifies all cargo. RNA cleavage alone cannot identify selection.

### When does Ltn1 slow turnover?

graph: supported. Targets: traitmech:000641.

Loss of Ltn1 relieved the delay in both large-subunit reporters when Ubp3 was absent. The effect of losing Ltn1 alone was small. The graph represents the conditional comparison.

### What connects modification to 60S turnover?

graph: supported. Targets: traitmech:000641.

The RING comparison and denaturing capture implicate Ltn1 in Rpl25 modification. Changing K74 and K75 together reduced the signal and partly restored turnover. A change in Rpl3 supports an effect beyond the tagged protein. The Rpl5 result cautions against assuming that every reporter carries the relevant mark.

### Does isolated Ubp3 require Bre5?

consistency: supported. Targets: traitmech:000641.

The in vitro experiments show activity in the absence of Bre5. The cellular screen concerns the selective pathway in yeast. How the partners select substrates and whether Ubp3 directly cleaves ubiquitin from native Rpl25 remain unresolved.

### What do the two reference entries identify?

grounding: supported. Targets: traitmech:000641.

Q01477 and Q04781 identify the S288c proteins at YER151C and YMR247C. LTN1 is a synonym of RKR1. IPR039795 identifies the listerin family. IPR028889 covers only a domain, so Ubp3 retains a reviewed label. Neither entry authenticates the reporter stocks.

### How do the processes connect to the trait?

graph: supported. Targets: traitmech:000641.

Both enzyme assignments have experimental support. The positive and negative effects concern selective turnover. The graph uses the proposed confers relation for the process leading to the trait. No edge orders this branch relative to Rpl12 or Rsa1.

### Can the comparisons be checked?

provenance: supported. Targets: traitmech:000641.

Thirteen excerpts were matched to the archived article, abstracts and 2010 text. The review distinguishes measures of cleavage from cell counts and endogenous protein loss. It treats Figure 3C and the repeated bars in Figure S3A as shared evidence.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/ribophagy.yaml; Ribophagy in yeast | supports | The record now separates ubiquitin regulation of 60S turnover from the previous Rpl12 adaptor graph. The definition, parent and YT25 reporter example are unchanged. |
| prior | reviews/structured/20261214T052754Z-ribophagy-rpl12-adaptor/review.yaml; Rpl12 and cargo selection | context_only | The earlier review addresses the Rpl12 pathway, laboratory example and the limits on comparing reporter measurements across studies. |
| genetics | doi:10.1083/jcb.201308139; Figure 1A–D on printed page 911 | supports | Without Ubp3, both Rpl5 and Rpl25 reporters show less cleavage and a smaller fraction of cells with vacuolar signal. Loss of Ltn1 relieves the delay in this background. Loss of Ltn1 alone gives a different comparison. |
| mark | doi:10.1083/jcb.201308139; Figure 2A–C on printed page 912 | supports | The modified Rpl25 band weakens upon loss of Ltn1 or its RING domain and persists during starvation in cells lacking Ubp3. Denaturing recovery supports conjugation. These measurements do not isolate a direct enzymatic reaction. |
| sites | doi:10.1083/jcb.201308139; Figure 3A–E on printed page 913 | supports | The two substitutions together reduce modification and partly restore processing and localization without Ubp3. Endogenous Rpl3 loss also increases. Mex67 declines and each protein is compared with its own starting abundance. |
| limits | doi:10.1083/jcb.201308139; Discussion of Figures 3 and 5, yeast strains and reporter assays | supports | The authors qualify direct substrate assignment and propose several possible steps at which a mark could slow turnover. Their model does not identify the affected receptor. The strain table includes BY4741. |
| supplement | source:riboph-ossareh2014supp:original; Figures S1–S3 | supports | The Ltn1 comparison includes GFP-Atg8. The modification of Rpl5 lacks the dependence seen for Rpl25. Figure S3A combines a new comparison with data from Figure 3C. It reports no extra rescue when both changes are present. |
| cytosol | doi:10.1038/embor.2010.74; Results and caption of Figure 3 | supports | The 2010 paper reports delayed Rpl25 processing without a significant change in Hog1 turnover in the single mutants. Combining the two losses did not give a significant additional delay. |
| control-image | source:pmc:PMC2897114-f3-jpg; Figure 3B–D | supports | Panel C quantifies Rpl25 processing. The Hog1 blot in D shows a late cleaved product, with no matching plot in that panel. The significance claim comes from the Results. |
| screen | doi:10.1038/ncb1723; PubMed 18391941, abstract | supports | Large subunits accumulated in cells lacking Ubp3 or Bre5 despite general autophagy. The screen implicates the enzymatic activity of the complex in selective ribosome turnover. |
| enzyme | doi:10.1016/j.jmb.2026.170136; PubMed 43154426, abstract | supports | Isolated Ubp3 and its catalytic domain had activity in vitro without Bre5. These measurements leave Bre5 involvement in substrate recognition inside yeast open. |
| bulk | doi:10.15252/embj.201489083; PubMed 25468960, abstract | supports | Bulk delivery and vacuolar processing of RNA can take place during starvation. Subsequent cleavage by Rny1 cannot identify the selective contribution. |
| ubp | source:uniprot:Q01477-json; ubpentry | supports | Reviewed Q01477. Verified UBP3, YER151C, S288c proteome, versions, sequence digest, domain and cysteine-type deubiquitinase annotation. |
| ltn | source:uniprot:Q04781-json; ltnentry | supports | Reviewed Q04781. Verified RKR1, synonym LTN1, YMR247C, S288c proteome, versions, sequence digest, ligase activity and family. |
| domain | source:interpro:IPR028889-json; ubpfamily | supports | IPR028889 identifies a catalytic domain shared by multiple ubiquitin proteases. Retain a reviewed label for Ubp3. |
| family | source:interpro:IPR039795-json; ltnfamily | supports | IPR039795 identifies listerin family proteins. The role in ribophagy requires yeast experiments. |
| go-ubp | source:ols:GO0004843-json; GO0004843 | supports | Checked the active molecular function and label against the archived GO vocabulary. |
| go-ribo | source:ols:GO0034517-json; GO0034517 | supports | Checked the active biological process and label. Use the TraitMech identifier for the phenotype. |
| terms | GO; GO:0004843, GO:0061630, GO:0006513 and GO:0034517 | supports | The two enzyme activities, addition of one ubiquitin and selective turnover have distinct entries. The trait remains a separate node. |
| roles | RO; RO:0002327, RO:0002418, RO:0002213 and RO:0002212 | supports | The two proteins enable distinct activities. The ligase acts upstream of or within monoubiquitination. Opposite regulatory signs describe effects on the process of turnover. |
| relations | mappings/predicate_grounding.tsv; Confers and regulatory predicates | supports | The signed regulation predicates apply to processes. The process confers the phenotype. |
| proposal | proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv; METPO:2007700 | supports | The local proposal defines confers. The exactness report cannot resolve this proposed term against the upstream release. |

## Limits And Additional Notes

- Large-subunit turnover during nitrogen starvation in laboratory yeast. No inference to the small subunit, prevalence in nature or order relative to Rpl12 or Rsa1.
- The S288c entries serve as protein references. The study lists BY4741 and reporter derivatives. Their sequences were not independently authenticated.
- Modifying two adjacent lysines left residual signal. The genetic comparisons do not isolate a unique site or demonstrate purified substrate transfer. The 2014 XML, PDF and supplement describe one study.
- Kraft, Huang and Bostelmann-Arp were checked at abstract level. For the 2010 controls the main Figure 3 and relevant text were checked. No raw data or individual repeat measurements were available in these panels.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T021554Z-ribophagy-large-subunit
kind: record
repository: CultureBotAI/TraitMech
title: How does ubiquitin on Rpl25 regulate yeast ribophagy?
started_at: '2026-12-27T02:07:25Z'
finished_at: '2026-12-27T02:15:54Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the archived text, primary figures, control
    panels, reference proteins, ontologies and regenerated data. This is a self-review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The second ribophagy graph describes opposing effects of Ubp3 and Ltn1 on
  yeast 60S turnover. The Rpl25 comparison supports partial rescue and leaves direct
  substrate chemistry open.
scope:
  description: Reviewed the ribophagy record and the new seven-node, six-edge graph.
    The Rpl12 graph is unchanged. The previous review supplies its detailed assessment.
  selection: The large-subunit experiments identify a regulatory mechanism that can
    be represented without assuming an order relative to Rpl12.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000641
  exclusions:
  - target: New acquisition, stock sequencing and independent review of the earlier
      Rpl12 studies
    reason: This local self-review covers the new 60S regulation graph. Earlier evidence
      retains its recorded limits.
source:
  git_revision: 0097d0e35226970110e73f5736431af13b7a653e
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
    sha256: 26c980298bb441c33e25714009d4d3663c19b024242ee89202152356ea023f3b
    role: context
  - path: app/discussions/data.js
    sha256: 2154d41fe2a39def7703e467af2de1f5d0acd6750b27cd5ec2de285703952fa3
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
    sha256: 4adc111f5c57da405b96a77016412e9cdd6baab1b02d26aed1baef23ac129bb8
    role: context
  - path: data/traits/physiology/autophagic_glycogen_degradation.yaml
    sha256: 5743b605b8a18281d73ba1bfe4d31ea6a75ef3df1a9e44ee85a7bc7494dfca3b
    role: context
  - path: data/traits/physiology/ribophagy.yaml
    sha256: b0effdc357b0c0c31e3cebbe58d25fde0430c21036db5ba08a79483c15bf611e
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
  - path: history/records/ribophagy/2026-10-06T120038Z-codex-26fef7.yaml
    sha256: 1343612a230626e468299080c5b35f8b09dbeb5ec1ea80b00832ebc7913625bd
    role: context
  - path: history/records/ribophagy/2026-12-14T050646Z-codex-b84349.yaml
    sha256: bb5a0cc61765908f0d5f6911067426c6523e38cb49b1df307ba3a9802d9da955
    role: context
  - path: history/records/ribophagy/2026-12-27T020926Z-codex-4b048b.yaml
    sha256: 6dd2994a1bf3294c5c1a7213a93e09876d59d5d8979761e799631f72fb9eef04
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
    sha256: 031a24173b0e64be0b6d8c50690b976e0ef058e00e9c3cef4234953758a4d4c8
    role: context
  - path: pages/category/ecology.html
    sha256: 4f2ac5cfc6f7005a6067534f59ed76b048129df0e28690dcd3b3a98e28bc3d8a
    role: context
  - path: pages/category/environment.html
    sha256: 5082d94e9eeb218e1c8e9ee12b67231256b59d47ed4657ab9c929f1473d7c20a
    role: context
  - path: pages/category/genomics.html
    sha256: adea7d7555f6495b3a10099eff5d30f1b66db7a3ae683e98d3857614ca060e90
    role: context
  - path: pages/category/metabolism.html
    sha256: 0927b4d15f8e3f4b7b953ef175f1d96651cd986624029aa33d1a9f6e4aae7f95
    role: context
  - path: pages/category/morphology.html
    sha256: b8c616caba6f2ac02fe498141d9dcc006982cf546610996e4001fbd08d09d94d
    role: context
  - path: pages/category/observation.html
    sha256: 1278ce6de160e5e9a60f5442cb516ad8f4f508396b5008c879689aea3d0c4d14
    role: context
  - path: pages/category/other.html
    sha256: 9df14825126ec8e2fd614242150351c8191fbd97d990146de4880c9bba3e4157
    role: context
  - path: pages/category/physiology.html
    sha256: aa9402a66a93210a3e63338046cf57b66200df898f61e8cee760ba8a90f4873b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 713bb3d41a97158d84c03bbe1443f10a01c0b940132c6add79e3337a7851ee69
    role: context
  - path: pages/category/upper.html
    sha256: c552c6d48a13bd4d4214dc7ce50c0bc08328d42c034c867114026c0ec9da0e1b
    role: context
  - path: pages/data/traits.json
    sha256: d06f31b647122da424d48cdc5d878349bf3a68b59b72177d40c40f13b3e8607e
    role: context
  - path: pages/graph.html
    sha256: fbafb870e0c8f1c082ae499758e9445822a82eea2dd9bc9eb98321c522273cc0
    role: context
  - path: pages/index.html
    sha256: 0ba366f096b1ab24e37f4008e3f5d623ccd14a2430e568e68b658c7dd314eddd
    role: context
  - path: pages/map.html
    sha256: ef1c3944fc40758ce7af2c3a443b48b8b0e3656cfd4e6729351754be5b14946c
    role: context
  - path: pages/sequence-map.html
    sha256: 68ded07f6d76a1a2003f3a7f94db463c56d533bf7dc1de8a1ec4bcabfef14b8c
    role: context
  - path: pages/traits/physiology/ribophagy.html
    sha256: 741a88a99159d2ac42d2e298840bfc1005917a85f06f883eb557024fe9cd66b6
    role: context
  - path: pages/umap.html
    sha256: 11ca25b2384a0ee5fb3ca5045a90ddd232e806230a9defaa181942797e2763e5
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b5cf88e46b55d3fd5224e406813dec520204b0636a0912384129f7fedc62be0d
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0f89f16676e8f00a0ca2c4f6bb5accc509a704c445c5f03ecb006af76de171d6
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: dfe8946a00396a0c0312909b6de82d4d69a9c32cdcc83ff591800a139a936afb
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 3f2c4f368a7e160fa1cddaa30486e058028a73f4a950510acdbea3e5f1857108
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 1c4036489d6e25fab080fe78762e197d66ebb9095aaa5fd4a6466f4710ce0adc
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: d0bd655ebf4ac2b9ec53170e18d3bed72a158621b6febc7d402296168cc95da4
    role: context
  - path: research/ribophagy-causal-research-2026-12-14.md
    sha256: 3be0190523b727cd68384dc3b135d1933c2bb9b669a287123aaa82b1a3099dbf
    role: context
  - path: research/ribophagy-causal-sources-2026-12-14.json
    sha256: 4609bb19a687edf6a207ac2c485ec97c0a3a36b46e3a02c8cab8c6d1fa2b7bf8
    role: context
  - path: research/ribophagy-ubiquitin-research-2026-12-27.md
    sha256: c67d3c6d94fd3fda50d60de50fb8182d73dedfcd363ac3d1610ef8d4de5d6cb8
    role: context
  - path: research/ribophagy-ubiquitin-sources-2026-12-27.json
    sha256: bbb736ee69759e4f6cbdc84852ada108f3c884e3f77d5482acca0c2eda1ae9bb
    role: context
  - path: reviews/structured/20261214T052754Z-ribophagy-rpl12-adaptor/review.md
    sha256: 1432800e78ffe60bbdee3f99c7b8a902f1b0214d49445b62e99f3cdd5e894f76
    role: context
  - path: reviews/structured/20261214T052754Z-ribophagy-rpl12-adaptor/review.yaml
    sha256: 01d96eb3de41c75de116087b7adbfddaab3eb0f7e4e55c7392a031d704e33336
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_autophagy_trait.py
    sha256: e9d60ed8f467d30eb3b1e391f76dc48a6fe6379ff98fdb17bc8f004be9862151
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
  path: data/traits/physiology/ribophagy.yaml
  target_id: traitmech:000641
  label: ribophagy
  ownership_note: Review how Ltn1 and Ubp3 influence yeast large-subunit turnover.
    Preserve the independent Rpl12 graph.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained UniProt audit checked the merged inventory with 619 uses
    and no findings. An offline comparison verified both yeast entries against the
    archived responses.
  target_ids:
  - traitmech:000641
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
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
  - traitmech:000641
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
  - traitmech:000641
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
  - traitmech:000641
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 365 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000641
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_ribophagy_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000641
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000641
  command: just validate-strict data/traits/physiology/ribophagy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The single canonical yeast example remains unchanged.
  target_ids:
  - traitmech:000641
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
  - traitmech:000641
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed strict, snippet, grounding, taxon coverage, discussion
    and graph checks. The new graph has seven connected nodes and six edges. The earlier
    four-node graph is unchanged.
  target_ids:
  - traitmech:000641
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified thirteen excerpts against archived text. Checked Figures 1 to
    3 and S1 to S3 in the 2014 study and Figure 3 of the 2010 study. Verified the
    Ubp3 and Ltn1 entries, protein identities, taxa, versions and sequence checksums.
  target_ids:
  - traitmech:000641
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Verified the page, data projection, discussion entry, exactness report
    and graph reports. Ubp3 has a reviewed label and Ltn1 has a family identifier.
    The trait page shows the discussion rationale and excerpts. The data projection
    also preserves the discussion source notes. Changes to the priority table were
    confined to ribophagy.
  target_ids:
  - traitmech:000641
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
  - traitmech:000641
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 116 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000641
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-proteins
  name: local proteins
  status: passed
  required: true
  summary: Applied the maintained resolver to the two archived entries. The new rows
    match Q01477 and Q04781. All earlier rows are unchanged.
  target_ids:
  - traitmech:000641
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
  - traitmech:000641
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Ribophagy keeps the same priority action. Its score changes
    from 15 to 6 as two internally connected graphs replace the single three-edge
    graph.
  target_ids:
  - traitmech:000641
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/ribophagy.yaml
  locator: Ribophagy in yeast
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: The record now separates ubiquitin regulation of 60S turnover from the
    previous Rpl12 adaptor graph. The definition, parent and YT25 reporter example
    are unchanged.
  snapshot_sha256: b0effdc357b0c0c31e3cebbe58d25fde0430c21036db5ba08a79483c15bf611e
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261214T052754Z-ribophagy-rpl12-adaptor/review.yaml
  locator: Rpl12 and cargo selection
  accessed_at: '2026-12-27T02:15:54Z'
  support: context_only
  summary: The earlier review addresses the Rpl12 pathway, laboratory example and
    the limits on comparing reporter measurements across studies.
  snapshot_sha256: 01d96eb3de41c75de116087b7adbfddaab3eb0f7e4e55c7392a031d704e33336
- evidence_id: genetics
  kind: primary_source
  reference: doi:10.1083/jcb.201308139
  locator: Figure 1A–D on printed page 911
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: Without Ubp3, both Rpl5 and Rpl25 reporters show less cleavage and a smaller
    fraction of cells with vacuolar signal. Loss of Ltn1 relieves the delay in this
    background. Loss of Ltn1 alone gives a different comparison.
  snapshot_sha256: 13f3074b0d6a1ba820814e3ab782b6a454df58133528440a6c28272000719c05
- evidence_id: mark
  kind: primary_source
  reference: doi:10.1083/jcb.201308139
  locator: Figure 2A–C on printed page 912
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: The modified Rpl25 band weakens upon loss of Ltn1 or its RING domain and
    persists during starvation in cells lacking Ubp3. Denaturing recovery supports
    conjugation. These measurements do not isolate a direct enzymatic reaction.
  snapshot_sha256: 13f3074b0d6a1ba820814e3ab782b6a454df58133528440a6c28272000719c05
- evidence_id: sites
  kind: primary_source
  reference: doi:10.1083/jcb.201308139
  locator: Figure 3A–E on printed page 913
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: The two substitutions together reduce modification and partly restore processing
    and localization without Ubp3. Endogenous Rpl3 loss also increases. Mex67 declines
    and each protein is compared with its own starting abundance.
  snapshot_sha256: 13f3074b0d6a1ba820814e3ab782b6a454df58133528440a6c28272000719c05
- evidence_id: limits
  kind: primary_source
  reference: doi:10.1083/jcb.201308139
  locator: Discussion of Figures 3 and 5, yeast strains and reporter assays
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: The authors qualify direct substrate assignment and propose several possible
    steps at which a mark could slow turnover. Their model does not identify the affected
    receptor. The strain table includes BY4741.
  snapshot_sha256: a378450cc7ed7d0cdc6930fc5787db78f1898452a3dbf47c057bd76e5991eb48
- evidence_id: supplement
  kind: primary_source
  reference: source:riboph-ossareh2014supp:original
  locator: Figures S1–S3
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: The Ltn1 comparison includes GFP-Atg8. The modification of Rpl5 lacks the
    dependence seen for Rpl25. Figure S3A combines a new comparison with data from
    Figure 3C. It reports no extra rescue when both changes are present.
  snapshot_sha256: 988dc2e90ad84fce4e59c74e3eb1eaca64b1e4cd3517008dc47af7cc3fcd91cb
- evidence_id: cytosol
  kind: primary_source
  reference: doi:10.1038/embor.2010.74
  locator: Results and caption of Figure 3
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: The 2010 paper reports delayed Rpl25 processing without a significant change
    in Hog1 turnover in the single mutants. Combining the two losses did not give
    a significant additional delay.
  snapshot_sha256: 830ac4191afcef42e5d9baedff248e8450160272550818039ca84a2106ac6845
- evidence_id: control-image
  kind: primary_source
  reference: source:pmc:PMC2897114-f3-jpg
  locator: Figure 3B–D
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: Panel C quantifies Rpl25 processing. The Hog1 blot in D shows a late cleaved
    product, with no matching plot in that panel. The significance claim comes from
    the Results.
  snapshot_sha256: 8504afcafb10548e3c68100c80ba151e59913772a70eece211530fc3b6171888
- evidence_id: screen
  kind: primary_source
  reference: doi:10.1038/ncb1723
  locator: PubMed 18391941, abstract
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: Large subunits accumulated in cells lacking Ubp3 or Bre5 despite general
    autophagy. The screen implicates the enzymatic activity of the complex in selective
    ribosome turnover.
  snapshot_sha256: ffbb1ebeae2b88be3faaa33e2b0242b0c9609f49e0e84c7e3db4e17d83045a5d
- evidence_id: enzyme
  kind: primary_source
  reference: doi:10.1016/j.jmb.2026.170136
  locator: PubMed 43154426, abstract
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: Isolated Ubp3 and its catalytic domain had activity in vitro without Bre5.
    These measurements leave Bre5 involvement in substrate recognition inside yeast
    open.
  snapshot_sha256: 398f7c0e0ca7c2adc08ee068860afddb49ca3222b80c08ac7588ea540b2dace0
- evidence_id: bulk
  kind: primary_source
  reference: doi:10.15252/embj.201489083
  locator: PubMed 25468960, abstract
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: Bulk delivery and vacuolar processing of RNA can take place during starvation.
    Subsequent cleavage by Rny1 cannot identify the selective contribution.
  snapshot_sha256: b8378936045fe5da8f3f1e8bcddc69def4007fe7b30fefea76487a18e3360e47
- evidence_id: ubp
  kind: database
  reference: source:uniprot:Q01477-json
  locator: ubpentry
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: Reviewed Q01477. Verified UBP3, YER151C, S288c proteome, versions, sequence
    digest, domain and cysteine-type deubiquitinase annotation.
  snapshot_sha256: 57201630c772380119e6a993078a422629185306c8df495de6fbb96524f889ea
- evidence_id: ltn
  kind: database
  reference: source:uniprot:Q04781-json
  locator: ltnentry
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: Reviewed Q04781. Verified RKR1, synonym LTN1, YMR247C, S288c proteome,
    versions, sequence digest, ligase activity and family.
  snapshot_sha256: 66334ec5303b239a89af3b3324e716e5df71e7aa2710474d51fef9e28492542a
- evidence_id: domain
  kind: database
  reference: source:interpro:IPR028889-json
  locator: ubpfamily
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: IPR028889 identifies a catalytic domain shared by multiple ubiquitin proteases.
    Retain a reviewed label for Ubp3.
  snapshot_sha256: 04f6adb673202e47777a6c98471b98ff99eca4b8b653aac083b3e90cc0ee4395
- evidence_id: family
  kind: database
  reference: source:interpro:IPR039795-json
  locator: ltnfamily
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: IPR039795 identifies listerin family proteins. The role in ribophagy requires
    yeast experiments.
  snapshot_sha256: fb8c3d6c6a989766873bc0544b5ee5e158835f389577e6676abf9f809129693b
- evidence_id: go-ubp
  kind: database
  reference: source:ols:GO0004843-json
  locator: GO0004843
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: Checked the active molecular function and label against the archived GO
    vocabulary.
  snapshot_sha256: 4fe55d75565dc801cd3908b81ce1b82fda291971591fe6cfa4b677927ec57ee1
- evidence_id: go-ribo
  kind: database
  reference: source:ols:GO0034517-json
  locator: GO0034517
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: Checked the active biological process and label. Use the TraitMech identifier
    for the phenotype.
  snapshot_sha256: 8fa248deb192e763900d8ba5747d824686205e8fc7d0af34d118983e0cdf5f8a
- evidence_id: terms
  kind: authority
  reference: GO
  locator: GO:0004843, GO:0061630, GO:0006513 and GO:0034517
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: The two enzyme activities, addition of one ubiquitin and selective turnover
    have distinct entries. The trait remains a separate node.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: roles
  kind: authority
  reference: RO
  locator: RO:0002327, RO:0002418, RO:0002213 and RO:0002212
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: The two proteins enable distinct activities. The ligase acts upstream of
    or within monoubiquitination. Opposite regulatory signs describe effects on the
    process of turnover.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: relations
  kind: authority
  reference: mappings/predicate_grounding.tsv
  locator: Confers and regulatory predicates
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: The signed regulation predicates apply to processes. The process confers
    the phenotype.
  snapshot_sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
- evidence_id: proposal
  kind: authority
  reference: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
  locator: METPO:2007700
  accessed_at: '2026-12-27T02:15:54Z'
  support: supports
  summary: The local proposal defines confers. The exactness report cannot resolve
    this proposed term against the upstream release.
  snapshot_sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
assessments:
- assessment_id: identity
  area: identity
  topic: Which phenotype do the yeast comparisons support?
  outcome: supported
  summary: Selective autophagic turnover of the large subunit is sufficient for ribophagy.
    The data do not require the same response for 40S subunits. The earlier Rpl12
    example remains intact.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - record
  - prior
  - screen
  - go-ribo
- assessment_id: selectivity
  area: scope
  topic: Can bulk autophagy account for every observation?
  outcome: supported
  summary: The Hog1 comparison and preservation of general autophagy support a selective
    contribution alongside bulk turnover. Neither control quantifies all cargo. RNA
    cleavage alone cannot identify selection.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - screen
  - cytosol
  - control-image
  - supplement
  - bulk
- assessment_id: regulation
  area: graph
  topic: When does Ltn1 slow turnover?
  outcome: supported
  summary: Loss of Ltn1 relieved the delay in both large-subunit reporters when Ubp3
    was absent. The effect of losing Ltn1 alone was small. The graph represents the
    conditional comparison.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - genetics
  - supplement
  - screen
  - roles
- assessment_id: substrate
  area: graph
  topic: What connects modification to 60S turnover?
  outcome: supported
  summary: The RING comparison and denaturing capture implicate Ltn1 in Rpl25 modification.
    Changing K74 and K75 together reduced the signal and partly restored turnover.
    A change in Rpl3 supports an effect beyond the tagged protein. The Rpl5 result
    cautions against assuming that every reporter carries the relevant mark.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - mark
  - sites
  - supplement
  - limits
- assessment_id: cofactor
  area: consistency
  topic: Does isolated Ubp3 require Bre5?
  outcome: supported
  summary: The in vitro experiments show activity in the absence of Bre5. The cellular
    screen concerns the selective pathway in yeast. How the partners select substrates
    and whether Ubp3 directly cleaves ubiquitin from native Rpl25 remain unresolved.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - enzyme
  - screen
  - limits
  - mark
- assessment_id: grounding
  area: grounding
  topic: What do the two reference entries identify?
  outcome: supported
  summary: Q01477 and Q04781 identify the S288c proteins at YER151C and YMR247C. LTN1
    is a synonym of RKR1. IPR039795 identifies the listerin family. IPR028889 covers
    only a domain, so Ubp3 retains a reviewed label. Neither entry authenticates the
    reporter stocks.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - ubp
  - ltn
  - family
  - domain
  - go-ubp
  - terms
  - limits
- assessment_id: endpoints
  area: graph
  topic: How do the processes connect to the trait?
  outcome: supported
  summary: Both enzyme assignments have experimental support. The positive and negative
    effects concern selective turnover. The graph uses the proposed confers relation
    for the process leading to the trait. No edge orders this branch relative to Rpl12
    or Rsa1.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - roles
  - relations
  - proposal
  - terms
  - genetics
  - prior
- assessment_id: trace
  area: provenance
  topic: Can the comparisons be checked?
  outcome: supported
  summary: Thirteen excerpts were matched to the archived article, abstracts and 2010
    text. The review distinguishes measures of cleavage from cell counts and endogenous
    protein loss. It treats Figure 3C and the repeated bars in Figure S3A as shared
    evidence.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - record
  - genetics
  - sites
  - control-image
  - supplement
findings: []
actions: []
links:
- research/ribophagy-ubiquitin-sources-2026-12-27.json
- research/ribophagy-ubiquitin-research-2026-12-27.md
- history/records/ribophagy/2026-12-27T020926Z-codex-4b048b.yaml
- reviews/structured/20261214T052754Z-ribophagy-rpl12-adaptor/review.yaml
limitations:
- Large-subunit turnover during nitrogen starvation in laboratory yeast. No inference
  to the small subunit, prevalence in nature or order relative to Rpl12 or Rsa1.
- The S288c entries serve as protein references. The study lists BY4741 and reporter
  derivatives. Their sequences were not independently authenticated.
- Modifying two adjacent lysines left residual signal. The genetic comparisons do
  not isolate a unique site or demonstrate purified substrate transfer. The 2014 XML,
  PDF and supplement describe one study.
- Kraft, Huang and Bostelmann-Arp were checked at abstract level. For the 2010 controls
  the main Figure 3 and relevant text were checked. No raw data or individual repeat
  measurements were available in these panels.
tags:
- microbiology
- autophagy
- proteins
```
