# Gelatinase: GelE hydrolysis, maturation and regulation

- Review: 20261213T071303Z-gelatinase-hydrolysis-maturation-regulation
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T06:14:11Z
- Finished UTC: 2026-12-13T07:13:03Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess representative microbial GelE hydrolysis, broad fragment products, proteolytic maturation and quorum-dependent production. Retain residual mutant activity, corrected strain labels, the FsrD precursor model, source representations and historical protein limits.

## Scope And Provenance

Complete record, all eight nodes and seven edges, definition, sources, current protein example, canonical example, discussions, history and affected products.

Selection: One microbial enzyme-activity record; no whole-family or corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 92142e27ac1db3d0008d6a8ec2274aa487394fe5.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000136 | data/traits/physiology/gelatinase_activity.yaml | maintained | gelatinase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000136 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000136 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000136 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000136 | Rendered scientific fields agree; unchanged definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | traitmech:000136 | Eighteen objects, including two derived text extractions, and thirteen exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000136 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000136 | Current Q833V7 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular production phenotype and separate molecular function

identity: supported. Targets: traitmech:000136.

Primary microbial evidence supports the retained enzyme-production definition. GO:0004222 supplies a molecular-function node, while GO:0016485 and GO:0009372 identify processes. None is promoted to an equivalent organism-level xref. The existing external-xref gap and PROPOSED disposition remain unchanged.

### Representative M4 enzyme and versioned V583 reference

graph: supported. Targets: traitmech:000136.

Edge 0 links the broad M4 family to endopeptidase activity using the primary GelE classification. Native InterPro identity is used without its unchecked generated paragraph. Q833V7 entry 110/sequence 1 is a reviewed 510-residue V583 reference, taxon 226185, proteome UP000001415. Current chain start 193 and mature-to-precursor residue mapping differ from the historical paper numbering; current chain endpoint does not encode C-terminal trimming. Older OG1-10, GM, H81 and other stocks are not authenticated as this sequence.

### Gelatin hydrolysis and heterogeneous fragments

graph: supported. Targets: traitmech:000136.

Edges 1–3 distinguish directly assayed gelatin from inferred net water and a broad polypeptide-product class. The native 1989 abstract supports gelatin activity. Selected historical text describes Figure 4C product separation with sizes resembling Azocoll, including large fragments; original figure pixels and exact distributions were not inspected. Shorter fragments are not excluded. Insulin sequences and combined aminopeptidase product termini are separate experiments. No fixed mixture stoichiometry or measured water consumption is claimed.

### Proteolytic processing improves enzyme activity

graph: supported. Targets: traitmech:000136.

Edge 4 uses the full 2007 paper to describe maturation and full azocoll activity. Q306P retains substantial activity, approximately 25–30% below wild type. E137Q and tagged truncations are distinct constructs. D304/I305 is a proposed cleavage site, and the current precursor numbering is explicitly translated. Trans-processing and other proteases are not excluded. Unacquired supplementary panels are not treated as inspected experiments. Autolysis and biofilm effects are not generalized to gelatin cleavage.

### Fsr-dependent production rather than direct enzyme activation

graph: supported. Targets: traitmech:000136.

Edge 5 links quorum sensing to the cellular production phenotype. The 2001 abstract supports GBAP-dependent transcription and nonresponsive fsrA/fsrC insertion mutants. The complete 2011 paper directly supports FsrC-to-FsrA phosphotransfer, promoter binding and footprinting; phosphorylation enhances binding, and soluble truncated FsrC behavior does not establish native sensor pheromone independence. Cellular transcriptional necessity partly relies on earlier cited work. The 2006 abstract revises the precursor to independently translated FsrD processed by FsrB-prime. Exact native ligand binding, export and complete insertion controls remain outside scope.

### Corrected strain labels and experimental phenotype boundary

evidence: supported. Targets: traitmech:000136.

Edge 6 and the species example distinguish enzyme-producing from nonproducing isolates. Native abstract evidence distinguishes polar disruption, gelE deletion and complementation. The published correction identifies TX5440 and TX5442 as GelE-negative. T84 monolayer translocation is an in-vitro endpoint; the selected human isolates do not establish prevalence or universal clinical invasion. The V583 gene source and Fsr-independent FA2-2 expression host remain distinct from OG1-10 substrate and OG1S-P pheromone preparations.

### Original papers, derived extractions and corrected models

completeness: supported. Targets: traitmech:000136.

The 2007 and 2011 papers were read fully with all pages rendered. The 1989 product text and publisher correction are explicit derived extractions, with original PDF/HTML access failures retained. The 2001, 2006 and 2005 main-paper evidence is abstract-level. Source inconsistencies and numbering limits are documented rather than reconciled by assumption. No detailed metal geometry, universal growth-phase rule, native growth benefit or generic host-invasion edge is added.

### Guarded curation and verified source representations

provenance: supported. Targets: traitmech:000136.

