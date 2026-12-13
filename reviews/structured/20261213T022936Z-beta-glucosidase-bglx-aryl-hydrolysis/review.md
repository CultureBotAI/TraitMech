# Beta-glucosidase: BglX aryl-substrate chemistry, inhibition and family identity

- Review: 20261213T022936Z-beta-glucosidase-bglx-aryl-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T01:26:34Z
- Finished UTC: 2026-12-13T02:29:36Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the representative BglX aryl-glucoside mechanism, conditional glucose inhibition, exact family identity and independently supported strain phenotypes, with measured and chemically inferred products distinguished.

## Scope And Provenance

Complete record, all seven graph nodes and seven edges, protein reference, citations, canonical examples, discussions, history and affected derived products.

Selection: One microbial enzyme-activity record; this is not a whole-family or corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ddc9f62272125af8df833beeff53ea2a8ba70eaf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000146 | data/traits/physiology/beta_glucosidase_activity.yaml | maintained | beta-glucosidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000146 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000146 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000146 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000146 | Rendered scientific fields agree; unrelated protein uses, mapping owners and the ontology lock remain preserved. |
| source-integrity | passed | True | traitmech:000146 | Seventeen source objects and fifteen exact evidence occurrences verify; publication is pending. |
| candidate-science | passed | True | traitmech:000146 | Maintained schema, graph, predicate, snippet, anchor, coverage and grounding checks passed. |
| focused-uniprot | passed | True | traitmech:000146 | Current P33363 primary accession, taxon, reviewed status and entry/sequence versions passed the live audit. |

## Scientific And Domain Assessments

### Organism phenotype, hierarchy and retained definition

identity: supported. Targets: traitmech:000146.

The record denotes cellular production of active beta-glucosidases, retaining the phenotype parent and PROPOSED disposition. GO0008422 is a molecular function and is not an equivalent organism-trait xref. The Singh definition is review-level support; the exact canonical Flavobacterium species identifier is independently confirmed by the native taxonomy response.

### BglX function and model-substrate input

graph: supported. Targets: traitmech:000146.

Graph beta_glucosidase_hydrolysis_sketch edges0/1 connect BglX to the catalytic function and supplied pNPGlc. Primary purified-enzyme kinetic measurements, substrate dependence and mutant comparisons support the relationship. Kcat is reported in inverse minutes. Source K-12 genomic DNA, BL21(DE3) expression host and current protein reference remain distinct; no exact experimental-stock sequence identity is claimed.

### Measured chromophore and chemically inferred water/glucose

graph: supported. Targets: traitmech:000146.

Edges2-4 distinguish inferred water input and glucose output from measured nitrophenol formation. The neutral formula balance is valid chemical interpretation, not a directly measured stoichiometric or isotope result. The disaccharide glucose-oxidase assay does not independently measure pNPGlc-derived glucose. The glucose class does not fix the initial anomer, and the neutral nitrophenol node does not assert an exclusive solution protonation state.

### Conditional inhibition by added glucose

graph: supported. Targets: traitmech:000146.

Edge5 represents the reduction of pNPGlc-hydrolyzing activity with 125 mM added glucose under the tested pH7 assay. No Ki, binding mode or in vivo feedback is inferred. The same glucose class can be a chemically inferred reaction product and separately supplied inhibitor without claiming that product accumulation reached the experimental inhibitor concentration.

### Whole-protein family and organism-specific reference

grounding: supported. Targets: traitmech:000146.

NCBIfam NF011678/PRK15098 identifies BglX and matches P33363 native cross-reference. IPR001764 is a broad N-terminal domain and is retracted as exact whole-protein identity. P33363 is active, reviewed, entry170/sequence2, 765 residues, taxon83333, with bglX/yohA, b2132/JW2120 and UP000000625. Native protein-existence level3 is retained explicitly; reviewed status does not convert it to level1. Model membership does not establish universal specificity or direct catalytic-residue chemistry.

### Corrected author attributions and independent API ZYM observations

evidence: supported. Targets: traitmech:000146.

Jin2014, not An, supports the retained DCY69T example; Lee2024, not Ma, reports an NK41 score5 and NK46 score0. Their strain-level assays support the phenotype interpretation at edge6 without assigning BglX to those strains. Lee provides incubation, inoculum and color-reading conditions; Jin defers to the manufacturer. Glyph defects and unavailable supplement figures limit Jin quantitative interpretation. Yang1996 is used within its inspected abstract scope.

### Substrate and physiological boundaries

completeness: supported. Targets: traitmech:000146.

All seven represented relationships have bounded support. The primary study favors tested galactosides and finds no detectable cellobiose or maltose hydrolysis under its assay; lactose hydrolysis is a separate beta-galactosidic mechanism. Mutation and model results do not uniquely establish atomic roles. Native physiological substrate, complete assay-allele identity and endogenous ecological function remain open. Historical discussion rationales are qualified without rewriting the original curation events.

