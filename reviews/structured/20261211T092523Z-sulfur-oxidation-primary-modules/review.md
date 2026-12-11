# Primary experimental modules for microbial sulfur oxidation

- Review: 20261211T092523Z-sulfur-oxidation-primary-modules
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T09:02:49Z
- Finished UTC: 2026-12-11T09:25:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The corrected graph separates Sox/SQR/PDO/TsdA/Tth experiments and native JMP134 contributions. Three wrong chemical identities and protein/function conflations are corrected, an expression-only protein example is retracted, and three qualified active references are retained. Isolated product measurements are distinguished from genetic contributions and proposed intracellular links; unresolved energy coupling and source-access limits remain explicit.

## Scope And Provenance

All 21 nodes and 23 edges in causal_graphs[0], all three active protein examples, changed canonical-example notes, grounding corrections and two OPEN discussions. The inherited broad definition and top-level review evidence are not comprehensively revalidated.

Selection: One existing microbiology metabolism graph selected after direct source and ontology inspection identified unsupported reaction assignments and incorrect chemical/protein groundings; exact inputs captured before guarded mutation and after source-commit QC.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base db660aadd08c9624d4696e9c81c6114eb4735af3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000106 | data/traits/metabolism/sulfur_oxidation.yaml | maintained | sulfur oxidation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| audit-graphs | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| audit-graph-protein-taxa | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| audit-predicate-domains | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| audit-snippets | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| audit-uniprot | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| ground-nodes | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| ground-predicates | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| audit-proposals | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| check-biolink-coverage | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| gen-pages | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| gen-priority-dashboard | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| gen-discussions-data | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| validate-history | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| validate-products | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| audit-writers | passed | True | traitmech:000106 | Maintained command passed on the curated tree. Corpus checks retain existing baselines and do not certify every inherited scientific claim. |
| qc | passed | True | traitmech:000106 | Full repository QC passed on the exact source commit. |
| committed-inputs | passed | True | traitmech:000106 | Public input hashes match committed blobs; source hashes and inspection limits are recorded in the manifest. |
| source-canary | passed | True | traitmech:000106 | Schema, graph, predicate, native identity and protein checks passed. All 26 new excerpts match retained text. The unchanged top-level evidence[1] missing-snippet warning is retained separately. |
| derived-products | passed | True | traitmech:000106 | Search entry equals the curated record and rendered graph scientific fields match; other changed pages contain corpus timestamp changes only. |
| Supplementary and raw evidence | unavailable | False | traitmech:000106 | Liu supplemental Figure S1 acquisition returned HTML and was rejected. Other source-specific supplements, raw measurements and original PDFs were not universally available or assessed. No dependent supplementary or raw-data certification is claimed. |

## Scientific And Domain Assessments

### causal_graphs[0].edges[0..3] and canonical_examples[0..2]

graph: supported. Targets: traitmech:000106.

Purification and peptide assignments place SoxA within the separable Sox module. Paracoccus multigene complementation supports chemolithotrophic thiosulfate growth, while Thiobacillus ATCC25259 ion chromatography supports sulfate formation. JMP134 SoxYZ deletion and partial rescue support thiosulfate turnover. These are different contexts, with artificial acceptor assays distinct from growth and expression distinct from catalysis. No stable supercomplex, single-component sufficiency or exclusive cross-taxon pathway is inferred.

### causal_graphs[0].edges[4..6], sqr_enzyme and sulfane_sulfur

graph: supported. Targets: traitmech:000106.

Engineered E. coli carrying JMP134 SQR and SQR-containing membrane fractions support net sulfide oxidation and a mixed sulfane-sulfur output. Empty-vector controls and multiple chemical readouts support contribution. The fraction is not purified enzyme, GSH alters partitioning, and derivatization affects recovered species. The graph avoids exclusive direct S8 catalysis, a fixed chain length, single protonation state, native quinone stoichiometry or an individual knockout in Corynebacterium.

### causal_graphs[0].edges[7..11], pdo_enzyme and assay chemicals

graph: supported. Targets: traitmech:000106.

Purified recombinant CnSdoA consumes prepared GSSH and oxygen and produces GSH and ion-chromatographically measured sulfite in approximately matched amounts. Free sulfide, sulfur, thiosulfate and GSH alone were not substrates. The main reported balance supports isolated reaction edges; unavailable supplemental Figure S1 is not visually certified. Structural/binding work and the inherited stored-sulfur study do not substitute for this product evidence. Native cellular flux, transport and energy yield are not inferred.

### causal_graphs[0].edges[12..17] and sulfur_oxidation_jmp134_conversion

graph: supported. Targets: traitmech:000106.

Induced resting-cell deletions and plasmid complementation support SQR/PDO/Sox contributions to sulfide conversion, transient thiosulfate and sulfate production. Sulfite was undetected in supernatant at a 10 micromolar limit; intracellular GSSH and a transporter remain proposed. Substantial abiotic sulfide loss, residual pathways, partial rescue, possible polar effects and incomplete sulfur recovery prevent exclusive flux or closed-balance claims. The removed sulfite-to-thiosulfate edge is not restored from a pathway cartoon.

### causal_graphs[0].edges[18..20] and tsda_enzyme

graph: supported. Targets: traitmech:000106.

Native A. vinosum deletion/complementation links Alvin_0091 to tetrathionate formation while sulfate formation and thiosulfate consumption persist. Recombinant TsdA activity and inactive C123G with comparable haem loading/fold support the isolated enzyme assignment. Ferricyanide is an artificial acceptor; heterologous TsdB acceptance does not identify the native acceptor. Representative cultures with unequal starting protein do not establish replicated growth-rate equivalence. TsdA is a partial branch, not complete sulfur oxidation.

### causal_graphs[0].edges[21..22] and teth_enzyme

graph: supported. Targets: traitmech:000106.

Refolded recombinant A. ferrooxidans Tth consumes tetrathionate by cyanolysis at pH 3, while D325N is inactive despite similar overall fold and gel filtration. This supports bounded tetrathionate hydrolysis activity. Proposed proton transfer, DSMSA, polymerized sulfur and the complete product balance are not directly established. Crystal sulfate derives from reagents and unresolved density cannot identify all products. The graph therefore withholds the former thiosulfate/S8/sulfate output claims.

### Chemical nodes and separated SQR/TsdA function versus protein nodes

grounding: supported. Targets: traitmech:000106.

Native identities correct thiosulfate from guanidinium CHEBI30087 to CHEBI16094, sulfite from carbon dioxide CHEBI16526 to CHEBI17359, and tetrathionate from 3-oxalomalic acid CHEBI30926 to CHEBI15226. Sulfate CHEBI16189 is verified. GO0070224 and GO0050338 denote activities, whereas IPR015904 and IPR025710 identify protein families. The broader IPR051459 family and cytochrome complex candidate are not exact protein/module groundings; unchecked generated database prose is not primary evidence. Label-only choices are bounded decisions, not exhaustive ontology-absence claims.

### SoxA O33434, TsdA D3RVD4, Tth B7J3C9 and retracted Q3SJ10

grounding: supported. Targets: traitmech:000106.

Native reviewed entries and primary studies support three qualified reference identities. SoxA retains a P/F peptide discrepancy and no proteome cross-reference. TsdA locus, C123 and primary reference and Tth locus, D325 and matching PDB links identify references without certifying whole experimental stocks. Current Q3SJ10 is an unreviewed predicted Tbd1407 protein with conflicting NADH-quinone annotations; transcription does not prove SQR catalysis, so the former example is retracted. Exact donor Q46V88 is deleted and retained only as archived identity provenance.

### Source manifest, all new excerpts, history and derived products

provenance: supported. Targets: traitmech:000106.

