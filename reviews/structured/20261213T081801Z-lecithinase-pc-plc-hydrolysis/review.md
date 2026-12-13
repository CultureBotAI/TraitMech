# Lecithinase: representative bacterial PC-PLC hydrolysis

- Review: 20261213T081801Z-lecithinase-pc-plc-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T07:22:15Z
- Finished UTC: 2026-12-13T08:18:01Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess representative microbial PC-PLC hydrolysis, product identities and bound zinc. Separate measured substrate turnover, abstract-level catalytic models, current sequence metadata and diagnostic isolate assays.

## Scope And Provenance

Complete record, all nine nodes and eight edges, definition, sources, protein and canonical examples, discussions, history and affected products.

Selection: One microbial enzyme-activity record; no whole-family or corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6f8ddf256d0ea662dca87b22b2a2450f2f24ef03.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000140 | data/traits/physiology/lecithinase_activity.yaml | maintained | lecithinase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000140 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000140 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000140 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000140 | Rendered scientific fields agree; unchanged definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000140 | Twenty-three native original objects and thirteen exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000140 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000140 | Current P09598 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular phenotype and exact molecular-function scope

identity: supported. Targets: traitmech:000140.

The cellular enzyme-production definition is retained. GO:0034480 identifies PC-specific phospholipase C activity without promoting a molecular function to an organism-level equivalent xref. The existing xref gap and PROPOSED disposition remain unchanged. Diagnostic egg-yolk opacity supports an assay phenotype but does not uniquely identify the represented protein or its direct products.

### Representative domain-bearing bacterial enzyme

graph: supported. Targets: traitmech:000140.

Edge 0 connects the characterized B. cereus enzyme to PC hydrolysis using the complete purified-enzyme study. IPR001531 is explicitly a protein domain, not a whole-protein family. Its unchecked prose does not establish the mechanism or uniform specificity across all domain-bearing proteins. The 1977 study uses acid-soluble phosphorus and radioactivity readouts; it does not independently identify both products by structural analysis.

### Versioned reference and historical preparation limits

evidence: supported. Targets: traitmech:000140.

P09598 entry 151/sequence 1 is a reviewed 283-residue species-level reference with evidence at protein level, no Proteomes cross-reference and no single top-level strain. Signal 1–24, propeptide 25–38 and chain 39–283 map mature Asp55 to precursor Asp93. The 1988 abstract describes a probable precursor and a 245-residue mature enzyme; full sequence figures were not inspected. Native citation metadata names distinct strains and variants. The AB-1 historical position-2 assignment and composition-based size differ from the current sequence. The focused live audit passed without inventing a proteome or authenticating every historical allele.

### Net phosphodiester hydrolysis with scoped product identity

graph: supported. Targets: traitmech:000140.

Edges 1–5 represent phosphatidylcholine and water yielding diacylglycerol, phosphocholine anion and hydron. The primary kinetic abstract names the two organic products; native GO/ChEBI identities supply the charge-explicit net equation, with matching elemental and charge totals. Water and proton flux are not directly measured, and the isotope effect alone does not establish a net proton yield. The sn-specific product convention does not prove stereospecificity in the 1977 DL-substrate experiments. Free choline and inorganic phosphate are not substituted as direct PLC products.

### Bound zinc and proposed catalytic details

graph: supported. Targets: traitmech:000140.

Edge 6 represents zinc interaction, separately from consumed substrates. The 1993 primary abstract describes an inhibitor-analog complex with three active-site Zn ions, not a natural bound substrate. The suggested attacking water and 1999 Asp55 activation/product-release order remain mechanistic proposals. The older two-zinc estimate is retained as a historical discrepancy; no universal metal exclusivity, direct observation of elementary intermediates or environmental temperature optimum is inferred.

### Extracellular production and diagnostic boundaries

graph: supported. Targets: traitmech:000140.

Edge 7 and the additional example connect culture-supernatant enzyme from B. cereus ATCC 10987 AB-1 with measured PC hydrolysis. The 2022 study reports 60 lecithinase-positive isolates and 30 pc-plc-PCR-positive isolates; negative PCR does not prove gene absence and positive PCR does not identify the P09598 allele. Partial gyrB sequencing of one isolate does not authenticate PLC sequences for all isolates. Isolate and fish denominators remain distinct, with no population-prevalence or host-damage inference.

### Complete original survey and source-specific limits

evidence: supported. Targets: traitmech:000140.

All seven 1961 scanned pages were inspected. Agar, broth and extract results can differ; agar-negative P. aeruginosa may yield active extracts. Acid-soluble phosphorus and free-choline detection are not unique product evidence for this PLC route. The authors’ staged-degradation and lipase explanations are hypotheses. The full 1977 paper supports condition-dependent substrate preference and preparation properties without universal specificity, fixed assay-rate ratios or downstream nutrient-growth claims.

### Native originals and exact-commit checks

provenance: supported. Targets: traitmech:000140.

