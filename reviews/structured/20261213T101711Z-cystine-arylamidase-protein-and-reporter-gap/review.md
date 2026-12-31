# Cystine arylamidase: direct biochemical lead and unresolved graph requirements

- Review: 20261213T101711Z-cystine-arylamidase-protein-and-reporter-gap
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T09:08:24Z
- Finished UTC: 2026-12-13T10:17:11Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Correct assay-source attribution and the outdated enzyme-class claim, preserving direct SSAP reporter turnover as a lead. No graph is added because an eligible exact protein reference and reporter/product boundaries remain unresolved.

## Scope And Provenance

Complete maintained graphless record, definition and evidence, canonical example, discussions, history and products; bounded direct-enzyme and diagnostic-source review.

Selection: One microbial enzyme-activity record. This evidence-limited result is separate from completed graph coverage.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 664171d2d83c4df88d76c3981044767fc89d4d49.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000147 | data/traits/physiology/cystine_arylamidase_activity.yaml | maintained | cystine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| report-exact-synonyms | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| check-pathway-links | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| apply-pathway-context-links | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-graphs | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-graph-protein-taxa | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-predicate-domains | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-snippets | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-uniprot | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| ground-nodes | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| ground-predicates | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-proposals | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| check-biolink-coverage | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| gen-pages | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| gen-priority-dashboard | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| gen-discussions-data | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| validate-history | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| validate-products | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| audit-writers | passed | True | traitmech:000147 | Maintained validation or regeneration passed; structural success does not close the mechanistic gap. |
| qc | passed | True | traitmech:000147 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000147 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000147 | Corrected evidence and gaps render accurately; unchanged definitions, protein uses, mappings and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000147 | Twelve selected objects and six short evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000147 | Focused maintained schema, graph, grounding, snippet and discussion checks passed for the graphless correction. |

## Scientific And Domain Assessments

### Cellular phenotype and broad molecular function

identity: supported. Targets: traitmech:000147.

The definition retains cellular enzyme production. GO:0004177 is an active broad molecular function, not an exact organism-level equivalent. The revised ontology gap avoids an unsupported claim of exhaustive ontology absence.

### Conditional API evidence and corrected source attribution

evidence: supported. Targets: traitmech:000147.

The publisher-derived definition-study Table 1 identifies the naphthylamide assay at pH 7.5; its phenotype scores do not identify a unique enzyme. Native Jiang Table 1 and the complete corrigendum support G. harenae positivity and corrected KCTC 62854, agreeing with current taxonomy. Original Jin PDF pages 3/4 support F. panaciterrae positivity and correct the previous An attribution. These papers do not identify an SSAP allele.

### Direct wild-type reporter turnover and distinct engineered variants

graph: supported. Targets: traitmech:000147.

Arima 2006 publisher-derived Methods and Tables 1–3 support purified recombinant WT SSAP cystinyl reporter hydrolysis, measured by p-nitroaniline release at 37 C and pH 6. The study uses pH 8 for other reporters; relative specificity comparisons have this condition difference. Enhanced D198I/F221W values are not assigned to WT. This establishes a real biochemical lead, correcting the old assertion that only diagnostic lists were available.

### Exact studied protein does not meet current example requirements

completeness: concern. Targets: traitmech:000147.

Native Q75V72 entry 46/sequence 1 is unreviewed, 345 residues, with a TH-2 sequence citation linking the 2004 cloning study. It lacks proteome and experimental PDB links and reports homology-level protein existence. Predicted models cannot qualify; the primary abstract also reports specificity differences from the S. griseus homolog. The graph remains absent and no convenient ortholog is substituted.

### Distinct reagents and unmeasured complete reaction products

completeness: concern. Targets: traitmech:000147.

The oxidized pNA-CysCys-pNA reporter is distinct from the named API naphthylamide. Release of chromophore does not independently establish complete cleavage of both disulfide-linked arms or free-cystine stoichiometry. Exact reagent structure and diagnostic enzyme identity remain unresolved; the old IUBMB EC claim was not supported by its cited reagent list.

### Native originals and explicitly derived text

evidence: supported. Targets: traitmech:000147.

