# 3HP bicycle: loop boundaries and catalytic reactions

- Review: 20261212T110528Z-threehp-loop-boundaries-and-reactions
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T10:44:36Z
- Finished UTC: 2026-12-12T11:05:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Resolve the two-bicarbonate glyoxylate loop versus the complete three-bicarbonate pyruvate bicycle, separate proteins from functions, and represent the five-reaction glyoxylate route with explicit evidence and chemical scope.

## Scope And Provenance

All 42 nodes and 70 edges, the current protein example, definition and evidence, canonical example, source scope, preserved identity fields, provenance and affected products.

Selection: The single 3HP-bicycle record was reviewed without sampling; other carbon-fixation records remain separate.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8b89e532502cea6e22e75e3a603886d8916e9b42.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000023 | data/traits/metabolism/three_hydroxypropionate_bicycle.yaml | maintained | 3-hydroxypropionate bicycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000023 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000023 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000023 | Declared public review inputs match exact committed blobs. |
| derived-products | passed | True | traitmech:000023 | Rendered scientific fields, search record, definition indexes and unrelated protein-audit uses verified. |
| source-integrity | passed | True | traitmech:000023 | Thirty-seven originals, immutable library objects, records and pending receipts verified. |
| candidate-science | passed | True | traitmech:000023 | Seventy-three source-exact excerpts, typed graph, seven reference equations and explicit scope checked. |
| focused-uniprot | passed | True | traitmech:000023 | The current MMC-lyase example passed live checks with zero findings. |

## Scientific And Domain Assessments

### First loop and complete bicycle

identity: supported. Targets: traitmech:000023.

three_hp_first_loop fixes two bicarbonates to glyoxylate and regenerates acetyl-CoA. three_hp_bicycle_pathway fixes three bicarbonates to one net pyruvate. GO0043427 is restricted to the first-loop node; the shared arm is traversed twice without duplicating graph nodes. Concept identifier, hierarchy, synonyms, mapping status and graph ID remain intact.

### Multifunctional MCR and PCS

graph: supported. Targets: traitmech:000023.

mcr_activity aggregates two NADPH-dependent reductions and CoA release; the MCR study did not authenticate its transient intermediate with a pure standard. pcs_activity aggregates activation, dehydration and reduction, with ATP-to-AMP/pyrophosphate accounting described but not fully modeled. PCS evidence remains primary-abstract only.

### Distinct isomers and three MMC activities

graph: supported. Targets: traitmech:000023.

The five-reaction glyoxylate route has distinct beta-methylmalyl, mesaconyl-C1, mesaconyl-C4 and S-citramalyl intermediates. MMC separately catalyzes malyl cleavage, beta-methylmalyl condensation and citramalyl cleavage. Mch dehydrates, Mct relocates CoA intramolecularly and Meh hydrates the C4 isomer; no free-mesaconate transfer or detector LDH reaction is inserted.

### Actual graph atom and charge balance

graph: supported. Targets: traitmech:000023.

Seven graph participant sets match independently checked ChEBI equations, including the net glyoxylate-plus-propionyl-CoA conversion to acetyl-CoA and pyruvate. C1/C4 ions have identical formulas but distinct connectivity. Neutral-parent NADPH and incomplete first-loop cofactor projections are excluded from complete balance claims.

### Activity identities and current MMC example

grounding: supported. Targets: traitmech:000023.

ACC/PCC catalytic GO terms are on MOLECULAR_FUNCTION nodes, with protein roles separately reviewed label-only; no unsupported common or distinct polypeptide architecture is claimed. Current S5N020 entry 46 sequence 1 is reviewed and taxon 1108-matched, with three separate reaction activities. The maintained grounder proposes no changes.

### Growth, reconstitution and unresolved primary details

evidence: supported. Targets: traitmech:000023.

OK-70-fl/DSM636 growth and J10-fl primer-reference roles remain distinct. Anaerobic phototrophic cultivation is not a universal enzyme oxygen restriction. In-vitro reconstitution, gene cotranscription and partial pathway genes do not establish whole-cell flux, a common regulator or complete autotrophy. Mct mechanistic-intermediate proposals and uninspected NMR details remain explicit limits.

### Bounded secondary-supported sequences

graph: supported. Targets: traitmech:000023.

methylmalonyl_rearrangement groups epimerase and mutase; succinyl_to_malyl groups CoA transfer with malate recycling through succinate oxidation and fumarate hydration. These are carbon/CoA pathway projections supported by Berg and the primary diagram, not single enzymes or newly inspected primary studies of each component.

### Evidence integrity and completed checks

provenance: supported. Targets: traitmech:000023.