All 35 selected assets have verified local source/object hashes, native library records and pending publication receipts. All 26 new excerpts match retained source text. Source entries preserve their actual selective/full-main-text and image limits; descriptions inherited from earlier acquisition stages are historical context, not claims that corrected defects persist. Guarded record writing, per-record and repository history, maintained regeneration and exact-commit review preserve the change. Local durable import is not successful Drive sharing.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:ols:CHEBI30926-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30926 | context_only | Active 3-oxalomalic acid, C6H6O8 charge0, is not tetrathionate. The sulfur_oxidation graph currently uses this wrong grounding; retained as native correction evidence. |
| source-2 | source:ols:CHEBI15226-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15226 | context_only | Active tetrathionate(2-), O6S4 charge-2, is the standard tetrathionate dianion identity. This verifies identity only, not the mechanism of its enzymatic formation or hydrolysis. |
| source-3 | source:ols:CHEBI17359-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17359 | context_only | Active sulfite, O3S charge-2, is the standard sulfite dianion identity. This verifies identity only, not a particular enzyme or pathway flux. |
| source-4 | doi:10.1111/j.1462-2920.2012.02820.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1462-2920.2012.02820.x | supports | All main scientific text through Methods and six main figures inspected; native pages1,3,4,5,6,8,9 visually checked. Bibliography not comprehensively revalidated and supplement not assessed. A.vinosum Rif50-derived deletion/complementation removes tetrathionate formation while sulfate production persists. Figure2 shows representative cultures with unequal starting protein, not replicated growth-rate equivalence. Recombinant C123G is inactive with comparable haem loading and gel filtration. Native electron acceptor is unresolved; mixed-species TsdB assays do not identify it. Ferricyanide assay units and PDF micro-unit extraction errors were checked against native figures. P.stutzeri cloned from DSM5190, not the annotated A1501 strain. No ATP yield or complete sulfate-producing TsdA pathway inferred. |
| source-5 | doi:10.3389/fmicb.2024.1426584; https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1426584/pdf | context_only | Selective assessment: pages2–6 text and native pages1,7,13 including Figure1/Table2/Figure5. Broader results, remaining bibliography and supplements not comprehensively assessed. This is field geochemistry and metagenomic annotation from Canadian mine drainage. Figure5 is a conceptual model. Gene annotation and limited tetH reference coverage do not establish direct enzyme activity, gene necessity or absence. Retained to audit the current graph citation; new TsdA/TetH reaction claims need primary enzyme experiments. |
| source-6 | doi:10.1002/pro.3984; https://pmc.ncbi.nlm.nih.gov/articles/PMC7784748/ | supports | All main scientific text, Methods, Table1 and main figure captions assessed from native article HTML. Main image visual assessment tracked separately; supplement and complete bibliography not assessed. Recombinant A.ferrooxidans Tth refolded from E.coli inclusion bodies. Cyanolysis monitors tetrathionate disappearance at pH3 with200mM sulfate; D325N is inactive despite similar GPC and crystal fold. Products and complete reaction sequence are unresolved. DSMSA production, proton transfer and polymerized sulfur assignment are proposed, not definitive product identification. Crystal sulfate derives from reagents; substrate-soaked density did not allow exact model building. No native knockout, physiological flux or direct ATP yield was measured in this study. |
| source-7 | doi:10.1128/jb.00568-06; https://pmc.ncbi.nlm.nih.gov/articles/PMC1595532/ | supports | Selective Methods and sulfur-oxidation Results/Figure3 assessed. Native Figure3 visually inspected; other figures, full bibliography, supplements and raw arrays not comprehensively assessed. ATCC25259 thiosulfate oxidation to sulfate measured by ion chromatography. Aerobic and denitrifying treatments also differ in media and incubation durations. Tbd1407 and Tbd2225 induction and RT-PCR are expression evidence, not direct individual SQR catalysis or necessity. No unique pathway flux or energetic yield inferred. |
| source-8 | source:pmc:PMC1595532-selected-figure3; https://pmc.ncbi.nlm.nih.gov/articles/PMC1595532/ | supports | Selective Methods and sulfur-oxidation Results/Figure3 assessed. Native Figure3 visually inspected; other figures, full bibliography, supplements and raw arrays not comprehensively assessed. ATCC25259 thiosulfate oxidation to sulfate measured by ion chromatography. Aerobic and denitrifying treatments also differ in media and incubation durations. Tbd1407 and Tbd2225 induction and RT-PCR are expression evidence, not direct individual SQR catalysis or necessity. No unique pathway flux or energetic yield inferred. |
| source-9 | source:uniprot:sulfur-parent-study-locus-search-json; https://rest.uniprot.org/uniprotkb/search?query=%28gene%3AAlvin_0091%29+OR+%28accession%3AQ3SJ10%29+OR+%28organism_name%3A%22Acidithiobacillus+ferrooxidans%22+AND+%28gene%3Atth+OR+gene%3AtetH%29%29&amp;format=json&amp;size=500 | context_only | Native release2026_04 query returned exactly3 identities. D3RVD4 reviewed TsdA/Alvin_0091 tax572477 entry69/sequence1 length270 has the Denkmann2012 reference and C123; B7J3C9 reviewed Tth/AFE_0029 tax243159 entry83/sequence1 length499 has PDB6L8A/7CQY and D325. Protein-level evidence, proteomes and strain aliases checked; these identify reference proteins, not complete experimental-stock sequences. Q3SJ10 is unreviewed PE4 entry93/sequence1 with Tbd1407 and predicted NADH-quinone family annotations; Beller transcription does not establish catalytic SQR identity. This ambiguity prevents treating that example as a direct enzyme-function certificate. |
| source-10 | source:pmc:PMC7784748-native-main-figures; https://pmc.ncbi.nlm.nih.gov/articles/PMC7784748/ | supports | All five unchanged native main figures visually inspected against native HTML captions, Results and Methods. Figure1 fold/dimer; Figure2 unresolved sulfur-associated density; Figure3 tetrathionate loss in wild type versus D325N, not product mass balance; Figure4 experimental structure versus archaeal homology model; Figure5 proposed acid-catalysed reaction. These do not certify the supplemental figures, atomic model refinement or a complete chemically identified reaction sequence. Packaging is a local ZIP of native image bytes plus provenance, not a publisher archive/PDF. |
| source-11 | source:ols:GO0050338-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050338 | context_only | Active molecular_function thiosulfate dehydrogenase activity explicitly represents thiosulfate/cytochrome c to tetrathionate/reduced cytochrome c. It identifies a catalytic function, not a whole TsdA protein or native electron-acceptor identity. |
| source-12 | source:ols:CHEBI16189-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16189 | context_only | Active sulfate dianion O4S charge-2. Semantic identity only, not direct evidence that a particular enzyme or pathway produces sulfate. |
| source-13 | source:interpro:IPR051459-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR051459/ | context_only | Active whole-protein family Cytochrome c-type Dehydrogenase is broader than TsdA. The description is flagged llm=true and checked=false and is not scientific evidence. Native TsdA membership does not make the broad family an exact TsdA identity; retain a source-defined protein label and a separately grounded activity. |
| source-14 | doi:10.1074/jbc.m115.652537; https://pmc.ncbi.nlm.nih.gov/articles/PMC4521011/ | context_only | Main scientific narrative, Methods, Table2, figure captions and selected references assessed. Main figure images, Table1 statistics, raw structural data, supplements and full bibliography not independently validated. Recombinant bacterial PpPDO2/MxPDO1b structures, GSH binding and ITC of product/analogs do not directly observe GSSH turnover or quantify sulfite production. Oxygen positioning and proton relay are proposed. Activity characterization is attributed to Liu2014 DOI10.1128/AEM.03281-13, now a separate acquisition lead. Human disease extrapolations are outside the microbial graph scope. |
| source-15 | doi:10.1128/aem.03281-13; https://pmc.ncbi.nlm.nih.gov/articles/PMC3957605/ | supports | Main scientific narrative, Methods, Tables2–4 and figure captions assessed; Table1 only partly read. Purified recombinant CnSdoA in historically named Cupriavidus necator JMP134 directly reports GSSH/O2 consumption and GSH/sulfite formation, with ion chromatography for sulfite. SupplementalFigS1 could not be acquired as a valid PDF; no native image, raw-data, complete bibliography or supplement certification. Genetic-neighborhood, sulfur-transfer/export and energetic implications remain hypotheses. Human disease/evolution claims excluded; EDTA/metal prose inconsistencies prevent exact broad metal claims. |
| source-16 | doi:10.1128/aem.01835-20; https://pmc.ncbi.nlm.nih.gov/articles/PMC7642071/ | supports | Scientific main narrative/Methods/Tables1–4/captions read via retained CBORG extraction; critical table and method values checked in native HTML. Four native figures inspected separately. Native JMP134 in-frame deletions and plasmid complementation support conditional SQR/PDO/Sox roles; partial recovery, possible polar effects, substantial abiotic sulfide loss and incomplete sulfur recovery remain explicit. Sulfite was not detected in supernatant with a10microM detection limit; transport, GSSH and exact intracellular chemical links are proposed, not directly measured here. No ATP yield or chemolithotrophic growth proof. Supplement/complete bibliography/raw data unassessed. |
| source-17 | source:pmc:PMC7642071-native-main-figures; https://pmc.ncbi.nlm.nih.gov/articles/PMC7642071/ | supports | Four unchanged native main figures visually inspected against Results/Methods/captions. Figure1 gene arrangement and loci, not sufficient functional evidence; Figures2–3 mutant chemical time courses with abiotic/residual activity and incomplete sulfur recovery; Figure4 explicitly proposed pathway and unknown transporter. Main figures do not independently demonstrate intracellular sulfite, GSSH, physical protein interactions or ATP conservation. Supplementalfigures and raw data unassessed. Task-created lossless ZIP of native images plus manifest, not publisher archive. |
| source-18 | source:pmc:PMC95344-native-images; https://pmc.ncbi.nlm.nih.gov/articles/PMC95344/ | supports | Retained abstract/introduction, all main Methods, Results, Discussion, Tables 1–3 and five unchanged native figures inspected. Selected references were used for discovery; the bibliography is not comprehensively revalidated. GB17 aerobic growth at 30 C in mineral thiosulfate medium and TP19 operon complementation are distinct from purified-protein horse-heart cytochrome c assays. SoxCD raises thiosulfate electron yield from about two to eight, while sulfide/sulfur product balances remain unresolved. No direct sulfate mass balance, native electron-acceptor identity, ATP yield or light-versus-dark control is inferred. SoxF epitope deletion is not proof of total protein absence, and a later SoxF phenotype study was discovered but not assessed. The legal ladder returned403; original PDF delivery was HTML, not a selected PDF. Text tables lack separate native visual certification. |
| source-19 | doi:10.1128/jb.183.15.4499-4508.2001; https://pmc.ncbi.nlm.nih.gov/articles/PMC95344/ | supports | Retained abstract/introduction, all main Methods, Results, Discussion, Tables 1–3 and five unchanged native figures inspected. Selected references were used for discovery; the bibliography is not comprehensively revalidated. GB17 aerobic growth at 30 C in mineral thiosulfate medium and TP19 operon complementation are distinct from purified-protein horse-heart cytochrome c assays. SoxCD raises thiosulfate electron yield from about two to eight, while sulfide/sulfur product balances remain unresolved. No direct sulfate mass balance, native electron-acceptor identity, ATP yield or light-versus-dark control is inferred. SoxF epitope deletion is not proof of total protein absence, and a later SoxF phenotype study was discovered but not assessed. The legal ladder returned403; original PDF delivery was HTML, not a selected PDF. Text tables lack separate native visual certification. |
| source-20 | doi:10.1128/jb.182.17.4677-4687.2000; https://pmc.ncbi.nlm.nih.gov/articles/PMC111341/ | supports | Retained abstract/introduction, all main Methods, Results, Discussion, Tables 1–4 and seven unchanged native figures inspected. Selected references were used for discovery; the bibliography is not comprehensively revalidated. GB17 equals LMD82.5 in Methods. Native purification, peptide sequencing and component-omission assays support SoxXA/SoxYZ/SoxB/SoxCD roles in coupled thiosulfate-dependent horse-heart cytochrome c reduction. Residual activity without SoxCD and low residual activity without SoxXA prevent universal absolute-necessity claims. SoxB preparation was about95 percent pure. Sulfur-carrier chemistry, transport mechanisms and conserved-cysteine functions were not established in this paper. Sequence figure2 was visually inspected but not certified nucleotide by nucleotide; numeric mass/extinction-coefficient inconsistencies are not propagated. Original PDF delivery was HTML, not a selected PDF; text tables lack separate native visual certification. |
| source-21 | source:uniprot:dark-sulfur-sox-broad-locus-search-json; https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A82367+AND+%28protein_name%3ASox+OR+gene%3Asox%2A%29&amp;format=json&amp;size=500 | context_only | Reviewed SoxA O33434, entry100/sequence2, tax82367, protein-level existence and primary-reference strain aliases ATCC35512/DSM2944/LMD82.5/GB17 checked against Friedrich2000. Native sequence length/MD5 and partial peptide assignments verified; not certification of every experimental stock residue. No proteome cross-reference is provided. Detailed carrier chemistry and zinc/kinetic annotations depend partly on unassessed later work and are not graph evidence. In particular the UniProt thiosulfate Km annotation is not supported by the selected paper, which titrates SoxXA concentration. |
| source-22 | source:ols:GO0070069-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0070069 | context_only | Active cellular component cytochrome complex is broader than the specific SoxXA assembly. It is candidate context, not an exact grounding. |
| source-23 | source:ols:CHEBI30087-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30087 | context_only | Active guanidinium, CH6N3 charge+1. It is not thiosulfate; the existing sulfur_oxidation parent graph has an erroneous grounding requiring separate guarded follow-up. |
| source-24 | source:ols:CHEBI16094-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16094 | context_only | Active thiosulfate dianion, O3S2 charge-2, with structure O=S(=O)([O-])[S-]. Appropriate standard input identity; no exact experimental protonation measurement is implied. |
| source-25 | source:interpro:IPR025710-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR025710/ | context_only | Native SoxA whole-protein family fits the taxon-agnostic subunit node. Description and linked later literature are ontology context rather than independent primary evidence for carrier chemistry. |
| source-26 | source:pmc:PMC111341-native-images; https://pmc.ncbi.nlm.nih.gov/articles/PMC111341/ | supports | Retained abstract/introduction, all main Methods, Results, Discussion, Tables 1–4 and seven unchanged native figures inspected. Selected references were used for discovery; the bibliography is not comprehensively revalidated. GB17 equals LMD82.5 in Methods. Native purification, peptide sequencing and component-omission assays support SoxXA/SoxYZ/SoxB/SoxCD roles in coupled thiosulfate-dependent horse-heart cytochrome c reduction. Residual activity without SoxCD and low residual activity without SoxXA prevent universal absolute-necessity claims. SoxB preparation was about95 percent pure. Sulfur-carrier chemistry, transport mechanisms and conserved-cysteine functions were not established in this paper. Sequence figure2 was visually inspected but not certified nucleotide by nucleotide; numeric mass/extinction-coefficient inconsistencies are not propagated. Original PDF delivery was HTML, not a selected PDF; text tables lack separate native visual certification. |
| source-27 | doi:10.1128/aem.01941-21; https://pmc.ncbi.nlm.nih.gov/articles/PMC8824267/ | supports | Main methods, results and discussion inspected for native versus engineered contexts, chemical detection and proposed chain-extension steps. |
| source-28 | doi:10.3390/ijms252010962; https://www.mdpi.com/1422-0067/25/20/10962/pdf?version=1728654052 | context_only | Main scientific text inspected, using rendered pages to resolve an overlapping text layer. Recombinant PDO activity and native expression do not establish the proposed stored-globule mobilization route. Figures are inspected as part of the PDF; supplements/raw data were not reanalyzed. |
| source-29 | source:pmc:wang2022-aem.01941-21-f001-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5a3b/8824267/088bea92947c/aem.01941-21-f001.jpg | supports | Selected original image visually inspected with its legend and main methods: Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis. |
| source-30 | source:pmc:wang2022-aem.01941-21-f006-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5a3b/8824267/051db3b2763c/aem.01941-21-f006.jpg | supports | Selected original image visually inspected with its legend and main methods: Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis. |
| source-31 | source:uniprot:Q46V88-json; https://rest.uniprot.org/uniprotkb/Q46V88.json | context_only | Current accession status, native locus/taxon/proteome or bounded query inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries are not presented as active exact examples. |
| source-32 | source:uniprot-unisave:Q46V88-v123-txt; https://rest.uniprot.org/unisave/Q46V88?format=txt&amp;versions=123 | context_only | Historical CpSQR accession, locus and version inspected; full archived sequence matches UniParc. The archived entry is not represented as active. |
| source-33 | source:quickgo:sulfur-sqr-activity-json; https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0070224 | context_only | Semantic identity inspected: SQR family versus activity, S8 versus sulfur atom, or periplasmic compartment. Database descriptions do not independently establish experimental function. |
| source-34 | source:interpro:IPR015904-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR015904/ | context_only | Semantic identity inspected: SQR family versus activity, S8 versus sulfur atom, or periplasmic compartment. Database descriptions do not independently establish experimental function. |
| source-35 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Native CHEBI16526 denotes carbon dioxide, refuting its inherited sulfite grounding. |

