# 3HP/4HB cycle: reactions and enzyme variants

- Review: 20261212T121351Z-threehpfourhb-reactions-and-enzyme-variants
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T11:48:27Z
- Finished UTC: 2026-12-12T12:13:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Resolve the individual 3HP/4HB reactions, distinguish native and homolog assays, and retain measured alternative catalysts while bounding their physiological assignments.

## Scope And Provenance

All 54 nodes and 73 edges, four current protein examples, definition and evidence, canonical examples, source scope, preserved identity fields, provenance and affected products.

Selection: The single 3HP/4HB-cycle record was reviewed without sampling; other carbon-fixation records remain separate.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f5899a7cb1fb1f4ff9a370c709edcf9529ea573d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000024 | data/traits/metabolism/three_hydroxypropionate_four_hydroxybutyrate_cycle.yaml | maintained | 3-hydroxypropionate/4-hydroxybutyrate cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000024 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000024 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000024 | Declared public review inputs match exact committed blobs. |
| derived-products | passed | True | traitmech:000024 | Rendered scientific fields, search record, definition indexes and unrelated protein-audit uses verified. |
| source-integrity | passed | True | traitmech:000024 | Forty-eight originals, immutable library objects, records and pending receipts verified. |
| candidate-science | passed | True | traitmech:000024 | Eighty source-exact excerpts, typed graph, four reference equations and explicit scope checked. |
| focused-uniprot | passed | True | traitmech:000024 | All four current Msed examples passed live checks with zero findings. |
| node-id-repair | passed | True | traitmech:000024 | The initial full corpus audit exposed a grouped-process versus molecular-function node ID collision. A guarded, history-recorded rename preserved all chemistry and evidence; focused audits and subsequent maintained corpus checks passed. |

## Scientific And Domain Assessments

### Carbon additions and acetyl-CoA regeneration

identity: supported. Targets: traitmech:000024.

The pathway-level input/output edges describe two bicarbonate additions and one net acetyl-CoA. The terminal acetoacetyl_cleavage output edge explicitly describes two acetyl-CoA equivalents, one regenerating the acceptor. Concept identifier, hierarchy, synonyms, mapping status and graph ID remain intact. The record definition allows distinct archaeal variants.

### Native Msed evidence and homolog assay limits

graph: supported. Targets: traitmech:000024.

The two carboxylations share the native complex. malonyl_reduction and succinyl_reduction share Msed_0709, with native enrichment/peptide identity distinguished from purified S.tokodaii kinetics. Separate Msed_1993 and Msed_1424 semialdehyde reductions are represented. The native 3HP ligase forms AMP/pyrophosphate; the original recombinant ligase was an engineered homolog. Native Msed_1426 enrichment is distinguished from recombinant ST0480 specificity.

### S/R conversion and adenosylcobalamin-dependent rearrangement

graph: supported. Targets: traitmech:000024.

methylmalonyl_epimerization precedes methylmalonyl_coa_mutase_activity. Recombinant Msed_0639 and coexpressed Msed_0638/Msed_2055 support the sequence, with holoenzyme loading explicit. Sequential HPLC is not independent chiral analysis; metal stimulation and inferred oligomeric assembly are bounded. The mutase GO reaction definition governs over its misleading S-isomer synonym.

### Measured activities versus physiological assignments

graph: supported. Targets: traitmech:000024.

four_hb_activation preserves Msed_0406 and Msed_0394 activity. The 2014 four-protein reconstruction spans five terminal reactions using Msed_0399 twice, not the entire cycle. Later Msed_2001/Msed_1423 assignments use kinetics, abundance and genomic/expression evidence without knockout or direct intracellular flux partition. The fusion remains a measured alternative, and detector PfACS/Ccr chemistry is excluded.

### Selected atom and charge balances and cofactor specificity

graph: supported. Targets: traitmech:000024.

Four actual graph participant sets match independently checked ChEBI equations: epimerization, rearrangement, hydration and thiolysis. Carboxylations were checked for carbon addition only. NAD-favored terminal oxidation produces NADH; the rejected NADP-specific GO0008691 is not used. GO0003857 is broader than C4 and primary assays supply substrate specificity. Mixed reference protonation states, oxidized cofactors and nucleotide omissions preclude a complete pathway balance.

### Typed activities and four current UniProt examples

grounding: supported. Targets: traitmech:000024.

All catalytic GO terms occur on MOLECULAR_FUNCTION nodes; the 14 protein entities remain reviewed label-only functional roles rather than organism-specific identifiers. Native UniProt entries validate four taxon-399549 examples in proteome UP000000242, including current labels and entry/sequence versions. The three carboxylase accessions are component examples rather than individually complete complexes. The maintained grounder proposes no changes.

### Variant, oxygen, metal and physiological limits

evidence: supported. Targets: traitmech:000024.

Msed culture and assay conditions remain distinct from Nmar and S.tokodaii experiments. Neither oxygen preparation/stability observations nor metal content/stimulation establish universal requirements. Modelled active sites and inferred oligomers are not solved structures. Calculated activity contributions and extrapolated rates are not measured intracellular flux. The inspected main-text/caption/table scope and unavailable figure-pixel/supplement/raw-data review are declared per source.

### Evidence integrity and completed checks

provenance: supported. Targets: traitmech:000024.