Eighteen source objects comprise sixteen native originals and two derived text extractions; thirteen exact evidence occurrences verify locally. Reused water was not reimported. Library publication remains pending and original water/correction-web retrieval times remain unknown. Guarded writer/history, maintained products, focused live protein audit and exact source-commit QC passed. Fresh CBORG Tavily/Valency probes failed with budget errors; the historical Context7 result is not a fresh availability test. No paid call, independent sign-off or status promotion is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/jb.01311-07; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17921295+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native PMID-selected metadata, abstract, identifiers, authors, journal/pages, indexing, grants and access flags read. DOI 10.1128/jb.01311-07, PMID 17921295 and PMC2168621 identify the 2007 maturation study; original Methods, figures and full sequence remain unassessed. |
| source-2 | doi:10.1128/jb.01311-07; https://sedici.unlp.edu.ar/bitstream/handle/10915/83204/Full_activation_of_Enterococcus_faecalis_gelatinase_by_a_C-terminal_proteolytic_cleavage.1128_JB.01311-07.pdf?isAllowed=y&amp;sequence=1 | supports | All nine acquired PDF pages, full extracted text, Tables 1–2, Figures 1–7 and their captions, Methods, Results, Discussion, acknowledgments and all references inspected. Repository PDF has a 2019 OCR layer and a 2019 download watermark over the 2007 paper. Original acquired bytes and nine rendered images are preserved. Supplementary Table S1 and Figures S1–S4, raw spectra and underlying sequence files are unacquired. |
| source-3 | pmid:2536744; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A2536744+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native PMID-selected metadata, abstract, authors, citation/pages, indexing, grants and access flags read. PMID 2536744 and DOI 10.1016/s0021-9258(18)94069-x identify the 1989 substrate study; full Methods, source figures and assay products remain uninspected. |
| source-4 | source:web:makinen1989-gelatinase-text-extract; https://www.academia.edu/103345579/Purification_and_Substrate_Specificity_of_a_Strongly_Hydrophobic_Extracellular_Metalloendopeptidase_Gelatinase_from_Streptococcus_faecalis_Strain_0G1_10_ | supports | Selected returned primary-paper text windows containing title/authors/journal/pages, abstract, strain/culture context, purification and substrate results, Figure 4 caption, active-site chemical-modification results and Discussion were read. The source is a derived extraction of an Academia-hosted paper with OCR errors and interleaved columns. Original PDF bytes, page images, all Methods, complete references and underlying chromatograms were not inspected. Web open selected returned text windows at requested positions 0,66,108,43,95; original responses preserved verbatim. Initial discovery preceded this custom-artifact lookup; the DOI PDF catalog lookup and maintained institutional access attempt preceded the initial discovery. |
| source-5 | source:uniprot:Q833V7-json; https://rest.uniprot.org/uniprotkb/Q833V7.json | context_only | Native identity, status and versions, recommended/alternative names, gene/locus, organism lineage, protein evidence, every comment, all nine citations and strain contexts, all features and conflicts, complete sequence, and selected EMBL/GO/InterPro/Pfam/Proteomes/PDB cross-reference classes inspected. Other cross-reference classes are not treated as experimentally authenticated identity. |
| source-6 | doi:10.1128/jb.01522-10; https://sedici.unlp.edu.ar/bitstream/handle/10915/84210/Documento_completo.1128_JB.01522-10.pdf?isAllowed=y&amp;sequence=1 | supports | All six acquired PDF pages and rendered images, complete extracted main text, Tables 1–2, Figures 1–4, captions, Methods, Results, Discussion and references inspected. The repository PDF has a 2019 conversion timestamp and download watermark over the 2011 paper; original bytes preserved. |
| source-7 | doi:10.1128/jb.01522-10; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjb.01522-10&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native citation, abstract, identifiers, author and journal information, grants, indexing and access flags read; independently acquired original PDF assessed separately. |
| source-8 | source:interpro:IPR050728-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050728/ | context_only | Complete native response inspected: accession/type/name/hierarchy, member database, description provenance, cross references, counters, representative structure and null literature/GO fields. |
| source-9 | doi:10.1046/j.1365-2958.2001.02486.x; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1046%2Fj.1365-2958.2001.02486.x&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native citation and abstract, identifiers, authors, journal/pages, indexing and access metadata read. Original main-paper Methods, figures and raw sequences not acquired in this representation. |
| source-10 | pmid:16980448; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A16980448+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native citation and abstract, identifiers, authors, journal/pages, indexing and access metadata read. Original main-paper Methods, figures and raw sequences not acquired in this representation. |
| source-11 | source:ols:GO0004222-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0004222 | context_only | Native term identity, defining ontology, active state, definition, namespace, synonym scopes, definition citations and broad reaction cross-reference classes inspected. Individual linked Reactome experiments were not reviewed. |
| source-12 | source:ols:CHEBI15841-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_15841 | context_only | Complete native term response inspected: active identity, definition, synonym scopes, cross references, alternatives where present and ontology links. Linked publications and individual branded formulations not assessed. |
| source-13 | source:ols:CHEBI5291-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_5291 | context_only | Complete native term response inspected: active identity, definition, synonym scopes, cross references, alternatives where present and ontology links. Linked publications and individual branded formulations not assessed. |
| source-14 | doi:10.1128/iai.73.3.1606-1612.2005; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fiai.73.3.1606-1612.2005&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native citation, abstract, authors, journal/pages, indexing, access flags and linked erratum notice read. The separate publisher correction was assessed; original main-paper figures and complete Methods were not acquired. |
| source-15 | source:web:zeng2005erratum-text-extract; https://journals.asm.org/doi/10.1128/iai.73.10.7074.2005 | supports | Successful captured publisher-page text read, including full correction sentence, title/authors, DOI, date, volume/page and copyright. Original HTML fetch and later web retry failed; the earlier successful extraction is preserved. Exact original web retrieval time is unknown; the local capture and artifact-creation timestamps are distinct. The original acquisition descriptor false pending flag applied only to local artifact creation and is replaced with null for the unknown original web access state. |
| source-16 | source:ols:GO0016485-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0016485 | context_only | Complete native term response inspected, including active identity, biological-process namespace, definition, synonyms, alternative identifiers and displayed cross-reference descriptions. Linked publications and pathways were not read as evidence for the GelE mechanism. |
| source-17 | source:ols:GO0009372-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0009372 | context_only | Complete native term response inspected, including active identity, biological-process namespace, definition, synonyms, alternative identifiers and displayed cross-reference descriptions. Linked publications and pathways were not read as evidence for the GelE mechanism. |
| source-18 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water identity, label, definition, formula, charge and standard InChI read. Original acquisition timestamp and catalog provenance retained. |

