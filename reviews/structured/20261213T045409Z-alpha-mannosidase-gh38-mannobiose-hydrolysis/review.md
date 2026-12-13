# Alpha-mannosidase: bacterial GH38 hydrolysis and diagnostic scope

- Review: 20261213T045409Z-alpha-mannosidase-gh38-mannobiose-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T03:57:05Z
- Finished UTC: 2026-12-13T04:54:09Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the representative bacterial GH38 alpha-1,3-mannobiose hydrolysis graph, exact substrate stereochemistry, whole-family grounding, current protein reference and coupled assay. Qualify the separate diagnostic cohort using its original pages and linked letter and reply.

## Scope And Provenance

Complete record, all six nodes and five edges, protein example, definition, citations, canonical examples, discussions, history and affected products.

Selection: One microbial enzyme-activity record; no whole-family or corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d0092790bf86e4eab8c2a1b2709fc17470071325.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000150 | data/traits/physiology/alpha_mannosidase_activity.yaml | maintained | alpha-mannosidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000150 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000150 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000150 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000150 | Rendered scientific fields agree; unchanged definition indexes, unrelated protein uses, mapping owners and ontology lock are preserved. The exact candidate report is byte-for-byte unchanged. |
| source-integrity | passed | True | traitmech:000150 | Twenty original objects and thirteen exact evidence occurrences verify locally; publication remains pending. |
| candidate-science | passed | True | traitmech:000150 | Focused maintained schema, graph, grounding, snippet and discussion checks passed. |
| focused-uniprot | passed | True | traitmech:000150 | Current Q99YP5 passed the live accession, taxon, entry-status and version audit. |

## Scientific And Domain Assessments

### Cellular phenotype and molecular function

identity: supported. Targets: traitmech:000150.

The unchanged definition describes cellular alpha-mannosidase production. Verified native GO:0004559 replaces the legacy IUBMB definition citation and grounds the molecular-function node, without asserting an equivalent organism phenotype. Identifier, parent and PROPOSED disposition are retained.

### Purified GH38 activity and exact mannobiose

graph: supported. Targets: traitmech:000150.

Graph alpha_mannosidase_hydrolysis_sketch edges 0–1 use primary recombinant SpGH38 activity against four linkage types. Significant activity was reported on alpha-1,3-mannobiose. CHEBI:53451 and PubChem 11013287 agree on stereochemical InChI, with nine defined centers and an unspecified reducing-end anomer. CHEBI:144332 lacks the required stereochemistry and was rejected. Neither the bounded name search nor this substrate assay establishes universal GH38 specificity.

### Coupled mannose readout and net chemistry

graph: supported. Targets: traitmech:000150.

Edges 2–3 distinguish measured mannose release from inferred water consumption and the neutral two-mannose balance. The four coupling enzymes, ATP and NADP are readout components. CHEBI:16024 avoids forcing the initial alpha anomer represented by CHEBI:28729. Assay temperature, buffer and zinc concentration are conditions, not universal optima or evidence of absolute zinc dependence. No directly measured product ratio or water incorporation is claimed.

### Whole-family label and domain correction

grounding: supported. Targets: traitmech:000150.

InterPro:IPR000602 describes the GH38 N-terminal domain. It is withdrawn from the whole-family protein node. Native CAZy and Q99YP5 support family membership; CAZy lies outside the maintained accepted protein-grounding prefixes. The node explicitly uses REVIEWED_LABEL_ONLY. This bounded decision does not assert that an exact identifier is globally absent, or assign alpha-1,3 specificity to every GH38 enzyme.

### Current reference, donor and expression construct

grounding: supported. Targets: traitmech:000150.

Current Q99YP5 is unreviewed entry 158/sequence 1, 901 residues, SPy_1604, taxon 301447 and proteome UP000000750. The primary paper describes S. pyogenes M1 GAS SF370 full-length protein with an N-terminal His6/3C tag expressed in E. coli BL21:DE3; inhibitor crystals used cleaved protein. Reference and length agreement do not authenticate the complete historical allele or demonstrate native localization.

### Comparative catalytic interpretation and glycan limits

completeness: supported. Targets: traitmech:000150.

Retaining chemistry, D125/D232 and conformational itineraries are comparative interpretation. The cited trapped intermediate is from Drosophila, not a direct bacterial intermediate experiment. Structural metal is described as presumed zinc. Intact Man9GlcNAc2 was not modified under tested conditions, while prior Bt3990 trimming allowed subsequent activity; minor alpha-1,6 activity on processed glycans was not formally excluded. Native nutrition, growth, localization and virulence remain unestablished. Inconsistent aryl-substrate wording and a suspect extinction coefficient were not encoded.

### Original clinical cohort and assay-dependent interpretation

evidence: supported. Targets: traitmech:000150.

Edge 4 and the Arcanobacterium example use the primary 138/139 result: 138 clinical isolates plus ATCC 9345 tested with the specified Rosco p-nitrophenyl substrate for 4 h at 35 C. Original pages include the positive L. monocytogenes ATCC 19111 control. The linked letter and authors reply explicitly qualify assay dependence and lack of species specificity. Their cited earlier experiments were not independently assessed. No GH38 assignment, universal species activity or growth mechanism is inferred.

### Original evidence, guarded curation and limitations

provenance: supported. Targets: traitmech:000150.