Ten native originals and two derived extractions are distinguished. The Arima and Ludfiani original PDFs/pixels were unavailable, and the Arima 2004 publisher response was metadata only. Selected Jin PDF passages were visually checked; glyph defects elsewhere were not interpreted. Unrelated extraction discrepancies are not promoted into target claims.

### Guarded correction and accurate incomplete coverage

provenance: supported. Targets: traitmech:000147.

Six new registered objects and six verified reuses remain pending Drive publication. Six quotations verify against retained representations. Guarded writer/history, maintained regeneration and exact-source QC passed. No focused protein audit is claimed for an example that was not added; native metadata supplies the eligibility finding. CBORG budget failures are from the preceding leucine probes, not fresh cystine calls.

## Findings

### protein-and-reporter-gap: Eligible exact protein and reporter boundaries remain unresolved

major / open / confirmed; issue key: cystine-arylamidase-exact-protein-and-reporter-gap.

Direct microbial hydrolysis evidence is retained, but the exact current protein entry cannot satisfy the maintained unreviewed-example route. Exact diagnostic substrate mapping and complete product stoichiometry are also unverified. This is an unresolved graph-curation requirement, not evidence that cystinyl hydrolysis is absent or that the primary result is false.

## Recommended Actions And Acceptance Checks

### resolve-protein-and-reporter

Establish an eligible exact experimentally characterized microbial protein and a defensible substrate/product representation before constructing a causal graph.

- Verify an exact assayed protein with an active reviewed reference, a live-verifiable proteome, or the current linked experimental-structure route. Do not substitute an ortholog or predicted model.
- Inspect primary construct and substrate details, distinguish cystine from reduced cysteine, and retain WT versus mutant and assay-pH boundaries.
- Model only supported reporter cleavage and products. Do not infer full bis-amide cleavage, exact API equivalence, diagnostic isolate gene identity or native growth effects without evidence.
- Use the guarded writer, per-record and repository history, maintained product generation and full QC, followed by a new linked scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.3389/fmicb.2022.1034816; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9659566/fullTextXML | supports | Native identity, API-kit Methods, complete Table 1 and caption, and the species descriptions rechecked for cystine arylamidase. Unrelated genomic analyses and original figure pixels are not claimed reviewed. |
| source-2 | doi:10.3389/fmicb.2023.1285950; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10565564/fullTextXML | supports | Complete native corrigendum body and corrected G. harenae protologue rechecked for cystine phenotype and strain alias. |
| source-3 | source:uniprot-taxonomy:2498453-json; https://rest.uniprot.org/taxonomy/2498453.json | context_only | Complete native taxonomy identity, active status, aliases and lineage rechecked. |
| source-4 | doi:10.2323/jgam.60.59; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.2323%2Fjgam.60.59&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Native indexed publication identity and abstract rechecked against the original Jin et al. PDF. Filename is historical and is not an author attribution. |
| source-5 | doi:10.2323/jgam.60.59; https://www.jstage.jst.go.jp/article/jgam/60/2/60_59/_pdf | supports | Native PDF identity and API Methods inspected in retained extraction; original PDF page 3/Table 1 and footnote and page 4/species-description continuation visually rechecked for cystine positivity. Render/source hashes verified. Other page pixels, supplements and sequence deposits are not claimed reexamined. |
| source-6 | source:ols:GO:0004177-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004177 | context_only | Complete native GO:0004177 identity, active status, definition, molecular-function namespace and exact/narrower match annotations rechecked. |
| source-7 | doi:10.1128/aem.01460-06; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2FAEM.01460-06&amp;format=json&amp;resultType=core | supports | Complete native indexed identity, abstract, bibliographic fields, subject headings, availability flags and provider links read. Abstract-level evidence only; original full text, figures and tables are separate acquisition targets. |
| source-8 | source:uniprot:streptomyces-septatus-aminopeptidase-query-20261213-json; https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3A%22Streptomyces%20septatus%22%29%20AND%20%28protein_name%3Aaminopeptidase%29&amp;format=json&amp;size=25 | context_only | Complete native query response read, including the single returned entry, all annotations, features, cross-references, citation, sequence and versions. This is a bounded query, not an exhaustive search of all microbial cystine hydrolases. |
| source-9 | doi:10.14202/vetworld.2024.143-149; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=38406367&amp;retmode=xml | supports | Native article identity, journal metadata, complete structured abstract, authors and identifier list read. Citation-reference metadata and original full-text tables are not claimed scientifically reviewed. |
| source-10 | doi:10.1016/j.bbrc.2004.03.082; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1016%2Fj.bbrc.2004.03.082&amp;format=json&amp;resultType=core | supports | Native indexed identity, complete abstract, availability flags and publication metadata checked. No full-text table or original construct sequence is claimed inspected. |
| source-11 | source:asm:arima2006-cystinyl-derived-text; https://journals.asm.org/doi/10.1128/AEM.01460-06 | supports | Publisher-derived text: primary identity, complete scientific body, Tables 1–3 with footnotes, figure captions and the 2004 cloning reference inspected. Original PDF, figure pixels, constructs and sequence deposits were not acquired or inspected. |
| source-12 | source:vetworld:ludfiani2024-api-zym-derived-text; https://www.veterinaryworld.org/Vol.17/January-2024/16.pdf | supports | Primary publisher-derived identity, license, API Methods, complete Tables 1 and 2, relevant Results and Discussion inspected as text. Original PDF and original page pixels were unavailable; the screenshot call returned no inspectable pixels. Unrelated fermentation claims and references were not independently verified. |

