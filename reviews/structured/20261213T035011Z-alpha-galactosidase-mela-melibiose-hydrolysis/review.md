# Alpha-galactosidase: MelA hydrolysis and experimental scope

- Review: 20261213T035011Z-alpha-galactosidase-mela-melibiose-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T02:44:02Z
- Finished UTC: 2026-12-13T03:50:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the representative MelA melibiose-hydrolysis graph, exact family and molecule identities, current protein references and separate diagnostic phenotype. Distinguish direct glucose measurement from complementary reaction chemistry and preserve source-access and assay-condition limits.

## Scope And Provenance

Complete record, all seven nodes and six edges, both protein references, definition, citations, canonical examples, discussions, history and affected derived products.

Selection: One microbial enzyme-activity record; no whole-family or corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d92811d376e5e17795b4c09836cec52926b32697.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000149 | data/traits/physiology/alpha_galactosidase_activity.yaml | maintained | alpha-galactosidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000149 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000149 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000149 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000149 | Rendered scientific fields and changed definition indexes agree; unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000149 | Sixteen source objects and fourteen exact excerpts verify. The rewritten supplement is excluded from quote support; library publication is pending. |
| candidate-science | passed | True | traitmech:000149 | Focused maintained schema, graph, grounding, snippet and discussion checks passed on the private candidate. |
| focused-uniprot | passed | True | traitmech:000149 | Both current MelA references passed the live accession, taxon, reviewed-status and version audit. |

## Scientific And Domain Assessments

### Organism phenotype and catalytic class

identity: supported. Targets: traitmech:000149.

The definition denotes cellular alpha-D-galactosidase activity, with melibiose as an example. Native GO supplies molecular-function scope; the primary study and class review support terminal galactosyl hydrolysis without requiring every MelA to hydrolyze galactomannan. GO is not an equivalent TraitRecord xref. Identifier, phenotype parent and PROPOSED disposition remain unchanged.

### MelA function and melibiose input

graph: supported. Targets: traitmech:000149.

Graph alpha_galactosidase_hydrolysis_sketch edges0/1 connect the exact MelA family to function and melibiose. Purified N-terminal Strep-tag enzyme from168 DNA, expressed in E.coli JM109/pHWG1118, provides primary biochemical support. The heterologous host is not the donor; KM0 is a separate whole-cell context.

### Water input and both D-monosaccharides

graph: supported. Targets: traitmech:000149.

Edges2-4 express balanced net hydrolysis. The primary study measured melibiose-derived glucose. Its HPLC galactose assays instead concerned raffinose/stachyose. D-galactose output from melibiose and water consumption are explicit chemical interpretation using verified molecular formulas and the hydrolysis class, not independently measured product ratios, anomers or isotope incorporation.

### Specific family and current reference identities

grounding: supported. Targets: traitmech:000149.

NF011657 is the MelA family, while IPR001088 spans several GH4 functions. P06720 is K-12 MelA entry174/sequence1 with451 residues; O34645 is B.subtilis168 MelA entry151/sequence1 with432 residues. The1987 abstract predicts450 residues and does not establish complete identity with the current reference. Cofactor/oligomer/residue annotations retain their database and similarity limits.

### Independent diagnostic phenotype

evidence: supported. Targets: traitmech:000149.

Edge5 uses Tanner to support S.sputigena strain1304 diagnostic activity in API ZYM and An-Ident. Short ASCII text avoids corrupted Greek glyphs; no original PDF pixels were inspected. Taxonomy verifies the species, not type-strain equivalence. No MelA assignment, melibiose growth or species-wide phenotype is inferred.

### Assay conditions and qualified supplement context

evidence: supported. Targets: traitmech:000149.

The main article describes strict cofactor dependence but gives differing NAD concentrations and temperatures across optimization, Table1 and Methods. Returned supplement text suggests residual activity without added NAD; it is labeled rewritten, so no numeric cell or exact quotation is accepted. The graph states assay context without encoding absolute or quantitative dependence, NAD dispensability or experimentally measured cofactor stoichiometry.

### Supported mechanism and remaining detailed scope

completeness: supported. Targets: traitmech:000149.

The six relationships have bounded support. Elementary GH4 redox chemistry, catalytic residues, complete historical allele identity, transport/regulation and quantitative cofactor effects are not inferred. Negative locust-bean-gum activity is reported as data not shown. In vitro raffinose/stachyose turnover does not establish growth. Historical curation events remain intact and discussion rationales are qualified.

### Guarded curation and source integrity

provenance: supported. Targets: traitmech:000149.

