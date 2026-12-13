# Alanine arylamidase: representative PepN reporter hydrolysis

- Review: 20261213T112057Z-alanine-arylamidase-pepn-reporter-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T10:27:20Z
- Finished UTC: 2026-12-13T11:20:57Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the directly assayed recombinant PepN alanyl-reporter reaction, measured aromatic reporter release, chemically inferred net water/free-alanine balance and corrected diagnostic-panel attribution. Preserve historical construct and source-representation limits.

## Scope And Provenance

Complete maintained record, all seven nodes and six edges, versioned protein reference, canonical examples, discussions, history and affected products. Experimental support comes from the selected dissertation chapter, native primary abstracts and native diagnostic full text.

Selection: One microbial enzyme-activity record; the graph is bounded to the directly characterized alanyl reporter branch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3f0c4eae626a73e9d9e6b5535a487242f781009f.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000161 | data/traits/physiology/alanine_arylamidase_activity.yaml | maintained | alanine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000161 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000161 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000161 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000161 | Rendered scientific fields agree; clarified definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000161 | Thirteen native objects, one linked local PDF text extraction and fourteen exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000161 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000161 | Current P04825 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular reporter capacity versus broad enzyme class

identity: supported. Targets: traitmech:000161.

The clarified definition uses direct microbial L-alanine-p-nitroanilide turnover rather than assuming alanine preference from enzyme nomenclature. GO:0016285 is a molecular function with EC 3.4.11.2 narrower and EC 3.4.11.14 exact. The IUBMB membrane name and mammalian prototype do not establish bacterial localization or an equivalent organism-level class. The ontology-xref discussion remains open.

### Representative PepN family and versioned reference

graph: supported. Targets: traitmech:000161.

Edge 0 uses direct purified recombinant E. coli PepN activity. Native reviewed P04825 entry 218/sequence 2 is an 870-residue K-12 reference, taxon 83333, UP000000625. It links W3110 genomic and E. coli structural studies but not Golich 2006. The separate dissertation identifies W3110 donor DNA and BL21(DE3) expression; the full historical allele is unverified. IPR012779 family membership is taxon-agnostic and does not establish every homolog’s reporter specificity.

### Direct reporter kinetics and preparation controls

evidence: supported. Targets: traitmech:000161.

The native journal abstract reports kcat 354 +/- 11 per second and Km 376 +/- 39 micromolar. Dissertation chapter 3 supplies 37 C, 50 mM Tris-HCl pH 8.5, 1–10 nM enzyme, 50 micromolar–1 mM substrate and 404 nm detection. Errors are fitting errors. Empty-vector BL21 fractions had less than 1% of recombinant-fraction activity; the tested DH5alpha delta-pepN fractions had none. These distinct preparation controls support attribution but do not prove universal gene necessity. Purification-specific activity and kcat normalization remain separate.

### Exact reporter and balanced inferred net reaction

graph: supported. Targets: traitmech:000161.

Edges 1–4 connect neutral PubChem:150936 and water to free L-alanine CHEBI:16977 and 4-nitroaniline CHEBI:17064. Native structures balance C9H13N3O4 and zero net charge on both sides. The reported assay monitors aromatic reporter release; free alanine and water consumption are chemical interpretations. The L-alpha-alanyl reporter is distinct from beta-alanine, a protonated form and hydrochloride salt. No dominant assay-pH species, proton flux or exact kit formulation is inferred.

### Preparation effects and later structure remain distinct

evidence: supported. Targets: traitmech:000161.

The older thesis metal interpretation is not exported as an atomic mechanism. Its added-zinc inhibition and residual activity after chelation do not settle catalytic metal identity. Ito 2006 reports a zinc-containing structure; Addlagatta 2008 bound-amino-acid structures provide recognition context without a new reporter assay in the abstract. Current inferred residue annotations are not mutational necessity. No metal-activation or cysteine-catalysis edge is added.

### Representative expressed-enzyme capacity and exact diagnostic panel

graph: supported. Targets: traitmech:000161.

Edge 5 connects produced active recombinant PepN to the reporter-capacity phenotype, with the purified-assay limitation explicit. Native Amygdalobacter Table 3 puts alanine arylamidase under API Rapid 32A, correcting the old API ZYM attribution. Both A. indicium isolates, both A. nucleatus isolates and F. sanguinis CCUG47711 were positive, with duplicate biochemical testing. The article does not identify their causal enzyme or exact reporter. Panel-specific incubation and detection thresholds remain unknown.

### Selected primary representations support the bounded branch

