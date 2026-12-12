# Photoorganoheterotrophic: light physiology and organic-carbon redox

- Review: 20261212T203735Z-photoorganoheterotrophic-light-and-organic-redox
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T19:35:16Z
- Finished UTC: 2026-12-12T20:37:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Refine the organic-electron criterion explicitly and assess separate light-energy, conditional diel physiology and organic-carbon redox mechanisms. Preserve organism, genotype, measurement and model boundaries instead of asserting a universal operon, Calvin-cycle requirement or light-growth benefit.

## Scope And Provenance

Both complete graphs, definition/source, canonical examples, versioned protein references, evidence, discussion, history and affected generated products.

Selection: One complete physiology record, not sampled edges or a bulk cohort.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base c3f3efe458f155e0abf9173ccd6a4f51a425dfbf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000659 | data/traits/physiology/photoorganoheterotrophic.yaml | maintained | photoorganoheterotrophic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000659 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000659 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1000659 | Public review inputs match the exact committed regular-file blobs. |
| derived-products | passed | True | METPO:1000659 | Graph/search fields and the refined definition agree across record and rendered indexes. Unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | METPO:1000659 | Twenty-five source originals and immutable local library records verified; publication pending is not shared. |
| candidate-science | passed | True | METPO:1000659 | Thirty-eight exact excerpts and complete graph/predicate/anchor/grounding audits passed. Two initial short-excerpt findings were retained and corrected without validator or baseline changes. |
| focused-uniprot | passed | True | METPO:1000659 | P26279, Q6N9J0 and Q6N0W9 passed the maintained live audit. Reference identities do not authenticate every experimental stock or prove single-protein necessity. |

## Scientific And Domain Assessments

### Energy, electron and carbon roles

identity: supported. Targets: METPO:1000659.

The native ACS Table1 selected row supports light energy with organic electron and carbon sources. The local METPO/MICRO-derived definition omits the electron criterion, so the refinement is explicit and the prior wording/version/hash retained in the manifest. The broader source C1/C2 scheme is not adopted. Identifier, synonym, parent and REVIEWED mapping disposition remain. Aerobic AAP and anaerobic CGA009 contexts are representative realizations, not universal oxygen requirements.

### Separate OCh114 energy and NAP1 carbon physiology

graph: supported. Targets: METPO:1000659.

Original OCh114 scanned pages support distinct proton and ATP endpoints. PMF-to-ATP coupling is a mechanistic interpretation across assays; no named ATP synthase or universal oxygen threshold is assigned. The multigene rescue is not PufM-only. NAP1 organic-carbon incorporation and biomass-yield responses depend on substrate, irradiance and geometry. Yield is not chemostat growth rate, oxygen consumption or measured ATP flux; no matched cross-organism budget is claimed.

### Pigment-mutant transcription and conditional survival

evidence: supported. Targets: METPO:1000659.

ULC335 native main text supports apparatus-level contributions to diel transcription and stationary survival in the tested illumination regimes. Tn5 pigment mutations can be pleiotropic and are not clean reaction-center-core tests. Rhythms track external light and do not persist under constant conditions. CFU, permeability, DNA-content and transcript endpoints remain distinct; no specific sensor pathway, direct ATP/PMF flux, transcription-to-survival edge or universal exponential-growth benefit is asserted. Dark pigment costs and unresolved repair/repopulation remain. Contradictory caption/Methods timing, mixing and irradiance wording is not silently harmonized.

### Oxidation, incorporation and CO2 reassimilation

graph: supported. Targets: METPO:1000659.

CGA009 acetate/ammonium light cultures support organic-carbon partitioning to biomass and CO2 and reduced-cofactor generation. 13C-MFA constrains a network using isotope, uptake, gas and biomass data; it is not direct measurement of every enzyme or cofactor pool. Calvin-cycle reassimilation consumes reducing equivalents and contributes to cofactor recycling. NADH-specific GAPDH accounting and 42OL biomass composition are stated assumptions. The graph does not reverse biological carboxylation because of registry equation display order or identify reassimilation as autonomous autotrophy.

### Double Rubisco loss and nitrogenase-permissive bypass

evidence: supported. Targets: METPO:1000659.

Double cbbLS/cbbM loss blocks growth in the non-H2-producing background; cbbLSX complementation and a stable 48-bp nifA* deletion provide conditional rescue contexts. The latter permits hydrogen evolution and shifts redox allocation, with slower double-mutant growth. This does not isolate CbbL-only necessity, assign flux between forms, establish a universal Calvin requirement or prove the proposed nitrogenase-rate bottleneck. H2 values with inconsistent printed units are not corrected or quantified. CGA009 uptake-hydrogenase defects and separate repaired-strain/Ni context remain explicit.

### Reference components, functional enzyme class and pathway identity

grounding: supported. Targets: METPO:1000659.

P26279 entry155/sequence1 is the OCh114 M-chain reference, with the historical 330/331-aa/alternative-initiation caveat. Q6N9J0 entry121 and Q6N0W9 entry127, both sequence1, identify CGA009 CbbL and CbbM; four query entries contain two matching sequence pairs, not four distinct genes. Rule-based functions/subunits and electronic GO links are not new experiments. IPR033966 includes noncarboxylating relatives, so the functional enzyme node stays reviewed label-only. GO activity/pathway terms, organic molecules, ATP and CO2 supply identities without measured-speciation claims. Incident-light PATO emission grounding is removed locally; proposal capacity, state and biomass identities and mapping owners remain explicit.

### Representative mechanisms and unresolved links

completeness: supported. Targets: METPO:1000659.

All edges of both graphs are assessed. Unsupported universal-operon and broad Type I/Fe-S branches are removed from these representative mechanisms without excluding other lineages. Native primary findings support the curated scope despite unresolved organism-matched ATP/carbon/redox budgets, ULC335 signaling, electron-carrier details and individual Rubisco-form contributions. Source-specific full-text/abstract/figure/supplement limits and citation replacements are explicit. Community-background sources supply terminology, not new enzyme-level causation.

### Immutable originals, guarded write and exact products

provenance: supported. Targets: METPO:1000659.