Sixteen selected objects and fourteen exact excerpts verify; the rewritten supplement is context only. Guarded writing, append-only history, maintained regeneration, product verification, live protein audit and exact-source QC passed. Native challenge/error responses were rejected. The Nagao ladder lacked an optional Elsevier key and made no TDM request. Library publication is pending; no independent sign-off or native status promotion is implied.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1093/nar/15.5.2213; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3031590+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native citation metadata and abstract, author list, identifiers, journal/pages, publication type, cross-reference names and full-text links inspected; no full experimental text within this object. |
| source-2 | source:uniprot:P06720-json; https://rest.uniprot.org/uniprotkb/P06720.json | context_only | Native accession, reviewed status, versions, organism, genes, protein description/existence, catalytic/cofactor/subunit/sequence-caution comments, all features, citation scopes, cross-references and sequence inspected. Cited articles are separate evidence objects. |
| source-3 | source:ols:GO0004557-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0004557 | context_only | Complete native term or family response inspected, including definition/description, synonyms or member models, identifiers, hierarchy, citation metadata and supplied cross-references; cited source articles are not thereby independently assessed. |
| source-4 | source:interpro:IPR001088-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001088/ | context_only | Complete native term or family response inspected, including definition/description, synonyms or member models, identifiers, hierarchy, citation metadata and supplied cross-references; cited source articles are not thereby independently assessed. |
| source-5 | source:ncbi:NF011657-family-html; https://www.ncbi.nlm.nih.gov/Structure/cdd/NF011657 | context_only | Native family header, definition, name, accession, source, displayed representative taxonomy, PSSM identifier and alignment statistics inspected. Native P06720 cross-reference agrees. The displayed alignment was not exhaustively reanalyzed and no independent HMM search was performed. |
| source-6 | doi:10.1016/0006-291x(88)90584-0; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A2831880+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete returned native citation metadata and abstract, authors, identifiers, journal/pages, publication type and full-text links read. No full experimental text is included in this object. |
| source-7 | doi:10.1128/jb.00109-19; https://pmc.ncbi.nlm.nih.gov/articles/PMC6620409/ | supports | Native identity/copyright metadata, complete abstract, introduction, Results, Discussion, Materials and Methods, Table1 cells and footnote, main-figure captions, acknowledgments and supplementary-file link read. Original figure pixels, separate supplement, raw measurements and complete construct sequences were not assessed in this observation. |
| source-8 | doi:10.3109/07388551.2013.794124; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.3109%2F07388551.2013.794124&amp;format=json&amp;resultType=core&amp;pageSize=1 | context_only | Native bibliographic abstract of a review, not a primary experiment. Complete returned native citation metadata and abstract, authors, identifiers, journal/pages, publication type and full-text links read. No full experimental text is included in this object. |
| source-9 | source:uniprot:O34645-json; https://rest.uniprot.org/uniprotkb/O34645.json | context_only | Primary accession, reviewed status, entry/sequence versions, taxon, gene/locus, protein existence, sequence, all comments/features/reference scopes and selected family/proteome/EMBL cross-references read. No independent complete historical construct alignment or atomic-structure analysis was performed. |
| source-10 | source:ols:CHEBI28053-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:28053 | context_only | Complete exact native OLS response read, including active identity, definition, synonyms, formula, charge, InChI/SMILES and supplied cross-references. Registry citations are not independently assessed. |
| source-11 | source:web:tanner1985-pdf-extraction; https://journals.asm.org/doi/pdf/10.1128/jcm.22.3.333-335.1985 | supports | All 254 lines of the three-page publisher text extraction were read. Methods used a heavy inoculum (McFarland 5), sterile-water controls, at least two tests, and four hours at 37 C in air. Table 1 identifies Selenomonas sputigena strain 1304 from a periodontal pocket; Results prose reports alpha-galactosidase positivity in API ZYM and API An-Ident. The extracted Greek glyphs and table alignment are corrupted, so no original-pixel verification or quantitative table interpretation is claimed. The assay does not identify MelA or establish melibiose growth, type-strain equivalence or species-wide positivity. |
| source-12 | doi:10.1128/jcm.22.3.333-335.1985; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjcm.22.3.333-335.1985&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native citation metadata and abstract read; DOI 10.1128/jcm.22.3.333-335.1985, PMID 3930558, PMC268404, J Clin Microbiol 22(3):333-335. The abstract describes the comparative enzyme panels but is not the detailed strain-specific alpha-galactosidase result; that result is supported by separately inspected publisher prose. |
| source-13 | source:ncbi:taxon69823-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=69823 | context_only | Complete native taxonomy XML read. NCBITaxon:69823 is Selenomonas sputigena at species rank with bacterial lineage. Listed type materials do not establish that the tested strain 1304 is the type strain. Taxonomy supplies identity only, not an enzyme phenotype. |
| source-14 | source:ols:CHEBI12936-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:12936 | context_only | Complete exact native OLS response read. Active CHEBI:12936 is D-galactose, formula C6H12O6 and charge 0, without a textual definition in this response. It does not fix an initial product anomer. Molecular identity is distinct from proof that a particular assay measured this product. |
| source-15 | source:ols:CHEBI17634-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17634 | context_only | Complete exact native OLS response read. Active CHEBI:17634 is D-glucose, formula C6H12O6 and charge 0. Definition and synonyms specify the D configuration; the class does not fix a product anomer. Registry identity alone does not establish enzyme specificity or measured product ratios. |
| source-16 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water identity, formula H2O, charge 0, structure and available relations read. The source identifies CHEBI:15377; hydrolytic water consumption would be chemical interpretation rather than an independently measured isotope or stoichiometry result. Original provider retrieval time remains unknown. |
| access-supplement | https://journals.asm.org/doi/suppl/10.1128/jb.00109-19/suppl_file/jb.00109-19-s0001.pdf; Returned supplement text and failed native access; excluded from accepted scientific source objects | context_only | Explicitly rewritten web text, excluded from accepted scientific sources and exact quotations. Native pixels/numeric cells not verified. A separate library lookup remains independent of the scientific checks. |