### Guarded writing and exact-source validation

provenance: supported. Targets: traitmech:000146.

Seventeen source objects and immutable local library records verify, with fifteen case-sensitive evidence occurrences after documented text extraction normalization. The native family source improved the initial private label-only draft; a later private revision clarified historical discussion scope. The guarded curation event, append-only history, maintained regeneration, live protein audit, product verification and committed-source QC passed. Library publication is pending and no independent sign-off or status promotion is implied.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | pmcid:PMC10509532; https://e-century.us/files/ijbmb/14/4/ijbmb0152306.pdf | supports | Complete 13-page publisher PDF text, main Tables1-2, Figures1-4, supplementary FiguresS1-S3 and TableS1 assessed. Rendered pages1-9 and12-13 visually inspected; bibliography/contact pages10-11 were text-read. Native XML failedHTTP500. Public PubMed37736388 search metadata cross-links PMCID10509532 and matches title/authors/year/journal/pages. Raw measurements, deposited construct sequences and other cited studies not acquired. No explicit reuse license found in the inspected PDF text; rights retained unknown. |
| source-2 | source:uniprot:P33363-json; https://rest.uniprot.org/uniprotkb/P33363.json | context_only | Native identity, reviewed status, gene/loci, organism, protein-existence level, comments, complete765-residue sequence, features, references and cross-references inspected. Primary2023 source is K-12 DNA expressed in BL21(DE3); exact substrain and deposited construct identity remain unverified. |
| source-3 | source:ols:GO0008422-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0008422 | context_only | Complete native active-term definition, namespace, synonyms and cross-references inspected. Molecular-function class is distinct from organism phenotype; native chemical release statement is interpretation, not an experimental assay. |
| source-4 | source:interpro:IPR001764-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001764/ | context_only | Complete native domain record, type, descriptions, integrated signatures, GO terms, literature and cross-references inspected. Descriptions are non-LLM but marked unchecked; constituent literature was not independently reassessed. |
| source-5 | doi:10.1007/s13205-015-0328-z; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1007%2Fs13205-015-0328-z&amp;format=json&amp;resultType=core&amp;pageSize=1 | context_only | Secondary review, not primary experimental evidence. Returned native citation identity, authors, journal/year/pages, abstract, publication types, OA indicators and available full-text links inspected. Query requested one result; hitCount is retained and no exhaustive result-set claim is made. Full experimental methods are outside this metadata response. |
| source-6 | doi:10.2323/jgam.60.59; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.2323%2Fjgam.60.59&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Returned native citation identity, authors, journal/year/pages, abstract, publication types, OA indicators and available full-text links inspected. Query requested one result; hitCount is retained and no exhaustive result-set claim is made. Full experimental methods are outside this metadata response. |
| source-7 | doi:10.3390/microorganisms12040776; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.3390%2Fmicroorganisms12040776&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Returned native citation identity, authors, journal/year/pages, abstract, publication types, OA indicators and available full-text links inspected. Query requested one result; hitCount is retained and no exhaustive result-set claim is made. Full experimental methods are outside this metadata response. |
| source-8 | doi:10.1099/13500872-142-7-1659; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1099%2F13500872-142-7-1659&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Returned native citation identity, authors, journal/year/pages, abstract, publication types, OA indicators and available full-text links inspected. Query requested one result; hitCount is retained and no exhaustive result-set claim is made. Full experimental methods are outside this metadata response. |
| source-9 | doi:10.1007/s13205-015-0328-z; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4697909/fullTextXML | context_only | Secondary review, not primary experimental evidence. Native identifiers, author/title/journal metadata, abstract, license, Introduction including Figure1 caption, Types/classification section, and Catalytic mechanism section including Figure2 caption inspected. This is a review, not BglX primary experimental evidence. Other organism/application sections and figure pixels were not assessed. First XML acquisition timed out; a preserved separate retry succeeded. |
| source-10 | doi:10.3390/microorganisms12040776; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11052174/fullTextXML | supports | Native identity, authors, CC BY4.0 license, strain/culture Methods2.1, enzyme-panel Methods2.8, statistics2.14, Results3.4 and complete Table3 inspected. Clinical and unrelated safety/probiotic claims were not assessed or adopted. No supplementary-material element occurs in this response; external supplements were not exhaustively searched. |
| source-11 | doi:10.2323/jgam.60.59; https://www.jstage.jst.go.jp/article/jgam/60/2/60_59/_pdf | supports | Original six-page publisher PDF preserved. Title, abstract, strain isolation, biochemical methods, Table1 with its footnote, ginsenoside results, species description and supplement captions inspected in extracted text; rendered pages2-4 visually inspected. Raw extraction checked the two-column species-description quotation. Supplement images and original strain/sequence deposits were not acquired. |
| source-12 | source:ols:CHEBI90259-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:90259 | context_only | Complete native term response inspected, including exact identifier, active status, definition, synonyms, formula, charge, structure strings and cross-reference fields. The cited external primary papers and cross-reference target pages were not independently inspected. |
| source-13 | source:ols:CHEBI16836-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16836 | context_only | Complete native term response inspected, including exact identifier, active status, definition, synonyms, formula, charge, structure strings and cross-reference fields. The cited external primary papers and cross-reference target pages were not independently inspected. |
| source-14 | source:ols:NCBITaxon1222002-json; https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms?obo_id=NCBITaxon:1222002 | context_only | Complete native taxonomy term response inspected: active species-rank identifier and exact scientific label agree with the retained canonical example. It contains no beta-glucosidase observation; Jin2014 supplies the strain phenotype. |
| source-15 | source:ncbi:NF011678-family-html; https://www.ncbi.nlm.nih.gov/Structure/cdd/NF011678 | context_only | Native CDD family header, name, description, accession, source, PSSM identifier and displayed alignment statistics inspected. UniProt P33363 has the same native NCBIfam cross-reference. The alignment was not exhaustively reanalyzed, no independent HMM search was run, and this is family identity evidence rather than biochemical validation. The separately preserved PGAP landing HTML lacked loaded family data; search snippets were not used as final evidence. |
| source-16 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water identity, formula, charge and structure read. One water per aryl glucoside hydrolysis is chemical interpretation; the BglX assay did not directly measure water consumption. Original provider retrieval time remains unknown. |
| source-17 | source:ols:CHEBI17634-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17634 | context_only | Native D-glucose class, active identity, formula, charge, synonyms and available cross-references read. This class does not assert a single initial anomer. Glucose is an inferred product of the aryl-glucoside reaction and an experimentally added inhibitor; pNPGlc-derived free glucose was not separately measured. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off, paid research or status promotion.
- The BglX experiment used K-12 genomic DNA from ATCC and recombinant expression in BL21(DE3). The exact K-12 substrain/catalog number and complete construct-to-reference identity were not independently established. Reviewed P33363 entry 170/sequence 2 is the K-12 reference, 765 residues, with native protein-existence level 3 (inferred from homology). Reviewed status and the separate primary biochemical experiment are different evidence types.
- Model-substrate kinetics were measured at room temperature in 50 mM Tris, pH 7.0, using 1-2 micromolar protein and a 5 min absorbance assay. Table 2 reports kcat in inverse minutes, not inverse seconds. The primary preparation favored galactose-containing substrates. Cellobiose and maltose were negative under the separate disaccharide assay; this is not a universal absence claim. Inconsistent laminarin/laminaritriose naming prevents a broader polymer-specific conclusion.
- The pNPGlc experiment measured nitrophenol chromophore formation. D-glucose and water consumption are chemical interpretation of the hydrolysis class, not independently measured pNPGlc-product stoichiometry. The glucose-oxidase method was applied to disaccharides. Neutral-form formulas balance, but initial glucose anomer and product protonation fractions were not measured.
- Inhibition was measured with 125 mM added glucose and 5.0 mM pNPGlc over 10 min at pH 7.0. The graph does not assert a Ki, binding pose, competitive mode, or physiological feedback. D111N and D287G activity losses, residual galactoside activity and the E293Q effects support functional involvement without uniquely proving the modeled atomic mechanism.
- The primary paper reports mean and SD from three experiments; independent enzyme-preparation replication was not specified. Growth spot dilutions and overexpression biofilm measurements do not establish an endogenous K-12 ecological role. Native physiological substrate and full assay-allele identity remain open.
- NCBIfam NF011678/PRK15098 is a source-backed family identity and is linked from P33363. The CDD header and model statistics were inspected; no independent family alignment/HMM analysis or universal substrate-specificity validation was performed. The separately preserved PGAP landing HTML lacked loaded family data.
- Jin et al. 2014 and Lee et al. 2024 support API ZYM phenotypes of particular strains, not identified enzymes. Jin PDF extraction and rendering had missing font mappings, affecting some signs and ranges; only legible positive beta-glucosidase wording is adopted. Supplemental figure pixels were not acquired. The Lee enzyme panel is semiquantitative, with categorical scores but no dispersion in Table 3; unrelated safety and health claims were not assessed.
- The Singh source is a review. Its generalized catalytic-residue description is not transferred to BglX. Its native XML was acquired on a preserved retry after a timeout. Yang1996 full HTML returned403; the retained citation was assessed through its native abstract, not uninspected methods. The native 2023 PDF includes the main paper and supplement, with text inspected throughout and rendered pages 1-9 and 12-13 inspected visually.
- Seventeen selected source objects and immutable library records verify, with fifteen exact evidence occurrences. Source excerpts were checked case-sensitively after documented whitespace, XML inline-tag and PDF line-wrap handling. Library publication remains pending; failed gets and empty catalog lists do not establish remote absence. The reused water source retains an unknown original provider retrieval time. Previously recorded CBORG budget failures and Elsevier rate limits remain respected.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T022936Z-beta-glucosidase-bglx-aryl-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Beta-glucosidase: BglX aryl-substrate chemistry, inhibition and family identity'
started_at: '2026-12-13T01:26:34Z'
finished_at: '2026-12-13T02:29:36Z'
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
summary: Assess the representative BglX aryl-glucoside mechanism, conditional glucose
  inhibition, exact family identity and independently supported strain phenotypes,
  with measured and chemically inferred products distinguished.