completeness: supported. Targets: traitmech:000161.

The original Golich dissertation is dated 2005 on its title page; complete chapter 3 and front matter were read in extracted text, and original pages 1, 3, 59, 60, 62, 64, 69, 70 were viewed. It is not treated as byte-equivalent to the unavailable 2006 journal paper. Three native primary abstracts were inspected completely. Native Amygdalobacter full text, assay Methods and complete Table 3 were inspected; PDF/figure pixels and supplements were not. The modeled reaction does not rely on those excluded materials for an atomic or native-growth claim.

### Verified originals and exact-source validation

provenance: supported. Targets: traitmech:000161.

Thirteen native selected objects, one linked local PDF text extraction and fourteen exact short evidence occurrences verify locally. Ten new registrations and three reuses remain pending Drive publication; failed retrievals do not prove remote absence. Guarded writer/history, maintained regeneration, focused live protein audit and exact-source full QC passed. Fresh cohort Tavily and Valency probes failed with budget errors; Context7 was not retried for unchanged APIs. No paid call, independent sign-off or status promotion occurred.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1074/jbc.m605203200; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16885166&amp;retmode=xml | supports | Complete native indexed title, abstract, journal, authors, identifiers, publication types and PDB accession metadata inspected. This is not the original full paper or an alanyl-reporter assay table. |
| source-2 | doi:10.1016/j.pep.2005.11.012; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16380266&amp;retmode=xml | supports | Complete native indexed identity, abstract, journal, authors, publication types and identifier list inspected; no full-paper Methods, figures or tables. |
| source-3 | doi:10.1021/bi7022333; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=18416562&amp;retmode=xml | supports | Complete native indexed identity, abstract, journal, authors, publication types and identifier list inspected; no full-paper Methods, figures or tables. |
| source-4 | source:ohiolink:miami1143229893-pdf; https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=miami1143229893&amp;disposition=inline | supports | Native 119-page dissertation PDF. Front matter and complete chapter 3 (PDF pages 57–70; printed 43–56) read in extracted text, including Methods, Results, Discussion, references, Table 1 and Figure 1 caption. Original PDF page pixels inspected for pages 1, 3, 59, 60, 62, 64, 69 and 70. Other chapters remain unassessed. The title page dates the dissertation 2005; its PDF metadata is dated 2006. |
| source-5 | source:uniprot:P04825-json; https://rest.uniprot.org/uniprotkb/P04825.json | context_only | Native identity, version, taxon, protein/gene names, sequence length and mass, complete reference list, function/catalysis/cofactor/localization/disruption comments, non-secondary-structure features and relevant proteome/InterPro/EMBL/RefSeq/PDB cross-references inspected. No raw genomic sequence, structure coordinates or unselected cited papers were assessed. |
| source-6 | source:interpro:IPR012779-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012779/ | context_only | Complete native family metadata, hierarchy, member signatures, description paragraphs, literature metadata and representative-structure identity inspected; no structural coordinates or cited papers read through this source. |
| source-7 | source:iubmb:EC3_4_11_2-html; https://iubmb.qmul.ac.uk/enzyme/EC3/4/11/2.html | context_only | Complete native HTML entry including accepted/alternative names, reaction, comments, history and five mammalian primary-reference listings inspected; listed primary papers remain uninspected. |
| source-8 | source:pubchem:CID150936-properties-json; https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/150936/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON | context_only | Complete native exact chemical identity, neutral formula and charge, stereochemical InChI/name and available synonyms inspected; unselected linked sources were not assessed. Public provenance retains CID and format; property selection is encoded in the original URL path. |
| source-9 | source:ols:CHEBI:16977-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16977 | context_only | Complete native exact chemical identity, neutral formula and charge, stereochemical InChI/name and available synonyms inspected; unselected linked sources were not assessed. |
| source-10 | doi:10.1099/ijsem.0.006017; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML | supports | Native article identity and permissions, main text, biochemical methods, complete Table 3 including panel headings and all five columns, and both species descriptions inspected. Other main-table text and figure captions were read; original PDF/figure pixels, supplementary files, raw assays and genomes were not assessed. |
| source-11 | source:ols:GO:0016285-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016285 | context_only | Native active identity, label, definition and formula/charge/structure or molecular-function namespace and enzyme-match annotations rechecked for alanine reporter hydrolysis. |
| source-12 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native active identity, label, definition and formula/charge/structure or molecular-function namespace and enzyme-match annotations rechecked for alanine reporter hydrolysis. |
| source-13 | source:ols:CHEBI:17064-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17064 | context_only | Native active identity, label, definition and formula/charge/structure or molecular-function namespace and enzyme-match annotations rechecked for alanine reporter hydrolysis. |