Twenty-five originals and immutable local library records plus thirty-eight exact evidence occurrences are retained. Two initial short-excerpt findings were corrected without baseline or validator changes. Two guarded curation events and append-only histories distinguish the initial graph change from final capacity/state refinement. Nineteen final preparation commands, unchanged live-verified protein examples, exact rendering/definition indexes and full source-commit QC passed. Publication remains pending, never shared. Prior CBORG/Elsevier failures were respected; no paid call, library-policy change or independent review is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | DOI:10.1128/AEM.01747-12; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A22885759+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native primary abstract and identity/access metadata inspected. Full native main-text methods and results are assessed separately; abstract alone does not establish exact endpoints or enzyme assignments. |
| source-2 | DOI:10.1128/AEM.01747-12; https://pmc.ncbi.nlm.nih.gov/articles/PMC3457121/ | supports | Identity, abstract and all native main-text blocks14-54 were read, including five figure captions and the one HTML table containing the BGE equation. Figure pixels, supplementary figures S1-S3, raw data and externally cited protocols were not inspected. Native HTML is retained; the standard-library parser is only a reading aid. |
| source-3 | source:uniprot:P26279-json; https://rest.uniprot.org/uniprotkb/P26279.json | context_only | Native identity, entry/sequence versions, taxon and names, gene/locus, full sequence, comments including sequence cautions, both bibliography entries and selected proteome/EMBL/InterPro/NCBIfam cross-references inspected. Linked structures and genome reads were not assessed. |
| source-4 | DOI:10.1111/j.1365-2958.1991.tb00792.x; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A1787796+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native primary abstract and identity/access metadata inspected. Detailed methods, figures and raw data are outside this abstract assessment. |
| source-5 | DOI:10.1128/jb.168.3.1142-1146.1986; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3782035+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native primary abstract and identity/access metadata inspected. Detailed methods, figures and raw data are outside this abstract assessment. |
| source-6 | DOI:10.1128/jb.168.3.1142-1146.1986; https://pmc.ncbi.nlm.nih.gov/articles/PMC213614/ | supports | Native bibliographic metadata, abstract and five explicitly embedded original page-image links inspected. The full main text exists as scans and was visually inspected in separate PNG objects; this HTML is not represented as a complete textual transcription. The PDF endpoint returned a rejected non-PDF response; the separate Europe PMC PDF endpoint returned403. |
| source-7 | DOI:10.1128/jb.168.3.1142-1146.1986; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/ba66db11f799/jbacter00205-0102.png | supports | The entire original page1142 PNG was visually inspected, including journal/title/authors, abstract, Introduction and beginning of Methods. This is one original scanned page, not the unavailable PDF or a complete-paper assessment. |
| source-8 | DOI:10.1128/jb.168.3.1142-1146.1986; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/9aa8d83875b9/jbacter00205-0103.png | supports | Entire original scanned page1143 visually inspected, including all text, figures, captions and legends on that page. These original PNGs are distinct from the unavailable PDF. Raw data and externally cited experimental sources were not inspected. |
| source-9 | DOI:10.1128/jb.168.3.1142-1146.1986; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/6ba2ff51de22/jbacter00205-0104.png | supports | Entire original scanned page1144 visually inspected, including all text, figures, captions and legends on that page. These original PNGs are distinct from the unavailable PDF. Raw data and externally cited experimental sources were not inspected. |
| source-10 | DOI:10.1128/jb.168.3.1142-1146.1986; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/e7c32af5bdad/jbacter00205-0105.png | supports | Entire original scanned page1145 visually inspected, including all text, figures, captions and legends on that page. These original PNGs are distinct from the unavailable PDF. Raw data and externally cited experimental sources were not inspected. |
| source-11 | DOI:10.1128/jb.168.3.1142-1146.1986; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/506e6468c4e5/jbacter00205-0106.png | supports | Entire original scanned page1146 visually inspected, including all text, figures, captions and legends on that page. These original PNGs are distinct from the unavailable PDF. Raw data and externally cited experimental sources were not inspected. |
| source-12 | DOI:10.1186/s40168-024-01786-0; https://link.springer.com/article/10.1186/s40168-024-01786-0 | supports | Native citation identity, complete abstract, Introduction/Background, opening sampling-methods paragraph, and Rights and permissions paragraph inspected. Remaining detailed methods/results, figures, tables, supplements and underlying community data were not assessed. |
| source-13 | DOI:10.1186/s40793-024-00573-6; https://link.springer.com/article/10.1186/s40793-024-00573-6 | supports | Native citation identity, complete abstract, Introduction/Background, opening sampling-methods paragraph, and Rights and permissions paragraph inspected. Remaining detailed methods/results, figures, tables, supplements and underlying community data were not assessed. |
| source-14 | CHEBI:50860; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A50860 | context_only | Complete native term response inspected, including identity, definition, active status, synonyms and alternative IDs; linked hierarchy and individual substrate identities were not followed. |
| source-15 | GO:0006754; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006754 | context_only | Complete native term identity, definition, namespace, nonobsolete status, synonyms, annotations and citations inspected; linked hierarchy pages and cited originals were not acquired through this response. |
| source-16 | CHEBI:15422; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422 | context_only | Native identifier, active status, label, definition when present, formula, charge, stereochemical structure and cross-references inspected. The reference form does not establish measured assay speciation, concentration, flux or a balanced complete cellular reaction. |
| source-17 | source:ols:GO0019253-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019253 | context_only | Complete native JSON identity, description, namespace or family scope, hierarchy and cross-references read. Database membership or definition is not primary phenotype evidence. |
| source-18 | source:ols:GO0016984-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016984 | context_only | Complete native JSON identity, description, namespace or family scope, hierarchy and cross-references read. Database membership or definition is not primary phenotype evidence. |
| source-19 | source:interpro:IPR033966-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR033966/ | context_only | Complete native JSON identity, description, namespace or family scope, hierarchy and cross-references read. Database membership or definition is not primary phenotype evidence. |
| source-20 | DOI:10.1021/acsomega.3c02205; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10515406/fullTextXML | context_only | Native JATS identity, abstract, permissions, complete Introduction including every Table1 row and Figure1 caption, and complete Conclusion were read. Detailed strain-by-strain section2, figure pixels, supplementary TableS1, cited primary papers and raw data were not assessed. This is selected secondary terminology context, not primary mechanistic evidence. |
| source-21 | DOI:10.1073/pnas.1006175107; https://pmc.ncbi.nlm.nih.gov/articles/PMC2900684/ | supports | Native bibliographic identity, complete abstract/main text blocks15-91, all five figure captions, all four HTML tables including every row and footnotes, and article footnotes were read. Figure pixels, SI Methods, supplementary TablesS1-S7/FiguresS1-S2, raw isotopomer data, deposited arrays, linked protocols and construct sequences were not inspected. The failed XML HTTP500 and web-reader challenge are distinct from successful ordinary native HTML access; no challenge was executed. |
| source-22 | DOI:10.1038/s43705-023-00334-5; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10674011/fullTextXML | supports | Native JATS identity, abstract, permissions, complete Introduction, Methods, all five Results subsections with all five figure captions, Discussion and supplementary-availability text were read. Figure pixels, Supplementary Methods/Figures1-24/Files1-5, raw sequence/transcript data and external protocols were not inspected. No open-access license is inferred solely from accessibility; the original explicitly states CC-BY4.0. |
| source-23 | source:uniprot:taxon258594-cbb-search-json-20261212; https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A258594%29+AND+%28%28gene%3AcbbL%29+OR+%28gene%3AcbbM%29%29&amp;format=json&amp;size=25 | context_only | Read all four returned entry identities, versions, taxon, gene/locus names, sequence lengths/checksums, selected GO/InterPro/EMBL/proteome cross-references, reference identities and annotation comments; read both reviewed sequences and their non-secondary-structure features. Compared all returned sequences bytewise. Secondary-structure positions, external structures, linked genome/publication originals and unreviewed feature tables were not assessed. This bounded gene-name query is not a complete proteome audit. |
| source-24 | source:obo:pato-2025-05-14-obo; https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo | context_only | Exact full PATO snapshot matches the unchanged lock. Selected PATO:0001717 stanza was read for identifier, label, definition, parent and obsolete flag; no manual review of all terms is claimed. |
| source-25 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Read native active carbon dioxide identity, formula, charge, structure and definition. Use CO2 identity without adopting the overly broad ecological description, assuming exact assay speciation or treating partial reassimilation as autonomous autotrophy. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off, paid research, delegation, PR, merge or mapping-status promotion.
- The definition explicitly adds organic electron donors to the local METPO/MICRO-derived light-energy/organic-carbon wording. The inspected ACS review Table1 supports the selected trophic row; its broader C1/C2 classification and universal ATP-only-in-light claims are not adopted. Identifier, hierarchy, synonym and REVIEWED mapping disposition remain unchanged. Representative aerobic and anaerobic bacterial systems do not exhaust all lineages or reaction-center types.
- OCh114 membrane/proton/ATP assays, NAP1 carbon-limited physiology and ULC335 diel/survival responses are distinct biological contexts. Original Okamura1986 scanned pages1142-1146 and figures were visually inspected; no PDF was acquired. Proton uptake, intact-cell proton efflux, pH ATP and luciferase ATP endpoints are distinct. PMF coupling is an interpretation across assays; CCCP was not a paired ATP intervention. No named ATP synthase, complete carrier cycle, universal oxygen threshold or proton/ATP ratio is assigned.
- P26279 entry155/sequence1 is a reviewed330-aa OCh114 M-chain component reference. The complete Liebetanz1991 abstract reports331 residues and multigene rescue; older alternative initiation is recorded. This is not a PufM-only test, complete-complex identity or authentication of historical stocks. Detailed rescue Methods were not inspected.
- Hauruseu2012 main text, all five captions and BGE-equation table were read; figure pixels, supplementary figures and raw data were not. NAP1 yield depends on organic substrate, irradiance and culture geometry; high light can inhibit glutamate yield. Biomass-carbon yield is not dilution-fixed growth rate, oxygen consumption or ATP flux. Carbon sparing and enzyme-specific pathways remain interpretations. Villena-Alemany2024 and Stojan2024 provide native background terminology only; detailed community results are not promoted to molecular causal evidence.
- Tinguely2023 native identity, complete main text, five figure captions and supplementary-availability/data-accession statements were read; figure pixels, Supplementary Methods/Figures1-24/Files1-5, raw sequence/transcript data and external protocols were not. The publication date is2023-11-24. The strain is ULC335, grown in supplemented BG11. Its photosynthesis genes span six loci, not a universal operon. Source wording calling crtI phytoene synthase and an inconsistent irradiance unit are not adopted as corrected enzyme identity or universal threshold.
- ULC335 color-selected Tn5 pigment mutants support apparatus-level effects with potential pleiotropy; clean reaction-center-core deletion/complementation was not inspected. Optical-density rhythms follow external light and do not persist under constant conditions. Live/dead permeability, DNA-content gates and transcript changes are proxies, not direct ATP, PMF or enzyme flux. Cell counts are not biological-replicate counts. BLUF signaling, oxidative damage, repair versus repopulation and recycling of released material remain hypotheses.
- ULC335 CFU survival and competition depend on genotype, illumination and growth phase, with biological triplicates. Methods specify48 h and144 h and exponential-phase mixing; captions have conflicting duration/mixing language. No silently harmonized exact duration is asserted. No significant exponential-growth advantage is reported; pigment production costs fitness in darkness. Natural-environment adaptation is inferred, not directly tested. Rhythmic transcription is not asserted to cause survival.
- McKinlay2010 native HTML identity, full main text, five captions and all four tables/footnotes were read. Figure pixels, SI Methods, supplementary tables/figures, raw isotope data, deposited arrays and external protocols were not. Failed EuropePMC XML and web-reader challenge outcomes were retained; ordinary native PMC HTML succeeded without executing a challenge.
- CGA009 derivatives were grown anaerobically in light with20 mM acetate and ammonium, without added CO2/bicarbonate. CGA009 has an uptake-hydrogenase defect; a repaired CGA010 background was separately used in regulatory experiments with insufficient Ni for uptake activity. Current registry sequences do not authenticate every experimental stock or derivative.
- 13C-MFA fits a genome-informed network to isotope, uptake, gas and biomass constraints. It does not directly assay every enzyme, ATP, PMF or intracellular cofactor ratio. Cofactor specificity includes a cited GAPDH assumption, and biomass composition came from strain42OL. Proposed transhydrogenase/PFOR roles and a nitrogenase-rate bottleneck are not new direct causal tests. qPCR and isotope cultures are distinct. The printed H2 mol-percent statement conflicts with table/yield context and is not silently repaired; abstract/body rounding is not promoted to exact quantitative claims.
- The cbbLS/cbbM double deletion loses acetate photoheterotrophic growth in the non-H2-producing background. A stable48-bp nifA Q-linker deletion permits ammonium-grown hydrogen evolution and bypasses the Calvin-cycle requirement with slower growth; cbbLSX complementation improves growth. This does not isolate CbbL-only necessity, allocate flux between Rubisco forms, establish a universal Calvin requirement or resolve the complete regulatory/electron-transfer pathway. Reassimilation of acetate-derived CO2 is not sole-inorganic-carbon growth.
- Native UniProt query returned reviewed CbbL Q6N9J0 entry121/sequence1 (485 aa) and CbbM Q6N0W9 entry127/sequence1 (461 aa), plus matching unreviewed sequence pairs from a newer assembly. Four entries do not mean four genes. Functions/subunits/cofactors are primarily rule annotations; GO links are electronic. CbbL is one large-chain component of a form I complex, while CbbM is a form II reference. Older strain sequence conflicts and the unreviewed feature-propagation caution do not establish experimental inactivity. The bounded gene-name query is not a complete proteome audit.
- GO:0016984 denotes carboxylase activity, not a protein or complete cycle; its equation display is reversed relative to biological fixation. GO:0019253 supplies a shared cycle identity, while its plant-centered definition and problematic intermediate names are not adopted as microbial chemistry. IPR033966 is too broad because it includes noncarboxylating RuBisCO-like proteins, so the functional enzyme node remains reviewed label-only. CO2, ATP and organic-molecule terms do not assert measured speciation. PATO emission intensity is removed from incident light locally. METPO:1007500/1007501/1007503 remain proposal placeholders for motive force, biomass and reducing capacity respectively. Global mapping owners and the ontology lock are preserved.
- 25 selected originals and immutable local library records verified; 25 publication receipts pending. Pending is not shared. Empty local lookup plus generic get exit1 does not establish remote absence. Original bodies, lookup/acquisition snapshots and failed responses remain in durable private storage.
- Retained CBORG Tavily/Valency/Context7 budget failures and Elsevier429 were respected without retries. No library limits, timeouts or pinned implementation changed. The prior oversized full-ChEBI import is outside shared-source claims.
- Final semantic review types aggregate reducing-equivalent supply as CAPACITY, matching the explicit schema and METPO:1007503 proposal. The separate STATE node denotes balanced cofactor availability, not the regeneration process. Edges, exact excerpts, protein examples and experimental scope are unchanged. Both curation events and repository histories are retained; the first successful preparation run is preserved and final products are regenerated after this correction.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T203735Z-photoorganoheterotrophic-light-and-organic-redox
kind: record
repository: culturebotai/TraitMech
title: 'Photoorganoheterotrophic: light physiology and organic-carbon redox'
started_at: '2026-12-12T19:35:16Z'
finished_at: '2026-12-12T20:37:35Z'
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
summary: Refine the organic-electron criterion explicitly and assess separate light-energy,
  conditional diel physiology and organic-carbon redox mechanisms. Preserve organism,
  genotype, measurement and model boundaries instead of asserting a universal operon,
  Calvin-cycle requirement or light-growth benefit.
