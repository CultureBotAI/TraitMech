# DC/4HB cycle: reactions and native assay scope

- Review: 20261212T130803Z-dchb-reactions-and-native-assay-scope
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T12:48:17Z
- Finished UTC: 2026-12-12T13:08:03Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Resolve fourteen DC/4HB reactions, distinguish native extract and recombinant assays, and represent four measured enzyme localizations while retaining physiological donor and gene-identity limits.

## Scope And Provenance

All 58 nodes and 78 edges, the current protein example, definition and evidence, canonical examples, source scope, preserved identity fields, provenance and affected products.

Selection: The single DC/4HB-cycle record was reviewed without sampling; other carbon-fixation records remain separate.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a58879d2b3e6b7369d095598e8352e825242d3b0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000025 | data/traits/metabolism/dicarboxylate_four_hydroxybutyrate_cycle.yaml | maintained | dicarboxylate/4-hydroxybutyrate cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000025 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000025 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000025 | Declared public review inputs match exact committed blobs. |
| derived-products | passed | True | traitmech:000025 | Rendered scientific fields, search record, definition indexes and unrelated protein-audit uses verified. |
| source-integrity | passed | True | traitmech:000025 | Forty-five originals, immutable library objects, records and pending receipts verified. |
| candidate-science | passed | True | traitmech:000025 | Eighty-three source-exact excerpt occurrences, typed graph, eight reference equations and full-corpus node-type compatibility checked. |
| focused-uniprot | passed | True | traitmech:000025 | The current Ignicoccus example passed live checks with zero findings. |

## Scientific And Domain Assessments

### Carbon inputs and acetyl-CoA regeneration

identity: supported. Targets: traitmech:000025.

The definition now cites the native DC/4HB study. Pathway-level inputs are one CO2 and one bicarbonate; terminal thiolysis explicitly produces two acetyl-CoA equivalents, one regenerating the acceptor. Native extract activities and whole-cell tracers support carbon connectivity without full purified-cycle reconstruction or absolute flux partition. Identifier, hierarchy, synonyms, mapping status and graph ID remain intact.

### Water dikinase and native assay specificity

graph: supported. Targets: traitmech:000025.

dc_pep_synthesis_activity uses GO0008986, ATP and water, with AMP/phosphate products; it is not phosphate dikinase. Native PEP-carboxylation and recombinant Igni_1263 reduction are separated. Fumarase is represented in the cycle dehydration direction despite hydration assays. Fumarate reduction was measured with viologen dyes; neither quinol nor the Hydrogenobacter NADH-dependent complex is assigned. Coupled NADH or Msed reductase detectors are not native ligase substrates.

### Unresolved reductase/ligase identities and bifunctional Igni_1058

graph: supported. Targets: traitmech:000025.

dc_succinyl_reduction_activity retains unknown native donor and gene identity, with NAD(P)H inactivity in the native assay. Igni_0132 accepts NADH and NADPH; its NADH-dependent aspect is represented without exclusivity. No Ignicoccus 4HB ligase locus is assigned: corrected Igni_0256/0257 did not act on 4HB. Igni_1058 supplies two activities and the terminal oxidation uses NAD and the S substrate. Igni_1401 homology is not purified recombinant proof; the 2011 tested thiolase was Tneu_0249.

### Measured localization and bounded oxygen effect

graph: supported. Targets: traitmech:000025.

Four protein-to-compartment edges represent the tested PEPC, MDH, SSR and Igni_1058 immunogold targets with controls. The compartment is not equated with bacterial periplasm. Whole-cycle localization and nucleic-acid protection remain inferences. Oxygen negatively regulates only the measured native succinyl-CoA-reducing activity; the graph does not impose a universal oxygen-exclusion condition on the trait.

### Selected atom and charge balances

graph: supported. Targets: traitmech:000025.

Eight actual graph participant sets balance using inspected ChEBI species: PEP synthesis, PEP carboxylation, malate dehydration, succinate activation, semialdehyde reduction, crotonyl hydration, hydroxybutyryl oxidation and thiolysis. Proton and acetyl-CoA coefficients are explicit descriptions. GO0019164 contributes a carbon/thioester projection without grounding the unknown-donor native activity. Mixed protonation references and omitted cofactors/nucleotide products prevent a complete pathway balance.

### Distinct protein entities and current Igni_0341 example

grounding: supported. Targets: traitmech:000025.

Thirteen protein roles are explicitly reviewed label-only entities; ten exact GO activity groundings occur on separate molecular-function nodes. Four function nodes remain ungrounded with scope notes. UniProt A8A9C2 is the current unreviewed Igni_0341 entry, taxon453591, proteomeUP000000262, entry72/sequence1. The failed recombinant preparation remains explicit. Full recursive corpus traversal, including ignored files under data/traits, found no candidate node-ID/type conflicts; the maintained grounder proposes no changes.

### Trait assignment and tested Pyrobaculum phenotypes

evidence: supported. Targets: traitmech:000025.

The represented I. hospitalis mechanism is separated from T. neutrophilus/M. sedula reaction references and recombinant assays. The recent two-strain Pyrobaculum study bounds trait inference from homology and partial isotope labeling; no universal claim about all Pyrobaculum is made. Assay temperatures, extrapolated rates, variable labeling and inferred cellular yields are not absolute in-vivo flux evidence. Jahn2007 is partial publisher extraction; other native source inspection scopes remain explicit.

### Evidence integrity and completed checks

provenance: supported. Targets: traitmech:000025.

