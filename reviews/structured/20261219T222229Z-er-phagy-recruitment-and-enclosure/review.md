# Recruitment and enclosure of ER cargo in fission yeast

- Review: 20261219T222229Z-er-phagy-recruitment-and-enclosure
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-19T21:26:39Z
- Finished UTC: 2026-12-19T22:22:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The fission yeast evidence supports a role for Epr1 in recruitment and for Hva22 in cortical cargo enclosure. The membrane target and the extent of effects on bulk turnover remain open. The budding yeast Atg40 graph is retained.

## Scope And Provenance

Check both yeast graphs, protein and laboratory examples, evidence, ontology scope and open distinctions among cargoes.

Selection: The prior assessment covered budding yeast Atg40. Full article, figures, workbooks and reviewed sequence entries now support a separate fission yeast graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f3c983e3deb2c1fb6322532b380359c24d635ca8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000642 | data/traits/physiology/er_phagy.yaml | maintained | ER-phagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000642 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000642 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000642 | All ten new excerpts and ten retained excerpts matched article XML or indexed abstract XML. |
| reporters | passed | True | traitmech:000642 | Recalculated 37 triplicate reporter groups and checked strain table rows, figures and library receipts for the manifest. |
| candidate | passed | True | traitmech:000642 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000642 | The rendered evidence matches the record. The two protein examples match their entries. The earlier graph and unrelated search entries are unchanged. |
| committed-inputs | passed | True | traitmech:000642 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000642 | The live comparison was checked against the native source matches. The three legacy abstracts were also confirmed in PubMed XML. |
| Reference sequences | passed | True | traitmech:000642 | All three accession, taxon and version checks passed in the private candidate. |

## Scientific And Domain Assessments

### Why keep the broader definition?

identity: supported. Targets: traitmech:000642.

The two graphs describe macroautophagy. Evidence for direct vacuolar uptake in budding yeast supports a broader phenotype, so the earlier definition and hierarchy still fit.

### Does Atg40 processing alone show cargo turnover?

graph: supported. Targets: traitmech:000642.

No. The retained graph distinguishes receptor remodeling from ER cargo capture and uses cargo readouts. The receptor can still turn over when uptake of cargo is impaired.

### What establishes the receptor function?

graph: supported. Targets: traitmech:000642.

A soluble Epr1 receptor associates with Atg8 and ER VAP proteins. The functional bypass and ER stress response support an adaptor edge. They do not establish an absolute requirement under nitrogen starvation.

### What identifies a defect after recruitment?

graph: supported. Targets: traitmech:000642.

Early Epr1 and Atg8 puncta persist without Yep1. In the starvation comparison, cortical Rtn1 puncta remain accessible and processing falls. Together the results implicate enclosure without specifying a molecular scission reaction.

### What establishes ER turnover?

graph: supported. Targets: traitmech:000642.

Ost4 and Yop1 delivery to vacuoles accompanied by processing of ER reporters supports ER-phagy. Erg11 processing recovered with Yep1 in both comparisons. This does not quantify total ER turnover.

### Which reporter and condition are unambiguous?

evidence: supported. Targets: traitmech:000642.

In Figure 1F, mean processing under nitrogen starvation was 52.67% in controls and 0.31% without Yep1. The corresponding ER stress measurements were 14.71% and 0.83%. The condition reversal in the captions for D and E was not carried into these estimates.

### Is the defect restricted to ER cargo?

evidence: supported. Targets: traitmech:000642.

Several cytosolic reporters and proteomic results in the Rop1 paper suggest broader effects. Retention of substantial bulk reporter processing in the Yep1 study leaves the magnitude under different conditions unresolved.

### How are the protein identities kept separate?

grounding: supported. Targets: traitmech:000642.

O14355 connects the names Hva22, Yep1 and Rop1 through SPBC30D10.09c. Yop1 is an ER marker. O14213 identifies the Epr1 receptor. Their broad family or domain identifiers cannot uniquely represent either protein role.

### Why use different taxon levels?

grounding: supported. Targets: traitmech:000642.

The laboratory example identifies S. pombe. The protein records identify the strain 972 reference proteome. No individual field or lane was assigned to a stock from a compatible marker alone.

### What did this review recheck?

provenance: supported. Targets: traitmech:000642.