Twenty-three native source objects and thirteen exact evidence occurrences verify locally. The full ten-page 1977 PDF and seven 1961 page images were read; 2022 XML inspection was scoped, and the 1988/1993/1999 papers remain abstract-level. Failed PDF responses and the zero-hit DOI query were retained as unselected retrieval outcomes. Twenty-one sources were registered after final lookup review; two chemicals were reverified without reimport. Drive publication remains pending. Guarded writer/history, maintained products, focused protein audit and exact-source-commit QC passed. This target did not repeat CBORG probes after preceding budget failures; Context7 availability evidence is historical.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:epmc:PMID13697414-metadata-json; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjb.81.6.939-945.1961&amp;format=json&amp;resultType=core | context_only | Native paper identity, title/authors, DOI/PMID/PMCID, publication details, abstract absence and full-text availability links inspected. This metadata-only artifact does not supply a primary experimental claim. The original abstract-kind lookup request is retained as acquisition history; registration uses a distinct metadata-artifact identity after its own catalog lookup. |
| source-2 | source:pmc:PMC314763-page939-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/55f17b0e8c81/jbacter00595-0125.png | supports | Entire native original page 939 viewed at its 816×1217 resolution: title, authors and affiliation, received date, introductory historical survey and beginning of Materials and Methods. This page establishes paper identity and survey design; the remaining experimental methods, results, figures, tables and summary are not yet inspected. |
| source-3 | source:pmc:PMC314763-page940-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/f9db056fc0ca/jbacter00595-0126.png | supports | Entire original printed page 940 visually inspected, including all text and any table/figure pixels. Part of the complete seven-page source assessment; no original PDF was acquired. |
| source-4 | source:pmc:PMC314763-page941-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/a60a6c46e437/jbacter00595-0127.png | supports | Entire original printed page 941 visually inspected, including all text and any table/figure pixels. Part of the complete seven-page source assessment; no original PDF was acquired. |
| source-5 | source:pmc:PMC314763-page942-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/bf53648a4950/jbacter00595-0128.png | supports | Entire original printed page 942 visually inspected, including all text and any table/figure pixels. Part of the complete seven-page source assessment; no original PDF was acquired. |
| source-6 | source:pmc:PMC314763-page943-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/691b8d58ae4d/jbacter00595-0129.png | supports | Entire original printed page 943 visually inspected, including all text and any table/figure pixels. Part of the complete seven-page source assessment; no original PDF was acquired. |
| source-7 | source:pmc:PMC314763-page944-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/9e47a177946c/jbacter00595-0130.png | supports | Entire original printed page 944 visually inspected, including all text and any table/figure pixels. Part of the complete seven-page source assessment; no original PDF was acquired. |
| source-8 | source:pmc:PMC314763-page945-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/0170e1ca630e/jbacter00595-0131.png | supports | Entire original printed page 945 visually inspected, including all text and any table/figure pixels. Part of the complete seven-page source assessment; no original PDF was acquired. |
| source-9 | doi:10.2147/idr.s365254; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.2147%2FIDR.S365254&amp;format=json&amp;resultType=core | supports | Complete native primary abstract and paper identity, DOI/PMID, access links and metadata inspected. No complete paper or figure pixels assessed from this source. |
| source-10 | doi:10.1021/bi9821216; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1021%2Fbi9821216&amp;format=json&amp;resultType=core | supports | Complete native primary abstract and paper identity, DOI/PMID, access links and metadata inspected. No complete paper or figure pixels assessed from this source. |
| source-11 | doi:10.1006/jmbi.1993.1572; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1006%2Fjmbi.1993.1572&amp;format=json&amp;resultType=core | supports | Complete native primary abstract and paper identity, DOI/PMID, access links and metadata inspected. No complete paper or figure pixels assessed from this source. |
| source-12 | source:uniprot:P09598-json; https://rest.uniprot.org/uniprotkb/P09598.json | context_only | Native reviewed identity, organism, versions, gene name, all comments/features, full 283-residue sequence, all six citation records and all cross-reference identifiers inspected; selected InterPro/Pfam/PDB/GO links reviewed. Linked publications and structures are separate sources. |
| source-13 | doi:10.2147/idr.s365254; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9052338/fullTextXML | supports | Native identity, license, abstract, sampling, isolation/identification, gyrB context, lecithinase Methods/Results, gene-detection Results and Table 3, relevant Discussion and selected captions inspected. No original figure pixels, raw measurements or complete unrelated antimicrobial/pathogenicity analyses were independently assessed. |
| source-14 | doi:10.1111/j.1432-1033.1977.tb11828.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1977.tb11828.x | supports | Entire original ten-page paper (printed pages 459–468) read in extracted text and all ten rendered pages. Both tables, all three figures and captions, Methods, Results, Discussion and references inspected; cited earlier papers remain separate evidence. |
| source-15 | source:quickgo:GO0034480-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0034480 | context_only | Complete native term identity, active status, molecular-function aspect, reaction definition, synonym scopes and Rhea link inspected. |
| source-16 | source:interpro:IPR001531-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001531/ | context_only | Complete native domain JSON inspected: identity/type, name, member signatures, GO links, hierarchy/overlap, unchecked description flags, cited literature, counters and representative structure metadata. Linked papers and structures are not automatically assessed. |
| source-17 | source:ols4:CHEBI-57643-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57643 | context_only | Complete native OLS identity, active status, definition when present, synonyms, generic formula, charge, structural annotations and cross-references inspected. Linked publications and individual derivatives not independently assessed. |
| source-18 | source:ols4:CHEBI-295975-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A295975 | context_only | Complete native OLS identity, active status, definition when present, synonyms, generic formula, charge, structural annotations and cross-references inspected. Linked publications and individual derivatives not independently assessed. |
| source-19 | source:ols4:CHEBI-17815-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17815 | context_only | Complete native OLS identity, active status, definition when present, synonyms, generic formula, charge, structural annotations and cross-references inspected. Linked publications and individual derivatives not independently assessed. |
| source-20 | source:ols4:CHEBI-29105-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29105 | context_only | Complete native OLS identity, active status, definition when present, synonyms, generic formula, charge, structural annotations and cross-references inspected. Linked publications and individual derivatives not independently assessed. |
| source-21 | doi:10.1016/0378-1119(88)90466-0; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3137122%20AND%20SRC%3AMED&amp;format=json&amp;resultType=core | supports | Complete native primary abstract and bibliographic identity inspected. The earlier DOI-query response has zero hits and is retained unchanged; the PMID query resolves one matching DOI/title record. No original full paper, sequence figure or raw construct sequence was acquired. |
| source-22 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native identity, definition, formula and charge inspected for net phosphatidylcholine phosphodiester hydrolysis. Original retrieval provenance retained. |
| source-23 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378 | context_only | Native identity, definition, formula and charge inspected for net phosphatidylcholine phosphodiester hydrolysis. Original retrieval provenance retained. |