Forty-eight source originals and immutable local-library objects plus 80 excerpt occurrences were checked. Guarded mutation, append-only history, 18 maintained validation/regeneration commands, four live UniProt example checks and exact-source full QC passed. Two unsuitable ontology candidates were rejected, and the 2014 pathway-table citation error is retained as a provenance limitation. Drive publication remains pending and this is an author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/AEM.04146-13; https://pmc.ncbi.nlm.nih.gov/articles/PMC3993168/ | supports | Complete abstract, main narrative, Methods, four figure captions and both native HTML tables read. Figure pixels, the linked supplement, GEO raw data and cited earlier experiments were not independently inspected. Reported biochemical reconstitution is separate from transcriptomic or earlier whole-cell labeling inference. |
| source-2 | doi:10.1074/jbc.M112.413195; https://pmc.ncbi.nlm.nih.gov/articles/PMC3567653/ | supports | Complete abstract, main narrative, Methods, eight figure captions and all three native HTML tables read. Figure pixels, GEO raw data and cited earlier experiments were not independently inspected. Native catalytic activity, engineered-mutant activity, transcriptomic support and physiological inference remain distinct. |
| source-3 | doi:10.1128/JB.01156-10; https://pmc.ncbi.nlm.nih.gov/articles/PMC3067573/ | supports | Abstract, introduction and Figure 1 caption; culture and extract Methods; enzyme assays, expression, native and recombinant Msed_0399 purification, proteomic and protein-analysis Methods; ligase/dehydratase/hydratase/dehydrogenase findings; M. sedula transcriptomic context; final status section; complete Table 1 with all footnotes. Other organism-specific results were not completely inspected; supplementary material, figure pixels and raw data were not read. |
| source-4 | doi:10.1128/JB.00794-09; https://pmc.ncbi.nlm.nih.gov/articles/PMC2753041/ | supports | Complete abstract, introduction, results, discussion, six figure captions and four native HTML tables including footnotes; culture, all assay, general extract, heterologous-expression and protein-analysis Methods plus purification starting-material descriptions. Detailed chromatography subsections were not all read. Figure pixels, original spectra and earlier cited experiments were not independently inspected. |
| source-5 | doi:10.1128/JB.01593-07; https://pmc.ncbi.nlm.nih.gov/articles/PMC2238213/ | supports | Complete abstract, main narrative, Methods, three figure captions and all four native HTML tables with footnotes read. Figure pixels and the unshown HPLC trace were not inspected. Native M. sedula enzyme, engineered recombinant S. tokodaii construct, coupled detectors and historical pathway hypotheses remain separate. |
| source-6 | doi:10.1128/jb.00068-09; https://pmc.ncbi.nlm.nih.gov/articles/PMC2704735/ | supports | Abstract, introduction, culture/extract and assay Methods, recombinant expression and purification Methods, protein analysis, complete results and discussion, five figure captions and three native HTML tables read. Detailed native chromatography subsections, figure pixels and raw data were not independently inspected. |
| source-7 | doi:10.1128/aem.01312-12; https://pmc.ncbi.nlm.nih.gov/articles/PMC3416614/ | supports | Complete abstract, introduction, main Methods, results and discussion, both native HTML tables with footnotes, and six figure captions read. Figure pixels, supplementary files, underlying microarray data and raw chromatograms were not independently inspected. |
| source-8 | doi:10.3389/fmicb.2020.00354; https://pmc.ncbi.nlm.nih.gov/articles/PMC7078158/ | supports | Complete abstract, introduction, Methods, results, discussion, both figure captions, all five native HTML tables with footnotes, and data-availability statement read. Figure pixels, supplementary tables and raw experimental data were not independently inspected. Numerical extrapolations, enzyme activity and inferred physiological dominance are distinguished. |
| source-9 | doi:10.1128/mSphere.01079-20; https://pmc.ncbi.nlm.nih.gov/articles/PMC7845616/ | supports | Complete abstract, introduction, main Methods, results, discussion, all native HTML tables with footnotes and figure captions read. Figure pixels, supplementary files, raw chromatograms and raw mass spectra were not independently inspected. |
| source-10 | doi:10.3389/fmicb.2021.712030; https://pmc.ncbi.nlm.nih.gov/articles/PMC8287830/ | supports | Complete abstract, introduction, main Methods, results, discussion, all native HTML tables with footnotes and figure captions read. Figure pixels, supplementary files, raw chromatograms and raw mass spectra were not independently inspected. |
| source-11 | doi:10.1046/j.1432-1033.2003.03434.x; https://febs.onlinelibrary.wiley.com/doi/full/10.1046/j.1432-1033.2003.03434.x | supports | Publisher-extracted abstract, complete main narrative and Methods, six figure captions and three tables read through lines 119-317. Native retrieval failed; no native publisher HTML, PDF, figure pixels or original data were obtained. The timestamp is local capture of the extracted representation, not a known provider HTTP retrieval time. |
| source-12 | source:uniprot:A4YD22-json; https://rest.uniprot.org/uniprotkb/A4YD22.json | context_only | Current primary accession, unreviewed status, submitted protein label, ordered locus name, source strain taxon, proteome membership and entry/sequence versions read. This is an organism-specific example, not a generic protein identity or independent proof of catalysis. Primary biochemical studies establish the role. |
| source-13 | source:uniprot:A4YD23-json; https://rest.uniprot.org/uniprotkb/A4YD23.json | context_only | Current primary accession, unreviewed status, submitted protein label, ordered locus name, source strain taxon, proteome membership and entry/sequence versions read. This is an organism-specific example, not a generic protein identity or independent proof of catalysis. Primary biochemical studies establish the role. |
| source-14 | source:uniprot:A4YGI1-json; https://rest.uniprot.org/uniprotkb/A4YGI1.json | context_only | Current primary accession, unreviewed status, submitted protein label, ordered locus name, source strain taxon, proteome membership and entry/sequence versions read. This is an organism-specific example, not a generic protein identity or independent proof of catalysis. Primary biochemical studies establish the role. |
| source-15 | source:uniprot:A4YGC7-json; https://rest.uniprot.org/uniprotkb/A4YGC7.json | context_only | Current primary accession, unreviewed status, submitted protein label, ordered locus name, source strain taxon, proteome membership and entry/sequence versions read. This is an organism-specific example, not a generic protein identity or independent proof of catalysis. Primary biochemical studies establish the role. |
| source-16 | source:ols:CHEBI27762-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A27762 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. This active neutral parent has no textual definition in the inspected OLS response; formula, structure identifiers and synonyms support its identity. It must not be silently treated as a tetraanion. |
| source-17 | source:ols:CHEBI57367-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57367 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-18 | source:ols:CHEBI33190-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A33190 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-19 | source:ols:CHEBI16265-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16265 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-20 | source:ols:CHEBI57326-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57326 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-21 | source:ols:CHEBI28522-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28522 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-22 | source:ols:CHEBI57316-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57316 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-23 | source:ols:CHEBI16724-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16724 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-24 | source:ols:CHEBI57332-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57332 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-25 | source:ols:CHEBI57286-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57286 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-26 | source:ols:GO0043955-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043955 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. The note about a trifunctional Chloroflexus enzyme is historical context; the catalytic reaction also represents the separately characterized Msed ligase, without asserting fusion architecture. |
| source-27 | source:ols:GO0043956-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043956 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. The note about a trifunctional Chloroflexus enzyme is historical context; the catalytic reaction also represents separately characterized Msed enzyme activity, without asserting fusion architecture. |
| source-28 | source:ols:GO0043957-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043957 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. The note about a trifunctional Chloroflexus enzyme is historical context; the catalytic reaction also represents separately characterized Msed enzyme activity, without asserting fusion architecture. |
| source-29 | source:ols:GO0004493-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004493 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-30 | source:ols:GO0004494-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004494 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-31 | source:ols:GO0043721-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043721 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-32 | source:ols:GO0120092-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0120092 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-33 | source:ols:GO0003857-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003857 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-34 | source:ols:GO0003985-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003985 | context_only | Native active identifier, label, definition when available, namespace, synonyms and available formula/charge or reaction cross-references read. Reference chemistry is not measured cellular speciation. Function terms do not impose a universal protein architecture or establish organismal phenotype. |
| source-35 | source:ols:GO0003989-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003989 | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |
| source-36 | source:ols:GO0004658-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004658 | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |
| source-37 | source:ols:GO0015977-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |
| source-38 | source:ols:CHEBI16510-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16510 | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |
| source-39 | source:ols:CHEBI57384-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57384 | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |
| source-40 | source:ols:CHEBI17544-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |
| source-41 | source:ols:CHEBI57288-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |
| source-42 | source:ols:CHEBI57292-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |
| source-43 | source:ols:CHEBI57392-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |
| source-44 | source:ols:CHEBI57287-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |
| source-45 | source:ols:CHEBI57327-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |
| source-46 | source:ols:CHEBI16474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |
| source-47 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |
| source-48 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Reinspected active native identifier, label, definition and available formula/charge or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure intracellular speciation; the NADPH parent must not be silently substituted for a charged cofactor in an atom/charge balance. |

