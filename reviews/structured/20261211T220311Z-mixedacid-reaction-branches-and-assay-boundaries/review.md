# Mixed-acid fermentation: reaction branches and assay boundaries

- Review: 20261211T220311Z-mixedacid-reaction-branches-and-assay-boundaries
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T20:19:24Z
- Finished UTC: 2026-12-11T22:03:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Reaction-level pyruvate, acetate, ethanol, lactate and FHL branches retain distinct preparations and evidence tiers, with bounded Ppc-associated succinate placement and corrected PflB family/activity grounding.

## Scope And Provenance

One graph with 33 nodes, 41 edges, one refreshed reference protein, seven new primary record-evidence entries, one OPEN discussion, both history layers and affected products.

Selection: Existing microbiology mixed-acid record selected after butanediol fermentation. Ten full primary articles, one author abstract and native identities support a representative composite. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ba300c7a0de48d7bf735b13134546b212f4574f2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000027 | data/traits/metabolism/mixed_acid_fermentation.yaml | maintained | mixed-acid fermentation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000027 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000027 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000027 | All declared public inputs match exact committed blobs. |
| derived-products | passed | True | traitmech:000027 | Rendered graph scientific fields and search entry equal the record; other changed pages contain timestamp changes only. |
| source-canary | passed | True | traitmech:000027 | All 49 selected excerpt occurrences match native primary text case-sensitively after Unicode and whitespace normalization. Four read-only preview mismatches were corrected before the candidate canary. The first audit also exposed one unchanged inherited missing-snippet warning; exact baseline and original-entry equality were verified, and maintained comparison reports zero new findings without changing the baseline. Fox1986 is abstract-only; per-source totals are at most 25 quoted words. |
| native-identities | passed | True | traitmech:000027 | Twenty-two native responses support active chemical identities, separate activities, the PflB family and current reviewed P09373 metadata; exact assay-stock equality is not claimed. |
| focused-uniprot | passed | True | traitmech:000027 | Maintained current-accession audit passed with zero findings. |

## Scientific And Domain Assessments

### Edges 0-4: activated PFL reaction

graph: supported. Targets: traitmech:000027.

Partially purified K12 preparations distinguish active lyase from activation components. Formate is measured with an enzyme-coupled assay; acetyl-CoA plus acetyl phosphate is a combined pool with incomplete recovery. CoA dependence and coupling behavior support initial acetyl-CoA. No exact sequenced stock, modern radical mechanism or native E. coli coupling Pta is inferred.

### Edges 5-14: separate Pta and AckA activities

graph: supported. Targets: traitmech:000027.

Recombinant Pta supports acetyl-phosphate formation through phosphate-dependent CoA release; its acetate-growth rescue addresses assimilation. Fox1986 reports purified acetate kinases only at author-abstract scope. AckA ATP-forming direction uses established reaction chemistry, checked GO identity and separate MG1655 genetic/culture context. ATP pools do not measure flux, and residual acetate prevents exclusive necessity.

### Edges 15-20: AdhE activity and aggregate products

graph: supported. Targets: traitmech:000027.

Purified K12 AdhE fractions show substrate-dependent NADH turnover and separate growth complementation. Individual products and intracellular channeling were not independently quantified. Filament disruption reduces but does not abolish forward activity; Methods/Results pH differences are not converted into exact condition claims.

### Edges 21-25: LdhA and D-lactate

graph: supported. Targets: traitmech:000027.

Cloning, disruption and crude-extract cofactor assays support fermentative LdhA activity. The source assigns D specificity; NADH absorbance alone is not a chiral measurement. Article unit/incubation inconsistencies preclude exact rates. Residual activity and separate engineered E. coli C production constrain sole-enzyme necessity.

### Edges 26-29: FHL-dependent gas formation

graph: supported. Targets: traitmech:000027.

Purified FHL preparations generate hydrogen from formate with variable component retention. Complementary isotope and fdhF-deletion culture experiments support carbon dioxide and hydrogen formation. No fixed complex stoichiometry, proton pumping, ATP synthesis or universal oxygen sensitivity is claimed.

### Edges 30-32: Ppc-associated pathway entry

graph: supported. Targets: traitmech:000027.

ppc perturbations, native-gene complementation, coupled extract assays and fermentation HPLC support the representative branch. Heterologous pyruvate carboxylase and evolved E. coli C pathways remain distinct. Residual products, rich-medium carbon and model-derived flux/ATP values preclude universal necessity or isolated downstream-enzyme claims.

### Edges 33-40: pathway placement and phenotype

graph: supported. Targets: traitmech:000027.

Activity and branch placement combines preparation-specific biochemistry with culture product profiles and genetic perturbations. No single marker or metabolite confers the full phenotype. Medium pH is not cytoplasmic pH, headspace oxygen is not intracellular oxygen, and the old absolute oxygen block is removed. No fixed product ratio or complete cellular redox balance is asserted.

### Family, activity, reference protein and chemical identities

grounding: supported. Targets: traitmech:000027.

Native InterPro identifies formate-acetyltransferase1 while GO:0008861 identifies the separate activity. Reviewed P09373 is current at entry 219/sequence 2 with 760 residues and K12 taxon; no historical-stock sequence equality is claimed. Six other proteins retain reviewed labels. Seventeen active chemical forms identify substrates/products without measuring exact assay ionization or flux.

### Originals, acquisition limits and maintained validation

provenance: supported. Targets: traitmech:000027.

