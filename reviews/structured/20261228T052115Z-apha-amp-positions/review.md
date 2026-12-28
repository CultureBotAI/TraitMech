# Hydrolysis of two AMP isomers by the K-12 acid phosphatase AphA

- Review: 20261228T052115Z-apha-amp-positions
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T05:09:00Z
- Finished UTC: 2026-12-28T05:21:15Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

AphA hydrolyzes both linear AMP isomers. Separate activity nodes preserve the position of the phosphate while sharing adenosine and phosphate as products. The two activity tables do not establish a single rate ratio. The soil assays leave the AS-BI catalyst unidentified.

## Scope And Provenance

Complete acid phosphatase activity record, both examples, all five discussions, all ten nodes, twelve edges, protein reference, history and corresponding products.

Selection: Review the measured substrate range and its limits in the single record that links the AphA protein to acid phosphatase activity.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c18c1b1a6125380c7a1bc008b09bf0c03ddfc278.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000142 | data/traits/physiology/acid_phosphatase_activity.yaml | maintained | acid phosphatase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000142 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000142 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000142 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000142 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000142 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000142 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000142 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000142 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000142 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000142 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000142 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000142 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000142 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000142 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000142 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000142 | The new discussion links the two tables and the unresolved rate comparison. |
| validate history | passed | True | traitmech:000142 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000142 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000142 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000142 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000142 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000142 | All 418 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000142 | All 2,055 history links passed. |
| strict recheck | passed | True | traitmech:000142 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000142 | All 997 examples passed structural checks. The separate taxonomy check resolved their identifiers. |
| record | passed | True | traitmech:000142 | All 20 snippets match. Twelve belong to graph edges, two to the protein example, two to the record and four to the discussion evidence. |
| candidate | passed | True | traitmech:000142 | The revised candidate passed graph, snippet, anchor and domain audits. Independent assertions detected swapped isomers, a shared substrate, an omitted edge, a displaced product, a missing citation and a repeated node. |
| source check | passed | True | traitmech:000142 | Both routes yield adenosine and phosphate. Rereading Table 1 confirms the reported numbers in the extracted text but leaves the original printed values open. |
| rendered | passed | True | traitmech:000142 | The two activities and the measured inputs appear separately. The rate discussion links to the graph. Only the acid phosphatase record changed in the export. |
| taxonomy | passed | True | traitmech:000142 | The hierarchy places MG1655 under K-12. All 997 examples resolved. The 88 existing label differences occur elsewhere. |
| qc | passed | True | traitmech:000142 | Offline QC passed with two existing ENIGMA license warnings. |
| committed inputs | passed | True | traitmech:000142 | All 122 recorded inputs match the local source commit. |
| Two previously failing priority assertions | failed | False | traitmech:000142 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | traitmech:000142 | Only the acid phosphatase row changed. Its graph now has ten nodes and twelve edges. The same twenty salt and pH recommendations occur on both revisions. |

## Scientific And Domain Assessments

### Which level does the record represent?

identity: supported. Targets: traitmech:000142.

A cell that makes an active acid phosphatase exhibits the phenotype. The broad parent and proposed mapping remain appropriate. GO:0003993 describes its molecular basis and does not replace the phenotype.

### Which strain supplied the measured enzyme?

evidence: supported. Targets: traitmech:000142.

The new example identifies K-12 with its MG1655 substrain. The cited gene study, strain comments and hierarchy agree. The expression host in section 2.1 cannot identify the source by itself. The reviewed reference does not authenticate the experimental stock.

### How does the enzyme confer the trait?

graph: supported. Targets: traitmech:000142.

Edges 0 and 11 link the family through acid phosphatase activity to the phenotype. The cited acidic optimum and the measurements at pH 6 support this representative route. The protein need not account for every positive isolate.

### Which substrate feeds the 5′ activity?

graph: supported. Targets: traitmech:000142.

Edges 1–5 connect the enzyme to GO:0008253 and specify 5′-AMP and water as inputs. The authors report adenosine and phosphate at both substrate concentrations.

### Which substrate feeds the 3′ activity?

graph: supported. Targets: traitmech:000142.

Edges 6–10 connect the same enzyme to GO:0008254. In Table 2 only the 5 mM row refers to 3′-AMP. The graph does not combine the two substrates or imply phosphate migration.