source:
  git_revision: ddc9f62272125af8df833beeff53ea2a8ba70eaf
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
    sha256: c5b366d1438a9d03867be926f8dca6142ec12c8f104284d84f03a385fac857f7
    role: context
  - path: app/dashboard/priority.json
    sha256: 83277f0f3675e55225c1454e18abf86bb464886e49df2fea65e402b9661feab3
    role: context
  - path: app/discussions/data.js
    sha256: 095a86ce809fd81377a40dfca1efcce7625ea5027d175dd2ecccf7ee68c6a831
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/beta_glucosidase_activity.yaml
    sha256: 94dccd0a107702a227aba8ad3d2c41da109879ff8bfe3f68bb718d3bd2ce7534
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
  - path: history/records/beta_glucosidase_activity/2026-12-13T020636Z-codex-04ddd1.yaml
    sha256: b289f320fc0e684049e615941c99fcf79c2a00a8da76bb64b11b75da3052387e
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 9dcb59b3c75b5e75d1dba802617fd781440dac97080cd7db61f96c4b11dcf609
    role: context
  - path: pages/category/physiology.html
    sha256: a51f629818b479729e2b3f2dd3c7d861e932fecca9f7131ca8b79d715d817ac0
    role: context
  - path: pages/data/traits.json
    sha256: 4cb1277c9a1cb2260c2ce9d46ff47c7b3d457923d4eeed4bb3bfb421e6673280
    role: context
  - path: pages/traits/physiology/beta_glucosidase_activity.html
    sha256: a73427c7976b3aa148b402033e80fbe8d162a4be73155d4c6a88ee369907dfe9
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 87343a13757daee8f78d1a430b4db6bb9db6a0e6c77a9ae022a27f5bdeb23c31
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 71e6f98d3c2a23117cfc6d0fc2397b1aedc498f66df221bdc48d571330b872f4
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 522419fb3e806adf7cdc1e9ee2b58ad4c6701c26e9a97da3abbe1e02bd2598b7
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 91aa632e9dd916ad296134baaf1008f4510d027d789f820ff141779373c43a87
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 1c45e115fd649c32207cdcdbf786c15ba9fa805f0d95f63bd7cc5a459a5bf74d
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 44b6f6c9deda0c0ddea6d6fe5bda06e695e3295a6cb21f0b020d291ca20679f4
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 287c3fc75a8e6adffb4b62e0efb63c3c1b3bc008fcaa787969818258bc8689a2
    role: context
  - path: research/beta_glucosidase_activity-causal-research-2026-12-13.md
    sha256: 1528de404132d4526f22f05c88984c22a9f927e18782c7c8570f62ce928b2e24
    role: context
  - path: research/beta_glucosidase_activity-causal-sources-2026-12-13.json
    sha256: d81e94283f19b56bdb88adfdc512289e96ce26402095d50a1ce815a5c15216eb
    role: context
  - path: research/traits/ecology/saprotrophy-deep-research-falcon.md
    sha256: a6e9c428c1357f23d55a2cec4e916f5b42a09790ff5c3e93c048a400198128fd
    role: context
  - path: research/traits/metabolism/cellulolysis-deep-research-codex.md
    sha256: aaceaf88c5a6e4be31e0c67ef0d06bc0adfb4718cd394d11974c9afc6505fd1f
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
- target_id: traitmech:000146
  path: data/traits/physiology/beta_glucosidase_activity.yaml
  label: beta-glucosidase activity
  kind: maintained
  ownership_note: Guarded curation of one physiology record; definition, identifier,
    parent, canonical taxa and PROPOSED status retained.