## Limits And Additional Notes

- Author self-review; existing REVIEWED status preserved without new human sign-off. One inherited top-level review evidence item still lacks a snippet and remains outside focused mechanism assessment.
- Different organism/construct/assay contexts are joined through shared chemicals, not asserted as one universal pathway or co-required enzyme set. Native energetic coupling, ATP yield and other bacterial/archaeal routes remain OPEN.
- JMP134 mutant/complementation results support conditional contributions to measured conversion. Intracellular GSSH/sulfite, a specific transporter, physical protein handoff and exclusive flux are not directly demonstrated. Residual activity, partial rescue, possible polar effects, substantial abiotic sulfide loss and incomplete sulfur recovery remain explicit.
- The isolated CnSdoA assay supports GSSH/O2 consumption and GSH/sulfite products. The main reported balance was assessed; supplementalFigureS1 acquisition returned HTML and was rejected, so its graphic/raw data are not certified.
- SQR membrane fractions are not purified enzyme; product pools include downstream chemistry. No single chain length, acid-base state or universal GSH dependence is imposed.
- TsdA tetrathionate formation does not complete sulfur oxidation; the native electron acceptor remains unresolved. Tth cyanolysis measures substrate disappearance, not the complete proposed product/proton-transfer mechanism.
- SoxA, TsdA and Tth examples identify qualified native reference sequences; experimental stocks/constructs are not certified residue by residue. The exact archived SQR accession remains deleted, and expression-only Q3SJ10 proof was retracted.
- Source-specific main-text, table, image, supplement and bibliography limits are retained in each source entry. No assumption of independent biological replication from sample counts is made.
- Every selected source has a verified durable local object/native record/receipt; all receipts are pending publication. No successful Drive sharing is asserted. Full copyrighted sources remain outside Git.
- No paid research, author contact, PR, merge or protected-record change. The broader record definition and excluded acquisition-only leads were not silently promoted into primary experimental proof.
- This assessment covers the bounded corrected graph, not every microbial sulfur route or inherited definition claim.
- Passing corpus checks retain pre-existing scientific and snippet baselines; the inherited evidence[1] warning is not relabelled as resolved.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T092523Z-sulfur-oxidation-primary-modules
kind: record
repository: culturebotai/TraitMech
title: Primary experimental modules for microbial sulfur oxidation
started_at: '2026-12-11T09:02:49Z'
finished_at: '2026-12-11T09:25:23Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Author self-review without independent or human scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The corrected graph separates Sox/SQR/PDO/TsdA/Tth experiments and native
  JMP134 contributions. Three wrong chemical identities and protein/function conflations
  are corrected, an expression-only protein example is retracted, and three qualified
  active references are retained. Isolated product measurements are distinguished
  from genetic contributions and proposed intracellular links; unresolved energy coupling
  and source-access limits remain explicit.