## Limits And Additional Notes

- No graph is added. The record remains evidence-limited, with an OPEN mechanism gap and unchanged PROPOSED disposition. Author self-review is not independent or human scientific sign-off.
- The primary Arima 2006 study was inspected as publisher-derived text, including the scientific body, Tables 1–3, figure captions and the 2004 cloning citation. Native XML and PDF acquisition failed. Original figure pixels and the original PDF were not inspected. Table 2 distinguishes wild-type cystinyl reporter turnover from the enhanced D198I/F221W engineered variant; those mutant constants are not transferred to wild type.
- The current native Q75V72 entry is an unreviewed 345-residue Ssap reference, entry 46/sequence 1, taxon 156648, linked through the 2004 TH-2 sequence citation and AB125216/BAD16780.1. The complete returned entry lacks Proteomes and experimental PDB cross-references and reports protein existence inferred from homology. Predicted AlphaFold/SMR models do not meet the maintained unreviewed-example route. Raw historical construct and nucleotide sequences were not authenticated. A possible later taxonomic renaming remains an unverified lead.
- The 2004 cloning study was read as a native indexed primary abstract. It reports sequence similarity to S. griseus but also different calcium responses and substrate preference; neither an ortholog nor its structure is silently substituted. The Elsevier request returned core metadata only, not full text, and was rejected for that purpose. The local publisher key was not populated; no access configuration or credentials were changed.
- Cystinyl p-nitroanilide is described as the oxidized cysteine reporter and written as pNA-CysCys-pNA. Reporter release does not prove complete hydrolysis of both disulfide-linked arms or independently determine free-cystine stoichiometry. The API naphthylamide name is not used as an exact structural registry match or proof of reporter equivalence. No mammalian EC 3.4.11.3 identity, native nutrient uptake or growth advantage is inferred.
- Ludfiani 2024 native PubMed XML supports identity and abstract-level assay context. Publisher-derived Methods and Tables 1 and 2 support the diagnostic reagent and phenotype. Native publisher PDF access failed and native Europe PMC XML timed out. The web screenshot attempt returned no inspectable original pixels. An unrelated alpha-mannosidase column discrepancy between extracted representations is not adjudicated or exported. No diagnostic color score is converted into purified-enzyme kinetics.
- Native Jiang 2022 identity, API Methods, Table 1 and species descriptions were inspected for cystine phenotype; unrelated genomic analyses and figure pixels were not reexamined. The complete 2023 corrigendum retains positivity and corrects G. harenae KCTC 62854. Native taxonomy confirms the strain aliases. The phenotype does not identify SSAP or any other exact causal allele in those isolates.
- The original Jin 2014 PDF was rechecked in retained text and visually on pages 3 and 4 for the Table 1 footnote and species-description positivity. Corrects the old An et al. attribution. Missing Adobe-Japan1 glyph mappings affect other symbols/ranges; they were not interpreted. An unrelated contradictory trypsin footnote is not adopted. Other page pixels, supplements and sequence deposits were not reexamined.
- Native GO:0004177 identity and molecular-function scope were rechecked. Its broad function is not an exact organism-level xref; this is not an exhaustive search proving that no more specific ontology term exists.
- Twelve selected source objects comprise ten native originals and two explicit derived text extractions. Six newly registered sources and six reverified reuses are durable locally; Drive publication remains pending. Six short evidence occurrences were verified with at most 25 quoted words per paper. Catalog list/get failures do not establish remote absence. Failed native requests and metadata-only responses remain unselected, with original provenance retained.
- The immediately preceding leucine Valency, Tavily and Context7 probes returned budget errors. No fresh cystine CBORG probe or successful CBORG result is claimed. Web, native public APIs, LBNL publisher-access diagnostics and the configured literature CLI supplied the bounded research. No paid call, PR, merge or outbound message was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T101711Z-cystine-arylamidase-protein-and-reporter-gap
kind: record
repository: culturebotai/TraitMech
title: 'Cystine arylamidase: direct biochemical lead and unresolved graph requirements'
started_at: '2026-12-13T09:08:24Z'
finished_at: '2026-12-13T10:17:11Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review; no independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Correct assay-source attribution and the outdated enzyme-class claim, preserving
  direct SSAP reporter turnover as a lead. No graph is added because an eligible exact
  protein reference and reporter/product boundaries remain unresolved.