### How were the reference forms checked?

grounding: supported. Targets: traitmech:000142.

All ten nodes have distinct identifiers. Both AMP inputs balance with the same water and products. Hydrogenphosphate is a reference ionic form. The authors measured neither the water consumed nor the distribution of ions.

### What efficiency comparison is justified?

quantity: unknown. Targets: traitmech:000142.

The displayed 3′-AMP constants give about 3.67 × 10⁷ M⁻¹ s⁻¹ compared with 4.1 × 10⁷ in the extraction. The calculation uses an inhibition estimate. A comparison of product formation rates in Table 2 cannot settle this discrepancy. The record keeps the question open.

### What remains unresolved?

scope: supported. Targets: traitmech:000142.

The 3′ and 5′ results support the product identities. They do not assign activity on Naphthol AS-BI phosphate. The weak readings in the soil panel and the disagreement over glucose 6-phosphate warrant separate treatment. The role in nutrition and exact phenotype mapping remain open.

### Was the rendered record checked against the local inputs?

provenance: supported. Targets: traitmech:000142.

The evidence inventory distinguishes the article extraction from the native abstract, ontology and protein records. The per-record event, history item and generated files agree with the local commit.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/acid_phosphatase_activity.yaml; Definition, examples, five discussions and apha_acid_phosphatase_mechanism | supports | The record separates the phenotype of producing an active enzyme from its catalytic functions. The K-12 example identifies the source of the measured enzyme. |
| previous | reviews/structured/20261212T235816Z-acid-phosphatase-apha-hydrolysis/review.yaml; Previous full record review | supports | The earlier six-edge graph followed 5′-AMP alone. The open questions about physiological dependence and database specificity still apply. |
| gene | DOI:10.1111/j.1574-6968.1997.tb10192.x; Thaller et al., abstract, opening sentences | supports | Cloning and expression evidence links the MG1655 chromosomal gene to the class B acid phosphatase. |
| protein | UniProtKB:P0AE22; Reviewed entry 148, sequence 1, references 2 and 8, function and proteome | supports | Both citation comments specify K-12 MG1655. The function summary and the activity table differ over glucose 6-phosphate. |
| family | InterPro:IPR010025; Family metadata and associated GO terms | supports | The family has an acid phosphatase annotation. The example supplies evidence for this member and these particular substrates. |
| methods | DOI:10.1016/j.bbapap.2005.08.028; Archived article text, sections 2.1 through 2.3 | supports | DH5α produced the recombinant enzyme. The authors identified nucleosides by chromatography and measured phosphate in a separate kinetic assay. The low concentration constants come from competition against pNPP. |
| products | DOI:10.1016/j.bbapap.2005.08.028; Section 3.2 and Table 2, AMP rows at 0.5 and 5 mM, compared with Table 3 | supports | The two 5′-AMP rows and the 3′-AMP row each give adenosine and inorganic phosphate. Transfer to adenosine involved a separate donor. |
| kinetics | DOI:10.1016/j.bbapap.2005.08.028; Table 1, AMP and glucose 6-phosphate rows and footnotes | partial | Both linear AMP substrates showed turnover. The displayed 3′-AMP quotient differs from the reported efficiency. The authors also report low glucose 6-phosphate activity. |
| go | GO release 2026-07-26; GO:0003993, GO:0008253 and GO:0008254 | supports | Acid phosphatase describes a broad function. The other definitions distinguish hydrolysis of a 5′ phosphate from hydrolysis of a 3′ phosphate on a ribonucleotide. |
| chebi | ChEBI 254; CHEBI:60880, CHEBI:456215, CHEBI:15377, CHEBI:16335 and CHEBI:43474 | supports | The AMP dianions have different structures. Their formulas and charges agree. Both hydrolyses balance when water is included. |
| taxonomy | NCBI Taxonomy 2026-07-12; NCBITaxon:511145 and NCBITaxon:83333 | supports | The substrain MG1655 is a child of the K-12 taxon. Both names were checked against the local taxonomy. |
| soil | DOI:10.1155/2021/8888641; Mekonnen et al., abstract, Table 2 and footnote | supports | All three selected isolates have acid phosphatase positives and weak AS-BI positives. The test panel does not identify the responsible protein. |
| definition | DOI:10.1128/JB.182.23.6850-6853.2000; Indexed abstract quoted in evidence[0] | supports | The separate example in the record supports the occurrence of acid phosphatase activity without assigning the K-12 mechanism to that example. |
| calculations | research/acid_phosphatase_activity-amp-sources-2026-12-28.json; Reference chemistry, selected table rows and comparison | supports | Position distinguishes the two separate reactions. Rate comparisons depend on the measurement and denominator. |
| display | pages/traits/physiology/acid_phosphatase_activity.html; Rendered graph, source example, history and discussion link | supports | The record page shows both functions and identifies the source and expression host separately. |

