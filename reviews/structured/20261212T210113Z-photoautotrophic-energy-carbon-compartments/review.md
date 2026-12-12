# Photoautotrophic: energy, carbon assimilation and compartment effects

- Review: 20261212T210113Z-photoautotrophic-energy-carbon-compartments
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T20:03:00Z
- Finished UTC: 2026-12-12T21:01:13Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess separate light-reaction energy supply, CBB chemistry and source-specific carbonic-anhydrase effects. Preserve differences between canonical biochemistry, engineered whole-cell physiology, recombinant isotope-exchange assays and compartment-model interpretations.

## Scope And Provenance

Complete representative graph, definition/source, canonical example, versioned protein reference, evidence, discussion, history and affected generated products.

Selection: One complete physiology record, not sampled edges or a bulk cohort.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6d07549962f3fa8e9514edeac32ca7abf8f2b7d9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000656 | data/traits/physiology/photoautotrophic.yaml | maintained | photoautotrophic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000656 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000656 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1000656 | Public review inputs match the exact committed regular-file blobs. |
| derived-products | passed | True | METPO:1000656 | Graph/search fields and unchanged definition text agree across record and rendered indexes. Unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | METPO:1000656 | Twenty-six originals and immutable local library records verified; publication pending is not shared. |
| candidate-science | passed | True | METPO:1000656 | Forty-five exact evidence occurrences and full graph, predicate, anchor and grounding audits passed. |
| focused-uniprot | passed | True | METPO:1000656 | P16033 passed the maintained live audit. The Kazusa component reference does not authenticate every experimental stock. Inactive CsoSCA accessions were not added as examples. |

## Scientific And Domain Assessments

### Light energy and inorganic carbon

identity: supported. Targets: METPO:1000656.

The broad definition remains unchanged; primary Synechocystis physiology replaces the prior definition citation and supports the consolidated PCC6803 canonical example. Glucose-free growth, citrate removal, bicarbonate incorporation into sucrose and light-dependent oxygen release are distinct endpoints. The graph is representative, not a universal PSII/PSI/CBB/carboxysome requirement. Removing the unassessed Chlorobaculum example does not establish its incapability.

### Water oxidation, electron transfer and ATP/NADPH supply

graph: supported. Targets: METPO:1000656.

Separate processes represent PSII water oxidation, electron transfer through the canonical carrier/PSI/FNR route, proton-motive-force generation and ATP synthesis. ATP and NADPH are distinct chemical products. D1 is a component of PSII rather than an entire catalytic complex. The Anbudurai abstract supports donor-side function but does not authenticate all experimental constructs. No direct PSII-to-NADP reduction or complete organism-matched proton/ATP budget is claimed.

### Rubisco reaction, reduction and acceptor regeneration

graph: supported. Targets: METPO:1000656.

The functional enzyme catalyzes a separately represented carboxylase activity; protein, molecular function and the complete CBB pathway have distinct identities. CO2, RuBP and water inputs and 3-phosphoglycerate/hydron outputs follow the reference reaction in its biological direction. The CBB pathway uses ATP and NADPH, produces reduced carbon and regenerates RuBP. Its contribution to photoautotrophic growth is distinct from direct biomass output. Berg supplies secondary biochemical context; native GO reverse display order and plant-centered terminology do not redefine microbial chemistry. Reference forms are not measured assay speciation or a full net model.

### Reversible CA chemistry and source-specific regulation

evidence: supported. Targets: METPO:1000656.

CsoSCA enables reversible CA activity in the represented alpha-carboxysome context. Pulsford measures isotope exchange in truncated, E. coli-expressed Cyanobium and H. neapolitanus constructs. RuBP-dependent activation and mutant results support Cyanobium allostery without establishing net dehydration, native carbon-fixation flux or growth benefit. The H. neapolitanus comparator is not similarly dependent. The exact switching mechanism remains open, and modeled pH effects do not prove substantial Rubisco-rate enhancement. No universal oxygenase-suppression percentage is retained.

### Separate whole-cell inorganic-carbon endpoints

evidence: supported. Targets: METPO:1000656.

The complete Price-Badger abstract supports induced heterologous human CAII in PCC7942 with reduced internal Ci accumulation, increased apparent photosynthetic Ci requirement and earlier CO2-efflux onset. These are separate endpoints. Ethoxyzolamide reversal supports CA involvement without exhaustive specificity proof. Compartment and diffusion interpretations are distinguished from directly measured effects; there is no claim of larger steady-state efflux, native growth defect, direct luminal CO2 or universal cytoplasmic-CA harm. Full-paper access failures and metadata conflicts are preserved.

### Component reference, inactive accession chain and local identity

grounding: supported. Targets: METPO:1000656.

P16033 entry188/sequence1 is a reviewed Kazusa D1 reference with psbA2/psbA3 context, precursor/mature-chain boundaries and a proteome link, not an authenticated historical stock. Functional Rubisco remains reviewed label-only because IPR033966 includes noncarboxylating relatives. Native B5ILN4 demerged to deleted A0ACD6B9N8; neither is an active example, and deletion does not refute the RefSeq-identified biochemical construct or prove all mappings absent. Carboxysome ORGANELLE matches schema scope. Incident light is locally reviewed without an emission-quality PATO identity; mapping owners, ontology lock and PMF proposal placeholder remain.

### Representative mechanisms and unresolved alternative routes

completeness: supported. Targets: METPO:1000656.

All 43 edges are assessed. Engineered/evolved PSI-less growth qualifies an unconditional two-photosystem requirement, but proposed reverse NDH-1 transfer is not recast as an established pathway. FusA effects depend on background; LmbP effects and oxidase/proton allocations remain hypothetical or modeled, and ndhB was incompletely segregated. Whole-cell growth, canonical chemistry and separate CA experiments do not constitute one matched ATP/carbon/transport budget. Other fixation routes and lineages remain outside this graph.

### Exact sources, guarded write and generated products

provenance: supported. Targets: METPO:1000656.