## Limits And Additional Notes

- Author self-review only; no independent or human scientific sign-off, paid research, status promotion, PR, merge or outbound message.
- Golich 2006, Ito 2006 and Addlagatta 2008 were inspected as complete native PubMed abstracts and identity metadata. Their original journal full texts remained unavailable after bounded legal-access attempts; the Ito publisher PDF returned HTTP 403 and the other access ladders did not acquire a usable full text. The Golich Elsevier path reported an unset API key. No library configuration, credentials, pins, timeout or allowlist was changed.
- The native Golich dissertation has title-page year 2005 and PDF metadata dated 2006. Chapter 3 identifies the accepted 2006 journal paper but is a distinct primary source, not a verified copy of its journal version. Front matter and complete chapter 3, PDF 57–70, were read in local extracted text; original PDF pages 1, 3, 59, 60, 62, 64, 69, 70 were visually inspected. Other chapters, supplements and raw experimental records remain outside scope.
- The dissertation identifies W3110 donor pepN, pET26b and BL21(DE3) expression. Assays used 1–10 nM purified enzyme and 50 micromolar–1 mM L-alanine-p-nitroanilide at 37 C in 50 mM Tris-HCl pH 8.5. Reporter release was followed at 404 nm with epsilon 10,700 per molar per cm. kcat 354 +/- 11 per second and Km 376 +/- 39 micromolar have fitting errors, not replicate SD or SEM. Purification-specific activity and kcat are separate reported endpoints; their normalization was not reconciled by assumption.
- The tested delta-pepN fractions and empty-vector BL21 fractions are preparation controls in distinct backgrounds. They support attribution of the purified reporter activity but do not establish universal PepN necessity, native W3110 API positivity or a natural nutrient-growth role.
- Current reviewed P04825 entry 218/sequence 2 is an 870-residue K-12 PepN/b0932/JW0915 reference with protein-level evidence, taxon 83333 and proteome UP000000625. It cites W3110 genomic and E. coli structural studies but not Golich 2006. The full historical construct was not independently sequence-authenticated. Initiator-methionine processing, current localization, inferred E298/Y381 roles and multi-gene disruption phenotypes are not transferred into exact experimental causal claims.
- The older thesis argues against a zinc metalloenzyme from preparation-dependent metal results and proposes cysteine/iron interpretations; later crystallographic abstracts report bound zinc. These observations are retained without adopting the older atomic hypothesis or inferring zinc activation, iron necessity, a catalytic cysteine, residue necessity or an obligatory monomer. Added-zinc inhibition is distinct from the structural cofactor observation.
- GO:0016285 is a broad molecular function, with EC 3.4.11.2 narrower and EC 3.4.11.14 exact. IPR012779 is a taxon-agnostic PepN family with similar but not identical member functions. The IUBMB membrane class and mammalian examples do not establish bacterial membrane localization, an exact cellular-phenotype xref, or alanine preference for every homolog. Addlagatta 2008 bound-amino-acid structures are not new reporter-turnover measurements.
- Native PubChem:150936 and ChEBI:16977, CHEBI:17064 and CHEBI:15377 define neutral net hydrolysis bookkeeping. The reporter is L-alpha-alanyl para-nitroanilide, distinct from the beta-alanine isomer, protonated form and hydrochloride salt. The bounded ignored-inclusive locked-ChEBI search returned only beta-alanine matches for the selected patterns; this is not proof of universal ontology absence. Water consumption and free L-alanine are chemical interpretations, while aromatic reporter release was monitored spectrophotometrically. No dominant assay-pH speciation, proton flux, exact reagent lot or diagnostic-kit reporter equivalence is established.
- The native Amygdalobacter article and complete Table 3 identify alanine positivity under API Rapid 32A, not API ZYM, for both A. indicium isolates, both A. nucleatus isolates and the F. sanguinis comparator. Biochemical testing was in duplicate. Panel-specific incubation, threshold and exact reporter chemistry are not supplied. The table spelling KA000274 differs from KA00274 in the main text. The assay does not identify a causal PepN allele or establish species-wide prevalence, secretion, natural growth or clinical causality. Original PDF/figure pixels, supplements and raw genomes were not inspected.
- Thirteen selected native objects and fourteen short evidence occurrences verify locally. Ten new registrations and three reverified originals remain pending Drive publication. The local PDF text extraction has a retained parent hash and is not counted as a separate original source object. Failed catalog retrievals do not prove remote absence, and the original water retrieval time remains unknown.
- Fresh cohort Valency and Tavily probes returned budget errors. Context7 was not retried for unchanged APIs; its retained failed probe is historical. Web discovery, native public sources, the maintained LBNL legal-access ladder and the configured literature CLI supplied the bounded evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T112057Z-alanine-arylamidase-pepn-reporter-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Alanine arylamidase: representative PepN reporter hydrolysis'
started_at: '2026-12-13T10:27:20Z'
finished_at: '2026-12-13T11:20:57Z'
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
summary: Assess the directly assayed recombinant PepN alanyl-reporter reaction, measured
  aromatic reporter release, chemically inferred net water/free-alanine balance and
  corrected diagnostic-panel attribution. Preserve historical construct and source-representation
  limits.