## Limits And Additional Notes

- Author self-review. There has been no independent scientific sign-off.
- The 2006 article was available as overlapping text extractions. Original page images and raw measurements were unavailable. The gene and definition studies were checked at abstract level.
- The rate comparison remains unresolved. The two GO terms describe measured chemistry and do not claim new annotations made by UniProt.
- Two optional priority assertions fail on both revisions with the same salt and pH recommendations.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T052115Z-apha-amp-positions
kind: record
repository: CultureBotAI/TraitMech
title: Hydrolysis of two AMP isomers by the K-12 acid phosphatase AphA
started_at: '2026-12-28T05:09:00Z'
finished_at: '2026-12-28T05:21:15Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the committed record, substrate and product
    rows, taxonomic assignment and reference chemistry.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: AphA hydrolyzes both linear AMP isomers. Separate activity nodes preserve
  the position of the phosphate while sharing adenosine and phosphate as products.
  The two activity tables do not establish a single rate ratio. The soil assays leave
  the AS-BI catalyst unidentified.
scope:
  description: Complete acid phosphatase activity record, both examples, all five
    discussions, all ten nodes, twelve edges, protein reference, history and corresponding
    products.
  selection: Review the measured substrate range and its limits in the single record
    that links the AphA protein to acid phosphatase activity.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000142
  exclusions:
  - target: Other records and enzyme families
    reason: The substrate evidence concerns the K-12 enzyme. The adjacent AS-BI record
      supplies context only.
  - target: Raw measurements and original 2006 page images
    reason: The current archive contains article text and table cells for this study.