## Limits And Additional Notes

- Author self-review, with no independent or human scientific sign-off, paid research or mapping-status promotion.
- The 2007 maturation paper and 2011 FsrA paper were read in full and all PDF pages rendered. Unacquired 2007 supplements remain outside scope. PDF repository conversions and download dates are not publication dates or redistribution permissions.
- The 1989 product evidence is a selected web text extraction with interleaved OCR columns. Original PDF bytes, figure pixels, complete Methods and underlying chromatograms were not acquired. Native abstract metadata independently confirms paper identity and gelatin activity. No repaired OCR sentence is presented as a verbatim quote.
- Gelatin hydrolysis produces a heterogeneous mixture including large polypeptide fragments. The broad chemical class does not mean every product has ten or more residues. Insulin cleavage sequences, Azocoll endpoints and added-aminopeptidase products are distinct experiments. Water is inferred net hydrolytic chemistry; no fixed mixture stoichiometry or measured water consumption is claimed.
- The maturation experiment measures azocoll activity. Q306P retains substantial activity, approximately 25–30% below wild type, and is not an on/off switch. E137Q and tagged truncations are distinct constructs. The D304/I305 cleavage site is proposed; trans-processing and other proteases are not excluded. Autolysis and biofilm results are not generalized to the gelatin-cleavage endpoint.
- The FsrA paper directly supports phosphotransfer, promoter binding and footprinting. The soluble FsrC fragment starts at residue 192 and autophosphorylates without GBAP in vitro; this does not establish native sensor pheromone independence. Phosphorylation enhances FsrA binding, not an absolute requirement. Some cellular transcriptional necessity relies on earlier cited work.
- The 2001 and 2006 regulatory sources were assessed through native abstracts. GBAP-dependent production and transcription are distinct from direct purified-enzyme activation. The independently translated FsrD propeptide and FsrB-prime processing model supersede the older literal FsrB precursor assignment. Exact native receptor binding, export and full perturbation controls remain unassessed.
- The 2005 phenotype paper was assessed through its native abstract and a separate publisher correction text extraction. The correction changes TX5440 and TX5442 to GelE-negative. Original main-paper Methods and figures were not acquired. T84 monolayer translocation is an in-vitro endpoint, and twenty selected human isolates are not a prevalence sample or evidence of universal clinical invasion.
- Current reviewed Q833V7 entry 110/sequence 1 is a 510-residue V583 reference, taxon 226185, proteome UP000001415. It does not authenticate all historical stocks or constructs. Current mature-chain start 193 differs from the paper numbering; mature E137 and D304/I305/Q306 correspond to current E329 and D496/I497/Q498. Current chain endpoint 510 does not encode C-terminal trimming. Similarity-based catalytic annotations are not direct atomic measurements.
- InterPro IPR050728 supplies whole-family identity only. Its unchecked generated description is not scientific evidence. GO:0004222 is a molecular function, while GO:0016485 and GO:0009372 are biological processes; none is an equivalent organism-level trait xref. Gelatin and polypeptide are broad chemical classes.
- Eighteen source objects comprise sixteen native originals and two derived web text extractions. Thirteen exact evidence occurrences verify locally. Library publication remains pending, not shared. Failed gets and empty local catalog results do not establish remote absence. Reused water was not reimported. Original water and correction-web retrieval timestamps remain unknown; local artifact creation does not replace them.
- Native historical-paper PDF and correction HTML requests returned HTTP 403; correction metadata timed out. The maintained LBNL access ladder did not acquire the historical PDF. A successful earlier correction extraction is retained despite a later failed web retry. No author-request message was sent and no configured library pins, limits or allowlists were changed.
- Fresh CBORG Tavily and Valency attempts during this source acquisition returned budget errors. A historical Context7 failure is retained without a fresh availability claim. Web discovery, native public endpoints and the maintained institutional access ladder supplied the bounded evidence.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T071303Z-gelatinase-hydrolysis-maturation-regulation
kind: record
repository: culturebotai/TraitMech
title: 'Gelatinase: GelE hydrolysis, maturation and regulation'
started_at: '2026-12-13T06:14:11Z'
finished_at: '2026-12-13T07:13:03Z'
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
summary: Assess representative microbial GelE hydrolysis, broad fragment products,
  proteolytic maturation and quorum-dependent production. Retain residual mutant activity,
  corrected strain labels, the FsrD precursor model, source representations and historical
  protein limits.