Thirty-seven source originals and immutable local-library objects plus 73 excerpt occurrences were checked. Guarded mutation, append-only history, 18 maintained validation/regeneration commands, the live MMC example audit and exact-source full QC passed. Drive publication remains pending and this is an author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.0908356106; https://pmc.ncbi.nlm.nih.gov/articles/PMC2795484/ | supports | Complete native main narrative, abstract, short Methods and all four figure captions read; article blocks 12-65. Supplement, figure pixels, primary raw data and cited earlier papers not yet inspected. NCBI XML contains only front matter; the HTML is the full article. |
| source-2 | DOI:10.1073/pnas.0908356106; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f18f/2795484/4fa67e61e006/zpq9990905300001.jpg | supports | Direct pixel inspection of the pathway scheme: two acetyl-CoA equivalents enter the shared bicarbonate/3-hydroxypropionate/propionyl-CoA arm, one propionyl-CoA continues through the first loop, and the other combines with glyoxylate. The second route distinguishes mesaconyl-C1-CoA and mesaconyl-C4-CoA and terminates at (S)-citramalyl-CoA cleavage. This is the authors' pathway diagram, not direct flux data or a complete ion-balanced equation. |
| source-3 | DOI:10.1073/pnas.0908356106; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f18f/2795484/a8477bb836b9/zpq9990905300004.jpg | supports | Direct pixel inspection of published HPLC traces A-F with the native caption: sequential enzyme additions associate labeled peaks with beta-methylmalyl-CoA, mesaconyl-C1-CoA, mesaconyl-C4-CoA, (S)-citramalyl-CoA and pyruvate. The terminal acetyl-CoA signal is separately detected by absorbance at 260 nm. No peak integration, raw chromatography reanalysis or biological-replicate inference was performed. |
| source-4 | source:uniprot:S5N020-json; https://rest.uniprot.org/uniprotkb/S5N020.json | context_only | Native reviewed UniProtKB S5N020 identity, species taxon1108, mcl symbol, entry46/sequence1, 348 residues, catalytic/function annotations, GO/InterPro/Rhea/ChEBI links and cited-publication strain comments read. No raw sequence alignment or historical-stock authentication performed. |
| source-5 | source:ols:GO0003989-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003989 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-6 | source:ols:GO0004658-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004658 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-7 | source:ols:CHEBI16510-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16510 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-8 | source:ols:CHEBI15539-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15539 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-9 | source:ols:GO0043427-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043427 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-10 | source:ols:GO0050083-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050083 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-11 | source:ols:GO0043959-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043959 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-12 | source:ols:GO0047777-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047777 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-13 | source:ols:CHEBI57384-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57384 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-14 | source:ols:CHEBI36655-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A36655 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-15 | source:ols:CHEBI57317-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57317 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-16 | source:ols:CHEBI75634-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A75634 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-17 | source:ols:CHEBI58668-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58668 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-18 | source:ols:CHEBI75635-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A75635 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-19 | source:ols:CHEBI75636-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A75636 | context_only | Native OLS term identifier, active status, label, definition, namespace and available formula/charge/cross-references read. Registry semantics constrain node identity; they do not establish operation, enzyme architecture, assay speciation or organismal phenotype. |
| source-20 | doi:10.1128/JB.184.9.2404-2410.2002; https://pmc.ncbi.nlm.nih.gov/articles/PMC134993/ | supports | Complete main narrative and Methods, blocks8-91, plus figure captions read. Table cells, figure pixels and raw data not independently inspected. Historical pathway-distribution claims are not adopted as current taxonomy. |
| source-21 | doi:10.1074/jbc.M110802200; https://pubmed.ncbi.nlm.nih.gov/11821399/ | supports | PubMed identity and complete abstract, web lines243-247 read. Retained JSON is a web extraction, not native publisher full text. Timestamp records local capture of the returned representation; provider HTTP retrieval time is unavailable. Native PubMed returned a cookie challenge, and publisher links were inaccessible. Methods, figures, exact strain and raw data remain unverified. |
| source-22 | source:expasy:EC4.2.1.148-html; https://enzyme.expasy.org/EC/4.2.1.148 | context_only | Native SIB ENZYME accepted name, synonyms, reaction and comments inspected. Reaction identity supports reference substrate/product edges; the2009 primary study supplies organism-specific experimental support. Hydratase nomenclature is reversible; graph direction follows the measured assimilatory sequence. Mct is an intramolecular isomerase, not transfer to free mesaconate. |
| source-23 | source:expasy:EC5.4.1.3-html; https://enzyme.expasy.org/EC/5.4.1.3 | context_only | Native SIB ENZYME accepted name, synonyms, reaction and comments inspected. Reaction identity supports reference substrate/product edges; the2009 primary study supplies organism-specific experimental support. Hydratase nomenclature is reversible; graph direction follows the measured assimilatory sequence. Mct is an intramolecular isomerase, not transfer to free mesaconate. |
| source-24 | source:expasy:EC4.2.1.153-html; https://enzyme.expasy.org/EC/4.2.1.153 | context_only | Native SIB ENZYME accepted name, synonyms, reaction and comments inspected. Reaction identity supports reference substrate/product edges; the2009 primary study supplies organism-specific experimental support. Hydratase nomenclature is reversible; graph direction follows the measured assimilatory sequence. Mct is an intramolecular isomerase, not transfer to free mesaconate. |
| source-25 | source:ols:GO0043881-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043881 | context_only | Native active molecular-function term describes mesaconyl-CoA hydration to beta-methylmalyl-CoA. Use only for the C1/Mch activity, in the reverse dehydration direction in this bicycle; do not apply it to C4/Meh hydration. The acetate-assimilation comment does not establish the organismal pathway here. |
| source-26 | source:ols:CHEBI17544-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native label, active status, definition and chemical formula/charge or GO namespace inspected. These are reference identities, not measured assay speciation; NADPH here is the neutral parent reference and must not be silently used in an ion-balanced pathway equation. |
| source-27 | source:ols:CHEBI57288-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native label, active status, definition and chemical formula/charge or GO namespace inspected. These are reference identities, not measured assay speciation; NADPH here is the neutral parent reference and must not be silently used in an ion-balanced pathway equation. |
| source-28 | source:ols:CHEBI57292-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native label, active status, definition and chemical formula/charge or GO namespace inspected. These are reference identities, not measured assay speciation; NADPH here is the neutral parent reference and must not be silently used in an ion-balanced pathway equation. |
| source-29 | source:ols:CHEBI57392-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native label, active status, definition and chemical formula/charge or GO namespace inspected. These are reference identities, not measured assay speciation; NADPH here is the neutral parent reference and must not be silently used in an ion-balanced pathway equation. |
| source-30 | source:ols:CHEBI15361-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native label, active status, definition and chemical formula/charge or GO namespace inspected. These are reference identities, not measured assay speciation; NADPH here is the neutral parent reference and must not be silently used in an ion-balanced pathway equation. |
| source-31 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native label, active status, definition and chemical formula/charge or GO namespace inspected. These are reference identities, not measured assay speciation; NADPH here is the neutral parent reference and must not be silently used in an ion-balanced pathway equation. |
| source-32 | source:ols:CHEBI57287-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native label, active status, definition and chemical formula/charge or GO namespace inspected. These are reference identities, not measured assay speciation; NADPH here is the neutral parent reference and must not be silently used in an ion-balanced pathway equation. |
| source-33 | source:ols:CHEBI16474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native label, active status, definition and chemical formula/charge or GO namespace inspected. These are reference identities, not measured assay speciation; NADPH here is the neutral parent reference and must not be silently used in an ion-balanced pathway equation. |
| source-34 | source:ols:GO0015977-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms | context_only | Native label, active status, definition and chemical formula/charge or GO namespace inspected. These are reference identities, not measured assay speciation; NADPH here is the neutral parent reference and must not be silently used in an ion-balanced pathway equation. |
| source-35 | DOI:10.1128/AEM.02473-10; https://pmc.ncbi.nlm.nih.gov/articles/PMC3067309/ | supports | Re-read the 3HP bicycle section, web lines171-189 and Figure5 caption, from the previously registered unmodified web responses. Secondary support for pathway modules and context; historical taxonomic exclusivity and proposed high-light/oxygen effects are not adopted as current universal facts. |
| source-36 | source:ols:CHEBI57327-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Native label, active status, definition and chemical formula/charge or GO namespace inspected. These are reference identities, not measured assay speciation; The S stereoisomer is a reference identity, not a measured intracellular speciation. |
| source-37 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native ChEBI released water identity, H2O formula, zero charge and definition read. Reused original/library object, record and receipt hashes verified; chemistry role must still be established by the primary pathway source. |