source:
  git_revision: c18c1b1a6125380c7a1bc008b09bf0c03ddfc278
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
    sha256: 0b281ef6584323be46728c76d41ce45f792ef550bc4ac1267ceebeca7c5c6944
    role: context
  - path: app/dashboard/priority.json
    sha256: e783c7ae54741eaa4287ae2a65de32992ba6ef684373b71977036e414558e1b4
    role: context
  - path: app/discussions/data.js
    sha256: 4c7d26c55f5504f4d45961a75e416d72e5d83f96dc9533a7fec1df8c8f7ed714
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 5d79eea7c14eb5c6c77a3d43b07c057890b5b5f1f968fea18a18442ea9df5619
    role: context
  - path: data/traits/physiology/acid_phosphatase_activity.yaml
    sha256: f46f392bc5a66f005e6eb45b3737c21ff1f5255a5153b752095a86585d79ce95
    role: target
  - path: data/traits/physiology/alkaline_phosphatase_activity.yaml
    sha256: f7ea077a2c105edb73eb6276dc2d013b7321858eacedfc7fcc23e9f36ad91ada
    role: context
  - path: data/traits/physiology/naphthol_as_bi_phosphohydrolase_activity.yaml
    sha256: 5f31c64fc585a4f7f29b999f37051fc91e899204f11d2dd700b7b03b488213c7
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
  - path: history/records/acid_phosphatase_activity/2026-09-11T162137Z-codex-c51f76.yaml
    sha256: 9bdbf505c0dfd816ed498ab51798c9870cfaa02ace1a2bc4d138e318ffa54c43
    role: context
  - path: history/records/acid_phosphatase_activity/2026-12-12T233932Z-codex-b719da.yaml
    sha256: 3fcdeceee110d231d8f90360f4835ccb23c8eabd9ff34aca9b8639b2f58d8549
    role: context
  - path: history/records/acid_phosphatase_activity/2026-12-28T051339Z-codex-715e63.yaml
    sha256: 8f8fcc80123ee891cab7a63735034512c1b2de01ce9db1231ca1dffc9751ff1b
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
    sha256: 6a4bb81f3ffc9872d8f911e58d779f806221b540ebf60c3fa9a7f7c95c7af04b
    role: context
  - path: pages/category/ecology.html
    sha256: bc00c80b87be15c142646e1568fdce39de04520f0aaa2e3d9ad857bc36d365b8
    role: context
  - path: pages/category/environment.html
    sha256: 3372f59c315b715aa1e57ae9c665387f778847e06ffd274492580c0f42b103aa
    role: context
  - path: pages/category/genomics.html
    sha256: d414df7242864355fe8ff3da68e715af3a73edb1a9c0aedc3c619809b9356a19
    role: context
  - path: pages/category/metabolism.html
    sha256: 1dd6fa39bdc9533cd0ea7278a861b0bf54bbaf3049bab30fb472ed758260f304
    role: context
  - path: pages/category/morphology.html
    sha256: 2fbe3acf475f4b4b16874ca15a85eca3108990b2d109249b0ed75d866e96bf49
    role: context
  - path: pages/category/observation.html
    sha256: ff21b5707e11e5f75feced1550aad2ccfad81466cec72fdbe4b1cb70cc65ce7d
    role: context
  - path: pages/category/other.html
    sha256: 93ae64f7f25d172aea7fba5eb8ff080dff441f9bb0a6ca52b6d0a21690962162
    role: context
  - path: pages/category/physiology.html
    sha256: 42ac8dba7207995b8cd4d3e625448371561c6298289a5fe4ede59bb24031f192
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b90bca817a2746bd22533ea3deadd1c916282c70b2b8e8a29efe7430bfd048c1
    role: context
  - path: pages/category/upper.html
    sha256: 00e6038bff2ed093a4ec02f58210c4035f8030498d4ff741fde80b134e398bb3
    role: context
  - path: pages/data/traits.json
    sha256: a9815641aeb45631b6dea4dac115f356e897169931f2ca01d8151c5807520bb4
    role: context
  - path: pages/graph.html
    sha256: f1bbeac98dbe3edbf27e8214bbed49df7947ee14cfa990cf85a3c23b3767b8fc
    role: context
  - path: pages/index.html
    sha256: 3dbc73b0688a38ea933dd1fdf86710f31c41646ad029cec03fc299679289f79d
    role: context
  - path: pages/map.html
    sha256: ac6db94b47a190f5d03c0e6f5606dcfd81e4a28dc4b4018491bee896433dfd6c
    role: context
  - path: pages/sequence-map.html
    sha256: c472dac3887c24c0160a5952f57d469abec3963f5527562d56a9947b1af12994
    role: context
  - path: pages/traits/physiology/acid_phosphatase_activity.html
    sha256: e810bbbb8c421c4c516c3d333962dea41b5d61d44c7573faaa4f671bc76f2377
    role: context
  - path: pages/umap.html
    sha256: bd767d65d22f04cdcec8d55b4e21c6162938387039f0b9954a7188c319451df4
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: c7226030256ea03b916e772260cbbc9bf11e937b2bbe9b504799d0f7380e7d4f
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 3017fb19a51725beb6abf0dabaaf21802dc0a6480f8167f9ba03e7479bba3cdd
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 97792626c86d84083bb59b5779218830ba09dac317b17d620e49c7244172f118
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b37d0e44ae49e16a92eda055050817ccba4a67691892fd3caf5116dd6bed19d6
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 9555a6bfadbd20b7158398c1bf2dc2ab72334d10760fe6791896083a435502d7
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 59ba8e288ada26ad52e48331f1568c1dc2cfd9a0f13a983570141c3805d7841f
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
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/acid_phosphatase_activity-amp-research-2026-12-28.md
    sha256: 3a96bf40fa6228f2deba6fcb6144cf765e6e0b4d5fc1a40f399d8f7596bec869
    role: context
  - path: research/acid_phosphatase_activity-amp-sources-2026-12-28.json
    sha256: 577bb83c37fe665d3571908f68498af07cd77dd4711449fb9ffeaeb399ba7cef
    role: context
  - path: research/acid_phosphatase_activity-causal-research-2026-12-12.md
    sha256: fae0028cede680a0969fc256209260720f3806e351f11c267b5b03a519d59f70
    role: context
  - path: research/acid_phosphatase_activity-causal-sources-2026-12-12.json
    sha256: 5fd95bf71d587e98884319e55e69487fe04ef8e715f57eae25d2cc6430ed95df
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bands-research-2026-12-27.md
    sha256: a7d5fe0e90b0256191c1e0a97e24895692e46047f6ffad66a3e5ce2a4908ca77
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bands-sources-2026-12-27.json
    sha256: bcf0b305060af1759a67e777e47f6da5083d1bdc1ef8866278c6708c2526816d
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bonds-research-2026-12-27.md
    sha256: 423ce5d9fe9eec874fdf5a443b78db73a71e1dd287e2ffd016737d430add7d42
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-bonds-sources-2026-12-27.json
    sha256: c74ece1aac7e01463aaf41593e481bc7aea1bc56e5b7e43d89ed70953ebb1514
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-causal-research-2026-12-13.md
    sha256: 5289070de834fdeb98bb01ef08501d79d9bc3b0901bbee75228fb2a7376eb132
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-causal-sources-2026-12-13.json
    sha256: f913e68c20a37df9970bdadc2295ad7e1b69c6442f4745607a453678183be5d9
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-mechanism-followup-2026-12-18.json
    sha256: 58e4e30b33a3f0d445e5890cf34bb61c4ce4f271e3a998dd931240117ee29cf0
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-mechanism-followup-2026-12-18.md
    sha256: 66a61c2344663717245936144c8a5c5c0775895bb7da14767fe27b4d9a247011
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-reporter-research-2026-12-26.md
    sha256: f07397f3d6e5e648cd187af5b36abf869a5625932cd51434165e0ff6f66fe44e
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-reporter-sources-2026-12-26.json
    sha256: 396584c3b8281986aca5e9a0b988a2de0067f7dc536d0ed1957cdb6e7c7173db
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-specificity-research-2026-12-27.md
    sha256: bc1404d631d50e5912fd4e851831955d12065c5ca7a41d38a954565370cb8c07
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-specificity-sources-2026-12-27.json
    sha256: 4d2beb89532ac8530a53a2a7699e9340e823510ea3d609bd916a767c1531ae22
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-utex635-research-2026-12-27.md
    sha256: d9c606c445a89c229c4b909ae9ac1e2b318b83db6b9b3dd3e60eaab509eaf624
    role: context
  - path: research/naphthol_as_bi_phosphohydrolase_activity-utex635-sources-2026-12-27.json
    sha256: 1169fb59456ae7e1c4efb66f23e0826cc54e93493d8334ab19f48a413b33e471
    role: context
  - path: reviews/structured/20261212T235816Z-acid-phosphatase-apha-hydrolysis/review.md
    sha256: 496a9d5505c546b113219f29c1b107ecad01d3a85fddeaa0bbed609fbffb8cf9
    role: context
  - path: reviews/structured/20261212T235816Z-acid-phosphatase-apha-hydrolysis/review.yaml
    sha256: 715b201a1601ff462bada6649f849e44cae752ac75af4d3611f925a7eefea793
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_acid_phosphatase_activity_trait.py
    sha256: 8be95ca34da1d280b856229e37afde072321a9fe731d61433b1068bfc3f3718f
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
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: tests/test_new_history_record.py
    sha256: 16787978d841ab9f0090082a1c80f3c519da283bcf7d20500fa695b37121dd96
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
  - path: tests/test_validate_history_links.py
    sha256: 3292b187a91232f4d79cf96226cbb4851d481e79821270576583950323fd7d63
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
  target_id: traitmech:000142
  path: data/traits/physiology/acid_phosphatase_activity.yaml
  label: acid phosphatase activity
  ownership_note: Check substrate, position and product evidence for acid phosphatase.
    Determine whether the enzyme measurements also support hydrolysis of the Naphthol
    AS-BI reporter.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - traitmech:000142
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The new discussion links the two tables and the unresolved rate comparison.
  target_ids:
  - traitmech:000142
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000142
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
  - traitmech:000142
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
  - traitmech:000142
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000142
  command: just validate data/traits/physiology/acid_phosphatase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000142
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 418 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000142
  command: uv run --offline pytest -q --tb=short tests/test_curation_event.py tests/test_new_history_record.py
    tests/test_validate_history_links.py tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py
    tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py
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
  summary: All 2,055 history links passed.
  target_ids:
  - traitmech:000142
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000142
  command: just validate-strict data/traits/physiology/acid_phosphatase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 997 examples passed structural checks. The separate taxonomy check
    resolved their identifiers.
  target_ids:
  - traitmech:000142
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: record
  name: record
  status: passed
  required: true
  summary: All 20 snippets match. Twelve belong to graph edges, two to the protein
    example, two to the record and four to the discussion evidence.
  target_ids:
  - traitmech:000142
  command: Recheck the archived sources against every snippet in the committed record
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The revised candidate passed graph, snippet, anchor and domain audits.
    Independent assertions detected swapped isomers, a shared substrate, an omitted
    edge, a displaced product, a missing citation and a repeated node.
  target_ids:
  - traitmech:000142
  command: Check the isolated candidate and six variants against the stated reaction
    constraints
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Both routes yield adenosine and phosphate. Rereading Table 1 confirms the
    reported numbers in the extracted text but leaves the original printed values
    open.
  target_ids:
  - traitmech:000142
  command: Read both tables independently as HTML cells, compare AMP rows and balance
    the alternatives
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The two activities and the measured inputs appear separately. The rate
    discussion links to the graph. Only the acid phosphatase record changed in the
    export.
  target_ids:
  - traitmech:000142
  command: Compare the rendered page, graphs, export, dashboard and discussion index
    with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: The hierarchy places MG1655 under K-12. All 997 examples resolved. The
    88 existing label differences occur elsewhere.
  target_ids:
  - traitmech:000142
  command: Check the K-12 parent link and resolve examples in the pinned NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Offline QC passed with two existing ENIGMA license warnings.
  target_ids:
  - traitmech:000142
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 122 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000142
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-assertions
  name: Two previously failing priority assertions
  status: failed
  required: false
  summary: Both tests expect zero recommendations to combine records. They fail on
    the source parent and on this revision, with the same 20 recommendations concerning
    salt and pH.
  target_ids:
  - traitmech:000142
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the acid phosphatase row changed. Its graph now has ten nodes and
    twelve edges. The same twenty salt and pH recommendations occur on both revisions.
  target_ids:
  - traitmech:000142
  command: Compare the complete prioritization tables and rendered HTML on both revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/acid_phosphatase_activity.yaml
  locator: Definition, examples, five discussions and apha_acid_phosphatase_mechanism
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: The record separates the phenotype of producing an active enzyme from its
    catalytic functions. The K-12 example identifies the source of the measured enzyme.
  snapshot_sha256: f46f392bc5a66f005e6eb45b3737c21ff1f5255a5153b752095a86585d79ce95
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261212T235816Z-acid-phosphatase-apha-hydrolysis/review.yaml
  locator: Previous full record review
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: The earlier six-edge graph followed 5′-AMP alone. The open questions about
    physiological dependence and database specificity still apply.
  snapshot_sha256: 715b201a1601ff462bada6649f849e44cae752ac75af4d3611f925a7eefea793