## Limits And Additional Notes

- The graph represents the characterized M. sedula mechanism, not one invariant archaeal enzyme cassette.
- Native enrichment and peptide identification are distinguished from recombinant Msed assays and detailed S.tokodaii homolog measurements; the latter include an engineered 3HP ligase.
- The 2014 four-protein reconstruction spans five terminal reactions, not the whole cycle. PfACS acetate detection and Ccr bicarbonate/NADPH coupling are not native pathway reactions.
- Msed_2001/Msed_1423 physiological assignments are supported without knockout or direct intracellular flux partition. The Msed_0399 fusion and Msed_0394 ligase retain measured activity.
- The selected NAD-specific function is broader than the measured C4 substrate; primary assays provide that specificity. Weak NADP activity is not ruled out.
- Four selected reference-ion reactions balance atoms and charge. Mixed protonation references and omitted cofactors/adenylates preclude a complete balanced graph or universal cellular-energy budget.
- The Hügler 2003 source is retained publisher-text extraction, not native HTML/PDF. Main-text inspection scope varies by paper; figure pixels, supplements and raw data were not independently inspected.
- Native ontology definitions override misleading labels or synonyms. Two unsuitable candidates were rejected with retained evidence.
- All source originals and local library objects were verified; Drive publication remains pending and is not reported as shared.
- Previously retained CBORG budget failures are preserved. No paid research, independent review, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T121351Z-threehpfourhb-reactions-and-enzyme-variants
kind: record
repository: culturebotai/TraitMech
title: '3HP/4HB cycle: reactions and enzyme variants'
started_at: '2026-12-12T11:48:27Z'
finished_at: '2026-12-12T12:13:51Z'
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
summary: Resolve the individual 3HP/4HB reactions, distinguish native and homolog
  assays, and retain measured alternative catalysts while bounding their physiological
  assignments.