source:
  git_revision: c3f3efe458f155e0abf9173ccd6a4f51a425dfbf
  state: git_commit
  inputs:
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 5d09b6c773222c6e71862d0a9d2270c737d9060411bdf12ec08b9026939e63bd
    role: context
  - path: app/dashboard/priority.json
    sha256: 95b82ad2209bf6260222dbad370053bc6679fe850dde35539a9f33c0ae4cadd8
    role: context
  - path: app/discussions/data.js
    sha256: 90b58233a06723891b9e5130a0665dc18ba54b5ad05987b0df95f0c61d2eab94
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/proteorhodopsin_phototrophy.yaml
    sha256: b6d5606d9080c0e5c692f24cb457447ee1b5e9089a02d295d014d312366ac2ad
    role: context
  - path: data/traits/physiology/aerobic_anoxygenic_phototrophy.yaml
    sha256: 12ec6fa4d195c0061da57653d521526f0cfb3f53bcb8a9174aad15788260ad19
    role: context
  - path: data/traits/physiology/photoheterotrophic.yaml
    sha256: 9689c7c69ad43e3b6531a7c0dff1c540a61da6d83965955c6324baec44db5843
    role: context
  - path: data/traits/physiology/photoorganoheterotrophic.yaml
    sha256: 7f3f33d8dc35983ce4c4b61cc191042a54e0b397a1f7c4d1eb34cc6781ea59f6
    role: target
  - path: data/traits/physiology/phototrophic.yaml
    sha256: d3d1e0753b809ac806d81a163e38a059a90ca0c05a1cf6ddae1941ed6a36c91a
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
  - path: history/records/photoorganoheterotrophic/2026-12-12T200426Z-codex-b54096.yaml
    sha256: 60b6121459c9972a0509d93daf77c16a616bad71da785f1af6ce5f43f0a6f052
    role: context
  - path: history/records/photoorganoheterotrophic/2026-12-12T201637Z-codex-381bd1.yaml
    sha256: 3ec92363fb90ff3e7b7b8fecd60fca0e36f030716bf262215ab55fcaccf54d76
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
    sha256: c0a0e02db8a1ade8db45b5573c66ed05f556fbf31608f3f7f0b756abe178abbe
    role: context
  - path: pages/category/physiology.html
    sha256: 9dfdeba918e00a4132616a73f1e42b36b603bbb6e891f26a69cb2dd73dde5e0b
    role: context
  - path: pages/data/traits.json
    sha256: e7e983c2a106ab68343be8be3316e09d951064c949af5314df2068bdff239977
    role: context
  - path: pages/traits/physiology/photoorganoheterotrophic.html
    sha256: 9a2b66d6f54669e15d1c44bda974824e011f8e41e02640b8b7f298fb0c53e1cb
    role: context
  - path: proposals/metpo_traitmech_v3/metpo_proposal_classes_robot.tsv
    sha256: 1a1cc789782cfae195c1fc81ddaf848d06d162c7434d94cceb66838de98ab6fa
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 03f01caaca1a6904eb2bd7497daca3ce5e379febc5089633981f45a33f9e9149
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 16b968e8935d483fee46df1a070aad4799d377de565ea39ed71a916b43d1676e
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 96d3a634a3b2403b6543472d0943ed5d29e2d4d39577692b4ebd4742d62ee25c
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: b96a264330045ea7eba96905397e70336f28b6665162f865b95c2c010c21927d
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 3bd5545049cb794439daa4584374cce101d9d7bd6c3e47b9d765967838d8a4c8
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 6def94bea5c74f133a89da85926cfaa2fb960ba2fe719fe6fee2f719573e2473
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
    sha256: 01fc4469eac331d46051a97f00fa281ea150ba208c2f7f0cffb2b2074f48fd7b
    role: context
  - path: research/aerobic-anoxygenic-phototrophy-causal-sources-2026-12-12.json
    sha256: 3749577c2fc216f0043bc8bc58810368b652886d1cc22b5de2f1adc02f1d9a24
    role: context
  - path: research/photoheterotrophic-causal-sources-2026-12-12.json
    sha256: 82957ccbfba3cf7130439ef46b455635d33aa3780eae8e696ae8090a4c1251b0
    role: context
  - path: research/photoorganoheterotrophic-causal-research-2026-12-12.md
    sha256: 0bcfa7121c9635cd68438a4019ddb8117514e53e376dfd2d54c47934e2507b68
    role: context
  - path: research/photoorganoheterotrophic-causal-sources-2026-12-12.json
    sha256: ebdeff745d0f3d2c02fee2b8c646358d09db3c1e9e4d22495de6493b593927b3
    role: context
  - path: research/phototrophic-causal-sources-2026-12-12.json
    sha256: f3053e30ffb7f403405fe2e7627a26c0963a707927a1a186e69fb8d9a390e67d
    role: context
  - path: research/traits/physiology/photoorganoheterotrophic-deep-research-falcon.md
    sha256: afa7a5b610815b04abae0ecdeef176080804dbc85a61e819cba8571312e4002f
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
- target_id: METPO:1000659
  path: data/traits/physiology/photoorganoheterotrophic.yaml
  label: photoorganoheterotrophic
  kind: maintained
  ownership_note: Authorized guarded curation of one physiology record; definition
    refinement explicit, identifier/hierarchy/REVIEWED mapping disposition retained.