## Limits And Additional Notes

- Author self-review, without independent or human scientific sign-off. No paid research or status promotion.
- The primary Bacillus study used strain168 genomic DNA for N-terminal Strep-tag MelA expressed in E.coli JM109/pHWG1118. The expression host is not the protein donor. Whole-cell KM0 physiology and LacZ promoter reporters are separate experiments. No complete independent construct alignment or original figure-pixel analysis was performed.
- Melibiose turnover was measured through released glucose and a glucose-hexokinase standard curve. HPLC galactose measurements concerned raffinose and stachyose. D-galactose output from melibiose, water input and neutral formula balance are chemical interpretation, not separate product-ratio, initial-anomer or isotope measurements.
- The main article describes strict NAD/Mn dependence, but its Results optimization, Table1 footnote and standard Methods differ in NAD concentration and temperature. The supplemental web text suggests residual activity without added NAD; it is labeled rewritten and its numeric cells and table geometry are not independently verified. It is retained as qualified context only and never as verbatim evidence. No assertion of NAD dispensability, bound-cofactor carryover, absolute quantitative dependence or universal optimum enters the graph.
- NF011657 denotes the MelA family; IPR001088 covers multiple GH4 activities. Current P06720 is reviewed K-12 MelA, entry174/sequence1,451 residues, and O34645 is reviewed B.subtilis168 MelA, entry151/sequence1,432 residues. The1987 abstract predicts450 residues for E.coli; historical construct identity is not silently equated with the current reference. Cofactor stoichiometry, homodimer and residue annotations are not promoted into experimental edges. The Nagao abstract does not independently establish those details.
- The definition covers terminal non-reducing alpha-D-galactoside hydrolysis, without requiring every enzyme to hydrolyze polymeric galactomannan. Bacillus MelA did not hydrolyze locust bean gum (data not shown). In vitro substrate hydrolysis does not establish growth, transport or a universal family property. Katrolia is a review abstract, and native GO describes a molecular function rather than an equivalent organism phenotype.
- Tanner publisher PDF text supports S.sputigena strain1304 diagnostic alpha-galactosidase activity in API ZYM and An-Ident. The short ASCII quotation avoids corrupted Greek glyphs. Native PDF/image pixels were not inspected, and species taxonomy does not establish type-strain equivalence, a MelA assignment, melibiose growth or species-wide occurrence.
- Sixteen selected source objects and immutable library records verify locally; fourteen evidence occurrences verify case-sensitively from native abstracts/HTML and the non-summarized Tanner text. The rewritten supplement is excluded from quote verification. Library publication is pending, not shared. Empty catalog lists and failed gets do not establish remote absence. Previously recorded CBORG budget failures were not retried; no paid calls were made.
- Original Liljestrom PDF access failed. The Nagao LBNL ladder found no legal OA route and lacked the optional Elsevier API key, so it made no publisher TDM request; its inner exit2 is retained. The Bacillus XML request returned500; native main HTML succeeded. PMC supplement download returned challenge HTML, and publisher native supplement URLs returned403. Challenge content was rejected as evidence and not executed. No author request was sent.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T035011Z-alpha-galactosidase-mela-melibiose-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Alpha-galactosidase: MelA hydrolysis and experimental scope'
started_at: '2026-12-13T02:44:02Z'
finished_at: '2026-12-13T03:50:11Z'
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
summary: Assess the representative MelA melibiose-hydrolysis graph, exact family and
  molecule identities, current protein references and separate diagnostic phenotype.
  Distinguish direct glucose measurement from complementary reaction chemistry and
  preserve source-access and assay-condition limits.