source:
  git_revision: db660aadd08c9624d4696e9c81c6114eb4735af3
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 5560d489ba5092a48e24e6ee9776b4e36b3630cdb3fa49172a10204dc3ed79ba
    role: context
  - path: app/dashboard/priority.json
    sha256: 24fa3d0ef11d82ad890df74647963d4ec583d9be63e181cad968f56370a4674c
    role: context
  - path: app/discussions/data.js
    sha256: 770fb605af369fb8d9d2874ebeb60ea789258cac1bb8a5211cf4c20d6d495921
    role: context
  - path: data/traits/metabolism/dark_oxidation_of_sulfur_compounds.yaml
    sha256: 638f33b4fdc5faf3c79505c8fa27894258e538c96e811011a8c230a35047ae39
    role: context
  - path: data/traits/metabolism/sulfur_oxidation.yaml
    sha256: f2782dc0e53103f7921f6feaa5d7f790d6154f316aa19ce986ea8a113de8d699
    role: target
  - path: data/traits/morphology/sulfur_globule.yaml
    sha256: 848b79d7f47bd3a668e9c31c53600933300b4f72f1520705ec13dbfbd4a0215e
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
  - path: history/records/sulfur_oxidation/2026-12-11T090426Z-codex-ee0318.yaml
    sha256: f2b6394dd126fbee51f5c539f3c53f1329137bff00835c659f53c4789f4f8d55
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 1bc9651d2bd174dbd3e9bf9eeea17c8d3e06db5c6074829faa1595841a5c718d
    role: context
  - path: pages/traits/metabolism/sulfur_oxidation.html
    sha256: 80800e7ae9b4bb0aa8548ab8ee41aee3a6b651be9cc7bcde8e063619c23ba03b
    role: context
  - path: proposals/metpo_traitmech_v69/proposal.md
    sha256: ed5de7ed2ccd79e08aa36658617d5585a1137afee5cb286b55befdef8dfce4b4
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8584a4d1c0e6668f9f85ea2790548e8efe1671087caf98c7add92d51dab13efb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: dbbb7e3afe4740529199674f9ed7e7cd959446ee7e85fa2911aa8f79f95bc41d
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: d699f8049f50cf42e85fac2c902edbc7704c4913e62e589c53c9416dce98cf06
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 82d9f3b4527cf6c7e461bfc52f487be9cf38f508a15b863487a43037b93ea8e7
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 045d9fca3b774e0a0b51b762208cc8e0ec29c4d6d7e4a66c9f48cc74c3830953
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 7b8061811ea9899f11b72ec5411bd4508b5ccf66a8a6592ecf3e6d5e0259f7cf
    role: context
  - path: research/dark-sulfur-causal-sources-2026-12-11.json
    sha256: 1496b3a683150b04dc2356adb9fcdb8caf18636c0dfce5d801087a6cf3b59b1f
    role: context
  - path: research/sulfur-parent-causal-research-2026-12-11.md
    sha256: 3003c8db2f2e4ca226d57f83370ac49fba9657120fe8c89d4e537b1966509ee5
    role: context
  - path: research/sulfur-parent-causal-sources-2026-12-11.json
    sha256: a7c72c686b24d4032b0fe54381762264f3a8fb3039ed2056eb97e3a883de67d9
    role: context
  - path: research/sulfur_globule-causal-sources-2026-12-10.json
    sha256: 60ce630d4c0995abe09afc0f9e96c40a78d4f5431cd45e639589745963cd7f8c
    role: context
  - path: research/traits/metabolism/sulfur_oxidation-deep-research-falcon.md
    sha256: 7137eedd3be3f83a0d47cf3f271e962531a02622897a2658a0cc8594292d82fa
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000106
  path: data/traits/metabolism/sulfur_oxidation.yaml
  label: sulfur oxidation
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: All 21 nodes and 23 edges in causal_graphs[0], all three active protein
    examples, changed canonical-example notes, grounding corrections and two OPEN
    discussions. The inherited broad definition and top-level review evidence are
    not comprehensively revalidated.
  selection: One existing microbiology metabolism graph selected after direct source
    and ontology inspection identified unsupported reaction assignments and incorrect
    chemical/protein groundings; exact inputs captured before guarded mutation and
    after source-commit QC.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000106
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Native intracellular GSSH/sulfite flux, transporters, physical enzyme
      handoff and ATP coupling
    reason: Not directly demonstrated by the selected experiments; OPEN follow-up
      remains.
  - target: Complete Tth product balance, native TsdA acceptor and every microbial
      sulfur pathway
    reason: Outside the bounded experiments; no universal linear pathway or co-required
      enzyme set is asserted.
  - target: Exact experimental-stock sequences and unassessed UniProt annotations
    reason: Qualified reference identities do not certify whole stock or construct
      sequences.
  - target: Unacquired supplements, raw data, original PDFs and acquisition-only leads
    reason: No dependent source claim is certified.
  - target: Inherited definition, synonyms, parent, REVIEWED status and top-level
      evidence
    reason: Preserved outside focused mechanism assessment, including the existing
      missing-snippet warning at evidence[1].
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just audit-uniprot --merge-existing --accession O33434 --accession D3RVD4
    --accession B7J3C9
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed on the curated tree. Corpus checks retain existing
    baselines and do not certify every inherited scientific claim.
  target_ids:
  - traitmech:000106
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed on the exact source commit.
  target_ids:
  - traitmech:000106
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public input hashes match committed blobs; source hashes and inspection
    limits are recorded in the manifest.
  target_ids:
  - traitmech:000106
  command: uv run python .temp/causal-20261210/inspect_sulfur_parent_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Schema, graph, predicate, native identity and protein checks passed. All
    26 new excerpts match retained text. The unchanged top-level evidence[1] missing-snippet
    warning is retained separately.
  target_ids:
  - traitmech:000106
  command: uv run python .temp/causal-20261210/check_sulfur_parent_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Search entry equals the curated record and rendered graph scientific fields
    match; other changed pages contain corpus timestamp changes only.
  target_ids:
  - traitmech:000106
  command: uv run python .temp/causal-20261210/verify_sulfur_parent_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: supplement-and-raw-data
  name: Supplementary and raw evidence
  status: unavailable
  required: false
  target_ids:
  - traitmech:000106
  summary: Liu supplemental Figure S1 acquisition returned HTML and was rejected.
    Other source-specific supplements, raw measurements and original PDFs were not
    universally available or assessed. No dependent supplementary or raw-data certification
    is claimed.