scope:
  description: Both complete graphs, definition/source, canonical examples, versioned
    protein references, evidence, discussion, history and affected generated products.
  selection: One complete physiology record, not sampled edges or a bulk cohort.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000659
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other photoorganoheterotrophic implementations
    reason: Representative bacterial systems do not exhaust lineages, reaction-center
      types or electron-disposal routes.
  - target: Uninspected source material
    reason: Source-specific limits include supplementary methods/data, most figure
      pixels and external protocols; original Okamura scanned pages/figures were inspected.
  - target: Global mapping owners
    reason: Incident-light grounding is corrected locally without altering shared
      legacy owners or the locked ontology snapshot.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000659
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - METPO:1000659
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match the exact committed regular-file blobs.
  target_ids:
  - METPO:1000659
  command: uv run --offline python .temp/causal-20261210/inspect_porg_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Graph/search fields and the refined definition agree across record and
    rendered indexes. Unrelated protein uses, mapping owners and ontology lock are
    preserved.
  target_ids:
  - METPO:1000659
  command: uv run --offline python .temp/causal-20261210/verify_porg_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twenty-five source originals and immutable local library records verified;
    publication pending is not shared.
  target_ids:
  - METPO:1000659
  command: uv run --offline python .temp/causal-20261210/verify_porg_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Thirty-eight exact excerpts and complete graph/predicate/anchor/grounding
    audits passed. Two initial short-excerpt findings were retained and corrected
    without validator or baseline changes.
  target_ids:
  - METPO:1000659
  command: uv run --offline python .temp/causal-20261210/check_porg_candidate_v4.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: P26279, Q6N9J0 and Q6N0W9 passed the maintained live audit. Reference identities
    do not authenticate every experimental stock or prove single-protein necessity.
  target_ids:
  - METPO:1000659
  command: uv run --offline python .temp/causal-20261210/run_porg_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: DOI:10.1128/AEM.01747-12
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A22885759+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T19:53:55.617778Z'
  support: supports
  summary: Complete native primary abstract and identity/access metadata inspected.
    Full native main-text methods and results are assessed separately; abstract alone
    does not establish exact endpoints or enzyme assignments.
  snapshot_sha256: 27e6bc618061418a35a0b8cc74bcc66aa1a9f2a98140c07746c2776c780608d2
