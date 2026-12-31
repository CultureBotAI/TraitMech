# Metabolism: chemical transformations, biosynthesis and corrected citation provenance

- Review: 20261212T065606Z-metabolism-chemical-transformations-and-citations
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T05:16:09Z
- Finished UTC: 2026-12-12T06:56:06Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Correct unrelated definition evidence and replace the generic substrate-to-growth composite with separate microbial respiratory ATP formation, direct phosphoryl transfer and ATP-consuming polymer biosynthesis examples.

## Scope And Provenance

One broad metabolism record with three graphs, thirty-three nodes, thirty-four edges, four protein references, three bounded canonical examples, two pinned component-context links, definition/evidence repair, an OPEN discussion and both histories.

Selection: Existing microbial parent record, with checked retained sources and new bibliographic, GO and ChEBI assessments. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c8783a07f4c3494ec33b151882dbae2d89657cb1.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000060 | data/traits/metabolism/metabolism.yaml | maintained | metabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000060 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000060 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1000060 | Declared public inputs match the exact committed blobs. |
| derived-products | passed | True | METPO:1000060 | Rendered graph fields, definition summaries and search entry match the record. Unrelated protein-use metadata is preserved. |
| source-canary | passed | True | METPO:1000060 | Forty-six excerpts match their retained source representations after case-sensitive Unicode/whitespace normalization. The corrected private candidate has no graph, predicate, snippet or unapplied-grounding findings. |
| native-identities | passed | True | METPO:1000060 | Current identities and preparation boundaries are checked. The three energetic reference reactions balance atoms and charge; the polymer summary deliberately remains incomplete. Both pinned component-context links validate. |
| focused-uniprot | passed | True | METPO:1000060 | Four reference uses pass with zero findings, retaining donor/host, component/complex and historical-construct boundaries. |
| citation-resolution | passed | True | METPO:1000060 | Native metadata identifies the unrelated Science citation; the exact Annual Review DOI remains unresolved. The selected query response and immutable local record/receipt are verified without asserting global nonexistence. |
| Post-correction audit-discussion-anchors | passed | True | METPO:1000060 | Revalidated or regenerated after the unsupported bare discussion anchor was corrected; scientific graph content is unchanged. |
| Post-correction validate-strict | passed | True | METPO:1000060 | Revalidated or regenerated after the unsupported bare discussion anchor was corrected; scientific graph content is unchanged. |
| Post-correction gen-pages | passed | True | METPO:1000060 | Revalidated or regenerated after the unsupported bare discussion anchor was corrected; scientific graph content is unchanged. |
| Post-correction gen-priority-dashboard | passed | True | METPO:1000060 | Revalidated or regenerated after the unsupported bare discussion anchor was corrected; scientific graph content is unchanged. |
| Post-correction gen-discussions-data | passed | True | METPO:1000060 | Revalidated or regenerated after the unsupported bare discussion anchor was corrected; scientific graph content is unchanged. |
| Post-correction validate-history | passed | True | METPO:1000060 | Revalidated or regenerated after the unsupported bare discussion anchor was corrected; scientific graph content is unchanged. |
| Post-correction validate-products | passed | True | METPO:1000060 | Revalidated or regenerated after the unsupported bare discussion anchor was corrected; scientific graph content is unchanged. |
| Post-correction audit-writers | passed | True | METPO:1000060 | Revalidated or regenerated after the unsupported bare discussion anchor was corrected; scientific graph content is unchanged. |

## Scientific And Domain Assessments

### Chemical transformation rather than obligatory growth

identity: supported. Targets: METPO:1000060.

GO:0008152 supports cellular chemical transformations encompassing catabolism and biosynthesis. Native metadata and complete author abstract identify the previous Science DOI as villification research. The Annual Review DOI remains unresolved after an exact zero-hit query, not proven nonexistent. Concept identity and hierarchy are retained while definition provenance is repaired.

### Bounded membrane ATP formation

graph: supported. Targets: METPO:1000060.

The represented bo3/F1Fo branch combines primary coupling evidence with independently checked protein/function and ATP-process identities. Meyrat and Deutschmann are separate preparations; Sobti reverse hydrolysis is structural/function context. Artificial donors, ATP-detection limits, assigned coproducts and non-universal coupling remain explicit.

### Direct transfer and ATP-pool distinctions

graph: supported. Targets: METPO:1000060.

Archaeal extract ATP formation, purified tagged YbcF chemistry and gene-deletion ATP pools support distinct bounded assertions. Bock publisher-rendered text is distinct from native abstract and an unavailable original PDF. Direct carbamate formation excludes its later spontaneous conversion; the allantoin experiment does not establish growth necessity or an arginine pathway.

### ATP consumption and polymer elongation

graph: supported. Targets: METPO:1000060.

Purified donor CphA expressed in TOP10 incorporates amino acids into polymer and yields measured ADP. Added detector enzymes and cofactors are not native synthesis components. Primer-free residual activity, separate incorporation runs and assay-specific ADP ratios prevent absolute primer dependence or a complete balanced polymer equation. Polymer is distinct from a granule or growth benefit.

### Reference forms and shared macromolecular class

grounding: supported. Targets: METPO:1000060.

Native L-aspartic-acid and L-arginine identities establish substrate stereochemistry without assigning exact assay protonation. The corrected graph uses one cyanophycin-class node with separate input and output roles; it does not equate molecular populations or chain states. The initial duplicate-grounding audit remains retained.

### Reference identity, experimental host and donor

provenance: supported. Targets: METPO:1000060.

Current P0ABB4, P0A6A3, P37306 and P56947 verify distinct protein references, not exact tagged constructs or shared preparations. PCC6308 donor identity differs from the TOP10 host; exact taxon-ID matches in coverage output do not independently authenticate experimental stock. Canonical examples retain those boundaries.

### Representative branches and pathway context

graph: supported. Targets: METPO:1000060.

Respiratory ATP formation, direct transfers and polymer synthesis are separate examples under the broad chemical-transformation concept. Generic uptake, reducing-power, carbon-allocation and growth assertions are outside this bounded replacement without an absence claim. Pinned kinase links retain their organism-specific component chemistry and do not equate complete pathways.

### Native sources, exact-source checks and publication limits

provenance: supported. Targets: METPO:1000060.