## Limits And Additional Notes

- The complete bicycle and the two-bicarbonate first loop have distinct boundaries. GO0043427 describes the first loop only.
- PCS2002 is primary abstract only; full Methods, exact strain and detailed controls remain unavailable.
- The 2009 main narrative and figure 1/4 pixels were inspected; its supplement, detailed NMR assignments and raw data were unavailable.
- MCR2002 main narrative and Methods were read; its figures and table cells were not independently inspected. A semialdehyde intermediate is supported without authentic-standard identification of the transient peak.
- Grouped epimerase/mutase and succinyl-to-malyl sequences use secondary pathway evidence corroborated by the primary diagram; individual enzyme mechanisms remain outside this graph.
- Seven selected reference-ion equations are balanced; first-loop cofactor projections, assay speciation and total cellular energy are not complete equations.
- ACC/PCC role nodes do not establish one universal bifunctional enzyme or two distinct polypeptides. Gene proximity, partial pathway genes and in-vitro activity are not whole-cell flux or a common regulator.
- All source originals and local library objects were verified; Drive publication remains pending and is not reported as shared.
- Previously retained CBORG budget failures are preserved. No paid research, independent review, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T110528Z-threehp-loop-boundaries-and-reactions
kind: record
repository: culturebotai/TraitMech
title: '3HP bicycle: loop boundaries and catalytic reactions'
started_at: '2026-12-12T10:44:36Z'
finished_at: '2026-12-12T11:05:28Z'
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
summary: Resolve the two-bicarbonate glyoxylate loop versus the complete three-bicarbonate
  pyruvate bicycle, separate proteins from functions, and represent the five-reaction
  glyoxylate route with explicit evidence and chemical scope.