source:
  git_revision: d92811d376e5e17795b4c09836cec52926b32697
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
    sha256: e5449b229099e58e798eb7bb7d18589b5366aac1bc44563e619ea57bd50c0b20
    role: context
  - path: app/discussions/data.js
    sha256: 31be604ae9e019e2f45aefd1e57797ff07e3711e0c4ec1af39f44f7e78e3e421
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/alpha_galactosidase_activity.yaml
    sha256: e96ca95951c1a4399ec9703769969bf0ead75b27b4ce95fadc89d5c6a74a150a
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
  - path: history/records/alpha_galactosidase_activity/2026-12-13T032706Z-codex-9e1229.yaml
    sha256: 9f28b8e956c4784a74ddadacf3720baf6a77940ed5edc91fc685e07da98e7e00
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 48eeb09bff02dec3573672095966cfc313ba2fdd8d85badab322a066542e84fe
    role: context
  - path: pages/category/physiology.html
    sha256: a7d124e65a00dfb5f19a3baa2c5a8306f0276df7d737f41f9b18a783a374a9cf
    role: context
  - path: pages/data/traits.json
    sha256: e8ca15f348152dcf8f0d1b5f3f81f0270862c2cb3dc683bca11fab0bd9f3ec2e
    role: context
  - path: pages/traits/physiology/alpha_galactosidase_activity.html
    sha256: f872a80f7eb3da7cc4e93c3c97d1efe7b0981bb9d14b875e92057e1313382323
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 0dd797033d592c2361076e4976e51c6bd92f06fc98dc27a578b706a4592f1e8d
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 7fa06e50bedfd5fed1e1f34fedec8e8950cb0428378f142ace2d708e9b287a51
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 961a75631acf6660d2cc2a1a2f665978c06012fe521daa0aa2996f43d3809132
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
    sha256: 3715c8d37f1ab60d62f45674b4995760a2fd4ce7ce926ce53b9c4ad7f3e2ad14
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 1c5a6c15079c16444d3f3fd139ad9a5650c55683534a0124a4b087514be5d96a
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 10e777297186c2e9d04ca3806bf43069676dfe3f27362580189690d0e22199a2
    role: context
  - path: research/alpha_galactosidase_activity-causal-research-2026-12-13.md
    sha256: 6af6727b7a83d2af725180566cdb98277a97fd538f656bd4daa64a357f63f6c2
    role: context
  - path: research/alpha_galactosidase_activity-causal-sources-2026-12-13.json
    sha256: 92e18a076b4b5d56eb161fd69ab6bab5a6219c8654109fdd44991d46fc044e28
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
- target_id: traitmech:000149
  path: data/traits/physiology/alpha_galactosidase_activity.yaml
  label: alpha-galactosidase activity
  kind: maintained
  ownership_note: Guarded curation of one physiology record and its required provenance/products;
    identifier, phenotype parent and PROPOSED disposition retained.
scope:
  description: Complete record, all seven nodes and six edges, both protein references,
    definition, citations, canonical examples, discussions, history and affected derived
    products.
  selection: One microbial enzyme-activity record; no whole-family or corpus completion
    claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000149
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Unavailable or uninspected experimental material
    reason: Native supplement and Tanner figure pixels, original historical E.coli
      full texts, raw measurements and complete construct alignments were unavailable
      or not assessed.
  - target: Other MelA and alpha-galactosidase mechanisms
    reason: No universal substrate, cofactor, growth or transporter claim. Elementary
      redox chemistry and residue mechanisms require separate primary evidence.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000149
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000149
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000149
  command: uv run --offline python .temp/causal-20261210/inspect_agal_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields and changed definition indexes agree; unrelated
    protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - traitmech:000149
  command: uv run --offline python .temp/causal-20261210/verify_agal_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Sixteen source objects and fourteen exact excerpts verify. The rewritten
    supplement is excluded from quote support; library publication is pending.
  target_ids:
  - traitmech:000149
  command: uv run --offline python .temp/causal-20261210/verify_agal_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed on the private candidate.
  target_ids:
  - traitmech:000149
  command: uv run --offline python .temp/causal-20261210/check_agal_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Both current MelA references passed the live accession, taxon, reviewed-status
    and version audit.
  target_ids:
  - traitmech:000149
  command: uv run --offline python .temp/causal-20261210/run_agal_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1093/nar/15.5.2213
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3031590+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T02:46:20.294265Z'
  support: supports
  summary: Complete native citation metadata and abstract, author list, identifiers,
    journal/pages, publication type, cross-reference names and full-text links inspected;
    no full experimental text within this object.
  snapshot_sha256: d189e4ed30eefc6cd3983746119946fb3d26716aa5302a364693539e4f26f5fd