Forty selected source objects plus the DOI-query response retain checked originals, local immutable records and pending receipts. Forty-six excerpts match retained representations. Guarded writing, both histories, maintained regeneration and exact-commit QC support the change; successful Drive sharing and independent sign-off are not claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.7554/elife.21598; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5214741/fullTextXML | supports | Complete native main text, author abstract and digest, and all main-body figure/video captions including embedded figure-supplement captions were read (86 extracted blocks). Figure pixels, video frames, deposited maps/models, source-data attachments and earlier cited methods were not independently inspected. The source supports an engineered E. coli F-ATPase complex, structural autoinhibition and ATP-hydrolysis-driven coupling, not a direct ATP-synthesis assay or exact identity to an unmodified current beta-subunit sequence. |
| source-2 | doi:10.1038/s41598-019-38564-0; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6395684/fullTextXML | supports | Complete native author abstract and main article text, including Methods, Results, Discussion and four embedded figure captions, were read in 52 extracted blocks. Figure pixels, supplementary figures/table, raw measurements and earlier cited purification/reconstitution protocols were not inspected. Baseline ATP-synthesis assays and the ATP-alpha-S perturbation experiments remain distinct, as do inverted membranes, purified-enzyme hydrolysis and proteoliposomes. |
| source-3 | doi:10.1021/acssynbio.4c00487; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11669383/fullTextXML | supports | Complete native author abstract, main Results/Discussion, Methods and all four main figure captions were read in 71 blocks. Figure pixels, supplementary files, raw measurements, deposited structures and earlier cited protocols were not inspected. The study supports engineered reconstituted ATP formation and separately measured lipid-dependent enzyme activity and orientation, not a complete natural respiratory chain or a fixed proton/ATP ratio. |
| source-4 | source:uniprot:P0ABB4-json; https://rest.uniprot.org/uniprotkb/P0ABB4.json | context_only | Native current reference identity and component role; selected fields read with explicit paper-specific construct and assay boundaries. No exact historical construct alignment or independent structure inspection. |
| source-5 | source:ols:GO0045259-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-6 | source:ols:GO0009319-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009319 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-7 | source:ols:GO0009486-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009486 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-8 | source:ols:CHEBI24636-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A24636 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-9 | source:ols:NCBITaxon562-json; https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms?obo_id=NCBITaxon%3A562 | context_only | Native NCBITaxon species identity through OLS: scientific name, exact E. coli synonym, rank metadata, alternative IDs and defining-ontology status read. No descendant-stock or phenotype inference. |
| source-10 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616 | context_only | Native OLS chemical identity, definition, formula and charge reread for respiratory chemistry. This reference form does not establish exact magnesium binding, protonation in the assay, turnover rate, chemical-product measurement or in vivo flux. |
| source-11 | source:ols:CHEBI456216-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456216 | context_only | Native OLS chemical identity, definition, formula and charge reread for respiratory chemistry. This reference form does not establish exact magnesium binding, protonation in the assay, turnover rate, chemical-product measurement or in vivo flux. |
| source-12 | source:ols:CHEBI43474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A43474 | context_only | Native OLS chemical identity, definition, formula and charge reread for respiratory chemistry. This reference form does not establish exact magnesium binding, protonation in the assay, turnover rate, chemical-product measurement or in vivo flux. |
| source-13 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379 | context_only | Native OLS chemical identity, definition, formula and charge reread for respiratory chemistry. This reference form does not establish exact magnesium binding, protonation in the assay, turnover rate, chemical-product measurement or in vivo flux. |
| source-14 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Retained native ChEBI water entry read in full, with H2O, zero charge and matching InChI. Original provider retrieval time is unavailable in the selected registration; its library import time is kept separate. No current release upgrade, independently measured water product or exact assay speciation is inferred. |
| source-15 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378 | context_only | Native active hydron identity, general hydrogen-nucleus definition, H formula, +1 charge, InChI and synonym metadata read. Isotope identity is not imposed on the biochemical assay. |
| source-16 | source:ols:GO0015986-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015986 | context_only | Active biological process, not a protein complex or molecular function. Reused original and library bytes are checked again for the respiratory cohort. The ontology wording alone does not establish direction or magnitude of proton flux, ATP-per-proton stoichiometry, a pumping terminal oxidase or the activity of a current protein sequence. The separately assessed Soom liposome experiment supplies conditional energy-coupling evidence. |
| source-17 | doi:10.1073/pnas.2506353122; https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/PMC12318194.1.pdf | context_only | All nine native pages and complete published text inspected, including all three figures, Table1, Methods and references. Mixed-species reconstitution and theoretical native ATP yield are distinct; preprint is unselected. |
| source-18 | source:pmc:hydrogen-soom2025-supplement-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/pnas.2506353122.sapp.pdf | context_only | Complete supplementary text, Notes1–3 and references inspected; native title page, TableS1 and all six supplementary figures visually inspected. Native maintenance estimates depend on biomass/ATP calculations; reconstitution controls and noncovalent HisTag/trisNTA orientation method are distinguished. |
| source-19 | source:uniprot:P0A6A3-json; https://rest.uniprot.org/uniprotkb/P0A6A3.json | context_only | Reviewed 400-residue E. coli K12 AckA reference, entry 145/sequence 1, ackA/b2296/JW2293 and UP000000625. Native genome and function citations explicitly include MG1655. This supports a source-compatible current reference alongside the separately assessed MG1655 genetic experiments, without a complete historical construct alignment. The database reaction is written in the acetate-phosphorylating direction; it does not itself demonstrate forward ATP synthesis. Native sequence-conflict annotations at positions 221 and 240 concern an older reference and remain unresolved here. The broad acetate/propionate kinase family cannot establish exact substrate specificity. Other primary papers listed by UniProt are discovery context, not newly assessed full-text evidence. |
| source-20 | doi:10.1128/jb.177.8.2002-2007.1995; https://pmc.ncbi.nlm.nih.gov/articles/PMC176842/ | supports | Native PMC bibliographic article page with complete author abstract and references, without native full-text body. |
| source-21 | source:asm:jb-177-2002-1995-web-pdf-extraction; https://journals.asm.org/doi/pdf/10.1128/jb.177.8.2002-2007.1995 | supports | Local preservation JSON containing unmodified web-tool line extractions from the primary publisher PDF. Main text and figure captions were read; no native PDF bytes or figure pixels were acquired. Text with damaged micro symbols or superscripts is excluded from quantitative claims. Not a model-authored literature summary. |
| source-22 | doi:10.4014/jmb.2210.10037; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9843812/fullTextXML | supports | Complete native main-text sections, seven figure captions and three table texts read. Figure pixels, supplement and raw data were not acquired or inspected; cited earlier studies were not newly verified. |
| source-23 | source:uniprot:P37306-json; https://rest.uniprot.org/uniprotkb/P37306.json | context_only | Reviewed 297-residue E. coli K12 AllK/YbcF reference, entry 163/sequence 2, b0521/JW0510 and UP000000625. The native entry explicitly links Kim PMID36384810 and its MG1655 background. The purified primary construct carries an N-terminal six-His tag; no complete historical construct alignment is asserted. Native annotation separates direct carbamate/ATP chemistry from the net reaction including spontaneous hydrolysis. Its direct-reaction evidence is curator inference ECO:0000305; ATP-forming primary assays and formal chemistry are assessed separately. An automated arginine-process annotation does not override the paper’s explicit allantoin-pathway scope. The older C-terminal sequence conflict at positions 279–297 remains unresolved. The database’s temperature optimum wording reflects only the tested 28-versus-37-degree comparison and is not adopted as a global enzyme optimum. Other cited papers are not newly verified. |
| source-24 | source:ols:GO0008804-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008804 | context_only | Active carbamate-kinase molecular function. The native definition is the net reaction including carbamate hydrolysis and is written in the ATP-consuming direction. Kim and the separately checked UniProt direct reaction support the selected ATP-forming transfer to carbamate. This identifier does not identify a protein family, require an arginine pathway or independently establish the direction and measured products of an assay. |
| source-25 | source:ols:CHEBI58228-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58228 | context_only | Active molecular ion with checked formula and charge for a formal direct ATP-forming transfer. The selected canonical protonation state does not identify the complete magnesium-bound assay species. The assigned carbamate coproduct is not a separately measured product in Kim; spontaneous hydrolysis remains outside this direct kinase reaction. |
| source-26 | source:ols:CHEBI13941-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A13941 | context_only | Active molecular ion with checked formula and charge for a formal direct ATP-forming transfer. The selected canonical protonation state does not identify the complete magnesium-bound assay species. The assigned carbamate coproduct is not a separately measured product in Kim; spontaneous hydrolysis remains outside this direct kinase reaction. |
| source-27 | source:interpro:IPR003964-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR003964/ | context_only | Native carbamate-kinase family identity, with current P37306 membership independently confirmed in its UniProt cross-references. This supports a taxon-agnostic carbamate-kinase family node, with the ATP-forming direction and allantoin-associated example restricted by Kim primary evidence. The entry description emphasizes arginine degradation and summarizes a net reaction; neither its arginine-process annotation nor its downstream product wording overrides the selected primary allantoin context and direct carbamate product. No family-wide reaction direction, complete pathway, exact historical construct sequence or separate verification of the cited structural literature is asserted. |
| source-28 | source:ols:GO0008776-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776 | context_only | Active acetate-kinase molecular function, distinct from an AckA protein identity. Its canonical definition is written in the ATP-consuming direction; experimental evidence must establish the selected ATP-forming direction. No catalytic activity or ATP flux follows solely from this term. |
| source-29 | source:ols:CHEBI22191-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A22191 | context_only | Active acetyl phosphate(2-) reference chemical, formula C2H3O5P and charge -2. Supports formal atom/charge balance; does not establish exact intracellular protonation, metal binding, concentration or ATP turnover. |
| source-30 | source:ols:CHEBI30089-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089 | context_only | Active acetate reference chemical, formula C2H3O2 and charge -1. Supports formal atom/charge balance; does not establish exact intracellular protonation, metal binding, concentration or ATP turnover. |
| source-31 | source:interpro:IPR004372-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004372/ | context_only | The native family includes acetate and propionate kinases and is broader than an acetate-specific functional protein node. It cannot alone establish AckA specificity or an exact organism/experimental construct. Retain this as a boundary check; no exact protein-family equivalence is imposed. |
| source-32 | doi:10.3389/fmicb.2020.00233; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML | supports | Selected SLP reuse of a previously assessed complete primary XML: MG1655 genetic perturbations, culture products, ATP pools and reported complementation. Current rereading covers pertinent Methods/Results, Tables1–3 and Discussion; no purified AckA assay, ATP flux or exact current construct equality is established. Figure pixels, supplementary rescue table and raw data remain unassessed. |
| source-33 | doi:10.1128/aem.67.5.2176-2182.2001; https://pmc.ncbi.nlm.nih.gov/articles/PMC92852/ | supports | ATP-consuming polymer biosynthesis: native original main text, all four table texts and figure captions reread; no new figure pixels or raw data inspection. |
| source-34 | source:uniprot:P56947-json; https://rest.uniprot.org/uniprotkb/P56947.json | context_only | Native retained identity independently reread for a bounded polymer-synthesis example; reference identity does not establish historical construct equality or physiology. |
| source-35 | source:interpro:IPR011810-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011810/ | context_only | Native retained identity independently reread for a bounded polymer-synthesis example; reference identity does not establish historical construct equality or physiology. |
| source-36 | source:chebi:65318-html; https://www.ebi.ac.uk/chebi/CHEBI:65318 | context_only | Native retained identity independently reread for a bounded polymer-synthesis example; reference identity does not establish historical construct equality or physiology. |
| source-37 | doi:10.1126/science.1238842; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23989955+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | context_only | Correction context only: native bibliographic metadata and complete author abstract establish that the old definition DOI is a villification study, not metabolic mechanism evidence. |
| source-38 | source:ols:GO0008152-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008152 | context_only | Native GO identifier, active defining-ontology status, biological-process namespace, both description entries, alternative IDs and annotations read. Distinguish broad chemical-transforming scope from single interactions, growth and specific microbial mechanisms. |
| source-39 | source:ols:CHEBI17053-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17053 | context_only | Native active ChEBI identity, L stereochemistry, neutral reference formula/charge, isomeric InChI/SMILES and alternate IDs read. These references identify supplied amino acids, not isotope-labelled tracer species, unique assay protonation or a balanced complete polymer reaction. Cross-referenced publications and commercial products were not inspected. |
| source-40 | source:ols:CHEBI16467-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16467 | context_only | Native active ChEBI identity, L stereochemistry, neutral reference formula/charge, isomeric InChI/SMILES and alternate IDs read. These references identify supplied amino acids, not isotope-labelled tracer species, unique assay protonation or a balanced complete polymer reaction. Cross-referenced publications and commercial products were not inspected. |
| source-41 | source:europepmc:metabolism-annual-citation-search-json; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1146%2Fannurev.biochem.71.110601.135503%22&amp;format=json&amp;resultType=core&amp;pageSize=10 | context_only | Bounded exact-DOI resolution result; zero results do not prove global nonexistence. |