## Limits And Additional Notes

- Author self-review only; no independent or human scientific sign-off, paid research, mapping-status promotion, PR or merge.
- The complete 1977 ten-page licensed PDF and all seven original 1961 scanned page images were inspected, including figures and tables. Private OCR and PDF text extraction are aids, not separately acquired originals. No 1961 PDF was acquired: Europe PMC returned an access error and the NCBI PDF URL returned an HTML challenge. The 1961 metadata-only object has no abstract and is used only for citation identity.
- The 1988 sequence, 1993 structure and 1999 kinetics papers were inspected through their native indexed primary abstracts only. Full methods, figures and exact constructs were not authenticated. The 1988 DOI query returned no hit; a PMID query supplied the matching abstract. A zero-hit search does not establish publication absence.
- The 1977 purified culture-supernatant enzyme establishes extracellular B. cereus activity on phosphatidylcholine. Its readouts do not directly identify both product structures. The later kinetic abstract names diacylglycerol and phosphorylcholine; water activation by Asp55 and release order are proposed interpretations. The 1993 structure contains a competitive inhibitor analog, not the natural bound substrate, and its attacking-water assignment is a proposal.
- Native GO:0034480 and ChEBI identities supply the charge-explicit reference reaction. Water consumption and hydron production are net bookkeeping, not measured bulk flux or membrane transport. The sn-specific diacylglycerol representation does not retroactively establish stereospecificity in 1977 DL-substrate assays. No free choline or inorganic phosphate is substituted as the direct PLC product.
- Zinc is a bound catalytic-metal context, not consumed substrate. The 1993 abstract reports three active-site Zn ions; the 1977 paper cites a historical two-zinc estimate. These are different evidence states, not a single consistent measurement. No universal metal exclusivity or environmental temperature optimum is inferred.
- Current reviewed P09598 entry 151/sequence 1 is a 283-residue species-level reference with evidence at protein level and no Proteomes cross-reference. Mature chain 39–283 maps mature Asp55 to precursor Asp93. The native citation metadata names SE1, VKM B-164 and IAM 1208 in distinct contexts and retains sequence variants. The 1977 AB-1 preparation has a different position-2 assignment and composition-based size estimate. No exact equivalence among all historical preparations or fish isolates is asserted.
- InterPro IPR001531 is a protein domain, not a whole-protein family. It supplies identity only; its unchecked narrative is not mechanism evidence. The graph is scoped to the characterized domain-bearing B. cereus representative. GO molecular function is not an equivalent organism-level TraitRecord xref, so the existing xref gap remains open.
- The 2022 native XML was inspected for relevant identity, license, sampling, lecithinase and gene-detection sections, Table 3 and selected captions. Original figure pixels, raw sequence data and unrelated pathogenicity/antimicrobial analyses were not independently reviewed. All 60 cultured isolates were lecithinase-positive, while pc-plc PCR was positive in 30 of 60; these endpoints do not assign an exact allele or prove gene absence. Fish and isolate denominators differ, and partial gyrB sequencing is not PLC or whole-genome authentication. No population prevalence or host-damage causality is inferred.
- The original 1961 survey shows assay-dependent detection in agar, broth and crude extracts. Acid-soluble phosphorus and free choline are not unique direct PLC-product evidence; the authors’ staged-breakdown and lipase explanations remain hypotheses. No universal diagnostic sensitivity, downstream uptake or growth claim is added.
- Twenty-three native source objects and thirteen exact evidence occurrences were verified locally. Twenty-one newly selected objects were registered after final catalog lookup review; two existing chemical objects were reverified without reimport. Original acquisition timestamps and lookup-at-fetch state are retained. List-zero/get-one outcomes do not establish remote absence. Drive publication remains pending, not shared. No library pins, limits or allowlists were changed.
- LBNL Wiley TDM, shared-library checks, native database retrieval and web discovery supplied evidence. This target did not repeat CBORG Tavily/Valency probes after gelatinase budget failures; the Context7 failure is historical, not a fresh availability claim.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T081801Z-lecithinase-pc-plc-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Lecithinase: representative bacterial PC-PLC hydrolysis'
started_at: '2026-12-13T07:22:15Z'
finished_at: '2026-12-13T08:18:01Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review; no independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Assess representative microbial PC-PLC hydrolysis, product identities and
  bound zinc. Separate measured substrate turnover, abstract-level catalytic models,
  current sequence metadata and diagnostic isolate assays.
