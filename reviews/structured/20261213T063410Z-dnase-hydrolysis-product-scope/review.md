# DNase: microbial DNA hydrolysis and product scope

- Review: 20261213T063410Z-dnase-hydrolysis-product-scope
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T05:32:30Z
- Finished UTC: 2026-12-13T06:34:10Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess a representative Serratia DNase mechanism with DNA and inferred water inputs, oligonucleotide products, magnesium modulation and a separate microbial phenotype. Preserve source representation, tentative catalytic roles, historical sequence limits and the distinct Bacillus example.

## Scope And Provenance

Complete record, all seven nodes and six edges, definition, source evidence, current protein reference, canonical example, discussions, history and affected products.

Selection: One microbial enzyme-activity record; no whole-family or corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7f488c84185aac88b30b687eb5a22ab120d0783f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000138 | data/traits/physiology/dnase_activity.yaml | maintained | DNase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000138 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000138 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000138 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000138 | Rendered scientific fields agree; unchanged definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000138 | Nineteen source objects, including one derived text extraction, and twelve exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000138 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000138 | Current P13717 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular enzyme-production phenotype and molecular function

identity: supported. Targets: traitmech:000138.

Native microbial screens support the retained cellular enzyme-production definition. GO:0004536 denotes DNA nuclease molecular function and is confined to its function node, rather than an equivalent organism-level xref. Identifier, definition and source, parent, related synonym and PROPOSED disposition remain unchanged.

### Representative nuclease and catalytic perturbation

graph: supported. Targets: traitmech:000138.

Edge 0 links the non-specific endonuclease family to DNA-cleaving function using the primary mutational abstract. Selected substitutions greatly reduce activity without proving absolute inactivity. Arg57, Arg87, His89, Asn119 and Glu127 roles remain tentative. Mature His89 corresponds to precursor His110 for the Sm2 start, without equating every historical preparation to the current reference.

### DNA substrate and inferred hydrolytic water

graph: supported. Targets: traitmech:000138.

Edges 1–2 distinguish assayed native/denatured DNA from chemically inferred water consumption. Selected primary-paper text supports DNA degradation; neither isotope tracing nor measured water consumption was acquired. CHEBI:16991 supplies the DNA class and CHEBI:15377 water. No exact DNA sequence, whole-reaction coefficients or microscopic water-activation pathway is asserted.

### Oligonucleotide products and additional enzyme treatment

graph: supported. Targets: traitmech:000138.

Edge 3 uses selected primary text describing di-, tri- and tetranucleotides with 5-prime phosphate ends. The small mononucleotide fraction is expressed as A260, not a verified molar ratio. Additional venom phosphodiesterase converts fragments to mononucleotides; this combined treatment is distinguished from nuclease alone. CHEBI:7754 is explicitly broader than those deoxy products and their end chemistry; CHEBI:18241 is a separate comparison. Original PDF bytes and chromatogram pixels were not inspected.

### Activity enhancement with residual metal-free activity

graph: supported. Targets: traitmech:000138.

Edge 4 uses the primary Sm1/Sm2 abstract to represent magnesium support for optimal activity. Low residual activity in its absence precludes absolute-essentiality language. DNA/RNA substrate inhibition is a separate observation and does not establish a magnesium concentration-response curve. CHEBI:18420 represents Mg2+ as an activity modifier, not a consumed substrate; exact coordination and proton transfer are not asserted.

### Whole family and versioned bacterial protein example

grounding: supported. Targets: traitmech:000138.

Native IPR040255 is a whole non-specific endonuclease family, including proteins with residual nuclease activity, so membership alone does not establish a strong DNase phenotype. Current reviewed P13717 entry 144/sequence 2 is a 266-residue Serratia reference at taxon 615. Its W225 sequence citation, B10M1 isoform citation, alternative mature starts and sequence correction do not authenticate all historical preparations. DB11 STRING/PaxDB links are not experimental-strain proof and no proteome is supplied. Ball supports cloned nuclease secretion under tested expression conditions.

### Independent Bacillus phenotype and marine evidence boundaries

evidence: supported. Targets: traitmech:000138.

Edge 5 uses native Bacillus-group screening evidence without assigning the Serratia enzyme or its product profile to those isolates. Crude preparations and partial 16S identification do not establish a purified protein identity. The separate 2021 genome announcement supports DNase-producing Bacillus pacificus KVCMST-8A-12, and native taxonomy confirms active species 2026187. Conflicting Asha Methods/Results and salinity summaries are retained. Marine culture activity is distinct from homolog predictions; inconsistent culture/genome counts are not transferred or reconciled into prevalence claims.

### Source representation and guarded curation

provenance: supported. Targets: traitmech:000138.