## Limits And Additional Notes

- Meyrat engineered inverted membranes, Deutschmann reconstituted vesicles, Sobti structural/hydrolysis material and the mixed-species Soom reconstitution are separate preparations. No complete historical construct alignment or common experimental stock is asserted.
- The published Soom main article and supplement were previously read in this session, including rendered pages. This target reuses that assessment with targeted rereading; it is not a second complete pixel audit. Its theoretical ATP/H2 yield is not a measured cellular yield.
- ATP luminescence directly measures ATP formation with source-specific controls. Water and quinone are assigned chemical products, not independently quantified outputs in those ATP assays. Luciferase oxygen dependence is not a direct oxidase oxygen-consumption assay.
- Reference ATP chemistry balances atoms and charge. Chemical hydron uptake is separate from transmembrane proton transport, Mg binding, isotope-specific proton identity and an experimentally measured proton/ATP ratio.
- Q1/DTT is an artificial donor system. NDH-2 is not complex I; the experimental FRD direction does not establish a universal succinate-dehydrogenase role. Zeta potential describes surface charge, not membrane potential.
- Archaeal crude-extract ATP formation, E. coli gene-deletion ATP pools and purified tagged YbcF ATP formation are distinct experiments. They do not establish one common strain, exact historical constructs or a complete cellular energy balance.
- The Bock source comprises a native author abstract and a separate publisher-rendered PDF text extraction. Native PDF bytes and figure pixels were unavailable. Whole-cell products and ATP measurements remain separate from the coupled extract assay.
- Schutze is a checked same-session source reuse with targeted rereading. Its genetic ATP-pool observations are not a measurement of purified AckA turnover or cellular ATP flux; supplementary rescue data and figure pixels are not newly assessed.
- Kim used N-terminally His-tagged YbcF and a 60-minute endpoint ATP assay. Reported kinetic estimates are not newly verified initial rates or a global temperature optimum. Crude lysates have substantial background.
- Carbamate is the assigned direct coproduct, not a separately quantified assay output. Downstream spontaneous hydrolysis explains the net GO definition but is excluded from the direct kinase transfer. Canonical charged forms do not establish exact assay metal binding or protonation.
- The YbcF study uses an allantoin context. Its glycerol/DMSO-containing anaerobic cultures do not show that YbcF is required for degradation or growth, and do not establish universal anaerobic dependence of SLP.
- Current P0A6A3 and P37306 reference identities are source-compatible examples, not complete tagged-construct alignments. Older native sequence-conflict annotations remain unresolved.
- InterPro:IPR003964 identifies the carbamate-kinase family and includes the current YbcF reference. Its arginine annotation does not assign an arginine pathway to the primary allantoin example. The broader acetate/propionate kinase family is not used as an exact acetate-kinase protein identity.
- Pinned PathwayMech routes provide component chemistry in their stated organisms. The links do not imply identity to experimental stocks, complete pathways or transport into the linked organisms.
- Meyrat, Deutschmann and Sobti main text and captions retain earlier inspection limits; figure pixels, unread supplements and raw measurements were not newly authenticated. Bock native abstract and publisher-rendered text are distinct from an unavailable original PDF.
- Aboulmagd main text, Tables 1-4 and figure captions were reread. No new figure-pixel or raw-data assessment was made. Donor PCC6308 CphA is distinct from the TOP10 expression host and exact historical construct identity remains unresolved.
- A single cyanophycin chemical-class node carries separate primer-input and elongated-product-output edges. Molecular populations and chain lengths are not equated. A complete balanced polymer reaction and universal first-seed mechanism are not established.
- GO:0008152 supplies definition authority. The old Science DOI is retracted after native metadata and author-abstract verification of its villification subject. The Annual Review DOI remains unresolved after bounded negative lookup; no replacement citation is inferred.
- The three examples are separate preparations and do not exhaust metabolism, form one serial pathway, require growth, or establish complete cellular flux and energy balances. Exact taxon-ID coverage matches do not authenticate stock or experiment identity.
- Forty source objects and one separately retained DOI-query response have verified local records with publication pending. Original retrieval provenance is retained; existing-library water has unknown provider retrieval time. Failed remote retrieval does not prove absence or successful sharing.
- An initial private candidate duplicated the cyanophycin chemical-class grounding. Its failed audit is retained; the revised candidate merges the duplicate and rechecks the complete record. The scientific input/output distinction remains in the two edges.
- The review is author self-review without independent or human scientific sign-off. No paid research, delegation or upstream METPO edit was performed.
- The initial exact-source QC failed on a malformed bare definition discussion anchor. A separate guarded correction removed it, preserving the three graph anchors and all scientific content; regeneration and full QC subsequently passed at the reviewed source commit. The failed run remains retained in private provenance and the public correction manifest.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T065606Z-metabolism-chemical-transformations-and-citations
kind: record
repository: culturebotai/TraitMech
title: 'Metabolism: chemical transformations, biosynthesis and corrected citation
  provenance'
started_at: '2026-12-12T05:16:09Z'
finished_at: '2026-12-12T06:56:06Z'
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
summary: Correct unrelated definition evidence and replace the generic substrate-to-growth
  composite with separate microbial respiratory ATP formation, direct phosphoryl transfer
  and ATP-consuming polymer biosynthesis examples.
