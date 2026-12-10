# Ferrosome formation and conditional iron-storage review

- Review: 20261210T160248Z-ferrosome-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T15:10:29Z
- Finished UTC: 2026-12-10T16:02:48Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The representative graph distinguishes collective Fez-system perturbation, mineral-bearing compartment formation and conditional iron-homeostasis physiology, retaining native strain identity and unresolved chemistry.

## Scope And Provenance

All nine nodes and eight edges of ferrosome_iron_storage, three native RS-1 protein component examples, added canonical contexts, corrected FezA evidence interpretation and explicit knowledge gaps. Existing definition, hierarchy and mapping status remain unchanged.

Selection: A microbiological organelle record whose broad process sketch required primary-source and native identity review. Selected Grant, Pi and Byrne experiments are assessed with their genetic, structural and physiological limits.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base da634d659c09948eb540defa4ff5b57bde8b84ad.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000527 | data/traits/morphology/ferrosome.yaml | maintained | ferrosome |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000527 | Maintained command passed. Corpus diagnostics do not confer scientific review on other records. |
| Exact excerpts and isolated graph checks | passed | True | traitmech:000527 | All fourteen new graph/protein excerpts match the inspected source text or native API fields. Isolated graph, predicate, snippet, protein and unapplied-grounding checks pass. |
| Full repository QC | passed | True | traitmech:000527 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### Collective Fez-system requirement and organelle formation

graph: supported. Targets: traitmech:000527.

ferrosome_fez_protein_system contributes to ferrosome_formation, whose output is ferrosome_organelle. Grant co-fractionation and RS-1 joint fezBC deletion plus fezABC complementation support a collectively tested protein ensemble. The proteomics background lacks the magnetosome island. Neither individual FezA necessity nor a fixed molecular complex follows. CN-32 and CGA009 whole-cluster deletions test different component rosters; heterologous success depends on donor and host. Smaller complemented granules and ambiguous proximity to magnetosomes in some host images preclude universal sufficiency or identical morphology claims.

### Conditional accumulation after iron resupply

graph: supported. Targets: traitmech:000527.

ferrosome_iron_resupply promotes ferrosome_formation in the represented RS-1 conditions. Byrne time courses show transient iron/phosphorus-rich inclusions preceding magnetite. Isotope pulse-chase patterns distinguish the inclusions from magnetosomes but do not establish zero exchange between iron pools, direct conversion into magnetosomes or direct mobilization of a single granule. Static membrane proximity does not demonstrate budding.

### Mineral localization, compartment identity and morphology

graph: supported. Targets: traitmech:000527.

non_crystalline_iron_phosphate is located in ferrosome_organelle, which confers ferrosome_trait and enables iron_storage. Pi STEM-EDS and diffraction support Fe/P/O-rich non-crystalline material, without fixing oxidation state, hydration, exact formula or a named crystalline phase. Much microscopy uses a Fur-disrupted strain. Intact-cell, isolated-granule and FIB observations have different membrane-visibility limits. Organelle structure and the organism-level trait are represented separately; protein association and elemental enrichment are not isolated transport measurements.

### Conditional storage physiology under anaerobic iron limitation

scope: supported. Targets: traitmech:000527.

iron_storage contributes to ferrosome_low_iron_growth as a bounded interpretation of the CN-32 experiment. Whole-cluster deletion causes an anaerobic EDTA-associated lag rescued by complementation or iron addition; the aerobic comparison lacks the differential phenotype. Growth does not isolate mineral architecture from other system effects or directly trace stored iron into later enzymes. Lag means time to half-maximum optical density, with baseline/blank subtraction and a disclosed noisy-sample exclusion. Technical replicates and individual-granule measurements are not independent biological replicates.

### Native FezB-dependent recovery after transient overload

scope: supported. Targets: traitmech:000527.

ferrosome_fez_protein_system contributes to ferrosome_transient_overload_recovery in CD196. Clean FezB deletion, genome confirmation and in-trans complementation support this conditional response. Iron excess or iron limitation alone did not give the same growth difference. Bulk pellet-normalized ICP-MS and conditional peroxide assays do not establish molecular transport direction or a universal antioxidant benefit. FezA co-fractionation and collective heterologous expression do not establish an isolated native FezA requirement; the earlier record-evidence note is corrected accordingly. The RS-1 component examples are not asserted to have been assayed in CD196.

### Native RS-1 component references and ensemble identity

grounding: supported. Targets: traitmech:000527.

C4XH21 FezB/DMR_28330, C4XH22 FezC/DMR_28340 and C4XH20 FezA/DMR_28320 are active unreviewed references from taxon 573370, reference proteome UP000009071 and chromosome AP010904. Entry versions are 96/60/61, each sequence version 1. Current genus Solidesulfovibrio corresponds to the source Desulfovibrio RS-1 lineage. Supplementary Table 8 identifies AK80 and the tested derivatives, not independently sequenced exact stock proteins. Automatic zinc-transporter/domain annotations are not primary functional evidence. Domain identities cannot identify the whole ensemble, which retains justified reviewed label-only identity.

### Archived CD196 accessions and excluded different-strain substitutes

evidence: supported. Targets: traitmech:000527.