- evidence_id: source-2
  kind: primary_source
  reference: DOI:10.1128/AEM.01747-12
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3457121/
  accessed_at: '2026-12-12T19:53:55.619997Z'
  support: supports
  summary: Identity, abstract and all native main-text blocks14-54 were read, including
    five figure captions and the one HTML table containing the BGE equation. Figure
    pixels, supplementary figures S1-S3, raw data and externally cited protocols were
    not inspected. Native HTML is retained; the standard-library parser is only a
    reading aid.
  snapshot_sha256: 646a152d83e607c58d69c0d24a3ad3cd9395666a8c4ec98b63be9d393b047e28
- evidence_id: source-3
  kind: database
  reference: source:uniprot:P26279-json
  locator: https://rest.uniprot.org/uniprotkb/P26279.json
  accessed_at: '2026-12-12T19:53:55.620793Z'
  support: context_only
  summary: Native identity, entry/sequence versions, taxon and names, gene/locus,
    full sequence, comments including sequence cautions, both bibliography entries
    and selected proteome/EMBL/InterPro/NCBIfam cross-references inspected. Linked
    structures and genome reads were not assessed.
  snapshot_sha256: 27a39ec00af6b687baef692309f2d499c0f7bc57a8b65d7d62c3548030c1571c
- evidence_id: source-4
  kind: primary_source
  reference: DOI:10.1111/j.1365-2958.1991.tb00792.x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A1787796+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T19:53:55.621629Z'
  support: supports
  summary: Complete native primary abstract and identity/access metadata inspected.
    Detailed methods, figures and raw data are outside this abstract assessment.
  snapshot_sha256: 2dcfcb4fe108f42c9e0df6e0f01bc508d77e69e4226ddfdb76b3d0e0feec50dc
- evidence_id: source-5
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3782035+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T19:53:55.622437Z'
  support: supports
  summary: Complete native primary abstract and identity/access metadata inspected.
    Detailed methods, figures and raw data are outside this abstract assessment.
  snapshot_sha256: ebeda89d5f7718a5278272ec1a00e14d1ca290b3a49e3a13c8f041f2db89042f
- evidence_id: source-6
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC213614/
  accessed_at: '2026-12-12T19:53:55.624095Z'
  support: supports
  summary: Native bibliographic metadata, abstract and five explicitly embedded original
    page-image links inspected. The full main text exists as scans and was visually
    inspected in separate PNG objects; this HTML is not represented as a complete
    textual transcription. The PDF endpoint returned a rejected non-PDF response;
    the separate Europe PMC PDF endpoint returned403.
  snapshot_sha256: 1a3c136fe547ff20124adb4231f536a3269ec4376e67004dfb719875b9f815ac
- evidence_id: source-7
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/ba66db11f799/jbacter00205-0102.png
  accessed_at: '2026-12-12T19:53:55.626531Z'
  support: supports
  summary: The entire original page1142 PNG was visually inspected, including journal/title/authors,
    abstract, Introduction and beginning of Methods. This is one original scanned
    page, not the unavailable PDF or a complete-paper assessment.
  snapshot_sha256: ff08e2468ddeddacf7934acb6adbf286b8d5fad84949d11c263d624093ec5151
- evidence_id: source-8
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/9aa8d83875b9/jbacter00205-0103.png
  accessed_at: '2026-12-12T19:53:55.628811Z'
  support: supports
  summary: Entire original scanned page1143 visually inspected, including all text,
    figures, captions and legends on that page. These original PNGs are distinct from
    the unavailable PDF. Raw data and externally cited experimental sources were not
    inspected.
  snapshot_sha256: c5f21b61f3bbb65e4490bdaeba979f5a9ba1075564a3cef4631bfefc4f0a3a64
- evidence_id: source-9
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/6ba2ff51de22/jbacter00205-0104.png
  accessed_at: '2026-12-12T19:53:55.630297Z'
  support: supports
  summary: Entire original scanned page1144 visually inspected, including all text,
    figures, captions and legends on that page. These original PNGs are distinct from
    the unavailable PDF. Raw data and externally cited experimental sources were not
    inspected.
  snapshot_sha256: 786a4d20b6cc0faa5046b8915b4de54a7f4038d263e13be6f575912b42a67328
- evidence_id: source-10
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/e7c32af5bdad/jbacter00205-0105.png
  accessed_at: '2026-12-12T19:53:55.631794Z'
  support: supports
  summary: Entire original scanned page1145 visually inspected, including all text,
    figures, captions and legends on that page. These original PNGs are distinct from
    the unavailable PDF. Raw data and externally cited experimental sources were not
    inspected.
  snapshot_sha256: 2e83e88562a481716a4ce13811d1b01fe273dec8008ed3ca93d0547783192d35
- evidence_id: source-11
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/506e6468c4e5/jbacter00205-0106.png
  accessed_at: '2026-12-12T19:53:55.633902Z'
  support: supports
  summary: Entire original scanned page1146 visually inspected, including all text,
    figures, captions and legends on that page. These original PNGs are distinct from
    the unavailable PDF. Raw data and externally cited experimental sources were not
    inspected.
  snapshot_sha256: 83828c32d14e69bd79075a7178d00ae77cac156d9a833c6f7ee775ba6a144c3c
- evidence_id: source-12
  kind: primary_source
  reference: DOI:10.1186/s40168-024-01786-0
  locator: https://link.springer.com/article/10.1186/s40168-024-01786-0
  accessed_at: '2026-12-12T19:53:55.642398Z'
  support: supports
  summary: Native citation identity, complete abstract, Introduction/Background, opening
    sampling-methods paragraph, and Rights and permissions paragraph inspected. Remaining
    detailed methods/results, figures, tables, supplements and underlying community
    data were not assessed.
  snapshot_sha256: 85ed7c0ae4e35dae31c868731e7ec28a708a5bf7e1abdbd5e39859b62bba6ff8