Twenty-six selected originals and immutable local library records plus forty-five exact evidence occurrences are retained. The guarded event and append-only history accompany maintained regeneration, focused protein checks, exact product checks and full source-commit QC. Publication is pending and is not reported as shared. Prior CBORG and Elsevier failures were respected without policy changes or retries; web leads were followed by native validation. No paid research, independent review or status promotion is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | DOI:10.1038/s41467-026-74903-2; https://www.nature.com/articles/s41467-026-74903-2.pdf | supports | All 15 pages of the original publisher PDF were visually inspected, including title/date/abstract, complete Introduction/Results/Discussion/Methods, Figures 1-7, Tables 1-3, references and rights notice; layout text was cross-checked. Supplementary figures/tables, reporting summary, source-data spreadsheets, raw sequencing/proteomics repositories and individual construct sequences were not acquired or independently reanalysed. |
| source-2 | source:uniprot:P16033-json; https://rest.uniprot.org/uniprotkb/P16033.json | context_only | Inspected native accession/status, names, taxon/strain, both gene/locus entries, entry and sequence versions, complete 360-aa sequence, chain/propeptide features, protein-existence level, function/subunit/PTM summaries, Proteomes/InterPro/PDB cross-references, and all nine reference titles with selected DOI/PMID links. No original structures or causal experiments were inspected through this database entry. |
| source-3 | DOI:10.1073/pnas.91.17.8082; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8058761+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native Europe PMC MED abstract and bibliographic/access metadata inspected. Original full Methods/results/figures, growth and assay conditions, construct sequences, detection limits and raw data were not inspected. Publisher/institutional PDF access failures are retained separately; no remote-library absence is inferred from the generic get failure. |
| source-4 | GO:0009523; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009523 | context_only | Complete returned GO term inspected: exact identifier/label, defining ontology, nonobsolete status, cellular-component namespace, definition, taxonomic exclusions, definition citations and links. No primary literature body or ontology ancestry expansion was inspected through this response. |
| source-5 | CHEBI:15422; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422 | context_only | Native identifier, active status, label, definition when present, formula, charge, stereochemical structure and cross-references inspected. The reference form does not establish measured assay speciation, concentration, flux or a balanced complete cellular reaction. |
| source-6 | GO:0006754; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006754 | context_only | Complete native term identity, definition, namespace, nonobsolete status, synonyms, annotations and citations inspected; linked hierarchy pages and cited originals were not acquired through this response. |
| source-7 | DOI:10.1128/AEM.02473-10; https://pmc.ncbi.nlm.nih.gov/articles/PMC3067309/ | context_only | Complete PMC narrative lines 64-233, abstract and all six figure captions read from retained line-numbered web text. Publisher abstract and initial CBB narrative independently corroborate identity and core text. Source images, linked papers and full native XML/PDF were not inspected; the original ladder body was a CAPTCHA and was rejected. |
| source-8 | doi:10.1126/sciadv.adk7283; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11086599/fullTextXML | supports | Native JATS abstract, complete Introduction, Results, Discussion and Methods (sec1-sec21), and all five main figure captions read. Main figure pixels, supplemental PDF/data, deposited structures and trajectories were not independently inspected or reanalyzed. |
| source-9 | source:interpro:IPR033966-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR033966/ | context_only | Complete native JSON identity, description, namespace or family scope, hierarchy and cross-references read. Database membership or definition is not primary phenotype evidence. |
| source-10 | source:ols:GO0019253-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019253 | context_only | Complete native JSON identity, description, namespace or family scope, hierarchy and cross-references read. Database membership or definition is not primary phenotype evidence. |
| source-11 | source:ols:GO0016984-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016984 | context_only | Complete native JSON identity, description, namespace or family scope, hierarchy and cross-references read. Database membership or definition is not primary phenotype evidence. |
| source-12 | source:ols:GO0004089-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004089 | context_only | Native term identity, active status, definition, namespace or formula/charge, stereochemical structure and cross-references read. Chemical reference form is not measured assay speciation. |
| source-13 | source:ols:GO0031470-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0031470 | context_only | Native term identity, active status, definition, namespace or formula/charge, stereochemical structure and cross-references read. Chemical reference form is not measured assay speciation. |
| source-14 | source:ols:CHEBI17544-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17544 | context_only | Native term identity, active status, definition, namespace or formula/charge, stereochemical structure and cross-references read. Chemical reference form is not measured assay speciation. |
| source-15 | source:ols:CHEBI57870-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57870 | context_only | Native term identity, active status, definition, namespace or formula/charge, stereochemical structure and cross-references read. Chemical reference form is not measured assay speciation. |
| source-16 | source:ols:CHEBI58272-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58272 | context_only | Native term identity, active status, definition, namespace or formula/charge, stereochemical structure and cross-references read. Chemical reference form is not measured assay speciation. |
| source-17 | DOI:10.1104/pp.91.2.505; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A16667062+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native primary abstract, bibliographic identity and access metadata were read. Detailed Methods, figures, original scanned pages, quantitative fits and external protocols are not yet inspected. EuropePMC reports inPMC=N/inEPMC=N and omits a PMCID, while web discovery identifies PMC1062030; those conflicting access fields are retained rather than treated as proof of absent full text. Accessibility is not an open reuse license. |
| source-18 | source:ols:GO0045259-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-19 | source:ols:CHEBI16474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16474 | context_only | Native term identity, active status, definition, namespace or formula/charge, stereochemical structure and cross-references read. Chemical reference form is not measured assay speciation. |
| source-20 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379 | context_only | Native OLS chemical identity, definition, formula and charge reread for respiratory chemistry. This reference form does not establish exact magnesium binding, protonation in the assay, turnover rate, chemical-product measurement or in vivo flux. |
| source-21 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Retained native ChEBI water entry read in full, with H2O, zero charge and matching InChI. Original provider retrieval time is unavailable in the selected registration; its library import time is kept separate. No current release upgrade, independently measured water product or exact assay speciation is inferred. |
| source-22 | source:obo:pato-2025-05-14-obo; https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo | context_only | Exact full PATO snapshot matches the unchanged lock. Selected PATO:0001717 stanza was read for identifier, label, definition, parent and obsolete flag; no manual review of all terms is claimed. |
| source-23 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Retained native chemical identity, formula and charge; reference form does not establish assay speciation or biological flux. |
| source-24 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378 | context_only | Retained native chemical identity, formula and charge; reference form does not establish assay speciation or biological flux. |
| source-25 | source:uniprot:B5ILN4-json; https://rest.uniprot.org/uniprotkb/B5ILN4.json | context_only | Complete 234-byte native inactive-entry response read. It provides the demerge destination A0ACD6B9N8 and UniParc identity UPI000180540D but no current sequence, organism or entry versions. The historical B5ILN4 web/PDB lead is not accepted as an active protein example. |
| source-26 | source:uniprot:A0ACD6B9N8-json; https://rest.uniprot.org/uniprotkb/A0ACD6B9N8.json | context_only | Complete 260-byte native response read. The successor named by B5ILN4 is inactive, deleted for reference-proteome policy, and retains UniParc UPI000180540D. No current sequence, taxon, entry versions or further successor are supplied. This is a database-status finding, not evidence against the primary biochemical experiment or proof that no other active sequence exists. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off, paid research, delegation, PR, merge or mapping-status promotion.
- The broad trophic definition, identifier, related synonyms, hierarchy and REVIEWED disposition are retained. Its supporting citation and canonical example are replaced by inspected primary physiology. The cyanobacterial graph is representative; anoxygenic alternatives are outside scope, and removal of the prior Chlorobaculum example is not evidence that the organism lacks photoautotrophy.
- The canonical light-reaction route, Synechocystis growth experiments, recombinant Cyanobium CsoSCA biochemistry and Synechococcus PCC7942 ectopic-CA physiology are separate biological contexts. No organism-matched complete ATP/NADPH, carbon, transport or enzyme-flux budget is claimed.
- Ludwiczak 2026 original publisher PDF was previously inspected visually on all 15 pages, including main text, figures, tables and Methods; its exact bytes and rendered text were reverified for reuse. Supplementary construct/segregation material, source-data spreadsheets and deposited raw omics data were not acquired or independently reanalysed. The paper was published 10 July 2026.
- Glucose-free growth, citrate removal, bicarbonate-label incorporation into sucrose and light-dependent net oxygen release support the engineered/evolved PSI-less phenotype. PSII-specific artificial-acceptor assays are distinct from net cellular release, and PSII activity alone does not establish sustained autotrophic growth. Sucrose is a downstream carbon product, not a direct one-step CBB output.
- FusA substitution effects depend on the pre-existing genetic background; natural PSI-less photoautotrophy is not established. The ndhB disruption was incompletely segregated, and reverse NDH-1 transfer, oxidase allocation, FusA/LmbP molecular effects and quantitative proton/ATP partitions remain proposed or model-based. The graph does not convert those hypotheses into an established alternative reaction sequence.
- P16033 entry 188/sequence 1 is a reviewed Kazusa D1 component reference with psbA2/psbA3 context, not the complete PSII complex or authentication of every historical mutant stock. The Anbudurai 1994 complete native abstract supports D1 membership and donor-side function; detailed original Methods, construct sequences, figures and exact isoform assignments were not inspected.
- Berg 2011 supplies secondary biochemical context for CBB carboxylation, reduction and regeneration. Its retained PMC narrative and six figure captions were inspected; original image pixels and native XML/PDF were not. The historical pathway inventory and organism distributions are not treated as a current exhaustive list or universal rule.
- Native GO:0016984 displays the reaction in the reverse direction from biological carboxylation. GO:0019253 supplies shared pathway identity, while its plant-centered definition and problematic intermediate names are not adopted as microbial chemistry. IPR033966 includes noncarboxylating relatives and does not identify the entire functional Rubisco enzyme. Chemical reference forms do not establish assay speciation; the graph is not a complete net stoichiometric model.
- Pulsford 2024 native JATS main text, Methods and five figure captions were inspected. Figure pixels, supplemental data, deposited structures and trajectories were not independently inspected or reanalysed. The enzyme constructs lack 116 N-terminal residues for Cyanobium and 49 for H. neapolitanus and were expressed in E. coli; native encapsulation is not established by the soluble recombinant assays.
- CsoSCA MIMS measures oxygen-isotope exchange, not net dehydration, carbon fixation or biomass production. RuBP activation and targeted mutants support source-specific allostery in the truncated Cyanobium construct; the H. neapolitanus comparison is not similarly dependent. The exact allosteric switch remains unresolved, and the reaction-diffusion model did not establish a substantial Rubisco-rate or native growth benefit.
- The primary CsoSCA construct is identified as RefSeq WP_071778263.1. Native UniProt B5ILN4 demerged to A0ACD6B9N8, whose complete response reports deletion for reference-proteome policy; both retain UniParc UPI000180540D. Neither is an active protein example. This database-status finding does not refute the biochemical result or prove no other active mapping exists. PDB 8THM is a separate truncated recombinant structure.
- Price and Badger 1989 is supported by its complete native Europe PMC abstract and identity metadata. Original Methods, figures and detailed quantitative controls were not acquired: publisher and indexed-mirror PDF routes returned HTTP403, while the PMC response was a browser challenge and was never executed. Native access metadata omits the web-discovered PMCID; that conflict is retained, not treated as proof of absent full text.
- The PCC7942 perturbation expresses heterologous human CAII. Increased apparent inorganic-carbon requirement, reduced internal Ci accumulation and shorter lag to CO2 efflux are separate endpoints. Ethoxyzolamide reversal supports CA involvement without exhaustive inhibitor-specificity proof. These results do not establish a larger steady-state efflux, a measured native growth defect, direct luminal CO2 or universal harm from every cytoplasmic CA. Compartment/diffusion interpretations are distinguished from direct measurements.
- Carboxysome ORGANELLE typing follows the schema microbial-subcellular-structure scope. Incident light is reviewed locally without the emission-quality PATO identity. Functional protein classes and compartment-specific activity labels remain explicit. Shared mapping owners, the ontology lock and the METPO proton-motive-force proposal placeholder are preserved.
- 26 selected originals and immutable local library records verified; 26 publication receipts pending. Pending is not shared. Empty local catalogs and generic get failures do not establish remote absence. Original bodies, acquisition snapshots and failed access responses remain in durable private storage.
- Retained CBORG Tavily/Valency/Context7 budget failures and Elsevier429 were respected without retries. Web search supplied selected identity/access leads, followed by native source validation. No library limits, timeouts or pinned implementation changed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T210113Z-photoautotrophic-energy-carbon-compartments
kind: record
repository: culturebotai/TraitMech
title: 'Photoautotrophic: energy, carbon assimilation and compartment effects'
started_at: '2026-12-12T20:03:00Z'
finished_at: '2026-12-12T21:01:13Z'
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
summary: Assess separate light-reaction energy supply, CBB chemistry and source-specific
  carbonic-anhydrase effects. Preserve differences between canonical biochemistry,
  engineered whole-cell physiology, recombinant isotope-exchange assays and compartment-model
  interpretations.