source:
  git_revision: 6f8ddf256d0ea662dca87b22b2a2450f2f24ef03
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
  - path: app/dashboard/priority.html
    sha256: e71a66b7fe2d91c9dc339bbbb778d5e752c0bb0056f556f2fe27c85ac1fd8d2b
    role: context
  - path: app/dashboard/priority.json
    sha256: f2e4ed541be5b147631e4e038426696a3c04a8f79e4c6044eaf5ae2b09f79f67
    role: context
  - path: app/discussions/data.js
    sha256: b412409532671dfd6e268332deca3128b19338e07a894d32ef7fafd9415cd8b8
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/lecithinase_activity.yaml
    sha256: 9e367885f11e3da841e5c286e0158387fb36f318d2b78757f11b868b317dcca2
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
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
  - path: history/records/lecithinase_activity/2026-12-13T075641Z-codex-0ad611.yaml
    sha256: 6eec7ba6469b074e958a20cbc087af0da24069af67632d37d24572ba653282cb
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 76f8996182ed87dbe45f5ed12bc216a7d2849db60e31274e8336dbce869122bd
    role: context
  - path: pages/category/physiology.html
    sha256: 71ccd9100fdf033fe1996b6105eb4b20972af943888654f141bed574404763b9
    role: context
  - path: pages/data/traits.json
    sha256: fb4f55dd3795a73ef06754cce1e6dfdef8e31022844b75dbf49b874c8cab3bb6
    role: context
  - path: pages/traits/physiology/lecithinase_activity.html
    sha256: 8ede3e1034532ac3428ba46c18ab48b68b109eb5e96f64b50a611f18901d4464
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: e3231ba23baaf33e913d6e7bb45fc4f2fe826de34fe8f9e8db92d8c40f6a77af
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f4059eea1fa2b53be8304d91eb38da423abb8d198f6d72a44cb2a167854b13ab
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 75ad3e139d63abc112859240eb030a4e6c4dfd0d57848afb27ad1b9fa2f1b242
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a2bfe8f7235719c2d486988ecd8249cc358ebb4e399b5eca510b8a7958b1ba17
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 4d341b29af209e40765227e2706d8acc20f7119f82800fd469f84dab3b82717f
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 0ea2990455505a1ebad491ad9ac72891dd87728295c724d1d1ce3caf60337b7b
    role: context
  - path: research/lecithinase_activity-causal-research-2026-12-13.md
    sha256: af78e47f91440777bcb5edbfb82484ed9af650f6577fb02dae0e8fcb54dc9eac
    role: context
  - path: research/lecithinase_activity-causal-sources-2026-12-13.json
    sha256: bcffbf8b416c9271faba517f54341e083cc51fcf1844d8f99fbd761dcbed368e
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000140
  path: data/traits/physiology/lecithinase_activity.yaml
  label: lecithinase activity
  kind: maintained
  ownership_note: Guarded physiology-record curation with append-only history and
    maintained products. Identifier, definition, parent, synonyms, external-xref gap
    and PROPOSED disposition retained.