- evidence_id: source-13
  kind: primary_source
  reference: DOI:10.1186/s40793-024-00573-6
  locator: https://link.springer.com/article/10.1186/s40793-024-00573-6
  accessed_at: '2026-12-12T19:53:55.649624Z'
  support: supports
  summary: Native citation identity, complete abstract, Introduction/Background, opening
    sampling-methods paragraph, and Rights and permissions paragraph inspected. Remaining
    detailed methods/results, figures, tables, supplements and underlying community
    data were not assessed.
  snapshot_sha256: 6144e513de7f7ff58249e06ddba8f310ce3c7114999105958db9c481a083d903
- evidence_id: source-14
  kind: database
  reference: CHEBI:50860
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A50860
  accessed_at: '2026-12-12T19:53:55.650934Z'
  support: context_only
  summary: Complete native term response inspected, including identity, definition,
    active status, synonyms and alternative IDs; linked hierarchy and individual substrate
    identities were not followed.
  snapshot_sha256: 0999cb485d40f723cb0daeb2756d898e961514f78e539be018632b483ee9f569
- evidence_id: source-15
  kind: database
  reference: GO:0006754
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006754
  accessed_at: '2026-12-12T19:53:55.652093Z'
  support: context_only
  summary: Complete native term identity, definition, namespace, nonobsolete status,
    synonyms, annotations and citations inspected; linked hierarchy pages and cited
    originals were not acquired through this response.
  snapshot_sha256: 758bdd7b81ddac30d75cb6e6d25e1d4cf9b77f70ad59ff4e74f45f56599220e0
- evidence_id: source-16
  kind: database
  reference: CHEBI:15422
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422
  accessed_at: '2026-12-12T19:53:55.653401Z'
  support: context_only
  summary: Native identifier, active status, label, definition when present, formula,
    charge, stereochemical structure and cross-references inspected. The reference
    form does not establish measured assay speciation, concentration, flux or a balanced
    complete cellular reaction.
  snapshot_sha256: 783618fc6890484fb381de57717b91035e1eed105e7f9f6598de0c3915cfa526
- evidence_id: source-17
  kind: database
  reference: source:ols:GO0019253-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019253
  accessed_at: '2026-12-12T19:53:55.654278Z'
  support: context_only
  summary: Complete native JSON identity, description, namespace or family scope,
    hierarchy and cross-references read. Database membership or definition is not
    primary phenotype evidence.
  snapshot_sha256: 1ef3f1183d70f87e6b981b47bdc7534b94c0a2842669e11315e96a8f0282fd71
- evidence_id: source-18
  kind: database
  reference: source:ols:GO0016984-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016984
  accessed_at: '2026-12-12T19:53:55.655320Z'
  support: context_only
  summary: Complete native JSON identity, description, namespace or family scope,
    hierarchy and cross-references read. Database membership or definition is not
    primary phenotype evidence.
  snapshot_sha256: 5552e88a1d39b1d85cfe6a186d4de3adc9b95ec697c9e018e67e77c0b43b1c9b
- evidence_id: source-19
  kind: database
  reference: source:interpro:IPR033966-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR033966/
  accessed_at: '2026-12-12T19:53:55.656549Z'
  support: context_only
  summary: Complete native JSON identity, description, namespace or family scope,
    hierarchy and cross-references read. Database membership or definition is not
    primary phenotype evidence.
  snapshot_sha256: 8a6e252b1097e8d8398a92be9f9dd218f767a6126b9038291d9c01796afa125f
- evidence_id: source-20
  kind: authority
  reference: DOI:10.1021/acsomega.3c02205
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10515406/fullTextXML
  accessed_at: '2026-12-12T19:53:55.659361Z'
  support: context_only
  summary: Native JATS identity, abstract, permissions, complete Introduction including
    every Table1 row and Figure1 caption, and complete Conclusion were read. Detailed
    strain-by-strain section2, figure pixels, supplementary TableS1, cited primary
    papers and raw data were not assessed. This is selected secondary terminology
    context, not primary mechanistic evidence.
  snapshot_sha256: 47d399868f3bb541d02de993d46dd449ad29d7d586812e324fb1d34372a63032
- evidence_id: source-21
  kind: primary_source
  reference: DOI:10.1073/pnas.1006175107
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2900684/
  accessed_at: '2026-12-12T19:53:55.661863Z'
  support: supports
  summary: Native bibliographic identity, complete abstract/main text blocks15-91,
    all five figure captions, all four HTML tables including every row and footnotes,
    and article footnotes were read. Figure pixels, SI Methods, supplementary TablesS1-S7/FiguresS1-S2,
    raw isotopomer data, deposited arrays, linked protocols and construct sequences
    were not inspected. The failed XML HTTP500 and web-reader challenge are distinct
    from successful ordinary native HTML access; no challenge was executed.
  snapshot_sha256: 32e5fee5429cdc25a921b36cb9a26a0d19359c1543b78af756bf05c457c9d57e
- evidence_id: source-22
  kind: primary_source
  reference: DOI:10.1038/s43705-023-00334-5
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10674011/fullTextXML
  accessed_at: '2026-12-12T19:53:55.663774Z'
  support: supports
  summary: Native JATS identity, abstract, permissions, complete Introduction, Methods,
    all five Results subsections with all five figure captions, Discussion and supplementary-availability
    text were read. Figure pixels, Supplementary Methods/Figures1-24/Files1-5, raw
    sequence/transcript data and external protocols were not inspected. No open-access
    license is inferred solely from accessibility; the original explicitly states
    CC-BY4.0.
  snapshot_sha256: 08bb02464e8f052a7a20a3a154777c722549dcd9ab63438e82d21b7f9b197279
- evidence_id: source-23
  kind: database
  reference: source:uniprot:taxon258594-cbb-search-json-20261212
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A258594%29+AND+%28%28gene%3AcbbL%29+OR+%28gene%3AcbbM%29%29&format=json&size=25
  accessed_at: '2026-12-12T19:53:55.665403Z'
  support: context_only
  summary: Read all four returned entry identities, versions, taxon, gene/locus names,
    sequence lengths/checksums, selected GO/InterPro/EMBL/proteome cross-references,
    reference identities and annotation comments; read both reviewed sequences and
    their non-secondary-structure features. Compared all returned sequences bytewise.
    Secondary-structure positions, external structures, linked genome/publication
    originals and unreviewed feature tables were not assessed. This bounded gene-name
    query is not a complete proteome audit.
  snapshot_sha256: eb9d86f4340560048db30512b50e866dc6f61ce86bb9026b983d8f68b03fae41
- evidence_id: source-24
  kind: database
  reference: source:obo:pato-2025-05-14-obo
  locator: https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo
  accessed_at: '2026-12-12T19:53:55.673681Z'
  support: context_only
  summary: Exact full PATO snapshot matches the unchanged lock. Selected PATO:0001717
    stanza was read for identifier, label, definition, parent and obsolete flag; no
    manual review of all terms is claimed.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: source-25
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-12T19:53:55.675630Z'
  support: context_only
  summary: Read native active carbon dioxide identity, formula, charge, structure
    and definition. Use CO2 identity without adopting the overly broad ecological
    description, assuming exact assay speciation or treating partial reassimilation
    as autonomous autotrophy.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