Twenty original objects and thirteen exact evidence occurrences verify. Original diagnostic and letter page scans supplied text after native PDF requests and maintained LBNL access ladders returned HTTP 403. One five-word excerpt was manually transcribed from verified pixels; no full OCR is claimed. Guarded writer/history, maintained products, live protein audit and source-commit QC passed. Library publication remains pending. Previously recorded CBORG budget errors were reread without new availability claims. No paid research, independent sign-off or status promotion.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1371/journal.pone.0009006; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1371%2Fjournal.pone.0009006&amp;format=json&amp;resultType=core&amp;pageSize=2 | supports | Complete native citation metadata, abstract, author list, identifiers, journal/pages, indexing and full-text links read. This object contains no full experimental Methods. DOI/PMID/PMCID concordant; source reports CC BY and open-access full text. |
| source-2 | doi:10.1371/journal.pone.0009006; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2815779/fullTextXML | supports | Native article identity/license and complete Results/Discussion subsections, Methods, Table1 and figure captions read; native abstract was independently read in citation metadata. Introduction, bibliography, original figure pixels, coordinates and raw data were not comprehensively assessed. |
| source-3 | source:uniprot:Q99YP5-json; https://rest.uniprot.org/uniprotkb/Q99YP5.json | context_only | Native accession, entry status/versions, protein existence, organism, genes, all comments/features/reference scopes, full sequence and all cross-references read. |
| source-4 | source:ols:GO0004559-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0004559 | context_only | Complete native OLS term response, definitions, synonyms, citations, cross-references and ontology identity read. |
| source-5 | source:interpro:IPR000602-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000602/ | context_only | Complete native InterPro response read, including domain type/name, narrative, hierarchy, PF01074, CAZy link, cross-references and bibliography metadata. |
| source-6 | doi:10.1128/jcm.32.3.854-855.1994; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjcm.32.3.854-855.1994&amp;format=json&amp;resultType=core&amp;pageSize=2 | supports | Complete native citation/abstract, authors, identifiers, journal/pages, indexing, full-text links and comment linkage read; detailed Methods and linked comment not yet assessed. |
| source-7 | source:cazy:GH38-html; https://www.cazy.org/GH38.html | context_only | Native family header, mechanism summary, all eight activity rows and footer inspected. GH38 is a whole glycoside hydrolase family with diverse activities, not a universal alpha-1,3-mannosidase. The family page reports retaining catalysis, an Asp nucleophile and proton donor not known. Family assignments alone do not establish an exact microbial mechanism. Q99YP5 membership is separately documented in native UniProt. Copyright is reserved; raw HTML is retained privately and no scripts were executed. |
| source-8 | source:ols:mannobiose-search-json; https://www.ebi.ac.uk/ols4/api/search?q=mannobiose&amp;ontology=chebi&amp;rows=100 | context_only | All nine returned objects of nine reported results were inspected for the query mannobiose in ChEBI, rows100. CHEBI144332 is a candidate 3-alpha-mannobiose requiring exact-object verification. CHEBI25164 and CHEBI36224 describe beta-1,4 connectivity and are not exact substitutes. This bounded spelling query does not establish exhaustive ontology absence. |
| source-9 | source:ols:CHEBI16024-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16024 | context_only | Complete native OLS object inspected. Active three-star CHEBI16024 is D-mannose, C6H12O6, charge0, without forcing an anomer or ring form. It is suitable for the liberated monosaccharide when the experimental initial anomer was not directly measured. |
| source-10 | source:ols:CHEBI28729-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:28729 | context_only | Complete native OLS object, including annotation, inspected. Active three-star CHEBI28729 is alpha-D-mannose/alpha-D-mannopyranose, with defined anomer and ring stereochemistry, C6H12O6, charge0. That specificity is not directly established by the bacterial coupled assay and should not be imposed on its product node. |
| source-11 | pmid:7852597; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7852597%20AND%20SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=2 | context_only | Complete native citation object inspected. A von Graevenitz, J Clin Microbiol1994;32(11):2883, PMID7852597, PMC264185, DOI10.1128/jcm.32.11.2883-.1994 is a Letter/Comment on Carlson and Kontiainen PMID7710479. No abstract is present. Its scientific argument cannot be inferred from citation metadata; full letter acquisition is pending. |
| source-12 | source:ncbi:taxon28264-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=28264 | context_only | Complete native XML inspected. Taxon28264 is Arcanobacterium haemolyticum at species rank, with Corynebacterium haemolyticum as synonym. Taxonomy does not establish every strain phenotype or a GH38 enzyme assignment. |
| source-13 | source:ols:CHEBI144332-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:144332 | context_only | Complete native OLS object inspected. Active two-star CHEBI144332 is named 3-alpha-Mannobiose, but its SMILES has no chiral specifications and its InChI omits stereochemical layers. Formula is C12H22O11 and charge0. The name alone does not establish an exact alpha-D-mannobiose structural grounding; this candidate is retained as a rejected exact-match route pending a more precise term. No global ontology-absence claim. |
| source-14 | source:ols:CHEBI53451-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:53451 | context_only | Complete native OLS object inspected. Active three-star CHEBI53451 defines two D-mannopyranose residues with an alpha-(1-&gt;3) linkage. Its SMILES, InChI and WURCS preserve nine specified centers with the reducing-end anomer unspecified. FormulaC12H22O11, charge0 and InChIKeyQIGJYVCQYDKYDW-VXSGSMIHSA-N match native PubChem11013287. This is a precise substrate-class grounding for the reported alpha-1,3-mannobiose assay, not authentication of an experimental chemical lot. |
| source-15 | source:pubchem:CID11013287-json; https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/11013287/JSON | context_only | Native CID, all computed property records, stereochemical declarations and count object inspected. CID11013287 has formulaC12H22O11, nine defined atom stereocenters and one undefined center. Its standard InChI and InChIKey exactly match CHEBI53451. The unspecified reducing-end anomer is appropriate; a fixed alpha reducing end is not imposed. Coordinate arrays and every atom/bond row were not independently audited. |
| source-16 | source:pmc:PMC263142-page854-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/be3c/263142/7129b899aa0a/jcm00003-0284.png | supports | Original page854 pixels read in full, including citation, abstract and Methods. The139 A.haemolyticum strains comprise138 clinical isolates and control ATCC9345. Bacteria were grown48h at35C in5%CO2 on horse blood agar, then suspended in0.25mL saline and tested with Rosco p-nitrophenyl-alpha-D-mannopyranoside tablets, final1mg/mL,4h at35C in air. McFarland2 and6 inocula were compared in a subset;88 A.haemolyticum strains used only McFarland2. Two independent readers had no discrepant interpretations. Positive tubes were yellow, negative tubes clear. These conditions concern the diagnostic assay, not purified SpGH38; no GH38 family identity is established. |
| source-17 | source:pmc:PMC263142-page855-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/be3c/263142/861223314e6d/jcm00003-0285.png | supports | Original page855 pixels read in full, including Table1, footnote, discussion and reference list. Table1 reports A.haemolyticum138/139 positive, A.pyogenes0/30, Corynebacterium0/25, E.rhusiopathiae0/1, L.monocytogenes ATCC 19111: 1/1 and R.equi0/1. The authors combine enzyme activity with colony morphology, beta-hemolysis, Gram stain, catalase and reverse CAMP for identification. This is cohort-level evidence, not universal species activity or a unique taxonomic marker. Referenced earlier papers were not independently reviewed. |
| source-18 | source:pmc:PMC264185-html; https://pmc.ncbi.nlm.nih.gov/articles/PMC264185/ | context_only | Native article citation, author, DOI/PMID/PMCID, link to Carlson1994, original page2883 image/PDF links and selected bibliography read. The scientific letter text is in the page image and is not present as ordinary HTML prose. Bibliography entries are leads, not independently verified scientific evidence. No scripts executed. |
| source-19 | source:pmc:PMC264185-page2883-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/77c4/264185/7366a7d97f35/jcm00011-0265.png | supports | Original page2883 pixels read in full: von Graevenitz letter, Carlson/Kontiainen authors reply and both reference lists. The letter warns that diagnostic sensitivity depends on the test system and that activity is not specific to A.haemolyticum. Its API ZYM negative results and other-species positive examples summarize cited studies, which were not independently inspected. The reply notes culture, inoculum, timing and substrate effects, contrasting API ZYM6-Br-2-naphthyl-alpha-D-mannopyranoside with Rosco nitrophenyl-alpha-D-mannopyranoside, and retains the Rosco assay as an additional test for the bacteria actually examined. Neither text identifies a GH38 protein or establishes universal species activity. |
| source-20 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water identity, definition, H2O formula, zero formal charge and full InChI read. Water is the chemically inferred input for alpha-1,3-mannobiose hydrolysis, not independently measured consumption in the SpGH38 coupled mannose assay. The original provider retrieval timestamp remains unknown. |