source:
  git_revision: 6d07549962f3fa8e9514edeac32ca7abf8f2b7d9
  state: git_commit
  inputs:
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: fc4ac75f003d02e2de2d63ca7457db7372fd3b50efb501f675b69eb0d941868a
    role: context
  - path: app/dashboard/priority.json
    sha256: 10f916c65d4a99f9ef06ae33c0f90207580430be36abcdd939c7d5b1f8cb1f6e
    role: context
  - path: app/discussions/data.js
    sha256: cdd3813d6fee0cf5edd00c33293acf999e23b8adcbd63663c01f4f494ffc83f0
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/calvin_benson_bassham_cycle.yaml
    sha256: 7a3b165d2dd73147fc4c1e486067c35764f7542ba3f1a1d1e71498ccc78904b6
    role: context
  - path: data/traits/metabolism/carbon_fixation.yaml
    sha256: 4e08f462ab68dd7144bd702221ed40513cf8ff7879e2d7e32e358715578bbbb9
    role: context
  - path: data/traits/metabolism/oxygenic_photosynthesis.yaml
    sha256: 4ea59c7a2af2df539a95435bf533f42ee424715d8c5da6048cc9cd3de2d2f54a
    role: context
  - path: data/traits/physiology/photoautotrophic.yaml
    sha256: 303c7686cc0dc8a43aa88fa8412694957038dd0a9d165bc13743837e7310933a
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
  - path: history/records/photoautotrophic/2026-12-12T204449Z-codex-a74910.yaml
    sha256: cfd61f6369527338a46f3ef20170418f1937bfbffa400738730becfcf88ea8fe
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: mappings/trait_exact_match_review.tsv
    sha256: 448450df495cc65e8dcbe419ba6d761d0beb0fe01a9ae3130316102290324f2d
    role: context
  - path: pages/browse.html
    sha256: c1851aed59d8b0bc2bc9e4d79568237d6b14446ab205981e9c10d4fcb24c4343
    role: context
  - path: pages/category/physiology.html
    sha256: cc47508a4f0cf6a8949bca08d50f1d2a53ca617815b0a3a16dcd5fabc9a4c21e
    role: context
  - path: pages/data/traits.json
    sha256: 5b4094ba0732992dc18c422a0c34521679434f1beaa91fc49ec813fc5244feee
    role: context
  - path: pages/traits/physiology/photoautotrophic.html
    sha256: 6111cf471197b63397c4ffb1a6c7ea78fa17e00b92ba0a979935552e06d851ae
    role: context
  - path: proposals/metpo_traitmech_v3/metpo_proposal_classes_robot.tsv
    sha256: 1a1cc789782cfae195c1fc81ddaf848d06d162c7434d94cceb66838de98ab6fa
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 77ba193a9c46e4dde5f79a5d1aac5d3ec39762e0b1a8d2b2f1b749d1ec9bab4f
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 57ca36371ce1a23e715742d943b8ad52785f6ab1ffb6be40aa3b5e86d52dd17d
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 6aba401ff53cd96cbdeac43baf6ac30cf23199d030a196f34a4baf5fc853c984
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 8ca3110415d8746295dcea73b40e00c196b9d263ccef6ab7aca3428b6e2072c6
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: f8ef586d20d32265236204650ac780703b3fcc9ab5a9e002edf7c2a5579d55ca
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: dd159c12442c670c4b9752ea9319fe55931cb7c521faeacfbc9039a0e26f54cc
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: db1bae23fdf15e2e7c494ef3455a51a0695af144e83bb5c7a8463059bf7883f9
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 44b6f6c9deda0c0ddea6d6fe5bda06e695e3295a6cb21f0b020d291ca20679f4
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 227fd58d22868fe3900f06003a141bb89371561cb739a21c824c576e8a916fb1
    role: context
  - path: research/carbon-fixation-cbb-causal-sources-2026-12-12.json
    sha256: 09214c0951e7955473da48158bd004f55968717a15474aa51259288497bc1ec9
    role: context
  - path: research/oxygenic-photosynthesis-causal-sources-2026-12-12.json
    sha256: a8988fe8693a967eceb5769ecdbf9b8d779fa0f2a1226a8c6414264869af082f
    role: context
  - path: research/photoautotrophic-causal-research-2026-12-12.md
    sha256: 77a095de81c75b4d662496b3865a5a9f491e213167d2d67ca855341690d73ddb
    role: context
  - path: research/photoautotrophic-causal-sources-2026-12-12.json
    sha256: 597d88b7103a9c995d6eeb129019b5754f19cccb6bf2c63af3eafe0a66d6c282
    role: context
  - path: research/traits/physiology/photoautotrophic-deep-research-falcon.md
    sha256: f199d810479d08ff8f4718f97c03799e35429472340f09d76afb9903fd9976e5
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
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: METPO:1000656
  path: data/traits/physiology/photoautotrophic.yaml
  label: photoautotrophic
  kind: maintained
  ownership_note: Authorized guarded curation of one physiology record; broad definition,
    identifier, hierarchy and REVIEWED disposition retained.