Nineteen source objects comprise eighteen native originals and one explicitly derived partial web extraction. Two Nestle metadata objects supply bibliographic identity only. Twelve exact evidence occurrences verify locally. The reused water object was not reimported; failed original access and maintained institutional attempts are preserved. Guarded writer/history, products, focused live protein audit and exact source-commit full QC passed. Library publication remains pending. No paid calls, new CBORG availability claim, independent sign-off or status promotion is made.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | pmid:7804150; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7804150+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native PMID-selected citation metadata, abstract, authors, affiliation, journal/pages, indexing, grants and access flags read. PMID7804150, Biochem Mol Biol Int33(6):1229–1236(1994). No DOI or PMC identifier is supplied by this response; original Methods and figures have not been acquired. |
| source-2 | source:uniprot:P13717-json; https://rest.uniprot.org/uniprotkb/P13717.json | context_only | Native identity, versions, complete sequence, organism, genes, all comments and eleven citations, complete cross-reference list and all non-secondary-structure features read. Not every secondary-structure feature was independently assessed. |
| source-3 | source:ols:GO0004536-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0004536 | context_only | Complete native OLS response, definition, aliases, alternative GO identifier, molecular-function namespace, Reactome cross-references and navigation links read. The library request.parameters.query descriptor preserves the original public HTTP query string verbatim; it is not a claim that the remote endpoint used a parameter named query. |
| source-4 | source:interpro:IPR040255-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR040255/ | context_only | Complete native InterPro family metadata, both descriptions, member database, hierarchy, cited publications, cross-references, overlap, counters and representative structure read. |
| source-5 | doi:10.1016/0378-1119(87)90121-1; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3319779+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native citation metadata, abstract, authors, affiliations, indexing, journal/pages, identifiers and access links read. Original full text and underlying experimental data were not inspected. |
| source-6 | doi:10.1093/nar/24.14.2632; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8758988+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native citation metadata, abstract, authors, affiliations, indexing, journal/pages, identifiers and access links read. Original full text and underlying experimental data were not inspected. |
| source-7 | source:ols:CHEBI16991-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_16991 | context_only | Complete selected native OLS term identity, label, definition, synonyms, obsolescence, annotations, formulas/charges when supplied, cross-references and response cardinality read. Request descriptor stores the exact literal HTTP query string under the allowed query field; it does not claim the remote endpoint parameter was named query. |
| source-8 | source:ols:CHEBI7754-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_7754 | context_only | Complete selected native OLS term identity, label, definition, synonyms, obsolescence, annotations, formulas/charges when supplied, cross-references and response cardinality read. Request descriptor stores the exact literal HTTP query string under the allowed query field; it does not claim the remote endpoint parameter was named query. |
| source-9 | source:ols:CHEBI18241-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_18241 | context_only | Complete selected native OLS term identity, label, definition, synonyms, obsolescence, annotations, formulas/charges when supplied, cross-references and response cardinality read. Request descriptor stores the exact literal HTTP query string under the allowed query field; it does not claim the remote endpoint parameter was named query. |
| source-10 | source:ols:CHEBI18420-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_18420 | context_only | Complete selected native OLS term identity, label, definition, synonyms, obsolescence, annotations, formulas/charges when supplied, cross-references and response cardinality read. Request descriptor stores the exact literal HTTP query string under the allowed query field; it does not claim the remote endpoint parameter was named query. |
| source-11 | pmid:4310088; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A4310088+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | context_only | Complete native citation metadata, title, authors, journal/pages, DOI/PMID, indexing, chemical list and full-text/access/license flags read. This response contains no abstract or article full text. |
| source-12 | doi:10.1016/s0021-9258(18)63649-x; https://api.crossref.org/works/10.1016%2Fs0021-9258%2818%2963649-x | context_only | Complete native Crossref work metadata, title/authors, journal/pages/date, publisher, DOI, references, license assertions, TDM links and resource URL read. The response has no abstract or experimental full text. |
| source-13 | doi:10.3389/fmicb.2019.00969; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A31134017+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native citation metadata, abstract, authors, affiliations, journal/pages, DOI/PMID/PMCID, indexing and full-text/access/license fields read; original full text assessed only when separately stated. |
| source-14 | doi:10.3389/fmicb.2019.00969; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6514286/fullTextXML | supports | Native full-text XML front matter, abstract, Introduction, complete Methods, Results, both tables, all four main figure captions, Discussion, declarations and supplementary descriptions read. Bibliography read as context. Original figure pixels, supplementary data files, raw sequences and independent cited experiments were not assessed. |
| source-15 | doi:10.1128/mra.01011-21; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1128%2FMRA.01011-21%22&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native citation metadata, abstract, authors, affiliations, journal/pages, DOI/PMID/PMCID, indexing and full-text/access/license fields read; original full text assessed only when separately stated. |
| source-16 | doi:10.22207/jpam.14.1.44; https://doi.org/10.22207/JPAM.14.1.44 | supports | Complete native publisher HTML article text, abstract, Methods, Results/Discussion, twelve tables, twelve figure captions, declarations, bibliography and explicit CC BY4.0 notice read. Original figure pixels, underlying sequences and raw data were not assessed. |
| source-17 | source:web:nestle1969-pdf-text-extract; https://www.foodpolitics.com/wp-content/uploads/J.-Biol.-Chem.-1969-Nestle-5219-25.pdf | supports | Selected web-extracted primary-PDF text windows containing title/authors/journal/pages, summary, RNA end-analysis discussion, DNA activity and product-size results, terminal-phosphate analysis, and figure6/7 captions were read. The source is a captured text extraction with OCR errors and interrupted column order. Original PDF bytes, page images, complete Methods, complete paper and underlying chromatograms were not inspected. Line markers and whitespace are removed only for quote matching; words and punctuation are not corrected. Web tool open text extraction, requested source line positions 0,1250,2600,2215; selected returned windows retained verbatim. |
| source-18 | source:uniprot-taxonomy:2026187-json; https://rest.uniprot.org/taxonomy/2026187.json | context_only | Complete native taxonomy identity, active/hidden flags, species rank, parent, other names, lineage and aggregate statistics read. The hidden display flag is distinct from obsolescence; this is an active species in the Bacillus cereus group. |
| source-19 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water identity, label, definition, formula, charge and standard InChI read. Original acquisition timestamp and catalog provenance retained. |