- evidence_id: gene
  kind: primary_source
  reference: DOI:10.1111/j.1574-6968.1997.tb10192.x
  locator: Thaller et al., abstract, opening sentences
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: Cloning and expression evidence links the MG1655 chromosomal gene to the
    class B acid phosphatase.
  snapshot_sha256: 1da05db19cbaf745c6e597c34934ee10663ef98892f98659b8c3a6e01871f9f3
- evidence_id: protein
  kind: database
  reference: UniProtKB:P0AE22
  locator: Reviewed entry 148, sequence 1, references 2 and 8, function and proteome
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: Both citation comments specify K-12 MG1655. The function summary and the
    activity table differ over glucose 6-phosphate.
  snapshot_sha256: 534c075289009d1a46cf729d400205de16847fe5973a6f91e0556f4ee49b2eff
- evidence_id: family
  kind: database
  reference: InterPro:IPR010025
  locator: Family metadata and associated GO terms
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: The family has an acid phosphatase annotation. The example supplies evidence
    for this member and these particular substrates.
  snapshot_sha256: 43cb9f620b05d7892977143d9e8519344effc8cfc22704979df181a43e4ee6ee
- evidence_id: methods
  kind: primary_source
  reference: DOI:10.1016/j.bbapap.2005.08.028
  locator: Archived article text, sections 2.1 through 2.3
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: DH5α produced the recombinant enzyme. The authors identified nucleosides
    by chromatography and measured phosphate in a separate kinetic assay. The low
    concentration constants come from competition against pNPP.
  snapshot_sha256: f76b6f680d636c3c2fc8a460559083ab6627c59c5ab1e15cf51e1e9517264733