## Limits And Additional Notes

- Author self-review without independent or human scientific sign-off. No paid research or status promotion.
- Suits et al. 2010 native citation/abstract, complete Results/Discussion and Methods, Table 1 and figure captions were read. Introduction, bibliography, original figure pixels, coordinates and raw data were not comprehensively assessed. The native XML license URI specifies CC BY 4.0.
- Current Q99YP5 is unreviewed, entry version 158, sequence version 1, 901 residues, SPy_1604, taxon 301447 and proteome UP000000750. The paper describes full-length SF370 protein with an N-terminal His6/3C tag expressed in E. coli BL21:DE3; inhibitor crystals used cleaved protein. No complete experimental allele authentication or sequence alignment is claimed.
- The primary coupled assay detects liberated D-mannose through NADPH at 340 nm. Four coupling enzymes, ATP and NADP belong to the readout. Water input and the two-mannose balance are chemical interpretation, without directly measured product ratio, water incorporation or initial product anomer. Assay conditions include 37 C, 100 mM MOPS pH 7.0, 0.1 mM ZnSO4, BSA and 0.2 micromolar SpGH38; these are not universal optima or proof of absolute metal dependence.
- CHEBI:53451 and PubChem 11013287 share a stereochemical InChI, with nine defined centers and an unspecified reducing-end anomer. CHEBI:144332 has a suggestive name but omits stereochemistry and was rejected as an exact structural grounding. CHEBI:16024 avoids forcing an unmeasured product anomer. The bounded mannobiose name query returned nine entries but missed the precise term; it is not an exhaustive ontology search.
- InterPro:IPR000602 denotes only the GH38 N-terminal domain. Native CAZy and UniProt support whole-family membership, but CAZy is outside the maintained accepted protein-grounding prefixes. The whole-family node is explicitly reviewed label-only. This bounded decision does not assert that an exact family identifier is globally absent or that all GH38 enzymes share this substrate specificity.
- Retaining chemistry, D125/D232 roles and conformational itineraries are comparative interpretation. The cited trapped intermediate comes from Drosophila work, not a direct bacterial observation. Structural metal is described as presumed zinc. No new bacterial mutagenesis, elementary reaction intermediate or universal oligomerization claim is made.
- Intact Man9GlcNAc2 was not modified under the tested conditions; Bt3990 pretreatment enabled subsequent cleavage. The authors could not formally exclude minor alpha-1,6 activity on processed glycans. Localization, host-glycan nutrition, growth and virulence remain unestablished. Inconsistent aryl-substrate wording and a suspect MU extinction coefficient were not used for numerical claims.
- Original Carlson and Kontiainen pages 854–855 and the linked von Graevenitz letter plus authors reply on page 2883 were visually inspected. The 138/139 diagnostic result includes 138 clinical isolates and one type-strain control and applies to the specified Rosco assay. The letter and reply establish assay-system dependence and lack of species specificity. Their cited earlier experiments were not independently reviewed. This cohort does not identify a GH38 protein or demonstrate carbohydrate-supported growth.
- Primary diagnostic/comment PDF requests and the maintained LBNL access ladders returned HTTP 403; publicly linked original PMC page scans were acquired instead. Native comment HTML supplied its scan link. A five-word excerpt was manually transcribed and verified against page pixels; no full OCR is claimed. Metadata and native scans retain distinct identifiers and provenance.
- Twenty original source objects and local library records verify; thirteen evidence occurrences match case-sensitively after documented normalization or visual transcription. Library publication remains pending, not shared. Empty catalog lists and failed gets do not establish remote absence. Previously recorded CBORG tavily, valency and context7 budget failures were reread without new calls or a new service-availability claim.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T045409Z-alpha-mannosidase-gh38-mannobiose-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Alpha-mannosidase: bacterial GH38 hydrolysis and diagnostic scope'
started_at: '2026-12-13T03:57:05Z'
finished_at: '2026-12-13T04:54:09Z'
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
summary: Assess the representative bacterial GH38 alpha-1,3-mannobiose hydrolysis
  graph, exact substrate stereochemistry, whole-family grounding, current protein
  reference and coupled assay. Qualify the separate diagnostic cohort using its original
  pages and linked letter and reply.