source:
  git_revision: f5899a7cb1fb1f4ff9a370c709edcf9529ea573d
  state: git_commit
  inputs:
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: d0104cd3f33c46b4c5c8906e42596ca4c3d1a4283645a020937c9fe8e5a0cd1f
    role: context
  - path: app/dashboard/priority.json
    sha256: ff7e09bbb93cf4bd76c5fd7afff0cf470e3ad8771596fea344b118e3cfda73dd
    role: context
  - path: app/discussions/data.js
    sha256: 9b4d7087f2194caf97aecc070722413256d2277237a89e83f1cbe7bfa2285ac4
    role: context
  - path: data/traits/metabolism/three_hydroxypropionate_four_hydroxybutyrate_cycle.yaml
    sha256: c2f07f07ecc51e9267fd392f702b91d69fe6b57071710bb6ff487460aa54022e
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
  - path: history/records/three_hydroxypropionate_four_hydroxybutyrate_cycle/2026-12-12T115112Z-codex-0d4450.yaml
    sha256: 7882d83c453b24bd323a4e2a270d7c4530ede2f1e5c72c53bc8aa78b481baae3
    role: context
  - path: history/records/three_hydroxypropionate_four_hydroxybutyrate_cycle/2026-12-12T115434Z-codex-b98147.yaml
    sha256: 52c9f09d3b11045f6c4d882d9e2ccbf830d04a834c18cce4df4bc1f7638caf12
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: fc5a35874b8b9b522a04c7e8a5097567a14126be3eb90d8eae8b7d2e62be0661
    role: context
  - path: pages/category/metabolism.html
    sha256: 09bc405a1ba85ed5a26edc976b70051c5a555f3306f2e356e1c546b982a42211
    role: context
  - path: pages/data/traits.json
    sha256: cbf1386aa521ba31fb6781b4b822ffbfd8a8e64d24a30dfe34d483be2483c309
    role: context
  - path: pages/traits/metabolism/three_hydroxypropionate_four_hydroxybutyrate_cycle.html
    sha256: 627aa04a47190326e1c67e1b9cbe57e1ad2d9fd80879bd641295e371ab2e6c67
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 65f99ded2c621ebfb09decda4b76da6406ea0defb08e6a11a4bb003ce2162f77
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 56d2dace90c24c878a1ca83c849825a3984164151f3f084d7de91b568f5e9bcd
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 064584781c5564aab32e3fa1b954b8108aff6e45b81d0ae49556f7aa63ba50df
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 9df26b46348f00e542bc08c3d42928b60e508d40637835ce88354cbc10ac16a5
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 3e8ebb11a3487b95477f4fa94cb24d0301cbbe8f85903e537f3122efc43bd5d5
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 878cb7aabefad53e51cbf28c9070a6b614f90b7aaf32ddaa623e0fcbf5481cb1
    role: context
  - path: research/three-hydroxypropionate-four-hydroxybutyrate-causal-research-2026-12-12.md
    sha256: da26c6cf1a5464ab19394a8a3f6094ff3cd7504d4088dfdd75e04d8b744cf2fd
    role: context
  - path: research/three-hydroxypropionate-four-hydroxybutyrate-causal-sources-2026-12-12.json
    sha256: a60aa0bd1fd046d179d2cb4aa3a80896242573d0524f44903e7cc362c7a2f87d
    role: context
  - path: research/traits/metabolism/three_hydroxypropionate_four_hydroxybutyrate_cycle-deep-research-falcon.md
    sha256: f98dca7aa9a218df7305df16fdcc1538c14f8cbc54fb4b718dbde1a6014a3635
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
- target_id: traitmech:000024
  path: data/traits/metabolism/three_hydroxypropionate_four_hydroxybutyrate_cycle.yaml
  label: 3-hydroxypropionate/4-hydroxybutyrate cycle
  kind: maintained
  ownership_note: Authorized microbiological causal-graph curation; exact target retained
    from frozen inspection.