source:
  git_revision: 8b89e532502cea6e22e75e3a603886d8916e9b42
  state: git_commit
  inputs:
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 9d27b52376a6b983fa02a4f38aeba5f59ed1a74fed5d4dbe51c9f161c5e1baa6
    role: context
  - path: app/dashboard/priority.json
    sha256: cef19aef6d7632ebe539e025a595ce3104733ce1f1778b3de22f533591002edc
    role: context
  - path: app/discussions/data.js
    sha256: c5b040c2c4cf60600dc0a04d3e4bd63a9bf81de6a5cd458b8c0a03502a8a5eec
    role: context
  - path: data/traits/metabolism/three_hydroxypropionate_bicycle.yaml
    sha256: e61261c0f6778c8c6d720216404d7e061971c2f016a95ec71205d65076128311
    role: target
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
  - path: history/records/three_hydroxypropionate_bicycle/2026-12-12T104733Z-codex-6ac0cf.yaml
    sha256: 79b6dbb1041e0359110e25aae3a7d522c2f5b83407e99513df9b44b4f760414c
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: ac363b7da32284129ded278a0c911d97e378f9db255d39af2ed0edab12743c8f
    role: context
  - path: pages/category/metabolism.html
    sha256: f553dcae1e8662c53955129a7f243ec0e503d3c059be38506d156a0b1d2cb8a6
    role: context
  - path: pages/data/traits.json
    sha256: aad89c22e10d9655f8e3a523852d0df6a40b8ce012301bcd9e6bc1be7e79a1ec
    role: context
  - path: pages/traits/metabolism/three_hydroxypropionate_bicycle.html
    sha256: 1307752f691db6be7ddceea7ee3dc369f81ef8bd1c08dc0405a41c2ebe96a27c
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3b3a8fe2503b14ad12dd68efc1a3bdf2de23f533774f2e828a686aa9ac3d43db
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 3502d7b5e45da100d0f41b6e9031b3bcdd168ace08ff685d6a2774d14f9fff6e
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 2f43bd7d10450e242d642b2b258216326971a9bed4daed982e3bea58c6cc7268
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 13172ed1913b1e96c8250f47fe5c0470387556164eebb0fe261985c70e4a4f52
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: e6cea604fa3cdf87c9dd59735a9d96ae8be0e5101a6c48cf709d0cf42948a1c5
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: d5abcdb4ff63427412cd719657e39723cf5933d1d799cef4664ad9f3f36bd6c3
    role: context
  - path: research/three-hydroxypropionate-bicycle-causal-research-2026-12-12.md
    sha256: 1c477d4a8c21a71ed2b25154a5ca2c61465b15d6550d42526f40c87c832fe937
    role: context
  - path: research/three-hydroxypropionate-bicycle-causal-sources-2026-12-12.json
    sha256: f6fcd2fd78a3e701e230a2a2a98b544445cda205073c0322facca9a5e7621f1d
    role: context
  - path: research/traits/metabolism/three_hydroxypropionate_bicycle-deep-research-falcon.md
    sha256: 6b27f6b3b11b1d7abd9d76658a65661558c71065e15e74ef127db80ef72e4ca1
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
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000023
  path: data/traits/metabolism/three_hydroxypropionate_bicycle.yaml
  label: 3-hydroxypropionate bicycle
  kind: maintained
  ownership_note: Authorized microbiological causal-graph curation; exact target retained
    from frozen inspection.
scope:
  description: All 42 nodes and 70 edges, the current protein example, definition
    and evidence, canonical example, source scope, preserved identity fields, provenance
    and affected products.
  selection: The single 3HP-bicycle record was reviewed without sampling; other carbon-fixation
    records remain separate.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000023
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Legacy synonym source authentication
    reason: Synonyms, hierarchy and identifiers preserved; legacy synonym citations
      were not all newly authenticated.
  - target: PCS full Methods and exact strain; Zarzycki2009 supplement and raw data
    reason: Available primary access and figure-inspection limits are explicit.
  - target: Complete intracellular speciation, whole-cell flux and energetic balance
    reason: The selected enzyme experiments and reference chemical identities do not
      establish these quantities.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000023
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000023
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Declared public review inputs match exact committed blobs.
  target_ids:
  - traitmech:000023
  command: uv run --offline python .temp/causal-20261210/inspect_threehp_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields, search record, definition indexes and unrelated
    protein-audit uses verified.
  target_ids:
  - traitmech:000023
  command: uv run --offline python .temp/causal-20261210/verify_threehp_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Thirty-seven originals, immutable library objects, records and pending
    receipts verified.
  target_ids:
  - traitmech:000023
  command: python .temp/causal-20261210/prepare_threehp_sources.py inventory --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Seventy-three source-exact excerpts, typed graph, seven reference equations
    and explicit scope checked.
  target_ids:
  - traitmech:000023
  command: uv run --offline python .temp/causal-20261210/check_threehp_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The current MMC-lyase example passed live checks with zero findings.
  target_ids:
  - traitmech:000023
  command: python .temp/causal-20261210/run_threehp_protein_check.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.0908356106
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2795484/
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: supports
  summary: Complete native main narrative, abstract, short Methods and all four figure
    captions read; article blocks 12-65. Supplement, figure pixels, primary raw data
    and cited earlier papers not yet inspected. NCBI XML contains only front matter;
    the HTML is the full article.
  snapshot_sha256: f0dd50111c363f66f7186d71d2be624e665cae5afe1e6ca191ce7a8e42559193