Forty-five source originals and immutable local-library objects plus 83 exact excerpt occurrences were checked. Guarded mutation, append-only history, 18 maintained validation/regeneration commands, the live protein-example check and exact-source full QC passed. Source-specific quotation totals remained within 25 words. Drive publication is pending; historical CBORG failures are retained and this is author self-review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.0801043105; https://pmc.ncbi.nlm.nih.gov/articles/PMC2409403/ | supports | Complete main abstract, introduction, results, discussion and Methods (scientific blocks 12–85), native Table 1 with footnotes, and all four figure captions read. Figure pixels, SI Text, supplementary tracer tables/figures and raw experimental data were not independently inspected. Detailed individual enzyme protocols are delegated to earlier work and SI Text. |
| source-2 | doi:10.1128/jb.00047-07; https://journals.asm.org/doi/10.1128/jb.00047-07 | supports | Publisher-extracted abstract/introduction, culture and cell-extract Methods, carbon-arm assay Methods and early results through approximately L208, and complete Table 1 with footnotes (L299–343) read. Captured later material outside those selections was not assessed. Native PMC returned a browser challenge and native publisher retrieval returned 403; no native HTML/PDF, figure pixels, supplements or raw data were inspected. Timestamp denotes local capture of the representation, not a known provider HTTP retrieval time. |
| source-3 | doi:10.1128/JB.01156-10; https://pmc.ncbi.nlm.nih.gov/articles/PMC3067573/ | supports | Reused native primary HTML. Re-read abstract, introduction, Figure1 caption, culture/extract and expression Methods, enzyme-assay Methods, Igni_0256-7 purification, organism-specific reductase/ligase/hydratase/dehydrogenase/thiolase/fumarate-reductase Results, T.neutrophilus proteomic context, and final status/thermodynamic caveats. Selected scientific block locators are retained below; other purification sections, full Table1, supplementary material, figure pixels and raw data were not newly inspected for this target. The earlier 3HP/4HB assessment is retained with its separate scope. Existing source original, immutable library object, record and pending publication receipt were reverified; no new provider download or completed sharing is claimed. Selected native table rows were additionally read for succinyl-CoA reduction, hydroxybutyrate-CoA activation and fumarate reduction. This is reference chemical connectivity for the named T. neutrophilus/M. sedula reactions, not a new I. hospitalis donor, gene, kinetics or thermodynamic measurement. The quoted fumarate row retains its literal footnote marker; no chemical identity or stoichiometry is inferred from that marker. |
| source-4 | doi:10.1073/pnas.2022114118; https://pmc.ncbi.nlm.nih.gov/articles/PMC8237620/ | supports | Complete main significance, abstract, introduction, results, discussion and Methods (scientific blocks 10–81), native Table 1 and footnotes, and all three figure captions read. Figure pixels, supplementary figures/tables, raw microscopy and enzyme data were not independently inspected. The article was retrieved natively while a previously initiated shared-library get was still running; the lookup snapshot records that state without asserting remote absence. |
| source-5 | doi:10.1093/femsml/uqaf045; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12794621/fullTextXML | context_only | Native Europe PMC XML: abstract, all scientific main narrative and Methods (body blocks0–46), all four figure captions, complete isotope Table2, and Table1 caption/selection-threshold footnotes read. Table1 genomic cells were not independently checked against source genomes; figure pixels, raw GC-MS spectra, earlier experiments and reported supplementary material were not independently inspected. PMC HTML was a CAPTCHA and rejected. The shared-library get subsequently failed without establishing remote absence; the native XML DOI, PMID and PMCID were verified. Online publication was 27 December2025, with journal volume2026; the source is used for limits on organismal extrapolation, not new I.hospitalis enzyme activity. |
| source-6 | source:uniprot:A8A9C2-json; https://rest.uniprot.org/uniprotkb/A8A9C2.json | context_only | Current primary accession, unreviewed status, protein label, ordered locus, source strain, proteome, entry/sequence versions and sequence length read. This taxon-specific example is not a generic protein identity. Its GO terms have computational IEA evidence and do not independently validate catalysis. Flechsler2021 identifies Igni_0341 but reports inactive recombinant protein; that limitation remains explicit. |
| source-7 | source:ols:GO0008986-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008986 | context_only | Native active identifier, label, definition, synonyms, semantic namespace and all returned annotations read, including available reaction references or molecular formula, charge and structure. This establishes registry identity, not direct I.hospitalis catalysis or measured intracellular speciation. This is ATP-plus-water-dependent PEP synthesis with AMP and phosphate products, distinct from phosphate dikinase; the proton coefficient belongs to the reference equation and is not a measured cellular proton budget. Native retrieval occurred after an empty local list while the shared get was pending; the frozen lookup snapshot preserves that state. Registration requires inspection of the eventual get result. |
| source-8 | source:ols:GO0008964-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008964 | context_only | Native active identifier, label, definition, synonyms, semantic namespace and all returned annotations read, including available reaction references or molecular formula, charge and structure. This establishes registry identity, not direct I.hospitalis catalysis or measured intracellular speciation. The definition writes the reference equation in the decarboxylating direction; the graph represents bicarbonate fixation to oxaloacetate and phosphate. NADH in the primary coupled assay is a downstream detector, not a PEP-carboxylase substrate. Native retrieval occurred after an empty local list while the shared get was pending; the frozen lookup snapshot preserves that state. Registration requires inspection of the eventual get result. |
| source-9 | source:ols:GO0004775-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004775 | context_only | Native active identifier, label, definition, synonyms, semantic namespace and all returned annotations read, including available reaction references or molecular formula, charge and structure. This establishes registry identity, not direct I.hospitalis catalysis or measured intracellular speciation. The reference activation consumes ATP and produces ADP/phosphate. M.sedula reductase in the Huber2008 coupled detection system is an assay reagent, not evidence for NADPH consumption by this ligase or the native I.hospitalis succinyl-CoA reductase. Native retrieval occurred after an empty local list while the shared get was pending; the frozen lookup snapshot preserves that state. Registration requires inspection of the eventual get result. |
| source-10 | source:ols:GO0046554-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0046554 | context_only | Native active identifier, label, definition, synonyms, semantic namespace and all returned annotations read, including available reaction references or molecular formula, charge and structure. This establishes registry identity, not direct I.hospitalis catalysis or measured intracellular speciation. This NADP-dependent reference activity is represented in the oxaloacetate-reduction direction measured for Igni_1263. NADH use was also measured; the graph does not imply exclusive physiological NADPH use. The selected projection omits oxidized cofactor and proton participants. Native retrieval occurred after an empty local list while the shared get was pending; the frozen lookup snapshot preserves that state. Registration requires inspection of the eventual get result. |
| source-11 | source:ols:GO0004333-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004333 | context_only | Native active identifier, label, definition, synonyms, semantic namespace and all returned annotations read, including available reaction references or molecular formula, charge and structure. This establishes registry identity, not direct I.hospitalis catalysis or measured intracellular speciation. The reversible S-malate/fumarate reaction can be represented in the dehydration direction of the carbon-flow route. Assays performed in the opposite direction are described separately. |
| source-12 | source:ols:GO0047577-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047577 | context_only | Native active identifier, label, definition, synonyms, semantic namespace and all returned annotations read, including available reaction references or molecular formula, charge and structure. This establishes registry identity, not direct I.hospitalis catalysis or measured intracellular speciation. The NAD-dependent reference reaction can represent the NADH-driven succinic semialdehyde reduction measured for Igni_0132. NADPH was also accepted in the primary study and remains an explicit alternative; this NAD-specific term does not cover that alternative or establish exclusive physiological cofactor use. Native retrieval occurred after an empty local list while the shared get was pending; the frozen lookup snapshot preserves that state. Registration requires inspection of the eventual get result. |
| source-13 | source:ols:CHEBI15589-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15589 | context_only | Native active identifier, label, definition, synonyms, semantic namespace and all returned annotations read, including available reaction references or molecular formula, charge and structure. This establishes registry identity, not direct I.hospitalis catalysis or measured intracellular speciation. The stereochemical identity and dianionic reference formula C4H4O5 are explicit. |
| source-14 | source:ols:CHEBI456215-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456215 | context_only | Native active identifier, label, definition, synonyms, semantic namespace and all returned annotations read, including available reaction references or molecular formula, charge and structure. This establishes registry identity, not direct I.hospitalis catalysis or measured intracellular speciation. AMP is the selected dianionic reference, C10H12N5O7P, charge -2, for the water-dikinase reaction. This identity alone does not establish enzyme nucleotide-product measurements. |
| source-15 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378 | context_only | Native active identity, definition, synonyms, namespace, formula H, charge +1 and structure inspected. Reused original, immutable library object, record and pending receipt rehashed. Hydron coefficients describe selected reference equations, not measured intracellular proton balance; no new provider retrieval or Drive publication is claimed. |
| source-16 | source:ols:GO0043721-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043721 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-17 | source:ols:GO0120092-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0120092 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-18 | source:ols:GO0003857-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003857 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-19 | source:ols:GO0003985-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003985 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-20 | source:ols:GO0015977-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-21 | source:ols:CHEBI16265-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16265 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-22 | source:ols:CHEBI28522-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28522 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-23 | source:ols:CHEBI57316-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57316 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-24 | source:ols:CHEBI16724-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16724 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-25 | source:ols:CHEBI57332-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57332 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-26 | source:ols:CHEBI57286-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57286 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-27 | source:ols:CHEBI17544-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-28 | source:ols:CHEBI57288-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-29 | source:ols:CHEBI57292-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-30 | source:ols:CHEBI57287-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-31 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-32 | source:ols:CHEBI16474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-33 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-34 | source:ols:GO0019164-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019164 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-35 | source:ols:CHEBI15361-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-36 | source:ols:CHEBI16452-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-37 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-38 | source:ols:CHEBI43474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-39 | source:ols:CHEBI456216-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-40 | source:ols:CHEBI58702-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58702 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-41 | source:ols:CHEBI30031-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30031 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-42 | source:ols:CHEBI57540-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-43 | source:ols:CHEBI57945-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-44 | source:ols:CHEBI29806-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29806 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |
| source-45 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379 | context_only | Reused native snapshot: active identity or release status, name, definition when available, semantic namespace, and available formula/charge or reaction cross-references read. Original bytes, immutable library object, record and pending receipt were reverified. No new provider retrieval or completed Drive publication is claimed. Reference protonation states do not establish intracellular chemical speciation or an entire pathway atom/redox balance. |