source:
  git_revision: 3f0c4eae626a73e9d9e6b5535a487242f781009f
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
    sha256: 39b01239b9dad9e260f77bdae37972d598c84952b274e2251df784e5d379b899
    role: context
  - path: app/discussions/data.js
    sha256: 400a244adb02d1c3cddeb114ff7ba71bc0fe86fd4eb0452dbce60612c55648e5
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/alanine_arylamidase_activity.yaml
    sha256: ec8cbc50c765f3e6c3cca346040c515b4d614f468b13aef6a128e52a2cf25308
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
  - path: history/records/alanine_arylamidase_activity/2026-12-13T105937Z-codex-78ade4.yaml
    sha256: 43c54b5441879a1774278f4d0de11f176db2cd1bd6f1dfed5af941837c5a4b6d
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 1527b7b0794e4b1593411fe2756d86ac981d4f76400a0308fa5dbff1f0bbd61f
    role: context
  - path: pages/category/physiology.html
    sha256: 83d39fd755dbc6a04c2c8de098a751e9d3683b8891d3e65224204e4b0ba74a6e
    role: context
  - path: pages/data/traits.json
    sha256: a21f1afd529289cce179dd0a82c724c260c50de5121e5695c5962333a3e6cfa2
    role: context
  - path: pages/traits/physiology/alanine_arylamidase_activity.html
    sha256: bfee7f5a88095cfbb3cee95a6f90d483202aa63a4b96279e412270998234ed68
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 9d9595496aecc40b97c99e6d17d956e4204fac0f93882ad695fa6087998cd73e
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 0566b7c91d0b861caad44e4dc766e0cebc3e79dc9adc758515da8352407d2b4f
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
    sha256: 204e15e9f494cc564564f7150cb23fc563e0e615d0111d3f8e4435358087fceb
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f72cc2487febf72ab6ad01d72e4b85efb8610b8297b64c7f3ba3dbf95e710f7b
    role: context
  - path: research/alanine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 4245e1fd07655435ab3b1ed0fa9d9807e726add8f5bd54038d8dfef95ffbb7c2
    role: context
  - path: research/alanine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 8553671f8e06ac3f89b40adcaa23c579bd49a2d866a8c4b4495470e8a9a1d3fb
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
- target_id: traitmech:000161
  path: data/traits/physiology/alanine_arylamidase_activity.yaml
  label: alanine arylamidase activity
  kind: maintained
  ownership_note: Guarded curation and append-only history; the same cellular phenotype
    is clarified to arylamide capacity. Identifier, hierarchy, synonyms and PROPOSED
    disposition retained.