source:
  git_revision: c8783a07f4c3494ec33b151882dbae2d89657cb1
  state: git_commit
  inputs:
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
    sha256: fc4ac75f003d02e2de2d63ca7457db7372fd3b50efb501f675b69eb0d941868a
    role: context
  - path: app/dashboard/priority.json
    sha256: bac4d2c3d74e6a7a4291e0e702c622a19acb6427c0d02e16beba692d0e783ca5
    role: context
  - path: app/discussions/data.js
    sha256: a8db6cb8b3521a85d5e87563e8a450ad3ae9ac91d218ce5c615217c3249bba1b
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: e7fd45db3720209fac56f63f3e67a52c35b976bd50f1557e2016b2b748d82401
    role: context
  - path: conf/pathwaymech_index.json
    sha256: 83e698f179caa0ca058989326d58eda780ea70269990ae5fc91fd2c285cef5b6
    role: context
  - path: conf/pathwaymech_pin.yaml
    sha256: 5a8f6487d9b8e23d881d112cbe58b3c548133f9ca7c9fc80761793860204eb9c
    role: context
  - path: data/traits/metabolism/metabolism.yaml
    sha256: 320e76a3e73693cb8878ddbc82382428b4f47ecb202f5e200525a0c0afefa2be
    role: target
  - path: data/traits/metabolism/oxidative_phosphorylation.yaml
    sha256: 81267143aad41dc914ea1e220854edc4bb4769a4ec1148fbfadcba7e23bdd25c
    role: context
  - path: data/traits/metabolism/substrate_level_phosphorylation.yaml
    sha256: 3ba64e465c5a79b319f75ae81eefd9116c9da48ce705da3fa364f3bf9310cd27
    role: context
  - path: data/traits/morphology/cyanophycin_granule.yaml
    sha256: f119e1984d6fb2ee11fe903f91a55c0271443fcaa8c66e20f33e88fac4759228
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
  - path: history/records/metabolism/2026-12-12T061610Z-codex-5cbbc4.yaml
    sha256: f71bc4a5125772b0882dac1467bb4747c862da94048c9d6f970676c8385f13a2
    role: context
  - path: history/records/metabolism/2026-12-12T063459Z-codex-097834.yaml
    sha256: cb9111ee594b86edef35d94fca9b1d4edb3b201e63597a7746370729ca0db3a0
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 7de34448db6aec5c2412fec0818a9a2bbf631dcffedef1a56f309baf8a918ac0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 709f640149dc4363ec0f08caaa54d85d07a65cae6accd68a748ec9953f24cffd
    role: context
  - path: pages/category/metabolism.html
    sha256: f1088b601e3bd6339abfb4cb1b12f4639f9daffc61733ad492d49870406daf28
    role: context
  - path: pages/data/traits.json
    sha256: ce60722b7b71e6cafc053adf4b6c2ee0311e1af01ffd9b77b36517397dc88ac9
    role: context
  - path: pages/traits/metabolism/metabolism.html
    sha256: fd7b5906da1be17c29508354d16dbbffa5c42b2ffe962797a1616f7405f66b4a
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: bd7cd29b8bf83da81cc1f67815e4edb301ac148357899b22e31d487e5967199c
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: fad61a8011941cba97c4dbc7dcef7162454f176f562d5490ea83d53ee431bee6
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 7b17ab5dac8118f8d9d180d05092793b21e9585c824f1f4787f346d158beead9
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 41f80538b9037805a4646dc998d683c79c83d5bcb676b47fd6d70d9a4961341a
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: b0e4e07cca2ecc118495841e4b8e07e9339ccfcad36cc3a297012af9c59c5862
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 6b8ba92472badcea5289f5abfdf237758060e278e192a4798df1017899b61b3d
    role: context
  - path: research/metabolism-causal-research-2026-12-12.md
    sha256: 3e8593b9df71d4ef7936721e0654541348a4f2ddcb053dd324643dc8b0dcb9ce
    role: context
  - path: research/metabolism-causal-sources-2026-12-12.json
    sha256: ea343eb1acd0a92cc76677dabc6620cc4d8992bae52d8c9dd2d5a730ee483c82
    role: context
  - path: research/oxphos-causal-sources-2026-12-12.json
    sha256: 74f727546e7e07e6dc6e4c5ab89207739cf5eb3eee229939d1d90091a1930ee4
    role: context
  - path: research/slp-causal-sources-2026-12-12.json
    sha256: 945d56cdccd795e4d4adbba5f5eae9571578ca16cb8fd75c6d90c042eafe0df1
    role: context
  - path: research/traits/metabolism/metabolism-deep-research-falcon.md
    sha256: a853112eda9609d2b8642dedcd8e6e0feeb2166c96ea919da8252c6a3c266be0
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
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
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
- target_id: METPO:1000060
  path: data/traits/metabolism/metabolism.yaml
  label: metabolism
  kind: maintained
  ownership_note: Authorized guarded curation of the broad microbial metabolism record,
    including correction of the verified citation mismatch; upstream ontology and
    sibling records remain separate owners.
scope:
  description: One broad metabolism record with three graphs, thirty-three nodes,
    thirty-four edges, four protein references, three bounded canonical examples,
    two pinned component-context links, definition/evidence repair, an OPEN discussion
    and both histories.
  selection: Existing microbial parent record, with checked retained sources and new
    bibliographic, GO and ChEBI assessments. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000060
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Upstream METPO and sibling trait records
    reason: Separate owners; unchanged in this target curation.
  - target: Exhaustive metabolism, exact historical constructs, intact-cell flux and
      growth outcomes
    reason: The separate examples do not establish a universal serial pathway or all
      physiological consequences.
  - target: Unread source components and unresolved historical citation
    reason: Source-specific access limits and bounded negative DOI lookup remain explicit.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000060
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - METPO:1000060
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Declared public inputs match the exact committed blobs.
  target_ids:
  - METPO:1000060
  command: uv run --offline python .temp/causal-20261210/inspect_metabolism_final_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph fields, definition summaries and search entry match the
    record. Unrelated protein-use metadata is preserved.
  target_ids:
  - METPO:1000060
  command: uv run --offline python .temp/causal-20261210/verify_metabolism_anchor_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Forty-six excerpts match their retained source representations after case-sensitive
    Unicode/whitespace normalization. The corrected private candidate has no graph,
    predicate, snippet or unapplied-grounding findings.
  target_ids:
  - METPO:1000060
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_metabolism_draft_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Current identities and preparation boundaries are checked. The three energetic
    reference reactions balance atoms and charge; the polymer summary deliberately
    remains incomplete. Both pinned component-context links validate.
  target_ids:
  - METPO:1000060
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_metabolism_draft_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Four reference uses pass with zero findings, retaining donor/host, component/complex
    and historical-construct boundaries.
  target_ids:
  - METPO:1000060
  command: uv run --offline python .temp/causal-20261210/run_metabolism_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: citation-resolution
  name: citation-resolution
  status: passed
  required: true
  summary: Native metadata identifies the unrelated Science citation; the exact Annual
    Review DOI remains unresolved. The selected query response and immutable local
    record/receipt are verified without asserting global nonexistence.
  target_ids:
  - METPO:1000060
  command: uv run --offline python .temp/causal-20261210/publish_metabolism_provenance.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: anchor-audit-discussion-anchors
  name: Post-correction audit-discussion-anchors
  status: passed
  required: true
  summary: Revalidated or regenerated after the unsupported bare discussion anchor
    was corrected; scientific graph content is unchanged.
  target_ids:
  - METPO:1000060
  command: just audit-discussion-anchors
  exit_code: 0
  expected_exit_code: 0