scope:
  description: Complete record, all nine nodes and eight edges, definition, sources,
    protein and canonical examples, discussions, history and affected products.
  selection: One microbial enzyme-activity record; no whole-family or corpus completion
    claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000140
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Full 1988, 1993 and 1999 papers, 2022 original figure pixels and raw data,
      independently authenticated sequences of every historical preparation or fish
      isolate.
  - target: Unestablished physiology
    reason: Population prevalence, host damage, downstream uptake or growth, universal
      substrate specificity, directly observed elementary catalytic intermediates
      and measured proton/water flux.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000140
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000140
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000140
  command: uv run --offline python .temp/causal-20261210/inspect_lecithinase_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; unchanged definition indexes, unrelated
    protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - traitmech:000140
  command: uv run --offline python .temp/causal-20261210/verify_lecithinase_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twenty-three native original objects and thirteen exact evidence occurrences
    verify locally; publication remains pending.
  target_ids:
  - traitmech:000140
  command: uv run --offline python .temp/causal-20261210/verify_lecithinase_sources.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000140
  command: uv run --offline python .temp/causal-20261210/check_lecithinase_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current P09598 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000140
  command: uv run --offline python .temp/causal-20261210/run_lecithinase_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:epmc:PMID13697414-metadata-json
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjb.81.6.939-945.1961&format=json&resultType=core
  accessed_at: '2026-12-13T07:24:43.489522Z'
  support: context_only
  summary: Native paper identity, title/authors, DOI/PMID/PMCID, publication details,
    abstract absence and full-text availability links inspected. This metadata-only
    artifact does not supply a primary experimental claim. The original abstract-kind
    lookup request is retained as acquisition history; registration uses a distinct
    metadata-artifact identity after its own catalog lookup.
  snapshot_sha256: ef93d2978d9a1966014e244162862c9d4dc8b525db419a008f655ed62b4a68a2
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:PMC314763-page939-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/55f17b0e8c81/jbacter00595-0125.png
  accessed_at: '2026-12-13T07:31:09.934616Z'
  support: supports
  summary: 'Entire native original page 939 viewed at its 816×1217 resolution: title,
    authors and affiliation, received date, introductory historical survey and beginning
    of Materials and Methods. This page establishes paper identity and survey design;
    the remaining experimental methods, results, figures, tables and summary are not
    yet inspected.'
  snapshot_sha256: 9bb98234d11a0ae636db8a5bdb2db90e63b9879a23b68279156db32f8719f738
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:PMC314763-page940-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/f9db056fc0ca/jbacter00595-0126.png
  accessed_at: '2026-12-13T07:34:25.180004Z'
  support: supports
  summary: Entire original printed page 940 visually inspected, including all text
    and any table/figure pixels. Part of the complete seven-page source assessment;
    no original PDF was acquired.
  snapshot_sha256: 68a45e045283dd353c27b8aaec7c39cc6eafde0af9900ef02f81a6d7688bb2e0
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:PMC314763-page941-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/a60a6c46e437/jbacter00595-0127.png
  accessed_at: '2026-12-13T07:34:25.183077Z'
  support: supports
  summary: Entire original printed page 941 visually inspected, including all text
    and any table/figure pixels. Part of the complete seven-page source assessment;
    no original PDF was acquired.
  snapshot_sha256: c9eab451f257a0b3ebe12732ad671b2e6fbb89a85d4101caa4862861184ecac7
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:PMC314763-page942-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/bf53648a4950/jbacter00595-0128.png
  accessed_at: '2026-12-13T07:34:25.185878Z'
  support: supports
  summary: Entire original printed page 942 visually inspected, including all text
    and any table/figure pixels. Part of the complete seven-page source assessment;
    no original PDF was acquired.
  snapshot_sha256: 6dc3fb755fb314b12a2e718add96f1230ae76ae5efbfb154da9e8e8da4eee12e
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:PMC314763-page943-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/691b8d58ae4d/jbacter00595-0129.png
  accessed_at: '2026-12-13T07:34:25.188653Z'
  support: supports
  summary: Entire original printed page 943 visually inspected, including all text
    and any table/figure pixels. Part of the complete seven-page source assessment;
    no original PDF was acquired.
  snapshot_sha256: 415d4a7365bea3526ddcaa0cc2f61ba836db87f46df4a7fea5526eef92a13c20
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:PMC314763-page944-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/9e47a177946c/jbacter00595-0130.png
  accessed_at: '2026-12-13T07:34:25.191023Z'
  support: supports
  summary: Entire original printed page 944 visually inspected, including all text
    and any table/figure pixels. Part of the complete seven-page source assessment;
    no original PDF was acquired.
  snapshot_sha256: a5b2c026e6b7b768269468436a718a2ffdf6a806267cfe5981b22069479f9fe5
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:PMC314763-page945-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/c50a/314763/0170e1ca630e/jbacter00595-0131.png
  accessed_at: '2026-12-13T07:34:25.193356Z'
  support: supports
  summary: Entire original printed page 945 visually inspected, including all text
    and any table/figure pixels. Part of the complete seven-page source assessment;
    no original PDF was acquired.
  snapshot_sha256: d44b61fda9b38ab6295da78f158f7e04a14af6e0ed607b799da6cd4e84a1031c
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.2147/idr.s365254
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.2147%2FIDR.S365254&format=json&resultType=core
  accessed_at: '2026-12-13T07:37:26.135162Z'
  support: supports
  summary: Complete native primary abstract and paper identity, DOI/PMID, access links
    and metadata inspected. No complete paper or figure pixels assessed from this
    source.
  snapshot_sha256: aa068523124b3999ccc53d6e84505b343b8fc4d4c65c39310f92583dc1d0b821
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1021/bi9821216
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1021%2Fbi9821216&format=json&resultType=core
  accessed_at: '2026-12-13T07:37:26.137009Z'
  support: supports
  summary: Complete native primary abstract and paper identity, DOI/PMID, access links
    and metadata inspected. No complete paper or figure pixels assessed from this
    source.
  snapshot_sha256: ed2591acab6ea4842b14bc2d6d7f85c624b62ba252685d7eabe5be8725211769
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1006/jmbi.1993.1572
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1006%2Fjmbi.1993.1572&format=json&resultType=core
  accessed_at: '2026-12-13T07:37:26.138578Z'
  support: supports
  summary: Complete native primary abstract and paper identity, DOI/PMID, access links
    and metadata inspected. No complete paper or figure pixels assessed from this
    source.
  snapshot_sha256: 36ca11790399b422eb72bd6b29c4b87cb07d255d95a6719503d5b6a0d45b0cde