scope:
  description: All 54 nodes and 73 edges, four current protein examples, definition
    and evidence, canonical examples, source scope, preserved identity fields, provenance
    and affected products.
  selection: The single 3HP/4HB-cycle record was reviewed without sampling; other
    carbon-fixation records remain separate.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000024
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Legacy synonym source authentication
    reason: Synonyms, hierarchy and identifiers preserved; legacy synonym citations
      were not all newly authenticated.
  - target: Figure pixels, supplements and raw experimental data
    reason: Main-text, table and caption inspection scopes are explicit; these additional
      materials were not independently inspected.
  - target: Complete intracellular speciation, whole-cell flux and energetic balance
    reason: The selected experiments and reference chemical identities do not establish
      these quantities.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000024
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000024
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Declared public review inputs match exact committed blobs.
  target_ids:
  - traitmech:000024
  command: uv run --offline python .temp/causal-20261210/inspect_threehpfourhb_final.py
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
  - traitmech:000024
  command: uv run --offline python .temp/causal-20261210/verify_threehpfourhb_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Forty-eight originals, immutable library objects, records and pending receipts
    verified.
  target_ids:
  - traitmech:000024
  command: python .temp/causal-20261210/prepare_threehpfourhb_sources.py inventory
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Eighty source-exact excerpts, typed graph, four reference equations and
    explicit scope checked.
  target_ids:
  - traitmech:000024
  command: uv run --offline python .temp/causal-20261210/check_threehpfourhb_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: All four current Msed examples passed live checks with zero findings.
  target_ids:
  - traitmech:000024
  command: python .temp/causal-20261210/run_threehpfourhb_protein_check.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: node-id-repair
  name: node-id-repair
  status: passed
  required: true
  summary: The initial full corpus audit exposed a grouped-process versus molecular-function
    node ID collision. A guarded, history-recorded rename preserved all chemistry
    and evidence; focused audits and subsequent maintained corpus checks passed.
  target_ids:
  - traitmech:000024
  command: uv run --offline python .temp/causal-20261210/repair_threehpfourhb_node_id.py
    repair --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/AEM.04146-13
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3993168/
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: supports
  summary: Complete abstract, main narrative, Methods, four figure captions and both
    native HTML tables read. Figure pixels, the linked supplement, GEO raw data and
    cited earlier experiments were not independently inspected. Reported biochemical
    reconstitution is separate from transcriptomic or earlier whole-cell labeling
    inference.
  snapshot_sha256: dc45adc84b1c1cf63acf1e46d0570207e8698a79c3c61df954784f173dd9e90a
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1074/jbc.M112.413195
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3567653/
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: supports
  summary: Complete abstract, main narrative, Methods, eight figure captions and all
    three native HTML tables read. Figure pixels, GEO raw data and cited earlier experiments
    were not independently inspected. Native catalytic activity, engineered-mutant
    activity, transcriptomic support and physiological inference remain distinct.
  snapshot_sha256: 77f9dc20c81a4d7fa086f76b11c42b477350252c183703809885366c8ce53b79
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/JB.01156-10
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3067573/
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: supports
  summary: Abstract, introduction and Figure 1 caption; culture and extract Methods;
    enzyme assays, expression, native and recombinant Msed_0399 purification, proteomic
    and protein-analysis Methods; ligase/dehydratase/hydratase/dehydrogenase findings;
    M. sedula transcriptomic context; final status section; complete Table 1 with
    all footnotes. Other organism-specific results were not completely inspected;
    supplementary material, figure pixels and raw data were not read.
  snapshot_sha256: 76887f810c9338af186e04d62214b80f6287ad6ba837c02d04bd683cd216d26f
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/JB.00794-09
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2753041/
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: supports
  summary: Complete abstract, introduction, results, discussion, six figure captions
    and four native HTML tables including footnotes; culture, all assay, general extract,
    heterologous-expression and protein-analysis Methods plus purification starting-material
    descriptions. Detailed chromatography subsections were not all read. Figure pixels,
    original spectra and earlier cited experiments were not independently inspected.
  snapshot_sha256: 8e571dc708c72187a852a8e8e28b577dab17a0e6b54b73cc816e958699cefe73
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/JB.01593-07
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2238213/
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: supports
  summary: Complete abstract, main narrative, Methods, three figure captions and all
    four native HTML tables with footnotes read. Figure pixels and the unshown HPLC
    trace were not inspected. Native M. sedula enzyme, engineered recombinant S. tokodaii
    construct, coupled detectors and historical pathway hypotheses remain separate.
  snapshot_sha256: a182144fdfed4d9950b2d9b864b853b32d8d6388274e8d2550ab2da109c6a3c8
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/jb.00068-09
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2704735/
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: supports
  summary: Abstract, introduction, culture/extract and assay Methods, recombinant
    expression and purification Methods, protein analysis, complete results and discussion,
    five figure captions and three native HTML tables read. Detailed native chromatography
    subsections, figure pixels and raw data were not independently inspected.
  snapshot_sha256: a9ec78c9c6668ba2fecfa91ca0d107e08813d221bdc947d1ae224da0205801e0
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1128/aem.01312-12
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3416614/
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: supports
  summary: Complete abstract, introduction, main Methods, results and discussion,
    both native HTML tables with footnotes, and six figure captions read. Figure pixels,
    supplementary files, underlying microarray data and raw chromatograms were not
    independently inspected.
  snapshot_sha256: 9cf2198fd34ccebfef497efe89b8725fa9247f69e7b1113083199cb5ba20669b
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.3389/fmicb.2020.00354
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7078158/
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: supports
  summary: Complete abstract, introduction, Methods, results, discussion, both figure
    captions, all five native HTML tables with footnotes, and data-availability statement
    read. Figure pixels, supplementary tables and raw experimental data were not independently
    inspected. Numerical extrapolations, enzyme activity and inferred physiological
    dominance are distinguished.
  snapshot_sha256: d4559ac85518f90f4e0723c2d66f9264b1d643ad4eb61a7223ceae1c865f1707
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1128/mSphere.01079-20
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7845616/
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: supports
  summary: Complete abstract, introduction, main Methods, results, discussion, all
    native HTML tables with footnotes and figure captions read. Figure pixels, supplementary
    files, raw chromatograms and raw mass spectra were not independently inspected.
  snapshot_sha256: 93821883224771e8d1dd20ae17a11b7736c14db2a2a5695e1fe34e1704cf95e5
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.3389/fmicb.2021.712030
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC8287830/
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: supports
  summary: Complete abstract, introduction, main Methods, results, discussion, all
    native HTML tables with footnotes and figure captions read. Figure pixels, supplementary
    files, raw chromatograms and raw mass spectra were not independently inspected.
  snapshot_sha256: c80e78534afd3afa905da6d8e84b15a99b59de186ea88b13740aa40b8a336841
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1046/j.1432-1033.2003.03434.x
  locator: https://febs.onlinelibrary.wiley.com/doi/full/10.1046/j.1432-1033.2003.03434.x
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: supports
  summary: Publisher-extracted abstract, complete main narrative and Methods, six
    figure captions and three tables read through lines 119-317. Native retrieval
    failed; no native publisher HTML, PDF, figure pixels or original data were obtained.
    The timestamp is local capture of the extracted representation, not a known provider
    HTTP retrieval time.
  snapshot_sha256: fd74d61dfe0e6aa2289d60ed17e5bbd9c7f4d56c021b890e51d60ac8360ef198
- evidence_id: source-12
  kind: database
  reference: source:uniprot:A4YD22-json
  locator: https://rest.uniprot.org/uniprotkb/A4YD22.json
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Current primary accession, unreviewed status, submitted protein label,
    ordered locus name, source strain taxon, proteome membership and entry/sequence
    versions read. This is an organism-specific example, not a generic protein identity
    or independent proof of catalysis. Primary biochemical studies establish the role.
  snapshot_sha256: d02471d46dbc181757de8360780d90a52bcdcf8a50d8724911e00743826fab36