## Limits And Additional Notes

- I.hospitalis carbon-flow mechanism supported by cell-extract activities and whole-cell isotope labeling, supplemented by selected recombinant enzyme results. Three enzymes were catalytically characterized in Flechsler2021; recombinant Igni_0341 remained inactive. The complete cycle was not reconstituted from purified I.hospitalis proteins. Whole-cell isotope labeling supports carbon connectivity, not absolute flux partition. Native cell-extract assays, recombinant proteins and T. neutrophilus/M. sedula reference chemistry are distinguished. Ferredoxin donors, several gene assignments and complete pathway localization remain unresolved or inferred. Four localization targets were measured; protection of nucleic acids is a hypothesis. Lower-temperature assays and extrapolated 90-degree kinetic values are not measured in-vivo fluxes. Mixed reference protonation states and omitted reductants, oxidized NADP and ligase nucleotide products preclude a complete pathway atom/charge/redox balance. Figure captions and selected native tables were inspected; figure pixels, supplements and raw data were not independently reviewed.
- Methyl viologen was an artificial assay donor for the native reductive activities; physiological ferredoxin assignments remain inferred. Succinyl-CoA reductase and 4-hydroxybutyrate-CoA ligase gene identities are not established here. Igni_0256/0257 failed to act on 4-hydroxybutyrate, while Igni_0341 was catalytically inactive after recombinant preparation. NADH/NADPH preferences are assay-specific and are not exclusive physiological cofactor assignments. Only four proteins were localized; whole-cycle peripheral localization and nucleic-acid protection remain inferences. Mixed reference species and omitted redox/adenylate participants prevent a complete stoichiometric energy model. Recent tested Pyrobaculum phenotypes show why homolog presence and partial carbon labeling are insufficient for trait assignment. Jahn2007 was inspected as a partial publisher-text extraction. Figure pixels, supplements and raw data were not independently inspected.
- Library imports are locally durable; Drive publication remains pending. Retained CBORG budget failures were not retried. No independent review, paid research, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T130803Z-dchb-reactions-and-native-assay-scope
kind: record
repository: culturebotai/TraitMech
title: 'DC/4HB cycle: reactions and native assay scope'
started_at: '2026-12-12T12:48:17Z'
finished_at: '2026-12-12T13:08:03Z'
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
summary: Resolve fourteen DC/4HB reactions, distinguish native extract and recombinant
  assays, and represent four measured enzyme localizations while retaining physiological
  donor and gene-identity limits.
