# Respiration: distinct oxygen and nitric-oxide energy-conservation examples

- Review: 20261212T061111Z-respiration-separate-energy-branches
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T04:53:00Z
- Finished UTC: 2026-12-12T06:11:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate the representative bo3/F1Fo oxygen branch from Paracoccus NO-linked membrane energy conservation, clarify the parent definition, and retain preparation, assay, genotype and stoichiometric limits.

## Scope And Provenance

Two graphs with twenty-eight nodes and thirty edges; clarified definition; two protein-component references; four added evidence entries; two bounded canonical examples replacing three generic/contextual examples; an OPEN discussion; histories and affected products.

Selection: Existing microbial respiration parent with thirty-four selected objects: thirty-three checked source reuses and one bounded native review abstract. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ac746d11c5fab4315dec34c3bf70e2e78735450e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000800 | data/traits/metabolism/respiration.yaml | maintained | respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000800 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000800 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1000800 | All declared public inputs, including pinned ontology and proposal context, match exact committed blobs. |
| derived-products | passed | True | METPO:1000800 | Both rendered graphs, search entry and generated definition summaries equal the record. Other pages change only corpus timestamps; unrelated protein-use metadata is preserved. |
| source-canary | passed | True | METPO:1000800 | Thirty-eight selected excerpt occurrences match native XML, HTML, PDF-extracted text or JSON after case-sensitive Unicode/whitespace normalization, within 25 quoted words per paper. Graph, predicate, snippet and protein-coverage checks pass. |
| native-identities | passed | True | METPO:1000800 | Complexes, functions, processes, chemicals and current protein references were independently checked. Oxygen ATP reference chemistry balances atoms and charge; the NO membrane-system summary is explicitly not a balanced single-enzyme reaction. |
| focused-uniprot | passed | True | METPO:1000800 | The two component uses, P0ABB4 and Q51705, pass with zero findings; historical preparations remain distinct from current reference identities. |

## Scientific And Domain Assessments

### Whole-chain energy conservation

identity: supported. Targets: METPO:1000800.

The Simon review abstract supports membrane redox coupling to an electrochemical ion gradient, usually involving protons. Its electrogenic, electroneutral and PMF-consuming distinctions prevent assigning proton pumping to every terminal enzyme. The revised definition preserves identity, hierarchy and the existing citation, and excludes direct substrate-level phosphorylation or light-driven ATP synthesis. Full review text is not claimed as inspected.

### Bounded oxygen-dependent ATP formation

graph: supported. Targets: METPO:1000800.

Meyrat engineered membranes with calibrated ATP, cyanide and CCCP controls support the bo3/F1Fo branch; Deutschmann supplies separate reconstituted-vesicle evidence. Native GO distinguishes oxidase complex, activity and assigned oxygen/water chemistry. Artificial Q1/DTT, distinct NDH-2 and FRD routes, and surface-charge/occupancy limits are retained.

### NO reduction and membrane-system ATP conservation

graph: supported. Targets: METPO:1000800.

Carr original PDF and reread Table2 page support NADH/NO-linked ATP formation in NCIB8944 vesicles, with uncoupler and myxothiazol controls. Glucose-6-phosphate trapping and coupled NADPH detection use added assay reagents. Two representative runs from one preparation and a separate nitrate comparator do not establish universal ATP yield. The complete coupled membrane system conserves energy; terminal Nor alone is not assigned proton pumping or ATP synthesis.

### Separate cellular nitrogen-oxide phenotypes

graph: supported. Targets: METPO:1000800.

Bergaust Nor/NosZ-associated gas and insertion phenotypes support separate terminal substrate/product links with DSM413/Pd1222 backgrounds distinguished. NosZ insertion polarity and complementation remain unresolved. Q51705 reference identity and earlier mature-chain comparison do not authenticate complete historical stocks or precursor sequences; Nor/NosZ retain reviewed label-only identities.

### Reference chemistry and process-level summaries

grounding: supported. Targets: METPO:1000800.

The oxygen ATP reaction balances ADP(3-), hydrogenphosphate, hydron, ATP(4-) and water. Chemical proton uptake is separate from vectorial transport and fixed stoichiometry; ATP is detected while water/quinone are assigned. The NADH/NO pathway lists selected inputs and products without claiming a complete single-enzyme atom balance. Native identity is independent of physiological reaction direction or assay speciation.

### Canonical preparations and current components

provenance: supported. Targets: METPO:1000800.

The canonical examples now cite direct Meyrat E. coli and Carr Paracoccus membrane evidence. The Sobti-only K12 example was removed because structural/reverse hydrolysis evidence does not itself measure respiratory ATP synthesis. P0ABB4 and Q51705 are component references, not complete enzyme systems or exact stocks. Alternative complex-I, nitrate, sodium and oxidase branches remain outside the selected examples rather than being asserted absent; PMF remains a proposal placeholder.

### Native sources and exact-source validation

provenance: supported. Targets: METPO:1000800.