All 20 excerpts matched the original article or abstract files. The comparison used 30 source objects. Multiple files from one article count as one study. The prior review supplies the interpretation of the retained supplementary materials.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| mochida2020cloudxml | doi:10.1038/s41467-020-17163-y; https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/PMC7335187.1.xml?md5=0d26e1f6bac0b554674576613cbd48db — Results on Atg40 and ER membrane shape | supports | The earlier ER-phagy graph relates Atg40 to bending and selective ER turnover. The article excerpts remain present in the XML. |
| mochida2020pdf | doi:10.1038/s41467-020-17163-y; https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/PMC7335187.1.pdf?md5=23d1163f7416153621cf6686646f3cdd — Figures 1–5 and 7 in the prior review | supports | The published figures give context for the bending evidence and proposed mechanism. The model is not direct observation of scission. |
| mochida2020supp | source:erph-mochida2020:supplementary-information; https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/41467_2020_17163_MOESM1_ESM.pdf?md5=9ff672445e1123dee6395c2a9cad5264 — Earlier supplementary figure and strain review | supports | The tables and controls constrain the examples used for the retained graph. |
| mochida2020reporting | source:erph-mochida2020:reporting-summary; https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/41467_2020_17163_MOESM3_ESM.pdf?md5=19b0bef2065eb527c5eff1dd692bfb29 — Reporting summary from the prior review | supports | The original reporting information accompanies the retained Atg40 study. |
| chen2026xml | doi:10.1126/sciadv.aee9856; https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/PMC13262609.1.xml?md5=3be5bdc4900b327440fdb46dfaae213f — ER cargo capture and receptor turnover | supports | The prior assessment distinguishes cargo capture from continued receptor processing. The quoted passages remain present in the XML. |
| chen2026pdf | doi:10.1126/sciadv.aee9856; https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/PMC13262609.1.pdf?md5=7e936e2326a0cc3312fce213c4af0ca4 — Published figures and captions assessed previously | supports | The published comparisons support the limits on using Atg40 itself as a proxy for ER degradation. |
| chen2026supp | source:erph-chen2026:supplementary-materials; https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/sciadv.aee9856_sm.pdf?md5=2bb292a8a9e616293db45551e680a8cd — Supplementary figures from the earlier review | supports | Reporter comparisons qualify the earlier macroautophagy graph. |
| chen2026tables | source:erph-chen2026:tables-s1-s3; https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/sciadv.aee9856_tables_s1_to_s3.zip?md5=eda0bc1f5ff8086d3cc67fe5ca306151 — Archive and internal strain table | supports | The original assessment documents a difference between an archive filename and the internal table label. The reporter example is retained. |
| Q99325 | source:uniprot:Q99325-json; https://rest.uniprot.org/uniprotkb/Q99325.json — Atg40 reference entry | supports | This is the budding yeast reference protein. The reporter stocks remain distinct. |
| IPR062649 | source:interpro:IPR062649-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR062649/ — Atg40 family | supports | This identifier applies to the earlier Atg40 node. It is not assigned to either fission yeast protein. |
| GO0061709 | source:ols:GO0061709-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0061709 — GO label and definition | supports | Reticulophagy covers selective autophagosomal delivery and degradation of ER material. |
| GO0090158 | source:ols:GO0090158-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0090158 — ER membrane organization | supports | This term is broader than the membrane bending event in the earlier graph. |
| GO0097753 | source:ols:GO0097753-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0097753 — Membrane bending | supports | This term identifies the process in the Atg40 graph. |
| taxonomy4932 | source:uniprot:taxonomy-4932-json; https://rest.uniprot.org/taxonomy/4932.json — NCBITaxon:4932 | supports | Saccharomyces cerevisiae is the organism in the earlier laboratory example. |
| eprentry | source:uniprot:O14213-json; https://rest.uniprot.org/uniprotkb/O14213.json — O14213, accession, locus and proteome | supports | The reviewed entry identifies Epr1 at SPAC6B12.08 in the fission yeast reference proteome. |
| reftaxon | source:uniprot:taxonomy-284812-json; https://rest.uniprot.org/taxonomy/284812.json — NCBITaxon:284812 | supports | The reference strain 972 has the species S. pombe as its parent. |
| refproteome | source:uniprot:UP000002485-json; https://rest.uniprot.org/proteomes/UP000002485.json — UP000002485 | supports | The reference proteome belongs to taxon 284812. |
| taxonomy4896 | source:uniprot-taxonomy:4896-json; https://rest.uniprot.org/taxonomy/4896.json — NCBITaxon:4896 | supports | The species record identifies Schizosaccharomyces pombe. |
| yepentry | source:uniprot:O14355-json; https://rest.uniprot.org/uniprotkb/O14355.json — O14355, accession, aliases and sequence version | supports | The entry links hva22, yep1 and rop1 to SPBC30D10.09c. Sequence version 2 identifies a reference protein. |
| yepdata | source:pmc:PMC10659188-s012-xlsx; https://pmc-oa-opendata.s3.amazonaws.com/PMC10659188.1/pbio.3002372.s012.xlsx — S1 Data, Figure 1D–G and J tabs | supports | The recalculation covers 37 groups of three measurements each. Only the Rtn1 tab supplies the numerical comparison used for the enclosure branch. |
| yeptab | source:pmc:PMC10659188-s010-xlsx; https://pmc-oa-opendata.s3.amazonaws.com/PMC10659188.1/pbio.3002372.s010.xlsx — S2 Table, rows 10–11 and 59–60 | supports | The two reporter types occur in the strain inventory. Individual panels are not explicitly keyed to stocks. |
| eprpub | doi:10.1016/j.molcel.2020.07.019; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=32735772&amp;retmode=xml — Abstract, VAP proteins and Atg8 | supports | The reported functional bypass supports a physical linkage role for Epr1 during ER stress. |
| ropxml | doi:10.1038/s41467-023-40530-4; https://pmc-oa-opendata.s3.amazonaws.com/PMC10409813.1/PMC10409813.1.xml — Figures 1 and 2 and discussion of bulk cargo | supports | Yop1 delivery and processing support an ER turnover defect. Several cytosolic reporters and the proteomic comparison suggest a broader contribution. |
| yepxml | doi:10.1371/journal.pbio.3002372; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10659188/fullTextXML — Results on Rtn1, early puncta and vacuolar delivery, Figures 1 and S3 | supports | The paper distinguishes early recruitment from protection of cortical ER cargo. It leaves the membrane target unresolved. |
| yeppdf | doi:10.1371/journal.pbio.3002372; https://pmc-oa-opendata.s3.amazonaws.com/PMC10659188.1/PMC10659188.1.pdf — Figures 1–4, pages 3, 6, 10 and 13 | supports | The headings of Figure 1D and E disagree with the caption. The Figure 2A and B reporter labels agree with the Results. |
| cortex | source:pmc:PMC10659188-s003-tif; https://pmc-oa-opendata.s3.amazonaws.com/PMC10659188.1/pbio.3002372.s003.tif — S3C, Rtn1 and corresponding bright-field images | supports | The protection readout differs between starved controls and cells lacking Yep1. The neighboring electron micrographs do not establish the identity of the cortical marker. |
| hvapub | doi:10.1080/15548627.2023.2214029; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=37191320&amp;retmode=xml — Abstract, comparison with Atg40 | supports | The authors separate receptor binding from the contribution of Hva22 to ER membrane shape. |
| dualpub | doi:10.15252/embj.2019102586; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=31802527&amp;retmode=xml — Abstract, pathway comparison | supports | The definition source distinguishes parallel macroautophagic and microautophagic routes. |
| atgpub | doi:10.1038/nature14506; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=26040717&amp;retmode=xml — Abstract, compartment-specific localization | supports | Atg40 is associated with the cortical and cytoplasmic ER in budding yeast. Atg39 has a distinct cargo scope. |
| whorlpub | doi:10.1242/jcs.154716; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=25052096&amp;retmode=xml — Abstract, ER whorls and vacuolar uptake | supports | The paper describes a route involving invagination of the vacuolar membrane. The retained statement about excess membrane matches the indexed abstract. |
| earlier | reviews/structured/20261214T034047Z-er-phagy-atg40-remodeling/review.yaml; Atg40 in budding yeast | supports | The earlier review establishes the scope of the retained graph and unresolved questions about scission and cargo capture. |
| go | Gene Ontology; GO:0140506, GO:0061736 and GO:0061709 | supports | Adaptor function, cargo engulfment and macroautophagic ER turnover denote distinct events. The original trait also covers microautophagy. |