- evidence_id: source-2
  kind: database
  reference: source:uniprot:P06720-json
  locator: https://rest.uniprot.org/uniprotkb/P06720.json
  accessed_at: '2026-12-13T02:49:40.324887Z'
  support: context_only
  summary: Native accession, reviewed status, versions, organism, genes, protein description/existence,
    catalytic/cofactor/subunit/sequence-caution comments, all features, citation scopes,
    cross-references and sequence inspected. Cited articles are separate evidence
    objects.
  snapshot_sha256: 5afeb19944785e065a48a6b165bd2ac073823348cd4502ffe458cd7de3123c43
- evidence_id: source-3
  kind: database
  reference: source:ols:GO0004557-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0004557
  accessed_at: '2026-12-13T02:51:11.247860Z'
  support: context_only
  summary: Complete native term or family response inspected, including definition/description,
    synonyms or member models, identifiers, hierarchy, citation metadata and supplied
    cross-references; cited source articles are not thereby independently assessed.
  snapshot_sha256: 59b6e68b785d7bf1bc6d3cf535362ff6f2f57a76484b2f1bd68ee1c37670656a
- evidence_id: source-4
  kind: database
  reference: source:interpro:IPR001088-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001088/
  accessed_at: '2026-12-13T02:51:35.075497Z'
  support: context_only
  summary: Complete native term or family response inspected, including definition/description,
    synonyms or member models, identifiers, hierarchy, citation metadata and supplied
    cross-references; cited source articles are not thereby independently assessed.
  snapshot_sha256: 17b90adbbfcc6d4b85f864244b60ca78a5db7be609abb3eb5b85ddc1625b1334
- evidence_id: source-5
  kind: database
  reference: source:ncbi:NF011657-family-html
  locator: https://www.ncbi.nlm.nih.gov/Structure/cdd/NF011657
  accessed_at: '2026-12-13T02:54:04.759318Z'
  support: context_only
  summary: Native family header, definition, name, accession, source, displayed representative
    taxonomy, PSSM identifier and alignment statistics inspected. Native P06720 cross-reference
    agrees. The displayed alignment was not exhaustively reanalyzed and no independent
    HMM search was performed.
  snapshot_sha256: ebd0b4a3975d6824b76322e8f449d330e94e1e96e53f2dfbae1dc06c90849f16
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1016/0006-291x(88)90584-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A2831880+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T03:05:49.939177Z'
  support: supports
  summary: Complete returned native citation metadata and abstract, authors, identifiers,
    journal/pages, publication type and full-text links read. No full experimental
    text is included in this object.
  snapshot_sha256: f5152e2da772fe9e1e13f0ac2e6fb8d98e45d9e50d6ea104a3aa2da6e9d168de
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1128/jb.00109-19
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6620409/
  accessed_at: '2026-12-13T03:06:31.120280Z'
  support: supports
  summary: Native identity/copyright metadata, complete abstract, introduction, Results,
    Discussion, Materials and Methods, Table1 cells and footnote, main-figure captions,
    acknowledgments and supplementary-file link read. Original figure pixels, separate
    supplement, raw measurements and complete construct sequences were not assessed
    in this observation.
  snapshot_sha256: 7f3ffdbd8eadeabcaf89bebd22bfc00c99d49e5acec6a7c9926eec71470639d5
- evidence_id: source-8
  kind: database
  reference: doi:10.3109/07388551.2013.794124
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.3109%2F07388551.2013.794124&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T03:06:45.334520Z'
  support: context_only
  summary: Native bibliographic abstract of a review, not a primary experiment. Complete
    returned native citation metadata and abstract, authors, identifiers, journal/pages,
    publication type and full-text links read. No full experimental text is included
    in this object.
  snapshot_sha256: a46852dc9d5070580919f7ceff99f62b9f2ba5a922c26f344a976ab1b6649188