- evidence_id: source-2
  kind: primary_source
  reference: DOI:10.1073/pnas.0908356106
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f18f/2795484/4fa67e61e006/zpq9990905300001.jpg
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: supports
  summary: 'Direct pixel inspection of the pathway scheme: two acetyl-CoA equivalents
    enter the shared bicarbonate/3-hydroxypropionate/propionyl-CoA arm, one propionyl-CoA
    continues through the first loop, and the other combines with glyoxylate. The
    second route distinguishes mesaconyl-C1-CoA and mesaconyl-C4-CoA and terminates
    at (S)-citramalyl-CoA cleavage. This is the authors'' pathway diagram, not direct
    flux data or a complete ion-balanced equation.'
  snapshot_sha256: 07995a38e2e8f4758e2dee2f30dd48c4e474c3e695aa2ceca7d8412f27408fd2
- evidence_id: source-3
  kind: primary_source
  reference: DOI:10.1073/pnas.0908356106
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f18f/2795484/a8477bb836b9/zpq9990905300004.jpg
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: supports
  summary: 'Direct pixel inspection of published HPLC traces A-F with the native caption:
    sequential enzyme additions associate labeled peaks with beta-methylmalyl-CoA,
    mesaconyl-C1-CoA, mesaconyl-C4-CoA, (S)-citramalyl-CoA and pyruvate. The terminal
    acetyl-CoA signal is separately detected by absorbance at 260 nm. No peak integration,
    raw chromatography reanalysis or biological-replicate inference was performed.'
  snapshot_sha256: 4764815d614028a34c8a5718e5c2918bb74b95a9addd3bcafb8ebdcab5196d46
- evidence_id: source-4
  kind: database
  reference: source:uniprot:S5N020-json
  locator: https://rest.uniprot.org/uniprotkb/S5N020.json
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native reviewed UniProtKB S5N020 identity, species taxon1108, mcl symbol,
    entry46/sequence1, 348 residues, catalytic/function annotations, GO/InterPro/Rhea/ChEBI
    links and cited-publication strain comments read. No raw sequence alignment or
    historical-stock authentication performed.
  snapshot_sha256: cb3e145c994037e2620de19f67f3979a727628c97146a405f29252a5c920ce68
- evidence_id: source-5
  kind: database
  reference: source:ols:GO0003989-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003989
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: 2cc4201a93b1aafdab644289bfb4e0e3710d1e3c434362dcae394a68dccbba0f
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0004658-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004658
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: 033c9de1da335d5b7340121fce2995b6f92281bcfb97605c7ff3c9c35e63563a
- evidence_id: source-7
  kind: database
  reference: source:ols:CHEBI16510-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16510
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: db33f6a0ea039f7eccdbe3ebb4429fecc2ff4aaf9a6ba267437c6514f858d743
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI15539-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15539
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: 634c77c45fe77d11d53abca17871edc784654e7c8ef6e345a8385d67cf078e74
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0043427-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043427
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: 15d0f973bc7b9cbaf09abe36cbd578eab61b8302d6f3a9fd6432825536a602e3
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0050083-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050083
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: d16aad8445c9b9d9903976dfad3dd5c24ca26e47954f09e07964678de6dd28a4
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0043959-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043959
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: 210b8a6a6e877c3a9bea70c12a80d59cf2629250830a0bb58591b9781781554b
- evidence_id: source-12
  kind: database
  reference: source:ols:GO0047777-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047777
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: e148ee357e638c21e45ba2e424bd545564f6075ebb2dcc8b51e67f3d88bea2fd
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI57384-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57384
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: a84208b96cdc68e24b3e75f7f8ceb444aee686b25548296e21f496227a8f135a
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI36655-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A36655
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: 66d1e7efacddf3a6428365d1e3b632f5dd7e57b7d827d3a8bfeefa6ce68c32b6
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI57317-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57317
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: 392269ed96371356f8f05553d14b76bcf2a4f69877607928776d15a901c395cd
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI75634-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A75634
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: 5c792315e694d68e279d369e4385177ab52a6ba90422ea4a4c4390dcd9a43308
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI58668-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58668
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: 5b64d1d05ea52d2bb797256bddba0d7e3c02bc1bb76a609796373aa76da813ab
- evidence_id: source-18
  kind: database
  reference: source:ols:CHEBI75635-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A75635
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: 5fad6153f7adc0481e3539557b5eda5f595985ec9cebb1410071fde0470bcf2e
- evidence_id: source-19
  kind: database
  reference: source:ols:CHEBI75636-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A75636
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native OLS term identifier, active status, label, definition, namespace
    and available formula/charge/cross-references read. Registry semantics constrain
    node identity; they do not establish operation, enzyme architecture, assay speciation
    or organismal phenotype.
  snapshot_sha256: 4915bb1b587cb0ced18cbaea61ecdf42ec48d0a3a8ad3d6615b71ece510bab11