Pi Table 4 identifies CD196 FezB A0A0H3MZG3 and FezA A0A0H3N443. Current responses report deletion because the proteome is not a reference proteome. UniSave versions 45/26 retain sequence version 1. Exact archived/UniParc/active sequence comparisons identify A0A9R0BIA6 and A0A9R0BIB7 from R20291, taxon 645463, rather than CD196 taxon 645462. These are not substituted for the experimentally studied strain. Six empty current queries are bounded search outcomes, not proof of global absence. Selected Table 4 headers and identity rows were inspected; imputed LFQ is not reinterpreted as direct peptide detection.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s41586-023-06719-9; https://pmc.ncbi.nlm.nih.gov/articles/PMC10822667/ | supports | Main scientific results and relevant methods inspected. Pi host-infection methods are outside the graph scope; Byrne supplements were not inspected.; Original PMC article HTML |
| source-2 | doi:10.1073/pnas.1001290107; https://pmc.ncbi.nlm.nih.gov/articles/PMC2901430/ | supports | Main scientific results and relevant methods inspected. Pi host-infection methods are outside the graph scope; Byrne supplements were not inspected.; Original PMC article HTML |
| source-3 | source:pmc:pi2023-nihms-1956296-f0001-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/be882e5675e5/nihms-1956296-f0001.jpg | supports | Original image visually inspected with the legend and main methods. Selected images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements were not reanalyzed.; Original publisher or PMC figure image |
| source-4 | source:pmc:pi2023-nihms-1956296-f0002-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/2d32124c59fa/nihms-1956296-f0002.jpg | supports | Original image visually inspected with the legend and main methods. Selected images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements were not reanalyzed.; Original publisher or PMC figure image |
| source-5 | source:pmc:pi2023-nihms-1956296-f0003-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/5797bb8878fa/nihms-1956296-f0003.jpg | supports | Original image visually inspected with the legend and main methods. Selected images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements were not reanalyzed.; Original publisher or PMC figure image |
| source-6 | source:pmc:pi2023-nihms-1956296-f0004-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/35246db325ab/nihms-1956296-f0004.jpg | supports | Original image visually inspected with the legend and main methods. Selected images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements were not reanalyzed.; Original publisher or PMC figure image |
| source-7 | source:pmc:pi2023-nihms-1956296-f0010-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/54870527bdaf/nihms-1956296-f0010.jpg | supports | Original image visually inspected with the legend and main methods. Selected images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements were not reanalyzed.; Original publisher or PMC figure image |
| source-8 | source:pmc:pi2023-nihms-1956296-f0011-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/7f2ce611ab02/nihms-1956296-f0011.jpg | supports | Original image visually inspected with the legend and main methods. Selected images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements were not reanalyzed.; Original publisher or PMC figure image |
| source-9 | source:pmc:pi2023-nihms-1956296-f0013-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/56960f8be724/nihms-1956296-f0013.jpg | supports | Original image visually inspected with the legend and main methods. Selected images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements were not reanalyzed.; Original publisher or PMC figure image |
| source-10 | source:pmc:byrne2010-pnas.1001290107fig01-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fa2d/2901430/f7cff6199be6/pnas.1001290107fig01.jpg | supports | Original image visually inspected with the legend and main methods. Selected images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements were not reanalyzed.; Original publisher or PMC figure image |
| source-11 | source:pmc:byrne2010-pnas.1001290107fig02-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fa2d/2901430/04df26b3ccbf/pnas.1001290107fig02.jpg | supports | Original image visually inspected with the legend and main methods. Selected images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements were not reanalyzed.; Original publisher or PMC figure image |
| source-12 | source:pmc:byrne2010-pnas.1001290107fig04-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fa2d/2901430/8a0410dbc6b6/pnas.1001290107fig04.jpg | supports | Original image visually inspected with the legend and main methods. Selected images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements were not reanalyzed.; Original publisher or PMC figure image |
| source-13 | source:uniprot:CD196_0533-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3ACD196_0533&amp;format=json&amp;size=10 | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-14 | source:uniprot:CD196_0534-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3ACD196_0534&amp;format=json&amp;size=10 | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-15 | source:uniprot:CD196_0533-gene-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene%3ACD196_0533&amp;format=json&amp;size=10 | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-16 | source:uniprot:CD196_0534-gene-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene%3ACD196_0534&amp;format=json&amp;size=10 | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-17 | source:uniprot:CD196-locus-anywhere-search-json; https://rest.uniprot.org/uniprotkb/search?query=CD196_0533+OR+CD196_0534&amp;format=json&amp;size=10 | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-18 | source:uniprot:FezB-difficile-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene%3AfezB+AND+taxonomy_id%3A1496&amp;format=json&amp;size=10 | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-19 | source:uniprot-proteomes:UP000002068-json; https://rest.uniprot.org/proteomes/UP000002068.json | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-20 | source:springer:pi2023-table-S4-xlsx; https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-023-06719-9/MediaObjects/41586_2023_6719_MOESM4_ESM.xlsx | supports | Pi selected FezA/FezB protein identity rows and headers inspected. Imputed LFQ values are not reinterpreted as detected raw peptides; the entire proteomic dataset was not reanalyzed.; Original publisher Supplementary Table 4 XLSX |
| source-21 | source:uniprot:A0A0H3MZG3-json; https://rest.uniprot.org/uniprotkb/A0A0H3MZG3.json | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-22 | source:uniprot:A0A0H3N443-json; https://rest.uniprot.org/uniprotkb/A0A0H3N443.json | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-23 | source:uniprot-unisave:A0A0H3MZG3-history-json; https://rest.uniprot.org/unisave/A0A0H3MZG3?format=json | context_only | Historical CD196 entry/sequence versions and source loci verified. These responses do not make deleted accessions active.; Original UniSave archive response |
| source-24 | source:uniprot-unisave:A0A0H3N443-history-json; https://rest.uniprot.org/unisave/A0A0H3N443?format=json | context_only | Historical CD196 entry/sequence versions and source loci verified. These responses do not make deleted accessions active.; Original UniSave archive response |
| source-25 | source:uniprot-unisave:A0A0H3MZG3-v45-txt; https://rest.uniprot.org/unisave/A0A0H3MZG3?format=txt&amp;versions=45 | context_only | Historical CD196 entry/sequence versions and source loci verified. These responses do not make deleted accessions active.; Original UniSave archive response |
| source-26 | source:uniprot-uniparc:A0A0H3MZG3-search-json; https://rest.uniprot.org/uniparc/search?query=A0A0H3MZG3&amp;format=json&amp;size=10 | context_only | Exact full-sequence correspondence checked between archived CD196 and active R20291 entries. Sequence identity does not establish R20291 phenotype or regulation; no silent strain substitution.; Original UniParc search JSON |
| source-27 | source:uniprot-unisave:A0A0H3N443-v26-txt; https://rest.uniprot.org/unisave/A0A0H3N443?format=txt&amp;versions=26 | context_only | Historical CD196 entry/sequence versions and source loci verified. These responses do not make deleted accessions active.; Original UniSave archive response |
| source-28 | source:uniprot-uniparc:A0A0H3N443-search-json; https://rest.uniprot.org/uniparc/search?query=A0A0H3N443&amp;format=json&amp;size=10 | context_only | Exact full-sequence correspondence checked between archived CD196 and active R20291 entries. Sequence identity does not establish R20291 phenotype or regulation; no silent strain substitution.; Original UniParc search JSON |
| source-29 | source:uniprot:A0A9R0BIA6-json; https://rest.uniprot.org/uniprotkb/A0A9R0BIA6.json | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-30 | source:uniprot:A0A9R0BIB7-json; https://rest.uniprot.org/uniprotkb/A0A9R0BIB7.json | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-31 | source:uniprot:DMR_28330-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3ADMR_28330&amp;format=json&amp;size=10 | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-32 | source:uniprot:DMR_28340-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3ADMR_28340&amp;format=json&amp;size=10 | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-33 | source:uniprot:DMR_28320-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3ADMR_28320&amp;format=json&amp;size=10 | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-34 | source:uniprot:C4XH21-json; https://rest.uniprot.org/uniprotkb/C4XH21.json | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-35 | source:uniprot:C4XH22-json; https://rest.uniprot.org/uniprotkb/C4XH22.json | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-36 | source:uniprot:C4XH20-json; https://rest.uniprot.org/uniprotkb/C4XH20.json | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-37 | source:uniprot-proteomes:UP000009071-json; https://rest.uniprot.org/proteomes/UP000009071.json | context_only | Current accession, locus, taxonomy, proteome or bounded search result inspected. RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291 candidates document the identity limitation; automatic transport annotations do not establish biochemical function.; Original UniProt API JSON |
| source-38 | source:web-extract:grant2022-pdf-capture-json; https://escholarship.org/content/qt578797dw/qt578797dw_noSplash_b49f1b4937d183540024f588c1ffb6b4.pdf | supports | Grant main Results, Discussion and Methods plus figure legends inspected through the public PDF web extractor. Exact returned page/line locators and three overlapping captures are preserved. Original local PDF requests failed; these captures are not represented as original downloads.; Web-extracted author-manuscript PDF text capture; not original PDF bytes. Access timestamp records this local capture inspection; the exact remote PDF retrieval time is unknown. The manifest separately records local capture assembly time. |
| source-39 | source:springer:grant2022-figure1-png; https://media.springernature.com/lw1200/springer-static/image/art%3A10.1038%2Fs41586-022-04741-x/MediaObjects/41586_2022_4741_Fig1_HTML.png | supports | Original image visually inspected with the legend and main methods. Selected images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements were not reanalyzed.; Original publisher or PMC figure image |
| source-40 | source:springer:grant2022-figure2-png; https://media.springernature.com/lw1200/springer-static/image/art%3A10.1038%2Fs41586-022-04741-x/MediaObjects/41586_2022_4741_Fig2_HTML.png | supports | Original image visually inspected with the legend and main methods. Selected images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements were not reanalyzed.; Original publisher or PMC figure image |
| source-41 | source:springer:grant2022-figure3-png; https://media.springernature.com/lw1200/springer-static/image/art%3A10.1038%2Fs41586-022-04741-x/MediaObjects/41586_2022_4741_Fig3_HTML.png | supports | Original image visually inspected with the legend and main methods. Selected images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements were not reanalyzed.; Original publisher or PMC figure image |
| source-42 | source:springer:grant2022-table8-pdf; https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-022-04741-x/MediaObjects/41586_2022_4741_MOESM9_ESM.pdf | supports | Grant experimental strain identities inspected against the main methods; native reference genomes and experimental derivatives remain distinct.; Original publisher Supplementary Table 8 PDF |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide scientific completion is implied.
- The represented mechanism is supported at the collective protein-system, organelle and conditional physiology levels. Individual transporter chemistry, universal accessory composition, membrane biogenesis and direct iron release/reuse remain unresolved.
- Pi relevant main Results/Discussion and organelle/genetic methods, Byrne main text and Grant main Results/Discussion/Methods plus figure legends were inspected. Thirteen original figures were visually inspected. Pi Supplementary Table 4 selected identity rows/headers and Grant Supplementary Table 8 text were inspected; other supplements and raw measurements were not independently analyzed.
- Grant full text was read through the public author-manuscript PDF web extractor. The preserved capture is labeled as extracted text, not original PDF bytes. Local PDF requests returned empty responses; Europe PMC XML timed out. The web screenshot bridge did not expose images and is not counted as visual inspection.
- Forty-two source objects have verified hashes and receipts: forty-one originals and one labeled extraction capture. One object is shared through Drive; forty-one are durable imports with publication pending. Remote retrieval time is unknown for the web capture; its review timestamp records local inspection rather than remote acquisition.
- CD196 deleted entries and exact-sequence R20291 candidates are retained as provenance, not falsely represented as active native CD196 examples. Query failures and limited empty searches do not establish global absence.
- Unassessed recent preprint leads support no graph claim. Host-infection mechanisms are outside this review. No paid call, author contact or access-control bypass was used.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T160248Z-ferrosome-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Ferrosome formation and conditional iron-storage review
started_at: '2026-12-10T15:10:29Z'
finished_at: '2026-12-10T16:02:48Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this primary-source review; it is neither
    independent review nor human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The representative graph distinguishes collective Fez-system perturbation,
  mineral-bearing compartment formation and conditional iron-homeostasis physiology,
  retaining native strain identity and unresolved chemistry.