## Limits And Additional Notes

- The protection readout supports an enclosure defect. It does not identify the membrane on which Hva22 acts.
- The D and E stimulus headings conflict with the legend. The triplicates in panel F identify their own groups.
- The extent of a bulk defect varies between studies. Retained reporter processing alone cannot establish equivalent flux.
- The Fukuda abstract was verified in PubMed. A separate request for the full article from the PMC open-access archive returned HTTP 404. No full-text file from that request counts among the sources.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T222229Z-er-phagy-recruitment-and-enclosure
kind: record
repository: culturebotai/TraitMech
title: Recruitment and enclosure of ER cargo in fission yeast
started_at: '2026-12-19T21:26:39Z'
finished_at: '2026-12-19T22:22:29Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the sources, reporter data, accession records
    and previous review. No independent reviewer signed off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The fission yeast evidence supports a role for Epr1 in recruitment and for
  Hva22 in cortical cargo enclosure. The membrane target and the extent of effects
  on bulk turnover remain open. The budding yeast Atg40 graph is retained.
source:
  git_revision: f3c983e3deb2c1fb6322532b380359c24d635ca8
  state: git_commit
  inputs:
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
    sha256: fe87766f884ba1f9a578b3927f887a2537405055415e3aebd49e69f53702e9b1
    role: context
  - path: app/dashboard/priority.json
    sha256: eb29126b81e3d9cdfc6b939004e3165771eb9ab1f149f7890a590ba4759b339b
    role: context
  - path: app/discussions/data.js
    sha256: 03183f0852a2308cc557e0d0a939fa04dcdfead6b086bc0313feb3461f9fc3e7
    role: context
  - path: data/traits/physiology/er_phagy.yaml
    sha256: f4e2cc1aa6618b5ecdb5d7f6ee75e9eae03e1b3edcc408df2c6b4b669ad1b263
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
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
  - path: history/records/er_phagy/2026-12-19T212722Z-codex-7fd96f.yaml
    sha256: 63f0bd5d9119968b5b90af80936c95dd2c2f8be09d2f5b4722a477d94fffd4b5
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 0922866390143e07ce30d5d05e0c1ccf092dfc8bb728a76a5d870c3b97788f49
    role: context
  - path: pages/category/physiology.html
    sha256: 111f0e5ffc56ee3f1ef90ad31953617fdf2c524266ea02129e87bce6e9ab5de0
    role: context
  - path: pages/data/traits.json
    sha256: 590bdd4b5a1489d99e487700c59b9e3300d42b69286ba2f3a419ffafbda7378f
    role: context
  - path: pages/traits/physiology/er_phagy.html
    sha256: a700b86e16a7798c4a697807d21a8f32451c84a7e994b7bda78dd8d3b7661628
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: e1045a406321d71b3ee47966e0d598c5df2ae7feb6052cc114d1a738780f47f2
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 1ddb645891d9a5b49d7796bb5a595de921f5730ce3f8a193bd419454b39eaccc
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: cb3e111e237cdfc39b4958025330b691cea52c207b34c3bba11def4d02a780af
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: f0f7ee108c94982c37f62eb75ab21799e42cd17ec2b1f88b43d5cd01f9d64ec5
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 36935d8acc1cd87d206c85a7bccecc9ac02bd170efafa50414bf0ff11a06d642
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: a99c495257d09caf25101ab3caa7bb6a89e0a2bdcfaf8b011c0204b6a19749ca
    role: context
  - path: research/er_phagy-causal-research-2026-12-14.md
    sha256: 39ccdc7f006179e0f6e64bd09527f9d3b0c9ef361041084861a79981aa6ec117
    role: context
  - path: research/er_phagy-causal-research-2026-12-19.md
    sha256: 3ea64f8d392ea427fa529eb71f8f6bd759b273514456099afa80fcf609559f25
    role: context
  - path: research/er_phagy-causal-sources-2026-12-14.json
    sha256: 1a9a5d81b13f0ca0babebc6dc7732dd3e5fba72173e6f184ac5c837074f52776
    role: context
  - path: research/er_phagy-causal-sources-2026-12-19.json
    sha256: 17a731ee9c0794b5160032d510269b7422d2f7ee881847dcba77f44e3b3c639f
    role: context
  - path: reviews/structured/20261214T034047Z-er-phagy-atg40-remodeling/review.yaml
    sha256: 558ee03c1117deee1187364bc69861f7adc6169c956ed6495d6dd4af7c7d241d
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/er_phagy.yaml
  target_id: traitmech:000642
  label: ER-phagy
  ownership_note: Assess receptor recruitment and ER cargo enclosure in fission yeast.
    Resolve the relationship between specific ER turnover and bulk autophagy across
    studies.