Thirty-three selected originals or native responses match immutable library objects, records and current receipts, including 11 same-day reuses. Empty local catalog checks and generic failed remote gets do not establish remote absence. Challenge pages and empty responses are excluded as science. Publication remains pending. Guarded writer, both history layers, regeneration, exact-source QC and a saved author self-review preserve the completed change.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.3389/fmicb.2020.00233; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML | supports | Native complete primary XML: main Introduction, Methods, Results, Discussion, Tables1-4 and figure captions read. Figure pixels, supplementary PDF, proteomic spreadsheet and raw data not yet assessed. Genetic culture/ATP evidence is distinct from purified enzyme chemistry. |
| source-2 | doi:10.1073/pnas.1407927111; https://pmc.ncbi.nlm.nih.gov/articles/PMC4183296/ | supports | Main primary text including Introduction, Results, Discussion, concluding remarks, Methods, Table1 and Figures1-7 captions assessed. Figure pixels, raw data and supplementary information not assessed. |
| source-3 | doi:10.1007/s00216-020-02865-5; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7497492/fullTextXML | supports | Primary XML abstract, Experimental, both complete Results/Discussion sections, Conclusions and embedded figure captions assessed. Introductory literature survey, figure pixels, supplementary material and raw data not independently assessed. |
| source-4 | doi:10.1038/s41467-020-15214-y; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7080775/fullTextXML | supports | All scientific main text, Methods, Table1 and Figures1-6 captions assessed. Figure pixels, supplementary information, raw structures and independent structural reanalysis unassessed. |
| source-5 | doi:10.1099/mic.0.001167; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9558352/fullTextXML | supports | Full Methods, Results, Discussion/conclusions and Figures1-7 captions assessed; introductory material consulted through public discovery. Figure pixels, supplementary information and raw time-series data unassessed. |
| source-6 | doi:10.1111/j.1742-4658.2010.07617.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1742-4658.2010.07617.x | supports | Complete ten-page main PDF text, Table1 and Figures1-6 captions assessed. PDF pages4, 5, 9 visually assessed for Table1, Figure5 and assay methods; other figure pixels, raw enzyme data and independent sequence/structure reanalysis unassessed. |
| source-7 | doi:10.1099/00221287-143-1-187; https://web.archive.org/web/20240413213323if_/https://citeseerx.ist.psu.edu/document?repid=rep1&amp;type=pdf&amp;doi=3a8682e8e82420d231644594de28c3809dd143d8 | supports | Complete nine-page main-paper scientific prose and Tables1-4 assessed through the PDF text layer, with visual checks of PDF pages2, 4, 6 for Methods, Table2, Figure1, Table3 and Figure3. The printed sequence/alignments were not independently reconstructed. Identity matches the primary publisher title, authors, year, volume and pages; acquisition is an archived CiteSeer institutional copy after failed publisher access, not a current publisher download. |
| source-8 | doi:10.1128/AEM.66.5.1844-1850.2000; https://pmc.ncbi.nlm.nih.gov/articles/PMC101421/ | supports | Complete main scientific text, Methods, Results, Discussion, Appendix, Tables1-6 and figure captions assessed through native PMC web text; downloaded native HTML identity independently verified. Figure pixels, raw chromatograms and independent flux-model fitting unassessed. The initial PDF endpoint response is challenge HTML and is rejected. |
| source-9 | doi:10.1128/AEM.01971-10; https://pmc.ncbi.nlm.nih.gov/articles/PMC3020529/ | supports | Abstract, complete Methods, Results, Discussion, Tables2-4 and associated figure captions assessed. Introductory survey, Table1 literature comparison, figure pixels, supplementary data and raw HPLC traces not assessed. DOI and PMID verified in native HTML; exact source URL verified against the acquisition log. |
| source-10 | doi:10.1111/j.1432-1033.1969.tb00775.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1969.tb00775.x | supports | Complete twelve-page primary PDF prose, Tables1-6 and Figures1-13 captions assessed. PDF pages2, 7, 11 visually assessed for assay methods, Figure6 product recovery, Figure7 cofactor/coupling dependence and Figure13 fractionation. Identity matches native Wiley DOI endpoint, title, authors, European Journal of Biochemistry11:316-327(1969). Raw fractionation data and independent protein identity/sequence reconstruction unassessed. |
| source-11 | doi:10.1016/S0021-9258(18)67045-0; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3020034%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json | supports | Native Europe PMC MED3020034 bibliographic JSON and complete author abstract assessed. Full Methods, Results, tables, figures, exact strains and kinetic assay conditions unavailable. This is abstract-only evidence; not a full-text paper or an independently reproduced experiment. |
| source-12 | source:uniprot:P09373-json; https://rest.uniprot.org/uniprotkb/P09373.json | context_only | Current reviewed K12 PflB reference at entry 219, sequence 2, 760residues, taxon83333, with InterProIPR005949 family cross-reference. Native metadata and catalytic annotation establish this reference; no exact equality to the historical Knappe preparation or a structural fragment is asserted. No organismal phenotype follows from a family hit alone. |
| source-13 | source:interpro:IPR005949-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005949/ | context_only | Native formate-acetyltransferase1 family identity. The model excludes more distant putative formate-acetyltransferase2; family membership is distinct from directly assayed catalysis and organismal phenotype. |
| source-14 | source:ols:GO0008861-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008861 | context_only | Active native formate C-acetyltransferase activity identity, definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation, flux or whole-cell phenotype. |
| source-15 | source:ols:GO0008776-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776 | context_only | Active native acetate kinase activity identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-16 | source:ols:GO0008959-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008959 | context_only | Active native phosphate acetyltransferase activity identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-17 | source:ols:CHEBI15361-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15361 | context_only | Active native pyruvate identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-18 | source:ols:CHEBI15740-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15740 | context_only | Active native formate identity, definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation, flux or whole-cell phenotype. |
| source-19 | source:ols:CHEBI16004-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16004 | context_only | Active native (R)-lactate identity, definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation, flux or whole-cell phenotype. |
| source-20 | source:ols:CHEBI16236-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16236 | context_only | Active native ethanol identity, definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation, flux or whole-cell phenotype. |
| source-21 | source:ols:CHEBI57287-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57287 | context_only | Active native coenzyme A(4-) identity, definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation, flux or whole-cell phenotype. |
| source-22 | source:ols:CHEBI57288-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57288 | context_only | Active native acetyl-CoA(4-) identity, definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation, flux or whole-cell phenotype. |
| source-23 | source:ols:CHEBI456216-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456216 | context_only | Active native ADP(3-) identity, definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation, flux or whole-cell phenotype. |
| source-24 | source:ols:CHEBI43474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A43474 | context_only | Active native hydrogenphosphate identity, definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation, flux or whole-cell phenotype. |
| source-25 | source:ols:CHEBI58702-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58702 | context_only | Active native phosphonatoenolpyruvate identity, definition and reference chemical form inspected. Activity is distinct from protein identity; chemical charge and stereochemistry do not establish exact assay speciation, flux or whole-cell phenotype. |
| source-26 | source:ols:CHEBI30089-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089 | context_only | Active native acetate identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-27 | source:ols:CHEBI22191-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A22191 | context_only | Active native acetyl phosphate(2-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-28 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Active native carbon dioxide identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-29 | source:ols:CHEBI57945-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945 | context_only | Active native NADH(2-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-30 | source:ols:CHEBI57540-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540 | context_only | Active native NAD(1-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-31 | source:ols:CHEBI30031-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30031 | context_only | Active native succinate(2-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-32 | source:ols:CHEBI18276-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18276 | context_only | Active native dihydrogen identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |
| source-33 | source:ols:CHEBI30616-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616 | context_only | Active native ATP(4-) identity and definition re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class definitions do not establish exact assay protonation, catalytic flux or whole-cell phenotype. |

## Limits And Additional Notes

- The graph is a representative composite across separate E. coli preparations. Purified proteins,partially purified fractions,extracts,genetics,culture products and established reaction definitions retain distinct evidence tiers.
- Knappe1969 distinguishes activation from catalysis and measures a combined acetyl-product pool. Current P09373 is a reviewed reference,not proof of exact equality to the historical stock or structural fragment.
- Fox1986 is abstract-only. Detailed AckA kinetics and isolated forward assay conditions are unavailable; the ATP-forming direction uses established reaction chemistry plus native GO and independent culture context.
- Pta reverse-direction CoA-release assays are distinct from its acetate-assimilation rescue. AdhE cofactor turnover does not independently quantify every product; its filament mutant retains activity. LdhA evidence uses extracts and source-assigned chirality with article unit/incubation discrepancies.
- Ppc-associated succinate entry is represented at pathway level. Gokarn2000 calculated fluxes and ATP yields are model-derived; residual products and Zhang2011 evolved E. coli C routes prevent universal gene necessity or transfer of exact pathways to K12.
- FHL preparations have variable component retention. Isotope/culture gas evidence does not establish proton pumping or ATP synthesis. Headspace oxygen and medium pH are not intracellular measurements.
- Ten full primary articles,one author abstract and 22 native identities are registered,including 11 verified same-day reuses. Publication remains pending; successful Drive sharing is not claimed. Failed access pages and empty bodies are retained privately and excluded as scientific sources.
- An initial read-only excerpt preview found four wording mismatches,which were corrected before the private graph canary. All 49 selected excerpt occurrences must match original text case-sensitively; each primary source contributes at most 25 quoted words.
- Definition,hierarchy,canonical examples,REVIEWED status and old history are preserved without a new complete review of inherited overview citations. Exact remaining accessions,residual routes,downstream succinate steps,energy coupling and other lineages remain OPEN. Scientific assessment is author self-review.
- The first registration failed before library import because local helper metadata confused an open license with the rights enum and used an unsupported UTC timestamp spelling. The failed attempt is retained; rights/license fields and equivalent UTC timestamps were corrected without modifying original bytes or acquisition instants.
- The first private graph audit reported one inherited missing snippet at evidence[1]. The unchanged source entry and exact maintained baseline row were verified. Maintained baseline comparison reports zero new findings; the inherited warning remains explicit and no baseline was changed.
- A second registration attempt rejected the query-bearing archived Bunch PDF URL before import. Its exact acquisition URL is retained; the canonical library record uses the query-free public endpoint required by its schema. Remaining paper and artifact metadata are preflighted with the same pinned validator before ingestion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T220311Z-mixedacid-reaction-branches-and-assay-boundaries
kind: record
repository: culturebotai/TraitMech
title: 'Mixed-acid fermentation: reaction branches and assay boundaries'
started_at: '2026-12-11T20:19:24Z'
finished_at: '2026-12-11T22:03:11Z'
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
summary: Reaction-level pyruvate, acetate, ethanol, lactate and FHL branches retain
  distinct preparations and evidence tiers, with bounded Ppc-associated succinate
  placement and corrected PflB family/activity grounding.
source:
  git_revision: ba300c7a0de48d7bf735b13134546b212f4574f2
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
  - path: .claude/skills/trait-priority/SKILL.md
    sha256: 8b0cac4b8a56a868965ef9a65db4a188af8ec90a06f44b431f9e5c96c2feb8c1
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 473d0c226059e304b2aff261b1ce16aa637aa24619b30d655082b7f1cb3c9d30
    role: context
  - path: app/dashboard/priority.json
    sha256: bcb0659b181fbacb1dfeb4f2aec876ad952702cd47eed3e95dd39eeb71677de2
    role: context
  - path: app/discussions/data.js
    sha256: 63ccf288f1511c004c8507a8256a295c976fc292743832c06d21c3823ec2bd74
    role: context
  - path: data/traits/metabolism/fermentation.yaml
    sha256: 9cf0339d8854fac011b7c10de38a819cc88f1c4cf63ced68c7c34ffae4d294c2
    role: context
  - path: data/traits/metabolism/metabolism.yaml
    sha256: 3075426b0b6ce34b064ea16b6aaf0dee6ef701d076b1b6afdbc007c52cc05783
    role: context
  - path: data/traits/metabolism/mixed_acid_fermentation.yaml
    sha256: db01d31f9f5817aba8ad15ab533dd24be93d42c46cfc9c1852c2a40a5e8f5fb8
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
  - path: history/records/iodate_respiration/2026-09-15T035345Z-codex-4bddaf.yaml
    sha256: f381527827218e931d0870077c63301f0f32dc25a6f909d69d7775172ce62755
    role: context
  - path: history/records/mixed_acid_fermentation/2026-12-11T213706Z-codex-874380.yaml
    sha256: b948877979e28e5025ef055dd508c536351b3a4ebe190fa53e78c688e49f3d3c
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: c0656f28fc98aed703862c91efb07b251dd96d05eb458cc07ebd60adafbd11ea
    role: context
  - path: pages/traits/metabolism/mixed_acid_fermentation.html
    sha256: 7f28fe5e991ea816ef83975f90c5a27c5e9fd4a259a1e3152eb5dee25961375e
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 049a141924dd9e93bd8b6e5e9cc68360c91e8bc5a15d1d83b057cb831f4f8ffc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 326d7e831a30069eb4162361bbf0898481730b7c50d1f792e3a9f02ae444ba31
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ce6bd08abc9f15177810ebf91e0bd7f62f1f310459bb876791c3aa9c0d852bc7
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b0210449db8125604424e756362f262f77b2bc856b2c9f0a5422abbd9fb8a310
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: d63d88b043f8869938dd59c9e86336113062ab4f0daca52515ec9bbdd35d6081
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9391e0806ca13434b2cf078bf7ef220f2a18701fd67d8a63ae0c7cea162ab118
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: d9748a23d218fd13c5d427598f5254698313521a66c0e8ad3f33125ac9fced7d
    role: context
  - path: research/mixedacid-causal-research-2026-12-11.md
    sha256: c45f6efe9554842c4b3028371aae55eb7a221e15a355897c6d752a22493d9c8f
    role: context
  - path: research/mixedacid-causal-sources-2026-12-11.json
    sha256: aa79f5a2e2c7aeaf2411b566bcee6bacc97b002610409687ef9cd117b064bee6
    role: context
  - path: research/traits/metabolism/mixed_acid_fermentation-deep-research-falcon.md
    sha256: aa8588c47da23560164c8c372f5c5b1962f10156d9d6a1554da8986a76a4f66d
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_iodate_respiration_trait.py
    sha256: 88a5a174543f73b87d358b5e7201d644dc4fb948428057dddca17e2200434314
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000027
  path: data/traits/metabolism/mixed_acid_fermentation.yaml
  label: mixed-acid fermentation
  kind: maintained
  ownership_note: Maintained TraitRecord; use guarded writer and both history layers.
scope:
  description: One graph with 33 nodes, 41 edges, one refreshed reference protein,
    seven new primary record-evidence entries, one OPEN discussion, both history layers
    and affected products.
  selection: Existing microbiology mixed-acid record selected after butanediol fermentation.
    Ten full primary articles, one author abstract and native identities support a
    representative composite. No paid research or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000027
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Definition,hierarchy,canonical examples,REVIEWED status and prior history
    reason: Preserved; inherited overview citations were not newly assessed in full.
  - target: Exact remaining protein accessions,downstream succinate substeps,energy
      coupling and other lineages
    reason: Explicit OPEN gap; no universal or complete purified pathway reconstruction
      is claimed.
  - target: Fox1986 full Methods,raw data,unassessed supplements and figure pixels
      outside the retained visual scope
    reason: Fox1986 is author-abstract-only. Each source assessment identifies unavailable
      or unassessed material; these materials are not silently treated as checked.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just audit-uniprot --merge-existing --accession P09373
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000027
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000027
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public inputs match exact committed blobs.
  target_ids:
  - traitmech:000027
  command: uv run --offline python .temp/causal-20261210/inspect_mixedacid_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph scientific fields and search entry equal the record; other
    changed pages contain timestamp changes only.
  target_ids:
  - traitmech:000027
  command: uv run --offline python .temp/causal-20261210/verify_mixedacid_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: All 49 selected excerpt occurrences match native primary text case-sensitively
    after Unicode and whitespace normalization. Four read-only preview mismatches
    were corrected before the candidate canary. The first audit also exposed one unchanged
    inherited missing-snippet warning; exact baseline and original-entry equality
    were verified, and maintained comparison reports zero new findings without changing
    the baseline. Fox1986 is abstract-only; per-source totals are at most 25 quoted
    words.
  target_ids:
  - traitmech:000027
  command: uv run --offline --with beautifulsoup4==4.14.3 --with pymupdf==1.26.7 python
    .temp/causal-20261210/check_mixedacid_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Twenty-two native responses support active chemical identities, separate
    activities, the PflB family and current reviewed P09373 metadata; exact assay-stock
    equality is not claimed.
  target_ids:
  - traitmech:000027
  command: uv run --offline --with beautifulsoup4==4.14.3 --with pymupdf==1.26.7 python
    .temp/causal-20261210/check_mixedacid_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Maintained current-accession audit passed with zero findings.
  target_ids:
  - traitmech:000027
  command: uv run --offline python .temp/causal-20261210/run_mixedacid_canary_uniprot.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.3389/fmicb.2020.00233
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML
  accessed_at: '2026-12-11T21:21:07.270316Z'
  support: supports
  summary: 'Native complete primary XML: main Introduction, Methods, Results, Discussion,
    Tables1-4 and figure captions read. Figure pixels, supplementary PDF, proteomic
    spreadsheet and raw data not yet assessed. Genetic culture/ATP evidence is distinct
    from purified enzyme chemistry.'
  snapshot_sha256: c3e4ee9d44393214db5b1beeea15e2c5c91205a04ab7ee59f25b86d72564d954
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1073/pnas.1407927111
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4183296/
  accessed_at: '2026-12-11T21:22:05.969644Z'
  support: supports
  summary: Main primary text including Introduction, Results, Discussion, concluding
    remarks, Methods, Table1 and Figures1-7 captions assessed. Figure pixels, raw
    data and supplementary information not assessed.
  snapshot_sha256: e1bce930d53be3c7835716c0ac73a840e5bf84f1ec96b2dc35773cfcc5438569
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1007/s00216-020-02865-5
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7497492/fullTextXML
  accessed_at: '2026-12-11T21:22:05.972784Z'
  support: supports
  summary: Primary XML abstract, Experimental, both complete Results/Discussion sections,
    Conclusions and embedded figure captions assessed. Introductory literature survey,
    figure pixels, supplementary material and raw data not independently assessed.
  snapshot_sha256: 65aec51268a7cb9fcb1bcd3d556db6d511fd133fdb14c1315df9984ecfafe574
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1038/s41467-020-15214-y
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7080775/fullTextXML
  accessed_at: '2026-12-11T21:22:05.977744Z'
  support: supports
  summary: All scientific main text, Methods, Table1 and Figures1-6 captions assessed.
    Figure pixels, supplementary information, raw structures and independent structural
    reanalysis unassessed.
  snapshot_sha256: 475be3755be5e6d5457808e0b2ef63247257909046705d916570d16b2e0432ec
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1099/mic.0.001167
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9558352/fullTextXML
  accessed_at: '2026-12-11T21:22:05.981119Z'
  support: supports
  summary: Full Methods, Results, Discussion/conclusions and Figures1-7 captions assessed;
    introductory material consulted through public discovery. Figure pixels, supplementary
    information and raw time-series data unassessed.
  snapshot_sha256: 451b499c86e439c096a2c0b10636f157805a068603497f060af84287f2c79432
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1111/j.1742-4658.2010.07617.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1742-4658.2010.07617.x
  accessed_at: '2026-12-11T21:22:06.264929Z'
  support: supports
  summary: Complete ten-page main PDF text, Table1 and Figures1-6 captions assessed.
    PDF pages4, 5, 9 visually assessed for Table1, Figure5 and assay methods; other
    figure pixels, raw enzyme data and independent sequence/structure reanalysis unassessed.
  snapshot_sha256: 85a4e74d719d9dbc3806f08b2e03273c63fc420347646945a27c38c3a45cbd3e
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1099/00221287-143-1-187
  locator: https://web.archive.org/web/20240413213323if_/https://citeseerx.ist.psu.edu/document?repid=rep1&type=pdf&doi=3a8682e8e82420d231644594de28c3809dd143d8
  accessed_at: '2026-12-11T21:27:06.463256Z'
  support: supports
  summary: Complete nine-page main-paper scientific prose and Tables1-4 assessed through
    the PDF text layer, with visual checks of PDF pages2, 4, 6 for Methods, Table2,
    Figure1, Table3 and Figure3. The printed sequence/alignments were not independently
    reconstructed. Identity matches the primary publisher title, authors, year, volume
    and pages; acquisition is an archived CiteSeer institutional copy after failed
    publisher access, not a current publisher download.
  snapshot_sha256: f6bdb4db78973f1c3228f9b00b4bb2d9d7b6bbacb3bab9220e854752c0613c83
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1128/AEM.66.5.1844-1850.2000
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC101421/
  accessed_at: '2026-12-11T21:27:06.599157Z'
  support: supports
  summary: Complete main scientific text, Methods, Results, Discussion, Appendix,
    Tables1-6 and figure captions assessed through native PMC web text; downloaded
    native HTML identity independently verified. Figure pixels, raw chromatograms
    and independent flux-model fitting unassessed. The initial PDF endpoint response
    is challenge HTML and is rejected.
  snapshot_sha256: 7bcaba1e095d6b484f98e99791c5c25906611c3ca2c2d268fdae1e6dad2787b2
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1128/AEM.01971-10
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3020529/
  accessed_at: '2026-12-11T21:27:06.770187Z'
  support: supports
  summary: Abstract, complete Methods, Results, Discussion, Tables2-4 and associated
    figure captions assessed. Introductory survey, Table1 literature comparison, figure
    pixels, supplementary data and raw HPLC traces not assessed. DOI and PMID verified
    in native HTML; exact source URL verified against the acquisition log.
  snapshot_sha256: d1388ccd2b27bcbcdd5fc4110a20e6daeae0e52f3b0af43d00b4b5be2e71697c
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1111/j.1432-1033.1969.tb00775.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1969.tb00775.x
  accessed_at: '2026-12-11T21:27:07.054231Z'
  support: supports
  summary: Complete twelve-page primary PDF prose, Tables1-6 and Figures1-13 captions
    assessed. PDF pages2, 7, 11 visually assessed for assay methods, Figure6 product
    recovery, Figure7 cofactor/coupling dependence and Figure13 fractionation. Identity
    matches native Wiley DOI endpoint, title, authors, European Journal of Biochemistry11:316-327(1969).
    Raw fractionation data and independent protein identity/sequence reconstruction
    unassessed.
  snapshot_sha256: 05e141d991f8aee7ce5d2bbff2145e1ac72a0e839a69cd0a2523587ad7e28c72
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1016/S0021-9258(18)67045-0
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3020034%20AND%20SRC%3AMED&resultType=core&format=json
  accessed_at: '2026-12-11T21:27:07.055190Z'
  support: supports
  summary: Native Europe PMC MED3020034 bibliographic JSON and complete author abstract
    assessed. Full Methods, Results, tables, figures, exact strains and kinetic assay
    conditions unavailable. This is abstract-only evidence; not a full-text paper
    or an independently reproduced experiment.
  snapshot_sha256: 386840e086658e6c69ecc8f567623955006013426658047a54ade338854b3912
- evidence_id: source-12
  kind: database
  reference: source:uniprot:P09373-json
  locator: https://rest.uniprot.org/uniprotkb/P09373.json
  accessed_at: '2026-12-11T21:30:10.925329Z'
  support: context_only
  summary: Current reviewed K12 PflB reference at entry 219, sequence 2, 760residues,
    taxon83333, with InterProIPR005949 family cross-reference. Native metadata and
    catalytic annotation establish this reference; no exact equality to the historical
    Knappe preparation or a structural fragment is asserted. No organismal phenotype
    follows from a family hit alone.
  snapshot_sha256: 5079cadedae0f4879c59e9317e9ad69fd14bdd2598915bc2e7f80c312796fb63
- evidence_id: source-13
  kind: database
  reference: source:interpro:IPR005949-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005949/
  accessed_at: '2026-12-11T21:30:10.928358Z'
  support: context_only
  summary: Native formate-acetyltransferase1 family identity. The model excludes more
    distant putative formate-acetyltransferase2; family membership is distinct from
    directly assayed catalysis and organismal phenotype.
  snapshot_sha256: 84554bc7d4308c006720c108aed493cc0ec0488c4e786bac9d964be572a10acc
- evidence_id: source-14
  kind: database
  reference: source:ols:GO0008861-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008861
  accessed_at: '2026-12-11T21:30:10.929935Z'
  support: context_only
  summary: Active native formate C-acetyltransferase activity identity, definition
    and reference chemical form inspected. Activity is distinct from protein identity;
    chemical charge and stereochemistry do not establish exact assay speciation, flux
    or whole-cell phenotype.
  snapshot_sha256: 39b882155db35b7e6ef9c741d5b41c6546edf360253db71af2a3cca359246609
- evidence_id: source-15
  kind: database
  reference: source:ols:GO0008776-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776
  accessed_at: '2026-12-11T20:59:25.183773Z'
  support: context_only
  summary: Active native acetate kinase activity identity and definition re-inspected
    for the mixed-acid graph. Standard chemical forms and enzyme-class definitions
    do not establish exact assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: 5b76d72ed893ecbf97a79f2f4ba3f01381fab380d81827bfc34582e423af2e79
- evidence_id: source-16
  kind: database
  reference: source:ols:GO0008959-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008959
  accessed_at: '2026-12-11T20:59:25.185454Z'
  support: context_only
  summary: Active native phosphate acetyltransferase activity identity and definition
    re-inspected for the mixed-acid graph. Standard chemical forms and enzyme-class
    definitions do not establish exact assay protonation, catalytic flux or whole-cell
    phenotype.
  snapshot_sha256: f6f78148fa62d0f2bebcacef4584c378ca63b53d13046bea6bd63cc7908d4a12
- evidence_id: source-17
  kind: database
  reference: source:ols:CHEBI15361-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15361
  accessed_at: '2026-12-11T20:59:25.190880Z'
  support: context_only
  summary: Active native pyruvate identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: 5d0e53c801cd58a5d4fb40fc92a7ae1caa9c6fb083dc3d8903cce3c93e33b774
- evidence_id: source-18
  kind: database
  reference: source:ols:CHEBI15740-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15740
  accessed_at: '2026-12-11T21:30:10.931394Z'
  support: context_only
  summary: Active native formate identity, definition and reference chemical form
    inspected. Activity is distinct from protein identity; chemical charge and stereochemistry
    do not establish exact assay speciation, flux or whole-cell phenotype.
  snapshot_sha256: c96bd2d67b79b7bb418b3b019964c58f301aa9399000636a7b2bd5c941273703
- evidence_id: source-19
  kind: database
  reference: source:ols:CHEBI16004-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16004
  accessed_at: '2026-12-11T21:30:10.932636Z'
  support: context_only
  summary: Active native (R)-lactate identity, definition and reference chemical form
    inspected. Activity is distinct from protein identity; chemical charge and stereochemistry
    do not establish exact assay speciation, flux or whole-cell phenotype.
  snapshot_sha256: 2aa16c31fca3636daf70217ce386f85e362b2684b1d76657b3ba550b73e03329
- evidence_id: source-20
  kind: database
  reference: source:ols:CHEBI16236-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16236
  accessed_at: '2026-12-11T21:30:10.934059Z'
  support: context_only
  summary: Active native ethanol identity, definition and reference chemical form
    inspected. Activity is distinct from protein identity; chemical charge and stereochemistry
    do not establish exact assay speciation, flux or whole-cell phenotype.
  snapshot_sha256: 317a03ddbe5ccaa93aae3ceb23b35196df98d653da0e761aa290bd67ba7fe334
- evidence_id: source-21
  kind: database
  reference: source:ols:CHEBI57287-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57287
  accessed_at: '2026-12-11T21:30:10.935367Z'
  support: context_only
  summary: Active native coenzyme A(4-) identity, definition and reference chemical
    form inspected. Activity is distinct from protein identity; chemical charge and
    stereochemistry do not establish exact assay speciation, flux or whole-cell phenotype.
  snapshot_sha256: 781e554ec3adfab8f3a7ba615f582ae8b066bbcb27a09f3fea4bfcf82d7d0dee
- evidence_id: source-22
  kind: database
  reference: source:ols:CHEBI57288-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57288
  accessed_at: '2026-12-11T21:30:10.936696Z'
  support: context_only
  summary: Active native acetyl-CoA(4-) identity, definition and reference chemical
    form inspected. Activity is distinct from protein identity; chemical charge and
    stereochemistry do not establish exact assay speciation, flux or whole-cell phenotype.
  snapshot_sha256: 0aa0a79c001cf9d15a758c056d997ce762fa387e7d9c4acbd6e568b20b9547fa
- evidence_id: source-23
  kind: database
  reference: source:ols:CHEBI456216-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A456216
  accessed_at: '2026-12-11T21:30:10.938363Z'
  support: context_only
  summary: Active native ADP(3-) identity, definition and reference chemical form
    inspected. Activity is distinct from protein identity; chemical charge and stereochemistry
    do not establish exact assay speciation, flux or whole-cell phenotype.
  snapshot_sha256: 2391d12ceb17b2475ef7b12e6f8b1a0d7a00f1dbee575866383c9240cd27c694
- evidence_id: source-24
  kind: database
  reference: source:ols:CHEBI43474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A43474
  accessed_at: '2026-12-11T21:30:10.939806Z'
  support: context_only
  summary: Active native hydrogenphosphate identity, definition and reference chemical
    form inspected. Activity is distinct from protein identity; chemical charge and
    stereochemistry do not establish exact assay speciation, flux or whole-cell phenotype.
  snapshot_sha256: cbe0a9c2bb3f27df65109efe79cb84f644b5a8e2039ffcfdbfbdd1d75dda5d76
- evidence_id: source-25
  kind: database
  reference: source:ols:CHEBI58702-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58702
  accessed_at: '2026-12-11T21:30:10.941038Z'
  support: context_only
  summary: Active native phosphonatoenolpyruvate identity, definition and reference
    chemical form inspected. Activity is distinct from protein identity; chemical
    charge and stereochemistry do not establish exact assay speciation, flux or whole-cell
    phenotype.
  snapshot_sha256: 20cab572681f460da8bf3dc25cee0160c2c48ac5f349d8c1f232f6d81b2a6307
- evidence_id: source-26
  kind: database
  reference: source:ols:CHEBI30089-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089
  accessed_at: '2026-12-11T20:59:25.186445Z'
  support: context_only
  summary: Active native acetate identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: c746bb01aa92fe3e7dec17634cd63447c02d30c64dcbee8968d1b0fd225cc37a
- evidence_id: source-27
  kind: database
  reference: source:ols:CHEBI22191-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A22191
  accessed_at: '2026-12-11T20:59:25.187568Z'
  support: context_only
  summary: Active native acetyl phosphate(2-) identity and definition re-inspected
    for the mixed-acid graph. Standard chemical forms and enzyme-class definitions
    do not establish exact assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: 5721c531ea36977f69f5a409d59b6dec1a08a26e1aafa0816532916b31f5b75b
- evidence_id: source-28
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-11T20:59:25.188808Z'
  support: context_only
  summary: Active native carbon dioxide identity and definition re-inspected for the
    mixed-acid graph. Standard chemical forms and enzyme-class definitions do not
    establish exact assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
- evidence_id: source-29
  kind: database
  reference: source:ols:CHEBI57945-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57945
  accessed_at: '2026-12-11T20:59:25.191964Z'
  support: context_only
  summary: Active native NADH(2-) identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: a346e6aaa546216b9798fd8f58f4f9f67a76b4997384502ebdac110dae463217
- evidence_id: source-30
  kind: database
  reference: source:ols:CHEBI57540-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:57540
  accessed_at: '2026-12-11T20:59:25.193020Z'
  support: context_only
  summary: Active native NAD(1-) identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: 5a66b395c6a736017de3014d8bee86815110d2aa044d4e4d9df0a2683a3cf9c0
- evidence_id: source-31
  kind: database
  reference: source:ols:CHEBI30031-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30031
  accessed_at: '2026-12-11T20:59:25.194527Z'
  support: context_only
  summary: Active native succinate(2-) identity and definition re-inspected for the
    mixed-acid graph. Standard chemical forms and enzyme-class definitions do not
    establish exact assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: 678f611ccae15fba06ccef837754c191856e5f2dbd6ff02f69b88cb33a679f01
- evidence_id: source-32
  kind: database
  reference: source:ols:CHEBI18276-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18276
  accessed_at: '2026-12-11T20:59:25.196496Z'
  support: context_only
  summary: Active native dihydrogen identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: f7d397d8173862f8c448f1c00cf8595d93531a56b090becf85b33f3fa0ec3434
- evidence_id: source-33
  kind: database
  reference: source:ols:CHEBI30616-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30616
  accessed_at: '2026-12-11T20:59:25.198482Z'
  support: context_only
  summary: Active native ATP(4-) identity and definition re-inspected for the mixed-acid
    graph. Standard chemical forms and enzyme-class definitions do not establish exact
    assay protonation, catalytic flux or whole-cell phenotype.
  snapshot_sha256: 2974be07f9e496623b1e6bb04043547269bf3be7e601b4c9e1be1d8c92646cdf
assessments:
- assessment_id: pyruvate-cleavage
  area: graph
  topic: 'Edges 0-4: activated PFL reaction'
  outcome: supported
  summary: Partially purified K12 preparations distinguish active lyase from activation
    components. Formate is measured with an enzyme-coupled assay; acetyl-CoA plus
    acetyl phosphate is a combined pool with incomplete recovery. CoA dependence and
    coupling behavior support initial acetyl-CoA. No exact sequenced stock, modern
    radical mechanism or native E. coli coupling Pta is inferred.
  target_ids:
  - traitmech:000027
  evidence_ids:
  - source-10
  - source-12
  - source-13
- assessment_id: acetate-branch
  area: graph
  topic: 'Edges 5-14: separate Pta and AckA activities'
  outcome: supported
  summary: Recombinant Pta supports acetyl-phosphate formation through phosphate-dependent
    CoA release; its acetate-growth rescue addresses assimilation. Fox1986 reports
    purified acetate kinases only at author-abstract scope. AckA ATP-forming direction
    uses established reaction chemistry, checked GO identity and separate MG1655 genetic/culture
    context. ATP pools do not measure flux, and residual acetate prevents exclusive
    necessity.
  target_ids:
  - traitmech:000027
  evidence_ids:
  - source-6
  - source-11
  - source-1
  - source-16
  - source-15
- assessment_id: ethanol-branch
  area: graph
  topic: 'Edges 15-20: AdhE activity and aggregate products'
  outcome: supported
  summary: Purified K12 AdhE fractions show substrate-dependent NADH turnover and
    separate growth complementation. Individual products and intracellular channeling
    were not independently quantified. Filament disruption reduces but does not abolish
    forward activity; Methods/Results pH differences are not converted into exact
    condition claims.
  target_ids:
  - traitmech:000027
  evidence_ids:
  - source-4
- assessment_id: lactate-branch
  area: graph
  topic: 'Edges 21-25: LdhA and D-lactate'
  outcome: supported
  summary: Cloning, disruption and crude-extract cofactor assays support fermentative
    LdhA activity. The source assigns D specificity; NADH absorbance alone is not
    a chiral measurement. Article unit/incubation inconsistencies preclude exact rates.
    Residual activity and separate engineered E. coli C production constrain sole-enzyme
    necessity.
  target_ids:
  - traitmech:000027
  evidence_ids:
  - source-7
  - source-9
  - source-19
- assessment_id: formate-gas-branch
  area: graph
  topic: 'Edges 26-29: FHL-dependent gas formation'
  outcome: supported
  summary: Purified FHL preparations generate hydrogen from formate with variable
    component retention. Complementary isotope and fdhF-deletion culture experiments
    support carbon dioxide and hydrogen formation. No fixed complex stoichiometry,
    proton pumping, ATP synthesis or universal oxygen sensitivity is claimed.
  target_ids:
  - traitmech:000027
  evidence_ids:
  - source-2
  - source-5
- assessment_id: succinate-branch
  area: graph
  topic: 'Edges 30-32: Ppc-associated pathway entry'
  outcome: supported
  summary: ppc perturbations, native-gene complementation, coupled extract assays
    and fermentation HPLC support the representative branch. Heterologous pyruvate
    carboxylase and evolved E. coli C pathways remain distinct. Residual products,
    rich-medium carbon and model-derived flux/ATP values preclude universal necessity
    or isolated downstream-enzyme claims.
  target_ids:
  - traitmech:000027
  evidence_ids:
  - source-8
  - source-9
- assessment_id: pathway-and-physiology
  area: graph
  topic: 'Edges 33-40: pathway placement and phenotype'
  outcome: supported
  summary: Activity and branch placement combines preparation-specific biochemistry
    with culture product profiles and genetic perturbations. No single marker or metabolite
    confers the full phenotype. Medium pH is not cytoplasmic pH, headspace oxygen
    is not intracellular oxygen, and the old absolute oxygen block is removed. No
    fixed product ratio or complete cellular redox balance is asserted.
  target_ids:
  - traitmech:000027
  evidence_ids:
  - source-10
  - source-6
  - source-1
  - source-4
  - source-7
  - source-8
  - source-5
  - source-3
- assessment_id: native-grounding
  area: grounding
  topic: Family, activity, reference protein and chemical identities
  outcome: supported
  summary: Native InterPro identifies formate-acetyltransferase1 while GO:0008861
    identifies the separate activity. Reviewed P09373 is current at entry 219/sequence
    2 with 760 residues and K12 taxon; no historical-stock sequence equality is claimed.
    Six other proteins retain reviewed labels. Seventeen active chemical forms identify
    substrates/products without measuring exact assay ionization or flux.
  target_ids:
  - traitmech:000027
  evidence_ids:
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - source-18
  - source-19
  - source-20
  - source-21
  - source-22
  - source-23
  - source-24
  - source-25
  - source-26
  - source-27
  - source-28
  - source-29
  - source-30
  - source-31
  - source-32
  - source-33
- assessment_id: provenance-and-products
  area: provenance
  topic: Originals, acquisition limits and maintained validation
  outcome: supported
  summary: Thirty-three selected originals or native responses match immutable library
    objects, records and current receipts, including 11 same-day reuses. Empty local
    catalog checks and generic failed remote gets do not establish remote absence.
    Challenge pages and empty responses are excluded as science. Publication remains
    pending. Guarded writer, both history layers, regeneration, exact-source QC and
    a saved author self-review preserve the completed change.
  target_ids:
  - traitmech:000027
  evidence_ids:
  - source-10
  - source-6
  - source-11
  - source-1
  - source-4
  - source-7
  - source-8
  - source-9
  - source-2
  - source-5
  - source-3
findings: []
actions: []
links:
- research/mixedacid-causal-research-2026-12-11.md
- research/mixedacid-causal-sources-2026-12-11.json
- history/records/mixed_acid_fermentation/2026-12-11T213706Z-codex-874380.yaml
limitations:
- The graph is a representative composite across separate E. coli preparations. Purified
  proteins,partially purified fractions,extracts,genetics,culture products and established
  reaction definitions retain distinct evidence tiers.
- Knappe1969 distinguishes activation from catalysis and measures a combined acetyl-product
  pool. Current P09373 is a reviewed reference,not proof of exact equality to the
  historical stock or structural fragment.
- Fox1986 is abstract-only. Detailed AckA kinetics and isolated forward assay conditions
  are unavailable; the ATP-forming direction uses established reaction chemistry plus
  native GO and independent culture context.
- Pta reverse-direction CoA-release assays are distinct from its acetate-assimilation
  rescue. AdhE cofactor turnover does not independently quantify every product; its
  filament mutant retains activity. LdhA evidence uses extracts and source-assigned
  chirality with article unit/incubation discrepancies.
- Ppc-associated succinate entry is represented at pathway level. Gokarn2000 calculated
  fluxes and ATP yields are model-derived; residual products and Zhang2011 evolved
  E. coli C routes prevent universal gene necessity or transfer of exact pathways
  to K12.
- FHL preparations have variable component retention. Isotope/culture gas evidence
  does not establish proton pumping or ATP synthesis. Headspace oxygen and medium
  pH are not intracellular measurements.
- Ten full primary articles,one author abstract and 22 native identities are registered,including
  11 verified same-day reuses. Publication remains pending; successful Drive sharing
  is not claimed. Failed access pages and empty bodies are retained privately and
  excluded as scientific sources.
- An initial read-only excerpt preview found four wording mismatches,which were corrected
  before the private graph canary. All 49 selected excerpt occurrences must match
  original text case-sensitively; each primary source contributes at most 25 quoted
  words.
- Definition,hierarchy,canonical examples,REVIEWED status and old history are preserved
  without a new complete review of inherited overview citations. Exact remaining accessions,residual
  routes,downstream succinate steps,energy coupling and other lineages remain OPEN.
  Scientific assessment is author self-review.
- The first registration failed before library import because local helper metadata
  confused an open license with the rights enum and used an unsupported UTC timestamp
  spelling. The failed attempt is retained; rights/license fields and equivalent UTC
  timestamps were corrected without modifying original bytes or acquisition instants.
- The first private graph audit reported one inherited missing snippet at evidence[1].
  The unchanged source entry and exact maintained baseline row were verified. Maintained
  baseline comparison reports zero new findings; the inherited warning remains explicit
  and no baseline was changed.
- A second registration attempt rejected the query-bearing archived Bunch PDF URL
  before import. Its exact acquisition URL is retained; the canonical library record
  uses the query-free public endpoint required by its schema. Remaining paper and
  artifact metadata are preflighted with the same pinned validator before ingestion.
tags:
- microbiology
- fermentation
- primary-evidence
- reaction-boundaries
```