scope:
  description: Complete representative graph, definition/source, canonical example,
    versioned protein reference, evidence, discussion, history and affected generated
    products.
  selection: One complete physiology record, not sampled edges or a bulk cohort.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000656
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other photoautotrophic implementations
    reason: The representative cyanobacterial graph does not exhaust anoxygenic routes,
      carbon-fixation pathways or natural lineages.
  - target: Uninspected source material
    reason: Source-specific limits include supplementary data, raw datasets and some
      figure pixels; all original Ludwiczak PDF pages were previously inspected.
  - target: Global mapping owners
    reason: Incident-light and functional-enzyme grounding are reviewed locally without
      altering shared owners or the locked ontology snapshot.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000656
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - METPO:1000656
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match the exact committed regular-file blobs.
  target_ids:
  - METPO:1000656
  command: uv run --offline python .temp/causal-20261210/inspect_pauto_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Graph/search fields and unchanged definition text agree across record and
    rendered indexes. Unrelated protein uses, mapping owners and ontology lock are
    preserved.
  target_ids:
  - METPO:1000656
  command: uv run --offline python .temp/causal-20261210/verify_pauto_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twenty-six originals and immutable local library records verified; publication
    pending is not shared.
  target_ids:
  - METPO:1000656
  command: uv run --offline python .temp/causal-20261210/verify_pauto_sources_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Forty-five exact evidence occurrences and full graph, predicate, anchor
    and grounding audits passed.
  target_ids:
  - METPO:1000656
  command: uv run --offline python .temp/causal-20261210/check_pauto_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: P16033 passed the maintained live audit. The Kazusa component reference
    does not authenticate every experimental stock. Inactive CsoSCA accessions were
    not added as examples.
  target_ids:
  - METPO:1000656
  command: uv run --offline python .temp/causal-20261210/run_pauto_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: DOI:10.1038/s41467-026-74903-2
  locator: https://www.nature.com/articles/s41467-026-74903-2.pdf
  accessed_at: '2026-12-12T20:33:46.397323Z'
  support: supports
  summary: All 15 pages of the original publisher PDF were visually inspected, including
    title/date/abstract, complete Introduction/Results/Discussion/Methods, Figures
    1-7, Tables 1-3, references and rights notice; layout text was cross-checked.
    Supplementary figures/tables, reporting summary, source-data spreadsheets, raw
    sequencing/proteomics repositories and individual construct sequences were not
    acquired or independently reanalysed.
  snapshot_sha256: c40e19e210c583d998a858caae208bf5a13781e56c6e6e4ae5bea7c0fc7625ba