source:
  git_revision: da634d659c09948eb540defa4ff5b57bde8b84ad
  state: git_commit
  inputs:
  - path: data/traits/morphology/ferrosome.yaml
    sha256: d73e05b32d1bbd64bbd1ab1ebda64ee668784e33d6003ab6835f6b4147f73295
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: 891678c983c2283a47c81c47950b35753981e9339d105f3bbdda92a1f5ab7f42
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: history/records/ferrosome/2026-12-10T154600Z-codex-cfb00e.yaml
    sha256: 7731ca32521e980598e8c7e60206432a7a377f89589826c13dd4e8b08ab27b72
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/ferrosome-causal-curation-2026-12-10.md
    sha256: 45f7a57d675560e6504c56fbcb5988f38acbbda14c6255ed0ace5c530e4ae881
    role: context
  - path: research/ferrosome-causal-sources-2026-12-10.json
    sha256: c6a0d1b33315d7f0e33fabbc4b6c25c1322903da8e6fa4802ae15993c7715ad5
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All nine nodes and eight edges of ferrosome_iron_storage, three native
    RS-1 protein component examples, added canonical contexts, corrected FezA evidence
    interpretation and explicit knowledge gaps. Existing definition, hierarchy and
    mapping status remain unchanged.
  selection: A microbiological organelle record whose broad process sketch required
    primary-source and native identity review. Selected Grant, Pi and Byrne experiments
    are assessed with their genetic, structural and physiological limits.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000527
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records and host-infection mechanisms
    reason: Outside this scientific observation.