source:
  git_revision: 92142e27ac1db3d0008d6a8ec2274aa487394fe5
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
    sha256: ef735b891f3c9aa3953a38181e5d4ea9bac0db9492b03f7a77a509bc6168330c
    role: context
  - path: app/dashboard/priority.json
    sha256: 4a4138a7607272d09f04e79e7d1bf7556b8ca9f79e1f17387120a77f579061b4
    role: context
  - path: app/discussions/data.js
    sha256: f00d5e0555b41197074b546d7621f58e0fbe162059a95effb830a421eccee0ce
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/gelatinase_activity.yaml
    sha256: 9203b9da712a5952b6f737989c1fe7a041d9edb3a1fa6e8f1745425011c1ae2a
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
  - path: history/records/gelatinase_activity/2026-12-13T065140Z-codex-fd5cf1.yaml
    sha256: 4c057993a8b31103fea3fcf7bc311eb5a2aaf5d3ef4e0ac2bdc9ec1698662b42
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 72c9c6c69ac78eed8ae8e3256be5080dee3a5d74b0beec2e54e61383a5f2bf73
    role: context
  - path: pages/category/physiology.html
    sha256: 8ae79bf7a9e42c369caf3708876bfba9f7fe81fceb23890ee703b87becd4548f
    role: context
  - path: pages/data/traits.json
    sha256: 32d8e39307b2322ba7856a97583e7c5fafe87f764b5a245ac1d95b7891eb0201
    role: context
  - path: pages/traits/physiology/gelatinase_activity.html
    sha256: 83f1db57e3223be053a6bf56884a398000f7076344f626801805ae6ba887afdf
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 72708375b3bd1160d463d90a902773dae5f46133e24c3156f95a285423834424
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 6739ef2a182b05e6db527def50d7d7160cd16e4ae8e65552dabfd25000c2b932
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 5493f1e2b4b478f083cff6fa4119daf5f324b305637fed46ac84ed3b21d4f6c5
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
    sha256: 4de5b51e975630bcb440a46ac5224fe4d8eade1e65c044115208aaa9f2bae844
    role: context
  - path: research/gelatinase_activity-causal-research-2026-12-13.md
    sha256: 6b67e0941f7c7f56a093609d6712f3ac561abfea6c12b26df332161f1bb0a0a9
    role: context
  - path: research/gelatinase_activity-causal-sources-2026-12-13.json
    sha256: aed0a6d8fe7636adf50b3ac1388e7f76d14225838ef218c468e262226eeae768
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
- target_id: traitmech:000136
  path: data/traits/physiology/gelatinase_activity.yaml
  label: gelatinase activity
  kind: maintained
  ownership_note: Guarded physiology-record curation with append-only history and
    maintained products. Identifier, definition, parent, synonyms, external-xref gap
    and PROPOSED disposition retained.
scope:
  description: Complete record, all eight nodes and seven edges, definition, sources,
    current protein example, canonical example, discussions, history and affected
    products.
  selection: One microbial enzyme-activity record; no whole-family or corpus completion
    claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000136
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected original material
    reason: Original 1989 PDF and chromatogram pixels, complete 2001/2006 Methods
      and figures, complete 2005 main paper, 2007 supplementary figures and raw experimental
      sequences.
  - target: Unestablished physiology and identity
    reason: Every historical full allele, universal gelatinase specificity or expression,
      native growth on gelatin, clinical invasion, universal biofilm effects and detailed
      metal geometry.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000136
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000136
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000136
  command: uv run --offline python .temp/causal-20261210/inspect_gelatinase_final.py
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
  - traitmech:000136
  command: uv run --offline python .temp/causal-20261210/verify_gelatinase_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Eighteen objects, including two derived text extractions, and thirteen
    exact evidence occurrences verify locally; publication remains pending.
  target_ids:
  - traitmech:000136
  command: uv run --offline python .temp/causal-20261210/verify_gelatinase_sources_v2.py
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
  - traitmech:000136
  command: uv run --offline python .temp/causal-20261210/check_gelatinase_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current Q833V7 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000136
  command: uv run --offline python .temp/causal-20261210/run_gelatinase_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/jb.01311-07
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17921295+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T06:16:46.972583Z'
  support: supports
  summary: Complete native PMID-selected metadata, abstract, identifiers, authors,
    journal/pages, indexing, grants and access flags read. DOI 10.1128/jb.01311-07,
    PMID 17921295 and PMC2168621 identify the 2007 maturation study; original Methods,
    figures and full sequence remain unassessed.
  snapshot_sha256: 6af3116f3d5dd872baa0aab79119ef20be74849464ac3a6cf71d3f5737321cc3
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/jb.01311-07
  locator: https://sedici.unlp.edu.ar/bitstream/handle/10915/83204/Full_activation_of_Enterococcus_faecalis_gelatinase_by_a_C-terminal_proteolytic_cleavage.1128_JB.01311-07.pdf?isAllowed=y&sequence=1
  accessed_at: '2026-12-13T06:21:07.546057Z'
  support: supports
  summary: All nine acquired PDF pages, full extracted text, Tables 1–2, Figures 1–7
    and their captions, Methods, Results, Discussion, acknowledgments and all references
    inspected. Repository PDF has a 2019 OCR layer and a 2019 download watermark over
    the 2007 paper. Original acquired bytes and nine rendered images are preserved.
    Supplementary Table S1 and Figures S1–S4, raw spectra and underlying sequence
    files are unacquired.
  snapshot_sha256: 99de6e8798916316f93098755b39ad7e0ee36b0fed4aae302f36f6d1d9c9123a