- evidence_id: source-20
  kind: primary_source
  reference: doi:10.1128/JB.184.9.2404-2410.2002
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC134993/
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: supports
  summary: Complete main narrative and Methods, blocks8-91, plus figure captions read.
    Table cells, figure pixels and raw data not independently inspected. Historical
    pathway-distribution claims are not adopted as current taxonomy.
  snapshot_sha256: 0b1c17b143914a8269234dcb4d152155c55a3d5af47d790c894ff8a057cb22cc
- evidence_id: source-21
  kind: primary_source
  reference: doi:10.1074/jbc.M110802200
  locator: https://pubmed.ncbi.nlm.nih.gov/11821399/
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: supports
  summary: PubMed identity and complete abstract, web lines243-247 read. Retained
    JSON is a web extraction, not native publisher full text. Timestamp records local
    capture of the returned representation; provider HTTP retrieval time is unavailable.
    Native PubMed returned a cookie challenge, and publisher links were inaccessible.
    Methods, figures, exact strain and raw data remain unverified.
  snapshot_sha256: 41ed61b28250f73021a5d1f8906faebc4fe8086861190947372263c2a4bcfb3a
- evidence_id: source-22
  kind: database
  reference: source:expasy:EC4.2.1.148-html
  locator: https://enzyme.expasy.org/EC/4.2.1.148
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native SIB ENZYME accepted name, synonyms, reaction and comments inspected.
    Reaction identity supports reference substrate/product edges; the2009 primary
    study supplies organism-specific experimental support. Hydratase nomenclature
    is reversible; graph direction follows the measured assimilatory sequence. Mct
    is an intramolecular isomerase, not transfer to free mesaconate.
  snapshot_sha256: 9b4341fc52af1fe0d10e696ef809e66fcf3ef07e8334efc0220c44cda72288a8
- evidence_id: source-23
  kind: database
  reference: source:expasy:EC5.4.1.3-html
  locator: https://enzyme.expasy.org/EC/5.4.1.3
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native SIB ENZYME accepted name, synonyms, reaction and comments inspected.
    Reaction identity supports reference substrate/product edges; the2009 primary
    study supplies organism-specific experimental support. Hydratase nomenclature
    is reversible; graph direction follows the measured assimilatory sequence. Mct
    is an intramolecular isomerase, not transfer to free mesaconate.
  snapshot_sha256: 8a21e9c49d3e6c6c86f31e93b4608f6f72a9a4225a9a610dbb9e8856a85c25d4
- evidence_id: source-24
  kind: database
  reference: source:expasy:EC4.2.1.153-html
  locator: https://enzyme.expasy.org/EC/4.2.1.153
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native SIB ENZYME accepted name, synonyms, reaction and comments inspected.
    Reaction identity supports reference substrate/product edges; the2009 primary
    study supplies organism-specific experimental support. Hydratase nomenclature
    is reversible; graph direction follows the measured assimilatory sequence. Mct
    is an intramolecular isomerase, not transfer to free mesaconate.
  snapshot_sha256: 91ee4df25c4dfababd5c3f9688d17d23cfc6960f5695b44041c27af2c0a0954c
- evidence_id: source-25
  kind: database
  reference: source:ols:GO0043881-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043881
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native active molecular-function term describes mesaconyl-CoA hydration
    to beta-methylmalyl-CoA. Use only for the C1/Mch activity, in the reverse dehydration
    direction in this bicycle; do not apply it to C4/Meh hydration. The acetate-assimilation
    comment does not establish the organismal pathway here.
  snapshot_sha256: 70aae8704d742cc00ff1df067bdb341539de0a7a1777dff75e9ef8fd2cfe6e57
- evidence_id: source-26
  kind: database
  reference: source:ols:CHEBI17544-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native label, active status, definition and chemical formula/charge or
    GO namespace inspected. These are reference identities, not measured assay speciation;
    NADPH here is the neutral parent reference and must not be silently used in an
    ion-balanced pathway equation.
  snapshot_sha256: 331d299a1bd79a90bfb81c1e2e4396df91865b51c27cfdf00a947f6469195f9f
- evidence_id: source-27
  kind: database
  reference: source:ols:CHEBI57288-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native label, active status, definition and chemical formula/charge or
    GO namespace inspected. These are reference identities, not measured assay speciation;
    NADPH here is the neutral parent reference and must not be silently used in an
    ion-balanced pathway equation.
  snapshot_sha256: 0aa0a79c001cf9d15a758c056d997ce762fa387e7d9c4acbd6e568b20b9547fa
- evidence_id: source-28
  kind: database
  reference: source:ols:CHEBI57292-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native label, active status, definition and chemical formula/charge or
    GO namespace inspected. These are reference identities, not measured assay speciation;
    NADPH here is the neutral parent reference and must not be silently used in an
    ion-balanced pathway equation.
  snapshot_sha256: 19e8586651e118ab2a9713e6d8e1adeb560a063a465e96b3e322b1d5db937cc2