- evidence_id: source-12
  kind: database
  reference: source:uniprot:P09598-json
  locator: https://rest.uniprot.org/uniprotkb/P09598.json
  accessed_at: '2026-12-13T07:37:26.141011Z'
  support: context_only
  summary: Native reviewed identity, organism, versions, gene name, all comments/features,
    full 283-residue sequence, all six citation records and all cross-reference identifiers
    inspected; selected InterPro/Pfam/PDB/GO links reviewed. Linked publications and
    structures are separate sources.
  snapshot_sha256: 22cc6738bf0b120ff9bd4bec89a16ecc82b23478bf58b425b21768c1a78ae922
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.2147/idr.s365254
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9052338/fullTextXML
  accessed_at: '2026-12-13T07:42:42.656534Z'
  support: supports
  summary: Native identity, license, abstract, sampling, isolation/identification,
    gyrB context, lecithinase Methods/Results, gene-detection Results and Table 3,
    relevant Discussion and selected captions inspected. No original figure pixels,
    raw measurements or complete unrelated antimicrobial/pathogenicity analyses were
    independently assessed.
  snapshot_sha256: 08bc819da4df26671031b11fd5b6c5faba9393c7d5fcdd637a5c2a2ab82275d5
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1977.tb11828.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1977.tb11828.x
  accessed_at: '2026-12-13T07:42:42.676685Z'
  support: supports
  summary: Entire original ten-page paper (printed pages 459–468) read in extracted
    text and all ten rendered pages. Both tables, all three figures and captions,
    Methods, Results, Discussion and references inspected; cited earlier papers remain
    separate evidence.
  snapshot_sha256: 794efdc6fb78198fdc8ed09791a2a7e36730b6943460254dba6f4318d94c1fc6
- evidence_id: source-15
  kind: database
  reference: source:quickgo:GO0034480-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0034480
  accessed_at: '2026-12-13T07:45:21.937230Z'
  support: context_only
  summary: Complete native term identity, active status, molecular-function aspect,
    reaction definition, synonym scopes and Rhea link inspected.
  snapshot_sha256: f5bc52674cfd3ae92b5364048c08efb25973cb8bb2277465c51a8876dba4d95d
- evidence_id: source-16
  kind: database
  reference: source:interpro:IPR001531-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001531/
  accessed_at: '2026-12-13T07:45:21.939242Z'
  support: context_only
  summary: 'Complete native domain JSON inspected: identity/type, name, member signatures,
    GO links, hierarchy/overlap, unchecked description flags, cited literature, counters
    and representative structure metadata. Linked papers and structures are not automatically
    assessed.'
  snapshot_sha256: 29fd0211cc7495a79a243c580b06ecd8458aea33bb92d2c3800512498cfc330d
- evidence_id: source-17
  kind: database
  reference: source:ols4:CHEBI-57643-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57643
  accessed_at: '2026-12-13T07:45:21.940864Z'
  support: context_only
  summary: Complete native OLS identity, active status, definition when present, synonyms,
    generic formula, charge, structural annotations and cross-references inspected.
    Linked publications and individual derivatives not independently assessed.
  snapshot_sha256: e69f497db263d9b3657aea97bdae27c3da3cde067a16bed2c100e5fcf6fdd90d
- evidence_id: source-18
  kind: database
  reference: source:ols4:CHEBI-295975-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A295975
  accessed_at: '2026-12-13T07:45:21.942321Z'
  support: context_only
  summary: Complete native OLS identity, active status, definition when present, synonyms,
    generic formula, charge, structural annotations and cross-references inspected.
    Linked publications and individual derivatives not independently assessed.
  snapshot_sha256: 377c36b1140eaeba657f1a421b68b37a0dd23fcb1ec888c096a0d0847b5fd200
- evidence_id: source-19
  kind: database
  reference: source:ols4:CHEBI-17815-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17815
  accessed_at: '2026-12-13T07:45:21.943659Z'
  support: context_only
  summary: Complete native OLS identity, active status, definition when present, synonyms,
    generic formula, charge, structural annotations and cross-references inspected.
    Linked publications and individual derivatives not independently assessed.
  snapshot_sha256: 52a3903548ced1c4d517a41d0ac5f969854a5b38cdbd939c4e9fa97eb4e311f7
- evidence_id: source-20
  kind: database
  reference: source:ols4:CHEBI-29105-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29105
  accessed_at: '2026-12-13T07:45:21.945074Z'
  support: context_only
  summary: Complete native OLS identity, active status, definition when present, synonyms,
    generic formula, charge, structural annotations and cross-references inspected.
    Linked publications and individual derivatives not independently assessed.
  snapshot_sha256: 68f93af5e48567602b2010c4e9db3f451c5563b9db9a6aa663b8cb755cf80f4b
- evidence_id: source-21
  kind: primary_source
  reference: doi:10.1016/0378-1119(88)90466-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3137122%20AND%20SRC%3AMED&format=json&resultType=core
  accessed_at: '2026-12-13T07:46:32.574765Z'
  support: supports
  summary: Complete native primary abstract and bibliographic identity inspected.
    The earlier DOI-query response has zero hits and is retained unchanged; the PMID
    query resolves one matching DOI/title record. No original full paper, sequence
    figure or raw construct sequence was acquired.
  snapshot_sha256: 889d7ca9f1e320703f122cbf0698edb5942964d3fc3ade0a252f5a160794bc21