source:
  git_revision: d0092790bf86e4eab8c2a1b2709fc17470071325
  state: git_commit
  inputs:
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: da8896328a0fd6cc92f1adf0d8be8980d0ddd41f3172c7936f2c7f119b293ac1
    role: context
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
    sha256: c5b366d1438a9d03867be926f8dca6142ec12c8f104284d84f03a385fac857f7
    role: context
  - path: app/dashboard/priority.json
    sha256: 9498810bd7c0dd090e38ef1363b242dee874cd2f88672ff755c4c5f429f44e20
    role: context
  - path: app/discussions/data.js
    sha256: 6586c80086c8a612fc6d45e3107799f5c6d3de23a8215df1a6d67469b2401d36
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/alpha_mannosidase_activity.yaml
    sha256: a577a1024cc4b22263266640cdf21d8346a58c6e7d557cb8ed48880eeadad517
    role: target
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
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
  - path: history/records/alpha_mannosidase_activity/2026-12-13T043312Z-codex-8695de.yaml
    sha256: bd5c2f110a02889c0ff96d6183992f3a1b282c6ab28fed02a1bf2b9314ba3fb4
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 261130386dbcdd910476d763a80516c35079892dcc7c89cb60f2640693c511d6
    role: context
  - path: pages/category/physiology.html
    sha256: 487249bda2127d706ae7cb1299cb6a69bbd42d1e07e85191cf6e19f18ce1a967
    role: context
  - path: pages/data/traits.json
    sha256: 198becaee4d40c7a6938051ad9325df2fdb091001f3f288840ac12b92598586c
    role: context
  - path: pages/traits/physiology/alpha_mannosidase_activity.html
    sha256: 2ebb4e951dad2831b8f71f29b6c3eef91b17e3c1cf8c2efa67b0d10cdd4b9a71
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: c0e368c7a1119a6c49d4f18f7b8a41e22ff781c7e938a18871b7373a9f9f4727
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: b601c0f793b71d94a20bd3b678c9a15a3f0143317ec7d8392df46d58afa62ac2
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: bf7158c433c19a8961bafe1d9be8fbf4c01db1a2e431d1496f12c6d2e3c12724
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a2bfe8f7235719c2d486988ecd8249cc358ebb4e399b5eca510b8a7958b1ba17
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: efa704ac62181bb053c3489469592a6208bdc3f626efdfa26372a5c34e935673
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 1c5a6c15079c16444d3f3fd139ad9a5650c55683534a0124a4b087514be5d96a
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: c56ad51ebf9b6504b2865e44035dc0bb61fa76847a2b0eef1b9b1cdd94f48d14
    role: context
  - path: research/alpha_mannosidase_activity-causal-research-2026-12-13.md
    sha256: e8bb65f16f73cca210512c4b95dc2d9a8ec1c04a53b6b4409e3b7601788cf9eb
    role: context
  - path: research/alpha_mannosidase_activity-causal-sources-2026-12-13.json
    sha256: a47fb5e0f98a1a4e273cb58f12fc46b1eda4631fdf99326d05e3c99fde3c9697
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
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- target_id: traitmech:000150
  path: data/traits/physiology/alpha_mannosidase_activity.yaml
  label: alpha-mannosidase activity
  kind: maintained
  ownership_note: Guarded curation of one physiology record and required provenance/products;
    identifier, definition wording, phenotype parent and PROPOSED disposition retained.
scope:
  description: Complete record, all six nodes and five edges, protein example, definition,
    citations, canonical examples, discussions, history and affected products.
  selection: One microbial enzyme-activity record; no whole-family or corpus completion
    claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000150
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected experimental material
    reason: Original Suits figure pixels, coordinates and raw data, full Introduction/bibliography
      and earlier experiments cited in the diagnostic letter were not comprehensively
      assessed.
  - target: Other mannosidase mechanisms and native physiology
    reason: No universal family specificity or established localization, host-glycan
      nutrition, growth or virulence claim.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000150
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000150
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000150
  command: uv run --offline python .temp/causal-20261210/inspect_aman_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific fields agree; unchanged definition indexes, unrelated
    protein uses, mapping owners and ontology lock are preserved. The exact candidate
    report is byte-for-byte unchanged.
  target_ids:
  - traitmech:000150
  command: uv run --offline python .temp/causal-20261210/verify_aman_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twenty original objects and thirteen exact evidence occurrences verify
    locally; publication remains pending.
  target_ids:
  - traitmech:000150
  command: uv run --offline python .temp/causal-20261210/verify_aman_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained schema, graph, grounding, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000150
  command: uv run --offline python .temp/causal-20261210/check_aman_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current Q99YP5 passed the live accession, taxon, entry-status and version
    audit.
  target_ids:
  - traitmech:000150
  command: uv run --offline python .temp/causal-20261210/run_aman_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1371/journal.pone.0009006
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1371%2Fjournal.pone.0009006&format=json&resultType=core&pageSize=2
  accessed_at: '2026-12-13T03:58:58.939836Z'
  support: supports
  summary: Complete native citation metadata, abstract, author list, identifiers,
    journal/pages, indexing and full-text links read. This object contains no full
    experimental Methods. DOI/PMID/PMCID concordant; source reports CC BY and open-access
    full text.
  snapshot_sha256: 24d3b4a0bb181b3831224a14d9493bea97ba97113f62ba3c0a2e360a170c99e1
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1371/journal.pone.0009006
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2815779/fullTextXML
  accessed_at: '2026-12-13T04:03:26.004049Z'
  support: supports
  summary: Native article identity/license and complete Results/Discussion subsections,
    Methods, Table1 and figure captions read; native abstract was independently read
    in citation metadata. Introduction, bibliography, original figure pixels, coordinates
    and raw data were not comprehensively assessed.
  snapshot_sha256: 1c270fc9fbb85fe2a47ece9bf09787ef6e77756590279c7f1cf1613fb787cb52