scope:
  description: Complete record, all seven graph nodes and seven edges, protein reference,
    citations, canonical examples, discussions, history and affected derived products.
  selection: One microbial enzyme-activity record; this is not a whole-family or corpus
    completion claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000146
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected or unavailable source material
    reason: Yang1996 full methods, Jin2014 supplemental figure pixels, native raw
      assay measurements and independently authenticated historical assay-stock sequences
      were not available or assessed.
  - target: Other glycosidases and native ecological mechanisms
    reason: No substrate specificity is transferred to all BglX orthologs. Lactose
      hydrolysis, growth, cellulose breakdown, transport and biofilm mechanisms are
      outside this representative beta-glucosidase graph.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000146
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000146
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000146
  command: uv run --offline python .temp/causal-20261210/inspect_bglu_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; unrelated protein uses, mapping owners
    and the ontology lock remain preserved.
  target_ids:
  - traitmech:000146
  command: uv run --offline python .temp/causal-20261210/verify_bglu_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Seventeen source objects and fifteen exact evidence occurrences verify;
    publication is pending.
  target_ids:
  - traitmech:000146
  command: uv run --offline python .temp/causal-20261210/verify_bglu_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Maintained schema, graph, predicate, snippet, anchor, coverage and grounding
    checks passed.
  target_ids:
  - traitmech:000146
  command: uv run --offline python .temp/causal-20261210/check_bglu_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current P33363 primary accession, taxon, reviewed status and entry/sequence
    versions passed the live audit.
  target_ids:
  - traitmech:000146
  command: uv run --offline python .temp/causal-20261210/run_bglu_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: pmcid:PMC10509532
  locator: https://e-century.us/files/ijbmb/14/4/ijbmb0152306.pdf
  accessed_at: '2026-12-13T01:31:32.683927Z'
  support: supports
  summary: Complete 13-page publisher PDF text, main Tables1-2, Figures1-4, supplementary
    FiguresS1-S3 and TableS1 assessed. Rendered pages1-9 and12-13 visually inspected;
    bibliography/contact pages10-11 were text-read. Native XML failedHTTP500. Public
    PubMed37736388 search metadata cross-links PMCID10509532 and matches title/authors/year/journal/pages.
    Raw measurements, deposited construct sequences and other cited studies not acquired.
    No explicit reuse license found in the inspected PDF text; rights retained unknown.
  snapshot_sha256: fc1b235fd7fa9efd14b6ebf948c0446786f8a1365d8d2a97d1d9a556410d4dff