source:
  git_revision: a58879d2b3e6b7369d095598e8352e825242d3b0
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
    sha256: 5c1b918a17ec265fad9b5187db156633be346390fafb4bcd399850ed7297fecd
    role: context
  - path: app/discussions/data.js
    sha256: 20b4f1bd301f48e3333de2c40d0775dcc1e223693b0b20a4cd4c5a2059b23f81
    role: context
  - path: data/traits/metabolism/dicarboxylate_four_hydroxybutyrate_cycle.yaml
    sha256: 0904de3be846b29daeb1bce6de2c42461c21dc7e39468891e4a6d5234ced6034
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
  - path: history/records/dicarboxylate_four_hydroxybutyrate_cycle/2026-12-12T125029Z-codex-af3f12.yaml
    sha256: 480571464afa86fe101df83b02de442af486f89ee96ed4f28f3631ddd89f511a
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 1eb04739b9170e530791958922db90d6da5fb3468e37719598939612631ec437
    role: context
  - path: pages/category/metabolism.html
    sha256: 2fdf1f30cda9c5816e0a8c9e9c363a7476db32256cb217b78dcc85b2c47eb495
    role: context
  - path: pages/data/traits.json
    sha256: ce75194404ba0698e704ef20ab7894ebd8f7503b18e1acc59073b9dcff01b970
    role: context
  - path: pages/traits/metabolism/dicarboxylate_four_hydroxybutyrate_cycle.html
    sha256: 9b949dfc55fafa23aa11253ba93733c1a65b1376c65fb2861af41fe962162968
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 0544db8f81785162e3053a3300ba1f90405cb24880984290b8479569ade5c460
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 29a5ab747bcfbb740bd0b6fc355345607e6636553a8b319998aee7b84870c63e
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 3192ab216b85340c9c39ceda0a3fa4d9c6e32d05d6b848605cf08fb8864dcbec
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b809b0e1cd2fc6dd7643872f95c48caa4d34d6917ce727e56ece2aeefb3be952
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: f01cc89734fee6cbc54fb6d42530ba27036c6f87798077a1ca2fa3e9685654e4
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 3b2bbd5699c4fdd2d32bb46b5412fb3ed5b47409e8c46069f874117c815cf1fc
    role: context
  - path: research/dicarboxylate-four-hydroxybutyrate-causal-research-2026-12-12.md
    sha256: 0e0eb534b3e48e90f4ae6577300728d4dcb78f2c251afdccc8bad22327476f84
    role: context
  - path: research/dicarboxylate-four-hydroxybutyrate-causal-sources-2026-12-12.json
    sha256: b80f3f73afb21350cfa41d71dcf77c2ea899cfc3269ea0c221628b1f8c72ff68
    role: context
  - path: research/traits/metabolism/dicarboxylate_four_hydroxybutyrate_cycle-deep-research-falcon.md
    sha256: ec228125a053247b8b732c2cd957c5e86a2faba4e123e829198d3240b2c30e5c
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
- target_id: traitmech:000025
  path: data/traits/metabolism/dicarboxylate_four_hydroxybutyrate_cycle.yaml
  label: dicarboxylate/4-hydroxybutyrate cycle
  kind: maintained
  ownership_note: Authorized microbiological causal-graph curation; exact target retained
    from frozen inspection.
scope:
  description: All 58 nodes and 78 edges, the current protein example, definition
    and evidence, canonical examples, source scope, preserved identity fields, provenance
    and affected products.
  selection: The single DC/4HB-cycle record was reviewed without sampling; other carbon-fixation
    records remain separate.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000025
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Legacy synonym source authentication
    reason: Synonyms, hierarchy and identifiers preserved; the legacy synonym source
      was not newly authenticated.
  - target: Figure pixels, supplements and raw experimental data
    reason: Main-text, selected table and caption inspection scopes are explicit;
      these additional materials were not independently inspected.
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
  - traitmech:000025
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000025
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000025
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Declared public review inputs match exact committed blobs.
  target_ids:
  - traitmech:000025
  command: uv run --offline python .temp/causal-20261210/inspect_dchb_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields, search record, definition indexes and unrelated
    protein-audit uses verified.
  target_ids:
  - traitmech:000025
  command: uv run --offline python .temp/causal-20261210/verify_dchb_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Forty-five originals, immutable library objects, records and pending receipts
    verified.
  target_ids:
  - traitmech:000025
  command: uv run --offline python .temp/causal-20261210/prepare_dchb_sources.py inventory
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Eighty-three source-exact excerpt occurrences, typed graph, eight reference
    equations and full-corpus node-type compatibility checked.
  target_ids:
  - traitmech:000025
  command: uv run --offline python .temp/causal-20261210/check_dchb_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The current Ignicoccus example passed live checks with zero findings.
  target_ids:
  - traitmech:000025
  command: uv run --offline python .temp/causal-20261210/run_dchb_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.0801043105
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2409403/
  accessed_at: '2026-12-12T12:48:15.187614Z'
  support: supports
  summary: Complete main abstract, introduction, results, discussion and Methods (scientific
    blocks 12–85), native Table 1 with footnotes, and all four figure captions read.
    Figure pixels, SI Text, supplementary tracer tables/figures and raw experimental
    data were not independently inspected. Detailed individual enzyme protocols are
    delegated to earlier work and SI Text.
  snapshot_sha256: dacf4c8cdff749b98b2cb395e204ff46e54834bef3fee6cdf6945c686d9eab78
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/jb.00047-07
  locator: https://journals.asm.org/doi/10.1128/jb.00047-07
  accessed_at: '2026-12-12T12:48:15.190147Z'
  support: supports
  summary: Publisher-extracted abstract/introduction, culture and cell-extract Methods,
    carbon-arm assay Methods and early results through approximately L208, and complete
    Table 1 with footnotes (L299–343) read. Captured later material outside those
    selections was not assessed. Native PMC returned a browser challenge and native
    publisher retrieval returned 403; no native HTML/PDF, figure pixels, supplements
    or raw data were inspected. Timestamp denotes local capture of the representation,
    not a known provider HTTP retrieval time.
  snapshot_sha256: 33589c2eaffe741df2e84a5ed0df095d096a3443c7bc0313bb16dd0787f49576
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1128/JB.01156-10
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3067573/
  accessed_at: '2026-12-12T12:48:15.193266Z'
  support: supports
  summary: Reused native primary HTML. Re-read abstract, introduction, Figure1 caption,
    culture/extract and expression Methods, enzyme-assay Methods, Igni_0256-7 purification,
    organism-specific reductase/ligase/hydratase/dehydrogenase/thiolase/fumarate-reductase
    Results, T.neutrophilus proteomic context, and final status/thermodynamic caveats.
    Selected scientific block locators are retained below; other purification sections,
    full Table1, supplementary material, figure pixels and raw data were not newly
    inspected for this target. The earlier 3HP/4HB assessment is retained with its
    separate scope. Existing source original, immutable library object, record and
    pending publication receipt were reverified; no new provider download or completed
    sharing is claimed. Selected native table rows were additionally read for succinyl-CoA
    reduction, hydroxybutyrate-CoA activation and fumarate reduction. This is reference
    chemical connectivity for the named T. neutrophilus/M. sedula reactions, not a
    new I. hospitalis donor, gene, kinetics or thermodynamic measurement. The quoted
    fumarate row retains its literal footnote marker; no chemical identity or stoichiometry
    is inferred from that marker.
  snapshot_sha256: 76887f810c9338af186e04d62214b80f6287ad6ba837c02d04bd683cd216d26f
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1073/pnas.2022114118
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC8237620/
  accessed_at: '2026-12-12T12:48:15.196129Z'
  support: supports
  summary: Complete main significance, abstract, introduction, results, discussion
    and Methods (scientific blocks 10–81), native Table 1 and footnotes, and all three
    figure captions read. Figure pixels, supplementary figures/tables, raw microscopy
    and enzyme data were not independently inspected. The article was retrieved natively
    while a previously initiated shared-library get was still running; the lookup
    snapshot records that state without asserting remote absence.
  snapshot_sha256: 253d10b1ae153d263c2ebce9d203ebfb259ce8ce066b5bc1e383980c3e95cba3
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1093/femsml/uqaf045
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12794621/fullTextXML
  accessed_at: '2026-12-12T12:48:15.197551Z'
  support: context_only
  summary: 'Native Europe PMC XML: abstract, all scientific main narrative and Methods
    (body blocks0–46), all four figure captions, complete isotope Table2, and Table1
    caption/selection-threshold footnotes read. Table1 genomic cells were not independently
    checked against source genomes; figure pixels, raw GC-MS spectra, earlier experiments
    and reported supplementary material were not independently inspected. PMC HTML
    was a CAPTCHA and rejected. The shared-library get subsequently failed without
    establishing remote absence; the native XML DOI, PMID and PMCID were verified.
    Online publication was 27 December2025, with journal volume2026; the source is
    used for limits on organismal extrapolation, not new I.hospitalis enzyme activity.'
  snapshot_sha256: f234ba8557ccddb8933d48a6ffc69d3e80e6ae56252c2e7c1fbe41752ea88898