source:
  git_revision: 664171d2d83c4df88d76c3981044767fc89d4d49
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
    sha256: b4d82af466f87b1c4dfe26c473fa57b755a442f6a8fd1aca218706f54bd888ac
    role: context
  - path: app/dashboard/priority.json
    sha256: 3b810cbd5c01f6d65d3640b85b5a2ba17294642bea976c2f8dea5ef52da17960
    role: context
  - path: app/discussions/data.js
    sha256: ab6e04cd69a59af71fcdc701f6f866018368ec618f71f7f5aff7f3917669cee7
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 7d4dced8fd85063b81d55b6de0a4b5b44b759d7d26c0eb327811f6e9ceec3ddc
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
  - path: history/records/cystine_arylamidase_activity/2026-12-13T095452Z-codex-08e924.yaml
    sha256: dd64b864f85bc94ba76df1415be1c758a28f5748ba1b5c2b029ff09a804f342d
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 680062b1f0c01d1213bfaa47a8166ebaa36129af6357d3f0f598b1a1cd613233
    role: context
  - path: pages/category/physiology.html
    sha256: a981a80f0b37c2f0e1b5fd902012bdb7e7e26b988e9bafc7498431308db91b62
    role: context
  - path: pages/data/traits.json
    sha256: ec784cbd507a411e0cbffcc766b4a6b5a46823f15a2601afbaba95443b94837e
    role: context
  - path: pages/traits/physiology/cystine_arylamidase_activity.html
    sha256: 760cee7935ae5cb8843285e0f5a411b4d16fa2ace8cfdf1372987ef274cf20d9
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: af2aba412b48d1c59aad696a5b21e6995f8cbffb6bafc4178909b61571be6931
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e5db4fc772d82c9789c83f6b115377ee28f634c66cbc8279f5fb32ad7e0bcf68
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0a5f424eb3f22b6b3049a8c257b0e2da768d02f555220e8091c4370322d6075a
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
    sha256: adba7a346062d152d8d5ec4a5e76be253d20284c85ea936c74bf49d2f164f305
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: d67a862726c30679f2d0b955c2a342100af1d23c4873cdcdfbd17f12585746b9
    role: context
  - path: research/cystine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 23dab9efe1824181db129651b2d8b39f931326a0eda71e29d78e3120da0909b8
    role: context
  - path: research/cystine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 6773df48b394b28245f93721674ac12f854353ce2d54485aea33b1b3116f707f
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
- target_id: traitmech:000147
  path: data/traits/physiology/cystine_arylamidase_activity.yaml
  label: cystine arylamidase activity
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
  ownership_note: Guarded evidence/canonical-example/discussion correction with history
    and regenerated products. Definition, parent, identifier and PROPOSED disposition
    are retained.