- evidence_id: source-13
  kind: database
  reference: source:uniprot:A4YD23-json
  locator: https://rest.uniprot.org/uniprotkb/A4YD23.json
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Current primary accession, unreviewed status, submitted protein label,
    ordered locus name, source strain taxon, proteome membership and entry/sequence
    versions read. This is an organism-specific example, not a generic protein identity
    or independent proof of catalysis. Primary biochemical studies establish the role.
  snapshot_sha256: 388c607b0587b94a05ec6e4cf903868f6b53f5164c2803b569598842627c8c69
- evidence_id: source-14
  kind: database
  reference: source:uniprot:A4YGI1-json
  locator: https://rest.uniprot.org/uniprotkb/A4YGI1.json
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Current primary accession, unreviewed status, submitted protein label,
    ordered locus name, source strain taxon, proteome membership and entry/sequence
    versions read. This is an organism-specific example, not a generic protein identity
    or independent proof of catalysis. Primary biochemical studies establish the role.
  snapshot_sha256: 7c8dc9bf1ce6a1d95549a61485193b026f36e8ba64f41d650b780ab17f27c802
- evidence_id: source-15
  kind: database
  reference: source:uniprot:A4YGC7-json
  locator: https://rest.uniprot.org/uniprotkb/A4YGC7.json
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Current primary accession, unreviewed status, submitted protein label,
    ordered locus name, source strain taxon, proteome membership and entry/sequence
    versions read. This is an organism-specific example, not a generic protein identity
    or independent proof of catalysis. Primary biochemical studies establish the role.
  snapshot_sha256: 03cd4ca6df8d0efea8e612f912d7f82887427d979ab204fcaf53d584ae554835
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI27762-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A27762
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype. This active
    neutral parent has no textual definition in the inspected OLS response; formula,
    structure identifiers and synonyms support its identity. It must not be silently
    treated as a tetraanion.
  snapshot_sha256: d1eeb91141334c19f591b025a1e4f11f58194de6df9380c9de71eda7a72f9e9a
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI57367-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57367
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: 24a585d3fde0429b35bcc054f93f8a5f6d5589a73c662d66088521cc0026bd04
- evidence_id: source-18
  kind: database
  reference: source:ols:CHEBI33190-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A33190
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: fd0525b1d8b7f6a4752b2b52367dbf05cc3fdeca1346b2e3882476004adcb106
- evidence_id: source-19
  kind: database
  reference: source:ols:CHEBI16265-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16265
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: 80ddfaf5ac1d4ee64adb8aa17776bee9f07df76e3ea5d0e1e96da722b3493455
- evidence_id: source-20
  kind: database
  reference: source:ols:CHEBI57326-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57326
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: 8c7553e1986e22a8bd4e8d43c11151e0e2be3b99254382056ff2139626f240a4
- evidence_id: source-21
  kind: database
  reference: source:ols:CHEBI28522-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28522
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: 9ad015c4ccc9b0f27f5ad206f28f2d3525ecdff72a34882289882434fbab87e2
- evidence_id: source-22
  kind: database
  reference: source:ols:CHEBI57316-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57316
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: ac2d631a917eb21500cd3c687fbd319a5370c5c4db20714624ab4048360d8bf7
- evidence_id: source-23
  kind: database
  reference: source:ols:CHEBI16724-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16724
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: 939b023b1434c5aeda5e842cf4aeb8855fbc54adc9a545ad0f817598fc0e42f1
- evidence_id: source-24
  kind: database
  reference: source:ols:CHEBI57332-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57332
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: 3137c5dcd648705ed2569b3643751b9449bb07f13911f32feb8b29a386fa5d1b
- evidence_id: source-25
  kind: database
  reference: source:ols:CHEBI57286-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57286
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: b3639c9f31368fa35f7c473c713937adf8440883270bfa5d553facdb69e4aa7d
- evidence_id: source-26
  kind: database
  reference: source:ols:GO0043955-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043955
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype. The note about
    a trifunctional Chloroflexus enzyme is historical context; the catalytic reaction
    also represents the separately characterized Msed ligase, without asserting fusion
    architecture.
  snapshot_sha256: 1940305dd3f817525f1d21c1ee8b9521bbfa762991837d1f34bc84dc0f11d70d
- evidence_id: source-27
  kind: database
  reference: source:ols:GO0043956-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043956
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype. The note about
    a trifunctional Chloroflexus enzyme is historical context; the catalytic reaction
    also represents separately characterized Msed enzyme activity, without asserting
    fusion architecture.
  snapshot_sha256: 73c5e105a5cc1432a13b8b0d9df5319b9f9bf89877ce5a04c25a2aa9ebf20e1c
- evidence_id: source-28
  kind: database
  reference: source:ols:GO0043957-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043957
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype. The note about
    a trifunctional Chloroflexus enzyme is historical context; the catalytic reaction
    also represents separately characterized Msed enzyme activity, without asserting
    fusion architecture.
  snapshot_sha256: 7cac0ed93de5216d5e52fe7a6ad27f4836ea0146114a657cc244bea2c56e3d58