- evidence_id: source-6
  kind: database
  reference: source:uniprot:A8A9C2-json
  locator: https://rest.uniprot.org/uniprotkb/A8A9C2.json
  accessed_at: '2026-12-12T12:48:15.200489Z'
  support: context_only
  summary: Current primary accession, unreviewed status, protein label, ordered locus,
    source strain, proteome, entry/sequence versions and sequence length read. This
    taxon-specific example is not a generic protein identity. Its GO terms have computational
    IEA evidence and do not independently validate catalysis. Flechsler2021 identifies
    Igni_0341 but reports inactive recombinant protein; that limitation remains explicit.
  snapshot_sha256: 8569e806ddee7d2a79a1b2db4ff240e21e5a669878723384c60ca88b4d53aaca
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0008986-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008986
  accessed_at: '2026-12-12T12:48:15.201678Z'
  support: context_only
  summary: Native active identifier, label, definition, synonyms, semantic namespace
    and all returned annotations read, including available reaction references or
    molecular formula, charge and structure. This establishes registry identity, not
    direct I.hospitalis catalysis or measured intracellular speciation. This is ATP-plus-water-dependent
    PEP synthesis with AMP and phosphate products, distinct from phosphate dikinase;
    the proton coefficient belongs to the reference equation and is not a measured
    cellular proton budget. Native retrieval occurred after an empty local list while
    the shared get was pending; the frozen lookup snapshot preserves that state. Registration
    requires inspection of the eventual get result.
  snapshot_sha256: d779791ee50eb95199356e2ec477c33004e994d823a05a0e378a05e91dfe4ab4
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0008964-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008964
  accessed_at: '2026-12-12T12:48:15.202532Z'
  support: context_only
  summary: Native active identifier, label, definition, synonyms, semantic namespace
    and all returned annotations read, including available reaction references or
    molecular formula, charge and structure. This establishes registry identity, not
    direct I.hospitalis catalysis or measured intracellular speciation. The definition
    writes the reference equation in the decarboxylating direction; the graph represents
    bicarbonate fixation to oxaloacetate and phosphate. NADH in the primary coupled
    assay is a downstream detector, not a PEP-carboxylase substrate. Native retrieval
    occurred after an empty local list while the shared get was pending; the frozen
    lookup snapshot preserves that state. Registration requires inspection of the
    eventual get result.
  snapshot_sha256: 47b92ad5b08a30e97e192afbd768785b6c3449ddcc42d791a7f89a376a44a24b
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0004775-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004775
  accessed_at: '2026-12-12T12:48:15.203271Z'
  support: context_only
  summary: Native active identifier, label, definition, synonyms, semantic namespace
    and all returned annotations read, including available reaction references or
    molecular formula, charge and structure. This establishes registry identity, not
    direct I.hospitalis catalysis or measured intracellular speciation. The reference
    activation consumes ATP and produces ADP/phosphate. M.sedula reductase in the
    Huber2008 coupled detection system is an assay reagent, not evidence for NADPH
    consumption by this ligase or the native I.hospitalis succinyl-CoA reductase.
    Native retrieval occurred after an empty local list while the shared get was pending;
    the frozen lookup snapshot preserves that state. Registration requires inspection
    of the eventual get result.
  snapshot_sha256: faf48a6b6554eec78b2552a2b805172a86b9ec6932124a63d92bf0c4f0d2c871
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0046554-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0046554
  accessed_at: '2026-12-12T12:48:15.203873Z'
  support: context_only
  summary: Native active identifier, label, definition, synonyms, semantic namespace
    and all returned annotations read, including available reaction references or
    molecular formula, charge and structure. This establishes registry identity, not
    direct I.hospitalis catalysis or measured intracellular speciation. This NADP-dependent
    reference activity is represented in the oxaloacetate-reduction direction measured
    for Igni_1263. NADH use was also measured; the graph does not imply exclusive
    physiological NADPH use. The selected projection omits oxidized cofactor and proton
    participants. Native retrieval occurred after an empty local list while the shared
    get was pending; the frozen lookup snapshot preserves that state. Registration
    requires inspection of the eventual get result.
  snapshot_sha256: f7a4b61d2c01bffdb3f299f9c9f53bc1beadd805279d0e8a67398f7d09a8d6fc
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0004333-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004333
  accessed_at: '2026-12-12T12:48:15.205021Z'
  support: context_only
  summary: Native active identifier, label, definition, synonyms, semantic namespace
    and all returned annotations read, including available reaction references or
    molecular formula, charge and structure. This establishes registry identity, not
    direct I.hospitalis catalysis or measured intracellular speciation. The reversible
    S-malate/fumarate reaction can be represented in the dehydration direction of
    the carbon-flow route. Assays performed in the opposite direction are described
    separately.
  snapshot_sha256: b6263affd1fce804137a4d50f9585530ddb0282c95ddc25109be42c51622cf0d