- evidence_id: source-29
  kind: database
  reference: source:ols:CHEBI57392-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native label, active status, definition and chemical formula/charge or
    GO namespace inspected. These are reference identities, not measured assay speciation;
    NADPH here is the neutral parent reference and must not be silently used in an
    ion-balanced pathway equation.
  snapshot_sha256: 661e497a943ca60f1275ff9c9b37d7d8de26a40d049a81e05853f419a3159f46
- evidence_id: source-30
  kind: database
  reference: source:ols:CHEBI15361-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native label, active status, definition and chemical formula/charge or
    GO namespace inspected. These are reference identities, not measured assay speciation;
    NADPH here is the neutral parent reference and must not be silently used in an
    ion-balanced pathway equation.
  snapshot_sha256: 5d0e53c801cd58a5d4fb40fc92a7ae1caa9c6fb083dc3d8903cce3c93e33b774
- evidence_id: source-31
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native label, active status, definition and chemical formula/charge or
    GO namespace inspected. These are reference identities, not measured assay speciation;
    NADPH here is the neutral parent reference and must not be silently used in an
    ion-balanced pathway equation.
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
- evidence_id: source-32
  kind: database
  reference: source:ols:CHEBI57287-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native label, active status, definition and chemical formula/charge or
    GO namespace inspected. These are reference identities, not measured assay speciation;
    NADPH here is the neutral parent reference and must not be silently used in an
    ion-balanced pathway equation.
  snapshot_sha256: 781e554ec3adfab8f3a7ba615f582ae8b066bbcb27a09f3fea4bfcf82d7d0dee
- evidence_id: source-33
  kind: database
  reference: source:ols:CHEBI16474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native label, active status, definition and chemical formula/charge or
    GO namespace inspected. These are reference identities, not measured assay speciation;
    NADPH here is the neutral parent reference and must not be silently used in an
    ion-balanced pathway equation.
  snapshot_sha256: a1839034f4cd55fb350860ea336b97884d8b7f9cd7cce8f3630a6ce0425ee22c
- evidence_id: source-34
  kind: database
  reference: source:ols:GO0015977-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native label, active status, definition and chemical formula/charge or
    GO namespace inspected. These are reference identities, not measured assay speciation;
    NADPH here is the neutral parent reference and must not be silently used in an
    ion-balanced pathway equation.
  snapshot_sha256: 9f901a7b0863089d148d9c39392f1e8eb7465d07887077199b88d5f00f5b861a
- evidence_id: source-35
  kind: authority
  reference: DOI:10.1128/AEM.02473-10
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3067309/
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: supports
  summary: Re-read the 3HP bicycle section, web lines171-189 and Figure5 caption,
    from the previously registered unmodified web responses. Secondary support for
    pathway modules and context; historical taxonomic exclusivity and proposed high-light/oxygen
    effects are not adopted as current universal facts.
  snapshot_sha256: 9a39411e41c3648408867077381ef1f6cf6c583983bced1399d17b273471cce8
- evidence_id: source-36
  kind: database
  reference: source:ols:CHEBI57327-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native label, active status, definition and chemical formula/charge or
    GO namespace inspected. These are reference identities, not measured assay speciation;
    The S stereoisomer is a reference identity, not a measured intracellular speciation.
  snapshot_sha256: df0c7f0071d5f9c4cc7625ecf4b4e7fb5f7e325c77b0af8712a92e820c6a3198
- evidence_id: source-37
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-12T10:44:31.566365Z'
  support: context_only
  summary: Native ChEBI released water identity, H2O formula, zero charge and definition
    read. Reused original/library object, record and receipt hashes verified; chemistry
    role must still be established by the primary pathway source.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
assessments:
- assessment_id: loop-boundaries
  area: identity
  topic: First loop and complete bicycle
  outcome: supported
  summary: three_hp_first_loop fixes two bicarbonates to glyoxylate and regenerates
    acetyl-CoA. three_hp_bicycle_pathway fixes three bicarbonates to one net pyruvate.
    GO0043427 is restricted to the first-loop node; the shared arm is traversed twice
    without duplicating graph nodes. Concept identifier, hierarchy, synonyms, mapping
    status and graph ID remain intact.
  target_ids:
  - traitmech:000023
  evidence_ids:
  - source-1
  - source-35
  - source-9
- assessment_id: shared-arm
  area: graph
  topic: Multifunctional MCR and PCS
  outcome: supported
  summary: mcr_activity aggregates two NADPH-dependent reductions and CoA release;
    the MCR study did not authenticate its transient intermediate with a pure standard.
    pcs_activity aggregates activation, dehydration and reduction, with ATP-to-AMP/pyrophosphate
    accounting described but not fully modeled. PCS evidence remains primary-abstract
    only.
  target_ids:
  - traitmech:000023
  evidence_ids:
  - source-20
  - source-21
  - source-1
- assessment_id: second-route
  area: graph
  topic: Distinct isomers and three MMC activities
  outcome: supported
  summary: The five-reaction glyoxylate route has distinct beta-methylmalyl, mesaconyl-C1,
    mesaconyl-C4 and S-citramalyl intermediates. MMC separately catalyzes malyl cleavage,
    beta-methylmalyl condensation and citramalyl cleavage. Mch dehydrates, Mct relocates
    CoA intramolecularly and Meh hydrates the C4 isomer; no free-mesaconate transfer
    or detector LDH reaction is inserted.
  target_ids:
  - traitmech:000023
  evidence_ids:
  - source-1
  - source-4
  - source-22
  - source-23
  - source-24
  - source-25