assessments:
- assessment_id: definition-and-scope
  area: identity
  topic: Energy, electron and carbon roles
  outcome: supported
  summary: The native ACS Table1 selected row supports light energy with organic electron
    and carbon sources. The local METPO/MICRO-derived definition omits the electron
    criterion, so the refinement is explicit and the prior wording/version/hash retained
    in the manifest. The broader source C1/C2 scheme is not adopted. Identifier, synonym,
    parent and REVIEWED mapping disposition remain. Aerobic AAP and anaerobic CGA009
    contexts are representative realizations, not universal oxygen requirements.
  target_ids:
  - METPO:1000659
  evidence_ids:
  - source-20
  - source-21
  - source-2
- assessment_id: energy-and-carbon-yield
  area: graph
  topic: Separate OCh114 energy and NAP1 carbon physiology
  outcome: supported
  summary: Original OCh114 scanned pages support distinct proton and ATP endpoints.
    PMF-to-ATP coupling is a mechanistic interpretation across assays; no named ATP
    synthase or universal oxygen threshold is assigned. The multigene rescue is not
    PufM-only. NAP1 organic-carbon incorporation and biomass-yield responses depend
    on substrate, irradiance and geometry. Yield is not chemostat growth rate, oxygen
    consumption or measured ATP flux; no matched cross-organism budget is claimed.
  target_ids:
  - METPO:1000659
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-4
  - source-1
  - source-2
- assessment_id: diel-physiology
  area: evidence
  topic: Pigment-mutant transcription and conditional survival
  outcome: supported
  summary: ULC335 native main text supports apparatus-level contributions to diel
    transcription and stationary survival in the tested illumination regimes. Tn5
    pigment mutations can be pleiotropic and are not clean reaction-center-core tests.
    Rhythms track external light and do not persist under constant conditions. CFU,
    permeability, DNA-content and transcript endpoints remain distinct; no specific
    sensor pathway, direct ATP/PMF flux, transcription-to-survival edge or universal
    exponential-growth benefit is asserted. Dark pigment costs and unresolved repair/repopulation
    remain. Contradictory caption/Methods timing, mixing and irradiance wording is
    not silently harmonized.
  target_ids:
  - METPO:1000659
  evidence_ids:
  - source-22
- assessment_id: organic-carbon-and-redox
  area: graph
  topic: Oxidation, incorporation and CO2 reassimilation
  outcome: supported
  summary: CGA009 acetate/ammonium light cultures support organic-carbon partitioning
    to biomass and CO2 and reduced-cofactor generation. 13C-MFA constrains a network
    using isotope, uptake, gas and biomass data; it is not direct measurement of every
    enzyme or cofactor pool. Calvin-cycle reassimilation consumes reducing equivalents
    and contributes to cofactor recycling. NADH-specific GAPDH accounting and 42OL
    biomass composition are stated assumptions. The graph does not reverse biological
    carboxylation because of registry equation display order or identify reassimilation
    as autonomous autotrophy.
  target_ids:
  - METPO:1000659
  evidence_ids:
  - source-21
  - source-17
  - source-18
  - source-25
- assessment_id: conditional-genetic-support
  area: evidence
  topic: Double Rubisco loss and nitrogenase-permissive bypass
  outcome: supported
  summary: Double cbbLS/cbbM loss blocks growth in the non-H2-producing background;
    cbbLSX complementation and a stable 48-bp nifA* deletion provide conditional rescue
    contexts. The latter permits hydrogen evolution and shifts redox allocation, with
    slower double-mutant growth. This does not isolate CbbL-only necessity, assign
    flux between forms, establish a universal Calvin requirement or prove the proposed
    nitrogenase-rate bottleneck. H2 values with inconsistent printed units are not
    corrected or quantified. CGA009 uptake-hydrogenase defects and separate repaired-strain/Ni
    context remain explicit.
  target_ids:
  - METPO:1000659
  evidence_ids:
  - source-21
  - source-23
- assessment_id: proteins-and-grounding
  area: grounding
  topic: Reference components, functional enzyme class and pathway identity
  outcome: supported
  summary: P26279 entry155/sequence1 is the OCh114 M-chain reference, with the historical
    330/331-aa/alternative-initiation caveat. Q6N9J0 entry121 and Q6N0W9 entry127,
    both sequence1, identify CGA009 CbbL and CbbM; four query entries contain two
    matching sequence pairs, not four distinct genes. Rule-based functions/subunits
    and electronic GO links are not new experiments. IPR033966 includes noncarboxylating
    relatives, so the functional enzyme node stays reviewed label-only. GO activity/pathway
    terms, organic molecules, ATP and CO2 supply identities without measured-speciation
    claims. Incident-light PATO emission grounding is removed locally; proposal capacity,
    state and biomass identities and mapping owners remain explicit.
  target_ids:
  - METPO:1000659
  evidence_ids:
  - source-3
  - source-23
  - source-19
  - source-18
  - source-17
  - source-14
  - source-16
  - source-15
  - source-25
  - source-24
- assessment_id: coverage-and-limits
  area: completeness
  topic: Representative mechanisms and unresolved links
  outcome: supported
  summary: All edges of both graphs are assessed. Unsupported universal-operon and
    broad Type I/Fe-S branches are removed from these representative mechanisms without
    excluding other lineages. Native primary findings support the curated scope despite
    unresolved organism-matched ATP/carbon/redox budgets, ULC335 signaling, electron-carrier
    details and individual Rubisco-form contributions. Source-specific full-text/abstract/figure/supplement
    limits and citation replacements are explicit. Community-background sources supply
    terminology, not new enzyme-level causation.
  target_ids:
  - METPO:1000659
  evidence_ids:
  - source-21
  - source-22
  - source-12
  - source-13
  - source-4
- assessment_id: provenance-and-validation
  area: provenance
  topic: Immutable originals, guarded write and exact products
  outcome: supported
  summary: Twenty-five originals and immutable local library records plus thirty-eight
    exact evidence occurrences are retained. Two initial short-excerpt findings were
    corrected without baseline or validator changes. Two guarded curation events and
    append-only histories distinguish the initial graph change from final capacity/state
    refinement. Nineteen final preparation commands, unchanged live-verified protein
    examples, exact rendering/definition indexes and full source-commit QC passed.
    Publication remains pending, never shared. Prior CBORG/Elsevier failures were
    respected; no paid call, library-policy change or independent review is claimed.
  target_ids:
  - METPO:1000659
  evidence_ids:
  - source-20
  - source-21
  - source-22
  - source-23
  - source-24
findings: []
actions: []
links:
- research/photoorganoheterotrophic-causal-research-2026-12-12.md
- research/photoorganoheterotrophic-causal-sources-2026-12-12.json
- history/records/photoorganoheterotrophic/2026-12-12T200426Z-codex-b54096.yaml
- history/records/photoorganoheterotrophic/2026-12-12T201637Z-codex-381bd1.yaml
limitations:
- Author self-review; no independent or human scientific sign-off, paid research,
  delegation, PR, merge or mapping-status promotion.
- The definition explicitly adds organic electron donors to the local METPO/MICRO-derived
  light-energy/organic-carbon wording. The inspected ACS review Table1 supports the
  selected trophic row; its broader C1/C2 classification and universal ATP-only-in-light
  claims are not adopted. Identifier, hierarchy, synonym and REVIEWED mapping disposition
  remain unchanged. Representative aerobic and anaerobic bacterial systems do not
  exhaust all lineages or reaction-center types.