scope:
  description: Complete maintained record, all seven nodes and six edges, versioned
    protein reference, canonical examples, discussions, history and affected products.
    Experimental support comes from the selected dissertation chapter, native primary
    abstracts and native diagnostic full text.
  selection: One microbial enzyme-activity record; the graph is bounded to the directly
    characterized alanyl reporter branch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000161
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Original full journal papers for Golich2006, Ito2006 and Addlagatta2008;
      other dissertation chapters; Amygdalobacter PDF/figure pixels and supplements;
      raw assays, full historical construct sequence and structural coordinates.
  - target: Unestablished physiology and detailed mechanism
    reason: Native K-12 diagnostic positivity, the causal enzyme in Amygdalobacter,
      universal substrate preference, atomic catalytic requirements, metal activation,
      obligatory oligomer, secretion, nutrient uptake and growth benefit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000161
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000161
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000161
  command: uv run --offline python .temp/causal-20261210/inspect_ala_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; clarified definition indexes, unrelated
    protein uses, mapping owners and ontology lock are preserved.
  target_ids:
  - traitmech:000161
  command: uv run --offline python .temp/causal-20261210/verify_ala_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Thirteen native objects, one linked local PDF text extraction and fourteen
    exact evidence occurrences verify locally; publication remains pending.
  target_ids:
  - traitmech:000161
  command: uv run --offline python .temp/causal-20261210/verify_ala_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000161
  command: uv run --offline python .temp/causal-20261210/check_ala_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current P04825 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000161
  command: uv run --offline python .temp/causal-20261210/run_ala_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1074/jbc.m605203200
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16885166&retmode=xml
  accessed_at: '2026-12-13T10:29:53.376313Z'
  support: supports
  summary: Complete native indexed title, abstract, journal, authors, identifiers,
    publication types and PDB accession metadata inspected. This is not the original
    full paper or an alanyl-reporter assay table.
  snapshot_sha256: 09b4dd679dfb7e847fea036de535c0a114007bdcc975c8958afe8825dd05932f
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1016/j.pep.2005.11.012
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16380266&retmode=xml
  accessed_at: '2026-12-13T10:34:17.822861Z'
  support: supports
  summary: Complete native indexed identity, abstract, journal, authors, publication
    types and identifier list inspected; no full-paper Methods, figures or tables.
  snapshot_sha256: b728e04d2662d6f71298f5ed9ca82fe9a6d67f5d81f29e0dc7ce692f2f10ada9
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1021/bi7022333
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=18416562&retmode=xml
  accessed_at: '2026-12-13T10:34:18.183226Z'
  support: supports
  summary: Complete native indexed identity, abstract, journal, authors, publication
    types and identifier list inspected; no full-paper Methods, figures or tables.
  snapshot_sha256: 8b19aaf40a7a2ca0797048c63df10029f0af2d593771aa33d8520588d1d4289c
- evidence_id: source-4
  kind: primary_source
  reference: source:ohiolink:miami1143229893-pdf
  locator: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=miami1143229893&disposition=inline
  accessed_at: '2026-12-13T10:40:02.587680Z'
  support: supports
  summary: Native 119-page dissertation PDF. Front matter and complete chapter 3 (PDF
    pages 57–70; printed 43–56) read in extracted text, including Methods, Results,
    Discussion, references, Table 1 and Figure 1 caption. Original PDF page pixels
    inspected for pages 1, 3, 59, 60, 62, 64, 69 and 70. Other chapters remain unassessed.
    The title page dates the dissertation 2005; its PDF metadata is dated 2006.
  snapshot_sha256: fb2c15902416ad910694a6481c1cd5ddacf9086605f54a504e9b7ac1f4ac3a2f
- evidence_id: source-5
  kind: database
  reference: source:uniprot:P04825-json
  locator: https://rest.uniprot.org/uniprotkb/P04825.json
  accessed_at: '2026-12-13T10:41:25.884097Z'
  support: context_only
  summary: Native identity, version, taxon, protein/gene names, sequence length and
    mass, complete reference list, function/catalysis/cofactor/localization/disruption
    comments, non-secondary-structure features and relevant proteome/InterPro/EMBL/RefSeq/PDB
    cross-references inspected. No raw genomic sequence, structure coordinates or
    unselected cited papers were assessed.
  snapshot_sha256: 2835dc196836bae24427fa5f2e5c13ed055dfa2712f9e7668c987b4c889cfba9
- evidence_id: source-6
  kind: database
  reference: source:interpro:IPR012779-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR012779/
  accessed_at: '2026-12-13T10:41:26.262725Z'
  support: context_only
  summary: Complete native family metadata, hierarchy, member signatures, description
    paragraphs, literature metadata and representative-structure identity inspected;
    no structural coordinates or cited papers read through this source.
  snapshot_sha256: 618e8f2177d3ba687e51655ed4743a8312f47ad90ee54604bccbcbbba58eeb6e
- evidence_id: source-7
  kind: database
  reference: source:iubmb:EC3_4_11_2-html
  locator: https://iubmb.qmul.ac.uk/enzyme/EC3/4/11/2.html
  accessed_at: '2026-12-13T10:41:26.626626Z'
  support: context_only
  summary: Complete native HTML entry including accepted/alternative names, reaction,
    comments, history and five mammalian primary-reference listings inspected; listed
    primary papers remain uninspected.
  snapshot_sha256: fd9992caedb666210e4ec6391c7218930d3082ea9c392b244125f1e752d740f0