- evidence_id: source-22
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T07:50:29.733150Z'
  support: context_only
  summary: Native identity, definition, formula and charge inspected for net phosphatidylcholine
    phosphodiester hydrolysis. Original retrieval provenance retained.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-23
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378
  accessed_at: '2026-12-13T07:50:29.733150Z'
  support: context_only
  summary: Native identity, definition, formula and charge inspected for net phosphatidylcholine
    phosphodiester hydrolysis. Original retrieval provenance retained.
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular phenotype and exact molecular-function scope
  outcome: supported
  summary: The cellular enzyme-production definition is retained. GO:0034480 identifies
    PC-specific phospholipase C activity without promoting a molecular function to
    an organism-level equivalent xref. The existing xref gap and PROPOSED disposition
    remain unchanged. Diagnostic egg-yolk opacity supports an assay phenotype but
    does not uniquely identify the represented protein or its direct products.
  target_ids:
  - traitmech:000140
  evidence_ids:
  - source-15
  - source-13
  - source-3
- assessment_id: protein-function
  area: graph
  topic: Representative domain-bearing bacterial enzyme
  outcome: supported
  summary: Edge 0 connects the characterized B. cereus enzyme to PC hydrolysis using
    the complete purified-enzyme study. IPR001531 is explicitly a protein domain,
    not a whole-protein family. Its unchecked prose does not establish the mechanism
    or uniform specificity across all domain-bearing proteins. The 1977 study uses
    acid-soluble phosphorus and radioactivity readouts; it does not independently
    identify both products by structural analysis.
  target_ids:
  - traitmech:000140
  evidence_ids:
  - source-14
  - source-16
  - source-12
- assessment_id: sequence
  area: evidence
  topic: Versioned reference and historical preparation limits
  outcome: supported
  summary: P09598 entry 151/sequence 1 is a reviewed 283-residue species-level reference
    with evidence at protein level, no Proteomes cross-reference and no single top-level
    strain. Signal 1–24, propeptide 25–38 and chain 39–283 map mature Asp55 to precursor
    Asp93. The 1988 abstract describes a probable precursor and a 245-residue mature
    enzyme; full sequence figures were not inspected. Native citation metadata names
    distinct strains and variants. The AB-1 historical position-2 assignment and composition-based
    size differ from the current sequence. The focused live audit passed without inventing
    a proteome or authenticating every historical allele.
  target_ids:
  - traitmech:000140
  evidence_ids:
  - source-12
  - source-21
  - source-14
- assessment_id: chemistry
  area: graph
  topic: Net phosphodiester hydrolysis with scoped product identity
  outcome: supported
  summary: Edges 1–5 represent phosphatidylcholine and water yielding diacylglycerol,
    phosphocholine anion and hydron. The primary kinetic abstract names the two organic
    products; native GO/ChEBI identities supply the charge-explicit net equation,
    with matching elemental and charge totals. Water and proton flux are not directly
    measured, and the isotope effect alone does not establish a net proton yield.
    The sn-specific product convention does not prove stereospecificity in the 1977
    DL-substrate experiments. Free choline and inorganic phosphate are not substituted
    as direct PLC products.
  target_ids:
  - traitmech:000140
  evidence_ids:
  - source-14
  - source-10
  - source-15
  - source-17
  - source-19
  - source-18
  - source-22
  - source-23
- assessment_id: metal-model
  area: graph
  topic: Bound zinc and proposed catalytic details
  outcome: supported
  summary: Edge 6 represents zinc interaction, separately from consumed substrates.
    The 1993 primary abstract describes an inhibitor-analog complex with three active-site
    Zn ions, not a natural bound substrate. The suggested attacking water and 1999
    Asp55 activation/product-release order remain mechanistic proposals. The older
    two-zinc estimate is retained as a historical discrepancy; no universal metal
    exclusivity, direct observation of elementary intermediates or environmental temperature
    optimum is inferred.
  target_ids:
  - traitmech:000140
  evidence_ids:
  - source-11
  - source-10
  - source-14
  - source-20
- assessment_id: phenotype
  area: graph
  topic: Extracellular production and diagnostic boundaries
  outcome: supported
  summary: Edge 7 and the additional example connect culture-supernatant enzyme from
    B. cereus ATCC 10987 AB-1 with measured PC hydrolysis. The 2022 study reports
    60 lecithinase-positive isolates and 30 pc-plc-PCR-positive isolates; negative
    PCR does not prove gene absence and positive PCR does not identify the P09598
    allele. Partial gyrB sequencing of one isolate does not authenticate PLC sequences
    for all isolates. Isolate and fish denominators remain distinct, with no population-prevalence
    or host-damage inference.
  target_ids:
  - traitmech:000140
  evidence_ids:
  - source-14
  - source-13
  - source-9
- assessment_id: assay
  area: evidence
  topic: Complete original survey and source-specific limits
  outcome: supported
  summary: All seven 1961 scanned pages were inspected. Agar, broth and extract results
    can differ; agar-negative P. aeruginosa may yield active extracts. Acid-soluble
    phosphorus and free-choline detection are not unique product evidence for this
    PLC route. The authors’ staged-degradation and lipase explanations are hypotheses.
    The full 1977 paper supports condition-dependent substrate preference and preparation
    properties without universal specificity, fixed assay-rate ratios or downstream
    nutrient-growth claims.
  target_ids:
  - traitmech:000140
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-14
- assessment_id: provenance
  area: provenance
  topic: Native originals and exact-commit checks
  outcome: supported
  summary: Twenty-three native source objects and thirteen exact evidence occurrences
    verify locally. The full ten-page 1977 PDF and seven 1961 page images were read;
    2022 XML inspection was scoped, and the 1988/1993/1999 papers remain abstract-level.
    Failed PDF responses and the zero-hit DOI query were retained as unselected retrieval
    outcomes. Twenty-one sources were registered after final lookup review; two chemicals
    were reverified without reimport. Drive publication remains pending. Guarded writer/history,
    maintained products, focused protein audit and exact-source-commit QC passed.
    This target did not repeat CBORG probes after preceding budget failures; Context7
    availability evidence is historical.
  target_ids:
  - traitmech:000140
  evidence_ids:
  - source-1
  - source-3
  - source-14
  - source-21
  - source-13
  - source-12
  - source-22
  - source-23