scope:
  description: Complete maintained graphless record, definition and evidence, canonical
    example, discussions, history and products; bounded direct-enzyme and diagnostic-source
    review.
  selection: One microbial enzyme-activity record. This evidence-limited result is
    separate from completed graph coverage.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000147
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Unavailable original material
    reason: Original Arima 2006 and Ludfiani 2024 PDF bytes/pixels, complete Arima
      2004 paper, raw historical construct sequences and exact diagnostic-reagent
      chemical identity.
  - target: Unestablished causal scope
    reason: Exact SSAP assignment in diagnostic exemplars, ortholog-specific cystinyl
      turnover, complete bis-amide stoichiometry and native growth role.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; structural success does not
    close the mechanistic gap.
  target_ids:
  - traitmech:000147
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000147
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000147
  command: uv run --offline python .temp/causal-20261210/inspect_cystine_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Corrected evidence and gaps render accurately; unchanged definitions, protein
    uses, mappings and ontology lock are preserved.
  target_ids:
  - traitmech:000147
  command: uv run --offline python .temp/causal-20261210/verify_cystine_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twelve selected objects and six short evidence occurrences verify locally;
    publication remains pending.
  target_ids:
  - traitmech:000147
  command: uv run --offline python .temp/causal-20261210/verify_cystine_sources.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed for the graphless correction.
  target_ids:
  - traitmech:000147
  command: uv run --offline python .temp/causal-20261210/check_cystine_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.3389/fmicb.2022.1034816
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9659566/fullTextXML
  accessed_at: '2026-12-13T09:33:43.495119Z'
  support: supports
  summary: Native identity, API-kit Methods, complete Table 1 and caption, and the
    species descriptions rechecked for cystine arylamidase. Unrelated genomic analyses
    and original figure pixels are not claimed reviewed.
  snapshot_sha256: ac8c89d26aad4351a18632210a0bbe99ef62f1c448b9b7df4ff5827c35ec7290
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.3389/fmicb.2023.1285950
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10565564/fullTextXML
  accessed_at: '2026-12-13T09:33:43.495119Z'
  support: supports
  summary: Complete native corrigendum body and corrected G. harenae protologue rechecked
    for cystine phenotype and strain alias.
  snapshot_sha256: 5cf73933c9f4b368a4b926329c3c11a46a2c1a13e2b1a2fc210f704ab4fb07fa
- evidence_id: source-3
  kind: database
  reference: source:uniprot-taxonomy:2498453-json
  locator: https://rest.uniprot.org/taxonomy/2498453.json
  accessed_at: '2026-12-13T09:33:43.495119Z'
  support: context_only
  summary: Complete native taxonomy identity, active status, aliases and lineage rechecked.
  snapshot_sha256: d352b98967999e82cce4548fcccc9a61fef61ec70ec9855baf62b8e64f84dc1d
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.2323/jgam.60.59
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.2323%2Fjgam.60.59&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T09:33:43.495119Z'
  support: supports
  summary: Native indexed publication identity and abstract rechecked against the
    original Jin et al. PDF. Filename is historical and is not an author attribution.
  snapshot_sha256: 20682f48f34b7168a87f6584a68bb7a41b0412afd948acddc1eeb6c77182eb4b
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.2323/jgam.60.59
  locator: https://www.jstage.jst.go.jp/article/jgam/60/2/60_59/_pdf
  accessed_at: '2026-12-13T09:33:43.495119Z'
  support: supports
  summary: Native PDF identity and API Methods inspected in retained extraction; original
    PDF page 3/Table 1 and footnote and page 4/species-description continuation visually
    rechecked for cystine positivity. Render/source hashes verified. Other page pixels,
    supplements and sequence deposits are not claimed reexamined.
  snapshot_sha256: 8a5fbd2c3aa43807ed0b916d26072103eab7a409cdf4b07419c09b39fd8379c7
- evidence_id: source-6
  kind: database
  reference: source:ols:GO:0004177-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004177
  accessed_at: '2026-12-13T09:01:34.967525Z'
  support: context_only
  summary: Complete native GO:0004177 identity, active status, definition, molecular-function
    namespace and exact/narrower match annotations rechecked.
  snapshot_sha256: 61b8c055c6409d97031fc35187adff238bd9155561a4a4e8355f62af11b23605
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1128/aem.01460-06
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2FAEM.01460-06&format=json&resultType=core
  accessed_at: '2026-12-13T09:14:01.233197Z'
  support: supports
  summary: Complete native indexed identity, abstract, bibliographic fields, subject
    headings, availability flags and provider links read. Abstract-level evidence
    only; original full text, figures and tables are separate acquisition targets.
  snapshot_sha256: 000c296d3e3ada43380c80a151746ced2f39b816c1085b6dab1916246ab084a3