## Limits And Additional Notes

- Author self-review without independent or human scientific sign-off; no paid research or mapping-status promotion.
- Nestle1969 evidence is a captured partial web text extraction from the author-hosted primary-paper URL. Selected summary, DNA results, terminal-phosphate discussion and captions were read; original PDF bytes, page images, complete Methods, full paper and underlying chromatograms were not inspected. OCR spelling and interrupted column order remain visible in private source bytes. Exact quotes only remove line markers and normalize whitespace.
- The primary product text distinguishes nuclease oligonucleotides from mononucleotides after an additional venom-phosphodiesterase treatment. Its small mononucleotide fraction is reported as A260, not a verified molar fraction. No fixed product ratio or general fragment-length distribution is asserted.
- Friedhoff1996 and Filimonova1994 were assessed through native primary abstracts. Mutants retain low activity; inferred residue roles remain tentative. Magnesium supports optimal Sm1/Sm2 activity, with low residual activity in its absence. Detailed proton transfer, exact metal coordination and universal concentration dependence are not established by these abstracts.
- Reviewed P13717 entry144/sequence2 is a266-residue Serratia reference with signal1–21 and alternative mature-chain starts. Mature His89 corresponds to precursor His110 for the Sm2 numbering. The UniProt citations name W225 for the1987 sequence and B10M1 for a separate isoform study; a current full sequence cannot authenticate every historical preparation. No proteome is supplied, and DB11 STRING/PaxDB links are not experimental strain evidence.
- Ball1987 supports cloned Serratia nuclease and extracellular secretion after expression in Serratia and E.coli under its tested conditions. Original full sequence, correction history and all native localizations were not independently reconstructed. No P13717 identity is assigned to the Bacillus phenotype example.
- The marine paper was read as native full-text XML, without original figure pixels or supplements. Abstract/body culture and genome/metagenome counts differ, and some taxonomic summaries conflict. Culture activity is distinct from homolog predictions. No reconciled prevalence or direct marine carbon-cycle effect is encoded.
- Asha2020 was read as native publisher HTML, without figure pixels or underlying sequences. Crude preparations and partial16S identification support selected isolate phenotypes; differing DNA substrates, gel percentages, timing and salinity summaries are not silently reconciled. The separate2021 genome announcement identifies B.pacificus KVCMST-8A-12 but does not identify its nuclease allele. Native taxonomy confirms active species2026187 in the B.cereus group.
- InterPro IPR040255 is a whole non-specific endonuclease family, including proteins with residual activity. GO:0004536 is the DNA nuclease molecular function, not an equivalent organism-level xref. CHEBI:7754 is a broad oligonucleotide class, not an exact5-prime-phosphorylated DNA product class; CHEBI:18241 is a mononucleotide comparison. Net water is chemical interpretation, and magnesium is an activity modifier rather than a consumed substrate.
- Nineteen selected objects comprise eighteen native originals and one derived web extraction. Two native Nestle metadata objects contain no abstract and supply bibliographic context only. Twelve exact evidence occurrences verify locally. Library publication receipts remain pending, not shared. Empty catalog results and failed gets do not establish remote absence. Original water retrieval time remains unknown.
- Failed native downloads, two maintained institutional access attempts and the successful marine XML retry are preserved. Invalid artifact kinds, public-query descriptors, DOI case and LOCAL-provenance parameters were corrected before successful registration while retaining earlier descriptors or failures. No configured pins, limits or allowlists were changed.
- Saved CBORG tavily, valency and context7 budget failures were reread without new calls or a current availability claim. Web discovery, native public sources and the maintained LBNL access ladder supplied the bounded source checks.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T063410Z-dnase-hydrolysis-product-scope
kind: record
repository: culturebotai/TraitMech
title: 'DNase: microbial DNA hydrolysis and product scope'
started_at: '2026-12-13T05:32:30Z'
finished_at: '2026-12-13T06:34:10Z'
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
summary: Assess a representative Serratia DNase mechanism with DNA and inferred water
  inputs, oligonucleotide products, magnesium modulation and a separate microbial
  phenotype. Preserve source representation, tentative catalytic roles, historical
  sequence limits and the distinct Bacillus example.