- evidence_id: source-8
  kind: database
  reference: source:pubchem:CID150936-properties-json
  locator: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/150936/property/MolecularFormula,IUPACName,InChI,InChIKey,Charge/JSON
  accessed_at: '2026-12-13T10:48:58.666735Z'
  support: context_only
  summary: Complete native exact chemical identity, neutral formula and charge, stereochemical
    InChI/name and available synonyms inspected; unselected linked sources were not
    assessed. Public provenance retains CID and format; property selection is encoded
    in the original URL path.
  snapshot_sha256: 036cfab83be599e5c1b9c53062a19e877e0052885b5dfe053e9794f8369b6e55
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI:16977-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16977
  accessed_at: '2026-12-13T10:48:59.019442Z'
  support: context_only
  summary: Complete native exact chemical identity, neutral formula and charge, stereochemical
    InChI/name and available synonyms inspected; unselected linked sources were not
    assessed.
  snapshot_sha256: 9299609845ce734a3d6d01946a5370f5da3b7cde9143de81ecf95f670cab9b14
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1099/ijsem.0.006017
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML
  accessed_at: '2026-12-13T10:51:20.647368Z'
  support: supports
  summary: Native article identity and permissions, main text, biochemical methods,
    complete Table 3 including panel headings and all five columns, and both species
    descriptions inspected. Other main-table text and figure captions were read; original
    PDF/figure pixels, supplementary files, raw assays and genomes were not assessed.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: source-11
  kind: database
  reference: source:ols:GO:0016285-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016285
  accessed_at: '2026-12-13T10:47:00.571079Z'
  support: context_only
  summary: Native active identity, label, definition and formula/charge/structure
    or molecular-function namespace and enzyme-match annotations rechecked for alanine
    reporter hydrolysis.
  snapshot_sha256: 83e99a9afe223809d27756f9bd2fe39a00c0207e773a73225175188a61dc0379
- evidence_id: source-12
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T10:47:00.571079Z'
  support: context_only
  summary: Native active identity, label, definition and formula/charge/structure
    or molecular-function namespace and enzyme-match annotations rechecked for alanine
    reporter hydrolysis.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI:17064-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17064
  accessed_at: '2026-12-13T10:47:00.571079Z'
  support: context_only
  summary: Native active identity, label, definition and formula/charge/structure
    or molecular-function namespace and enzyme-match annotations rechecked for alanine
    reporter hydrolysis.
  snapshot_sha256: 81a91307e2ec25be14d8068188d5d630f7900de3accdec6027eecd56a35ad50a
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular reporter capacity versus broad enzyme class
  outcome: supported
  summary: The clarified definition uses direct microbial L-alanine-p-nitroanilide
    turnover rather than assuming alanine preference from enzyme nomenclature. GO:0016285
    is a molecular function with EC 3.4.11.2 narrower and EC 3.4.11.14 exact. The
    IUBMB membrane name and mammalian prototype do not establish bacterial localization
    or an equivalent organism-level class. The ontology-xref discussion remains open.
  target_ids:
  - traitmech:000161
  evidence_ids:
  - source-2
  - source-11
  - source-7
- assessment_id: protein
  area: graph
  topic: Representative PepN family and versioned reference
  outcome: supported
  summary: Edge 0 uses direct purified recombinant E. coli PepN activity. Native reviewed
    P04825 entry 218/sequence 2 is an 870-residue K-12 reference, taxon 83333, UP000000625.
    It links W3110 genomic and E. coli structural studies but not Golich 2006. The
    separate dissertation identifies W3110 donor DNA and BL21(DE3) expression; the
    full historical allele is unverified. IPR012779 family membership is taxon-agnostic
    and does not establish every homolog’s reporter specificity.
  target_ids:
  - traitmech:000161
  evidence_ids:
  - source-2
  - source-4
  - source-5
  - source-6
- assessment_id: assay
  area: evidence
  topic: Direct reporter kinetics and preparation controls
  outcome: supported
  summary: The native journal abstract reports kcat 354 +/- 11 per second and Km 376
    +/- 39 micromolar. Dissertation chapter 3 supplies 37 C, 50 mM Tris-HCl pH 8.5,
    1–10 nM enzyme, 50 micromolar–1 mM substrate and 404 nm detection. Errors are
    fitting errors. Empty-vector BL21 fractions had less than 1% of recombinant-fraction
    activity; the tested DH5alpha delta-pepN fractions had none. These distinct preparation
    controls support attribution but do not prove universal gene necessity. Purification-specific
    activity and kcat normalization remain separate.
  target_ids:
  - traitmech:000161
  evidence_ids:
  - source-2
  - source-4