findings: []
actions: []
links:
- research/lecithinase_activity-causal-sources-2026-12-13.json
- research/lecithinase_activity-causal-research-2026-12-13.md
- history/records/lecithinase_activity/2026-12-13T075641Z-codex-0ad611.yaml
limitations:
- Author self-review only; no independent or human scientific sign-off, paid research,
  mapping-status promotion, PR or merge.
- 'The complete 1977 ten-page licensed PDF and all seven original 1961 scanned page
  images were inspected, including figures and tables. Private OCR and PDF text extraction
  are aids, not separately acquired originals. No 1961 PDF was acquired: Europe PMC
  returned an access error and the NCBI PDF URL returned an HTML challenge. The 1961
  metadata-only object has no abstract and is used only for citation identity.'
- The 1988 sequence, 1993 structure and 1999 kinetics papers were inspected through
  their native indexed primary abstracts only. Full methods, figures and exact constructs
  were not authenticated. The 1988 DOI query returned no hit; a PMID query supplied
  the matching abstract. A zero-hit search does not establish publication absence.
- The 1977 purified culture-supernatant enzyme establishes extracellular B. cereus
  activity on phosphatidylcholine. Its readouts do not directly identify both product
  structures. The later kinetic abstract names diacylglycerol and phosphorylcholine;
  water activation by Asp55 and release order are proposed interpretations. The 1993
  structure contains a competitive inhibitor analog, not the natural bound substrate,
  and its attacking-water assignment is a proposal.
- Native GO:0034480 and ChEBI identities supply the charge-explicit reference reaction.
  Water consumption and hydron production are net bookkeeping, not measured bulk flux
  or membrane transport. The sn-specific diacylglycerol representation does not retroactively
  establish stereospecificity in 1977 DL-substrate assays. No free choline or inorganic
  phosphate is substituted as the direct PLC product.
- Zinc is a bound catalytic-metal context, not consumed substrate. The 1993 abstract
  reports three active-site Zn ions; the 1977 paper cites a historical two-zinc estimate.
  These are different evidence states, not a single consistent measurement. No universal
  metal exclusivity or environmental temperature optimum is inferred.
- Current reviewed P09598 entry 151/sequence 1 is a 283-residue species-level reference
  with evidence at protein level and no Proteomes cross-reference. Mature chain 39–283
  maps mature Asp55 to precursor Asp93. The native citation metadata names SE1, VKM
  B-164 and IAM 1208 in distinct contexts and retains sequence variants. The 1977
  AB-1 preparation has a different position-2 assignment and composition-based size
  estimate. No exact equivalence among all historical preparations or fish isolates
  is asserted.
- InterPro IPR001531 is a protein domain, not a whole-protein family. It supplies
  identity only; its unchecked narrative is not mechanism evidence. The graph is scoped
  to the characterized domain-bearing B. cereus representative. GO molecular function
  is not an equivalent organism-level TraitRecord xref, so the existing xref gap remains
  open.
- The 2022 native XML was inspected for relevant identity, license, sampling, lecithinase
  and gene-detection sections, Table 3 and selected captions. Original figure pixels,
  raw sequence data and unrelated pathogenicity/antimicrobial analyses were not independently
  reviewed. All 60 cultured isolates were lecithinase-positive, while pc-plc PCR was
  positive in 30 of 60; these endpoints do not assign an exact allele or prove gene
  absence. Fish and isolate denominators differ, and partial gyrB sequencing is not
  PLC or whole-genome authentication. No population prevalence or host-damage causality
  is inferred.
- The original 1961 survey shows assay-dependent detection in agar, broth and crude
  extracts. Acid-soluble phosphorus and free choline are not unique direct PLC-product
  evidence; the authors’ staged-breakdown and lipase explanations remain hypotheses.
  No universal diagnostic sensitivity, downstream uptake or growth claim is added.
- Twenty-three native source objects and thirteen exact evidence occurrences were
  verified locally. Twenty-one newly selected objects were registered after final
  catalog lookup review; two existing chemical objects were reverified without reimport.
  Original acquisition timestamps and lookup-at-fetch state are retained. List-zero/get-one
  outcomes do not establish remote absence. Drive publication remains pending, not
  shared. No library pins, limits or allowlists were changed.
- LBNL Wiley TDM, shared-library checks, native database retrieval and web discovery
  supplied evidence. This target did not repeat CBORG Tavily/Valency probes after
  gelatinase budget failures; the Context7 failure is historical, not a fresh availability
  claim.
tags:
- microbiology
- lecithinase
- phospholipase
- hydrolysis
- zinc
```