- check_id: anchor-validate-strict
  name: Post-correction validate-strict
  status: passed
  required: true
  summary: Revalidated or regenerated after the unsupported bare discussion anchor
    was corrected; scientific graph content is unchanged.
  target_ids:
  - METPO:1000060
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: anchor-gen-pages
  name: Post-correction gen-pages
  status: passed
  required: true
  summary: Revalidated or regenerated after the unsupported bare discussion anchor
    was corrected; scientific graph content is unchanged.
  target_ids:
  - METPO:1000060
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: anchor-gen-priority-dashboard
  name: Post-correction gen-priority-dashboard
  status: passed
  required: true
  summary: Revalidated or regenerated after the unsupported bare discussion anchor
    was corrected; scientific graph content is unchanged.
  target_ids:
  - METPO:1000060
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: anchor-gen-discussions-data
  name: Post-correction gen-discussions-data
  status: passed
  required: true
  summary: Revalidated or regenerated after the unsupported bare discussion anchor
    was corrected; scientific graph content is unchanged.
  target_ids:
  - METPO:1000060
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: anchor-validate-history
  name: Post-correction validate-history
  status: passed
  required: true
  summary: Revalidated or regenerated after the unsupported bare discussion anchor
    was corrected; scientific graph content is unchanged.
  target_ids:
  - METPO:1000060
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: anchor-validate-products
  name: Post-correction validate-products
  status: passed
  required: true
  summary: Revalidated or regenerated after the unsupported bare discussion anchor
    was corrected; scientific graph content is unchanged.
  target_ids:
  - METPO:1000060
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: anchor-audit-writers
  name: Post-correction audit-writers
  status: passed
  required: true
  summary: Revalidated or regenerated after the unsupported bare discussion anchor
    was corrected; scientific graph content is unchanged.
  target_ids:
  - METPO:1000060
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.7554/elife.21598
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5214741/fullTextXML
  accessed_at: '2026-12-12T03:52:17.165129Z'
  support: supports
  summary: Complete native main text, author abstract and digest, and all main-body
    figure/video captions including embedded figure-supplement captions were read
    (86 extracted blocks). Figure pixels, video frames, deposited maps/models, source-data
    attachments and earlier cited methods were not independently inspected. The source
    supports an engineered E. coli F-ATPase complex, structural autoinhibition and
    ATP-hydrolysis-driven coupling, not a direct ATP-synthesis assay or exact identity
    to an unmodified current beta-subunit sequence.
  snapshot_sha256: 5c1c3a5446e7f8f3bd083196d5be22aa065a1ae071b62f905236418b019b7540
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41598-019-38564-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6395684/fullTextXML
  accessed_at: '2026-12-12T04:02:24.139215Z'
  support: supports
  summary: Complete native author abstract and main article text, including Methods,
    Results, Discussion and four embedded figure captions, were read in 52 extracted
    blocks. Figure pixels, supplementary figures/table, raw measurements and earlier
    cited purification/reconstitution protocols were not inspected. Baseline ATP-synthesis
    assays and the ATP-alpha-S perturbation experiments remain distinct, as do inverted
    membranes, purified-enzyme hydrolysis and proteoliposomes.
  snapshot_sha256: c0808cd5631e643372b1c596a42ff9e3655fa2b057cb5659d19cf8a12e02189d
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1021/acssynbio.4c00487
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11669383/fullTextXML
  accessed_at: '2026-12-12T04:12:50.959318Z'
  support: supports
  summary: Complete native author abstract, main Results/Discussion, Methods and all
    four main figure captions were read in 71 blocks. Figure pixels, supplementary
    files, raw measurements, deposited structures and earlier cited protocols were
    not inspected. The study supports engineered reconstituted ATP formation and separately
    measured lipid-dependent enzyme activity and orientation, not a complete natural
    respiratory chain or a fixed proton/ATP ratio.
  snapshot_sha256: 111896e7585d0dd9dd312382fd5d6ab73d318e4a032553810d3fa281bd8fe9b2
- evidence_id: source-4
  kind: database
  reference: source:uniprot:P0ABB4-json
  locator: https://rest.uniprot.org/uniprotkb/P0ABB4.json
  accessed_at: '2026-12-12T04:21:50.301131Z'
  support: context_only
  summary: Native current reference identity and component role; selected fields read
    with explicit paper-specific construct and assay boundaries. No exact historical
    construct alignment or independent structure inspection.
  snapshot_sha256: 0333aebb104e2735baf022a6b30f4653c47d10030e61a58725a4ac9c9cda47d2
- evidence_id: source-5
  kind: database
  reference: source:ols:GO0045259-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259
  accessed_at: '2026-12-12T04:24:40.576258Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: e98a58c789be65326841bc6ab9e481f1167635e602a5446626326b2f4890db80
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0009319-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009319
  accessed_at: '2026-12-12T04:27:25.405281Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: ade383cfb78a19a430981c134286b679221413504e45c61bc5f7c8fa55593f96
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0009486-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009486
  accessed_at: '2026-12-12T04:29:08.481404Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: 654baf3389690b779e5ab88893aff5e741fc13488aaf20f85ae2cf68f329f923
- evidence_id: source-8
  kind: database
  reference: source:ols:CHEBI24636-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A24636
  accessed_at: '2026-12-12T04:31:19.060712Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: cb1c818e051895b0c20c477b2ea805ae746b35b23099e39d3399248c20b65846
- evidence_id: source-9
  kind: database
  reference: source:ols:NCBITaxon562-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms?obo_id=NCBITaxon%3A562
  accessed_at: '2026-12-12T04:44:33.980827Z'
  support: context_only
  summary: 'Native NCBITaxon species identity through OLS: scientific name, exact
    E. coli synonym, rank metadata, alternative IDs and defining-ontology status read.
    No descendant-stock or phenotype inference.'
  snapshot_sha256: 699883aae0dd861089f0ce0972ddca65ac74ac458833fbca22a5851e11b524cf
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616
  accessed_at: '2026-12-12T04:12:51.478708Z'
  support: context_only
  summary: Native OLS chemical identity, definition, formula and charge reread for
    respiratory chemistry. This reference form does not establish exact magnesium
    binding, protonation in the assay, turnover rate, chemical-product measurement
    or in vivo flux.
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI456216-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456216
  accessed_at: '2026-12-12T04:12:51.478708Z'
  support: context_only
  summary: Native OLS chemical identity, definition, formula and charge reread for
    respiratory chemistry. This reference form does not establish exact magnesium
    binding, protonation in the assay, turnover rate, chemical-product measurement
    or in vivo flux.
  snapshot_sha256: 2391d12ceb17b2475ef7b12e6f8b1a0d7a00f1dbee575866383c9240cd27c694
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI43474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A43474
  accessed_at: '2026-12-12T04:12:51.478708Z'
  support: context_only
  summary: Native OLS chemical identity, definition, formula and charge reread for
    respiratory chemistry. This reference form does not establish exact magnesium
    binding, protonation in the assay, turnover rate, chemical-product measurement
    or in vivo flux.
  snapshot_sha256: cbe0a9c2bb3f27df65109efe79cb84f644b5a8e2039ffcfdbfbdd1d75dda5d76
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI15379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379
  accessed_at: '2026-12-12T04:12:51.478708Z'
  support: context_only
  summary: Native OLS chemical identity, definition, formula and charge reread for
    respiratory chemistry. This reference form does not establish exact magnesium
    binding, protonation in the assay, turnover rate, chemical-product measurement
    or in vivo flux.
  snapshot_sha256: fc0387e661cf0642e8e8f3d9887774d972ff60ed592f22b1b9baffb4f27453b9
- evidence_id: source-14
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-12T04:12:51.478708Z'
  support: context_only
  summary: Retained native ChEBI water entry read in full, with H2O, zero charge and
    matching InChI. Original provider retrieval time is unavailable in the selected
    registration; its library import time is kept separate. No current release upgrade,
    independently measured water product or exact assay speciation is inferred.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378
  accessed_at: '2026-12-12T04:28:59.143687Z'
  support: context_only
  summary: Native active hydron identity, general hydrogen-nucleus definition, H formula,
    +1 charge, InChI and synonym metadata read. Isotope identity is not imposed on
    the biochemical assay.
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
- evidence_id: source-16
  kind: database
  reference: source:ols:GO0015986-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015986
  accessed_at: '2026-12-12T03:40:14.094394Z'
  support: context_only
  summary: Active biological process, not a protein complex or molecular function.
    Reused original and library bytes are checked again for the respiratory cohort.
    The ontology wording alone does not establish direction or magnitude of proton
    flux, ATP-per-proton stoichiometry, a pumping terminal oxidase or the activity
    of a current protein sequence. The separately assessed Soom liposome experiment
    supplies conditional energy-coupling evidence.
  snapshot_sha256: cdf49bae5592991e0fa74aff7895310568601c55994a43d22c3a58de9dab296c
- evidence_id: source-17
  kind: primary_source
  reference: doi:10.1073/pnas.2506353122
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/PMC12318194.1.pdf
  accessed_at: '2026-12-12T02:58:12.522053Z'
  support: context_only
  summary: All nine native pages and complete published text inspected, including
    all three figures, Table1, Methods and references. Mixed-species reconstitution
    and theoretical native ATP yield are distinct; preprint is unselected.
  snapshot_sha256: 122facc7b780391ada067509d8e01be39cf555cb1297cad048dc71cab0434c63