- evidence_id: source-2
  kind: database
  reference: source:uniprot:P33363-json
  locator: https://rest.uniprot.org/uniprotkb/P33363.json
  accessed_at: '2026-12-13T01:36:53.737950Z'
  support: context_only
  summary: Native identity, reviewed status, gene/loci, organism, protein-existence
    level, comments, complete765-residue sequence, features, references and cross-references
    inspected. Primary2023 source is K-12 DNA expressed in BL21(DE3); exact substrain
    and deposited construct identity remain unverified.
  snapshot_sha256: d785faa0134c38b15d6cd747699de4ce101c62c7a886702111e56544c7122385
- evidence_id: source-3
  kind: database
  reference: source:ols:GO0008422-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0008422
  accessed_at: '2026-12-13T01:36:53.739292Z'
  support: context_only
  summary: Complete native active-term definition, namespace, synonyms and cross-references
    inspected. Molecular-function class is distinct from organism phenotype; native
    chemical release statement is interpretation, not an experimental assay.
  snapshot_sha256: ec4a44c0e8e32c22d42259aea1e61ac04059359c507f9579c468730941a552f2
- evidence_id: source-4
  kind: database
  reference: source:interpro:IPR001764-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001764/
  accessed_at: '2026-12-13T01:36:53.740195Z'
  support: context_only
  summary: Complete native domain record, type, descriptions, integrated signatures,
    GO terms, literature and cross-references inspected. Descriptions are non-LLM
    but marked unchecked; constituent literature was not independently reassessed.
  snapshot_sha256: 6de0a3a7844ae7541736d8b249dd15710a8b1e2f34fba0268c76a883d025e44f
- evidence_id: source-5
  kind: authority
  reference: doi:10.1007/s13205-015-0328-z
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1007%2Fs13205-015-0328-z&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T01:36:53.741156Z'
  support: context_only
  summary: Secondary review, not primary experimental evidence. Returned native citation
    identity, authors, journal/year/pages, abstract, publication types, OA indicators
    and available full-text links inspected. Query requested one result; hitCount
    is retained and no exhaustive result-set claim is made. Full experimental methods
    are outside this metadata response.
  snapshot_sha256: 2ded5950e1e66b65bcefb8915e796ea765f1d1c4da08fef13522fe7f8ff25d65
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.2323/jgam.60.59
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.2323%2Fjgam.60.59&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T01:36:53.742115Z'
  support: supports
  summary: Returned native citation identity, authors, journal/year/pages, abstract,
    publication types, OA indicators and available full-text links inspected. Query
    requested one result; hitCount is retained and no exhaustive result-set claim
    is made. Full experimental methods are outside this metadata response.
  snapshot_sha256: 20682f48f34b7168a87f6584a68bb7a41b0412afd948acddc1eeb6c77182eb4b
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.3390/microorganisms12040776
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.3390%2Fmicroorganisms12040776&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T01:36:53.742750Z'
  support: supports
  summary: Returned native citation identity, authors, journal/year/pages, abstract,
    publication types, OA indicators and available full-text links inspected. Query
    requested one result; hitCount is retained and no exhaustive result-set claim
    is made. Full experimental methods are outside this metadata response.
  snapshot_sha256: 4f396e27b6964058a8f98587c3115907368eece37807cf2083e2ea1deafd8174
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1099/13500872-142-7-1659
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1099%2F13500872-142-7-1659&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T01:36:53.743347Z'
  support: supports
  summary: Returned native citation identity, authors, journal/year/pages, abstract,
    publication types, OA indicators and available full-text links inspected. Query
    requested one result; hitCount is retained and no exhaustive result-set claim
    is made. Full experimental methods are outside this metadata response.
  snapshot_sha256: cd980cdeae3e20677a032f273887a78cddc298760a6b82061b7ea9edf9147a2c