- evidence_id: source-3
  kind: primary_source
  reference: pmid:2536744
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A2536744+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T06:25:13.225399Z'
  support: supports
  summary: Complete native PMID-selected metadata, abstract, authors, citation/pages,
    indexing, grants and access flags read. PMID 2536744 and DOI 10.1016/s0021-9258(18)94069-x
    identify the 1989 substrate study; full Methods, source figures and assay products
    remain uninspected.
  snapshot_sha256: 9927b2a722c77b79f26261325c31671d1aea25c75cebc3a9ee3eaaa5d999eb5f
- evidence_id: source-4
  kind: primary_source
  reference: source:web:makinen1989-gelatinase-text-extract
  locator: https://www.academia.edu/103345579/Purification_and_Substrate_Specificity_of_a_Strongly_Hydrophobic_Extracellular_Metalloendopeptidase_Gelatinase_from_Streptococcus_faecalis_Strain_0G1_10_
  accessed_at: '2026-12-13T06:36:08.253266Z'
  support: supports
  summary: Selected returned primary-paper text windows containing title/authors/journal/pages,
    abstract, strain/culture context, purification and substrate results, Figure 4
    caption, active-site chemical-modification results and Discussion were read. The
    source is a derived extraction of an Academia-hosted paper with OCR errors and
    interleaved columns. Original PDF bytes, page images, all Methods, complete references
    and underlying chromatograms were not inspected. Web open selected returned text
    windows at requested positions 0,66,108,43,95; original responses preserved verbatim.
    Initial discovery preceded this custom-artifact lookup; the DOI PDF catalog lookup
    and maintained institutional access attempt preceded the initial discovery.
  snapshot_sha256: df1ec19bf2d03407eb83d44801b82e9b991f4cdad96cbd07471662d319a11565
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Q833V7-json
  locator: https://rest.uniprot.org/uniprotkb/Q833V7.json
  accessed_at: '2026-12-13T06:25:13.618839Z'
  support: context_only
  summary: Native identity, status and versions, recommended/alternative names, gene/locus,
    organism lineage, protein evidence, every comment, all nine citations and strain
    contexts, all features and conflicts, complete sequence, and selected EMBL/GO/InterPro/Pfam/Proteomes/PDB
    cross-reference classes inspected. Other cross-reference classes are not treated
    as experimentally authenticated identity.
  snapshot_sha256: 377ec24e2d713eddcbe02f0014ce17c5eaf768a6646d0fb5b8ac4275af02c855
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/jb.01522-10
  locator: https://sedici.unlp.edu.ar/bitstream/handle/10915/84210/Documento_completo.1128_JB.01522-10.pdf?isAllowed=y&sequence=1
  accessed_at: '2026-12-13T06:30:36.211599Z'
  support: supports
  summary: All six acquired PDF pages and rendered images, complete extracted main
    text, Tables 1–2, Figures 1–4, captions, Methods, Results, Discussion and references
    inspected. The repository PDF has a 2019 conversion timestamp and download watermark
    over the 2011 paper; original bytes preserved.
  snapshot_sha256: c12a8d0e10c241e05079f2cbee546bec1e7bcfcf5cd47e620dab2a0aeeea9378
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1128/jb.01522-10
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjb.01522-10&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T06:30:35.713904Z'
  support: supports
  summary: Complete native citation, abstract, identifiers, author and journal information,
    grants, indexing and access flags read; independently acquired original PDF assessed
    separately.
  snapshot_sha256: 80e84b55200d7f932240b5e6faf4597ac514e9ee3f90b3e4b22d0a2fc7612747
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR050728-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR050728/
  accessed_at: '2026-12-13T06:30:36.061434Z'
  support: context_only
  summary: 'Complete native response inspected: accession/type/name/hierarchy, member
    database, description provenance, cross references, counters, representative structure
    and null literature/GO fields.'
  snapshot_sha256: b5481101140e98ab35b17a16ccc11a44d1e206a33a21d6f15b33e00872238323
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1046/j.1365-2958.2001.02486.x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1046%2Fj.1365-2958.2001.02486.x&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T06:33:29.999495Z'
  support: supports
  summary: Complete native citation and abstract, identifiers, authors, journal/pages,
    indexing and access metadata read. Original main-paper Methods, figures and raw
    sequences not acquired in this representation.
  snapshot_sha256: ab879c6b7b922430b7bd76c9cb168be41aff7eb9f7750e5fea3ecedf6ad5746d