- evidence_id: source-18
  kind: primary_source
  reference: source:pmc:hydrogen-soom2025-supplement-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/pnas.2506353122.sapp.pdf
  accessed_at: '2026-12-12T02:58:12.522053Z'
  support: context_only
  summary: Complete supplementary text, Notes1–3 and references inspected; native
    title page, TableS1 and all six supplementary figures visually inspected. Native
    maintenance estimates depend on biomass/ATP calculations; reconstitution controls
    and noncovalent HisTag/trisNTA orientation method are distinguished.
  snapshot_sha256: 9000f484547c7d9fba262d5ba8800a2615257e8001b069d41f663aa71dd8297a
- evidence_id: source-19
  kind: database
  reference: source:uniprot:P0A6A3-json
  locator: https://rest.uniprot.org/uniprotkb/P0A6A3.json
  accessed_at: '2026-12-12T02:31:57.920480Z'
  support: context_only
  summary: Reviewed 400-residue E. coli K12 AckA reference, entry 145/sequence 1,
    ackA/b2296/JW2293 and UP000000625. Native genome and function citations explicitly
    include MG1655. This supports a source-compatible current reference alongside
    the separately assessed MG1655 genetic experiments, without a complete historical
    construct alignment. The database reaction is written in the acetate-phosphorylating
    direction; it does not itself demonstrate forward ATP synthesis. Native sequence-conflict
    annotations at positions 221 and 240 concern an older reference and remain unresolved
    here. The broad acetate/propionate kinase family cannot establish exact substrate
    specificity. Other primary papers listed by UniProt are discovery context, not
    newly assessed full-text evidence.
  snapshot_sha256: e8c283701de652cc42c4d4c9ece638ccab84b6566ac36086b2469b024531efe5
- evidence_id: source-20
  kind: primary_source
  reference: doi:10.1128/jb.177.8.2002-2007.1995
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC176842/
  accessed_at: '2026-12-12T02:47:58.509820Z'
  support: supports
  summary: Native PMC bibliographic article page with complete author abstract and
    references, without native full-text body.
  snapshot_sha256: d2281af6e2e1aebc7331303a358d5e3ac16dca795ce125429eaf0daf2f286ae2
- evidence_id: source-21
  kind: primary_source
  reference: source:asm:jb-177-2002-1995-web-pdf-extraction
  locator: https://journals.asm.org/doi/pdf/10.1128/jb.177.8.2002-2007.1995
  accessed_at: '2026-12-12T02:47:58.509820Z'
  support: supports
  summary: Local preservation JSON containing unmodified web-tool line extractions
    from the primary publisher PDF. Main text and figure captions were read; no native
    PDF bytes or figure pixels were acquired. Text with damaged micro symbols or superscripts
    is excluded from quantitative claims. Not a model-authored literature summary.
  snapshot_sha256: 54c844f65bb5624eec684143802a7d88df3c34aa05460125cf52a8e86a9c06f5
- evidence_id: source-22
  kind: primary_source
  reference: doi:10.4014/jmb.2210.10037
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9843812/fullTextXML
  accessed_at: '2026-12-12T03:15:33.446785Z'
  support: supports
  summary: Complete native main-text sections, seven figure captions and three table
    texts read. Figure pixels, supplement and raw data were not acquired or inspected;
    cited earlier studies were not newly verified.
  snapshot_sha256: cba5edd372681424c8d07a74240169c3ebd714670ff106702d148909314525da
- evidence_id: source-23
  kind: database
  reference: source:uniprot:P37306-json
  locator: https://rest.uniprot.org/uniprotkb/P37306.json
  accessed_at: '2026-12-12T03:28:29.403953Z'
  support: context_only
  summary: Reviewed 297-residue E. coli K12 AllK/YbcF reference, entry 163/sequence
    2, b0521/JW0510 and UP000000625. The native entry explicitly links Kim PMID36384810
    and its MG1655 background. The purified primary construct carries an N-terminal
    six-His tag; no complete historical construct alignment is asserted. Native annotation
    separates direct carbamate/ATP chemistry from the net reaction including spontaneous
    hydrolysis. Its direct-reaction evidence is curator inference ECO:0000305; ATP-forming
    primary assays and formal chemistry are assessed separately. An automated arginine-process
    annotation does not override the paper’s explicit allantoin-pathway scope. The
    older C-terminal sequence conflict at positions 279–297 remains unresolved. The
    database’s temperature optimum wording reflects only the tested 28-versus-37-degree
    comparison and is not adopted as a global enzyme optimum. Other cited papers are
    not newly verified.
  snapshot_sha256: 527e4603d6980e31b7104b7dda97bebd271e4a218acba464989426c31e1cae7e
- evidence_id: source-24
  kind: database
  reference: source:ols:GO0008804-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008804
  accessed_at: '2026-12-12T03:40:14.093403Z'
  support: context_only
  summary: Active carbamate-kinase molecular function. The native definition is the
    net reaction including carbamate hydrolysis and is written in the ATP-consuming
    direction. Kim and the separately checked UniProt direct reaction support the
    selected ATP-forming transfer to carbamate. This identifier does not identify
    a protein family, require an arginine pathway or independently establish the direction
    and measured products of an assay.
  snapshot_sha256: e8620ded7194cc1f71e6baa0c239c56e5e9f03c84deabd66f6601dc2827d3c12
- evidence_id: source-25
  kind: database
  reference: source:ols:CHEBI58228-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58228
  accessed_at: '2026-12-12T03:42:30.296716Z'
  support: context_only
  summary: Active molecular ion with checked formula and charge for a formal direct
    ATP-forming transfer. The selected canonical protonation state does not identify
    the complete magnesium-bound assay species. The assigned carbamate coproduct is
    not a separately measured product in Kim; spontaneous hydrolysis remains outside
    this direct kinase reaction.
  snapshot_sha256: 18aa2f5de39987926c7ae1df49e8371eb41a693556d65683e6a7608bae7bb4e7
- evidence_id: source-26
  kind: database
  reference: source:ols:CHEBI13941-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A13941
  accessed_at: '2026-12-12T03:42:30.297917Z'
  support: context_only
  summary: Active molecular ion with checked formula and charge for a formal direct
    ATP-forming transfer. The selected canonical protonation state does not identify
    the complete magnesium-bound assay species. The assigned carbamate coproduct is
    not a separately measured product in Kim; spontaneous hydrolysis remains outside
    this direct kinase reaction.
  snapshot_sha256: 3c8d1f4f9eb50b3bcb3ff8569d1fba24513a4e8263757a8dc2f1883741c6108a
- evidence_id: source-27
  kind: database
  reference: source:interpro:IPR003964-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR003964/
  accessed_at: '2026-12-12T03:45:19.964760Z'
  support: context_only
  summary: Native carbamate-kinase family identity, with current P37306 membership
    independently confirmed in its UniProt cross-references. This supports a taxon-agnostic
    carbamate-kinase family node, with the ATP-forming direction and allantoin-associated
    example restricted by Kim primary evidence. The entry description emphasizes arginine
    degradation and summarizes a net reaction; neither its arginine-process annotation
    nor its downstream product wording overrides the selected primary allantoin context
    and direct carbamate product. No family-wide reaction direction, complete pathway,
    exact historical construct sequence or separate verification of the cited structural
    literature is asserted.
  snapshot_sha256: 94566e1a39708d2add7058f671492183162520f5e45d11f1edacbeb1847a5c4a
- evidence_id: source-28
  kind: database
  reference: source:ols:GO0008776-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776
  accessed_at: '2026-12-12T03:54:45.454815Z'
  support: context_only
  summary: Active acetate-kinase molecular function, distinct from an AckA protein
    identity. Its canonical definition is written in the ATP-consuming direction;
    experimental evidence must establish the selected ATP-forming direction. No catalytic
    activity or ATP flux follows solely from this term.
  snapshot_sha256: 5b76d72ed893ecbf97a79f2f4ba3f01381fab380d81827bfc34582e423af2e79
- evidence_id: source-29
  kind: database
  reference: source:ols:CHEBI22191-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A22191
  accessed_at: '2026-12-12T03:54:45.454815Z'
  support: context_only
  summary: Active acetyl phosphate(2-) reference chemical, formula C2H3O5P and charge
    -2. Supports formal atom/charge balance; does not establish exact intracellular
    protonation, metal binding, concentration or ATP turnover.
  snapshot_sha256: 5721c531ea36977f69f5a409d59b6dec1a08a26e1aafa0816532916b31f5b75b