- evidence_id: source-3
  kind: database
  reference: source:uniprot:Q99YP5-json
  locator: https://rest.uniprot.org/uniprotkb/Q99YP5.json
  accessed_at: '2026-12-13T04:03:26.348770Z'
  support: context_only
  summary: Native accession, entry status/versions, protein existence, organism, genes,
    all comments/features/reference scopes, full sequence and all cross-references
    read.
  snapshot_sha256: 417d67817f3a2cf7f63ab005072a177a36e16f5fe0358696ae78b0308066f174
- evidence_id: source-4
  kind: database
  reference: source:ols:GO0004559-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0004559
  accessed_at: '2026-12-13T04:03:26.668387Z'
  support: context_only
  summary: Complete native OLS term response, definitions, synonyms, citations, cross-references
    and ontology identity read.
  snapshot_sha256: 1683a7d648b3772fa66e0a99b19698e3fe2f3c1bd753f0db838355d40c340b6d
- evidence_id: source-5
  kind: database
  reference: source:interpro:IPR000602-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR000602/
  accessed_at: '2026-12-13T04:03:27.032129Z'
  support: context_only
  summary: Complete native InterPro response read, including domain type/name, narrative,
    hierarchy, PF01074, CAZy link, cross-references and bibliography metadata.
  snapshot_sha256: f89f87b523e4e2a5f3b75b84b61e785783f178908666435b333ad19f80c06394
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/jcm.32.3.854-855.1994
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjcm.32.3.854-855.1994&format=json&resultType=core&pageSize=2
  accessed_at: '2026-12-13T04:03:27.351006Z'
  support: supports
  summary: Complete native citation/abstract, authors, identifiers, journal/pages,
    indexing, full-text links and comment linkage read; detailed Methods and linked
    comment not yet assessed.
  snapshot_sha256: ef63791f666c619c2052d9198046f871596388d152814d1f2d8740d86b233694
- evidence_id: source-7
  kind: database
  reference: source:cazy:GH38-html
  locator: https://www.cazy.org/GH38.html
  accessed_at: '2026-12-13T04:11:45.272198Z'
  support: context_only
  summary: Native family header, mechanism summary, all eight activity rows and footer
    inspected. GH38 is a whole glycoside hydrolase family with diverse activities,
    not a universal alpha-1,3-mannosidase. The family page reports retaining catalysis,
    an Asp nucleophile and proton donor not known. Family assignments alone do not
    establish an exact microbial mechanism. Q99YP5 membership is separately documented
    in native UniProt. Copyright is reserved; raw HTML is retained privately and no
    scripts were executed.
  snapshot_sha256: 1c967f66610d5618e07bf347d381e5fe021aec445afe4f0e886548aced245792
- evidence_id: source-8
  kind: search
  reference: source:ols:mannobiose-search-json
  locator: https://www.ebi.ac.uk/ols4/api/search?q=mannobiose&ontology=chebi&rows=100
  accessed_at: '2026-12-13T04:11:45.274564Z'
  support: context_only
  summary: All nine returned objects of nine reported results were inspected for the
    query mannobiose in ChEBI, rows100. CHEBI144332 is a candidate 3-alpha-mannobiose
    requiring exact-object verification. CHEBI25164 and CHEBI36224 describe beta-1,4
    connectivity and are not exact substitutes. This bounded spelling query does not
    establish exhaustive ontology absence.
  snapshot_sha256: 51d198ebaad87338e6d5c35404d0a102ca79c2152a0a4e228b0ce47e8f55f6c3
  search_scope: The bounded OLS ChEBI mannobiose query returned nine entries, all
    assessed. It missed CHEBI:53451, which was discovered through PubChem and then
    directly verified. No global absence claim.
- evidence_id: source-9
  kind: database
  reference: source:ols:CHEBI16024-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16024
  accessed_at: '2026-12-13T04:11:45.276687Z'
  support: context_only
  summary: Complete native OLS object inspected. Active three-star CHEBI16024 is D-mannose,
    C6H12O6, charge0, without forcing an anomer or ring form. It is suitable for the
    liberated monosaccharide when the experimental initial anomer was not directly
    measured.
  snapshot_sha256: 8a56339cbe25d61e0b8874ef9612cefde4fcf382c2c6ea2d0350c2efee31ab2f
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI28729-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:28729
  accessed_at: '2026-12-13T04:11:45.278718Z'
  support: context_only
  summary: Complete native OLS object, including annotation, inspected. Active three-star
    CHEBI28729 is alpha-D-mannose/alpha-D-mannopyranose, with defined anomer and ring
    stereochemistry, C6H12O6, charge0. That specificity is not directly established
    by the bacterial coupled assay and should not be imposed on its product node.
  snapshot_sha256: 49de3081c067193f32b65a594ccba6c7a44f7e1084a252d975f167b5c261405b