evidence:
- evidence_id: source-1
  kind: database
  reference: source:ols:CHEBI30926-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30926
  accessed_at: '2026-12-11T08:06:32.382041Z'
  support: context_only
  summary: Active 3-oxalomalic acid, C6H6O8 charge0, is not tetrathionate. The sulfur_oxidation
    graph currently uses this wrong grounding; retained as native correction evidence.
  snapshot_sha256: edc7ede881ee4d1e1ca84a4d6964745cfe38af997deead2e1545c78bbc56c151
- evidence_id: source-2
  kind: database
  reference: source:ols:CHEBI15226-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15226
  accessed_at: '2026-12-11T08:06:33.182240Z'
  support: context_only
  summary: Active tetrathionate(2-), O6S4 charge-2, is the standard tetrathionate
    dianion identity. This verifies identity only, not the mechanism of its enzymatic
    formation or hydrolysis.
  snapshot_sha256: 5b03907eb8ccce9940c342865438de4299e15de0da21c10396f82efe0dd2c6a3
- evidence_id: source-3
  kind: database
  reference: source:ols:CHEBI17359-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17359
  accessed_at: '2026-12-11T08:06:33.882489Z'
  support: context_only
  summary: Active sulfite, O3S charge-2, is the standard sulfite dianion identity.
    This verifies identity only, not a particular enzyme or pathway flux.
  snapshot_sha256: 357e2d26b27794c190d70df44206c73a5c5112f8aab365b14b2ea5d4dfeac81a
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1111/j.1462-2920.2012.02820.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1462-2920.2012.02820.x
  accessed_at: '2026-12-11T08:17:13.257012Z'
  support: supports
  summary: All main scientific text through Methods and six main figures inspected;
    native pages1,3,4,5,6,8,9 visually checked. Bibliography not comprehensively revalidated
    and supplement not assessed. A.vinosum Rif50-derived deletion/complementation
    removes tetrathionate formation while sulfate production persists. Figure2 shows
    representative cultures with unequal starting protein, not replicated growth-rate
    equivalence. Recombinant C123G is inactive with comparable haem loading and gel
    filtration. Native electron acceptor is unresolved; mixed-species TsdB assays
    do not identify it. Ferricyanide assay units and PDF micro-unit extraction errors
    were checked against native figures. P.stutzeri cloned from DSM5190, not the annotated
    A1501 strain. No ATP yield or complete sulfate-producing TsdA pathway inferred.
  snapshot_sha256: e6948ee8de1a67eae81edcd004a563a2a385688e0d31e21b8eb04582f1e51a8a
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.3389/fmicb.2024.1426584
  locator: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2024.1426584/pdf
  accessed_at: '2026-12-11T08:08:02.237602Z'
  support: context_only
  summary: 'Selective assessment: pages2–6 text and native pages1,7,13 including Figure1/Table2/Figure5.
    Broader results, remaining bibliography and supplements not comprehensively assessed.
    This is field geochemistry and metagenomic annotation from Canadian mine drainage.
    Figure5 is a conceptual model. Gene annotation and limited tetH reference coverage
    do not establish direct enzyme activity, gene necessity or absence. Retained to
    audit the current graph citation; new TsdA/TetH reaction claims need primary enzyme
    experiments.'
  snapshot_sha256: 13267742a053ec199e43dd15f4efc8191a4b1ea03cf92ba2f01214e5d987fcb5
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1002/pro.3984
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7784748/
  accessed_at: '2026-12-11T08:17:07.406603Z'
  support: supports
  summary: All main scientific text, Methods, Table1 and main figure captions assessed
    from native article HTML. Main image visual assessment tracked separately; supplement
    and complete bibliography not assessed. Recombinant A.ferrooxidans Tth refolded
    from E.coli inclusion bodies. Cyanolysis monitors tetrathionate disappearance
    at pH3 with200mM sulfate; D325N is inactive despite similar GPC and crystal fold.
    Products and complete reaction sequence are unresolved. DSMSA production, proton
    transfer and polymerized sulfur assignment are proposed, not definitive product
    identification. Crystal sulfate derives from reagents; substrate-soaked density
    did not allow exact model building. No native knockout, physiological flux or
    direct ATP yield was measured in this study.
  snapshot_sha256: fec8ed56d2eb7e47164be1ae45e933c82de53ca6bc3b35470f12eb1776e3760b
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1128/jb.00568-06
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1595532/
  accessed_at: '2026-12-11T08:11:46.215877Z'
  support: supports
  summary: Selective Methods and sulfur-oxidation Results/Figure3 assessed. Native
    Figure3 visually inspected; other figures, full bibliography, supplements and
    raw arrays not comprehensively assessed. ATCC25259 thiosulfate oxidation to sulfate
    measured by ion chromatography. Aerobic and denitrifying treatments also differ
    in media and incubation durations. Tbd1407 and Tbd2225 induction and RT-PCR are
    expression evidence, not direct individual SQR catalysis or necessity. No unique
    pathway flux or energetic yield inferred.
  snapshot_sha256: 21a41f01e4dda95321818a1278223c1b547a7e14b54f301a5beec136d6902fa1
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:PMC1595532-selected-figure3
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1595532/
  accessed_at: '2026-12-11T08:19:05.323674Z'
  support: supports
  summary: Selective Methods and sulfur-oxidation Results/Figure3 assessed. Native
    Figure3 visually inspected; other figures, full bibliography, supplements and
    raw arrays not comprehensively assessed. ATCC25259 thiosulfate oxidation to sulfate
    measured by ion chromatography. Aerobic and denitrifying treatments also differ
    in media and incubation durations. Tbd1407 and Tbd2225 induction and RT-PCR are
    expression evidence, not direct individual SQR catalysis or necessity. No unique
    pathway flux or energetic yield inferred.
  snapshot_sha256: eee79b84b71195e0d6927b83890b1590926fc2478db8c638fd5364b413467db1
- evidence_id: source-9
  kind: database
  reference: source:uniprot:sulfur-parent-study-locus-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28gene%3AAlvin_0091%29+OR+%28accession%3AQ3SJ10%29+OR+%28organism_name%3A%22Acidithiobacillus+ferrooxidans%22+AND+%28gene%3Atth+OR+gene%3AtetH%29%29&format=json&size=500
  accessed_at: '2026-12-11T08:30:57.847070Z'
  support: context_only
  summary: Native release2026_04 query returned exactly3 identities. D3RVD4 reviewed
    TsdA/Alvin_0091 tax572477 entry69/sequence1 length270 has the Denkmann2012 reference
    and C123; B7J3C9 reviewed Tth/AFE_0029 tax243159 entry83/sequence1 length499 has
    PDB6L8A/7CQY and D325. Protein-level evidence, proteomes and strain aliases checked;
    these identify reference proteins, not complete experimental-stock sequences.
    Q3SJ10 is unreviewed PE4 entry93/sequence1 with Tbd1407 and predicted NADH-quinone
    family annotations; Beller transcription does not establish catalytic SQR identity.
    This ambiguity prevents treating that example as a direct enzyme-function certificate.
  snapshot_sha256: 87795e24dbba6816a2bbfdd364263386855642fac9ea4331032c490e26ccd443
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:PMC7784748-native-main-figures
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7784748/
  accessed_at: '2026-12-11T08:30:49.423721Z'
  support: supports
  summary: All five unchanged native main figures visually inspected against native
    HTML captions, Results and Methods. Figure1 fold/dimer; Figure2 unresolved sulfur-associated
    density; Figure3 tetrathionate loss in wild type versus D325N, not product mass
    balance; Figure4 experimental structure versus archaeal homology model; Figure5
    proposed acid-catalysed reaction. These do not certify the supplemental figures,
    atomic model refinement or a complete chemically identified reaction sequence.
    Packaging is a local ZIP of native image bytes plus provenance, not a publisher
    archive/PDF.
  snapshot_sha256: 3205380c7173329bbac12a0b4829cecdeffe2288abf45e6e74fdd6cf97c3db7a
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0050338-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050338
  accessed_at: '2026-12-11T08:35:22.200092Z'
  support: context_only
  summary: Active molecular_function thiosulfate dehydrogenase activity explicitly
    represents thiosulfate/cytochrome c to tetrathionate/reduced cytochrome c. It
    identifies a catalytic function, not a whole TsdA protein or native electron-acceptor
    identity.
  snapshot_sha256: d49c3cef476c36e47533bb17b3ea5f55f0e40b7b26c9c5013df3b924df34399e
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI16189-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16189
  accessed_at: '2026-12-11T08:35:22.849097Z'
  support: context_only
  summary: Active sulfate dianion O4S charge-2. Semantic identity only, not direct
    evidence that a particular enzyme or pathway produces sulfate.
  snapshot_sha256: abe9e3e485c59c95f4cea4e75fc8344091d966a6e5965a2ce8d6ca73fb322fe6