- evidence_id: source-8
  kind: database
  reference: source:uniprot:streptomyces-septatus-aminopeptidase-query-20261213-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3A%22Streptomyces%20septatus%22%29%20AND%20%28protein_name%3Aaminopeptidase%29&format=json&size=25
  accessed_at: '2026-12-13T09:18:26.347160Z'
  support: context_only
  summary: Complete native query response read, including the single returned entry,
    all annotations, features, cross-references, citation, sequence and versions.
    This is a bounded query, not an exhaustive search of all microbial cystine hydrolases.
  snapshot_sha256: d10182920200ab09800f7ccc80f7dff6056e8eef198ff508d5e729d7fa46bc6b
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.14202/vetworld.2024.143-149
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38406367&retmode=xml
  accessed_at: '2026-12-13T09:21:32.825789Z'
  support: supports
  summary: Native article identity, journal metadata, complete structured abstract,
    authors and identifier list read. Citation-reference metadata and original full-text
    tables are not claimed scientifically reviewed.
  snapshot_sha256: 24baa6c5b1490a288eb66295083fa5ebd483ed3eb2a4c1f22174451f13922826
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1016/j.bbrc.2004.03.082
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1016%2Fj.bbrc.2004.03.082&format=json&resultType=core
  accessed_at: '2026-12-13T09:24:38.625980Z'
  support: supports
  summary: Native indexed identity, complete abstract, availability flags and publication
    metadata checked. No full-text table or original construct sequence is claimed
    inspected.
  snapshot_sha256: 949718ec4974d2807b9bb8e6b9d7a523a642e200984c71348878f233b32895f1
- evidence_id: source-11
  kind: primary_source
  reference: source:asm:arima2006-cystinyl-derived-text
  locator: https://journals.asm.org/doi/10.1128/AEM.01460-06
  accessed_at: '2026-12-13T09:34:32.348194Z'
  support: supports
  summary: 'Publisher-derived text: primary identity, complete scientific body, Tables
    1–3 with footnotes, figure captions and the 2004 cloning reference inspected.
    Original PDF, figure pixels, constructs and sequence deposits were not acquired
    or inspected.'
  snapshot_sha256: a606e3282d359e34f30745c00c9a92e62f8f581b30536250a1fff88109de6921
- evidence_id: source-12
  kind: primary_source
  reference: source:vetworld:ludfiani2024-api-zym-derived-text
  locator: https://www.veterinaryworld.org/Vol.17/January-2024/16.pdf
  accessed_at: '2026-12-13T09:40:48.091460Z'
  support: supports
  summary: Primary publisher-derived identity, license, API Methods, complete Tables
    1 and 2, relevant Results and Discussion inspected as text. Original PDF and original
    page pixels were unavailable; the screenshot call returned no inspectable pixels.
    Unrelated fermentation claims and references were not independently verified.
  snapshot_sha256: 8688a6239fa800e78afc7783bd06e7ce57280220a5a11f4cbc4ad7425aa9a506
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular phenotype and broad molecular function
  outcome: supported
  summary: The definition retains cellular enzyme production. GO:0004177 is an active
    broad molecular function, not an exact organism-level equivalent. The revised
    ontology gap avoids an unsupported claim of exhaustive ontology absence.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - source-6
  - source-12
- assessment_id: diagnostic-phenotype
  area: evidence
  topic: Conditional API evidence and corrected source attribution
  outcome: supported
  summary: The publisher-derived definition-study Table 1 identifies the naphthylamide
    assay at pH 7.5; its phenotype scores do not identify a unique enzyme. Native
    Jiang Table 1 and the complete corrigendum support G. harenae positivity and corrected
    KCTC 62854, agreeing with current taxonomy. Original Jin PDF pages 3/4 support
    F. panaciterrae positivity and correct the previous An attribution. These papers
    do not identify an SSAP allele.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - source-12
  - source-9
  - source-1
  - source-2
  - source-3
  - source-5
  - source-4