targets:
- target_id: traitmech:000527
  path: data/traits/morphology/ferrosome.yaml
  label: ferrosome
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/ferrosome.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just audit-uniprot --merge-existing --accession C4XH21 --accession C4XH22
    --accession C4XH20
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed. Corpus diagnostics do not confer scientific
    review on other records.
  target_ids:
  - traitmech:000527
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Exact excerpts and isolated graph checks
  status: passed
  required: true
  summary: All fourteen new graph/protein excerpts match the inspected source text
    or native API fields. Isolated graph, predicate, snippet, protein and unapplied-grounding
    checks pass.
  target_ids:
  - traitmech:000527
  command: uv run python .temp/causal-20261210/check_ferrosome_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000527
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s41586-023-06719-9
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC10822667/
  accessed_at: '2026-12-10T15:12:06Z'
  support: supports
  summary: Main scientific results and relevant methods inspected. Pi host-infection
    methods are outside the graph scope; Byrne supplements were not inspected.; Original
    PMC article HTML
  snapshot_sha256: b6b4200a5d9f5992fb02dcafda7e0eeea704163528fa5f7492f13106a2e5a6f5
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1073/pnas.1001290107
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2901430/
  accessed_at: '2026-12-10T15:17:50Z'
  support: supports
  summary: Main scientific results and relevant methods inspected. Pi host-infection
    methods are outside the graph scope; Byrne supplements were not inspected.; Original
    PMC article HTML
  snapshot_sha256: c6fcfc3e42e3a7ce848e416736bcc8e4a87a15622ecf72f884431153268d5572
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:pi2023-nihms-1956296-f0001-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/be882e5675e5/nihms-1956296-f0001.jpg
  accessed_at: '2026-12-10T15:16:49Z'
  support: supports
  summary: Original image visually inspected with the legend and main methods. Selected
    images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant
    Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements
    were not reanalyzed.; Original publisher or PMC figure image
  snapshot_sha256: b2d7452d07d1d7199dba73adafc7de164f4344de3505de3cb1a5e0ee17b39a2f
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:pi2023-nihms-1956296-f0002-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/2d32124c59fa/nihms-1956296-f0002.jpg
  accessed_at: '2026-12-10T15:17:03Z'
  support: supports
  summary: Original image visually inspected with the legend and main methods. Selected
    images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant
    Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements
    were not reanalyzed.; Original publisher or PMC figure image
  snapshot_sha256: 94fc50ee0c462171bc387a64caf027ae24d945bff5df5bd1c74b730798b6078a
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:pi2023-nihms-1956296-f0003-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/5797bb8878fa/nihms-1956296-f0003.jpg
  accessed_at: '2026-12-10T15:17:18Z'
  support: supports
  summary: Original image visually inspected with the legend and main methods. Selected
    images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant
    Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements
    were not reanalyzed.; Original publisher or PMC figure image
  snapshot_sha256: 9fdcb2e5ad5038e4031bedb27ec330473b1f6600da1fb245c3cf78d7532df5db
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:pi2023-nihms-1956296-f0004-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/35246db325ab/nihms-1956296-f0004.jpg
  accessed_at: '2026-12-10T15:17:34Z'
  support: supports
  summary: Original image visually inspected with the legend and main methods. Selected
    images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant
    Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements
    were not reanalyzed.; Original publisher or PMC figure image
  snapshot_sha256: 7f55dca0b1ae9e58267b124f5e875b465b01ea01334896aad1f047e80e94f4e0
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:pi2023-nihms-1956296-f0010-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/54870527bdaf/nihms-1956296-f0010.jpg
  accessed_at: '2026-12-10T15:17:47Z'
  support: supports
  summary: Original image visually inspected with the legend and main methods. Selected
    images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant
    Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements
    were not reanalyzed.; Original publisher or PMC figure image
  snapshot_sha256: a1d0c65bc39d66f613fe9d8c567b1c0a86c2dc7043f9e8fb3abd46b9432c66af
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:pi2023-nihms-1956296-f0011-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/7f2ce611ab02/nihms-1956296-f0011.jpg
  accessed_at: '2026-12-10T15:18:01Z'
  support: supports
  summary: Original image visually inspected with the legend and main methods. Selected
    images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant
    Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements
    were not reanalyzed.; Original publisher or PMC figure image
  snapshot_sha256: cb8829fd7adc433540c1d585606da74583a7213156ae9527a886327c2a4f9d98
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:pi2023-nihms-1956296-f0013-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/24cf/10822667/56960f8be724/nihms-1956296-f0013.jpg
  accessed_at: '2026-12-10T15:18:13Z'
  support: supports
  summary: Original image visually inspected with the legend and main methods. Selected
    images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant
    Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements
    were not reanalyzed.; Original publisher or PMC figure image
  snapshot_sha256: 59933e55f06915656020bc1814ca59739fb2c9871445c3a8df705e8dc7a08f08
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:byrne2010-pnas.1001290107fig01-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fa2d/2901430/f7cff6199be6/pnas.1001290107fig01.jpg
  accessed_at: '2026-12-10T15:23:37Z'
  support: supports
  summary: Original image visually inspected with the legend and main methods. Selected
    images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant
    Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements
    were not reanalyzed.; Original publisher or PMC figure image
  snapshot_sha256: f4b182c244061118bbf62ebe67ab421e86797092610bb269eeac5b03d68b39f1
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:byrne2010-pnas.1001290107fig02-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fa2d/2901430/04df26b3ccbf/pnas.1001290107fig02.jpg
  accessed_at: '2026-12-10T15:23:50Z'
  support: supports
  summary: Original image visually inspected with the legend and main methods. Selected
    images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant
    Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements
    were not reanalyzed.; Original publisher or PMC figure image
  snapshot_sha256: 99439fbe41544543f75bb2c1a9906703f9178a4045c14051cd7b79ce3c999598
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:byrne2010-pnas.1001290107fig04-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fa2d/2901430/8a0410dbc6b6/pnas.1001290107fig04.jpg
  accessed_at: '2026-12-10T15:24:04Z'
  support: supports
  summary: Original image visually inspected with the legend and main methods. Selected
    images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant
    Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements
    were not reanalyzed.; Original publisher or PMC figure image
  snapshot_sha256: 141bfa8c05d0409b755e291193cea06631646c1ba4aa2f8ae496e4f4f5a0c72d