- evidence_id: source-2
  kind: database
  reference: source:uniprot:P16033-json
  locator: https://rest.uniprot.org/uniprotkb/P16033.json
  accessed_at: '2026-12-12T20:33:46.399023Z'
  support: context_only
  summary: Inspected native accession/status, names, taxon/strain, both gene/locus
    entries, entry and sequence versions, complete 360-aa sequence, chain/propeptide
    features, protein-existence level, function/subunit/PTM summaries, Proteomes/InterPro/PDB
    cross-references, and all nine reference titles with selected DOI/PMID links.
    No original structures or causal experiments were inspected through this database
    entry.
  snapshot_sha256: 002d879f5e81a66b28618161fa80d4ce4c4e99e5e4cf256b47628aa6aeaf8a02
- evidence_id: source-3
  kind: primary_source
  reference: DOI:10.1073/pnas.91.17.8082
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8058761+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T20:33:46.399596Z'
  support: supports
  summary: Complete native Europe PMC MED abstract and bibliographic/access metadata
    inspected. Original full Methods/results/figures, growth and assay conditions,
    construct sequences, detection limits and raw data were not inspected. Publisher/institutional
    PDF access failures are retained separately; no remote-library absence is inferred
    from the generic get failure.
  snapshot_sha256: 4ceeb4eca4039e499bac6ad78dbbc88a7c565ecac96767cae2b6b415d0c504f1
- evidence_id: source-4
  kind: database
  reference: GO:0009523
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009523
  accessed_at: '2026-12-12T20:33:46.400384Z'
  support: context_only
  summary: 'Complete returned GO term inspected: exact identifier/label, defining
    ontology, nonobsolete status, cellular-component namespace, definition, taxonomic
    exclusions, definition citations and links. No primary literature body or ontology
    ancestry expansion was inspected through this response.'
  snapshot_sha256: c6ce4061cd8f07d54163d5e699ce3131524be2b6beceadae7ea902d7be730be8
- evidence_id: source-5
  kind: database
  reference: CHEBI:15422
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422
  accessed_at: '2026-12-12T20:33:46.401091Z'
  support: context_only
  summary: Native identifier, active status, label, definition when present, formula,
    charge, stereochemical structure and cross-references inspected. The reference
    form does not establish measured assay speciation, concentration, flux or a balanced
    complete cellular reaction.
  snapshot_sha256: 783618fc6890484fb381de57717b91035e1eed105e7f9f6598de0c3915cfa526
- evidence_id: source-6
  kind: database
  reference: GO:0006754
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006754
  accessed_at: '2026-12-12T20:33:46.401782Z'
  support: context_only
  summary: Complete native term identity, definition, namespace, nonobsolete status,
    synonyms, annotations and citations inspected; linked hierarchy pages and cited
    originals were not acquired through this response.
  snapshot_sha256: 758bdd7b81ddac30d75cb6e6d25e1d4cf9b77f70ad59ff4e74f45f56599220e0
- evidence_id: source-7
  kind: authority
  reference: DOI:10.1128/AEM.02473-10
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3067309/
  accessed_at: '2026-12-12T20:33:46.403292Z'
  support: context_only
  summary: Complete PMC narrative lines 64-233, abstract and all six figure captions
    read from retained line-numbered web text. Publisher abstract and initial CBB
    narrative independently corroborate identity and core text. Source images, linked
    papers and full native XML/PDF were not inspected; the original ladder body was
    a CAPTCHA and was rejected.
  snapshot_sha256: 9a39411e41c3648408867077381ef1f6cf6c583983bced1399d17b273471cce8
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1126/sciadv.adk7283
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11086599/fullTextXML
  accessed_at: '2026-12-12T20:33:46.404777Z'
  support: supports
  summary: Native JATS abstract, complete Introduction, Results, Discussion and Methods
    (sec1-sec21), and all five main figure captions read. Main figure pixels, supplemental
    PDF/data, deposited structures and trajectories were not independently inspected
    or reanalyzed.
  snapshot_sha256: be0e352033ff3b5f12f30210bbce81a46bc523ecacd2ee947c29a2d449b6cbf9
- evidence_id: source-9
  kind: database
  reference: source:interpro:IPR033966-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR033966/
  accessed_at: '2026-12-12T20:33:46.405354Z'
  support: context_only
  summary: Complete native JSON identity, description, namespace or family scope,
    hierarchy and cross-references read. Database membership or definition is not
    primary phenotype evidence.
  snapshot_sha256: 8a6e252b1097e8d8398a92be9f9dd218f767a6126b9038291d9c01796afa125f
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0019253-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019253
  accessed_at: '2026-12-12T20:33:46.405975Z'
  support: context_only
  summary: Complete native JSON identity, description, namespace or family scope,
    hierarchy and cross-references read. Database membership or definition is not
    primary phenotype evidence.
  snapshot_sha256: 1ef3f1183d70f87e6b981b47bdc7534b94c0a2842669e11315e96a8f0282fd71
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0016984-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016984
  accessed_at: '2026-12-12T20:33:46.406475Z'
  support: context_only
  summary: Complete native JSON identity, description, namespace or family scope,
    hierarchy and cross-references read. Database membership or definition is not
    primary phenotype evidence.
  snapshot_sha256: 5552e88a1d39b1d85cfe6a186d4de3adc9b95ec697c9e018e67e77c0b43b1c9b