- evidence_id: source-13
  kind: database
  reference: source:interpro:IPR051459-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR051459/
  accessed_at: '2026-12-11T08:35:23.517872Z'
  support: context_only
  summary: Active whole-protein family Cytochrome c-type Dehydrogenase is broader
    than TsdA. The description is flagged llm=true and checked=false and is not scientific
    evidence. Native TsdA membership does not make the broad family an exact TsdA
    identity; retain a source-defined protein label and a separately grounded activity.
  snapshot_sha256: 703347c02c4e5c177afe599a98d74194fe35794d44751e661ee2fa0d9a044e50
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1074/jbc.m115.652537
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4521011/
  accessed_at: '2026-12-11T08:36:32.677023Z'
  support: context_only
  summary: Main scientific narrative, Methods, Table2, figure captions and selected
    references assessed. Main figure images, Table1 statistics, raw structural data,
    supplements and full bibliography not independently validated. Recombinant bacterial
    PpPDO2/MxPDO1b structures, GSH binding and ITC of product/analogs do not directly
    observe GSSH turnover or quantify sulfite production. Oxygen positioning and proton
    relay are proposed. Activity characterization is attributed to Liu2014 DOI10.1128/AEM.03281-13,
    now a separate acquisition lead. Human disease extrapolations are outside the
    microbial graph scope.
  snapshot_sha256: 231fb162667bfc077066ef04914253542ca82a9d03848f4db4388f47972cfa04
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1128/aem.03281-13
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3957605/
  accessed_at: '2026-12-11T08:40:27.100494Z'
  support: supports
  summary: Main scientific narrative, Methods, Tables2–4 and figure captions assessed;
    Table1 only partly read. Purified recombinant CnSdoA in historically named Cupriavidus
    necator JMP134 directly reports GSSH/O2 consumption and GSH/sulfite formation,
    with ion chromatography for sulfite. SupplementalFigS1 could not be acquired as
    a valid PDF; no native image, raw-data, complete bibliography or supplement certification.
    Genetic-neighborhood, sulfur-transfer/export and energetic implications remain
    hypotheses. Human disease/evolution claims excluded; EDTA/metal prose inconsistencies
    prevent exact broad metal claims.
  snapshot_sha256: 150451c4765b9fa961336b5413ea0ea3ab203d16b5d4e309f9ac89235daca01c
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1128/aem.01835-20
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7642071/
  accessed_at: '2026-12-11T08:52:15.548905Z'
  support: supports
  summary: Scientific main narrative/Methods/Tables1–4/captions read via retained
    CBORG extraction; critical table and method values checked in native HTML. Four
    native figures inspected separately. Native JMP134 in-frame deletions and plasmid
    complementation support conditional SQR/PDO/Sox roles; partial recovery, possible
    polar effects, substantial abiotic sulfide loss and incomplete sulfur recovery
    remain explicit. Sulfite was not detected in supernatant with a10microM detection
    limit; transport, GSSH and exact intracellular chemical links are proposed, not
    directly measured here. No ATP yield or chemolithotrophic growth proof. Supplement/complete
    bibliography/raw data unassessed.
  snapshot_sha256: ad3889a44ad708b2986db1b32d313ce642bcf01e0b5b2a38c9a2a68dd84c56ac
- evidence_id: source-17
  kind: primary_source
  reference: source:pmc:PMC7642071-native-main-figures
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC7642071/
  accessed_at: '2026-12-11T08:54:50.626475Z'
  support: supports
  summary: Four unchanged native main figures visually inspected against Results/Methods/captions.
    Figure1 gene arrangement and loci, not sufficient functional evidence; Figures2–3
    mutant chemical time courses with abiotic/residual activity and incomplete sulfur
    recovery; Figure4 explicitly proposed pathway and unknown transporter. Main figures
    do not independently demonstrate intracellular sulfite, GSSH, physical protein
    interactions or ATP conservation. Supplementalfigures and raw data unassessed.
    Task-created lossless ZIP of native images plus manifest, not publisher archive.
  snapshot_sha256: 225af9b8f9f6a5b35e6dabf3ebe704f2686b7c13bbf8f2ae16b50d2e977a0d4d
- evidence_id: source-18
  kind: primary_source
  reference: source:pmc:PMC95344-native-images
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC95344/
  accessed_at: '2026-12-11T07:47:05.636071Z'
  support: supports
  summary: Retained abstract/introduction, all main Methods, Results, Discussion,
    Tables 1–3 and five unchanged native figures inspected. Selected references were
    used for discovery; the bibliography is not comprehensively revalidated. GB17
    aerobic growth at 30 C in mineral thiosulfate medium and TP19 operon complementation
    are distinct from purified-protein horse-heart cytochrome c assays. SoxCD raises
    thiosulfate electron yield from about two to eight, while sulfide/sulfur product
    balances remain unresolved. No direct sulfate mass balance, native electron-acceptor
    identity, ATP yield or light-versus-dark control is inferred. SoxF epitope deletion
    is not proof of total protein absence, and a later SoxF phenotype study was discovered
    but not assessed. The legal ladder returned403; original PDF delivery was HTML,
    not a selected PDF. Text tables lack separate native visual certification.
  snapshot_sha256: c7f50fb6db3c1ce1d6c08b4483da3d729d03e0bbcdb4dce1a53162e8d3708cd2
- evidence_id: source-19
  kind: primary_source
  reference: doi:10.1128/jb.183.15.4499-4508.2001
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC95344/
  accessed_at: '2026-12-11T07:43:03.525174Z'
  support: supports
  summary: Retained abstract/introduction, all main Methods, Results, Discussion,
    Tables 1–3 and five unchanged native figures inspected. Selected references were
    used for discovery; the bibliography is not comprehensively revalidated. GB17
    aerobic growth at 30 C in mineral thiosulfate medium and TP19 operon complementation
    are distinct from purified-protein horse-heart cytochrome c assays. SoxCD raises
    thiosulfate electron yield from about two to eight, while sulfide/sulfur product
    balances remain unresolved. No direct sulfate mass balance, native electron-acceptor
    identity, ATP yield or light-versus-dark control is inferred. SoxF epitope deletion
    is not proof of total protein absence, and a later SoxF phenotype study was discovered
    but not assessed. The legal ladder returned403; original PDF delivery was HTML,
    not a selected PDF. Text tables lack separate native visual certification.
  snapshot_sha256: 685d8772949d9496477c342644907ce59a96d63febc50f1521448f5159abe54f
- evidence_id: source-20
  kind: primary_source
  reference: doi:10.1128/jb.182.17.4677-4687.2000
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC111341/
  accessed_at: '2026-12-11T07:47:00.445857Z'
  support: supports
  summary: Retained abstract/introduction, all main Methods, Results, Discussion,
    Tables 1–4 and seven unchanged native figures inspected. Selected references were
    used for discovery; the bibliography is not comprehensively revalidated. GB17
    equals LMD82.5 in Methods. Native purification, peptide sequencing and component-omission
    assays support SoxXA/SoxYZ/SoxB/SoxCD roles in coupled thiosulfate-dependent horse-heart
    cytochrome c reduction. Residual activity without SoxCD and low residual activity
    without SoxXA prevent universal absolute-necessity claims. SoxB preparation was
    about95 percent pure. Sulfur-carrier chemistry, transport mechanisms and conserved-cysteine
    functions were not established in this paper. Sequence figure2 was visually inspected
    but not certified nucleotide by nucleotide; numeric mass/extinction-coefficient
    inconsistencies are not propagated. Original PDF delivery was HTML, not a selected
    PDF; text tables lack separate native visual certification.
  snapshot_sha256: 108bf4e50d889490346787705b293d74c161880d632350747e5b4ef9f26f0e73
- evidence_id: source-21
  kind: database
  reference: source:uniprot:dark-sulfur-sox-broad-locus-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A82367+AND+%28protein_name%3ASox+OR+gene%3Asox%2A%29&format=json&size=500
  accessed_at: '2026-12-11T07:50:41.591054Z'
  support: context_only
  summary: Reviewed SoxA O33434, entry100/sequence2, tax82367, protein-level existence
    and primary-reference strain aliases ATCC35512/DSM2944/LMD82.5/GB17 checked against
    Friedrich2000. Native sequence length/MD5 and partial peptide assignments verified;
    not certification of every experimental stock residue. No proteome cross-reference
    is provided. Detailed carrier chemistry and zinc/kinetic annotations depend partly
    on unassessed later work and are not graph evidence. In particular the UniProt
    thiosulfate Km annotation is not supported by the selected paper, which titrates
    SoxXA concentration.
  snapshot_sha256: 5e9bbc43b73c05f72f8ce4a68c426669fa996134a16e91247c08deebdc5969e3