- OCh114 membrane/proton/ATP assays, NAP1 carbon-limited physiology and ULC335 diel/survival
  responses are distinct biological contexts. Original Okamura1986 scanned pages1142-1146
  and figures were visually inspected; no PDF was acquired. Proton uptake, intact-cell
  proton efflux, pH ATP and luciferase ATP endpoints are distinct. PMF coupling is
  an interpretation across assays; CCCP was not a paired ATP intervention. No named
  ATP synthase, complete carrier cycle, universal oxygen threshold or proton/ATP ratio
  is assigned.
- P26279 entry155/sequence1 is a reviewed330-aa OCh114 M-chain component reference.
  The complete Liebetanz1991 abstract reports331 residues and multigene rescue; older
  alternative initiation is recorded. This is not a PufM-only test, complete-complex
  identity or authentication of historical stocks. Detailed rescue Methods were not
  inspected.
- Hauruseu2012 main text, all five captions and BGE-equation table were read; figure
  pixels, supplementary figures and raw data were not. NAP1 yield depends on organic
  substrate, irradiance and culture geometry; high light can inhibit glutamate yield.
  Biomass-carbon yield is not dilution-fixed growth rate, oxygen consumption or ATP
  flux. Carbon sparing and enzyme-specific pathways remain interpretations. Villena-Alemany2024
  and Stojan2024 provide native background terminology only; detailed community results
  are not promoted to molecular causal evidence.
- Tinguely2023 native identity, complete main text, five figure captions and supplementary-availability/data-accession
  statements were read; figure pixels, Supplementary Methods/Figures1-24/Files1-5,
  raw sequence/transcript data and external protocols were not. The publication date
  is2023-11-24. The strain is ULC335, grown in supplemented BG11. Its photosynthesis
  genes span six loci, not a universal operon. Source wording calling crtI phytoene
  synthase and an inconsistent irradiance unit are not adopted as corrected enzyme
  identity or universal threshold.
- ULC335 color-selected Tn5 pigment mutants support apparatus-level effects with potential
  pleiotropy; clean reaction-center-core deletion/complementation was not inspected.
  Optical-density rhythms follow external light and do not persist under constant
  conditions. Live/dead permeability, DNA-content gates and transcript changes are
  proxies, not direct ATP, PMF or enzyme flux. Cell counts are not biological-replicate
  counts. BLUF signaling, oxidative damage, repair versus repopulation and recycling
  of released material remain hypotheses.
- ULC335 CFU survival and competition depend on genotype, illumination and growth
  phase, with biological triplicates. Methods specify48 h and144 h and exponential-phase
  mixing; captions have conflicting duration/mixing language. No silently harmonized
  exact duration is asserted. No significant exponential-growth advantage is reported;
  pigment production costs fitness in darkness. Natural-environment adaptation is
  inferred, not directly tested. Rhythmic transcription is not asserted to cause survival.
- McKinlay2010 native HTML identity, full main text, five captions and all four tables/footnotes
  were read. Figure pixels, SI Methods, supplementary tables/figures, raw isotope
  data, deposited arrays and external protocols were not. Failed EuropePMC XML and
  web-reader challenge outcomes were retained; ordinary native PMC HTML succeeded
  without executing a challenge.
- CGA009 derivatives were grown anaerobically in light with20 mM acetate and ammonium,
  without added CO2/bicarbonate. CGA009 has an uptake-hydrogenase defect; a repaired
  CGA010 background was separately used in regulatory experiments with insufficient
  Ni for uptake activity. Current registry sequences do not authenticate every experimental
  stock or derivative.
- 13C-MFA fits a genome-informed network to isotope, uptake, gas and biomass constraints.
  It does not directly assay every enzyme, ATP, PMF or intracellular cofactor ratio.
  Cofactor specificity includes a cited GAPDH assumption, and biomass composition
  came from strain42OL. Proposed transhydrogenase/PFOR roles and a nitrogenase-rate
  bottleneck are not new direct causal tests. qPCR and isotope cultures are distinct.
  The printed H2 mol-percent statement conflicts with table/yield context and is not
  silently repaired; abstract/body rounding is not promoted to exact quantitative
  claims.
- The cbbLS/cbbM double deletion loses acetate photoheterotrophic growth in the non-H2-producing
  background. A stable48-bp nifA Q-linker deletion permits ammonium-grown hydrogen
  evolution and bypasses the Calvin-cycle requirement with slower growth; cbbLSX complementation
  improves growth. This does not isolate CbbL-only necessity, allocate flux between
  Rubisco forms, establish a universal Calvin requirement or resolve the complete
  regulatory/electron-transfer pathway. Reassimilation of acetate-derived CO2 is not
  sole-inorganic-carbon growth.
- Native UniProt query returned reviewed CbbL Q6N9J0 entry121/sequence1 (485 aa) and
  CbbM Q6N0W9 entry127/sequence1 (461 aa), plus matching unreviewed sequence pairs
  from a newer assembly. Four entries do not mean four genes. Functions/subunits/cofactors
  are primarily rule annotations; GO links are electronic. CbbL is one large-chain
  component of a form I complex, while CbbM is a form II reference. Older strain sequence
  conflicts and the unreviewed feature-propagation caution do not establish experimental
  inactivity. The bounded gene-name query is not a complete proteome audit.
- GO:0016984 denotes carboxylase activity, not a protein or complete cycle; its equation
  display is reversed relative to biological fixation. GO:0019253 supplies a shared
  cycle identity, while its plant-centered definition and problematic intermediate
  names are not adopted as microbial chemistry. IPR033966 is too broad because it
  includes noncarboxylating RuBisCO-like proteins, so the functional enzyme node remains
  reviewed label-only. CO2, ATP and organic-molecule terms do not assert measured
  speciation. PATO emission intensity is removed from incident light locally. METPO:1007500/1007501/1007503
  remain proposal placeholders for motive force, biomass and reducing capacity respectively.
  Global mapping owners and the ontology lock are preserved.
- 25 selected originals and immutable local library records verified; 25 publication
  receipts pending. Pending is not shared. Empty local lookup plus generic get exit1
  does not establish remote absence. Original bodies, lookup/acquisition snapshots
  and failed responses remain in durable private storage.
- Retained CBORG Tavily/Valency/Context7 budget failures and Elsevier429 were respected
  without retries. No library limits, timeouts or pinned implementation changed. The
  prior oversized full-ChEBI import is outside shared-source claims.
- Final semantic review types aggregate reducing-equivalent supply as CAPACITY, matching
  the explicit schema and METPO:1007503 proposal. The separate STATE node denotes
  balanced cofactor availability, not the regeneration process. Edges, exact excerpts,
  protein examples and experimental scope are unchanged. Both curation events and
  repository histories are retained; the first successful preparation run is preserved
  and final products are regenerated after this correction.
tags:
- microbiology
- photoorganoheterotrophic
- light-energy
- organic-carbon
- redox
- calvin-cycle
- diel-physiology
```