- assessment_id: chemistry
  area: graph
  topic: Exact reporter and balanced inferred net reaction
  outcome: supported
  summary: Edges 1–4 connect neutral PubChem:150936 and water to free L-alanine CHEBI:16977
    and 4-nitroaniline CHEBI:17064. Native structures balance C9H13N3O4 and zero net
    charge on both sides. The reported assay monitors aromatic reporter release; free
    alanine and water consumption are chemical interpretations. The L-alpha-alanyl
    reporter is distinct from beta-alanine, a protonated form and hydrochloride salt.
    No dominant assay-pH species, proton flux or exact kit formulation is inferred.
  target_ids:
  - traitmech:000161
  evidence_ids:
  - source-2
  - source-4
  - source-8
  - source-9
  - source-13
  - source-12
- assessment_id: metal-boundaries
  area: evidence
  topic: Preparation effects and later structure remain distinct
  outcome: supported
  summary: The older thesis metal interpretation is not exported as an atomic mechanism.
    Its added-zinc inhibition and residual activity after chelation do not settle
    catalytic metal identity. Ito 2006 reports a zinc-containing structure; Addlagatta
    2008 bound-amino-acid structures provide recognition context without a new reporter
    assay in the abstract. Current inferred residue annotations are not mutational
    necessity. No metal-activation or cysteine-catalysis edge is added.
  target_ids:
  - traitmech:000161
  evidence_ids:
  - source-4
  - source-1
  - source-3
  - source-5
- assessment_id: phenotype
  area: graph
  topic: Representative expressed-enzyme capacity and exact diagnostic panel
  outcome: supported
  summary: Edge 5 connects produced active recombinant PepN to the reporter-capacity
    phenotype, with the purified-assay limitation explicit. Native Amygdalobacter
    Table 3 puts alanine arylamidase under API Rapid 32A, correcting the old API ZYM
    attribution. Both A. indicium isolates, both A. nucleatus isolates and F. sanguinis
    CCUG47711 were positive, with duplicate biochemical testing. The article does
    not identify their causal enzyme or exact reporter. Panel-specific incubation
    and detection thresholds remain unknown.
  target_ids:
  - traitmech:000161
  evidence_ids:
  - source-2
  - source-4
  - source-10
- assessment_id: source-scope
  area: completeness
  topic: Selected primary representations support the bounded branch
  outcome: supported
  summary: The original Golich dissertation is dated 2005 on its title page; complete
    chapter 3 and front matter were read in extracted text, and original pages 1,
    3, 59, 60, 62, 64, 69, 70 were viewed. It is not treated as byte-equivalent to
    the unavailable 2006 journal paper. Three native primary abstracts were inspected
    completely. Native Amygdalobacter full text, assay Methods and complete Table
    3 were inspected; PDF/figure pixels and supplements were not. The modeled reaction
    does not rely on those excluded materials for an atomic or native-growth claim.
  target_ids:
  - traitmech:000161
  evidence_ids:
  - source-4
  - source-2
  - source-1
  - source-3
  - source-10
- assessment_id: provenance
  area: provenance
  topic: Verified originals and exact-source validation
  outcome: supported
  summary: Thirteen native selected objects, one linked local PDF text extraction
    and fourteen exact short evidence occurrences verify locally. Ten new registrations
    and three reuses remain pending Drive publication; failed retrievals do not prove
    remote absence. Guarded writer/history, maintained regeneration, focused live
    protein audit and exact-source full QC passed. Fresh cohort Tavily and Valency
    probes failed with budget errors; Context7 was not retried for unchanged APIs.
    No paid call, independent sign-off or status promotion occurred.
  target_ids:
  - traitmech:000161
  evidence_ids:
  - source-4
  - source-5
  - source-10
  - source-12
findings: []
actions: []
links:
- research/alanine_arylamidase_activity-causal-sources-2026-12-13.json
- research/alanine_arylamidase_activity-causal-research-2026-12-13.md
- history/records/alanine_arylamidase_activity/2026-12-13T105937Z-codex-78ade4.yaml
limitations:
- Author self-review only; no independent or human scientific sign-off, paid research,
  status promotion, PR, merge or outbound message.
- Golich 2006, Ito 2006 and Addlagatta 2008 were inspected as complete native PubMed
  abstracts and identity metadata. Their original journal full texts remained unavailable
  after bounded legal-access attempts; the Ito publisher PDF returned HTTP 403 and
  the other access ladders did not acquire a usable full text. The Golich Elsevier
  path reported an unset API key. No library configuration, credentials, pins, timeout
  or allowlist was changed.