- evidence_id: source-10
  kind: primary_source
  reference: pmid:16980448
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A16980448+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T06:33:30.338192Z'
  support: supports
  summary: Complete native citation and abstract, identifiers, authors, journal/pages,
    indexing and access metadata read. Original main-paper Methods, figures and raw
    sequences not acquired in this representation.
  snapshot_sha256: d45da8c6f61f3357c1ccc3a9a90a619d13dbf50e9d117aaf5eb39cd9ca893abe
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0004222-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0004222
  accessed_at: '2026-12-13T06:33:30.654579Z'
  support: context_only
  summary: Native term identity, defining ontology, active state, definition, namespace,
    synonym scopes, definition citations and broad reaction cross-reference classes
    inspected. Individual linked Reactome experiments were not reviewed.
  snapshot_sha256: 7e736f08f1182bcbee1299495cc3f5549b350a597ec72b43026893138d7fb814
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI15841-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_15841
  accessed_at: '2026-12-13T06:38:31.606535Z'
  support: context_only
  summary: 'Complete native term response inspected: active identity, definition,
    synonym scopes, cross references, alternatives where present and ontology links.
    Linked publications and individual branded formulations not assessed.'
  snapshot_sha256: 5bb0b0425f283beec711f423c3030bbc5105fb9e48198ff79f892c0103e2d4e5
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI5291-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FCHEBI_5291
  accessed_at: '2026-12-13T06:45:06.329684Z'
  support: context_only
  summary: 'Complete native term response inspected: active identity, definition,
    synonym scopes, cross references, alternatives where present and ontology links.
    Linked publications and individual branded formulations not assessed.'
  snapshot_sha256: accacd6c10330c930928357acfd7453b296da8a6e4e762c5ec12ba0e24cb692a
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1128/iai.73.3.1606-1612.2005
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fiai.73.3.1606-1612.2005&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T06:45:39.314246Z'
  support: supports
  summary: Complete native citation, abstract, authors, journal/pages, indexing, access
    flags and linked erratum notice read. The separate publisher correction was assessed;
    original main-paper figures and complete Methods were not acquired.
  snapshot_sha256: ddce2d50d8fbb95a711b3f873b168224a11d3469cb552662131237dcb10e2b04
- evidence_id: source-15
  kind: primary_source
  reference: source:web:zeng2005erratum-text-extract
  locator: https://journals.asm.org/doi/10.1128/iai.73.10.7074.2005
  accessed_at: '2026-12-13T06:45:05.165213Z'
  support: supports
  summary: Successful captured publisher-page text read, including full correction
    sentence, title/authors, DOI, date, volume/page and copyright. Original HTML fetch
    and later web retry failed; the earlier successful extraction is preserved. Exact
    original web retrieval time is unknown; the local capture and artifact-creation
    timestamps are distinct. The original acquisition descriptor false pending flag
    applied only to local artifact creation and is replaced with null for the unknown
    original web access state.
  snapshot_sha256: ee46dc5d2d35313a9b0162bb8230c6e101f93c33b24b51adf34946b5b9f15c19
- evidence_id: source-16
  kind: database
  reference: source:ols:GO0016485-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0016485
  accessed_at: '2026-12-13T06:45:40.550357Z'
  support: context_only
  summary: Complete native term response inspected, including active identity, biological-process
    namespace, definition, synonyms, alternative identifiers and displayed cross-reference
    descriptions. Linked publications and pathways were not read as evidence for the
    GelE mechanism.
  snapshot_sha256: 31544ed6c91601f8a49c089925329dc5f679778205ed67211a874ed015cbf835
- evidence_id: source-17
  kind: database
  reference: source:ols:GO0009372-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FGO_0009372
  accessed_at: '2026-12-13T06:45:41.860932Z'
  support: context_only
  summary: Complete native term response inspected, including active identity, biological-process
    namespace, definition, synonyms, alternative identifiers and displayed cross-reference
    descriptions. Linked publications and pathways were not read as evidence for the
    GelE mechanism.
  snapshot_sha256: a4bfb24070e803eaa3bc9824dd652cd4c0a9a0204ef257ac46f1ae915002b8fd
- evidence_id: source-18
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T06:48:40.375553Z'
  support: context_only
  summary: Native water identity, label, definition, formula, charge and standard
    InChI read. Original acquisition timestamp and catalog provenance retained.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular production phenotype and separate molecular function
  outcome: supported
  summary: Primary microbial evidence supports the retained enzyme-production definition.
    GO:0004222 supplies a molecular-function node, while GO:0016485 and GO:0009372
    identify processes. None is promoted to an equivalent organism-level xref. The
    existing external-xref gap and PROPOSED disposition remain unchanged.
  target_ids:
  - traitmech:000136
  evidence_ids:
  - source-1
  - source-14
  - source-11
  - source-16
  - source-17