- evidence_id: source-30
  kind: database
  reference: source:ols:CHEBI30089-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089
  accessed_at: '2026-12-12T03:54:45.454815Z'
  support: context_only
  summary: Active acetate reference chemical, formula C2H3O2 and charge -1. Supports
    formal atom/charge balance; does not establish exact intracellular protonation,
    metal binding, concentration or ATP turnover.
  snapshot_sha256: c746bb01aa92fe3e7dec17634cd63447c02d30c64dcbee8968d1b0fd225cc37a
- evidence_id: source-31
  kind: database
  reference: source:interpro:IPR004372-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004372/
  accessed_at: '2026-12-12T03:54:45.454815Z'
  support: context_only
  summary: The native family includes acetate and propionate kinases and is broader
    than an acetate-specific functional protein node. It cannot alone establish AckA
    specificity or an exact organism/experimental construct. Retain this as a boundary
    check; no exact protein-family equivalence is imposed.
  snapshot_sha256: 07aac36a8dde34a0bd2fbad3c469917d09071c023886eba99387bef162441591
- evidence_id: source-32
  kind: primary_source
  reference: doi:10.3389/fmicb.2020.00233
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML
  accessed_at: '2026-12-12T03:54:45.454815Z'
  support: supports
  summary: 'Selected SLP reuse of a previously assessed complete primary XML: MG1655
    genetic perturbations, culture products, ATP pools and reported complementation.
    Current rereading covers pertinent Methods/Results, Tables1–3 and Discussion;
    no purified AckA assay, ATP flux or exact current construct equality is established.
    Figure pixels, supplementary rescue table and raw data remain unassessed.'
  snapshot_sha256: c3e4ee9d44393214db5b1beeea15e2c5c91205a04ab7ee59f25b86d72564d954
- evidence_id: source-33
  kind: primary_source
  reference: doi:10.1128/aem.67.5.2176-2182.2001
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC92852/
  accessed_at: '2026-12-12T05:18:41.529445Z'
  support: supports
  summary: 'ATP-consuming polymer biosynthesis: native original main text, all four
    table texts and figure captions reread; no new figure pixels or raw data inspection.'
  snapshot_sha256: 7cf7d866685cf34e6a81ae4b2d7d21b99a3fe521b1c14d9bf72362b5ae66a167
- evidence_id: source-34
  kind: database
  reference: source:uniprot:P56947-json
  locator: https://rest.uniprot.org/uniprotkb/P56947.json
  accessed_at: '2026-12-12T05:18:41.529445Z'
  support: context_only
  summary: Native retained identity independently reread for a bounded polymer-synthesis
    example; reference identity does not establish historical construct equality or
    physiology.
  snapshot_sha256: 3de9a0745e0c95fdc4603e9758358b3eb06caffa82e95e4c1ccc3e2456ef28c7
- evidence_id: source-35
  kind: database
  reference: source:interpro:IPR011810-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011810/
  accessed_at: '2026-12-12T05:18:41.529445Z'
  support: context_only
  summary: Native retained identity independently reread for a bounded polymer-synthesis
    example; reference identity does not establish historical construct equality or
    physiology.
  snapshot_sha256: b5da07c087f5522facfffc07f9caee53789ad1c22f4602a083046eaa28785f66
- evidence_id: source-36
  kind: database
  reference: source:chebi:65318-html
  locator: https://www.ebi.ac.uk/chebi/CHEBI:65318
  accessed_at: '2026-12-12T05:18:41.529445Z'
  support: context_only
  summary: Native retained identity independently reread for a bounded polymer-synthesis
    example; reference identity does not establish historical construct equality or
    physiology.
  snapshot_sha256: 2cb61d9ede482e7308bafc28505051b3d2447e99212bb1d5d7c9073445de8ddc
- evidence_id: source-37
  kind: primary_source
  reference: doi:10.1126/science.1238842
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A23989955+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T05:21:39.616538Z'
  support: context_only
  summary: 'Correction context only: native bibliographic metadata and complete author
    abstract establish that the old definition DOI is a villification study, not metabolic
    mechanism evidence.'
  snapshot_sha256: 07ea1cfb50c5256c091e401b46e507355e23495baf4d2de6a46172e6f9a30c85
- evidence_id: source-38
  kind: database
  reference: source:ols:GO0008152-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008152
  accessed_at: '2026-12-12T05:24:14.105860Z'
  support: context_only
  summary: Native GO identifier, active defining-ontology status, biological-process
    namespace, both description entries, alternative IDs and annotations read. Distinguish
    broad chemical-transforming scope from single interactions, growth and specific
    microbial mechanisms.
  snapshot_sha256: e7c1aaf9e3404d64f443aa65e2e649f60c15c8191cd592a9d0ea28f279813151
- evidence_id: source-39
  kind: database
  reference: source:ols:CHEBI17053-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17053
  accessed_at: '2026-12-12T05:34:27.495021Z'
  support: context_only
  summary: Native active ChEBI identity, L stereochemistry, neutral reference formula/charge,
    isomeric InChI/SMILES and alternate IDs read. These references identify supplied
    amino acids, not isotope-labelled tracer species, unique assay protonation or
    a balanced complete polymer reaction. Cross-referenced publications and commercial
    products were not inspected.
  snapshot_sha256: aba5e6c4d36fd68d120368dae1d9d7ffe3dfb5ffe7413f1c3e4bc1df70e4834c
- evidence_id: source-40
  kind: database
  reference: source:ols:CHEBI16467-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16467
  accessed_at: '2026-12-12T05:34:27.495021Z'
  support: context_only
  summary: Native active ChEBI identity, L stereochemistry, neutral reference formula/charge,
    isomeric InChI/SMILES and alternate IDs read. These references identify supplied
    amino acids, not isotope-labelled tracer species, unique assay protonation or
    a balanced complete polymer reaction. Cross-referenced publications and commercial
    products were not inspected.
  snapshot_sha256: f445491cac2c5780139757729fa353fc8511f949f3dd09d6eece77da0df05a29
- evidence_id: source-41
  kind: database
  reference: source:europepmc:metabolism-annual-citation-search-json
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A%2210.1146%2Fannurev.biochem.71.110601.135503%22&format=json&resultType=core&pageSize=10
  accessed_at: '2026-12-12T05:37:43.959654Z'
  support: context_only
  summary: Bounded exact-DOI resolution result; zero results do not prove global nonexistence.
  snapshot_sha256: 5cb99c2747cf47dd19aeb4edc2bfd4d6d96308791c087e8dfce84b1504ae4a2c
assessments:
- assessment_id: definition
  area: identity
  topic: Chemical transformation rather than obligatory growth
  outcome: supported
  summary: GO:0008152 supports cellular chemical transformations encompassing catabolism
    and biosynthesis. Native metadata and complete author abstract identify the previous
    Science DOI as villification research. The Annual Review DOI remains unresolved
    after an exact zero-hit query, not proven nonexistent. Concept identity and hierarchy
    are retained while definition provenance is repaired.
  target_ids:
  - METPO:1000060
  evidence_ids:
  - source-38
  - source-37
  - source-41
- assessment_id: respiratory-example
  area: graph
  topic: Bounded membrane ATP formation
  outcome: supported
  summary: The represented bo3/F1Fo branch combines primary coupling evidence with
    independently checked protein/function and ATP-process identities. Meyrat and
    Deutschmann are separate preparations; Sobti reverse hydrolysis is structural/function
    context. Artificial donors, ATP-detection limits, assigned coproducts and non-universal
    coupling remain explicit.
  target_ids:
  - METPO:1000060
  evidence_ids:
  - source-2
  - source-3
  - source-1
  - source-6
  - source-7
  - source-16
- assessment_id: kinase-examples
  area: graph
  topic: Direct transfer and ATP-pool distinctions
  outcome: supported
  summary: Archaeal extract ATP formation, purified tagged YbcF chemistry and gene-deletion
    ATP pools support distinct bounded assertions. Bock publisher-rendered text is
    distinct from native abstract and an unavailable original PDF. Direct carbamate
    formation excludes its later spontaneous conversion; the allantoin experiment
    does not establish growth necessity or an arginine pathway.
  target_ids:
  - METPO:1000060
  evidence_ids:
  - source-20
  - source-21
  - source-22
  - source-32
  - source-28
  - source-24