- evidence_id: source-22
  kind: database
  reference: source:ols:GO0070069-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0070069
  accessed_at: '2026-12-11T07:54:15.436103Z'
  support: context_only
  summary: Active cellular component cytochrome complex is broader than the specific
    SoxXA assembly. It is candidate context, not an exact grounding.
  snapshot_sha256: 9a4d7e33a33c2a4b60e5b5969e8823ee8e2a7ce9de679d5588f846535637cadc
- evidence_id: source-23
  kind: database
  reference: source:ols:CHEBI30087-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30087
  accessed_at: '2026-12-11T07:54:17.548714Z'
  support: context_only
  summary: Active guanidinium, CH6N3 charge+1. It is not thiosulfate; the existing
    sulfur_oxidation parent graph has an erroneous grounding requiring separate guarded
    follow-up.
  snapshot_sha256: b30e6d80a7c1f98184e8ec90911fb72343ef91beb6b10b01d5f0ee4b0f4db09a
- evidence_id: source-24
  kind: database
  reference: source:ols:CHEBI16094-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16094
  accessed_at: '2026-12-11T07:56:36.585438Z'
  support: context_only
  summary: Active thiosulfate dianion, O3S2 charge-2, with structure O=S(=O)([O-])[S-].
    Appropriate standard input identity; no exact experimental protonation measurement
    is implied.
  snapshot_sha256: 583321c58bdb6c4664de3739874cb2af94c5421cdba122eaa23ef0415c7f0502
- evidence_id: source-25
  kind: database
  reference: source:interpro:IPR025710-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR025710/
  accessed_at: '2026-12-11T07:55:43.136258Z'
  support: context_only
  summary: Native SoxA whole-protein family fits the taxon-agnostic subunit node.
    Description and linked later literature are ontology context rather than independent
    primary evidence for carrier chemistry.
  snapshot_sha256: 42028c455767edfb9a7603c735089beadc1b9cdf440acd6c9e3930adf16425fc
- evidence_id: source-26
  kind: primary_source
  reference: source:pmc:PMC111341-native-images
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC111341/
  accessed_at: '2026-12-11T07:49:22.985821Z'
  support: supports
  summary: Retained abstract/introduction, all main Methods, Results, Discussion,
    Tables 1–4 and seven unchanged native figures inspected. Selected references were
    used for discovery; the bibliography is not comprehensively revalidated. GB17
    equals LMD82.5 in Methods. Native purification, peptide sequencing and component-omission
    assays support SoxXA/SoxYZ/SoxB/SoxCD roles in coupled thiosulfate-dependent horse-heart
    cytochrome c reduction. Residual activity without SoxCD and low residual activity
    without SoxXA prevent universal absolute-necessity claims. SoxB preparation was
    about95 percent pure. Sulfur-carrier chemistry, transport mechanisms and conserved-cysteine
    functions were not established in this paper. Sequence figure2 was visually inspected
    but not certified nucleotide by nucleotide; numeric mass/extinction-coefficient
    inconsistencies are not propagated. Original PDF delivery was HTML, not a selected
    PDF; text tables lack separate native visual certification.
  snapshot_sha256: 1db441c5f2a221f6496983cce8decae319d4a10cca8bdc5033212492e6806363
- evidence_id: source-27
  kind: primary_source
  reference: doi:10.1128/aem.01941-21
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC8824267/
  accessed_at: '2026-12-10T15:49:51Z'
  support: supports
  summary: Main methods, results and discussion inspected for native versus engineered
    contexts, chemical detection and proposed chain-extension steps.
  snapshot_sha256: f536b8e55497c29ac4fe176efea889e1b7ad56a86105847dac597ff8fc06ca2f
- evidence_id: source-28
  kind: primary_source
  reference: doi:10.3390/ijms252010962
  locator: https://www.mdpi.com/1422-0067/25/20/10962/pdf?version=1728654052
  accessed_at: '2026-12-10T15:51:04Z'
  support: context_only
  summary: Main scientific text inspected, using rendered pages to resolve an overlapping
    text layer. Recombinant PDO activity and native expression do not establish the
    proposed stored-globule mobilization route. Figures are inspected as part of the
    PDF; supplements/raw data were not reanalyzed.
  snapshot_sha256: bf29d392dd3c2b329dc2180ae20e43d4eb7f0ad57690de9bb85bec69467b1684
- evidence_id: source-29
  kind: primary_source
  reference: source:pmc:wang2022-aem.01941-21-f001-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5a3b/8824267/088bea92947c/aem.01941-21-f001.jpg
  accessed_at: '2026-12-10T15:54:54Z'
  support: supports
  summary: 'Selected original image visually inspected with its legend and main methods:
    Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.'
  snapshot_sha256: f09e66f6634b6103b385c947cddb36ed36fcc31d8114d76aea0162b8dcfd546c
- evidence_id: source-30
  kind: primary_source
  reference: source:pmc:wang2022-aem.01941-21-f006-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5a3b/8824267/051db3b2763c/aem.01941-21-f006.jpg
  accessed_at: '2026-12-10T15:55:24Z'
  support: supports
  summary: 'Selected original image visually inspected with its legend and main methods:
    Kumpel Figures1/2/6 or Wang Figures1/4/6. No independent raw-data reanalysis.'
  snapshot_sha256: 269a18c5bde6272e2d3c38880a98fad603eaa2f62ab81bf5a94066badae808d0
- evidence_id: source-31
  kind: database
  reference: source:uniprot:Q46V88-json
  locator: https://rest.uniprot.org/uniprotkb/Q46V88.json
  accessed_at: '2026-12-10T15:58:50Z'
  support: context_only
  summary: Current accession status, native locus/taxon/proteome or bounded query
    inspected. SgpD anchors the structural branch; deleted or unresolved SQR/PDO entries
    are not presented as active exact examples.
  snapshot_sha256: 043ba056649a2b27961d6de6028dba8139b67ad988bb6e133a09c1aaae77e87c
- evidence_id: source-32
  kind: database
  reference: source:uniprot-unisave:Q46V88-v123-txt
  locator: https://rest.uniprot.org/unisave/Q46V88?format=txt&versions=123
  accessed_at: '2026-12-10T16:01:50Z'
  support: context_only
  summary: Historical CpSQR accession, locus and version inspected; full archived
    sequence matches UniParc. The archived entry is not represented as active.
  snapshot_sha256: c77722c50cf8046ed5ea70c3e51668730903c42c095b1e6939041bde040f489c
- evidence_id: source-33
  kind: database
  reference: source:quickgo:sulfur-sqr-activity-json
  locator: https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0070224
  accessed_at: '2026-12-10T16:02:53Z'
  support: context_only
  summary: 'Semantic identity inspected: SQR family versus activity, S8 versus sulfur
    atom, or periplasmic compartment. Database descriptions do not independently establish
    experimental function.'
  snapshot_sha256: 77d92b443a2ceca28074a63090e9da2d1d9ed5d4e07de561aee3b5a3241dc46b
- evidence_id: source-34
  kind: database
  reference: source:interpro:IPR015904-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR015904/
  accessed_at: '2026-12-10T16:07:48Z'
  support: context_only
  summary: 'Semantic identity inspected: SQR family versus activity, S8 versus sulfur
    atom, or periplasmic compartment. Database descriptions do not independently establish
    experimental function.'
  snapshot_sha256: c57fc38b49e354c2fa04510960d495da5c6df60289b9e57317676b1a01ced491
- evidence_id: source-35
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-11T06:18:53.448418Z'
  support: context_only
  summary: Native CHEBI16526 denotes carbon dioxide, refuting its inherited sulfite
    grounding.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
assessments:
- assessment_id: sox-growth-and-product
  area: graph
  topic: causal_graphs[0].edges[0..3] and canonical_examples[0..2]
  outcome: supported
  summary: Purification and peptide assignments place SoxA within the separable Sox
    module. Paracoccus multigene complementation supports chemolithotrophic thiosulfate
    growth, while Thiobacillus ATCC25259 ion chromatography supports sulfate formation.
    JMP134 SoxYZ deletion and partial rescue support thiosulfate turnover. These are
    different contexts, with artificial acceptor assays distinct from growth and expression
    distinct from catalysis. No stable supercomplex, single-component sufficiency
    or exclusive cross-taxon pathway is inferred.
  target_ids:
  - traitmech:000106
  evidence_ids:
  - source-20
  - source-19
  - source-7
  - source-16