- evidence_id: source-9
  kind: database
  reference: source:uniprot:O34645-json
  locator: https://rest.uniprot.org/uniprotkb/O34645.json
  accessed_at: '2026-12-13T03:08:28.458079Z'
  support: context_only
  summary: Primary accession, reviewed status, entry/sequence versions, taxon, gene/locus,
    protein existence, sequence, all comments/features/reference scopes and selected
    family/proteome/EMBL cross-references read. No independent complete historical
    construct alignment or atomic-structure analysis was performed.
  snapshot_sha256: 87749ee13adc97fd0e589bbffdc70c994eeebeb730cc31ef4b509a0b6b08fcc7
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI28053-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:28053
  accessed_at: '2026-12-13T03:05:50.260168Z'
  support: context_only
  summary: Complete exact native OLS response read, including active identity, definition,
    synonyms, formula, charge, InChI/SMILES and supplied cross-references. Registry
    citations are not independently assessed.
  snapshot_sha256: b3279576292bdc7f8d70ac28135e50abbd70b4c9b06bba55554f1413ac7ead49
- evidence_id: source-11
  kind: primary_source
  reference: source:web:tanner1985-pdf-extraction
  locator: https://journals.asm.org/doi/pdf/10.1128/jcm.22.3.333-335.1985
  accessed_at: '2026-12-13T03:03:11.159838Z'
  support: supports
  summary: All 254 lines of the three-page publisher text extraction were read. Methods
    used a heavy inoculum (McFarland 5), sterile-water controls, at least two tests,
    and four hours at 37 C in air. Table 1 identifies Selenomonas sputigena strain
    1304 from a periodontal pocket; Results prose reports alpha-galactosidase positivity
    in API ZYM and API An-Ident. The extracted Greek glyphs and table alignment are
    corrupted, so no original-pixel verification or quantitative table interpretation
    is claimed. The assay does not identify MelA or establish melibiose growth, type-strain
    equivalence or species-wide positivity.
  snapshot_sha256: 16ad73993656e4f52679762dd09ad066a988e52fad4986f775262ab210e3e96e
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1128/jcm.22.3.333-335.1985
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjcm.22.3.333-335.1985&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T03:03:11.159838Z'
  support: supports
  summary: Complete native citation metadata and abstract read; DOI 10.1128/jcm.22.3.333-335.1985,
    PMID 3930558, PMC268404, J Clin Microbiol 22(3):333-335. The abstract describes
    the comparative enzyme panels but is not the detailed strain-specific alpha-galactosidase
    result; that result is supported by separately inspected publisher prose.
  snapshot_sha256: f9e81f1ab25be9b77f2188124634d6b63eab1c5a4f7daea2c1315afeb054bd95
- evidence_id: source-13
  kind: database
  reference: source:ncbi:taxon69823-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=69823
  accessed_at: '2026-12-13T03:03:11.159838Z'
  support: context_only
  summary: Complete native taxonomy XML read. NCBITaxon:69823 is Selenomonas sputigena
    at species rank with bacterial lineage. Listed type materials do not establish
    that the tested strain 1304 is the type strain. Taxonomy supplies identity only,
    not an enzyme phenotype.
  snapshot_sha256: 2fa419c16f36f40a1c5b9ccacf9852f551cd94cc20034dc7d4a0ac4c47733679
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI12936-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:12936
  accessed_at: '2026-12-13T03:03:11.159838Z'
  support: context_only
  summary: Complete exact native OLS response read. Active CHEBI:12936 is D-galactose,
    formula C6H12O6 and charge 0, without a textual definition in this response. It
    does not fix an initial product anomer. Molecular identity is distinct from proof
    that a particular assay measured this product.
  snapshot_sha256: f2c0a2ed33be6328d6b5e6dff90785c7e911c3df3471fc10a3a2e7ef8cf96211
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI17634-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17634
  accessed_at: '2026-12-13T03:03:11.159838Z'
  support: context_only
  summary: Complete exact native OLS response read. Active CHEBI:17634 is D-glucose,
    formula C6H12O6 and charge 0. Definition and synonyms specify the D configuration;
    the class does not fix a product anomer. Registry identity alone does not establish
    enzyme specificity or measured product ratios.
  snapshot_sha256: a557836e39f28a1be2a6105b65ff759776a5c90d3f247e09e87812f39e310d8d
- evidence_id: source-16
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T03:03:11.159838Z'
  support: context_only
  summary: Native water identity, formula H2O, charge 0, structure and available relations
    read. The source identifies CHEBI:15377; hydrolytic water consumption would be
    chemical interpretation rather than an independently measured isotope or stoichiometry
    result. Original provider retrieval time remains unknown.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: access-supplement
  kind: search
  reference: https://journals.asm.org/doi/suppl/10.1128/jb.00109-19/suppl_file/jb.00109-19-s0001.pdf
  locator: Returned supplement text and failed native access; excluded from accepted
    scientific source objects
  accessed_at: '2026-12-13T03:14:10.198245Z'
  support: context_only
  summary: Explicitly rewritten web text, excluded from accepted scientific sources
    and exact quotations. Native pixels/numeric cells not verified. A separate library
    lookup remains independent of the scientific checks.
  snapshot_sha256: a9f2a0e7f6d9ecb89387a4df9f31b2c4531db67924e07203068bf9ae73860288
  search_scope: One supplemental file for DOI:10.1128/JB.00109-19, reached through
    the article links and native PMC/publisher download attempts. Returned web text
    was explicitly rewritten; no exhaustive literature search or verified numeric
    table extraction is claimed.