- evidence_id: source-11
  kind: database
  reference: pmid:7852597
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A7852597%20AND%20SRC%3AMED&format=json&resultType=core&pageSize=2
  accessed_at: '2026-12-13T04:11:45.281101Z'
  support: context_only
  summary: Complete native citation object inspected. A von Graevenitz, J Clin Microbiol1994;32(11):2883,
    PMID7852597, PMC264185, DOI10.1128/jcm.32.11.2883-.1994 is a Letter/Comment on
    Carlson and Kontiainen PMID7710479. No abstract is present. Its scientific argument
    cannot be inferred from citation metadata; full letter acquisition is pending.
  snapshot_sha256: af77684ac898bbfd3a5280bf58a564556331f62bebfc9c295e0cfc814a4fa2d5
- evidence_id: source-12
  kind: database
  reference: source:ncbi:taxon28264-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=28264
  accessed_at: '2026-12-13T04:11:45.283107Z'
  support: context_only
  summary: Complete native XML inspected. Taxon28264 is Arcanobacterium haemolyticum
    at species rank, with Corynebacterium haemolyticum as synonym. Taxonomy does not
    establish every strain phenotype or a GH38 enzyme assignment.
  snapshot_sha256: 42c7b043f3d34372f6d333beb8523d1f3e43d3c92ddde0f33c7d7c993ac9484a
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI144332-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:144332
  accessed_at: '2026-12-13T04:15:06.463988Z'
  support: context_only
  summary: Complete native OLS object inspected. Active two-star CHEBI144332 is named
    3-alpha-Mannobiose, but its SMILES has no chiral specifications and its InChI
    omits stereochemical layers. Formula is C12H22O11 and charge0. The name alone
    does not establish an exact alpha-D-mannobiose structural grounding; this candidate
    is retained as a rejected exact-match route pending a more precise term. No global
    ontology-absence claim.
  snapshot_sha256: 4d6544427c0939df58cec577682390533f079ace54928dfcb7dd87d6d7b8dce3
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI53451-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:53451
  accessed_at: '2026-12-13T04:18:46.142297Z'
  support: context_only
  summary: Complete native OLS object inspected. Active three-star CHEBI53451 defines
    two D-mannopyranose residues with an alpha-(1->3) linkage. Its SMILES, InChI and
    WURCS preserve nine specified centers with the reducing-end anomer unspecified.
    FormulaC12H22O11, charge0 and InChIKeyQIGJYVCQYDKYDW-VXSGSMIHSA-N match native
    PubChem11013287. This is a precise substrate-class grounding for the reported
    alpha-1,3-mannobiose assay, not authentication of an experimental chemical lot.
  snapshot_sha256: fb3392e7158484d9aefc1f69ab1f2ed4bc8a71a7b583f16c71ec43e8084abc98
- evidence_id: source-15
  kind: database
  reference: source:pubchem:CID11013287-json
  locator: https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/11013287/JSON
  accessed_at: '2026-12-13T04:18:46.145121Z'
  support: context_only
  summary: Native CID, all computed property records, stereochemical declarations
    and count object inspected. CID11013287 has formulaC12H22O11, nine defined atom
    stereocenters and one undefined center. Its standard InChI and InChIKey exactly
    match CHEBI53451. The unspecified reducing-end anomer is appropriate; a fixed
    alpha reducing end is not imposed. Coordinate arrays and every atom/bond row were
    not independently audited.
  snapshot_sha256: 9a08e86799a76e128594ae9767b280df55428595ebda0f429432aac580b1303c
- evidence_id: source-16
  kind: primary_source
  reference: source:pmc:PMC263142-page854-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/be3c/263142/7129b899aa0a/jcm00003-0284.png
  accessed_at: '2026-12-13T04:18:46.148088Z'
  support: supports
  summary: Original page854 pixels read in full, including citation, abstract and
    Methods. The139 A.haemolyticum strains comprise138 clinical isolates and control
    ATCC9345. Bacteria were grown48h at35C in5%CO2 on horse blood agar, then suspended
    in0.25mL saline and tested with Rosco p-nitrophenyl-alpha-D-mannopyranoside tablets,
    final1mg/mL,4h at35C in air. McFarland2 and6 inocula were compared in a subset;88
    A.haemolyticum strains used only McFarland2. Two independent readers had no discrepant
    interpretations. Positive tubes were yellow, negative tubes clear. These conditions
    concern the diagnostic assay, not purified SpGH38; no GH38 family identity is
    established.
  snapshot_sha256: 49bcc5e59f8161de02f495cf357af0021f3c302f8ba7a4696c31a64af591200a
- evidence_id: source-17
  kind: primary_source
  reference: source:pmc:PMC263142-page855-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/be3c/263142/861223314e6d/jcm00003-0285.png
  accessed_at: '2026-12-13T04:18:46.150607Z'
  support: supports
  summary: 'Original page855 pixels read in full, including Table1, footnote, discussion
    and reference list. Table1 reports A.haemolyticum138/139 positive, A.pyogenes0/30,
    Corynebacterium0/25, E.rhusiopathiae0/1, L.monocytogenes ATCC 19111: 1/1 and R.equi0/1.
    The authors combine enzyme activity with colony morphology, beta-hemolysis, Gram
    stain, catalase and reverse CAMP for identification. This is cohort-level evidence,
    not universal species activity or a unique taxonomic marker. Referenced earlier
    papers were not independently reviewed.'
  snapshot_sha256: 974beac2997450b816e64931547719d6999885725653f525927da2372e66c342