- evidence_id: source-29
  kind: database
  reference: source:ols:GO0004493-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004493
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: b4d36fff46edbf5f4cdf0ed7218fc0eae0909d73f2bd7f9c49139ec31e4cd39f
- evidence_id: source-30
  kind: database
  reference: source:ols:GO0004494-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004494
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: 8a2660ecaa57e433c51f3c067d6137c15871e6b86dfcfab1e6f39efabee4c28e
- evidence_id: source-31
  kind: database
  reference: source:ols:GO0043721-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043721
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: 00402c86639a73076b2bbe34c7829190bb41778cdf2dfd65e9cb07a038f196ed
- evidence_id: source-32
  kind: database
  reference: source:ols:GO0120092-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0120092
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: 48316d66db9b4f5dca1fb03306597e11dfd16249646df98f0c805da6d4c66d09
- evidence_id: source-33
  kind: database
  reference: source:ols:GO0003857-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003857
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: 543c44d9d2316636be7f884bd8d589b842de7ad3ea65522bf45a098e2c145f0a
- evidence_id: source-34
  kind: database
  reference: source:ols:GO0003985-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003985
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Native active identifier, label, definition when available, namespace,
    synonyms and available formula/charge or reaction cross-references read. Reference
    chemistry is not measured cellular speciation. Function terms do not impose a
    universal protein architecture or establish organismal phenotype.
  snapshot_sha256: f43f64fac3c3b9ec05d8608070e8d2dd58469e33b1fbb4e104dd2a8681ebf716
- evidence_id: source-35
  kind: database
  reference: source:ols:GO0003989-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003989
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: 2cc4201a93b1aafdab644289bfb4e0e3710d1e3c434362dcae394a68dccbba0f
- evidence_id: source-36
  kind: database
  reference: source:ols:GO0004658-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004658
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: 033c9de1da335d5b7340121fce2995b6f92281bcfb97605c7ff3c9c35e63563a
- evidence_id: source-37
  kind: database
  reference: source:ols:GO0015977-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: 9f901a7b0863089d148d9c39392f1e8eb7465d07887077199b88d5f00f5b861a
- evidence_id: source-38
  kind: database
  reference: source:ols:CHEBI16510-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16510
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: db33f6a0ea039f7eccdbe3ebb4429fecc2ff4aaf9a6ba267437c6514f858d743
- evidence_id: source-39
  kind: database
  reference: source:ols:CHEBI57384-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57384
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: a84208b96cdc68e24b3e75f7f8ceb444aee686b25548296e21f496227a8f135a
- evidence_id: source-40
  kind: database
  reference: source:ols:CHEBI17544-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: 331d299a1bd79a90bfb81c1e2e4396df91865b51c27cfdf00a947f6469195f9f
- evidence_id: source-41
  kind: database
  reference: source:ols:CHEBI57288-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: 0aa0a79c001cf9d15a758c056d997ce762fa387e7d9c4acbd6e568b20b9547fa
- evidence_id: source-42
  kind: database
  reference: source:ols:CHEBI57292-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: 19e8586651e118ab2a9713e6d8e1adeb560a063a465e96b3e322b1d5db937cc2
- evidence_id: source-43
  kind: database
  reference: source:ols:CHEBI57392-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: 661e497a943ca60f1275ff9c9b37d7d8de26a40d049a81e05853f419a3159f46
- evidence_id: source-44
  kind: database
  reference: source:ols:CHEBI57287-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: 781e554ec3adfab8f3a7ba615f582ae8b066bbcb27a09f3fea4bfcf82d7d0dee
- evidence_id: source-45
  kind: database
  reference: source:ols:CHEBI57327-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: df0c7f0071d5f9c4cc7625ecf4b4e7fb5f7e325c77b0af8712a92e820c6a3198
- evidence_id: source-46
  kind: database
  reference: source:ols:CHEBI16474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: a1839034f4cd55fb350860ea336b97884d8b7f9cd7cce8f3630a6ce0425ee22c
- evidence_id: source-47
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
- evidence_id: source-48
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-12T11:48:22.103411Z'
  support: context_only
  summary: Reinspected active native identifier, label, definition and available formula/charge
    or GO namespace for the 3HP/4HB graph. Reference protonation states do not measure
    intracellular speciation; the NADPH parent must not be silently substituted for
    a charged cofactor in an atom/charge balance.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
assessments:
- assessment_id: cycle-boundary
  area: identity
  topic: Carbon additions and acetyl-CoA regeneration
  outcome: supported
  summary: The pathway-level input/output edges describe two bicarbonate additions
    and one net acetyl-CoA. The terminal acetoacetyl_cleavage output edge explicitly
    describes two acetyl-CoA equivalents, one regenerating the acceptor. Concept identifier,
    hierarchy, synonyms, mapping status and graph ID remain intact. The record definition
    allows distinct archaeal variants.
  target_ids:
  - traitmech:000024
  evidence_ids:
  - source-11
  - source-6
  - source-9
- assessment_id: reductive-arm
  area: graph
  topic: Native Msed evidence and homolog assay limits
  outcome: supported
  summary: The two carboxylations share the native complex. malonyl_reduction and
    succinyl_reduction share Msed_0709, with native enrichment/peptide identity distinguished
    from purified S.tokodaii kinetics. Separate Msed_1993 and Msed_1424 semialdehyde
    reductions are represented. The native 3HP ligase forms AMP/pyrophosphate; the
    original recombinant ligase was an engineered homolog. Native Msed_1426 enrichment
    is distinguished from recombinant ST0480 specificity.
  target_ids:
  - traitmech:000024
  evidence_ids:
  - source-11
  - source-4
  - source-5
  - source-6
  - source-3
- assessment_id: methylmalonyl-branch
  area: graph
  topic: S/R conversion and adenosylcobalamin-dependent rearrangement
  outcome: supported
  summary: methylmalonyl_epimerization precedes methylmalonyl_coa_mutase_activity.
    Recombinant Msed_0639 and coexpressed Msed_0638/Msed_2055 support the sequence,
    with holoenzyme loading explicit. Sequential HPLC is not independent chiral analysis;
    metal stimulation and inferred oligomeric assembly are bounded. The mutase GO
    reaction definition governs over its misleading S-isomer synonym.
  target_ids:
  - traitmech:000024
  evidence_ids:
  - source-7
  - source-29
  - source-30
  - source-20
  - source-45