- evidence_id: source-13
  kind: database
  reference: source:uniprot:CD196_0533-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3ACD196_0533&format=json&size=10
  accessed_at: '2026-12-10T15:15:57Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: 0aa9872c9a3e639bbf48e9180a11adec500cea577e2a56c6869a06c986c86ebc
- evidence_id: source-14
  kind: database
  reference: source:uniprot:CD196_0534-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3ACD196_0534&format=json&size=10
  accessed_at: '2026-12-10T15:16:09Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: 0e6f83e698ff1cc4d8ce19623abd4252e2faf47438a482e9ba0d38a4faeaa159
- evidence_id: source-15
  kind: database
  reference: source:uniprot:CD196_0533-gene-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3ACD196_0533&format=json&size=10
  accessed_at: '2026-12-10T15:16:49Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: 0dceb96a16b16c1062faf3d4f590d6673fcb8850dba43fc91235e6a65a58fc26
- evidence_id: source-16
  kind: database
  reference: source:uniprot:CD196_0534-gene-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3ACD196_0534&format=json&size=10
  accessed_at: '2026-12-10T15:17:03Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: 6c6448d4d117ed6e10ba5349e5527462ee1117327eb21e67ba3ae6fe9ba1275a
- evidence_id: source-17
  kind: database
  reference: source:uniprot:CD196-locus-anywhere-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=CD196_0533+OR+CD196_0534&format=json&size=10
  accessed_at: '2026-12-10T15:17:48Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: 712b98f6b8c007035c0c55986f7b57497d2e78697d2cf585987754e50ee78bd2
- evidence_id: source-18
  kind: database
  reference: source:uniprot:FezB-difficile-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3AfezB+AND+taxonomy_id%3A1496&format=json&size=10
  accessed_at: '2026-12-10T15:18:03Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: 3652c1a947bad0fe77695116fc1f0a3dc1a157e3a9252999a1bca44e7313e432
- evidence_id: source-19
  kind: database
  reference: source:uniprot-proteomes:UP000002068-json
  locator: https://rest.uniprot.org/proteomes/UP000002068.json
  accessed_at: '2026-12-10T15:19:22Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: cc30f9ad4208e7919de2c5cba7636450a601f13be2955af3975e9ae7371f5274
- evidence_id: source-20
  kind: primary_source
  reference: source:springer:pi2023-table-S4-xlsx
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-023-06719-9/MediaObjects/41586_2023_6719_MOESM4_ESM.xlsx
  accessed_at: '2026-12-10T15:21:41Z'
  support: supports
  summary: Pi selected FezA/FezB protein identity rows and headers inspected. Imputed
    LFQ values are not reinterpreted as detected raw peptides; the entire proteomic
    dataset was not reanalyzed.; Original publisher Supplementary Table 4 XLSX
  snapshot_sha256: 1b60da54981a340455b9b4c0c81103d5c95550c1bf7fa4e64ded7430a20e46f4
- evidence_id: source-21
  kind: database
  reference: source:uniprot:A0A0H3MZG3-json
  locator: https://rest.uniprot.org/uniprotkb/A0A0H3MZG3.json
  accessed_at: '2026-12-10T15:22:46Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: 4044970ef68ba80ff9b34215d22901dc267ca34a4907859a6b600c2359ac937a
- evidence_id: source-22
  kind: database
  reference: source:uniprot:A0A0H3N443-json
  locator: https://rest.uniprot.org/uniprotkb/A0A0H3N443.json
  accessed_at: '2026-12-10T15:22:59Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: f0dbc5bf5f532e94d4bf62215d1310a52632624250bf5e76cdf5507aeb5e1d72
- evidence_id: source-23
  kind: database
  reference: source:uniprot-unisave:A0A0H3MZG3-history-json
  locator: https://rest.uniprot.org/unisave/A0A0H3MZG3?format=json
  accessed_at: '2026-12-10T15:26:43Z'
  support: context_only
  summary: Historical CD196 entry/sequence versions and source loci verified. These
    responses do not make deleted accessions active.; Original UniSave archive response
  snapshot_sha256: 9aa4b5b4821e595cae2ae890920adb8709f5b633c7733353784a04292fa8300b