- evidence_id: source-12
  kind: database
  reference: source:ols:GO0004089-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004089
  accessed_at: '2026-12-12T20:33:46.406984Z'
  support: context_only
  summary: Native term identity, active status, definition, namespace or formula/charge,
    stereochemical structure and cross-references read. Chemical reference form is
    not measured assay speciation.
  snapshot_sha256: ac7d67adcdefc7cc3121c891d0aab592977706e55222f6bfa4febab6c7f9a59f
- evidence_id: source-13
  kind: database
  reference: source:ols:GO0031470-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0031470
  accessed_at: '2026-12-12T20:33:46.407471Z'
  support: context_only
  summary: Native term identity, active status, definition, namespace or formula/charge,
    stereochemical structure and cross-references read. Chemical reference form is
    not measured assay speciation.
  snapshot_sha256: 3cba0bd28ecc849e6f3b4cd79e3259eb770927b889bf429fcb87834543ec0e81
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI17544-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17544
  accessed_at: '2026-12-12T20:33:46.408007Z'
  support: context_only
  summary: Native term identity, active status, definition, namespace or formula/charge,
    stereochemical structure and cross-references read. Chemical reference form is
    not measured assay speciation.
  snapshot_sha256: 331d299a1bd79a90bfb81c1e2e4396df91865b51c27cfdf00a947f6469195f9f
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI57870-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57870
  accessed_at: '2026-12-12T20:33:46.408493Z'
  support: context_only
  summary: Native term identity, active status, definition, namespace or formula/charge,
    stereochemical structure and cross-references read. Chemical reference form is
    not measured assay speciation.
  snapshot_sha256: 9aebddfa6d88efb04b415f7b7a00a602a7e4a08c4ecf2dfd7bddfc7377ad44b3
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI58272-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58272
  accessed_at: '2026-12-12T20:33:46.408988Z'
  support: context_only
  summary: Native term identity, active status, definition, namespace or formula/charge,
    stereochemical structure and cross-references read. Chemical reference form is
    not measured assay speciation.
  snapshot_sha256: bbb13544e2a0d9ce299e65d90afed8dfbc5dbbdc33455a035ef745c56dc52807
- evidence_id: source-17
  kind: primary_source
  reference: DOI:10.1104/pp.91.2.505
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A16667062+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T20:33:46.409474Z'
  support: supports
  summary: Complete native primary abstract, bibliographic identity and access metadata
    were read. Detailed Methods, figures, original scanned pages, quantitative fits
    and external protocols are not yet inspected. EuropePMC reports inPMC=N/inEPMC=N
    and omits a PMCID, while web discovery identifies PMC1062030; those conflicting
    access fields are retained rather than treated as proof of absent full text. Accessibility
    is not an open reuse license.
  snapshot_sha256: 626af6be92e46c5db916d900fd2919240812410f0929d2c0786603e4bd683038
- evidence_id: source-18
  kind: database
  reference: source:ols:GO0045259-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259
  accessed_at: '2026-12-12T20:33:46.410130Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: e98a58c789be65326841bc6ab9e481f1167635e602a5446626326b2f4890db80
- evidence_id: source-19
  kind: database
  reference: source:ols:CHEBI16474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16474
  accessed_at: '2026-12-12T20:33:46.410702Z'
  support: context_only
  summary: Native term identity, active status, definition, namespace or formula/charge,
    stereochemical structure and cross-references read. Chemical reference form is
    not measured assay speciation.
  snapshot_sha256: a1839034f4cd55fb350860ea336b97884d8b7f9cd7cce8f3630a6ce0425ee22c
- evidence_id: source-20
  kind: database
  reference: source:ols:CHEBI15379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379
  accessed_at: '2026-12-12T20:33:46.411404Z'
  support: context_only
  summary: Native OLS chemical identity, definition, formula and charge reread for
    respiratory chemistry. This reference form does not establish exact magnesium
    binding, protonation in the assay, turnover rate, chemical-product measurement
    or in vivo flux.
  snapshot_sha256: fc0387e661cf0642e8e8f3d9887774d972ff60ed592f22b1b9baffb4f27453b9
- evidence_id: source-21
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-12T20:33:46.412163Z'
  support: context_only
  summary: Retained native ChEBI water entry read in full, with H2O, zero charge and
    matching InChI. Original provider retrieval time is unavailable in the selected
    registration; its library import time is kept separate. No current release upgrade,
    independently measured water product or exact assay speciation is inferred.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-22
  kind: database
  reference: source:obo:pato-2025-05-14-obo
  locator: https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo
  accessed_at: '2026-12-12T20:33:46.418432Z'
  support: context_only
  summary: Exact full PATO snapshot matches the unchanged lock. Selected PATO:0001717
    stanza was read for identifier, label, definition, parent and obsolete flag; no
    manual review of all terms is claimed.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: source-23
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-12T20:33:46.419203Z'
  support: context_only
  summary: Retained native chemical identity, formula and charge; reference form does
    not establish assay speciation or biological flux.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
- evidence_id: source-24
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378
  accessed_at: '2026-12-12T20:33:46.419910Z'
  support: context_only
  summary: Retained native chemical identity, formula and charge; reference form does
    not establish assay speciation or biological flux.
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
- evidence_id: source-25
  kind: database
  reference: source:uniprot:B5ILN4-json
  locator: https://rest.uniprot.org/uniprotkb/B5ILN4.json
  accessed_at: '2026-12-12T20:33:46.420395Z'
  support: context_only
  summary: Complete 234-byte native inactive-entry response read. It provides the
    demerge destination A0ACD6B9N8 and UniParc identity UPI000180540D but no current
    sequence, organism or entry versions. The historical B5ILN4 web/PDB lead is not
    accepted as an active protein example.
  snapshot_sha256: 246509c0a23896452821ed3116d710aa99a38f4ad6201c9f1c569d975f2c840e
- evidence_id: source-26
  kind: database
  reference: source:uniprot:A0ACD6B9N8-json
  locator: https://rest.uniprot.org/uniprotkb/A0ACD6B9N8.json
  accessed_at: '2026-12-12T20:33:46.420860Z'
  support: context_only
  summary: Complete 260-byte native response read. The successor named by B5ILN4 is
    inactive, deleted for reference-proteome policy, and retains UniParc UPI000180540D.
    No current sequence, taxon, entry versions or further successor are supplied.
    This is a database-status finding, not evidence against the primary biochemical
    experiment or proof that no other active sequence exists.
  snapshot_sha256: 1eb291afc51f4f72ffa8b4e4c69fd5cf2b38236fd8cd5f405d6214f4fabae276