- evidence_id: source-12
  kind: database
  reference: source:ols:GO0047577-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047577
  accessed_at: '2026-12-12T12:48:15.206873Z'
  support: context_only
  summary: Native active identifier, label, definition, synonyms, semantic namespace
    and all returned annotations read, including available reaction references or
    molecular formula, charge and structure. This establishes registry identity, not
    direct I.hospitalis catalysis or measured intracellular speciation. The NAD-dependent
    reference reaction can represent the NADH-driven succinic semialdehyde reduction
    measured for Igni_0132. NADPH was also accepted in the primary study and remains
    an explicit alternative; this NAD-specific term does not cover that alternative
    or establish exclusive physiological cofactor use. Native retrieval occurred after
    an empty local list while the shared get was pending; the frozen lookup snapshot
    preserves that state. Registration requires inspection of the eventual get result.
  snapshot_sha256: ee4438945ae33d0e58d284a3a57cde5edcfa9600b75c2ad6cc40b1aad83c4a90
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI15589-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15589
  accessed_at: '2026-12-12T12:48:15.208715Z'
  support: context_only
  summary: Native active identifier, label, definition, synonyms, semantic namespace
    and all returned annotations read, including available reaction references or
    molecular formula, charge and structure. This establishes registry identity, not
    direct I.hospitalis catalysis or measured intracellular speciation. The stereochemical
    identity and dianionic reference formula C4H4O5 are explicit.
  snapshot_sha256: 8d42587d551fd5a4bcd211acdc0c33235f0c4a7cdb84d09275e13634649c8830
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI456215-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456215
  accessed_at: '2026-12-12T12:48:15.209296Z'
  support: context_only
  summary: Native active identifier, label, definition, synonyms, semantic namespace
    and all returned annotations read, including available reaction references or
    molecular formula, charge and structure. This establishes registry identity, not
    direct I.hospitalis catalysis or measured intracellular speciation. AMP is the
    selected dianionic reference, C10H12N5O7P, charge -2, for the water-dikinase reaction.
    This identity alone does not establish enzyme nucleotide-product measurements.
  snapshot_sha256: e5001970dcfd9b54c66983da8eb7b8a8fdef9d298f0ec23d13bfd50e36937413
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378
  accessed_at: '2026-12-12T12:48:15.209880Z'
  support: context_only
  summary: Native active identity, definition, synonyms, namespace, formula H, charge
    +1 and structure inspected. Reused original, immutable library object, record
    and pending receipt rehashed. Hydron coefficients describe selected reference
    equations, not measured intracellular proton balance; no new provider retrieval
    or Drive publication is claimed.
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
- evidence_id: source-16
  kind: database
  reference: source:ols:GO0043721-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043721
  accessed_at: '2026-12-12T12:48:15.211807Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 00402c86639a73076b2bbe34c7829190bb41778cdf2dfd65e9cb07a038f196ed
- evidence_id: source-17
  kind: database
  reference: source:ols:GO0120092-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0120092
  accessed_at: '2026-12-12T12:48:15.214126Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 48316d66db9b4f5dca1fb03306597e11dfd16249646df98f0c805da6d4c66d09
- evidence_id: source-18
  kind: database
  reference: source:ols:GO0003857-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003857
  accessed_at: '2026-12-12T12:48:15.217374Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 543c44d9d2316636be7f884bd8d589b842de7ad3ea65522bf45a098e2c145f0a
- evidence_id: source-19
  kind: database
  reference: source:ols:GO0003985-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0003985
  accessed_at: '2026-12-12T12:48:15.219970Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: f43f64fac3c3b9ec05d8608070e8d2dd58469e33b1fbb4e104dd2a8681ebf716
- evidence_id: source-20
  kind: database
  reference: source:ols:GO0015977-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms
  accessed_at: '2026-12-12T12:48:15.222676Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 9f901a7b0863089d148d9c39392f1e8eb7465d07887077199b88d5f00f5b861a
- evidence_id: source-21
  kind: database
  reference: source:ols:CHEBI16265-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16265
  accessed_at: '2026-12-12T12:48:15.225871Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 80ddfaf5ac1d4ee64adb8aa17776bee9f07df76e3ea5d0e1e96da722b3493455
- evidence_id: source-22
  kind: database
  reference: source:ols:CHEBI28522-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28522
  accessed_at: '2026-12-12T12:48:15.228301Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 9ad015c4ccc9b0f27f5ad206f28f2d3525ecdff72a34882289882434fbab87e2
- evidence_id: source-23
  kind: database
  reference: source:ols:CHEBI57316-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57316
  accessed_at: '2026-12-12T12:48:15.230855Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: ac2d631a917eb21500cd3c687fbd319a5370c5c4db20714624ab4048360d8bf7
- evidence_id: source-24
  kind: database
  reference: source:ols:CHEBI16724-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16724
  accessed_at: '2026-12-12T12:48:15.232968Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 939b023b1434c5aeda5e842cf4aeb8855fbc54adc9a545ad0f817598fc0e42f1
- evidence_id: source-25
  kind: database
  reference: source:ols:CHEBI57332-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57332
  accessed_at: '2026-12-12T12:48:15.235597Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 3137c5dcd648705ed2569b3643751b9449bb07f13911f32feb8b29a386fa5d1b
- evidence_id: source-26
  kind: database
  reference: source:ols:CHEBI57286-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57286
  accessed_at: '2026-12-12T12:48:15.237970Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: b3639c9f31368fa35f7c473c713937adf8440883270bfa5d553facdb69e4aa7d
- evidence_id: source-27
  kind: database
  reference: source:ols:CHEBI17544-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T12:48:15.240043Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 331d299a1bd79a90bfb81c1e2e4396df91865b51c27cfdf00a947f6469195f9f