- evidence_id: source-24
  kind: database
  reference: source:uniprot-unisave:A0A0H3N443-history-json
  locator: https://rest.uniprot.org/unisave/A0A0H3N443?format=json
  accessed_at: '2026-12-10T15:26:55Z'
  support: context_only
  summary: Historical CD196 entry/sequence versions and source loci verified. These
    responses do not make deleted accessions active.; Original UniSave archive response
  snapshot_sha256: 46e81a7b90834bf325f4e6aab9f774a4af11f2ae99250e0051791315de87ebdb
- evidence_id: source-25
  kind: database
  reference: source:uniprot-unisave:A0A0H3MZG3-v45-txt
  locator: https://rest.uniprot.org/unisave/A0A0H3MZG3?format=txt&versions=45
  accessed_at: '2026-12-10T15:27:46Z'
  support: context_only
  summary: Historical CD196 entry/sequence versions and source loci verified. These
    responses do not make deleted accessions active.; Original UniSave archive response
  snapshot_sha256: dbd6640508865a12b88a0e6c1621f9619135905534647fb3d70b0adc11df7d6a
- evidence_id: source-26
  kind: database
  reference: source:uniprot-uniparc:A0A0H3MZG3-search-json
  locator: https://rest.uniprot.org/uniparc/search?query=A0A0H3MZG3&format=json&size=10
  accessed_at: '2026-12-10T15:27:59Z'
  support: context_only
  summary: Exact full-sequence correspondence checked between archived CD196 and active
    R20291 entries. Sequence identity does not establish R20291 phenotype or regulation;
    no silent strain substitution.; Original UniParc search JSON
  snapshot_sha256: 070a0f14cea95cdad3c8202cf8c02e301dac70fa475563758eec29a6d9c97442
- evidence_id: source-27
  kind: database
  reference: source:uniprot-unisave:A0A0H3N443-v26-txt
  locator: https://rest.uniprot.org/unisave/A0A0H3N443?format=txt&versions=26
  accessed_at: '2026-12-10T15:28:12Z'
  support: context_only
  summary: Historical CD196 entry/sequence versions and source loci verified. These
    responses do not make deleted accessions active.; Original UniSave archive response
  snapshot_sha256: 701657b1992eac65fb243ad737033ee4b49f95b21539b9ee7a9f992ed790fc17
- evidence_id: source-28
  kind: database
  reference: source:uniprot-uniparc:A0A0H3N443-search-json
  locator: https://rest.uniprot.org/uniparc/search?query=A0A0H3N443&format=json&size=10
  accessed_at: '2026-12-10T15:28:24Z'
  support: context_only
  summary: Exact full-sequence correspondence checked between archived CD196 and active
    R20291 entries. Sequence identity does not establish R20291 phenotype or regulation;
    no silent strain substitution.; Original UniParc search JSON
  snapshot_sha256: 00086fe35dd8d287f2a396aed45743b61a8c685b0a2c7e121a1623e2dd230077
- evidence_id: source-29
  kind: database
  reference: source:uniprot:A0A9R0BIA6-json
  locator: https://rest.uniprot.org/uniprotkb/A0A9R0BIA6.json
  accessed_at: '2026-12-10T15:29:03Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: 68e913b8841a9e00fa9a4820eb233ba836c8026193520483ef892f2b7ec0a10b
- evidence_id: source-30
  kind: database
  reference: source:uniprot:A0A9R0BIB7-json
  locator: https://rest.uniprot.org/uniprotkb/A0A9R0BIB7.json
  accessed_at: '2026-12-10T15:29:17Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: 082ca3c27588932f00b818cfb1d88e09e22878daca0d1c84df37c7206d1aa35b
- evidence_id: source-31
  kind: database
  reference: source:uniprot:DMR_28330-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3ADMR_28330&format=json&size=10
  accessed_at: '2026-12-10T15:31:27Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: d91600dab40405b14d2454d3a7d0de0abc8eece20008e6bb48702333e0cf7bbd
- evidence_id: source-32
  kind: database
  reference: source:uniprot:DMR_28340-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3ADMR_28340&format=json&size=10
  accessed_at: '2026-12-10T15:31:39Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: ed59082ccf8bb5364732cc49ad56b4bca179c0441d8689e7a978c92887c5254b
- evidence_id: source-33
  kind: database
  reference: source:uniprot:DMR_28320-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3ADMR_28320&format=json&size=10
  accessed_at: '2026-12-10T15:31:52Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: 8952c692b71628f52623aa2834c359260f411a99b883405d72deb8ca1c116be2
- evidence_id: source-34
  kind: database
  reference: source:uniprot:C4XH21-json
  locator: https://rest.uniprot.org/uniprotkb/C4XH21.json
  accessed_at: '2026-12-10T15:32:23Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: 1f5fe758852bcccf942f1c6dcd89534095caf353f704d8066f5c211bc1805dc7
- evidence_id: source-35
  kind: database
  reference: source:uniprot:C4XH22-json
  locator: https://rest.uniprot.org/uniprotkb/C4XH22.json
  accessed_at: '2026-12-10T15:32:35Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: 27e1e376ac70f849230d30bb2df57996a406d51cbd967acf765c41d8df91f15f
- evidence_id: source-36
  kind: database
  reference: source:uniprot:C4XH20-json
  locator: https://rest.uniprot.org/uniprotkb/C4XH20.json
  accessed_at: '2026-12-10T15:32:48Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: bd3f7f244476bb717608ffac6baa5893d4b6624365da26b721abf5f527132ce9