- assessment_id: biochemistry
  area: graph
  topic: Direct wild-type reporter turnover and distinct engineered variants
  outcome: supported
  summary: Arima 2006 publisher-derived Methods and Tables 1–3 support purified recombinant
    WT SSAP cystinyl reporter hydrolysis, measured by p-nitroaniline release at 37
    C and pH 6. The study uses pH 8 for other reporters; relative specificity comparisons
    have this condition difference. Enhanced D198I/F221W values are not assigned to
    WT. This establishes a real biochemical lead, correcting the old assertion that
    only diagnostic lists were available.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - source-11
  - source-7
- assessment_id: protein-reference
  area: completeness
  topic: Exact studied protein does not meet current example requirements
  outcome: concern
  summary: Native Q75V72 entry 46/sequence 1 is unreviewed, 345 residues, with a TH-2
    sequence citation linking the 2004 cloning study. It lacks proteome and experimental
    PDB links and reports homology-level protein existence. Predicted models cannot
    qualify; the primary abstract also reports specificity differences from the S.
    griseus homolog. The graph remains absent and no convenient ortholog is substituted.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - source-8
  - source-10
  - source-11
- assessment_id: reporter-boundary
  area: completeness
  topic: Distinct reagents and unmeasured complete reaction products
  outcome: concern
  summary: The oxidized pNA-CysCys-pNA reporter is distinct from the named API naphthylamide.
    Release of chromophore does not independently establish complete cleavage of both
    disulfide-linked arms or free-cystine stoichiometry. Exact reagent structure and
    diagnostic enzyme identity remain unresolved; the old IUBMB EC claim was not supported
    by its cited reagent list.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - source-11
  - source-12
- assessment_id: source-scope
  area: evidence
  topic: Native originals and explicitly derived text
  outcome: supported
  summary: Ten native originals and two derived extractions are distinguished. The
    Arima and Ludfiani original PDFs/pixels were unavailable, and the Arima 2004 publisher
    response was metadata only. Selected Jin PDF passages were visually checked; glyph
    defects elsewhere were not interpreted. Unrelated extraction discrepancies are
    not promoted into target claims.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - source-11
  - source-10
  - source-12
  - source-5
- assessment_id: provenance
  area: provenance
  topic: Guarded correction and accurate incomplete coverage
  outcome: supported
  summary: Six new registered objects and six verified reuses remain pending Drive
    publication. Six quotations verify against retained representations. Guarded writer/history,
    maintained regeneration and exact-source QC passed. No focused protein audit is
    claimed for an example that was not added; native metadata supplies the eligibility
    finding. CBORG budget failures are from the preceding leucine probes, not fresh
    cystine calls.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - source-8
  - source-11
  - source-12
  - source-2
findings:
- finding_id: protein-and-reporter-gap
  issue_key: cystine-arylamidase-exact-protein-and-reporter-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Eligible exact protein and reporter boundaries remain unresolved
  description: Direct microbial hydrolysis evidence is retained, but the exact current
    protein entry cannot satisfy the maintained unreviewed-example route. Exact diagnostic
    substrate mapping and complete product stoichiometry are also unverified. This
    is an unresolved graph-curation requirement, not evidence that cystinyl hydrolysis
    is absent or that the primary result is false.
  target_ids:
  - traitmech:000147
  field_paths:
  - causal_graphs
  - discussions#cystine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - source-8
  - source-11
  - source-12
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: resolve-protein-and-reporter
  description: Establish an eligible exact experimentally characterized microbial
    protein and a defensible substrate/product representation before constructing
    a causal graph.
  finding_ids:
  - protein-and-reporter-gap
  target_ids:
  - traitmech:000147
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify an exact assayed protein with an active reviewed reference, a live-verifiable
    proteome, or the current linked experimental-structure route. Do not substitute
    an ortholog or predicted model.
  - Inspect primary construct and substrate details, distinguish cystine from reduced
    cysteine, and retain WT versus mutant and assay-pH boundaries.
  - Model only supported reporter cleavage and products. Do not infer full bis-amide
    cleavage, exact API equivalence, diagnostic isolate gene identity or native growth
    effects without evidence.
  - Use the guarded writer, per-record and repository history, maintained product
    generation and full QC, followed by a new linked scientific review.