source:
  git_revision: 7f488c84185aac88b30b687eb5a22ab120d0783f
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
    sha256: 6d26ac9bbccc7867782d33526f2d5dfb0dae9c3f289c410da8cf51b865f91bad
    role: context
  - path: app/dashboard/priority.json
    sha256: 429b7d7c4d4c837572035b8c2c7ad889f89de705b37ffa73d78c8caaa7ac4f71
    role: context
  - path: app/discussions/data.js
    sha256: a6e69777594fd80e636ee45023d9f2f82f79b9220ee150ae8770bbbefbf58e0b
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/dnase_activity.yaml
    sha256: 5cc623171dc230c86594b4f661ff369e4ebea31efb89cdc5370ac3cf61dd8a8c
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
  - path: history/records/dnase_activity/2026-12-13T061323Z-codex-6be7e1.yaml
    sha256: 0d96e7f658ab4a7c43bb356cd8560fc7dc06525277cb15df1936f8e75e273723
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: f1ad10ffe0c4ded4cf88783c6bfea919e1ffe30cbad6b303a61a4d706d10c421
    role: context
  - path: pages/category/physiology.html
    sha256: c829c539e3ccb1ebec1d8127574760fa0a905c2e40dfb62a9635d4ae94ddf570
    role: context
  - path: pages/data/traits.json
    sha256: 8cf68f548f7f19da32505eaef42997bb365aafba68afa77a91246f764a2dd3e6
    role: context
  - path: pages/traits/physiology/dnase_activity.html
    sha256: 16cc2d63ecb785108eff444ae5421e0010b54e7f38d3fd558ff1e54ffbf53506
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 433d88ce02ed659f96400087aa2a0a7e25c5be29b959109b294f244d684addfb
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 2d448053bda3bb9a50de07df6bc9954a307d7f25354cd932cb9490f9e59aaffe
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 2d443bbd3d555c4ab40f3315838742f44e5d0fb586eef9ec1f33e6e408077aab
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
    sha256: b11c3b36987f4312c9e07ff96edcf5111b1e176924f9453e98e1b3f13a4cb957
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 6d45b0d779826a26e2d3c6aae5d92841bbce588436407acf21a01df72820a49d
    role: context
  - path: research/dnase_activity-causal-research-2026-12-13.md
    sha256: 505533487fc84b42e2498bdd97c992f53a5e2cf273ef25c19c313e22e33b4060
    role: context
  - path: research/dnase_activity-causal-sources-2026-12-13.json
    sha256: 584dde27a6f5b22993976fff59fe3ccdcfff94cfb5eb2e1916f941c04b73fe84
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
- target_id: traitmech:000138
  path: data/traits/physiology/dnase_activity.yaml
  label: DNase activity
  kind: maintained
  ownership_note: Guarded curation of the physiology record, append-only history and
    maintained derived products. Definition, identifier, parent, related synonym and
    PROPOSED disposition retained.
scope:
  description: Complete record, all seven nodes and six edges, definition, source
    evidence, current protein reference, canonical example, discussions, history and
    affected products.
  selection: One microbial enzyme-activity record; no whole-family or corpus completion
    claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000138
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Original Nestle and Friedhoff PDF bytes, complete Nestle Methods, historical
      chromatogram pixels, Asha and marine figure pixels, supplements and underlying
      sequences.
  - target: Unauthenticated identity and physiology
    reason: Exact historical full alleles, Bacillus nuclease identity, universal DNase
      specificity, native DNA-supported growth and marine carbon-cycle effects.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000138
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000138
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000138
  command: uv run --offline python .temp/causal-20261210/inspect_dnase_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; unchanged definition indexes, unrelated
    protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - traitmech:000138
  command: uv run --offline python .temp/causal-20261210/verify_dnase_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Nineteen source objects, including one derived text extraction, and twelve
    exact evidence occurrences verify locally; publication remains pending.
  target_ids:
  - traitmech:000138
  command: uv run --offline python .temp/causal-20261210/verify_dnase_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000138
  command: uv run --offline python .temp/causal-20261210/check_dnase_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current P13717 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000138
  command: uv run --offline python .temp/causal-20261210/run_dnase_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: pmid:7804150
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7804150+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T05:35:04.177691Z'
  support: supports
  summary: Complete native PMID-selected citation metadata, abstract, authors, affiliation,
    journal/pages, indexing, grants and access flags read. PMID7804150, Biochem Mol
    Biol Int33(6):1229–1236(1994). No DOI or PMC identifier is supplied by this response;
    original Methods and figures have not been acquired.
  snapshot_sha256: ac976a53c55ba85045c928249b3322f4ff9df38f09b9701edcb55b2d7745ce5a