Thirty-four retained originals, local immutable records and pending receipts support truthful source reuse and one new abstract. Thirty-eight excerpts match actual native representations. Earlier full/partial inspection and current targeted rereading remain distinct; unread source components, unknown water retrieval time and packaging limits remain explicit. Guarded writing, histories, maintained regeneration and exact-source QC accompany author self-review. Successful Drive publication and independent sign-off are not claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1016/s0005-2728(98)00092-9; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9757081%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json | context_only | Complete native author abstract and bibliographic identity read. No native Methods, Results, figure pixels, full purification protocol, strain designation or deposited sequence/construct was available from the selected routes. The abstract supports purification of two- and four-subunit P. denitrificans oxidase forms and detergent-sensitive kinetic comparisons, not exact P08306 correspondence, a measured proton-pumping stoichiometry or a causal effect of losing subunits III/IV. |
| source-2 | doi:10.7554/elife.21598; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5214741/fullTextXML | supports | Complete native main text, author abstract and digest, and all main-body figure/video captions including embedded figure-supplement captions were read (86 extracted blocks). Figure pixels, video frames, deposited maps/models, source-data attachments and earlier cited methods were not independently inspected. The source supports an engineered E. coli F-ATPase complex, structural autoinhibition and ATP-hydrolysis-driven coupling, not a direct ATP-synthesis assay or exact identity to an unmodified current beta-subunit sequence. |
| source-3 | doi:10.1038/s41598-019-38564-0; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6395684/fullTextXML | supports | Complete native author abstract and main article text, including Methods, Results, Discussion and four embedded figure captions, were read in 52 extracted blocks. Figure pixels, supplementary figures/table, raw measurements and earlier cited purification/reconstitution protocols were not inspected. Baseline ATP-synthesis assays and the ATP-alpha-S perturbation experiments remain distinct, as do inverted membranes, purified-enzyme hydrolysis and proteoliposomes. |
| source-4 | doi:10.1021/acssynbio.4c00487; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11669383/fullTextXML | supports | Complete native author abstract, main Results/Discussion, Methods and all four main figure captions were read in 71 blocks. Figure pixels, supplementary files, raw measurements, deposited structures and earlier cited protocols were not inspected. The study supports engineered reconstituted ATP formation and separately measured lipid-dependent enzyme activity and orientation, not a complete natural respiratory chain or a fixed proton/ATP ratio. |
| source-5 | source:uniprot:P0ABB4-json; https://rest.uniprot.org/uniprotkb/P0ABB4.json | context_only | Native current reference identity and component role; selected fields read with explicit paper-specific construct and assay boundaries. No exact historical construct alignment or independent structure inspection. |
| source-6 | source:uniprot:P08306-json; https://rest.uniprot.org/uniprotkb/P08306.json | context_only | Native current reference identity and component role; selected fields read with explicit paper-specific construct and assay boundaries. No exact historical construct alignment or independent structure inspection. |
| source-7 | source:ols:GO0045259-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-8 | source:ols:GO0004129-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004129 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-9 | source:ols:GO0045277-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045277 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-10 | source:ols:GO0009319-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009319 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-11 | source:ols:GO0009486-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009486 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-12 | source:ols:CHEBI24636-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A24636 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-13 | source:ols:GO0006119-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006119 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-14 | source:ols:NCBITaxon562-json; https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms?obo_id=NCBITaxon%3A562 | context_only | Native NCBITaxon species identity through OLS: scientific name, exact E. coli synonym, rank metadata, alternative IDs and defining-ontology status read. No descendant-stock or phenotype inference. |
| source-15 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616 | context_only | Native OLS chemical identity, definition, formula and charge reread for respiratory chemistry. This reference form does not establish exact magnesium binding, protonation in the assay, turnover rate, chemical-product measurement or in vivo flux. |
| source-16 | source:ols:CHEBI456216-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456216 | context_only | Native OLS chemical identity, definition, formula and charge reread for respiratory chemistry. This reference form does not establish exact magnesium binding, protonation in the assay, turnover rate, chemical-product measurement or in vivo flux. |
| source-17 | source:ols:CHEBI43474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A43474 | context_only | Native OLS chemical identity, definition, formula and charge reread for respiratory chemistry. This reference form does not establish exact magnesium binding, protonation in the assay, turnover rate, chemical-product measurement or in vivo flux. |
| source-18 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379 | context_only | Native OLS chemical identity, definition, formula and charge reread for respiratory chemistry. This reference form does not establish exact magnesium binding, protonation in the assay, turnover rate, chemical-product measurement or in vivo flux. |
| source-19 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Retained native ChEBI water entry read in full, with H2O, zero charge and matching InChI. Original provider retrieval time is unavailable in the selected registration; its library import time is kept separate. No current release upgrade, independently measured water product or exact assay speciation is inferred. |
| source-20 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378 | context_only | Native active hydron identity, general hydrogen-nucleus definition, H formula, +1 charge, InChI and synonym metadata read. Isotope identity is not imposed on the biochemical assay. |
| source-21 | source:ols:GO0015986-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015986 | context_only | Active biological process, not a protein complex or molecular function. Reused original and library bytes are checked again for the respiratory cohort. The ontology wording alone does not establish direction or magnitude of proton flux, ATP-per-proton stoichiometry, a pumping terminal oxidase or the activity of a current protein sequence. The separately assessed Soom liposome experiment supplies conditional energy-coupling evidence. |
| source-22 | doi:10.1073/pnas.2506353122; https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/PMC12318194.1.pdf | context_only | All nine native pages and complete published text inspected, including all three figures, Table1, Methods and references. Mixed-species reconstitution and theoretical native ATP yield are distinct; preprint is unselected. |
| source-23 | source:pmc:hydrogen-soom2025-supplement-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/pnas.2506353122.sapp.pdf | context_only | Complete supplementary text, Notes1–3 and references inspected; native title page, TableS1 and all six supplementary figures visually inspected. Native maintenance estimates depend on biomass/ATP calculations; reconstitution controls and noncovalent HisTag/trisNTA orientation method are distinguished. |
| source-24 | doi:10.1099/mic.0.054148-0; https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/ | supports | Complete main scientific text, Tables1–3 and Figures1–2 including pixels assessed. DSM413 wild-type differs from Pd1222-derived insertion-mutant backgrounds; complementation and insertion polarity are unassessed. Headspace gases support complete reduction and module-deficiency phenotypes under the stated oxygen-depletion assay. Growth rates are inferred from gas flux. FnrP/Nnr activity phenotypes do not establish direct promoter binding. Initial added-N2O quantities conflict internally; no exact dose adopted. Supplements unassessed. |
| source-25 | source:uniprot:Q51705-json; https://rest.uniprot.org/uniprotkb/Q51705.json | context_only | Reviewed PE1 NosZ reference,entry136/sequence1,taxon266,652aa precursor and mature58–652. Native citations distinguish stocks NL1B8944,Pd1222 and1657. PDB1FWX reference matches the current mature sequence; deposited polymer differs at precursor60G/A and358A/V. These differences are not labeled engineered mutations. Database identity is not stock authentication or direct assay evidence. |
| source-26 | source:ols:GO0050304-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050304 | context_only | Native active nitrous-oxide reductase activity identity. The ontology writes a reversible reaction in the opposite orientation to denitrification; biological direction must come from experiments. This identifies a function, not NosZ protein sequence or taxon. |
| source-27 | source:ols:CHEBI17045-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17045 | context_only | Native active dinitrogen-oxide identity for the N2O intermediate; formula and ontology label checked. This chemical identity alone does not demonstrate reaction direction. |
| source-28 | source:pdb:1FWX-mmcif; https://files.rcsb.org/download/1FWX.cif | context_only | Native X-ray1.60A deposition; Q51705 mature reference matches, deposited polymer has two declared sequence differences. Native citation linkage to DOI10.1042/BJ20020782 checked despite apparent volume typo69 versus369. No full Haltia article, raw diffraction, independent refinement or cross-stock equivalence is claimed. |
| source-29 | source:traitmech:denitrification-main-assets-20261211; https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/ | context_only | Task-created ZIP of unchanged native Bergaust Figures1–2 and Olaya-Abril Figure6, all visually assessed. Distinct gas scales, mutant phenotypes and Nar methyl-viologen versus Nap/Nas nitrite readouts retained. Not a publisher supplement or raw-data archive. |
| source-30 | doi:10.1111/j.1432-1033.1989.tb14601.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1989.tb14601.x | supports | Complete10-page main paper text and Tables1–2 assessed; PDF4–7/printed686–689 pixels cover Figures1–6. NCIB8944 is grown with succinate/nitrate. Purified periplasmic cd1 with c550 and artificial reductants produces NO; separate membrane vesicles reduce NO to N2O within the printed15% stoichiometric tolerance, established by calibrated electrodes and acetylene-sensitive whole-cell consumption. NO-trapping controls support a freely diffusible intermediate in this system. Membrane nitrate activity also measures nitrite colorimetrically. Table2 uses one vesicle preparation; no isolated Nor proton-pump claim or complete stock authentication. Figure7–9 pixels and raw traces unassessed. Licensed Wiley original remains private. |
| source-31 | source:ols4:CHEBI-16480-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16480 | context_only | Reused active native CHEBI:16480 identity. Grounding is separate from reaction direction, donor identity and physiological evidence. |
| source-32 | source:ols4:CHEBI-17997-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17997 | context_only | Reused active native CHEBI:17997 identity. Grounding is separate from reaction direction, donor identity and physiological evidence. |
| source-33 | source:ols:CHEBI57945-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945 | context_only | Active native NADH(2-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-34 | doi:10.1016/j.bbabio.2008.09.008; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18930017+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | context_only | Complete native author abstract and publication metadata read. Conceptual review context only; full article, figures, references and underlying experiments were not inspected. |

## Limits And Additional Notes

- Meyrat engineered inverted membranes, Deutschmann reconstituted vesicles, Sobti structural/hydrolysis material and the mixed-species Soom reconstitution are separate preparations. No complete historical construct alignment or common experimental stock is asserted.
- Meyrat, Sobti and Deutschmann native main text and captions were read. Their figure pixels, unread supplementary files, raw measurements and cited older preparation protocols are not newly authenticated. Nicoletti is bounded native author-abstract evidence; publisher full-text requests failed.
- The published Soom main article and supplement were previously read in this session, including rendered pages. This target reuses that assessment with targeted rereading; it is not a second complete pixel audit. Its theoretical ATP/H2 yield is not a measured cellular yield.
- ATP luminescence directly measures ATP formation with source-specific controls. Water and quinone are assigned chemical products, not independently quantified outputs in those ATP assays. Luciferase oxygen dependence is not a direct oxidase oxygen-consumption assay.
- Reference ATP chemistry balances atoms and charge. Chemical hydron uptake is separate from transmembrane proton transport, Mg binding, isotope-specific proton identity and an experimentally measured proton/ATP ratio.
- Q1/DTT is an artificial donor system. NDH-2 is not complex I; the experimental FRD direction does not establish a universal succinate-dehydrogenase role. Zeta potential describes surface charge, not membrane potential.
- P0ABB4 is a current K12 beta-component reference. The species-level canonical example and strain-level reference deliberately differ in taxonomic resolution; the audit reports zero exact taxon matches. No bo3 subunit accession or complete tagged construct is inferred.
- The P08306 precursor and the two-/four-subunit Paracoccus abstract do not establish exact historical stocks or fit the thirteen-subunit native GO complex-IV definition exactly. These are bounded correction context, not newly authenticated whole-chain evidence.
- The local parent definition is supported by the existing Simon citation verified as a native author abstract, with complete review text and its underlying references unread. It concerns whole-chain electrochemical-ion-gradient conservation; individual respiratory reactions can be electroneutral or PMF-consuming. Upstream METPO remains unchanged.
- The historical 1997 overview evidence remains contextual, not newly authenticated. The two previous generic examples and the Sobti-only K12 phenotype example are replaced by two bounded direct-energy examples with explicit curation history.
- The oxygen and NO branches describe separate preparations and are not a universal chain, acceptor hierarchy, complete cellular flux model or fixed ATP yield. Species-level canonical matches do not authenticate experimental stocks.
- Thirty-four objects comprise thirty-three checked reuses and one newly acquired author abstract. Original acquisition provenance and water identity with unknown provider retrieval time remain preserved. Local records and pending receipts do not demonstrate successful Drive publication.
- The review is author self-review without independent or human scientific sign-off. No paid research or delegation was used.
- One vesicle preparation and representative runs do not support general ATP yields.
- The membrane pathway is not a stoichiometrically complete reaction and terminal Nor is not assigned its entire energy machinery.
- Different Paracoccus stocks, insertion genotypes and current NosZ reference sequence remain distinct.
- GO reverse reaction notation does not override primary biological direction.
- Carr1989 full main text and Tables1–2 were previously assessed; Figures1–6 pixels were previously assessed. This pass additionally inspected the entire Table2 page visually. Figures7–9 pixels and raw traces remain unassessed.
- Bergaust2012 complete main text, Tables1–3 and Figures1–2 pixels were previously assessed; this pass reread selected strain and gas-phenotype passages. Supplements and complementation remain unassessed.
- PDB1FWX and Q51705 retain the earlier mature-reference comparison and two deposited-polymer differences; no new alignment, full Haltia article or raw diffraction assessment is claimed.
- Other acceptors, donors, upstream reductases, regulation and complete energy/redox balances remain OPEN.
- The reused native-asset archive also contains an Olaya-Abril figure, which is not evidence for this final graph.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T061111Z-respiration-separate-energy-branches
kind: record
repository: culturebotai/TraitMech
title: 'Respiration: distinct oxygen and nitric-oxide energy-conservation examples'
started_at: '2026-12-12T04:53:00Z'
finished_at: '2026-12-12T06:11:11Z'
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
summary: Separate the representative bo3/F1Fo oxygen branch from Paracoccus NO-linked
  membrane energy conservation, clarify the parent definition, and retain preparation,
  assay, genotype and stoichiometric limits.
source:
  git_revision: ac746d11c5fab4315dec34c3bf70e2e78735450e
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
    sha256: 2c6bce7647c7484708713df4b849ab89757027377c7fc1432addc5ab462d30a6
    role: context
  - path: app/dashboard/priority.json
    sha256: b526a66920292895ccc082ef2c7fd8ab5df7f0f0f6040844cfc10a5942c8814f
    role: context
  - path: app/discussions/data.js
    sha256: cd19585005df2fcfd0ec2e233573d503122d285cf03b814616ae59a8e70f2072
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: e7fd45db3720209fac56f63f3e67a52c35b976bd50f1557e2016b2b748d82401
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/metabolism/anaerobic_respiration.yaml
    sha256: 3c97929df4d9214ae89022e50bd7e7b3f8058c9bbce9994fa3ee42277e1e9dbb
    role: context
  - path: data/traits/metabolism/respiration.yaml
    sha256: 469280df07d5148581ed1d62bb53bdea2479ce62713f642d0a8c794d576c5d4b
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
  - path: history/records/respiration/2026-12-12T054620Z-codex-0eca28.yaml
    sha256: b236bbfbb00789c2ebaa5f0ce25fbb461705a58201dd9b9201f85387e836d6e3
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 7de34448db6aec5c2412fec0818a9a2bbf631dcffedef1a56f309baf8a918ac0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 4cf0a0f67b301c9ab6c5dc1e1fb9cf40d3d6e6e4e254724594c2fdba806cf271
    role: context
  - path: pages/category/metabolism.html
    sha256: 318004956b51f71a34458651d8fc26dac4c5fe9f5e1ed76e64a3894ea35f7979
    role: context
  - path: pages/data/traits.json
    sha256: e8b2672db0de65c3c10edafe9c88d90c4eaa725879456184dd8a23e4af35cab1
    role: context
  - path: pages/traits/metabolism/respiration.html
    sha256: 079b2d3e898274569c25c6606ac05710b58021ade5dff3ec36277a3f6e0ed903
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: b443b2881e621fcdc9c5af83ba2666d6ff063c6f6d73554c60b2117a7a94554f
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: df4caeed877261481689b1e11c7504a54067583156c157e3b7edf6ab3ee7bfa1
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 420479ed8929d3259702d859771ec90febad06f79d8fc13c01781dee16c6c5c9
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 72fc805d994fff1f4985d75f53414a09ec3fa9da7b03dade35f0c8a7af93243b
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 44258a47c82985c0e8d75cbabad578a31bcf17d44d554dd50343e72af71108b3
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 1fe3ec9113eb5fa904a7017919b10e25b1e78fc7ed451de457754f6fc0b7da43
    role: context
  - path: research/anaerobic-causal-research-2026-12-12.md
    sha256: 2dadb92cb4ed7e4be87d01cea27a43045cd119d206ac9e7591df64bc924e5b23
    role: context
  - path: research/anaerobic-causal-sources-2026-12-12.json
    sha256: 02f61cb90985fb6e623c5b9980185e78f5bb55f2872ed671c957ffd8f3099997
    role: context
  - path: research/oxphos-causal-sources-2026-12-12.json
    sha256: 74f727546e7e07e6dc6e4c5ab89207739cf5eb3eee229939d1d90091a1930ee4
    role: context
  - path: research/respiration-causal-research-2026-12-12.md
    sha256: db5a26e6e006ba6fee506ea751c60a6b67bb2403153d10318912204209d39030
    role: context
  - path: research/respiration-causal-sources-2026-12-12.json
    sha256: ef1ea67fd2e881b26ce045060509c396bdb750c0a2791845baf1149846e0438c
    role: context
  - path: research/traits/metabolism/respiration-deep-research-falcon.md
    sha256: d7e48eecdfc2ed624424f1218c566f1c74921789aa13cf540372678d7ddcf57f
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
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
- target_id: METPO:1000800
  path: data/traits/metabolism/respiration.yaml
  label: respiration
  kind: maintained
  ownership_note: Authorized causal-mechanism curation through the guarded writer;
    representative aerobic and anaerobic experiments remain distinct and upstream
    ontology changes require separate ownership.
scope:
  description: Two graphs with twenty-eight nodes and thirty edges; clarified definition;
    two protein-component references; four added evidence entries; two bounded canonical
    examples replacing three generic/contextual examples; an OPEN discussion; histories
    and affected products.
  selection: 'Existing microbial respiration parent with thirty-four selected objects:
    thirty-three checked source reuses and one bounded native review abstract. No
    paid research or delegation.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000800
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Full Simon review and preserved historical 1997 overview evidence
    reason: Only the complete Simon author abstract is newly authenticated; the historical
      overview remains contextual.
  - target: Universal acceptor order, complete energy/redox balances, sodium-specific
      chains and exact constructs
    reason: The selected experiments are representative and retain explicit follow-up
      limits.
  - target: Upstream METPO and sibling records
    reason: Separate owners or separately curated targets; the local definition clarification
      does not mutate upstream ontology.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000800
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - METPO:1000800
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public inputs, including pinned ontology and proposal context,
    match exact committed blobs.
  target_ids:
  - METPO:1000800
  command: uv run --offline python .temp/causal-20261210/inspect_respiration_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Both rendered graphs, search entry and generated definition summaries equal
    the record. Other pages change only corpus timestamps; unrelated protein-use metadata
    is preserved.
  target_ids:
  - METPO:1000800
  command: uv run --offline python .temp/causal-20261210/verify_respiration_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Thirty-eight selected excerpt occurrences match native XML, HTML, PDF-extracted
    text or JSON after case-sensitive Unicode/whitespace normalization, within 25
    quoted words per paper. Graph, predicate, snippet and protein-coverage checks
    pass.
  target_ids:
  - METPO:1000800
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_respiration_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Complexes, functions, processes, chemicals and current protein references
    were independently checked. Oxygen ATP reference chemistry balances atoms and
    charge; the NO membrane-system summary is explicitly not a balanced single-enzyme
    reaction.
  target_ids:
  - METPO:1000800
  command: uv run --offline --with beautifulsoup4==4.14.3 python .temp/causal-20261210/check_respiration_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The two component uses, P0ABB4 and Q51705, pass with zero findings; historical
    preparations remain distinct from current reference identities.
  target_ids:
  - METPO:1000800
  command: uv run --offline python .temp/causal-20261210/run_respiration_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1016/s0005-2728(98)00092-9
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A9757081%20AND%20SRC%3AMED&resultType=core&format=json
  accessed_at: '2026-12-12T03:52:17.165129Z'
  support: context_only
  summary: Complete native author abstract and bibliographic identity read. No native
    Methods, Results, figure pixels, full purification protocol, strain designation
    or deposited sequence/construct was available from the selected routes. The abstract
    supports purification of two- and four-subunit P. denitrificans oxidase forms
    and detergent-sensitive kinetic comparisons, not exact P08306 correspondence,
    a measured proton-pumping stoichiometry or a causal effect of losing subunits
    III/IV.
  snapshot_sha256: 731d1f2d776273f1fd012eeb4b1f9d7f999ee2e0bb624fd0da46f986af84cebc
- evidence_id: source-2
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
- evidence_id: source-3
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
- evidence_id: source-4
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
- evidence_id: source-5
  kind: database
  reference: source:uniprot:P0ABB4-json
  locator: https://rest.uniprot.org/uniprotkb/P0ABB4.json
  accessed_at: '2026-12-12T04:21:50.301131Z'
  support: context_only
  summary: Native current reference identity and component role; selected fields read
    with explicit paper-specific construct and assay boundaries. No exact historical
    construct alignment or independent structure inspection.
  snapshot_sha256: 0333aebb104e2735baf022a6b30f4653c47d10030e61a58725a4ac9c9cda47d2
- evidence_id: source-6
  kind: database
  reference: source:uniprot:P08306-json
  locator: https://rest.uniprot.org/uniprotkb/P08306.json
  accessed_at: '2026-12-12T04:21:50.731513Z'
  support: context_only
  summary: Native current reference identity and component role; selected fields read
    with explicit paper-specific construct and assay boundaries. No exact historical
    construct alignment or independent structure inspection.
  snapshot_sha256: e085d1a2cda47b18753d80d73ee19142dec5a7895d3a6ea7a46ab0c31fdea25d
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0045259-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259
  accessed_at: '2026-12-12T04:24:40.576258Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: e98a58c789be65326841bc6ab9e481f1167635e602a5446626326b2f4890db80
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0004129-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0004129
  accessed_at: '2026-12-12T04:24:41.078978Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: 532592d174194bdf35b233aa5eb4f270202c348d9a30f38408237044ee2f4b39
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0045277-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045277
  accessed_at: '2026-12-12T04:26:08.610814Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: 0acd6a8436a422e13e5dbc0ea5548ca21525ce79649d97b9d58578c48576917c
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0009319-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009319
  accessed_at: '2026-12-12T04:27:25.405281Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: ade383cfb78a19a430981c134286b679221413504e45c61bc5f7c8fa55593f96
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0009486-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009486
  accessed_at: '2026-12-12T04:29:08.481404Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: 654baf3389690b779e5ab88893aff5e741fc13488aaf20f85ae2cf68f329f923
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI24636-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A24636
  accessed_at: '2026-12-12T04:31:19.060712Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: cb1c818e051895b0c20c477b2ea805ae746b35b23099e39d3399248c20b65846
- evidence_id: source-13
  kind: database
  reference: source:ols:GO0006119-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006119
  accessed_at: '2026-12-12T04:33:06.720276Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: 56eedfab19733ca1c5bb0fbb6422f2fbd487a8ea3146b55e7f785c35c40e2a9b
- evidence_id: source-14
  kind: database
  reference: source:ols:NCBITaxon562-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms?obo_id=NCBITaxon%3A562
  accessed_at: '2026-12-12T04:44:33.980827Z'
  support: context_only
  summary: 'Native NCBITaxon species identity through OLS: scientific name, exact
    E. coli synonym, rank metadata, alternative IDs and defining-ontology status read.
    No descendant-stock or phenotype inference.'
  snapshot_sha256: 699883aae0dd861089f0ce0972ddca65ac74ac458833fbca22a5851e11b524cf
- evidence_id: source-15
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
- evidence_id: source-16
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
- evidence_id: source-17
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
- evidence_id: source-18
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
- evidence_id: source-19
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
- evidence_id: source-20
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378
  accessed_at: '2026-12-12T04:28:59.143687Z'
  support: context_only
  summary: Native active hydron identity, general hydrogen-nucleus definition, H formula,
    +1 charge, InChI and synonym metadata read. Isotope identity is not imposed on
    the biochemical assay.
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
- evidence_id: source-21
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
- evidence_id: source-22
  kind: primary_source
  reference: doi:10.1073/pnas.2506353122
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/PMC12318194.1.pdf
  accessed_at: '2026-12-12T02:58:12.522053Z'
  support: context_only
  summary: All nine native pages and complete published text inspected, including
    all three figures, Table1, Methods and references. Mixed-species reconstitution
    and theoretical native ATP yield are distinct; preprint is unselected.
  snapshot_sha256: 122facc7b780391ada067509d8e01be39cf555cb1297cad048dc71cab0434c63
- evidence_id: source-23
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
- evidence_id: source-24
  kind: primary_source
  reference: doi:10.1099/mic.0.054148-0
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/
  accessed_at: '2026-12-11T18:10:48.070417Z'
  support: supports
  summary: Complete main scientific text, Tables1–3 and Figures1–2 including pixels
    assessed. DSM413 wild-type differs from Pd1222-derived insertion-mutant backgrounds;
    complementation and insertion polarity are unassessed. Headspace gases support
    complete reduction and module-deficiency phenotypes under the stated oxygen-depletion
    assay. Growth rates are inferred from gas flux. FnrP/Nnr activity phenotypes do
    not establish direct promoter binding. Initial added-N2O quantities conflict internally;
    no exact dose adopted. Supplements unassessed.
  snapshot_sha256: f520cbe094f613b94356f05dabe328c8a9ce01b83be1f985cac616c9dc14d835
- evidence_id: source-25
  kind: database
  reference: source:uniprot:Q51705-json
  locator: https://rest.uniprot.org/uniprotkb/Q51705.json
  accessed_at: '2026-12-11T18:10:48.530793Z'
  support: context_only
  summary: Reviewed PE1 NosZ reference,entry136/sequence1,taxon266,652aa precursor
    and mature58–652. Native citations distinguish stocks NL1B8944,Pd1222 and1657.
    PDB1FWX reference matches the current mature sequence; deposited polymer differs
    at precursor60G/A and358A/V. These differences are not labeled engineered mutations.
    Database identity is not stock authentication or direct assay evidence.
  snapshot_sha256: 7411bce6c7132e43fe726010ef1f51c13555a266ff4cb7a579a3d69bc9a9c5e9
- evidence_id: source-26
  kind: database
  reference: source:ols:GO0050304-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050304
  accessed_at: '2026-12-11T18:10:48.532046Z'
  support: context_only
  summary: Native active nitrous-oxide reductase activity identity. The ontology writes
    a reversible reaction in the opposite orientation to denitrification; biological
    direction must come from experiments. This identifies a function, not NosZ protein
    sequence or taxon.
  snapshot_sha256: 144db55536287c43385ef05c20b6dc336340ca525197db98a2add09d59b34740
- evidence_id: source-27
  kind: database
  reference: source:ols:CHEBI17045-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17045
  accessed_at: '2026-12-11T18:10:48.533017Z'
  support: context_only
  summary: Native active dinitrogen-oxide identity for the N2O intermediate; formula
    and ontology label checked. This chemical identity alone does not demonstrate
    reaction direction.
  snapshot_sha256: 6f7e6433e4430c9ce12dc8f082cd8f41ebb2ec380b568c7c35bd7ebac8fafba6
- evidence_id: source-28
  kind: database
  reference: source:pdb:1FWX-mmcif
  locator: https://files.rcsb.org/download/1FWX.cif
  accessed_at: '2026-12-11T18:10:48.542814Z'
  support: context_only
  summary: Native X-ray1.60A deposition; Q51705 mature reference matches, deposited
    polymer has two declared sequence differences. Native citation linkage to DOI10.1042/BJ20020782
    checked despite apparent volume typo69 versus369. No full Haltia article, raw
    diffraction, independent refinement or cross-stock equivalence is claimed.
  snapshot_sha256: 9fa0c0fab40ea401a5c70a7335b20145a8b80da993c1201674ff21e19419970e
- evidence_id: source-29
  kind: database
  reference: source:traitmech:denitrification-main-assets-20261211
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/
  accessed_at: '2026-12-11T18:10:48.544802Z'
  support: context_only
  summary: Task-created ZIP of unchanged native Bergaust Figures1–2 and Olaya-Abril
    Figure6, all visually assessed. Distinct gas scales, mutant phenotypes and Nar
    methyl-viologen versus Nap/Nas nitrite readouts retained. Not a publisher supplement
    or raw-data archive.
  snapshot_sha256: 796df251580dca43b0280fcc5ef125e96e2736c73573487680d964338faa0fa5
- evidence_id: source-30
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1989.tb14601.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1989.tb14601.x
  accessed_at: '2026-12-11T18:09:38.435686Z'
  support: supports
  summary: Complete10-page main paper text and Tables1–2 assessed; PDF4–7/printed686–689
    pixels cover Figures1–6. NCIB8944 is grown with succinate/nitrate. Purified periplasmic
    cd1 with c550 and artificial reductants produces NO; separate membrane vesicles
    reduce NO to N2O within the printed15% stoichiometric tolerance, established by
    calibrated electrodes and acetylene-sensitive whole-cell consumption. NO-trapping
    controls support a freely diffusible intermediate in this system. Membrane nitrate
    activity also measures nitrite colorimetrically. Table2 uses one vesicle preparation;
    no isolated Nor proton-pump claim or complete stock authentication. Figure7–9
    pixels and raw traces unassessed. Licensed Wiley original remains private.
  snapshot_sha256: b0d2d655da59833bfcf7b1127f2b98fa4fc635e47bc22de226340fdc8e658de7
- evidence_id: source-31
  kind: database
  reference: source:ols4:CHEBI-16480-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16480
  accessed_at: '2026-12-11T04:14:05Z'
  support: context_only
  summary: Reused active native CHEBI:16480 identity. Grounding is separate from reaction
    direction, donor identity and physiological evidence.
  snapshot_sha256: 66e5c16b3913b158c4491b614b440c49515ef0f18c46b3a8d51570ebe4628493
- evidence_id: source-32
  kind: database
  reference: source:ols4:CHEBI-17997-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17997
  accessed_at: '2026-12-11T04:12:42Z'
  support: context_only
  summary: Reused active native CHEBI:17997 identity. Grounding is separate from reaction
    direction, donor identity and physiological evidence.
  snapshot_sha256: 304f204398920b4b6bdc0a5acf2005e27101c2061d35dedb700321b69743ea6a
- evidence_id: source-33
  kind: database
  reference: source:ols:CHEBI57945-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945
  accessed_at: '2026-12-11T20:59:25.191964Z'
  support: context_only
  summary: Active native NADH(2-) identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: a346e6aaa546216b9798fd8f58f4f9f67a76b4997384502ebdac110dae463217
- evidence_id: source-34
  kind: authority
  reference: doi:10.1016/j.bbabio.2008.09.008
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18930017+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T04:53:40.357872Z'
  support: context_only
  summary: Complete native author abstract and publication metadata read. Conceptual
    review context only; full article, figures, references and underlying experiments
    were not inspected.
  snapshot_sha256: 7eb5b0a7ee46aff1d6c92bdfac0a434e5e5ddcfb49c816ef3b77443c810d4d92
assessments:
- assessment_id: definition
  area: identity
  topic: Whole-chain energy conservation
  outcome: supported
  summary: The Simon review abstract supports membrane redox coupling to an electrochemical
    ion gradient, usually involving protons. Its electrogenic, electroneutral and
    PMF-consuming distinctions prevent assigning proton pumping to every terminal
    enzyme. The revised definition preserves identity, hierarchy and the existing
    citation, and excludes direct substrate-level phosphorylation or light-driven
    ATP synthesis. Full review text is not claimed as inspected.
  target_ids:
  - METPO:1000800
  evidence_ids:
  - source-34
  - source-3
  - source-30
- assessment_id: oxygen
  area: graph
  topic: Bounded oxygen-dependent ATP formation
  outcome: supported
  summary: Meyrat engineered membranes with calibrated ATP, cyanide and CCCP controls
    support the bo3/F1Fo branch; Deutschmann supplies separate reconstituted-vesicle
    evidence. Native GO distinguishes oxidase complex, activity and assigned oxygen/water
    chemistry. Artificial Q1/DTT, distinct NDH-2 and FRD routes, and surface-charge/occupancy
    limits are retained.
  target_ids:
  - METPO:1000800
  evidence_ids:
  - source-3
  - source-4
  - source-10
  - source-11
- assessment_id: no-energy
  area: graph
  topic: NO reduction and membrane-system ATP conservation
  outcome: supported
  summary: Carr original PDF and reread Table2 page support NADH/NO-linked ATP formation
    in NCIB8944 vesicles, with uncoupler and myxothiazol controls. Glucose-6-phosphate
    trapping and coupled NADPH detection use added assay reagents. Two representative
    runs from one preparation and a separate nitrate comparator do not establish universal
    ATP yield. The complete coupled membrane system conserves energy; terminal Nor
    alone is not assigned proton pumping or ATP synthesis.
  target_ids:
  - METPO:1000800
  evidence_ids:
  - source-30
- assessment_id: terminal-reduction
  area: graph
  topic: Separate cellular nitrogen-oxide phenotypes
  outcome: supported
  summary: Bergaust Nor/NosZ-associated gas and insertion phenotypes support separate
    terminal substrate/product links with DSM413/Pd1222 backgrounds distinguished.
    NosZ insertion polarity and complementation remain unresolved. Q51705 reference
    identity and earlier mature-chain comparison do not authenticate complete historical
    stocks or precursor sequences; Nor/NosZ retain reviewed label-only identities.
  target_ids:
  - METPO:1000800
  evidence_ids:
  - source-24
  - source-30
  - source-25
- assessment_id: chemistry
  area: grounding
  topic: Reference chemistry and process-level summaries
  outcome: supported
  summary: The oxygen ATP reaction balances ADP(3-), hydrogenphosphate, hydron, ATP(4-)
    and water. Chemical proton uptake is separate from vectorial transport and fixed
    stoichiometry; ATP is detected while water/quinone are assigned. The NADH/NO pathway
    lists selected inputs and products without claiming a complete single-enzyme atom
    balance. Native identity is independent of physiological reaction direction or
    assay speciation.
  target_ids:
  - METPO:1000800
  evidence_ids:
  - source-3
  - source-30
  - source-16
  - source-17
  - source-15
  - source-20
  - source-19
- assessment_id: examples-and-boundaries
  area: provenance
  topic: Canonical preparations and current components
  outcome: supported
  summary: The canonical examples now cite direct Meyrat E. coli and Carr Paracoccus
    membrane evidence. The Sobti-only K12 example was removed because structural/reverse
    hydrolysis evidence does not itself measure respiratory ATP synthesis. P0ABB4
    and Q51705 are component references, not complete enzyme systems or exact stocks.
    Alternative complex-I, nitrate, sodium and oxidase branches remain outside the
    selected examples rather than being asserted absent; PMF remains a proposal placeholder.
  target_ids:
  - METPO:1000800
  evidence_ids:
  - source-3
  - source-30
  - source-2
  - source-1
  - source-22
  - source-23
  - source-5
  - source-25
  - source-14
- assessment_id: provenance
  area: provenance
  topic: Native sources and exact-source validation
  outcome: supported
  summary: Thirty-four retained originals, local immutable records and pending receipts
    support truthful source reuse and one new abstract. Thirty-eight excerpts match
    actual native representations. Earlier full/partial inspection and current targeted
    rereading remain distinct; unread source components, unknown water retrieval time
    and packaging limits remain explicit. Guarded writing, histories, maintained regeneration
    and exact-source QC accompany author self-review. Successful Drive publication
    and independent sign-off are not claimed.
  target_ids:
  - METPO:1000800
  evidence_ids:
  - source-34
  - source-1
  - source-4
  - source-3
  - source-22
  - source-24
  - source-30
  - source-2
  - source-23
findings: []
actions: []
links:
- research/respiration-causal-research-2026-12-12.md
- research/respiration-causal-sources-2026-12-12.json
- history/records/respiration/2026-12-12T054620Z-codex-0eca28.yaml
limitations:
- Meyrat engineered inverted membranes, Deutschmann reconstituted vesicles, Sobti
  structural/hydrolysis material and the mixed-species Soom reconstitution are separate
  preparations. No complete historical construct alignment or common experimental
  stock is asserted.
- Meyrat, Sobti and Deutschmann native main text and captions were read. Their figure
  pixels, unread supplementary files, raw measurements and cited older preparation
  protocols are not newly authenticated. Nicoletti is bounded native author-abstract
  evidence; publisher full-text requests failed.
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
- P0ABB4 is a current K12 beta-component reference. The species-level canonical example
  and strain-level reference deliberately differ in taxonomic resolution; the audit
  reports zero exact taxon matches. No bo3 subunit accession or complete tagged construct
  is inferred.
- The P08306 precursor and the two-/four-subunit Paracoccus abstract do not establish
  exact historical stocks or fit the thirteen-subunit native GO complex-IV definition
  exactly. These are bounded correction context, not newly authenticated whole-chain
  evidence.
- The local parent definition is supported by the existing Simon citation verified
  as a native author abstract, with complete review text and its underlying references
  unread. It concerns whole-chain electrochemical-ion-gradient conservation; individual
  respiratory reactions can be electroneutral or PMF-consuming. Upstream METPO remains
  unchanged.
- The historical 1997 overview evidence remains contextual, not newly authenticated.
  The two previous generic examples and the Sobti-only K12 phenotype example are replaced
  by two bounded direct-energy examples with explicit curation history.
- The oxygen and NO branches describe separate preparations and are not a universal
  chain, acceptor hierarchy, complete cellular flux model or fixed ATP yield. Species-level
  canonical matches do not authenticate experimental stocks.
- Thirty-four objects comprise thirty-three checked reuses and one newly acquired
  author abstract. Original acquisition provenance and water identity with unknown
  provider retrieval time remain preserved. Local records and pending receipts do
  not demonstrate successful Drive publication.
- The review is author self-review without independent or human scientific sign-off.
  No paid research or delegation was used.
- One vesicle preparation and representative runs do not support general ATP yields.
- The membrane pathway is not a stoichiometrically complete reaction and terminal
  Nor is not assigned its entire energy machinery.
- Different Paracoccus stocks, insertion genotypes and current NosZ reference sequence
  remain distinct.
- GO reverse reaction notation does not override primary biological direction.
- Carr1989 full main text and Tables1–2 were previously assessed; Figures1–6 pixels
  were previously assessed. This pass additionally inspected the entire Table2 page
  visually. Figures7–9 pixels and raw traces remain unassessed.
- Bergaust2012 complete main text, Tables1–3 and Figures1–2 pixels were previously
  assessed; this pass reread selected strain and gas-phenotype passages. Supplements
  and complementation remain unassessed.
- PDB1FWX and Q51705 retain the earlier mature-reference comparison and two deposited-polymer
  differences; no new alignment, full Haltia article or raw diffraction assessment
  is claimed.
- Other acceptors, donors, upstream reductases, regulation and complete energy/redox
  balances remain OPEN.
- The reused native-asset archive also contains an Olaya-Abril figure, which is not
  evidence for this final graph.
tags:
- microbiology
- energy-metabolism
- respiration
- primary-evidence
```