- evidence_id: source-28
  kind: database
  reference: source:ols:CHEBI57288-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T12:48:15.242653Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 0aa0a79c001cf9d15a758c056d997ce762fa387e7d9c4acbd6e568b20b9547fa
- evidence_id: source-29
  kind: database
  reference: source:ols:CHEBI57292-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T12:48:15.245137Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 19e8586651e118ab2a9713e6d8e1adeb560a063a465e96b3e322b1d5db937cc2
- evidence_id: source-30
  kind: database
  reference: source:ols:CHEBI57287-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T12:48:15.247299Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 781e554ec3adfab8f3a7ba615f582ae8b066bbcb27a09f3fea4bfcf82d7d0dee
- evidence_id: source-31
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T12:48:15.249082Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
- evidence_id: source-32
  kind: database
  reference: source:ols:CHEBI16474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T12:48:15.251212Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: a1839034f4cd55fb350860ea336b97884d8b7f9cd7cce8f3630a6ce0425ee22c
- evidence_id: source-33
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-12T12:48:15.253069Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-34
  kind: database
  reference: source:ols:GO0019164-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019164
  accessed_at: '2026-12-12T12:48:15.256455Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 705c853f449b4c22ea5be031f3735ff9341b539fd57ee73ba91cdaa2df65cf4f
- evidence_id: source-35
  kind: database
  reference: source:ols:CHEBI15361-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T12:48:15.259107Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 5d0e53c801cd58a5d4fb40fc92a7ae1caa9c6fb083dc3d8903cce3c93e33b774
- evidence_id: source-36
  kind: database
  reference: source:ols:CHEBI16452-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T12:48:15.261055Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 3dc8516ada5c6b10e66d1fd8b8220cf53e9edc2219c134a6549c376d308146b7
- evidence_id: source-37
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-12T12:48:15.263700Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
- evidence_id: source-38
  kind: database
  reference: source:ols:CHEBI43474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T12:48:15.265659Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: cbe0a9c2bb3f27df65109efe79cb84f644b5a8e2039ffcfdbfbdd1d75dda5d76
- evidence_id: source-39
  kind: database
  reference: source:ols:CHEBI456216-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-12T12:48:15.267631Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 2391d12ceb17b2475ef7b12e6f8b1a0d7a00f1dbee575866383c9240cd27c694
- evidence_id: source-40
  kind: database
  reference: source:ols:CHEBI58702-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58702
  accessed_at: '2026-12-12T12:48:15.270062Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 20cab572681f460da8bf3dc25cee0160c2c48ac5f349d8c1f232f6d81b2a6307
- evidence_id: source-41
  kind: database
  reference: source:ols:CHEBI30031-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30031
  accessed_at: '2026-12-12T12:48:15.273056Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 678f611ccae15fba06ccef837754c191856e5f2dbd6ff02f69b88cb33a679f01
- evidence_id: source-42
  kind: database
  reference: source:ols:CHEBI57540-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540
  accessed_at: '2026-12-12T12:48:15.275149Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 5a66b395c6a736017de3014d8bee86815110d2aa044d4e4d9df0a2683a3cf9c0
- evidence_id: source-43
  kind: database
  reference: source:ols:CHEBI57945-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945
  accessed_at: '2026-12-12T12:48:15.277352Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: a346e6aaa546216b9798fd8f58f4f9f67a76b4997384502ebdac110dae463217
- evidence_id: source-44
  kind: database
  reference: source:ols:CHEBI29806-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A29806
  accessed_at: '2026-12-12T12:48:15.280205Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: 51ab423c411ce6ea8634328bed6f0b96d79aedaf2cecb42a59395eb27fad26e8
- evidence_id: source-45
  kind: database
  reference: source:ols:CHEBI15379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379
  accessed_at: '2026-12-12T12:48:15.284475Z'
  support: context_only
  summary: 'Reused native snapshot: active identity or release status, name, definition
    when available, semantic namespace, and available formula/charge or reaction cross-references
    read. Original bytes, immutable library object, record and pending receipt were
    reverified. No new provider retrieval or completed Drive publication is claimed.
    Reference protonation states do not establish intracellular chemical speciation
    or an entire pathway atom/redox balance.'
  snapshot_sha256: fc0387e661cf0642e8e8f3d9887774d972ff60ed592f22b1b9baffb4f27453b9
assessments:
- assessment_id: cycle-boundary
  area: identity
  topic: Carbon inputs and acetyl-CoA regeneration
  outcome: supported
  summary: The definition now cites the native DC/4HB study. Pathway-level inputs
    are one CO2 and one bicarbonate; terminal thiolysis explicitly produces two acetyl-CoA
    equivalents, one regenerating the acceptor. Native extract activities and whole-cell
    tracers support carbon connectivity without full purified-cycle reconstruction
    or absolute flux partition. Identifier, hierarchy, synonyms, mapping status and
    graph ID remain intact.
  target_ids:
  - traitmech:000025
  evidence_ids:
  - source-1
  - source-2
- assessment_id: dicarboxylate-arm
  area: graph
  topic: Water dikinase and native assay specificity
  outcome: supported
  summary: dc_pep_synthesis_activity uses GO0008986, ATP and water, with AMP/phosphate
    products; it is not phosphate dikinase. Native PEP-carboxylation and recombinant
    Igni_1263 reduction are separated. Fumarase is represented in the cycle dehydration
    direction despite hydration assays. Fumarate reduction was measured with viologen
    dyes; neither quinol nor the Hydrogenobacter NADH-dependent complex is assigned.
    Coupled NADH or Msed reductase detectors are not native ligase substrates.
  target_ids:
  - traitmech:000025
  evidence_ids:
  - source-2
  - source-1
  - source-4
  - source-3
  - source-7
  - source-8
  - source-10
  - source-11
  - source-9
- assessment_id: fourhb-arm
  area: graph
  topic: Unresolved reductase/ligase identities and bifunctional Igni_1058
  outcome: supported
  summary: 'dc_succinyl_reduction_activity retains unknown native donor and gene identity,
    with NAD(P)H inactivity in the native assay. Igni_0132 accepts NADH and NADPH;
    its NADH-dependent aspect is represented without exclusivity. No Ignicoccus 4HB
    ligase locus is assigned: corrected Igni_0256/0257 did not act on 4HB. Igni_1058
    supplies two activities and the terminal oxidation uses NAD and the S substrate.
    Igni_1401 homology is not purified recombinant proof; the 2011 tested thiolase
    was Tneu_0249.'
  target_ids:
  - traitmech:000025
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-12
  - source-16
  - source-17
  - source-18
  - source-19