links:
- research/cystine_arylamidase_activity-causal-sources-2026-12-13.json
- research/cystine_arylamidase_activity-causal-research-2026-12-13.md
- history/records/cystine_arylamidase_activity/2026-12-13T095452Z-codex-08e924.yaml
limitations:
- No graph is added. The record remains evidence-limited, with an OPEN mechanism gap
  and unchanged PROPOSED disposition. Author self-review is not independent or human
  scientific sign-off.
- The primary Arima 2006 study was inspected as publisher-derived text, including
  the scientific body, Tables 1–3, figure captions and the 2004 cloning citation.
  Native XML and PDF acquisition failed. Original figure pixels and the original PDF
  were not inspected. Table 2 distinguishes wild-type cystinyl reporter turnover from
  the enhanced D198I/F221W engineered variant; those mutant constants are not transferred
  to wild type.
- The current native Q75V72 entry is an unreviewed 345-residue Ssap reference, entry
  46/sequence 1, taxon 156648, linked through the 2004 TH-2 sequence citation and
  AB125216/BAD16780.1. The complete returned entry lacks Proteomes and experimental
  PDB cross-references and reports protein existence inferred from homology. Predicted
  AlphaFold/SMR models do not meet the maintained unreviewed-example route. Raw historical
  construct and nucleotide sequences were not authenticated. A possible later taxonomic
  renaming remains an unverified lead.
- The 2004 cloning study was read as a native indexed primary abstract. It reports
  sequence similarity to S. griseus but also different calcium responses and substrate
  preference; neither an ortholog nor its structure is silently substituted. The Elsevier
  request returned core metadata only, not full text, and was rejected for that purpose.
  The local publisher key was not populated; no access configuration or credentials
  were changed.
- Cystinyl p-nitroanilide is described as the oxidized cysteine reporter and written
  as pNA-CysCys-pNA. Reporter release does not prove complete hydrolysis of both disulfide-linked
  arms or independently determine free-cystine stoichiometry. The API naphthylamide
  name is not used as an exact structural registry match or proof of reporter equivalence.
  No mammalian EC 3.4.11.3 identity, native nutrient uptake or growth advantage is
  inferred.
- Ludfiani 2024 native PubMed XML supports identity and abstract-level assay context.
  Publisher-derived Methods and Tables 1 and 2 support the diagnostic reagent and
  phenotype. Native publisher PDF access failed and native Europe PMC XML timed out.
  The web screenshot attempt returned no inspectable original pixels. An unrelated
  alpha-mannosidase column discrepancy between extracted representations is not adjudicated
  or exported. No diagnostic color score is converted into purified-enzyme kinetics.
- Native Jiang 2022 identity, API Methods, Table 1 and species descriptions were inspected
  for cystine phenotype; unrelated genomic analyses and figure pixels were not reexamined.
  The complete 2023 corrigendum retains positivity and corrects G. harenae KCTC 62854.
  Native taxonomy confirms the strain aliases. The phenotype does not identify SSAP
  or any other exact causal allele in those isolates.
- The original Jin 2014 PDF was rechecked in retained text and visually on pages 3
  and 4 for the Table 1 footnote and species-description positivity. Corrects the
  old An et al. attribution. Missing Adobe-Japan1 glyph mappings affect other symbols/ranges;
  they were not interpreted. An unrelated contradictory trypsin footnote is not adopted.
  Other page pixels, supplements and sequence deposits were not reexamined.
- Native GO:0004177 identity and molecular-function scope were rechecked. Its broad
  function is not an exact organism-level xref; this is not an exhaustive search proving
  that no more specific ontology term exists.
- Twelve selected source objects comprise ten native originals and two explicit derived
  text extractions. Six newly registered sources and six reverified reuses are durable
  locally; Drive publication remains pending. Six short evidence occurrences were
  verified with at most 25 quoted words per paper. Catalog list/get failures do not
  establish remote absence. Failed native requests and metadata-only responses remain
  unselected, with original provenance retained.
- The immediately preceding leucine Valency, Tavily and Context7 probes returned budget
  errors. No fresh cystine CBORG probe or successful CBORG result is claimed. Web,
  native public APIs, LBNL publisher-access diagnostics and the configured literature
  CLI supplied the bounded research. No paid call, PR, merge or outbound message was
  made.
tags:
- microbiology
- cystine-arylamidase
- aminopeptidase
- evidence-gap
```