- The native Golich dissertation has title-page year 2005 and PDF metadata dated 2006.
  Chapter 3 identifies the accepted 2006 journal paper but is a distinct primary source,
  not a verified copy of its journal version. Front matter and complete chapter 3,
  PDF 57–70, were read in local extracted text; original PDF pages 1, 3, 59, 60, 62,
  64, 69, 70 were visually inspected. Other chapters, supplements and raw experimental
  records remain outside scope.
- The dissertation identifies W3110 donor pepN, pET26b and BL21(DE3) expression. Assays
  used 1–10 nM purified enzyme and 50 micromolar–1 mM L-alanine-p-nitroanilide at
  37 C in 50 mM Tris-HCl pH 8.5. Reporter release was followed at 404 nm with epsilon
  10,700 per molar per cm. kcat 354 +/- 11 per second and Km 376 +/- 39 micromolar
  have fitting errors, not replicate SD or SEM. Purification-specific activity and
  kcat are separate reported endpoints; their normalization was not reconciled by
  assumption.
- The tested delta-pepN fractions and empty-vector BL21 fractions are preparation
  controls in distinct backgrounds. They support attribution of the purified reporter
  activity but do not establish universal PepN necessity, native W3110 API positivity
  or a natural nutrient-growth role.
- Current reviewed P04825 entry 218/sequence 2 is an 870-residue K-12 PepN/b0932/JW0915
  reference with protein-level evidence, taxon 83333 and proteome UP000000625. It
  cites W3110 genomic and E. coli structural studies but not Golich 2006. The full
  historical construct was not independently sequence-authenticated. Initiator-methionine
  processing, current localization, inferred E298/Y381 roles and multi-gene disruption
  phenotypes are not transferred into exact experimental causal claims.
- The older thesis argues against a zinc metalloenzyme from preparation-dependent
  metal results and proposes cysteine/iron interpretations; later crystallographic
  abstracts report bound zinc. These observations are retained without adopting the
  older atomic hypothesis or inferring zinc activation, iron necessity, a catalytic
  cysteine, residue necessity or an obligatory monomer. Added-zinc inhibition is distinct
  from the structural cofactor observation.
- GO:0016285 is a broad molecular function, with EC 3.4.11.2 narrower and EC 3.4.11.14
  exact. IPR012779 is a taxon-agnostic PepN family with similar but not identical
  member functions. The IUBMB membrane class and mammalian examples do not establish
  bacterial membrane localization, an exact cellular-phenotype xref, or alanine preference
  for every homolog. Addlagatta 2008 bound-amino-acid structures are not new reporter-turnover
  measurements.
- Native PubChem:150936 and ChEBI:16977, CHEBI:17064 and CHEBI:15377 define neutral
  net hydrolysis bookkeeping. The reporter is L-alpha-alanyl para-nitroanilide, distinct
  from the beta-alanine isomer, protonated form and hydrochloride salt. The bounded
  ignored-inclusive locked-ChEBI search returned only beta-alanine matches for the
  selected patterns; this is not proof of universal ontology absence. Water consumption
  and free L-alanine are chemical interpretations, while aromatic reporter release
  was monitored spectrophotometrically. No dominant assay-pH speciation, proton flux,
  exact reagent lot or diagnostic-kit reporter equivalence is established.
- The native Amygdalobacter article and complete Table 3 identify alanine positivity
  under API Rapid 32A, not API ZYM, for both A. indicium isolates, both A. nucleatus
  isolates and the F. sanguinis comparator. Biochemical testing was in duplicate.
  Panel-specific incubation, threshold and exact reporter chemistry are not supplied.
  The table spelling KA000274 differs from KA00274 in the main text. The assay does
  not identify a causal PepN allele or establish species-wide prevalence, secretion,
  natural growth or clinical causality. Original PDF/figure pixels, supplements and
  raw genomes were not inspected.
- Thirteen selected native objects and fourteen short evidence occurrences verify
  locally. Ten new registrations and three reverified originals remain pending Drive
  publication. The local PDF text extraction has a retained parent hash and is not
  counted as a separate original source object. Failed catalog retrievals do not prove
  remote absence, and the original water retrieval time remains unknown.
- Fresh cohort Valency and Tavily probes returned budget errors. Context7 was not
  retried for unchanged APIs; its retained failed probe is historical. Web discovery,
  native public sources, the maintained LBNL legal-access ladder and the configured
  literature CLI supplied the bounded evidence.
tags:
- microbiology
- alanine-arylamidase
- pepn
- reporter-hydrolysis
```