- evidence_id: products
  kind: primary_source
  reference: DOI:10.1016/j.bbapap.2005.08.028
  locator: Section 3.2 and Table 2, AMP rows at 0.5 and 5 mM, compared with Table
    3
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: The two 5′-AMP rows and the 3′-AMP row each give adenosine and inorganic
    phosphate. Transfer to adenosine involved a separate donor.
  snapshot_sha256: f76b6f680d636c3c2fc8a460559083ab6627c59c5ab1e15cf51e1e9517264733
- evidence_id: kinetics
  kind: primary_source
  reference: DOI:10.1016/j.bbapap.2005.08.028
  locator: Table 1, AMP and glucose 6-phosphate rows and footnotes
  accessed_at: '2026-12-28T05:21:15Z'
  support: partial
  summary: Both linear AMP substrates showed turnover. The displayed 3′-AMP quotient
    differs from the reported efficiency. The authors also report low glucose 6-phosphate
    activity.
  snapshot_sha256: f76b6f680d636c3c2fc8a460559083ab6627c59c5ab1e15cf51e1e9517264733
- evidence_id: go
  kind: authority
  reference: GO release 2026-07-26
  locator: GO:0003993, GO:0008253 and GO:0008254
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: Acid phosphatase describes a broad function. The other definitions distinguish
    hydrolysis of a 5′ phosphate from hydrolysis of a 3′ phosphate on a ribonucleotide.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: chebi
  kind: authority
  reference: ChEBI 254
  locator: CHEBI:60880, CHEBI:456215, CHEBI:15377, CHEBI:16335 and CHEBI:43474
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: The AMP dianions have different structures. Their formulas and charges
    agree. Both hydrolyses balance when water is included.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: taxonomy
  kind: authority
  reference: NCBI Taxonomy 2026-07-12
  locator: NCBITaxon:511145 and NCBITaxon:83333
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: The substrain MG1655 is a child of the K-12 taxon. Both names were checked
    against the local taxonomy.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: soil
  kind: primary_source
  reference: DOI:10.1155/2021/8888641
  locator: Mekonnen et al., abstract, Table 2 and footnote
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: All three selected isolates have acid phosphatase positives and weak AS-BI
    positives. The test panel does not identify the responsible protein.
  snapshot_sha256: 233c3e19323c48ff662ae8b0a73996106c27a0e6f6a0aaef0b69a1ab227eb1fc