scope:
  description: Check both yeast graphs, protein and laboratory examples, evidence,
    ontology scope and open distinctions among cargoes.
  selection: The prior assessment covered budding yeast Atg40. Full article, figures,
    workbooks and reviewed sequence entries now support a separate fission yeast graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000642
  exclusions:
  - target: New densitometry and full-text reassessment of the three legacy abstracts
    reason: The reporter comparison uses the released source data. The three original
      record excerpts were checked against PubMed.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000642
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: All ten new excerpts and ten retained excerpts matched article XML or indexed
    abstract XML.
  target_ids:
  - traitmech:000642
  command: uv run --offline python .temp/causal-20261210/verify_ercapture_sources_v245.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: reporters
  name: reporters
  status: passed
  required: true
  summary: Recalculated 37 triplicate reporter groups and checked strain table rows,
    figures and library receipts for the manifest.
  target_ids:
  - traitmech:000642
  command: uv run --offline python .temp/causal-20261210/write_ercapture_provenance_v257.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the graph, predicate, snippet, protein coverage and
    node type checks in the source corpus.
  target_ids:
  - traitmech:000642
  command: uv run --offline python .temp/causal-20261210/check_erenclosure_candidates_v257.py
    erenclosure check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The rendered evidence matches the record. The two protein examples match
    their entries. The earlier graph and unrelated search entries are unchanged.
  target_ids:
  - traitmech:000642
  command: uv run --offline python .temp/causal-20261210/verify_erenclosure_products_v259.py
    erenclosure v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000642
  command: uv run --offline python .temp/causal-20261210/inspect_erenclosure_final_v1.py
    erenclosure v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: The live comparison was checked against the native source matches. The
    three legacy abstracts were also confirmed in PubMed XML.
  target_ids:
  - traitmech:000642
  command: just verify-snippets --record .temp/causal-20261210/ercapture-record-draft.yaml
    --out .temp/causal-20261210/ercapture-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-examples
  name: Reference sequences
  status: passed
  required: true
  summary: All three accession, taxon and version checks passed in the private candidate.
  target_ids:
  - traitmech:000642
  command: just audit-uniprot --traits-dir .temp/causal-20261210/erenclosure-joint-pilot245-candidates
    --out .temp/causal-20261210/ercapture-canary-uniprot.tsv --accession Q99325,O14213,O14355
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: mochida2020cloudxml
  kind: primary_source
  reference: doi:10.1038/s41467-020-17163-y
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/PMC7335187.1.xml?md5=0d26e1f6bac0b554674576613cbd48db
    — Results on Atg40 and ER membrane shape
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The earlier ER-phagy graph relates Atg40 to bending and selective ER turnover.
    The article excerpts remain present in the XML.
  snapshot_sha256: b97f38d8ce15cb90bffa49bc0225199458fa072c4ec586ec885a913f8b8d436d