- evidence_id: source-9
  kind: authority
  reference: doi:10.1007/s13205-015-0328-z
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4697909/fullTextXML
  accessed_at: '2026-12-13T01:45:43.889841Z'
  support: context_only
  summary: Secondary review, not primary experimental evidence. Native identifiers,
    author/title/journal metadata, abstract, license, Introduction including Figure1
    caption, Types/classification section, and Catalytic mechanism section including
    Figure2 caption inspected. This is a review, not BglX primary experimental evidence.
    Other organism/application sections and figure pixels were not assessed. First
    XML acquisition timed out; a preserved separate retry succeeded.
  snapshot_sha256: 0f07d51fdb6b8bc7746a2875fcfb522926ce200ba13d4e18f49f6aa0d5cfd29d
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.3390/microorganisms12040776
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11052174/fullTextXML
  accessed_at: '2026-12-13T01:45:44.273567Z'
  support: supports
  summary: Native identity, authors, CC BY4.0 license, strain/culture Methods2.1,
    enzyme-panel Methods2.8, statistics2.14, Results3.4 and complete Table3 inspected.
    Clinical and unrelated safety/probiotic claims were not assessed or adopted. No
    supplementary-material element occurs in this response; external supplements were
    not exhaustively searched.
  snapshot_sha256: 46145a4e25fd4e17192d63d5e22740a6bc140964f5856ef7b21976676fe62716
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.2323/jgam.60.59
  locator: https://www.jstage.jst.go.jp/article/jgam/60/2/60_59/_pdf
  accessed_at: '2026-12-13T01:45:44.636456Z'
  support: supports
  summary: Original six-page publisher PDF preserved. Title, abstract, strain isolation,
    biochemical methods, Table1 with its footnote, ginsenoside results, species description
    and supplement captions inspected in extracted text; rendered pages2-4 visually
    inspected. Raw extraction checked the two-column species-description quotation.
    Supplement images and original strain/sequence deposits were not acquired.
  snapshot_sha256: 8a5fbd2c3aa43807ed0b916d26072103eab7a409cdf4b07419c09b39fd8379c7
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI90259-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:90259
  accessed_at: '2026-12-13T01:45:44.993244Z'
  support: context_only
  summary: Complete native term response inspected, including exact identifier, active
    status, definition, synonyms, formula, charge, structure strings and cross-reference
    fields. The cited external primary papers and cross-reference target pages were
    not independently inspected.
  snapshot_sha256: b196cfcb1088407dece2623795fb12b7dafc85f904896f290a6ceb9876c49e68
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI16836-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16836
  accessed_at: '2026-12-13T01:45:45.352686Z'
  support: context_only
  summary: Complete native term response inspected, including exact identifier, active
    status, definition, synonyms, formula, charge, structure strings and cross-reference
    fields. The cited external primary papers and cross-reference target pages were
    not independently inspected.
  snapshot_sha256: 9ab5bc7b90820feb2316974b46b8bd60503d7ba65112dec678440491af0d0f69
- evidence_id: source-14
  kind: database
  reference: source:ols:NCBITaxon1222002-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms?obo_id=NCBITaxon:1222002
  accessed_at: '2026-12-13T01:52:37.672885Z'
  support: context_only
  summary: 'Complete native taxonomy term response inspected: active species-rank
    identifier and exact scientific label agree with the retained canonical example.
    It contains no beta-glucosidase observation; Jin2014 supplies the strain phenotype.'
  snapshot_sha256: 3c619e85fe45bb1abfb28d01b397a81dd198419a8f8ab42a146853bac2a836c3
- evidence_id: source-15
  kind: database
  reference: source:ncbi:NF011678-family-html
  locator: https://www.ncbi.nlm.nih.gov/Structure/cdd/NF011678
  accessed_at: '2026-12-13T01:54:28.977906Z'
  support: context_only
  summary: Native CDD family header, name, description, accession, source, PSSM identifier
    and displayed alignment statistics inspected. UniProt P33363 has the same native
    NCBIfam cross-reference. The alignment was not exhaustively reanalyzed, no independent
    HMM search was run, and this is family identity evidence rather than biochemical
    validation. The separately preserved PGAP landing HTML lacked loaded family data;
    search snippets were not used as final evidence.
  snapshot_sha256: 4812f45d3a0714fe304f8e37d122957c6c3dae0fed635a3e8d94cc8e2d7213e0