- evidence_id: source-2
  kind: database
  reference: source:uniprot:P13717-json
  locator: https://rest.uniprot.org/uniprotkb/P13717.json
  accessed_at: '2026-12-13T05:40:18.793596Z'
  support: context_only
  summary: Native identity, versions, complete sequence, organism, genes, all comments
    and eleven citations, complete cross-reference list and all non-secondary-structure
    features read. Not every secondary-structure feature was independently assessed.
  snapshot_sha256: 62e34a908bf943b33a24a4604c13aa3538dc54a76fc8425b37352e9353e0de8b
- evidence_id: source-3
  kind: database
  reference: source:ols:GO0004536-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0004536
  accessed_at: '2026-12-13T05:40:19.397828Z'
  support: context_only
  summary: Complete native OLS response, definition, aliases, alternative GO identifier,
    molecular-function namespace, Reactome cross-references and navigation links read.
    The library request.parameters.query descriptor preserves the original public
    HTTP query string verbatim; it is not a claim that the remote endpoint used a
    parameter named query.
  snapshot_sha256: 9d215b7d0b027dfd41efbbba2e6a31b8ca1de69f109e3c1e9c4257e79220e3a1
- evidence_id: source-4
  kind: database
  reference: source:interpro:IPR040255-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR040255/
  accessed_at: '2026-12-13T05:51:58.926528Z'
  support: context_only
  summary: Complete native InterPro family metadata, both descriptions, member database,
    hierarchy, cited publications, cross-references, overlap, counters and representative
    structure read.
  snapshot_sha256: 606712f4fa5807d88ca9ca000e26b16838df0dfb4a4b4abcfad73a82eab71c15
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1016/0378-1119(87)90121-1
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3319779+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T05:51:59.182325Z'
  support: supports
  summary: Complete native citation metadata, abstract, authors, affiliations, indexing,
    journal/pages, identifiers and access links read. Original full text and underlying
    experimental data were not inspected.
  snapshot_sha256: 8d2e4cd58356542d6477e42a6d65862cafc6973d7392f44d94a942ddee6b32fe
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1093/nar/24.14.2632
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8758988+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T05:51:59.460281Z'
  support: supports
  summary: Complete native citation metadata, abstract, authors, affiliations, indexing,
    journal/pages, identifiers and access links read. Original full text and underlying
    experimental data were not inspected.
  snapshot_sha256: 16889e20f074904b64bbc40e102c1b3a41debf3dd7efb6d36c9161fc06169c44
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI16991-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_16991
  accessed_at: '2026-12-13T05:51:59.791181Z'
  support: context_only
  summary: Complete selected native OLS term identity, label, definition, synonyms,
    obsolescence, annotations, formulas/charges when supplied, cross-references and
    response cardinality read. Request descriptor stores the exact literal HTTP query
    string under the allowed query field; it does not claim the remote endpoint parameter
    was named query.
  snapshot_sha256: f6c9cb13ae152ed197e62ffc7636970a0619e657da3fcef55c80ccc5dbf4193d
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI7754-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_7754
  accessed_at: '2026-12-13T05:52:00.203356Z'
  support: context_only
  summary: Complete selected native OLS term identity, label, definition, synonyms,
    obsolescence, annotations, formulas/charges when supplied, cross-references and
    response cardinality read. Request descriptor stores the exact literal HTTP query
    string under the allowed query field; it does not claim the remote endpoint parameter
    was named query.
  snapshot_sha256: a2887d1bfa68907dab5608c896dbd22c4ec6fac1ddc0977906983ef4f4e945b3
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI18241-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_18241
  accessed_at: '2026-12-13T05:52:00.461442Z'
  support: context_only
  summary: Complete selected native OLS term identity, label, definition, synonyms,
    obsolescence, annotations, formulas/charges when supplied, cross-references and
    response cardinality read. Request descriptor stores the exact literal HTTP query
    string under the allowed query field; it does not claim the remote endpoint parameter
    was named query.
  snapshot_sha256: bd851a2e36448df5917b73a536d6ac16541367a7a33a5282debefaaafc225ec1
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI18420-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_18420
  accessed_at: '2026-12-13T05:52:00.701433Z'
  support: context_only
  summary: Complete selected native OLS term identity, label, definition, synonyms,
    obsolescence, annotations, formulas/charges when supplied, cross-references and
    response cardinality read. Request descriptor stores the exact literal HTTP query
    string under the allowed query field; it does not claim the remote endpoint parameter
    was named query.
  snapshot_sha256: 48f9e81ca8af861208daf10dc43c7a15d477553a648d0c84dd34e5a0b58d0221