- evidence_id: mochida2020pdf
  kind: primary_source
  reference: doi:10.1038/s41467-020-17163-y
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/PMC7335187.1.pdf?md5=23d1163f7416153621cf6686646f3cdd
    — Figures 1–5 and 7 in the prior review
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The published figures give context for the bending evidence and proposed
    mechanism. The model is not direct observation of scission.
  snapshot_sha256: ff02c5d717dc1ad44f41236672a043bd7e39322fc26501ccb02d837511d3d428
- evidence_id: mochida2020supp
  kind: primary_source
  reference: source:erph-mochida2020:supplementary-information
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/41467_2020_17163_MOESM1_ESM.pdf?md5=9ff672445e1123dee6395c2a9cad5264
    — Earlier supplementary figure and strain review
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The tables and controls constrain the examples used for the retained graph.
  snapshot_sha256: 926328faa8593d5737ae0308f968cb38127f16a0f10c428d6cb40798f9c2b493
- evidence_id: mochida2020reporting
  kind: primary_source
  reference: source:erph-mochida2020:reporting-summary
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/41467_2020_17163_MOESM3_ESM.pdf?md5=19b0bef2065eb527c5eff1dd692bfb29
    — Reporting summary from the prior review
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The original reporting information accompanies the retained Atg40 study.
  snapshot_sha256: 966d689bbc8fecbbe13f02e7e411c37c10dd8ae5a1a520e7a32b378854cf84e8
- evidence_id: chen2026xml
  kind: primary_source
  reference: doi:10.1126/sciadv.aee9856
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/PMC13262609.1.xml?md5=3be5bdc4900b327440fdb46dfaae213f
    — ER cargo capture and receptor turnover
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The prior assessment distinguishes cargo capture from continued receptor
    processing. The quoted passages remain present in the XML.
  snapshot_sha256: 102ae6529db15cb7c73ac1d52615f88abcd34e897b7d496678d11c1cc9580b1b
- evidence_id: chen2026pdf
  kind: primary_source
  reference: doi:10.1126/sciadv.aee9856
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/PMC13262609.1.pdf?md5=7e936e2326a0cc3312fce213c4af0ca4
    — Published figures and captions assessed previously
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The published comparisons support the limits on using Atg40 itself as a
    proxy for ER degradation.
  snapshot_sha256: 9f94b6fd7417865005abea6295cfdeb135be98fab586247fde839902466ccf97
- evidence_id: chen2026supp
  kind: primary_source
  reference: source:erph-chen2026:supplementary-materials
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/sciadv.aee9856_sm.pdf?md5=2bb292a8a9e616293db45551e680a8cd
    — Supplementary figures from the earlier review
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: Reporter comparisons qualify the earlier macroautophagy graph.
  snapshot_sha256: 1e2c20002029cc6713aaf255425b99812c36efdd14468d87177d02a4d8433304
- evidence_id: chen2026tables
  kind: primary_source
  reference: source:erph-chen2026:tables-s1-s3
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/sciadv.aee9856_tables_s1_to_s3.zip?md5=eda0bc1f5ff8086d3cc67fe5ca306151
    — Archive and internal strain table
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The original assessment documents a difference between an archive filename
    and the internal table label. The reporter example is retained.
  snapshot_sha256: dae0845e6ac937bb4f7bf543cb26b51c4e3eeff8f85556ea849017017063c1c5