- evidence_id: source-16
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T01:47:12.933321Z'
  support: context_only
  summary: Native water identity, formula, charge and structure read. One water per
    aryl glucoside hydrolysis is chemical interpretation; the BglX assay did not directly
    measure water consumption. Original provider retrieval time remains unknown.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI17634-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17634
  accessed_at: '2026-12-13T01:47:12.933321Z'
  support: context_only
  summary: Native D-glucose class, active identity, formula, charge, synonyms and
    available cross-references read. This class does not assert a single initial anomer.
    Glucose is an inferred product of the aryl-glucoside reaction and an experimentally
    added inhibitor; pNPGlc-derived free glucose was not separately measured.
  snapshot_sha256: a557836e39f28a1be2a6105b65ff759776a5c90d3f247e09e87812f39e310d8d
assessments:
- assessment_id: identity
  area: identity
  topic: Organism phenotype, hierarchy and retained definition
  outcome: supported
  summary: The record denotes cellular production of active beta-glucosidases, retaining
    the phenotype parent and PROPOSED disposition. GO0008422 is a molecular function
    and is not an equivalent organism-trait xref. The Singh definition is review-level
    support; the exact canonical Flavobacterium species identifier is independently
    confirmed by the native taxonomy response.
  target_ids:
  - traitmech:000146
  evidence_ids:
  - source-9
  - source-3
  - source-14
  - source-11
- assessment_id: protein-function
  area: graph
  topic: BglX function and model-substrate input
  outcome: supported
  summary: Graph beta_glucosidase_hydrolysis_sketch edges0/1 connect BglX to the catalytic
    function and supplied pNPGlc. Primary purified-enzyme kinetic measurements, substrate
    dependence and mutant comparisons support the relationship. Kcat is reported in
    inverse minutes. Source K-12 genomic DNA, BL21(DE3) expression host and current
    protein reference remain distinct; no exact experimental-stock sequence identity
    is claimed.
  target_ids:
  - traitmech:000146
  evidence_ids:
  - source-1
  - source-2
  - source-12
- assessment_id: products
  area: graph
  topic: Measured chromophore and chemically inferred water/glucose
  outcome: supported
  summary: Edges2-4 distinguish inferred water input and glucose output from measured
    nitrophenol formation. The neutral formula balance is valid chemical interpretation,
    not a directly measured stoichiometric or isotope result. The disaccharide glucose-oxidase
    assay does not independently measure pNPGlc-derived glucose. The glucose class
    does not fix the initial anomer, and the neutral nitrophenol node does not assert
    an exclusive solution protonation state.
  target_ids:
  - traitmech:000146
  evidence_ids:
  - source-1
  - source-9
  - source-12
  - source-16
  - source-17
  - source-13
- assessment_id: inhibition
  area: graph
  topic: Conditional inhibition by added glucose
  outcome: supported
  summary: Edge5 represents the reduction of pNPGlc-hydrolyzing activity with 125
    mM added glucose under the tested pH7 assay. No Ki, binding mode or in vivo feedback
    is inferred. The same glucose class can be a chemically inferred reaction product
    and separately supplied inhibitor without claiming that product accumulation reached
    the experimental inhibitor concentration.
  target_ids:
  - traitmech:000146
  evidence_ids:
  - source-1
  - source-17
- assessment_id: grounding
  area: grounding
  topic: Whole-protein family and organism-specific reference
  outcome: supported
  summary: NCBIfam NF011678/PRK15098 identifies BglX and matches P33363 native cross-reference.
    IPR001764 is a broad N-terminal domain and is retracted as exact whole-protein
    identity. P33363 is active, reviewed, entry170/sequence2, 765 residues, taxon83333,
    with bglX/yohA, b2132/JW2120 and UP000000625. Native protein-existence level3
    is retained explicitly; reviewed status does not convert it to level1. Model membership
    does not establish universal specificity or direct catalytic-residue chemistry.
  target_ids:
  - traitmech:000146
  evidence_ids:
  - source-15
  - source-4
  - source-2
  - source-1
- assessment_id: strain-phenotypes
  area: evidence
  topic: Corrected author attributions and independent API ZYM observations
  outcome: supported
  summary: Jin2014, not An, supports the retained DCY69T example; Lee2024, not Ma,
    reports an NK41 score5 and NK46 score0. Their strain-level assays support the
    phenotype interpretation at edge6 without assigning BglX to those strains. Lee
    provides incubation, inoculum and color-reading conditions; Jin defers to the
    manufacturer. Glyph defects and unavailable supplement figures limit Jin quantitative
    interpretation. Yang1996 is used within its inspected abstract scope.
  target_ids:
  - traitmech:000146
  evidence_ids:
  - source-11
  - source-10
  - source-6
  - source-7
  - source-8
  - source-14