- evidence_id: source-37
  kind: database
  reference: source:uniprot-proteomes:UP000009071-json
  locator: https://rest.uniprot.org/proteomes/UP000009071.json
  accessed_at: '2026-12-10T15:33:52Z'
  support: context_only
  summary: Current accession, locus, taxonomy, proteome or bounded search result inspected.
    RS-1 native entries anchor the graph. Deleted CD196 entries and distinct R20291
    candidates document the identity limitation; automatic transport annotations do
    not establish biochemical function.; Original UniProt API JSON
  snapshot_sha256: 3661014efcac6dff0dc7e49213533a6f4c3178322a3ab9aa3f0addd055ec3a15
- evidence_id: source-38
  kind: primary_source
  reference: source:web-extract:grant2022-pdf-capture-json
  locator: https://escholarship.org/content/qt578797dw/qt578797dw_noSplash_b49f1b4937d183540024f588c1ffb6b4.pdf
  accessed_at: '2026-12-10T16:02:48Z'
  support: supports
  summary: Grant main Results, Discussion and Methods plus figure legends inspected
    through the public PDF web extractor. Exact returned page/line locators and three
    overlapping captures are preserved. Original local PDF requests failed; these
    captures are not represented as original downloads.; Web-extracted author-manuscript
    PDF text capture; not original PDF bytes. Access timestamp records this local
    capture inspection; the exact remote PDF retrieval time is unknown. The manifest
    separately records local capture assembly time.
  snapshot_sha256: 668d64634f6b6b0ccbb95f9e346e67e8855aa24e982364fc320ca123d972839e
- evidence_id: source-39
  kind: primary_source
  reference: source:springer:grant2022-figure1-png
  locator: https://media.springernature.com/lw1200/springer-static/image/art%3A10.1038%2Fs41586-022-04741-x/MediaObjects/41586_2022_4741_Fig1_HTML.png
  accessed_at: '2026-12-10T15:32:50Z'
  support: supports
  summary: Original image visually inspected with the legend and main methods. Selected
    images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant
    Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements
    were not reanalyzed.; Original publisher or PMC figure image
  snapshot_sha256: e958926183287817cbd0e2609f340dce2d2cb1944d4470173073af86df9ace0d
- evidence_id: source-40
  kind: primary_source
  reference: source:springer:grant2022-figure2-png
  locator: https://media.springernature.com/lw1200/springer-static/image/art%3A10.1038%2Fs41586-022-04741-x/MediaObjects/41586_2022_4741_Fig2_HTML.png
  accessed_at: '2026-12-10T15:33:05Z'
  support: supports
  summary: Original image visually inspected with the legend and main methods. Selected
    images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant
    Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements
    were not reanalyzed.; Original publisher or PMC figure image
  snapshot_sha256: 73d2c1c4e3a33bfa57c7d5a055536aaa65870a49065d7fe6adcc7fd310e85e88
- evidence_id: source-41
  kind: primary_source
  reference: source:springer:grant2022-figure3-png
  locator: https://media.springernature.com/lw1200/springer-static/image/art%3A10.1038%2Fs41586-022-04741-x/MediaObjects/41586_2022_4741_Fig3_HTML.png
  accessed_at: '2026-12-10T15:36:22Z'
  support: supports
  summary: Original image visually inspected with the legend and main methods. Selected
    images are Pi Figures 1–4 and Extended Data 5/6/8, Byrne Figures 1/2/4, and Grant
    Figures 1–3. Pixel dimensions limit quantitative interpretation; raw measurements
    were not reanalyzed.; Original publisher or PMC figure image
  snapshot_sha256: 92c4503aad0faa7fb8457bfc3c3f1777f7acad00b13b378188b7d925bf836a4b
- evidence_id: source-42
  kind: primary_source
  reference: source:springer:grant2022-table8-pdf
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-022-04741-x/MediaObjects/41586_2022_4741_MOESM9_ESM.pdf
  accessed_at: '2026-12-10T15:39:27Z'
  support: supports
  summary: Grant experimental strain identities inspected against the main methods;
    native reference genomes and experimental derivatives remain distinct.; Original
    publisher Supplementary Table 8 PDF
  snapshot_sha256: f39f7870349e161d89b4fdd3cdc8a8f1bad97a13147f470d2238052ad4296061
assessments:
- assessment_id: formation
  area: graph
  topic: Collective Fez-system requirement and organelle formation
  outcome: supported
  summary: ferrosome_fez_protein_system contributes to ferrosome_formation, whose
    output is ferrosome_organelle. Grant co-fractionation and RS-1 joint fezBC deletion
    plus fezABC complementation support a collectively tested protein ensemble. The
    proteomics background lacks the magnetosome island. Neither individual FezA necessity
    nor a fixed molecular complex follows. CN-32 and CGA009 whole-cluster deletions
    test different component rosters; heterologous success depends on donor and host.
    Smaller complemented granules and ambiguous proximity to magnetosomes in some
    host images preclude universal sufficiency or identical morphology claims.
  target_ids:
  - traitmech:000527
  evidence_ids:
  - source-38
  - source-39
  - source-40
  - source-42
- assessment_id: resupply
  area: graph
  topic: Conditional accumulation after iron resupply
  outcome: supported
  summary: ferrosome_iron_resupply promotes ferrosome_formation in the represented
    RS-1 conditions. Byrne time courses show transient iron/phosphorus-rich inclusions
    preceding magnetite. Isotope pulse-chase patterns distinguish the inclusions from
    magnetosomes but do not establish zero exchange between iron pools, direct conversion
    into magnetosomes or direct mobilization of a single granule. Static membrane
    proximity does not demonstrate budding.
  target_ids:
  - traitmech:000527
  evidence_ids:
  - source-2
  - source-10
  - source-11
  - source-12