- evidence_id: Q99325
  kind: database
  reference: source:uniprot:Q99325-json
  locator: https://rest.uniprot.org/uniprotkb/Q99325.json — Atg40 reference entry
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: This is the budding yeast reference protein. The reporter stocks remain
    distinct.
  snapshot_sha256: bd355f0fd0c9d0f36053e2d4a70e88a298c7e36aa06cf8a5351052a8dd7835d4
- evidence_id: IPR062649
  kind: database
  reference: source:interpro:IPR062649-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR062649/ — Atg40 family
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: This identifier applies to the earlier Atg40 node. It is not assigned to
    either fission yeast protein.
  snapshot_sha256: f446d69babba9bc0209dfd5c14a7eacb785dd373790064f8e69fe4dc2f02a2eb
- evidence_id: GO0061709
  kind: database
  reference: source:ols:GO0061709-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0061709
    — GO label and definition
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: Reticulophagy covers selective autophagosomal delivery and degradation
    of ER material.
  snapshot_sha256: a889ee42964a6340a1ae7d173ffed408ccde8c6da24b111ca8bb1a699533e502
- evidence_id: GO0090158
  kind: database
  reference: source:ols:GO0090158-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0090158
    — ER membrane organization
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: This term is broader than the membrane bending event in the earlier graph.
  snapshot_sha256: 1d43752b070279f0ab136edb815ea5eefc9ce5278caa09b24b8aa0bbf8348a4d
- evidence_id: GO0097753
  kind: database
  reference: source:ols:GO0097753-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0097753
    — Membrane bending
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: This term identifies the process in the Atg40 graph.
  snapshot_sha256: f047791b63a0b866cc8c5d6bf316167399267d7c9262c0a4c3008a1860faf4ce
- evidence_id: taxonomy4932
  kind: database
  reference: source:uniprot:taxonomy-4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json — NCBITaxon:4932
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: Saccharomyces cerevisiae is the organism in the earlier laboratory example.
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
- evidence_id: eprentry
  kind: database
  reference: source:uniprot:O14213-json
  locator: https://rest.uniprot.org/uniprotkb/O14213.json — O14213, accession, locus
    and proteome
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The reviewed entry identifies Epr1 at SPAC6B12.08 in the fission yeast
    reference proteome.
  snapshot_sha256: 16d90b3e40cd8f5cdae6ab79ab9a9d97c4b471025a0983e615761a0a3a74fe24
- evidence_id: reftaxon
  kind: database
  reference: source:uniprot:taxonomy-284812-json
  locator: https://rest.uniprot.org/taxonomy/284812.json — NCBITaxon:284812
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The reference strain 972 has the species S. pombe as its parent.
  snapshot_sha256: 3b78267f00e0ce7d290c9899372e09e2cb7f25d9d13fb832d21f45c9e24a39ce
- evidence_id: refproteome
  kind: database
  reference: source:uniprot:UP000002485-json
  locator: https://rest.uniprot.org/proteomes/UP000002485.json — UP000002485
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The reference proteome belongs to taxon 284812.
  snapshot_sha256: 3701ca8c208df94fb78bc9de40b3b797f783e551d68bceffad4486302f75ca03
- evidence_id: taxonomy4896
  kind: database
  reference: source:uniprot-taxonomy:4896-json
  locator: https://rest.uniprot.org/taxonomy/4896.json — NCBITaxon:4896
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The species record identifies Schizosaccharomyces pombe.
  snapshot_sha256: 40efab4a26c4564d44f999cf690971857fa247eb31a12663ac2afe0886733438
- evidence_id: yepentry
  kind: database
  reference: source:uniprot:O14355-json
  locator: https://rest.uniprot.org/uniprotkb/O14355.json — O14355, accession, aliases
    and sequence version
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The entry links hva22, yep1 and rop1 to SPBC30D10.09c. Sequence version
    2 identifies a reference protein.
  snapshot_sha256: b6217f47bcf66d44d9b59fde05570a204f50180a3d275395ffd1a6433dca6072
- evidence_id: yepdata
  kind: primary_source
  reference: source:pmc:PMC10659188-s012-xlsx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10659188.1/pbio.3002372.s012.xlsx
    — S1 Data, Figure 1D–G and J tabs
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The recalculation covers 37 groups of three measurements each. Only the
    Rtn1 tab supplies the numerical comparison used for the enclosure branch.
  snapshot_sha256: 1e23b67642b189ec8fabd2f1a552e26c1eb90e9ce6c773946380f79656b29f4e
- evidence_id: yeptab
  kind: primary_source
  reference: source:pmc:PMC10659188-s010-xlsx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10659188.1/pbio.3002372.s010.xlsx
    — S2 Table, rows 10–11 and 59–60
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The two reporter types occur in the strain inventory. Individual panels
    are not explicitly keyed to stocks.
  snapshot_sha256: 5df365c81c7bf97760e7f39836d655e6f057ebdf636adfb7959d2e75abd8008c