- assessment_id: protein-function
  area: graph
  topic: Representative M4 enzyme and versioned V583 reference
  outcome: supported
  summary: Edge 0 links the broad M4 family to endopeptidase activity using the primary
    GelE classification. Native InterPro identity is used without its unchecked generated
    paragraph. Q833V7 entry 110/sequence 1 is a reviewed 510-residue V583 reference,
    taxon 226185, proteome UP000001415. Current chain start 193 and mature-to-precursor
    residue mapping differ from the historical paper numbering; current chain endpoint
    does not encode C-terminal trimming. Older OG1-10, GM, H81 and other stocks are
    not authenticated as this sequence.
  target_ids:
  - traitmech:000136
  evidence_ids:
  - source-2
  - source-1
  - source-5
  - source-8
- assessment_id: inputs-products
  area: graph
  topic: Gelatin hydrolysis and heterogeneous fragments
  outcome: supported
  summary: Edges 1–3 distinguish directly assayed gelatin from inferred net water
    and a broad polypeptide-product class. The native 1989 abstract supports gelatin
    activity. Selected historical text describes Figure 4C product separation with
    sizes resembling Azocoll, including large fragments; original figure pixels and
    exact distributions were not inspected. Shorter fragments are not excluded. Insulin
    sequences and combined aminopeptidase product termini are separate experiments.
    No fixed mixture stoichiometry or measured water consumption is claimed.
  target_ids:
  - traitmech:000136
  evidence_ids:
  - source-3
  - source-4
  - source-13
  - source-18
  - source-12
- assessment_id: maturation
  area: graph
  topic: Proteolytic processing improves enzyme activity
  outcome: supported
  summary: Edge 4 uses the full 2007 paper to describe maturation and full azocoll
    activity. Q306P retains substantial activity, approximately 25–30% below wild
    type. E137Q and tagged truncations are distinct constructs. D304/I305 is a proposed
    cleavage site, and the current precursor numbering is explicitly translated. Trans-processing
    and other proteases are not excluded. Unacquired supplementary panels are not
    treated as inspected experiments. Autolysis and biofilm effects are not generalized
    to gelatin cleavage.
  target_ids:
  - traitmech:000136
  evidence_ids:
  - source-2
  - source-1
  - source-16
  - source-5
- assessment_id: quorum
  area: graph
  topic: Fsr-dependent production rather than direct enzyme activation
  outcome: supported
  summary: Edge 5 links quorum sensing to the cellular production phenotype. The 2001
    abstract supports GBAP-dependent transcription and nonresponsive fsrA/fsrC insertion
    mutants. The complete 2011 paper directly supports FsrC-to-FsrA phosphotransfer,
    promoter binding and footprinting; phosphorylation enhances binding, and soluble
    truncated FsrC behavior does not establish native sensor pheromone independence.
    Cellular transcriptional necessity partly relies on earlier cited work. The 2006
    abstract revises the precursor to independently translated FsrD processed by FsrB-prime.
    Exact native ligand binding, export and complete insertion controls remain outside
    scope.
  target_ids:
  - traitmech:000136
  evidence_ids:
  - source-9
  - source-10
  - source-6
  - source-7
  - source-17
- assessment_id: phenotype
  area: evidence
  topic: Corrected strain labels and experimental phenotype boundary
  outcome: supported
  summary: Edge 6 and the species example distinguish enzyme-producing from nonproducing
    isolates. Native abstract evidence distinguishes polar disruption, gelE deletion
    and complementation. The published correction identifies TX5440 and TX5442 as
    GelE-negative. T84 monolayer translocation is an in-vitro endpoint; the selected
    human isolates do not establish prevalence or universal clinical invasion. The
    V583 gene source and Fsr-independent FA2-2 expression host remain distinct from
    OG1-10 substrate and OG1S-P pheromone preparations.
  target_ids:
  - traitmech:000136
  evidence_ids:
  - source-14
  - source-15
  - source-2
  - source-3
  - source-9
- assessment_id: source-boundaries
  area: completeness
  topic: Original papers, derived extractions and corrected models
  outcome: supported
  summary: The 2007 and 2011 papers were read fully with all pages rendered. The 1989
    product text and publisher correction are explicit derived extractions, with original
    PDF/HTML access failures retained. The 2001, 2006 and 2005 main-paper evidence
    is abstract-level. Source inconsistencies and numbering limits are documented
    rather than reconciled by assumption. No detailed metal geometry, universal growth-phase
    rule, native growth benefit or generic host-invasion edge is added.
  target_ids:
  - traitmech:000136
  evidence_ids:
  - source-2
  - source-6
  - source-4
  - source-15
  - source-10
  - source-5