assessments:
- assessment_id: identity
  area: identity
  topic: Organism phenotype and catalytic class
  outcome: supported
  summary: The definition denotes cellular alpha-D-galactosidase activity, with melibiose
    as an example. Native GO supplies molecular-function scope; the primary study
    and class review support terminal galactosyl hydrolysis without requiring every
    MelA to hydrolyze galactomannan. GO is not an equivalent TraitRecord xref. Identifier,
    phenotype parent and PROPOSED disposition remain unchanged.
  target_ids:
  - traitmech:000149
  evidence_ids:
  - source-7
  - source-3
  - source-8
- assessment_id: protein-and-substrate
  area: graph
  topic: MelA function and melibiose input
  outcome: supported
  summary: Graph alpha_galactosidase_hydrolysis_sketch edges0/1 connect the exact
    MelA family to function and melibiose. Purified N-terminal Strep-tag enzyme from168
    DNA, expressed in E.coli JM109/pHWG1118, provides primary biochemical support.
    The heterologous host is not the donor; KM0 is a separate whole-cell context.
  target_ids:
  - traitmech:000149
  evidence_ids:
  - source-7
  - source-9
  - source-5
  - source-10
- assessment_id: water-and-products
  area: graph
  topic: Water input and both D-monosaccharides
  outcome: supported
  summary: Edges2-4 express balanced net hydrolysis. The primary study measured melibiose-derived
    glucose. Its HPLC galactose assays instead concerned raffinose/stachyose. D-galactose
    output from melibiose and water consumption are explicit chemical interpretation
    using verified molecular formulas and the hydrolysis class, not independently
    measured product ratios, anomers or isotope incorporation.
  target_ids:
  - traitmech:000149
  evidence_ids:
  - source-7
  - source-8
  - source-10
  - source-16
  - source-15
  - source-14
- assessment_id: grounding-and-proteins
  area: grounding
  topic: Specific family and current reference identities
  outcome: supported
  summary: NF011657 is the MelA family, while IPR001088 spans several GH4 functions.
    P06720 is K-12 MelA entry174/sequence1 with451 residues; O34645 is B.subtilis168
    MelA entry151/sequence1 with432 residues. The1987 abstract predicts450 residues
    and does not establish complete identity with the current reference. Cofactor/oligomer/residue
    annotations retain their database and similarity limits.
  target_ids:
  - traitmech:000149
  evidence_ids:
  - source-5
  - source-4
  - source-2
  - source-9
  - source-1
  - source-6
- assessment_id: strain-phenotype
  area: evidence
  topic: Independent diagnostic phenotype
  outcome: supported
  summary: Edge5 uses Tanner to support S.sputigena strain1304 diagnostic activity
    in API ZYM and An-Ident. Short ASCII text avoids corrupted Greek glyphs; no original
    PDF pixels were inspected. Taxonomy verifies the species, not type-strain equivalence.
    No MelA assignment, melibiose growth or species-wide phenotype is inferred.
  target_ids:
  - traitmech:000149
  evidence_ids:
  - source-11
  - source-12
  - source-13
- assessment_id: cofactor-boundaries
  area: evidence
  topic: Assay conditions and qualified supplement context
  outcome: supported
  summary: The main article describes strict cofactor dependence but gives differing
    NAD concentrations and temperatures across optimization, Table1 and Methods. Returned
    supplement text suggests residual activity without added NAD; it is labeled rewritten,
    so no numeric cell or exact quotation is accepted. The graph states assay context
    without encoding absolute or quantitative dependence, NAD dispensability or experimentally
    measured cofactor stoichiometry.
  target_ids:
  - traitmech:000149
  evidence_ids:
  - source-7
  - access-supplement
  - source-2
  - source-9