- evidence_id: source-11
  kind: database
  reference: pmid:4310088
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A4310088+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T05:40:20.022416Z'
  support: context_only
  summary: Complete native citation metadata, title, authors, journal/pages, DOI/PMID,
    indexing, chemical list and full-text/access/license flags read. This response
    contains no abstract or article full text.
  snapshot_sha256: cda57265bcdaad9148258e7bf9b50130b8b20568ddb5e07a8bc1acd42fe57db3
- evidence_id: source-12
  kind: database
  reference: doi:10.1016/s0021-9258(18)63649-x
  locator: https://api.crossref.org/works/10.1016%2Fs0021-9258%2818%2963649-x
  accessed_at: '2026-12-13T05:52:00.982888Z'
  support: context_only
  summary: Complete native Crossref work metadata, title/authors, journal/pages/date,
    publisher, DOI, references, license assertions, TDM links and resource URL read.
    The response has no abstract or experimental full text.
  snapshot_sha256: 3cc9c0ad0cb884d27607738c325d4a702570a9b74f08f368ffc25f2c6eba6e92
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.3389/fmicb.2019.00969
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A31134017+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T05:50:36.616493Z'
  support: supports
  summary: Complete native citation metadata, abstract, authors, affiliations, journal/pages,
    DOI/PMID/PMCID, indexing and full-text/access/license fields read; original full
    text assessed only when separately stated.
  snapshot_sha256: bfc1486cde3ba6f4640a86d7647cf98b335c260efb46c1a87408e7a8a6d64eff
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.3389/fmicb.2019.00969
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6514286/fullTextXML
  accessed_at: '2026-12-13T05:50:36.878206Z'
  support: supports
  summary: Native full-text XML front matter, abstract, Introduction, complete Methods,
    Results, both tables, all four main figure captions, Discussion, declarations
    and supplementary descriptions read. Bibliography read as context. Original figure
    pixels, supplementary data files, raw sequences and independent cited experiments
    were not assessed.
  snapshot_sha256: 14f067266dc4e1b0bdc2a3c1fb0d23656f70068d4211cd855fd3ad5b0d35cbad
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1128/mra.01011-21
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1128%2FMRA.01011-21%22&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T05:50:37.199350Z'
  support: supports
  summary: Complete native citation metadata, abstract, authors, affiliations, journal/pages,
    DOI/PMID/PMCID, indexing and full-text/access/license fields read; original full
    text assessed only when separately stated.
  snapshot_sha256: 27e7206fc5e86ab04b80543c41714d2cb0ccbc9d1e9095970c0ebec1305b18c6
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.22207/jpam.14.1.44
  locator: https://doi.org/10.22207/JPAM.14.1.44
  accessed_at: '2026-12-13T05:50:37.510189Z'
  support: supports
  summary: Complete native publisher HTML article text, abstract, Methods, Results/Discussion,
    twelve tables, twelve figure captions, declarations, bibliography and explicit
    CC BY4.0 notice read. Original figure pixels, underlying sequences and raw data
    were not assessed.
  snapshot_sha256: a5ae8c36d5b55abd7ed8e8eb8af7751931d4b222bcba939df917bddc6ab6c216
- evidence_id: source-17
  kind: primary_source
  reference: source:web:nestle1969-pdf-text-extract
  locator: https://www.foodpolitics.com/wp-content/uploads/J.-Biol.-Chem.-1969-Nestle-5219-25.pdf
  accessed_at: '2026-12-13T05:59:16.675147Z'
  support: supports
  summary: Selected web-extracted primary-PDF text windows containing title/authors/journal/pages,
    summary, RNA end-analysis discussion, DNA activity and product-size results, terminal-phosphate
    analysis, and figure6/7 captions were read. The source is a captured text extraction
    with OCR errors and interrupted column order. Original PDF bytes, page images,
    complete Methods, complete paper and underlying chromatograms were not inspected.
    Line markers and whitespace are removed only for quote matching; words and punctuation
    are not corrected. Web tool open text extraction, requested source line positions
    0,1250,2600,2215; selected returned windows retained verbatim.
  snapshot_sha256: 5f85de0c47aba3dd8a51c544f5cc86e9f06e3815dd33a0da5d066bdff3ee71fc
- evidence_id: source-18
  kind: database
  reference: source:uniprot-taxonomy:2026187-json
  locator: https://rest.uniprot.org/taxonomy/2026187.json
  accessed_at: '2026-12-13T06:02:54.373573Z'
  support: context_only
  summary: Complete native taxonomy identity, active/hidden flags, species rank, parent,
    other names, lineage and aggregate statistics read. The hidden display flag is
    distinct from obsolescence; this is an active species in the Bacillus cereus group.
  snapshot_sha256: 9e8ac3161ffd54aeaf5be15c511e6a6125e201c80a56d5328cb5c8b5122d16ce