- evidence_id: definition
  kind: primary_source
  reference: DOI:10.1128/JB.182.23.6850-6853.2000
  locator: Indexed abstract quoted in evidence[0]
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: The separate example in the record supports the occurrence of acid phosphatase
    activity without assigning the K-12 mechanism to that example.
  snapshot_sha256: 3bf0620a5e55e93db8f38d3933626db5f885ab8fb661c4428144d5397b712cc1
- evidence_id: calculations
  kind: record_content
  reference: research/acid_phosphatase_activity-amp-sources-2026-12-28.json
  locator: Reference chemistry, selected table rows and comparison
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: Position distinguishes the two separate reactions. Rate comparisons depend
    on the measurement and denominator.
  snapshot_sha256: 577bb83c37fe665d3571908f68498af07cd77dd4711449fb9ffeaeb399ba7cef
- evidence_id: display
  kind: record_content
  reference: pages/traits/physiology/acid_phosphatase_activity.html
  locator: Rendered graph, source example, history and discussion link
  accessed_at: '2026-12-28T05:21:15Z'
  support: supports
  summary: The record page shows both functions and identifies the source and expression
    host separately.
  snapshot_sha256: e810bbbb8c421c4c516c3d333962dea41b5d61d44c7573faaa4f671bc76f2377