- assessment_id: reference-chemistry
  area: graph
  topic: Actual graph atom and charge balance
  outcome: supported
  summary: Seven graph participant sets match independently checked ChEBI equations,
    including the net glyoxylate-plus-propionyl-CoA conversion to acetyl-CoA and pyruvate.
    C1/C4 ions have identical formulas but distinct connectivity. Neutral-parent NADPH
    and incomplete first-loop cofactor projections are excluded from complete balance
    claims.
  target_ids:
  - traitmech:000023
  evidence_ids:
  - source-27
  - source-29
  - source-14
  - source-15
  - source-16
  - source-18
  - source-19
  - source-17
  - source-30
  - source-37
- assessment_id: protein-function-identity
  area: grounding
  topic: Activity identities and current MMC example
  outcome: supported
  summary: ACC/PCC catalytic GO terms are on MOLECULAR_FUNCTION nodes, with protein
    roles separately reviewed label-only; no unsupported common or distinct polypeptide
    architecture is claimed. Current S5N020 entry 46 sequence 1 is reviewed and taxon
    1108-matched, with three separate reaction activities. The maintained grounder
    proposes no changes.
  target_ids:
  - traitmech:000023
  evidence_ids:
  - source-4
  - source-5
  - source-6
  - source-10
  - source-11
  - source-12
- assessment_id: organism-and-assay-scope
  area: evidence
  topic: Growth, reconstitution and unresolved primary details
  outcome: supported
  summary: OK-70-fl/DSM636 growth and J10-fl primer-reference roles remain distinct.
    Anaerobic phototrophic cultivation is not a universal enzyme oxygen restriction.
    In-vitro reconstitution, gene cotranscription and partial pathway genes do not
    establish whole-cell flux, a common regulator or complete autotrophy. Mct mechanistic-intermediate
    proposals and uninspected NMR details remain explicit limits.
  target_ids:
  - traitmech:000023
  evidence_ids:
  - source-1
  - source-20
  - source-21
  - source-4
- assessment_id: grouped-steps
  area: graph
  topic: Bounded secondary-supported sequences
  outcome: supported
  summary: methylmalonyl_rearrangement groups epimerase and mutase; succinyl_to_malyl
    groups CoA transfer with malate recycling through succinate oxidation and fumarate
    hydration. These are carbon/CoA pathway projections supported by Berg and the
    primary diagram, not single enzymes or newly inspected primary studies of each
    component.
  target_ids:
  - traitmech:000023
  evidence_ids:
  - source-35
  - source-1
  - source-36
  - source-28
  - source-15
- assessment_id: source-and-validation
  area: provenance
  topic: Evidence integrity and completed checks
  outcome: supported
  summary: Thirty-seven source originals and immutable local-library objects plus
    73 excerpt occurrences were checked. Guarded mutation, append-only history, 18
    maintained validation/regeneration commands, the live MMC example audit and exact-source
    full QC passed. Drive publication remains pending and this is an author self-review.
  target_ids:
  - traitmech:000023
  evidence_ids:
  - source-1
  - source-20
  - source-21
  - source-35
  - source-4
findings: []
actions: []
links:
- research/three-hydroxypropionate-bicycle-causal-research-2026-12-12.md
- research/three-hydroxypropionate-bicycle-causal-sources-2026-12-12.json
- history/records/three_hydroxypropionate_bicycle/2026-12-12T104733Z-codex-6ac0cf.yaml
limitations:
- The complete bicycle and the two-bicarbonate first loop have distinct boundaries.
  GO0043427 describes the first loop only.
- PCS2002 is primary abstract only; full Methods, exact strain and detailed controls
  remain unavailable.
- The 2009 main narrative and figure 1/4 pixels were inspected; its supplement, detailed
  NMR assignments and raw data were unavailable.
- MCR2002 main narrative and Methods were read; its figures and table cells were not
  independently inspected. A semialdehyde intermediate is supported without authentic-standard
  identification of the transient peak.
- Grouped epimerase/mutase and succinyl-to-malyl sequences use secondary pathway evidence
  corroborated by the primary diagram; individual enzyme mechanisms remain outside
  this graph.
- Seven selected reference-ion equations are balanced; first-loop cofactor projections,
  assay speciation and total cellular energy are not complete equations.
- ACC/PCC role nodes do not establish one universal bifunctional enzyme or two distinct
  polypeptides. Gene proximity, partial pathway genes and in-vitro activity are not
  whole-cell flux or a common regulator.
- All source originals and local library objects were verified; Drive publication
  remains pending and is not reported as shared.
- Previously retained CBORG budget failures are preserved. No paid research, independent
  review, PR or merge is claimed.
tags:
- microbiology
- carbon-fixation
- three-hydroxypropionate-bicycle
- reaction-chemistry
- primary-evidence
```