assessments:
- assessment_id: identity-and-physiology
  area: identity
  topic: Light energy and inorganic carbon
  outcome: supported
  summary: The broad definition remains unchanged; primary Synechocystis physiology
    replaces the prior definition citation and supports the consolidated PCC6803 canonical
    example. Glucose-free growth, citrate removal, bicarbonate incorporation into
    sucrose and light-dependent oxygen release are distinct endpoints. The graph is
    representative, not a universal PSII/PSI/CBB/carboxysome requirement. Removing
    the unassessed Chlorobaculum example does not establish its incapability.
  target_ids:
  - METPO:1000656
  evidence_ids:
  - source-1
  - source-7
- assessment_id: light-reaction-energy
  area: graph
  topic: Water oxidation, electron transfer and ATP/NADPH supply
  outcome: supported
  summary: Separate processes represent PSII water oxidation, electron transfer through
    the canonical carrier/PSI/FNR route, proton-motive-force generation and ATP synthesis.
    ATP and NADPH are distinct chemical products. D1 is a component of PSII rather
    than an entire catalytic complex. The Anbudurai abstract supports donor-side function
    but does not authenticate all experimental constructs. No direct PSII-to-NADP
    reduction or complete organism-matched proton/ATP budget is claimed.
  target_ids:
  - METPO:1000656
  evidence_ids:
  - source-1
  - source-3
  - source-2
  - source-4
  - source-6
  - source-18
  - source-5
  - source-19
  - source-20
  - source-21
- assessment_id: carbon-assimilation
  area: graph
  topic: Rubisco reaction, reduction and acceptor regeneration
  outcome: supported
  summary: The functional enzyme catalyzes a separately represented carboxylase activity;
    protein, molecular function and the complete CBB pathway have distinct identities.
    CO2, RuBP and water inputs and 3-phosphoglycerate/hydron outputs follow the reference
    reaction in its biological direction. The CBB pathway uses ATP and NADPH, produces
    reduced carbon and regenerates RuBP. Its contribution to photoautotrophic growth
    is distinct from direct biomass output. Berg supplies secondary biochemical context;
    native GO reverse display order and plant-centered terminology do not redefine
    microbial chemistry. Reference forms are not measured assay speciation or a full
    net model.
  target_ids:
  - METPO:1000656
  evidence_ids:
  - source-7
  - source-10
  - source-11
  - source-15
  - source-16
  - source-23
  - source-21
  - source-24
- assessment_id: carboxysomal-allostery
  area: evidence
  topic: Reversible CA chemistry and source-specific regulation
  outcome: supported
  summary: CsoSCA enables reversible CA activity in the represented alpha-carboxysome
    context. Pulsford measures isotope exchange in truncated, E. coli-expressed Cyanobium
    and H. neapolitanus constructs. RuBP-dependent activation and mutant results support
    Cyanobium allostery without establishing net dehydration, native carbon-fixation
    flux or growth benefit. The H. neapolitanus comparator is not similarly dependent.
    The exact switching mechanism remains open, and modeled pH effects do not prove
    substantial Rubisco-rate enhancement. No universal oxygenase-suppression percentage
    is retained.
  target_ids:
  - METPO:1000656
  evidence_ids:
  - source-8
  - source-12
  - source-13
  - source-14
  - source-15
  - source-23
  - source-24
- assessment_id: cytosolic-ca-perturbation
  area: evidence
  topic: Separate whole-cell inorganic-carbon endpoints
  outcome: supported
  summary: The complete Price-Badger abstract supports induced heterologous human
    CAII in PCC7942 with reduced internal Ci accumulation, increased apparent photosynthetic
    Ci requirement and earlier CO2-efflux onset. These are separate endpoints. Ethoxyzolamide
    reversal supports CA involvement without exhaustive specificity proof. Compartment
    and diffusion interpretations are distinguished from directly measured effects;
    there is no claim of larger steady-state efflux, native growth defect, direct
    luminal CO2 or universal cytoplasmic-CA harm. Full-paper access failures and metadata
    conflicts are preserved.
  target_ids:
  - METPO:1000656
  evidence_ids:
  - source-17
  - source-12
  - source-13
- assessment_id: proteins-and-grounding
  area: grounding
  topic: Component reference, inactive accession chain and local identity
  outcome: supported
  summary: P16033 entry188/sequence1 is a reviewed Kazusa D1 reference with psbA2/psbA3
    context, precursor/mature-chain boundaries and a proteome link, not an authenticated
    historical stock. Functional Rubisco remains reviewed label-only because IPR033966
    includes noncarboxylating relatives. Native B5ILN4 demerged to deleted A0ACD6B9N8;
    neither is an active example, and deletion does not refute the RefSeq-identified
    biochemical construct or prove all mappings absent. Carboxysome ORGANELLE matches
    schema scope. Incident light is locally reviewed without an emission-quality PATO
    identity; mapping owners, ontology lock and PMF proposal placeholder remain.
  target_ids:
  - METPO:1000656
  evidence_ids:
  - source-2
  - source-9
  - source-25
  - source-26
  - source-8
  - source-13
  - source-22
- assessment_id: coverage-and-limits
  area: completeness
  topic: Representative mechanisms and unresolved alternative routes
  outcome: supported
  summary: All 43 edges are assessed. Engineered/evolved PSI-less growth qualifies
    an unconditional two-photosystem requirement, but proposed reverse NDH-1 transfer
    is not recast as an established pathway. FusA effects depend on background; LmbP
    effects and oxidase/proton allocations remain hypothetical or modeled, and ndhB
    was incompletely segregated. Whole-cell growth, canonical chemistry and separate
    CA experiments do not constitute one matched ATP/carbon/transport budget. Other
    fixation routes and lineages remain outside this graph.
  target_ids:
  - METPO:1000656
  evidence_ids:
  - source-1
  - source-7
  - source-8
  - source-17
- assessment_id: provenance-and-validation
  area: provenance
  topic: Exact sources, guarded write and generated products
  outcome: supported
  summary: Twenty-six selected originals and immutable local library records plus
    forty-five exact evidence occurrences are retained. The guarded event and append-only
    history accompany maintained regeneration, focused protein checks, exact product
    checks and full source-commit QC. Publication is pending and is not reported as
    shared. Prior CBORG and Elsevier failures were respected without policy changes
    or retries; web leads were followed by native validation. No paid research, independent
    review or status promotion is claimed.
  target_ids:
  - METPO:1000656
  evidence_ids:
  - source-1
  - source-8
  - source-17
  - source-25
  - source-26