- assessment_id: sqr-net-chemistry
  area: graph
  topic: causal_graphs[0].edges[4..6], sqr_enzyme and sulfane_sulfur
  outcome: supported
  summary: Engineered E. coli carrying JMP134 SQR and SQR-containing membrane fractions
    support net sulfide oxidation and a mixed sulfane-sulfur output. Empty-vector
    controls and multiple chemical readouts support contribution. The fraction is
    not purified enzyme, GSH alters partitioning, and derivatization affects recovered
    species. The graph avoids exclusive direct S8 catalysis, a fixed chain length,
    single protonation state, native quinone stoichiometry or an individual knockout
    in Corynebacterium.
  target_ids:
  - traitmech:000106
  evidence_ids:
  - source-27
- assessment_id: pdo-isolated-balance
  area: graph
  topic: causal_graphs[0].edges[7..11], pdo_enzyme and assay chemicals
  outcome: supported
  summary: Purified recombinant CnSdoA consumes prepared GSSH and oxygen and produces
    GSH and ion-chromatographically measured sulfite in approximately matched amounts.
    Free sulfide, sulfur, thiosulfate and GSH alone were not substrates. The main
    reported balance supports isolated reaction edges; unavailable supplemental Figure
    S1 is not visually certified. Structural/binding work and the inherited stored-sulfur
    study do not substitute for this product evidence. Native cellular flux, transport
    and energy yield are not inferred.
  target_ids:
  - traitmech:000106
  evidence_ids:
  - source-15
  - source-14
  - source-28
- assessment_id: jmp134-conditional-contribution
  area: graph
  topic: causal_graphs[0].edges[12..17] and sulfur_oxidation_jmp134_conversion
  outcome: supported
  summary: Induced resting-cell deletions and plasmid complementation support SQR/PDO/Sox
    contributions to sulfide conversion, transient thiosulfate and sulfate production.
    Sulfite was undetected in supernatant at a 10 micromolar limit; intracellular
    GSSH and a transporter remain proposed. Substantial abiotic sulfide loss, residual
    pathways, partial rescue, possible polar effects and incomplete sulfur recovery
    prevent exclusive flux or closed-balance claims. The removed sulfite-to-thiosulfate
    edge is not restored from a pathway cartoon.
  target_ids:
  - traitmech:000106
  evidence_ids:
  - source-16
  - source-17
- assessment_id: tsda-partial-pathway
  area: graph
  topic: causal_graphs[0].edges[18..20] and tsda_enzyme
  outcome: supported
  summary: Native A. vinosum deletion/complementation links Alvin_0091 to tetrathionate
    formation while sulfate formation and thiosulfate consumption persist. Recombinant
    TsdA activity and inactive C123G with comparable haem loading/fold support the
    isolated enzyme assignment. Ferricyanide is an artificial acceptor; heterologous
    TsdB acceptance does not identify the native acceptor. Representative cultures
    with unequal starting protein do not establish replicated growth-rate equivalence.
    TsdA is a partial branch, not complete sulfur oxidation.
  target_ids:
  - traitmech:000106
  evidence_ids:
  - source-4
- assessment_id: tth-substrate-loss
  area: graph
  topic: causal_graphs[0].edges[21..22] and teth_enzyme
  outcome: supported
  summary: Refolded recombinant A. ferrooxidans Tth consumes tetrathionate by cyanolysis
    at pH 3, while D325N is inactive despite similar overall fold and gel filtration.
    This supports bounded tetrathionate hydrolysis activity. Proposed proton transfer,
    DSMSA, polymerized sulfur and the complete product balance are not directly established.
    Crystal sulfate derives from reagents and unresolved density cannot identify all
    products. The graph therefore withholds the former thiosulfate/S8/sulfate output
    claims.
  target_ids:
  - traitmech:000106
  evidence_ids:
  - source-6
  - source-10
- assessment_id: chemical-and-function-identity
  area: grounding
  topic: Chemical nodes and separated SQR/TsdA function versus protein nodes
  outcome: supported
  summary: Native identities correct thiosulfate from guanidinium CHEBI30087 to CHEBI16094,
    sulfite from carbon dioxide CHEBI16526 to CHEBI17359, and tetrathionate from 3-oxalomalic
    acid CHEBI30926 to CHEBI15226. Sulfate CHEBI16189 is verified. GO0070224 and GO0050338
    denote activities, whereas IPR015904 and IPR025710 identify protein families.
    The broader IPR051459 family and cytochrome complex candidate are not exact protein/module
    groundings; unchecked generated database prose is not primary evidence. Label-only
    choices are bounded decisions, not exhaustive ontology-absence claims.
  target_ids:
  - traitmech:000106
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-11
  - source-12
  - source-13
  - source-22
  - source-23
  - source-24
  - source-25
  - source-33
  - source-34
  - source-35
- assessment_id: protein-examples
  area: grounding
  topic: SoxA O33434, TsdA D3RVD4, Tth B7J3C9 and retracted Q3SJ10
  outcome: supported
  summary: Native reviewed entries and primary studies support three qualified reference
    identities. SoxA retains a P/F peptide discrepancy and no proteome cross-reference.
    TsdA locus, C123 and primary reference and Tth locus, D325 and matching PDB links
    identify references without certifying whole experimental stocks. Current Q3SJ10
    is an unreviewed predicted Tbd1407 protein with conflicting NADH-quinone annotations;
    transcription does not prove SQR catalysis, so the former example is retracted.
    Exact donor Q46V88 is deleted and retained only as archived identity provenance.
  target_ids:
  - traitmech:000106
  evidence_ids:
  - source-20
  - source-4
  - source-6
  - source-7
  - source-9
  - source-21
  - source-31
  - source-32
- assessment_id: source-and-change-provenance
  area: provenance
  topic: Source manifest, all new excerpts, history and derived products
  outcome: supported
  summary: All 35 selected assets have verified local source/object hashes, native
    library records and pending publication receipts. All 26 new excerpts match retained
    source text. Source entries preserve their actual selective/full-main-text and
    image limits; descriptions inherited from earlier acquisition stages are historical
    context, not claims that corrected defects persist. Guarded record writing, per-record
    and repository history, maintained regeneration and exact-commit review preserve
    the change. Local durable import is not successful Drive sharing.
  target_ids:
  - traitmech:000106
  evidence_ids:
  - source-20
  - source-19
  - source-7
  - source-27
  - source-15
  - source-16
  - source-4
  - source-6
findings: []
actions: []
links:
- research/sulfur-parent-causal-research-2026-12-11.md
- research/sulfur-parent-causal-sources-2026-12-11.json
- history/records/sulfur_oxidation/2026-12-11T090426Z-codex-ee0318.yaml
limitations:
- Author self-review; existing REVIEWED status preserved without new human sign-off.
  One inherited top-level review evidence item still lacks a snippet and remains outside
  focused mechanism assessment.
- Different organism/construct/assay contexts are joined through shared chemicals,
  not asserted as one universal pathway or co-required enzyme set. Native energetic
  coupling, ATP yield and other bacterial/archaeal routes remain OPEN.
- JMP134 mutant/complementation results support conditional contributions to measured
  conversion. Intracellular GSSH/sulfite, a specific transporter, physical protein
  handoff and exclusive flux are not directly demonstrated. Residual activity, partial
  rescue, possible polar effects, substantial abiotic sulfide loss and incomplete
  sulfur recovery remain explicit.
- The isolated CnSdoA assay supports GSSH/O2 consumption and GSH/sulfite products.
  The main reported balance was assessed; supplementalFigureS1 acquisition returned
  HTML and was rejected, so its graphic/raw data are not certified.
- SQR membrane fractions are not purified enzyme; product pools include downstream
  chemistry. No single chain length, acid-base state or universal GSH dependence is
  imposed.
- TsdA tetrathionate formation does not complete sulfur oxidation; the native electron
  acceptor remains unresolved. Tth cyanolysis measures substrate disappearance, not
  the complete proposed product/proton-transfer mechanism.
- SoxA, TsdA and Tth examples identify qualified native reference sequences; experimental
  stocks/constructs are not certified residue by residue. The exact archived SQR accession
  remains deleted, and expression-only Q3SJ10 proof was retracted.
- Source-specific main-text, table, image, supplement and bibliography limits are
  retained in each source entry. No assumption of independent biological replication
  from sample counts is made.
- Every selected source has a verified durable local object/native record/receipt;
  all receipts are pending publication. No successful Drive sharing is asserted. Full
  copyrighted sources remain outside Git.
- No paid research, author contact, PR, merge or protected-record change. The broader
  record definition and excluded acquisition-only leads were not silently promoted
  into primary experimental proof.
- This assessment covers the bounded corrected graph, not every microbial sulfur route
  or inherited definition claim.
- Passing corpus checks retain pre-existing scientific and snippet baselines; the
  inherited evidence[1] warning is not relabelled as resolved.
tags:
- microbiology
- sulfur-oxidation
- sox
- sqr
- pdo
- tsda
- tth
- causal-graphs
- primary-evidence
```