- assessment_id: mechanism-boundaries
  area: completeness
  topic: Supported mechanism and remaining detailed scope
  outcome: supported
  summary: The six relationships have bounded support. Elementary GH4 redox chemistry,
    catalytic residues, complete historical allele identity, transport/regulation
    and quantitative cofactor effects are not inferred. Negative locust-bean-gum activity
    is reported as data not shown. In vitro raffinose/stachyose turnover does not
    establish growth. Historical curation events remain intact and discussion rationales
    are qualified.
  target_ids:
  - traitmech:000149
  evidence_ids:
  - source-7
  - source-2
  - source-9
  - source-1
  - source-8
- assessment_id: provenance
  area: provenance
  topic: Guarded curation and source integrity
  outcome: supported
  summary: Sixteen selected objects and fourteen exact excerpts verify; the rewritten
    supplement is context only. Guarded writing, append-only history, maintained regeneration,
    product verification, live protein audit and exact-source QC passed. Native challenge/error
    responses were rejected. The Nagao ladder lacked an optional Elsevier key and
    made no TDM request. Library publication is pending; no independent sign-off or
    native status promotion is implied.
  target_ids:
  - traitmech:000149
  evidence_ids:
  - source-7
  - source-2
  - source-9
  - access-supplement
  - source-6
findings: []
actions: []
links:
- research/alpha_galactosidase_activity-causal-sources-2026-12-13.json
- research/alpha_galactosidase_activity-causal-research-2026-12-13.md
- history/records/alpha_galactosidase_activity/2026-12-13T032706Z-codex-9e1229.yaml
limitations:
- Author self-review, without independent or human scientific sign-off. No paid research
  or status promotion.
- The primary Bacillus study used strain168 genomic DNA for N-terminal Strep-tag MelA
  expressed in E.coli JM109/pHWG1118. The expression host is not the protein donor.
  Whole-cell KM0 physiology and LacZ promoter reporters are separate experiments.
  No complete independent construct alignment or original figure-pixel analysis was
  performed.
- Melibiose turnover was measured through released glucose and a glucose-hexokinase
  standard curve. HPLC galactose measurements concerned raffinose and stachyose. D-galactose
  output from melibiose, water input and neutral formula balance are chemical interpretation,
  not separate product-ratio, initial-anomer or isotope measurements.
- The main article describes strict NAD/Mn dependence, but its Results optimization,
  Table1 footnote and standard Methods differ in NAD concentration and temperature.
  The supplemental web text suggests residual activity without added NAD; it is labeled
  rewritten and its numeric cells and table geometry are not independently verified.
  It is retained as qualified context only and never as verbatim evidence. No assertion
  of NAD dispensability, bound-cofactor carryover, absolute quantitative dependence
  or universal optimum enters the graph.
- NF011657 denotes the MelA family; IPR001088 covers multiple GH4 activities. Current
  P06720 is reviewed K-12 MelA, entry174/sequence1,451 residues, and O34645 is reviewed
  B.subtilis168 MelA, entry151/sequence1,432 residues. The1987 abstract predicts450
  residues for E.coli; historical construct identity is not silently equated with
  the current reference. Cofactor stoichiometry, homodimer and residue annotations
  are not promoted into experimental edges. The Nagao abstract does not independently
  establish those details.
- The definition covers terminal non-reducing alpha-D-galactoside hydrolysis, without
  requiring every enzyme to hydrolyze polymeric galactomannan. Bacillus MelA did not
  hydrolyze locust bean gum (data not shown). In vitro substrate hydrolysis does not
  establish growth, transport or a universal family property. Katrolia is a review
  abstract, and native GO describes a molecular function rather than an equivalent
  organism phenotype.
- Tanner publisher PDF text supports S.sputigena strain1304 diagnostic alpha-galactosidase
  activity in API ZYM and An-Ident. The short ASCII quotation avoids corrupted Greek
  glyphs. Native PDF/image pixels were not inspected, and species taxonomy does not
  establish type-strain equivalence, a MelA assignment, melibiose growth or species-wide
  occurrence.
- Sixteen selected source objects and immutable library records verify locally; fourteen
  evidence occurrences verify case-sensitively from native abstracts/HTML and the
  non-summarized Tanner text. The rewritten supplement is excluded from quote verification.
  Library publication is pending, not shared. Empty catalog lists and failed gets
  do not establish remote absence. Previously recorded CBORG budget failures were
  not retried; no paid calls were made.
- Original Liljestrom PDF access failed. The Nagao LBNL ladder found no legal OA route
  and lacked the optional Elsevier API key, so it made no publisher TDM request; its
  inner exit2 is retained. The Bacillus XML request returned500; native main HTML
  succeeded. PMC supplement download returned challenge HTML, and publisher native
  supplement URLs returned403. Challenge content was rejected as evidence and not
  executed. No author request was sent.
tags:
- microbiology
- alpha-galactosidase
- mela
- melibiose-hydrolysis
```