- evidence_id: source-18
  kind: database
  reference: source:pmc:PMC264185-html
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC264185/
  accessed_at: '2026-12-13T04:18:46.153679Z'
  support: context_only
  summary: Native article citation, author, DOI/PMID/PMCID, link to Carlson1994, original
    page2883 image/PDF links and selected bibliography read. The scientific letter
    text is in the page image and is not present as ordinary HTML prose. Bibliography
    entries are leads, not independently verified scientific evidence. No scripts
    executed.
  snapshot_sha256: c1cc18b3b72b8d22149ea038c3158c6cb44076567b42b15398ed133b27a8443c
- evidence_id: source-19
  kind: primary_source
  reference: source:pmc:PMC264185-page2883-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/77c4/264185/7366a7d97f35/jcm00011-0265.png
  accessed_at: '2026-12-13T04:19:42.675060Z'
  support: supports
  summary: 'Original page2883 pixels read in full: von Graevenitz letter, Carlson/Kontiainen
    authors reply and both reference lists. The letter warns that diagnostic sensitivity
    depends on the test system and that activity is not specific to A.haemolyticum.
    Its API ZYM negative results and other-species positive examples summarize cited
    studies, which were not independently inspected. The reply notes culture, inoculum,
    timing and substrate effects, contrasting API ZYM6-Br-2-naphthyl-alpha-D-mannopyranoside
    with Rosco nitrophenyl-alpha-D-mannopyranoside, and retains the Rosco assay as
    an additional test for the bacteria actually examined. Neither text identifies
    a GH38 protein or establishes universal species activity.'
  snapshot_sha256: 7feef4927518228b9859f083f52877fb1bba6988653b869337aee8a48ac7d7f3
- evidence_id: source-20
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T04:19:42.313540Z'
  support: context_only
  summary: Native water identity, definition, H2O formula, zero formal charge and
    full InChI read. Water is the chemically inferred input for alpha-1,3-mannobiose
    hydrolysis, not independently measured consumption in the SpGH38 coupled mannose
    assay. The original provider retrieval timestamp remains unknown.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
assessments:
- assessment_id: identity
  area: identity
  topic: Cellular phenotype and molecular function
  outcome: supported
  summary: The unchanged definition describes cellular alpha-mannosidase production.
    Verified native GO:0004559 replaces the legacy IUBMB definition citation and grounds
    the molecular-function node, without asserting an equivalent organism phenotype.
    Identifier, parent and PROPOSED disposition are retained.
  target_ids:
  - traitmech:000150
  evidence_ids:
  - source-4
  - source-2
  - source-6
- assessment_id: enzyme-substrate
  area: graph
  topic: Purified GH38 activity and exact mannobiose
  outcome: supported
  summary: Graph alpha_mannosidase_hydrolysis_sketch edges 0–1 use primary recombinant
    SpGH38 activity against four linkage types. Significant activity was reported
    on alpha-1,3-mannobiose. CHEBI:53451 and PubChem 11013287 agree on stereochemical
    InChI, with nine defined centers and an unspecified reducing-end anomer. CHEBI:144332
    lacks the required stereochemistry and was rejected. Neither the bounded name
    search nor this substrate assay establishes universal GH38 specificity.
  target_ids:
  - traitmech:000150
  evidence_ids:
  - source-2
  - source-14
  - source-15
  - source-13
  - source-8
- assessment_id: water-product
  area: graph
  topic: Coupled mannose readout and net chemistry
  outcome: supported
  summary: Edges 2–3 distinguish measured mannose release from inferred water consumption
    and the neutral two-mannose balance. The four coupling enzymes, ATP and NADP are
    readout components. CHEBI:16024 avoids forcing the initial alpha anomer represented
    by CHEBI:28729. Assay temperature, buffer and zinc concentration are conditions,
    not universal optima or evidence of absolute zinc dependence. No directly measured
    product ratio or water incorporation is claimed.
  target_ids:
  - traitmech:000150
  evidence_ids:
  - source-2
  - source-4
  - source-9
  - source-10
  - source-20
  - source-14
- assessment_id: family
  area: grounding
  topic: Whole-family label and domain correction
  outcome: supported
  summary: InterPro:IPR000602 describes the GH38 N-terminal domain. It is withdrawn
    from the whole-family protein node. Native CAZy and Q99YP5 support family membership;
    CAZy lies outside the maintained accepted protein-grounding prefixes. The node
    explicitly uses REVIEWED_LABEL_ONLY. This bounded decision does not assert that
    an exact identifier is globally absent, or assign alpha-1,3 specificity to every
    GH38 enzyme.
  target_ids:
  - traitmech:000150
  evidence_ids:
  - source-5
  - source-7
  - source-3
- assessment_id: protein
  area: grounding
  topic: Current reference, donor and expression construct
  outcome: supported
  summary: Current Q99YP5 is unreviewed entry 158/sequence 1, 901 residues, SPy_1604,
    taxon 301447 and proteome UP000000750. The primary paper describes S. pyogenes
    M1 GAS SF370 full-length protein with an N-terminal His6/3C tag expressed in E.
    coli BL21:DE3; inhibitor crystals used cleaved protein. Reference and length agreement
    do not authenticate the complete historical allele or demonstrate native localization.
  target_ids:
  - traitmech:000150
  evidence_ids:
  - source-3
  - source-2
  - source-1
- assessment_id: mechanism
  area: completeness
  topic: Comparative catalytic interpretation and glycan limits
  outcome: supported
  summary: Retaining chemistry, D125/D232 and conformational itineraries are comparative
    interpretation. The cited trapped intermediate is from Drosophila, not a direct
    bacterial intermediate experiment. Structural metal is described as presumed zinc.
    Intact Man9GlcNAc2 was not modified under tested conditions, while prior Bt3990
    trimming allowed subsequent activity; minor alpha-1,6 activity on processed glycans
    was not formally excluded. Native nutrition, growth, localization and virulence
    remain unestablished. Inconsistent aryl-substrate wording and a suspect extinction
    coefficient were not encoded.
  target_ids:
  - traitmech:000150
  evidence_ids:
  - source-2
  - source-1
  - source-7