- assessment_id: biosynthesis
  area: graph
  topic: ATP consumption and polymer elongation
  outcome: supported
  summary: Purified donor CphA expressed in TOP10 incorporates amino acids into polymer
    and yields measured ADP. Added detector enzymes and cofactors are not native synthesis
    components. Primer-free residual activity, separate incorporation runs and assay-specific
    ADP ratios prevent absolute primer dependence or a complete balanced polymer equation.
    Polymer is distinct from a granule or growth benefit.
  target_ids:
  - METPO:1000060
  evidence_ids:
  - source-33
  - source-35
  - source-36
- assessment_id: chemical-roles
  area: grounding
  topic: Reference forms and shared macromolecular class
  outcome: supported
  summary: Native L-aspartic-acid and L-arginine identities establish substrate stereochemistry
    without assigning exact assay protonation. The corrected graph uses one cyanophycin-class
    node with separate input and output roles; it does not equate molecular populations
    or chain states. The initial duplicate-grounding audit remains retained.
  target_ids:
  - METPO:1000060
  evidence_ids:
  - source-33
  - source-39
  - source-40
  - source-36
- assessment_id: protein-taxa
  area: provenance
  topic: Reference identity, experimental host and donor
  outcome: supported
  summary: Current P0ABB4, P0A6A3, P37306 and P56947 verify distinct protein references,
    not exact tagged constructs or shared preparations. PCC6308 donor identity differs
    from the TOP10 host; exact taxon-ID matches in coverage output do not independently
    authenticate experimental stock. Canonical examples retain those boundaries.
  target_ids:
  - METPO:1000060
  evidence_ids:
  - source-2
  - source-22
  - source-32
  - source-33
  - source-4
  - source-19
  - source-23
  - source-34
- assessment_id: scope
  area: graph
  topic: Representative branches and pathway context
  outcome: supported
  summary: Respiratory ATP formation, direct transfers and polymer synthesis are separate
    examples under the broad chemical-transformation concept. Generic uptake, reducing-power,
    carbon-allocation and growth assertions are outside this bounded replacement without
    an absence claim. Pinned kinase links retain their organism-specific component
    chemistry and do not equate complete pathways.
  target_ids:
  - METPO:1000060
  evidence_ids:
  - source-38
  - source-2
  - source-20
  - source-22
  - source-33
- assessment_id: provenance-products
  area: provenance
  topic: Native sources, exact-source checks and publication limits
  outcome: supported
  summary: Forty selected source objects plus the DOI-query response retain checked
    originals, local immutable records and pending receipts. Forty-six excerpts match
    retained representations. Guarded writing, both histories, maintained regeneration
    and exact-commit QC support the change; successful Drive sharing and independent
    sign-off are not claimed.
  target_ids:
  - METPO:1000060
  evidence_ids:
  - source-2
  - source-3
  - source-20
  - source-21
  - source-22
  - source-32
  - source-33
  - source-37
  - source-41
findings: []
actions: []
links:
- research/metabolism-causal-research-2026-12-12.md
- research/metabolism-causal-sources-2026-12-12.json
- history/records/metabolism/2026-12-12T061610Z-codex-5cbbc4.yaml
- history/records/metabolism/2026-12-12T063459Z-codex-097834.yaml
limitations:
- Meyrat engineered inverted membranes, Deutschmann reconstituted vesicles, Sobti
  structural/hydrolysis material and the mixed-species Soom reconstitution are separate
  preparations. No complete historical construct alignment or common experimental
  stock is asserted.
- The published Soom main article and supplement were previously read in this session,
  including rendered pages. This target reuses that assessment with targeted rereading;
  it is not a second complete pixel audit. Its theoretical ATP/H2 yield is not a measured
  cellular yield.
- ATP luminescence directly measures ATP formation with source-specific controls.
  Water and quinone are assigned chemical products, not independently quantified outputs
  in those ATP assays. Luciferase oxygen dependence is not a direct oxidase oxygen-consumption
  assay.
- Reference ATP chemistry balances atoms and charge. Chemical hydron uptake is separate
  from transmembrane proton transport, Mg binding, isotope-specific proton identity
  and an experimentally measured proton/ATP ratio.
- Q1/DTT is an artificial donor system. NDH-2 is not complex I; the experimental FRD
  direction does not establish a universal succinate-dehydrogenase role. Zeta potential
  describes surface charge, not membrane potential.
- Archaeal crude-extract ATP formation, E. coli gene-deletion ATP pools and purified
  tagged YbcF ATP formation are distinct experiments. They do not establish one common
  strain, exact historical constructs or a complete cellular energy balance.
- The Bock source comprises a native author abstract and a separate publisher-rendered
  PDF text extraction. Native PDF bytes and figure pixels were unavailable. Whole-cell
  products and ATP measurements remain separate from the coupled extract assay.
- Schutze is a checked same-session source reuse with targeted rereading. Its genetic
  ATP-pool observations are not a measurement of purified AckA turnover or cellular
  ATP flux; supplementary rescue data and figure pixels are not newly assessed.
- Kim used N-terminally His-tagged YbcF and a 60-minute endpoint ATP assay. Reported
  kinetic estimates are not newly verified initial rates or a global temperature optimum.
  Crude lysates have substantial background.
- Carbamate is the assigned direct coproduct, not a separately quantified assay output.
  Downstream spontaneous hydrolysis explains the net GO definition but is excluded
  from the direct kinase transfer. Canonical charged forms do not establish exact
  assay metal binding or protonation.
- The YbcF study uses an allantoin context. Its glycerol/DMSO-containing anaerobic
  cultures do not show that YbcF is required for degradation or growth, and do not
  establish universal anaerobic dependence of SLP.
- Current P0A6A3 and P37306 reference identities are source-compatible examples, not
  complete tagged-construct alignments. Older native sequence-conflict annotations
  remain unresolved.
- InterPro:IPR003964 identifies the carbamate-kinase family and includes the current
  YbcF reference. Its arginine annotation does not assign an arginine pathway to the
  primary allantoin example. The broader acetate/propionate kinase family is not used
  as an exact acetate-kinase protein identity.
- Pinned PathwayMech routes provide component chemistry in their stated organisms.
  The links do not imply identity to experimental stocks, complete pathways or transport
  into the linked organisms.
- Meyrat, Deutschmann and Sobti main text and captions retain earlier inspection limits;
  figure pixels, unread supplements and raw measurements were not newly authenticated.
  Bock native abstract and publisher-rendered text are distinct from an unavailable
  original PDF.
- Aboulmagd main text, Tables 1-4 and figure captions were reread. No new figure-pixel
  or raw-data assessment was made. Donor PCC6308 CphA is distinct from the TOP10 expression
  host and exact historical construct identity remains unresolved.
- A single cyanophycin chemical-class node carries separate primer-input and elongated-product-output
  edges. Molecular populations and chain lengths are not equated. A complete balanced
  polymer reaction and universal first-seed mechanism are not established.
- GO:0008152 supplies definition authority. The old Science DOI is retracted after
  native metadata and author-abstract verification of its villification subject. The
  Annual Review DOI remains unresolved after bounded negative lookup; no replacement
  citation is inferred.
- The three examples are separate preparations and do not exhaust metabolism, form
  one serial pathway, require growth, or establish complete cellular flux and energy
  balances. Exact taxon-ID coverage matches do not authenticate stock or experiment
  identity.
- Forty source objects and one separately retained DOI-query response have verified
  local records with publication pending. Original retrieval provenance is retained;
  existing-library water has unknown provider retrieval time. Failed remote retrieval
  does not prove absence or successful sharing.
- An initial private candidate duplicated the cyanophycin chemical-class grounding.
  Its failed audit is retained; the revised candidate merges the duplicate and rechecks
  the complete record. The scientific input/output distinction remains in the two
  edges.
- The review is author self-review without independent or human scientific sign-off.
  No paid research, delegation or upstream METPO edit was performed.
- The initial exact-source QC failed on a malformed bare definition discussion anchor.
  A separate guarded correction removed it, preserving the three graph anchors and
  all scientific content; regeneration and full QC subsequently passed at the reviewed
  source commit. The failed run remains retained in private provenance and the public
  correction manifest.
tags:
- microbiology
- metabolism
- biosynthesis
- primary-evidence
- citation-correction
```