- assessment_id: terminal-alternatives
  area: graph
  topic: Measured activities versus physiological assignments
  outcome: supported
  summary: four_hb_activation preserves Msed_0406 and Msed_0394 activity. The 2014
    four-protein reconstruction spans five terminal reactions using Msed_0399 twice,
    not the entire cycle. Later Msed_2001/Msed_1423 assignments use kinetics, abundance
    and genomic/expression evidence without knockout or direct intracellular flux
    partition. The fusion remains a measured alternative, and detector PfACS/Ccr chemistry
    is excluded.
  target_ids:
  - traitmech:000024
  evidence_ids:
  - source-2
  - source-1
  - source-3
  - source-8
  - source-9
- assessment_id: reference-chemistry
  area: graph
  topic: Selected atom and charge balances and cofactor specificity
  outcome: supported
  summary: 'Four actual graph participant sets match independently checked ChEBI equations:
    epimerization, rearrangement, hydration and thiolysis. Carboxylations were checked
    for carbon addition only. NAD-favored terminal oxidation produces NADH; the rejected
    NADP-specific GO0008691 is not used. GO0003857 is broader than C4 and primary
    assays supply substrate specificity. Mixed reference protonation states, oxidized
    cofactors and nucleotide omissions preclude a complete pathway balance.'
  target_ids:
  - traitmech:000024
  evidence_ids:
  - source-33
  - source-34
  - source-32
  - source-8
  - source-20
  - source-45
  - source-42
  - source-24
  - source-22
  - source-25
  - source-44
  - source-41
- assessment_id: protein-function-identity
  area: grounding
  topic: Typed activities and four current UniProt examples
  outcome: supported
  summary: All catalytic GO terms occur on MOLECULAR_FUNCTION nodes; the 14 protein
    entities remain reviewed label-only functional roles rather than organism-specific
    identifiers. Native UniProt entries validate four taxon-399549 examples in proteome
    UP000000242, including current labels and entry/sequence versions. The three carboxylase
    accessions are component examples rather than individually complete complexes.
    The maintained grounder proposes no changes.
  target_ids:
  - traitmech:000024
  evidence_ids:
  - source-12
  - source-13
  - source-14
  - source-15
  - source-11
  - source-1
- assessment_id: organism-and-assay-scope
  area: evidence
  topic: Variant, oxygen, metal and physiological limits
  outcome: supported
  summary: Msed culture and assay conditions remain distinct from Nmar and S.tokodaii
    experiments. Neither oxygen preparation/stability observations nor metal content/stimulation
    establish universal requirements. Modelled active sites and inferred oligomers
    are not solved structures. Calculated activity contributions and extrapolated
    rates are not measured intracellular flux. The inspected main-text/caption/table
    scope and unavailable figure-pixel/supplement/raw-data review are declared per
    source.
  target_ids:
  - traitmech:000024
  evidence_ids:
  - source-11
  - source-4
  - source-5
  - source-6
  - source-2
  - source-1
  - source-8
  - source-9
  - source-10
- assessment_id: source-and-validation
  area: provenance
  topic: Evidence integrity and completed checks
  outcome: supported
  summary: Forty-eight source originals and immutable local-library objects plus 80
    excerpt occurrences were checked. Guarded mutation, append-only history, 18 maintained
    validation/regeneration commands, four live UniProt example checks and exact-source
    full QC passed. Two unsuitable ontology candidates were rejected, and the 2014
    pathway-table citation error is retained as a provenance limitation. Drive publication
    remains pending and this is an author self-review.
  target_ids:
  - traitmech:000024
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
findings: []
actions: []
links:
- research/three-hydroxypropionate-four-hydroxybutyrate-causal-research-2026-12-12.md
- research/three-hydroxypropionate-four-hydroxybutyrate-causal-sources-2026-12-12.json
- history/records/three_hydroxypropionate_four_hydroxybutyrate_cycle/2026-12-12T115112Z-codex-0d4450.yaml
- history/records/three_hydroxypropionate_four_hydroxybutyrate_cycle/2026-12-12T115434Z-codex-b98147.yaml
limitations:
- The graph represents the characterized M. sedula mechanism, not one invariant archaeal
  enzyme cassette.
- Native enrichment and peptide identification are distinguished from recombinant
  Msed assays and detailed S.tokodaii homolog measurements; the latter include an
  engineered 3HP ligase.
- The 2014 four-protein reconstruction spans five terminal reactions, not the whole
  cycle. PfACS acetate detection and Ccr bicarbonate/NADPH coupling are not native
  pathway reactions.
- Msed_2001/Msed_1423 physiological assignments are supported without knockout or
  direct intracellular flux partition. The Msed_0399 fusion and Msed_0394 ligase retain
  measured activity.
- The selected NAD-specific function is broader than the measured C4 substrate; primary
  assays provide that specificity. Weak NADP activity is not ruled out.
- Four selected reference-ion reactions balance atoms and charge. Mixed protonation
  references and omitted cofactors/adenylates preclude a complete balanced graph or
  universal cellular-energy budget.
- The Hügler 2003 source is retained publisher-text extraction, not native HTML/PDF.
  Main-text inspection scope varies by paper; figure pixels, supplements and raw data
  were not independently inspected.
- Native ontology definitions override misleading labels or synonyms. Two unsuitable
  candidates were rejected with retained evidence.
- All source originals and local library objects were verified; Drive publication
  remains pending and is not reported as shared.
- Previously retained CBORG budget failures are preserved. No paid research, independent
  review, PR or merge is claimed.
tags:
- microbiology
- carbon-fixation
- three-hydroxypropionate-four-hydroxybutyrate
- reaction-chemistry
- primary-evidence
```