- assessment_id: mineral
  area: graph
  topic: Mineral localization, compartment identity and morphology
  outcome: supported
  summary: non_crystalline_iron_phosphate is located in ferrosome_organelle, which
    confers ferrosome_trait and enables iron_storage. Pi STEM-EDS and diffraction
    support Fe/P/O-rich non-crystalline material, without fixing oxidation state,
    hydration, exact formula or a named crystalline phase. Much microscopy uses a
    Fur-disrupted strain. Intact-cell, isolated-granule and FIB observations have
    different membrane-visibility limits. Organelle structure and the organism-level
    trait are represented separately; protein association and elemental enrichment
    are not isolated transport measurements.
  target_ids:
  - traitmech:000527
  evidence_ids:
  - source-1
  - source-3
  - source-4
  - source-7
  - source-8
- assessment_id: low-iron-growth
  area: scope
  topic: Conditional storage physiology under anaerobic iron limitation
  outcome: supported
  summary: iron_storage contributes to ferrosome_low_iron_growth as a bounded interpretation
    of the CN-32 experiment. Whole-cluster deletion causes an anaerobic EDTA-associated
    lag rescued by complementation or iron addition; the aerobic comparison lacks
    the differential phenotype. Growth does not isolate mineral architecture from
    other system effects or directly trace stored iron into later enzymes. Lag means
    time to half-maximum optical density, with baseline/blank subtraction and a disclosed
    noisy-sample exclusion. Technical replicates and individual-granule measurements
    are not independent biological replicates.
  target_ids:
  - traitmech:000527
  evidence_ids:
  - source-38
  - source-41
- assessment_id: overload
  area: scope
  topic: Native FezB-dependent recovery after transient overload
  outcome: supported
  summary: ferrosome_fez_protein_system contributes to ferrosome_transient_overload_recovery
    in CD196. Clean FezB deletion, genome confirmation and in-trans complementation
    support this conditional response. Iron excess or iron limitation alone did not
    give the same growth difference. Bulk pellet-normalized ICP-MS and conditional
    peroxide assays do not establish molecular transport direction or a universal
    antioxidant benefit. FezA co-fractionation and collective heterologous expression
    do not establish an isolated native FezA requirement; the earlier record-evidence
    note is corrected accordingly. The RS-1 component examples are not asserted to
    have been assayed in CD196.
  target_ids:
  - traitmech:000527
  evidence_ids:
  - source-1
  - source-5
  - source-6
  - source-9
  - source-20
- assessment_id: rs1-identity
  area: grounding
  topic: Native RS-1 component references and ensemble identity
  outcome: supported
  summary: C4XH21 FezB/DMR_28330, C4XH22 FezC/DMR_28340 and C4XH20 FezA/DMR_28320
    are active unreviewed references from taxon 573370, reference proteome UP000009071
    and chromosome AP010904. Entry versions are 96/60/61, each sequence version 1.
    Current genus Solidesulfovibrio corresponds to the source Desulfovibrio RS-1 lineage.
    Supplementary Table 8 identifies AK80 and the tested derivatives, not independently
    sequenced exact stock proteins. Automatic zinc-transporter/domain annotations
    are not primary functional evidence. Domain identities cannot identify the whole
    ensemble, which retains justified reviewed label-only identity.
  target_ids:
  - traitmech:000527
  evidence_ids:
  - source-38
  - source-42
  - source-34
  - source-35
  - source-36
  - source-37
- assessment_id: cd196-identity
  area: evidence
  topic: Archived CD196 accessions and excluded different-strain substitutes
  outcome: supported
  summary: Pi Table 4 identifies CD196 FezB A0A0H3MZG3 and FezA A0A0H3N443. Current
    responses report deletion because the proteome is not a reference proteome. UniSave
    versions 45/26 retain sequence version 1. Exact archived/UniParc/active sequence
    comparisons identify A0A9R0BIA6 and A0A9R0BIB7 from R20291, taxon 645463, rather
    than CD196 taxon 645462. These are not substituted for the experimentally studied
    strain. Six empty current queries are bounded search outcomes, not proof of global
    absence. Selected Table 4 headers and identity rows were inspected; imputed LFQ
    is not reinterpreted as direct peptide detection.
  target_ids:
  - traitmech:000527
  evidence_ids:
  - source-1
  - source-20
  - source-21
  - source-22
  - source-25
  - source-27
  - source-26
  - source-28
  - source-29
  - source-30
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide scientific
  completion is implied.
- The represented mechanism is supported at the collective protein-system, organelle
  and conditional physiology levels. Individual transporter chemistry, universal accessory
  composition, membrane biogenesis and direct iron release/reuse remain unresolved.
- Pi relevant main Results/Discussion and organelle/genetic methods, Byrne main text
  and Grant main Results/Discussion/Methods plus figure legends were inspected. Thirteen
  original figures were visually inspected. Pi Supplementary Table 4 selected identity
  rows/headers and Grant Supplementary Table 8 text were inspected; other supplements
  and raw measurements were not independently analyzed.
- Grant full text was read through the public author-manuscript PDF web extractor.
  The preserved capture is labeled as extracted text, not original PDF bytes. Local
  PDF requests returned empty responses; Europe PMC XML timed out. The web screenshot
  bridge did not expose images and is not counted as visual inspection.
- 'Forty-two source objects have verified hashes and receipts: forty-one originals
  and one labeled extraction capture. One object is shared through Drive; forty-one
  are durable imports with publication pending. Remote retrieval time is unknown for
  the web capture; its review timestamp records local inspection rather than remote
  acquisition.'
- CD196 deleted entries and exact-sequence R20291 candidates are retained as provenance,
  not falsely represented as active native CD196 examples. Query failures and limited
  empty searches do not establish global absence.
- Unassessed recent preprint leads support no graph claim. Host-infection mechanisms
  are outside this review. No paid call, author contact or access-control bypass was
  used.
links:
- research/ferrosome-causal-curation-2026-12-10.md
- research/ferrosome-causal-sources-2026-12-10.json
- history/records/ferrosome/2026-12-10T154600Z-codex-cfb00e.yaml
tags:
- microbiology
- ferrosome
- iron-storage
- causal-graphs
```