- assessment_id: provenance
  area: provenance
  topic: Guarded curation and verified source representations
  outcome: supported
  summary: Eighteen source objects comprise sixteen native originals and two derived
    text extractions; thirteen exact evidence occurrences verify locally. Reused water
    was not reimported. Library publication remains pending and original water/correction-web
    retrieval times remain unknown. Guarded writer/history, maintained products, focused
    live protein audit and exact source-commit QC passed. Fresh CBORG Tavily/Valency
    probes failed with budget errors; the historical Context7 result is not a fresh
    availability test. No paid call, independent sign-off or status promotion is claimed.
  target_ids:
  - traitmech:000136
  evidence_ids:
  - source-4
  - source-15
  - source-2
  - source-6
  - source-5
  - source-18
findings: []
actions: []
links:
- research/gelatinase_activity-causal-sources-2026-12-13.json
- research/gelatinase_activity-causal-research-2026-12-13.md
- history/records/gelatinase_activity/2026-12-13T065140Z-codex-fd5cf1.yaml
limitations:
- Author self-review, with no independent or human scientific sign-off, paid research
  or mapping-status promotion.
- The 2007 maturation paper and 2011 FsrA paper were read in full and all PDF pages
  rendered. Unacquired 2007 supplements remain outside scope. PDF repository conversions
  and download dates are not publication dates or redistribution permissions.
- The 1989 product evidence is a selected web text extraction with interleaved OCR
  columns. Original PDF bytes, figure pixels, complete Methods and underlying chromatograms
  were not acquired. Native abstract metadata independently confirms paper identity
  and gelatin activity. No repaired OCR sentence is presented as a verbatim quote.
- Gelatin hydrolysis produces a heterogeneous mixture including large polypeptide
  fragments. The broad chemical class does not mean every product has ten or more
  residues. Insulin cleavage sequences, Azocoll endpoints and added-aminopeptidase
  products are distinct experiments. Water is inferred net hydrolytic chemistry; no
  fixed mixture stoichiometry or measured water consumption is claimed.
- The maturation experiment measures azocoll activity. Q306P retains substantial activity,
  approximately 25–30% below wild type, and is not an on/off switch. E137Q and tagged
  truncations are distinct constructs. The D304/I305 cleavage site is proposed; trans-processing
  and other proteases are not excluded. Autolysis and biofilm results are not generalized
  to the gelatin-cleavage endpoint.
- The FsrA paper directly supports phosphotransfer, promoter binding and footprinting.
  The soluble FsrC fragment starts at residue 192 and autophosphorylates without GBAP
  in vitro; this does not establish native sensor pheromone independence. Phosphorylation
  enhances FsrA binding, not an absolute requirement. Some cellular transcriptional
  necessity relies on earlier cited work.
- The 2001 and 2006 regulatory sources were assessed through native abstracts. GBAP-dependent
  production and transcription are distinct from direct purified-enzyme activation.
  The independently translated FsrD propeptide and FsrB-prime processing model supersede
  the older literal FsrB precursor assignment. Exact native receptor binding, export
  and full perturbation controls remain unassessed.
- The 2005 phenotype paper was assessed through its native abstract and a separate
  publisher correction text extraction. The correction changes TX5440 and TX5442 to
  GelE-negative. Original main-paper Methods and figures were not acquired. T84 monolayer
  translocation is an in-vitro endpoint, and twenty selected human isolates are not
  a prevalence sample or evidence of universal clinical invasion.
- Current reviewed Q833V7 entry 110/sequence 1 is a 510-residue V583 reference, taxon
  226185, proteome UP000001415. It does not authenticate all historical stocks or
  constructs. Current mature-chain start 193 differs from the paper numbering; mature
  E137 and D304/I305/Q306 correspond to current E329 and D496/I497/Q498. Current chain
  endpoint 510 does not encode C-terminal trimming. Similarity-based catalytic annotations
  are not direct atomic measurements.
- InterPro IPR050728 supplies whole-family identity only. Its unchecked generated
  description is not scientific evidence. GO:0004222 is a molecular function, while
  GO:0016485 and GO:0009372 are biological processes; none is an equivalent organism-level
  trait xref. Gelatin and polypeptide are broad chemical classes.
- Eighteen source objects comprise sixteen native originals and two derived web text
  extractions. Thirteen exact evidence occurrences verify locally. Library publication
  remains pending, not shared. Failed gets and empty local catalog results do not
  establish remote absence. Reused water was not reimported. Original water and correction-web
  retrieval timestamps remain unknown; local artifact creation does not replace them.
- Native historical-paper PDF and correction HTML requests returned HTTP 403; correction
  metadata timed out. The maintained LBNL access ladder did not acquire the historical
  PDF. A successful earlier correction extraction is retained despite a later failed
  web retry. No author-request message was sent and no configured library pins, limits
  or allowlists were changed.
- Fresh CBORG Tavily and Valency attempts during this source acquisition returned
  budget errors. A historical Context7 failure is retained without a fresh availability
  claim. Web discovery, native public endpoints and the maintained institutional access
  ladder supplied the bounded evidence.
tags:
- microbiology
- gelatinase
- proteolysis
- maturation
- quorum-sensing
```