- assessment_id: specificity-and-gaps
  area: completeness
  topic: Substrate and physiological boundaries
  outcome: supported
  summary: All seven represented relationships have bounded support. The primary study
    favors tested galactosides and finds no detectable cellobiose or maltose hydrolysis
    under its assay; lactose hydrolysis is a separate beta-galactosidic mechanism.
    Mutation and model results do not uniquely establish atomic roles. Native physiological
    substrate, complete assay-allele identity and endogenous ecological function remain
    open. Historical discussion rationales are qualified without rewriting the original
    curation events.
  target_ids:
  - traitmech:000146
  evidence_ids:
  - source-1
  - source-2
  - source-9
- assessment_id: provenance
  area: provenance
  topic: Guarded writing and exact-source validation
  outcome: supported
  summary: Seventeen source objects and immutable local library records verify, with
    fifteen case-sensitive evidence occurrences after documented text extraction normalization.
    The native family source improved the initial private label-only draft; a later
    private revision clarified historical discussion scope. The guarded curation event,
    append-only history, maintained regeneration, live protein audit, product verification
    and committed-source QC passed. Library publication is pending and no independent
    sign-off or status promotion is implied.
  target_ids:
  - traitmech:000146
  evidence_ids:
  - source-1
  - source-15
  - source-2
  - source-11
  - source-10
findings: []
actions: []
links:
- research/beta_glucosidase_activity-causal-sources-2026-12-13.json
- research/beta_glucosidase_activity-causal-research-2026-12-13.md
- history/records/beta_glucosidase_activity/2026-12-13T020636Z-codex-04ddd1.yaml
limitations:
- Author self-review; no independent or human scientific sign-off, paid research or
  status promotion.
- The BglX experiment used K-12 genomic DNA from ATCC and recombinant expression in
  BL21(DE3). The exact K-12 substrain/catalog number and complete construct-to-reference
  identity were not independently established. Reviewed P33363 entry 170/sequence
  2 is the K-12 reference, 765 residues, with native protein-existence level 3 (inferred
  from homology). Reviewed status and the separate primary biochemical experiment
  are different evidence types.
- Model-substrate kinetics were measured at room temperature in 50 mM Tris, pH 7.0,
  using 1-2 micromolar protein and a 5 min absorbance assay. Table 2 reports kcat
  in inverse minutes, not inverse seconds. The primary preparation favored galactose-containing
  substrates. Cellobiose and maltose were negative under the separate disaccharide
  assay; this is not a universal absence claim. Inconsistent laminarin/laminaritriose
  naming prevents a broader polymer-specific conclusion.
- The pNPGlc experiment measured nitrophenol chromophore formation. D-glucose and
  water consumption are chemical interpretation of the hydrolysis class, not independently
  measured pNPGlc-product stoichiometry. The glucose-oxidase method was applied to
  disaccharides. Neutral-form formulas balance, but initial glucose anomer and product
  protonation fractions were not measured.
- Inhibition was measured with 125 mM added glucose and 5.0 mM pNPGlc over 10 min
  at pH 7.0. The graph does not assert a Ki, binding pose, competitive mode, or physiological
  feedback. D111N and D287G activity losses, residual galactoside activity and the
  E293Q effects support functional involvement without uniquely proving the modeled
  atomic mechanism.
- The primary paper reports mean and SD from three experiments; independent enzyme-preparation
  replication was not specified. Growth spot dilutions and overexpression biofilm
  measurements do not establish an endogenous K-12 ecological role. Native physiological
  substrate and full assay-allele identity remain open.
- NCBIfam NF011678/PRK15098 is a source-backed family identity and is linked from
  P33363. The CDD header and model statistics were inspected; no independent family
  alignment/HMM analysis or universal substrate-specificity validation was performed.
  The separately preserved PGAP landing HTML lacked loaded family data.
- Jin et al. 2014 and Lee et al. 2024 support API ZYM phenotypes of particular strains,
  not identified enzymes. Jin PDF extraction and rendering had missing font mappings,
  affecting some signs and ranges; only legible positive beta-glucosidase wording
  is adopted. Supplemental figure pixels were not acquired. The Lee enzyme panel is
  semiquantitative, with categorical scores but no dispersion in Table 3; unrelated
  safety and health claims were not assessed.
- The Singh source is a review. Its generalized catalytic-residue description is not
  transferred to BglX. Its native XML was acquired on a preserved retry after a timeout.
  Yang1996 full HTML returned403; the retained citation was assessed through its native
  abstract, not uninspected methods. The native 2023 PDF includes the main paper and
  supplement, with text inspected throughout and rendered pages 1-9 and 12-13 inspected
  visually.
- Seventeen selected source objects and immutable library records verify, with fifteen
  exact evidence occurrences. Source excerpts were checked case-sensitively after
  documented whitespace, XML inline-tag and PDF line-wrap handling. Library publication
  remains pending; failed gets and empty catalog lists do not establish remote absence.
  The reused water source retains an unknown original provider retrieval time. Previously
  recorded CBORG budget failures and Elsevier rate limits remain respected.
tags:
- microbiology
- beta-glucosidase
- bglx
- substrate-specificity
- assay-scope
```