- evidence_id: eprpub
  kind: primary_source
  reference: doi:10.1016/j.molcel.2020.07.019
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=32735772&retmode=xml
    — Abstract, VAP proteins and Atg8
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The reported functional bypass supports a physical linkage role for Epr1
    during ER stress.
  snapshot_sha256: 2d18c08cd78ff92bfd1c30e20cd98445638061acc081869d542fb784e8910891
- evidence_id: ropxml
  kind: primary_source
  reference: doi:10.1038/s41467-023-40530-4
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10409813.1/PMC10409813.1.xml
    — Figures 1 and 2 and discussion of bulk cargo
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: Yop1 delivery and processing support an ER turnover defect. Several cytosolic
    reporters and the proteomic comparison suggest a broader contribution.
  snapshot_sha256: f8f14f60c58cc041f9d0c23e3d8200be71b92aad379a73ea70d395691f312f4f
- evidence_id: yepxml
  kind: primary_source
  reference: doi:10.1371/journal.pbio.3002372
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10659188/fullTextXML
    — Results on Rtn1, early puncta and vacuolar delivery, Figures 1 and S3
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The paper distinguishes early recruitment from protection of cortical ER
    cargo. It leaves the membrane target unresolved.
  snapshot_sha256: 328c478947a2ef511bbbedcfcdc8d36c571ee564b1778a4b3f3f3a695f3a8401
- evidence_id: yeppdf
  kind: primary_source
  reference: doi:10.1371/journal.pbio.3002372
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10659188.1/PMC10659188.1.pdf
    — Figures 1–4, pages 3, 6, 10 and 13
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The headings of Figure 1D and E disagree with the caption. The Figure 2A
    and B reporter labels agree with the Results.
  snapshot_sha256: 05c048edd73b409e9c1eec099b98aa97449427b83ec1afb33b28447aa437eda1
- evidence_id: cortex
  kind: primary_source
  reference: source:pmc:PMC10659188-s003-tif
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10659188.1/pbio.3002372.s003.tif
    — S3C, Rtn1 and corresponding bright-field images
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The protection readout differs between starved controls and cells lacking
    Yep1. The neighboring electron micrographs do not establish the identity of the
    cortical marker.
  snapshot_sha256: 947be60075d8dfd56332bfe7867c8eeafb96475bb30566fb3812513738f58083
- evidence_id: hvapub
  kind: primary_source
  reference: doi:10.1080/15548627.2023.2214029
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=37191320&retmode=xml
    — Abstract, comparison with Atg40
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The authors separate receptor binding from the contribution of Hva22 to
    ER membrane shape.
  snapshot_sha256: b093260923b7d4c5baa50cabf7847fd65ff82d9be0c2cefdf3a712c3b372eb27
- evidence_id: dualpub
  kind: primary_source
  reference: doi:10.15252/embj.2019102586
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=31802527&retmode=xml
    — Abstract, pathway comparison
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The definition source distinguishes parallel macroautophagic and microautophagic
    routes.
  snapshot_sha256: 04b253653f3ba6a78d5cea638cfea8178435a7a45a5d36281260f21d230a7698
- evidence_id: atgpub
  kind: primary_source
  reference: doi:10.1038/nature14506
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=26040717&retmode=xml
    — Abstract, compartment-specific localization
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: Atg40 is associated with the cortical and cytoplasmic ER in budding yeast.
    Atg39 has a distinct cargo scope.
  snapshot_sha256: e96a1a25be0d52b979c744072e224cef4e8c6c69c5bda3e2bf40d06eb7905714
- evidence_id: whorlpub
  kind: primary_source
  reference: doi:10.1242/jcs.154716
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25052096&retmode=xml
    — Abstract, ER whorls and vacuolar uptake
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The paper describes a route involving invagination of the vacuolar membrane.
    The retained statement about excess membrane matches the indexed abstract.
  snapshot_sha256: 2be70c3fad39b23038cc8c2701b4a231513ad97f23f21682f80b8dccf4d2fd1b
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261214T034047Z-er-phagy-atg40-remodeling/review.yaml
  locator: Atg40 in budding yeast
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: The earlier review establishes the scope of the retained graph and unresolved
    questions about scission and cargo capture.
  snapshot_sha256: 558ee03c1117deee1187364bc69861f7adc6169c956ed6495d6dd4af7c7d241d