- evidence_id: source-19
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T06:02:42.085368Z'
  support: context_only
  summary: Native water identity, label, definition, formula, charge and standard
    InChI read. Original acquisition timestamp and catalog provenance retained.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular enzyme-production phenotype and molecular function
  outcome: supported
  summary: Native microbial screens support the retained cellular enzyme-production
    definition. GO:0004536 denotes DNA nuclease molecular function and is confined
    to its function node, rather than an equivalent organism-level xref. Identifier,
    definition and source, parent, related synonym and PROPOSED disposition remain
    unchanged.
  target_ids:
  - traitmech:000138
  evidence_ids:
  - source-14
  - source-16
  - source-3
- assessment_id: protein-function
  area: graph
  topic: Representative nuclease and catalytic perturbation
  outcome: supported
  summary: Edge 0 links the non-specific endonuclease family to DNA-cleaving function
    using the primary mutational abstract. Selected substitutions greatly reduce activity
    without proving absolute inactivity. Arg57, Arg87, His89, Asn119 and Glu127 roles
    remain tentative. Mature His89 corresponds to precursor His110 for the Sm2 start,
    without equating every historical preparation to the current reference.
  target_ids:
  - traitmech:000138
  evidence_ids:
  - source-6
  - source-2
  - source-4
- assessment_id: inputs
  area: graph
  topic: DNA substrate and inferred hydrolytic water
  outcome: supported
  summary: Edges 1–2 distinguish assayed native/denatured DNA from chemically inferred
    water consumption. Selected primary-paper text supports DNA degradation; neither
    isotope tracing nor measured water consumption was acquired. CHEBI:16991 supplies
    the DNA class and CHEBI:15377 water. No exact DNA sequence, whole-reaction coefficients
    or microscopic water-activation pathway is asserted.
  target_ids:
  - traitmech:000138
  evidence_ids:
  - source-17
  - source-7
  - source-19
- assessment_id: products
  area: graph
  topic: Oligonucleotide products and additional enzyme treatment
  outcome: supported
  summary: Edge 3 uses selected primary text describing di-, tri- and tetranucleotides
    with 5-prime phosphate ends. The small mononucleotide fraction is expressed as
    A260, not a verified molar ratio. Additional venom phosphodiesterase converts
    fragments to mononucleotides; this combined treatment is distinguished from nuclease
    alone. CHEBI:7754 is explicitly broader than those deoxy products and their end
    chemistry; CHEBI:18241 is a separate comparison. Original PDF bytes and chromatogram
    pixels were not inspected.
  target_ids:
  - traitmech:000138
  evidence_ids:
  - source-17
  - source-11
  - source-12
  - source-8
  - source-9
- assessment_id: magnesium
  area: graph
  topic: Activity enhancement with residual metal-free activity
  outcome: supported
  summary: Edge 4 uses the primary Sm1/Sm2 abstract to represent magnesium support
    for optimal activity. Low residual activity in its absence precludes absolute-essentiality
    language. DNA/RNA substrate inhibition is a separate observation and does not
    establish a magnesium concentration-response curve. CHEBI:18420 represents Mg2+
    as an activity modifier, not a consumed substrate; exact coordination and proton
    transfer are not asserted.
  target_ids:
  - traitmech:000138
  evidence_ids:
  - source-1
  - source-10
- assessment_id: family-reference
  area: grounding
  topic: Whole family and versioned bacterial protein example
  outcome: supported
  summary: Native IPR040255 is a whole non-specific endonuclease family, including
    proteins with residual nuclease activity, so membership alone does not establish
    a strong DNase phenotype. Current reviewed P13717 entry 144/sequence 2 is a 266-residue
    Serratia reference at taxon 615. Its W225 sequence citation, B10M1 isoform citation,
    alternative mature starts and sequence correction do not authenticate all historical
    preparations. DB11 STRING/PaxDB links are not experimental-strain proof and no
    proteome is supplied. Ball supports cloned nuclease secretion under tested expression
    conditions.
  target_ids:
  - traitmech:000138
  evidence_ids:
  - source-4
  - source-2
  - source-5
  - source-6
- assessment_id: phenotype
  area: evidence
  topic: Independent Bacillus phenotype and marine evidence boundaries
  outcome: supported
  summary: Edge 5 uses native Bacillus-group screening evidence without assigning
    the Serratia enzyme or its product profile to those isolates. Crude preparations
    and partial 16S identification do not establish a purified protein identity. The
    separate 2021 genome announcement supports DNase-producing Bacillus pacificus
    KVCMST-8A-12, and native taxonomy confirms active species 2026187. Conflicting
    Asha Methods/Results and salinity summaries are retained. Marine culture activity
    is distinct from homolog predictions; inconsistent culture/genome counts are not
    transferred or reconciled into prevalence claims.
  target_ids:
  - traitmech:000138
  evidence_ids:
  - source-16
  - source-15
  - source-18
  - source-14
  - source-13