assessments:
- assessment_id: identity
  area: identity
  topic: Which level does the record represent?
  outcome: supported
  summary: A cell that makes an active acid phosphatase exhibits the phenotype. The
    broad parent and proposed mapping remain appropriate. GO:0003993 describes its
    molecular basis and does not replace the phenotype.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - record
  - definition
  - go
- assessment_id: source
  area: evidence
  topic: Which strain supplied the measured enzyme?
  outcome: supported
  summary: The new example identifies K-12 with its MG1655 substrain. The cited gene
    study, strain comments and hierarchy agree. The expression host in section 2.1
    cannot identify the source by itself. The reviewed reference does not authenticate
    the experimental stock.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - gene
  - protein
  - taxonomy
  - methods
- assessment_id: function
  area: graph
  topic: How does the enzyme confer the trait?
  outcome: supported
  summary: Edges 0 and 11 link the family through acid phosphatase activity to the
    phenotype. The cited acidic optimum and the measurements at pH 6 support this
    representative route. The protein need not account for every positive isolate.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - record
  - family
  - methods
  - definition
  - soil
- assessment_id: five-prime
  area: graph
  topic: Which substrate feeds the 5′ activity?
  outcome: supported
  summary: Edges 1–5 connect the enzyme to GO:0008253 and specify 5′-AMP and water
    as inputs. The authors report adenosine and phosphate at both substrate concentrations.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - products
  - methods
  - go
  - chebi
- assessment_id: three-prime
  area: graph
  topic: Which substrate feeds the 3′ activity?
  outcome: supported
  summary: Edges 6–10 connect the same enzyme to GO:0008254. In Table 2 only the 5
    mM row refers to 3′-AMP. The graph does not combine the two substrates or imply
    phosphate migration.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - products
  - go
  - chebi
- assessment_id: chemical
  area: grounding
  topic: How were the reference forms checked?
  outcome: supported
  summary: All ten nodes have distinct identifiers. Both AMP inputs balance with the
    same water and products. Hydrogenphosphate is a reference ionic form. The authors
    measured neither the water consumed nor the distribution of ions.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - chebi
  - family
  - record
  - calculations
- assessment_id: rates
  area: quantity
  topic: What efficiency comparison is justified?
  outcome: unknown
  summary: The displayed 3′-AMP constants give about 3.67 × 10⁷ M⁻¹ s⁻¹ compared with
    4.1 × 10⁷ in the extraction. The calculation uses an inhibition estimate. A comparison
    of product formation rates in Table 2 cannot settle this discrepancy. The record
    keeps the question open.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - kinetics
  - methods
  - calculations
- assessment_id: scope
  area: scope
  topic: What remains unresolved?
  outcome: supported
  summary: The 3′ and 5′ results support the product identities. They do not assign
    activity on Naphthol AS-BI phosphate. The weak readings in the soil panel and
    the disagreement over glucose 6-phosphate warrant separate treatment. The role
    in nutrition and exact phenotype mapping remain open.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - soil
  - previous
  - protein
  - kinetics
  - record
- assessment_id: provenance
  area: provenance
  topic: Was the rendered record checked against the local inputs?
  outcome: supported
  summary: The evidence inventory distinguishes the article extraction from the native
    abstract, ontology and protein records. The per-record event, history item and
    generated files agree with the local commit.
  target_ids:
  - traitmech:000142
  evidence_ids:
  - record
  - display
  - calculations
findings: []
actions: []
links:
- research/acid_phosphatase_activity-amp-sources-2026-12-28.json
- research/acid_phosphatase_activity-amp-research-2026-12-28.md
- history/records/acid_phosphatase_activity/2026-12-28T051339Z-codex-715e63.yaml
- research/acid_phosphatase_activity-causal-sources-2026-12-12.json
- reviews/structured/20261212T235816Z-acid-phosphatase-apha-hydrolysis/review.yaml
limitations:
- Author self-review. There has been no independent scientific sign-off.
- The 2006 article was available as overlapping text extractions. Original page images
  and raw measurements were unavailable. The gene and definition studies were checked
  at abstract level.
- The rate comparison remains unresolved. The two GO terms describe measured chemistry
  and do not claim new annotations made by UniProt.
- Two optional priority assertions fail on both revisions with the same salt and pH
  recommendations.
tags:
- microbiology
- phosphatase
- nucleotidase
```