- evidence_id: go
  kind: authority
  reference: Gene Ontology
  locator: GO:0140506, GO:0061736 and GO:0061709
  accessed_at: '2026-12-19T21:26:39Z'
  support: supports
  summary: Adaptor function, cargo engulfment and macroautophagic ER turnover denote
    distinct events. The original trait also covers microautophagy.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: Why keep the broader definition?
  outcome: supported
  summary: The two graphs describe macroautophagy. Evidence for direct vacuolar uptake
    in budding yeast supports a broader phenotype, so the earlier definition and hierarchy
    still fit.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - dualpub
  - whorlpub
  - GO0061709
- assessment_id: budding
  area: graph
  topic: Does Atg40 processing alone show cargo turnover?
  outcome: supported
  summary: No. The retained graph distinguishes receptor remodeling from ER cargo
    capture and uses cargo readouts. The receptor can still turn over when uptake
    of cargo is impaired.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - earlier
  - mochida2020cloudxml
  - chen2026xml
  - atgpub
- assessment_id: recruitment
  area: graph
  topic: What establishes the receptor function?
  outcome: supported
  summary: A soluble Epr1 receptor associates with Atg8 and ER VAP proteins. The functional
    bypass and ER stress response support an adaptor edge. They do not establish an
    absolute requirement under nitrogen starvation.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - eprpub
  - eprentry
  - go
- assessment_id: enclosure
  area: graph
  topic: What identifies a defect after recruitment?
  outcome: supported
  summary: Early Epr1 and Atg8 puncta persist without Yep1. In the starvation comparison,
    cortical Rtn1 puncta remain accessible and processing falls. Together the results
    implicate enclosure without specifying a molecular scission reaction.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - yepxml
  - cortex
  - yepdata
  - hvapub
- assessment_id: turnover
  area: graph
  topic: What establishes ER turnover?
  outcome: supported
  summary: Ost4 and Yop1 delivery to vacuoles accompanied by processing of ER reporters
    supports ER-phagy. Erg11 processing recovered with Yep1 in both comparisons. This
    does not quantify total ER turnover.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - yepxml
  - yeppdf
  - yepdata
  - ropxml
- assessment_id: numbers
  area: evidence
  topic: Which reporter and condition are unambiguous?
  outcome: supported
  summary: In Figure 1F, mean processing under nitrogen starvation was 52.67% in controls
    and 0.31% without Yep1. The corresponding ER stress measurements were 14.71% and
    0.83%. The condition reversal in the captions for D and E was not carried into
    these estimates.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - yepdata
  - yeppdf
  - yepxml
- assessment_id: bulk
  area: evidence
  topic: Is the defect restricted to ER cargo?
  outcome: supported
  summary: Several cytosolic reporters and proteomic results in the Rop1 paper suggest
    broader effects. Retention of substantial bulk reporter processing in the Yep1
    study leaves the magnitude under different conditions unresolved.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - ropxml
  - yepxml
  - yepdata
- assessment_id: proteins
  area: grounding
  topic: How are the protein identities kept separate?
  outcome: supported
  summary: O14355 connects the names Hva22, Yep1 and Rop1 through SPBC30D10.09c. Yop1
    is an ER marker. O14213 identifies the Epr1 receptor. Their broad family or domain
    identifiers cannot uniquely represent either protein role.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - yepentry
  - hvapub
  - yepxml
  - ropxml
  - eprentry
- assessment_id: taxa
  area: grounding
  topic: Why use different taxon levels?
  outcome: supported
  summary: The laboratory example identifies S. pombe. The protein records identify
    the strain 972 reference proteome. No individual field or lane was assigned to
    a stock from a compatible marker alone.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - taxonomy4896
  - reftaxon
  - refproteome
  - yeptab
  - cortex
- assessment_id: provenance
  area: provenance
  topic: What did this review recheck?
  outcome: supported
  summary: All 20 excerpts matched the original article or abstract files. The comparison
    used 30 source objects. Multiple files from one article count as one study. The
    prior review supplies the interpretation of the retained supplementary materials.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - earlier
  - yepdata
  - whorlpub
  - atgpub
  - dualpub
findings: []
actions: []
links:
- research/er_phagy-causal-sources-2026-12-19.json
- research/er_phagy-causal-research-2026-12-19.md
- history/records/er_phagy/2026-12-19T212722Z-codex-7fd96f.yaml
- research/er_phagy-causal-sources-2026-12-14.json
- reviews/structured/20261214T034047Z-er-phagy-atg40-remodeling/review.yaml
limitations:
- The protection readout supports an enclosure defect. It does not identify the membrane
  on which Hva22 acts.
- The D and E stimulus headings conflict with the legend. The triplicates in panel
  F identify their own groups.
- The extent of a bulk defect varies between studies. Retained reporter processing
  alone cannot establish equivalent flux.
- The Fukuda abstract was verified in PubMed. A separate request for the full article
  from the PMC open-access archive returned HTTP 404. No full-text file from that
  request counts among the sources.
tags:
- microbiology
- yeast
- er-phagy
```