findings: []
actions: []
links:
- research/photoautotrophic-causal-research-2026-12-12.md
- research/photoautotrophic-causal-sources-2026-12-12.json
- history/records/photoautotrophic/2026-12-12T204449Z-codex-a74910.yaml
limitations:
- Author self-review; no independent or human scientific sign-off, paid research,
  delegation, PR, merge or mapping-status promotion.
- The broad trophic definition, identifier, related synonyms, hierarchy and REVIEWED
  disposition are retained. Its supporting citation and canonical example are replaced
  by inspected primary physiology. The cyanobacterial graph is representative; anoxygenic
  alternatives are outside scope, and removal of the prior Chlorobaculum example is
  not evidence that the organism lacks photoautotrophy.
- The canonical light-reaction route, Synechocystis growth experiments, recombinant
  Cyanobium CsoSCA biochemistry and Synechococcus PCC7942 ectopic-CA physiology are
  separate biological contexts. No organism-matched complete ATP/NADPH, carbon, transport
  or enzyme-flux budget is claimed.
- Ludwiczak 2026 original publisher PDF was previously inspected visually on all 15
  pages, including main text, figures, tables and Methods; its exact bytes and rendered
  text were reverified for reuse. Supplementary construct/segregation material, source-data
  spreadsheets and deposited raw omics data were not acquired or independently reanalysed.
  The paper was published 10 July 2026.
- Glucose-free growth, citrate removal, bicarbonate-label incorporation into sucrose
  and light-dependent net oxygen release support the engineered/evolved PSI-less phenotype.
  PSII-specific artificial-acceptor assays are distinct from net cellular release,
  and PSII activity alone does not establish sustained autotrophic growth. Sucrose
  is a downstream carbon product, not a direct one-step CBB output.
- FusA substitution effects depend on the pre-existing genetic background; natural
  PSI-less photoautotrophy is not established. The ndhB disruption was incompletely
  segregated, and reverse NDH-1 transfer, oxidase allocation, FusA/LmbP molecular
  effects and quantitative proton/ATP partitions remain proposed or model-based. The
  graph does not convert those hypotheses into an established alternative reaction
  sequence.
- P16033 entry 188/sequence 1 is a reviewed Kazusa D1 component reference with psbA2/psbA3
  context, not the complete PSII complex or authentication of every historical mutant
  stock. The Anbudurai 1994 complete native abstract supports D1 membership and donor-side
  function; detailed original Methods, construct sequences, figures and exact isoform
  assignments were not inspected.
- Berg 2011 supplies secondary biochemical context for CBB carboxylation, reduction
  and regeneration. Its retained PMC narrative and six figure captions were inspected;
  original image pixels and native XML/PDF were not. The historical pathway inventory
  and organism distributions are not treated as a current exhaustive list or universal
  rule.
- Native GO:0016984 displays the reaction in the reverse direction from biological
  carboxylation. GO:0019253 supplies shared pathway identity, while its plant-centered
  definition and problematic intermediate names are not adopted as microbial chemistry.
  IPR033966 includes noncarboxylating relatives and does not identify the entire functional
  Rubisco enzyme. Chemical reference forms do not establish assay speciation; the
  graph is not a complete net stoichiometric model.
- Pulsford 2024 native JATS main text, Methods and five figure captions were inspected.
  Figure pixels, supplemental data, deposited structures and trajectories were not
  independently inspected or reanalysed. The enzyme constructs lack 116 N-terminal
  residues for Cyanobium and 49 for H. neapolitanus and were expressed in E. coli;
  native encapsulation is not established by the soluble recombinant assays.
- CsoSCA MIMS measures oxygen-isotope exchange, not net dehydration, carbon fixation
  or biomass production. RuBP activation and targeted mutants support source-specific
  allostery in the truncated Cyanobium construct; the H. neapolitanus comparison is
  not similarly dependent. The exact allosteric switch remains unresolved, and the
  reaction-diffusion model did not establish a substantial Rubisco-rate or native
  growth benefit.
- The primary CsoSCA construct is identified as RefSeq WP_071778263.1. Native UniProt
  B5ILN4 demerged to A0ACD6B9N8, whose complete response reports deletion for reference-proteome
  policy; both retain UniParc UPI000180540D. Neither is an active protein example.
  This database-status finding does not refute the biochemical result or prove no
  other active mapping exists. PDB 8THM is a separate truncated recombinant structure.
- 'Price and Badger 1989 is supported by its complete native Europe PMC abstract and
  identity metadata. Original Methods, figures and detailed quantitative controls
  were not acquired: publisher and indexed-mirror PDF routes returned HTTP403, while
  the PMC response was a browser challenge and was never executed. Native access metadata
  omits the web-discovered PMCID; that conflict is retained, not treated as proof
  of absent full text.'
- The PCC7942 perturbation expresses heterologous human CAII. Increased apparent inorganic-carbon
  requirement, reduced internal Ci accumulation and shorter lag to CO2 efflux are
  separate endpoints. Ethoxyzolamide reversal supports CA involvement without exhaustive
  inhibitor-specificity proof. These results do not establish a larger steady-state
  efflux, a measured native growth defect, direct luminal CO2 or universal harm from
  every cytoplasmic CA. Compartment/diffusion interpretations are distinguished from
  direct measurements.
- Carboxysome ORGANELLE typing follows the schema microbial-subcellular-structure
  scope. Incident light is reviewed locally without the emission-quality PATO identity.
  Functional protein classes and compartment-specific activity labels remain explicit.
  Shared mapping owners, the ontology lock and the METPO proton-motive-force proposal
  placeholder are preserved.
- 26 selected originals and immutable local library records verified; 26 publication
  receipts pending. Pending is not shared. Empty local catalogs and generic get failures
  do not establish remote absence. Original bodies, acquisition snapshots and failed
  access responses remain in durable private storage.
- Retained CBORG Tavily/Valency/Context7 budget failures and Elsevier429 were respected
  without retries. Web search supplied selected identity/access leads, followed by
  native source validation. No library limits, timeouts or pinned implementation changed.
tags:
- microbiology
- photoautotrophic
- light-energy
- calvin-cycle
- carboxysome
- carbonic-anhydrase
- compartmentation
```