- assessment_id: diagnostic
  area: evidence
  topic: Original clinical cohort and assay-dependent interpretation
  outcome: supported
  summary: 'Edge 4 and the Arcanobacterium example use the primary 138/139 result:
    138 clinical isolates plus ATCC 9345 tested with the specified Rosco p-nitrophenyl
    substrate for 4 h at 35 C. Original pages include the positive L. monocytogenes
    ATCC 19111 control. The linked letter and authors reply explicitly qualify assay
    dependence and lack of species specificity. Their cited earlier experiments were
    not independently assessed. No GH38 assignment, universal species activity or
    growth mechanism is inferred.'
  target_ids:
  - traitmech:000150
  evidence_ids:
  - source-6
  - source-16
  - source-17
  - source-11
  - source-18
  - source-19
  - source-12
- assessment_id: provenance
  area: provenance
  topic: Original evidence, guarded curation and limitations
  outcome: supported
  summary: Twenty original objects and thirteen exact evidence occurrences verify.
    Original diagnostic and letter page scans supplied text after native PDF requests
    and maintained LBNL access ladders returned HTTP 403. One five-word excerpt was
    manually transcribed from verified pixels; no full OCR is claimed. Guarded writer/history,
    maintained products, live protein audit and source-commit QC passed. Library publication
    remains pending. Previously recorded CBORG budget errors were reread without new
    availability claims. No paid research, independent sign-off or status promotion.
  target_ids:
  - traitmech:000150
  evidence_ids:
  - source-2
  - source-3
  - source-16
  - source-17
  - source-19
findings: []
actions: []
links:
- research/alpha_mannosidase_activity-causal-sources-2026-12-13.json
- research/alpha_mannosidase_activity-causal-research-2026-12-13.md
- history/records/alpha_mannosidase_activity/2026-12-13T043312Z-codex-8695de.yaml
limitations:
- Author self-review without independent or human scientific sign-off. No paid research
  or status promotion.
- Suits et al. 2010 native citation/abstract, complete Results/Discussion and Methods,
  Table 1 and figure captions were read. Introduction, bibliography, original figure
  pixels, coordinates and raw data were not comprehensively assessed. The native XML
  license URI specifies CC BY 4.0.
- Current Q99YP5 is unreviewed, entry version 158, sequence version 1, 901 residues,
  SPy_1604, taxon 301447 and proteome UP000000750. The paper describes full-length
  SF370 protein with an N-terminal His6/3C tag expressed in E. coli BL21:DE3; inhibitor
  crystals used cleaved protein. No complete experimental allele authentication or
  sequence alignment is claimed.
- The primary coupled assay detects liberated D-mannose through NADPH at 340 nm. Four
  coupling enzymes, ATP and NADP belong to the readout. Water input and the two-mannose
  balance are chemical interpretation, without directly measured product ratio, water
  incorporation or initial product anomer. Assay conditions include 37 C, 100 mM MOPS
  pH 7.0, 0.1 mM ZnSO4, BSA and 0.2 micromolar SpGH38; these are not universal optima
  or proof of absolute metal dependence.
- CHEBI:53451 and PubChem 11013287 share a stereochemical InChI, with nine defined
  centers and an unspecified reducing-end anomer. CHEBI:144332 has a suggestive name
  but omits stereochemistry and was rejected as an exact structural grounding. CHEBI:16024
  avoids forcing an unmeasured product anomer. The bounded mannobiose name query returned
  nine entries but missed the precise term; it is not an exhaustive ontology search.
- InterPro:IPR000602 denotes only the GH38 N-terminal domain. Native CAZy and UniProt
  support whole-family membership, but CAZy is outside the maintained accepted protein-grounding
  prefixes. The whole-family node is explicitly reviewed label-only. This bounded
  decision does not assert that an exact family identifier is globally absent or that
  all GH38 enzymes share this substrate specificity.
- Retaining chemistry, D125/D232 roles and conformational itineraries are comparative
  interpretation. The cited trapped intermediate comes from Drosophila work, not a
  direct bacterial observation. Structural metal is described as presumed zinc. No
  new bacterial mutagenesis, elementary reaction intermediate or universal oligomerization
  claim is made.
- Intact Man9GlcNAc2 was not modified under the tested conditions; Bt3990 pretreatment
  enabled subsequent cleavage. The authors could not formally exclude minor alpha-1,6
  activity on processed glycans. Localization, host-glycan nutrition, growth and virulence
  remain unestablished. Inconsistent aryl-substrate wording and a suspect MU extinction
  coefficient were not used for numerical claims.
- Original Carlson and Kontiainen pages 854–855 and the linked von Graevenitz letter
  plus authors reply on page 2883 were visually inspected. The 138/139 diagnostic
  result includes 138 clinical isolates and one type-strain control and applies to
  the specified Rosco assay. The letter and reply establish assay-system dependence
  and lack of species specificity. Their cited earlier experiments were not independently
  reviewed. This cohort does not identify a GH38 protein or demonstrate carbohydrate-supported
  growth.
- Primary diagnostic/comment PDF requests and the maintained LBNL access ladders returned
  HTTP 403; publicly linked original PMC page scans were acquired instead. Native
  comment HTML supplied its scan link. A five-word excerpt was manually transcribed
  and verified against page pixels; no full OCR is claimed. Metadata and native scans
  retain distinct identifiers and provenance.
- Twenty original source objects and local library records verify; thirteen evidence
  occurrences match case-sensitively after documented normalization or visual transcription.
  Library publication remains pending, not shared. Empty catalog lists and failed
  gets do not establish remote absence. Previously recorded CBORG tavily, valency
  and context7 budget failures were reread without new calls or a new service-availability
  claim.
tags:
- microbiology
- alpha-mannosidase
- gh38
- mannobiose-hydrolysis
```