- assessment_id: localization-and-oxygen
  area: graph
  topic: Measured localization and bounded oxygen effect
  outcome: supported
  summary: Four protein-to-compartment edges represent the tested PEPC, MDH, SSR and
    Igni_1058 immunogold targets with controls. The compartment is not equated with
    bacterial periplasm. Whole-cycle localization and nucleic-acid protection remain
    inferences. Oxygen negatively regulates only the measured native succinyl-CoA-reducing
    activity; the graph does not impose a universal oxygen-exclusion condition on
    the trait.
  target_ids:
  - traitmech:000025
  evidence_ids:
  - source-4
  - source-1
  - source-5
- assessment_id: reference-chemistry
  area: graph
  topic: Selected atom and charge balances
  outcome: supported
  summary: 'Eight actual graph participant sets balance using inspected ChEBI species:
    PEP synthesis, PEP carboxylation, malate dehydration, succinate activation, semialdehyde
    reduction, crotonyl hydration, hydroxybutyryl oxidation and thiolysis. Proton
    and acetyl-CoA coefficients are explicit descriptions. GO0019164 contributes a
    carbon/thioester projection without grounding the unknown-donor native activity.
    Mixed protonation references and omitted cofactors/nucleotide products prevent
    a complete pathway balance.'
  target_ids:
  - traitmech:000025
  evidence_ids:
  - source-34
  - source-7
  - source-9
  - source-12
  - source-18
  - source-14
  - source-15
  - source-13
  - source-26
  - source-30
  - source-28
- assessment_id: protein-function-identity
  area: grounding
  topic: Distinct protein entities and current Igni_0341 example
  outcome: supported
  summary: Thirteen protein roles are explicitly reviewed label-only entities; ten
    exact GO activity groundings occur on separate molecular-function nodes. Four
    function nodes remain ungrounded with scope notes. UniProt A8A9C2 is the current
    unreviewed Igni_0341 entry, taxon453591, proteomeUP000000262, entry72/sequence1.
    The failed recombinant preparation remains explicit. Full recursive corpus traversal,
    including ignored files under data/traits, found no candidate node-ID/type conflicts;
    the maintained grounder proposes no changes.
  target_ids:
  - traitmech:000025
  evidence_ids:
  - source-6
  - source-4
  - source-8
  - source-10
  - source-18
- assessment_id: organism-and-assay-scope
  area: evidence
  topic: Trait assignment and tested Pyrobaculum phenotypes
  outcome: supported
  summary: The represented I. hospitalis mechanism is separated from T. neutrophilus/M.
    sedula reaction references and recombinant assays. The recent two-strain Pyrobaculum
    study bounds trait inference from homology and partial isotope labeling; no universal
    claim about all Pyrobaculum is made. Assay temperatures, extrapolated rates, variable
    labeling and inferred cellular yields are not absolute in-vivo flux evidence.
    Jahn2007 is partial publisher extraction; other native source inspection scopes
    remain explicit.
  target_ids:
  - traitmech:000025
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
- assessment_id: source-and-validation
  area: provenance
  topic: Evidence integrity and completed checks
  outcome: supported
  summary: Forty-five source originals and immutable local-library objects plus 83
    exact excerpt occurrences were checked. Guarded mutation, append-only history,
    18 maintained validation/regeneration commands, the live protein-example check
    and exact-source full QC passed. Source-specific quotation totals remained within
    25 words. Drive publication is pending; historical CBORG failures are retained
    and this is author self-review.
  target_ids:
  - traitmech:000025
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
findings: []
actions: []
links:
- research/dicarboxylate-four-hydroxybutyrate-causal-research-2026-12-12.md
- research/dicarboxylate-four-hydroxybutyrate-causal-sources-2026-12-12.json
- history/records/dicarboxylate_four_hydroxybutyrate_cycle/2026-12-12T125029Z-codex-af3f12.yaml
limitations:
- I.hospitalis carbon-flow mechanism supported by cell-extract activities and whole-cell
  isotope labeling, supplemented by selected recombinant enzyme results. Three enzymes
  were catalytically characterized in Flechsler2021; recombinant Igni_0341 remained
  inactive. The complete cycle was not reconstituted from purified I.hospitalis proteins.
  Whole-cell isotope labeling supports carbon connectivity, not absolute flux partition.
  Native cell-extract assays, recombinant proteins and T. neutrophilus/M. sedula reference
  chemistry are distinguished. Ferredoxin donors, several gene assignments and complete
  pathway localization remain unresolved or inferred. Four localization targets were
  measured; protection of nucleic acids is a hypothesis. Lower-temperature assays
  and extrapolated 90-degree kinetic values are not measured in-vivo fluxes. Mixed
  reference protonation states and omitted reductants, oxidized NADP and ligase nucleotide
  products preclude a complete pathway atom/charge/redox balance. Figure captions
  and selected native tables were inspected; figure pixels, supplements and raw data
  were not independently reviewed.
- Methyl viologen was an artificial assay donor for the native reductive activities;
  physiological ferredoxin assignments remain inferred. Succinyl-CoA reductase and
  4-hydroxybutyrate-CoA ligase gene identities are not established here. Igni_0256/0257
  failed to act on 4-hydroxybutyrate, while Igni_0341 was catalytically inactive after
  recombinant preparation. NADH/NADPH preferences are assay-specific and are not exclusive
  physiological cofactor assignments. Only four proteins were localized; whole-cycle
  peripheral localization and nucleic-acid protection remain inferences. Mixed reference
  species and omitted redox/adenylate participants prevent a complete stoichiometric
  energy model. Recent tested Pyrobaculum phenotypes show why homolog presence and
  partial carbon labeling are insufficient for trait assignment. Jahn2007 was inspected
  as a partial publisher-text extraction. Figure pixels, supplements and raw data
  were not independently inspected.
- Library imports are locally durable; Drive publication remains pending. Retained
  CBORG budget failures were not retried. No independent review, paid research, PR
  or merge is claimed.
tags:
- microbiology
- carbon-fixation
- dicarboxylate-four-hydroxybutyrate
- reaction-chemistry
- primary-evidence
```