- assessment_id: provenance
  area: provenance
  topic: Source representation and guarded curation
  outcome: supported
  summary: Nineteen source objects comprise eighteen native originals and one explicitly
    derived partial web extraction. Two Nestle metadata objects supply bibliographic
    identity only. Twelve exact evidence occurrences verify locally. The reused water
    object was not reimported; failed original access and maintained institutional
    attempts are preserved. Guarded writer/history, products, focused live protein
    audit and exact source-commit full QC passed. Library publication remains pending.
    No paid calls, new CBORG availability claim, independent sign-off or status promotion
    is made.
  target_ids:
  - traitmech:000138
  evidence_ids:
  - source-17
  - source-11
  - source-12
  - source-6
  - source-2
  - source-19
findings: []
actions: []
links:
- research/dnase_activity-causal-sources-2026-12-13.json
- research/dnase_activity-causal-research-2026-12-13.md
- history/records/dnase_activity/2026-12-13T061323Z-codex-6be7e1.yaml
limitations:
- Author self-review without independent or human scientific sign-off; no paid research
  or mapping-status promotion.
- Nestle1969 evidence is a captured partial web text extraction from the author-hosted
  primary-paper URL. Selected summary, DNA results, terminal-phosphate discussion
  and captions were read; original PDF bytes, page images, complete Methods, full
  paper and underlying chromatograms were not inspected. OCR spelling and interrupted
  column order remain visible in private source bytes. Exact quotes only remove line
  markers and normalize whitespace.
- The primary product text distinguishes nuclease oligonucleotides from mononucleotides
  after an additional venom-phosphodiesterase treatment. Its small mononucleotide
  fraction is reported as A260, not a verified molar fraction. No fixed product ratio
  or general fragment-length distribution is asserted.
- Friedhoff1996 and Filimonova1994 were assessed through native primary abstracts.
  Mutants retain low activity; inferred residue roles remain tentative. Magnesium
  supports optimal Sm1/Sm2 activity, with low residual activity in its absence. Detailed
  proton transfer, exact metal coordination and universal concentration dependence
  are not established by these abstracts.
- Reviewed P13717 entry144/sequence2 is a266-residue Serratia reference with signal1–21
  and alternative mature-chain starts. Mature His89 corresponds to precursor His110
  for the Sm2 numbering. The UniProt citations name W225 for the1987 sequence and
  B10M1 for a separate isoform study; a current full sequence cannot authenticate
  every historical preparation. No proteome is supplied, and DB11 STRING/PaxDB links
  are not experimental strain evidence.
- Ball1987 supports cloned Serratia nuclease and extracellular secretion after expression
  in Serratia and E.coli under its tested conditions. Original full sequence, correction
  history and all native localizations were not independently reconstructed. No P13717
  identity is assigned to the Bacillus phenotype example.
- The marine paper was read as native full-text XML, without original figure pixels
  or supplements. Abstract/body culture and genome/metagenome counts differ, and some
  taxonomic summaries conflict. Culture activity is distinct from homolog predictions.
  No reconciled prevalence or direct marine carbon-cycle effect is encoded.
- Asha2020 was read as native publisher HTML, without figure pixels or underlying
  sequences. Crude preparations and partial16S identification support selected isolate
  phenotypes; differing DNA substrates, gel percentages, timing and salinity summaries
  are not silently reconciled. The separate2021 genome announcement identifies B.pacificus
  KVCMST-8A-12 but does not identify its nuclease allele. Native taxonomy confirms
  active species2026187 in the B.cereus group.
- InterPro IPR040255 is a whole non-specific endonuclease family, including proteins
  with residual activity. GO:0004536 is the DNA nuclease molecular function, not an
  equivalent organism-level xref. CHEBI:7754 is a broad oligonucleotide class, not
  an exact5-prime-phosphorylated DNA product class; CHEBI:18241 is a mononucleotide
  comparison. Net water is chemical interpretation, and magnesium is an activity modifier
  rather than a consumed substrate.
- Nineteen selected objects comprise eighteen native originals and one derived web
  extraction. Two native Nestle metadata objects contain no abstract and supply bibliographic
  context only. Twelve exact evidence occurrences verify locally. Library publication
  receipts remain pending, not shared. Empty catalog results and failed gets do not
  establish remote absence. Original water retrieval time remains unknown.
- Failed native downloads, two maintained institutional access attempts and the successful
  marine XML retry are preserved. Invalid artifact kinds, public-query descriptors,
  DOI case and LOCAL-provenance parameters were corrected before successful registration
  while retaining earlier descriptors or failures. No configured pins, limits or allowlists
  were changed.
- Saved CBORG tavily, valency and context7 budget failures were reread without new
  calls or a current availability claim. Web discovery, native public sources and
  the maintained LBNL access ladder supplied the bounded source checks.
tags:
- microbiology
- dnase
- nuclease
- phosphodiester-hydrolysis
```
