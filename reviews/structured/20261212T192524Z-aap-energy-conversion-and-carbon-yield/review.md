# Aerobic anoxygenic phototrophy: membrane energy conversion and conditional carbon yield

- Review: 20261212T192524Z-aap-energy-conversion-and-carbon-yield
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T18:35:57Z
- Finished UTC: 2026-12-12T19:25:24Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess separate OCh114 membrane/ATP evidence and NAP1 carbon-yield/respiration responses while preserving the auxiliary-energy definition and organic-carbon requirement. Retain the boundaries between direct endpoints, mechanistic interpretations, reference proteins and unresolved quantitative coupling.

## Scope And Provenance

The complete 11-node,13-edge graph, retained definition/hierarchy, NAP1 example, new OCh114 PufM reference, evidence, discussions, history and affected products.

Selection: One complete physiology record; no target sampling or edits to related trait records.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 451fddc3e5b3d89a8e4cf2b40801b44c071c0d3b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000194 | data/traits/physiology/aerobic_anoxygenic_phototrophy.yaml | maintained | aerobic anoxygenic phototrophy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000194 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000194 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000194 | The declared public review inputs match exact committed regular-file blobs. |
| derived-products | passed | True | traitmech:000194 | Rendered graph and search entries match the record. Unrelated protein uses, definition, mapping owners and ontology lock are preserved; affected reports were regenerated. |
| source-integrity | passed | True | traitmech:000194 | Nineteen originals and immutable local library records were verified. Publication receipts were pending; no pending object is reported as shared. |
| candidate-science | passed | True | traitmech:000194 | Eighteen exact excerpt occurrences, graph and predicate semantics, anchors, snippet quality and corpus type compatibility passed without validator or baseline changes. |
| focused-uniprot | passed | True | traitmech:000194 | P26279 passed the maintained live audit with zero findings. It is an OCh114 component reference, not a whole-complex identity or historical-stock authentication. |

## Scientific And Domain Assessments

### Auxiliary light energy and required organic carbon

identity: supported. Targets: traitmech:000194.

The retained definition and parent relations concern an aerobic anoxygenic photoheterotrophic functional trait. Native Hauruseu and2024 background passages support auxiliary energy and external organic-carbon dependence. Polyphyly is not a lineage claim. The exact-xref discussion remains open; no exact ontology equivalence or status promotion is added.

### OCh114 complex and corrected M-chain reference

grounding: supported. Targets: traitmech:000194.

The reviewed-label-only complex remains taxon agnostic. P26279 is a reviewed330-aa OCh114 PufM reference at entry155/sequence1, taxon375451. Liebetanz identifies puf structural products and rescue by a multigene2.728-kbp fragment; this does not isolate PufM-specific causality. The abstract reports331 residues while UniProt flags older alternative initiation. The current reference is not an authenticated historical stock sequence or a NAP1 example. Detailed rescue controls outside the abstract were not assessed.

### Direct endpoints and inferred chemiosmotic coupling

graph: supported. Targets: traitmech:000194.

Light/apparatus-to-energization and energization-to-proton-motive-force edges are bounded by OCh114 proton measurements and the authors electrochemical-potential interpretation. The PMF-to-ATP edge is an explicit coupling interpretation across separate assays; CCCP was tested on proton translocation, not in a paired ATP intervention. Direct light-to-ATP and process-to-product edges use pH and luciferase endpoints. Intact cells and chromatophores, aerobic/anaerobic comparisons and pH antimycin inhibition are kept distinct. Neither dark oxidative ATP formation nor ATPase/adenylate-kinase assays establishes a named ATP synthase complex, full carrier cycle or universal stoichiometry.

### NAP1 conditional yield versus growth and ATP flux

evidence: supported. Targets: traitmech:000194.

Organic-substrate input and incorporation-to-biomass edges represent net carbon yield. Light contributes conditionally: glutamate responds differently from pyruvate at high irradiance. Glutamate/pyruvate chemostats and dark-glucose flasks differ in geometry. Growth rate fixed by dilution is distinct from yield, and analytical samples are not asserted as independent cultures. The glucose oxygen-consumption response is direct; fluorescence-derived electron flow, assumed36 BChl-a/RC and a near-one-for-one low-light relation are not direct ATP flux. Carbon sparing is an interpretation of separate endpoints, not a matched same-cell ATP/carbon balance. Minor bicarbonate incorporation and genome-proposed carboxylases do not establish autotrophic growth or enzyme-resolved flux.

### Native acquisition coverage and bounded empty query

evidence: supported. Targets: traitmech:000194.

All five original Okamura PNG pages and their figures were inspected; the HTML is an index/abstract rather than a full textual transcription. The challenge response and403 PDF result were rejected and not imported as PDFs. Hauruseu main text/captions/equation were read without figure pixels or supplements. Liebetanz and Koblizek are complete-abstract evidence. The exact NAP1 UniProt gene-symbol query returned no entries; fuzzy taxon substitutions were rejected. The native genome-announcement abstract reports a photosynthesis cluster, so the empty query cannot establish biological absence.

### Incident light, organic molecules and process/product identities

grounding: supported. Targets: traitmech:000194.

CHEBI:50860 supports organic molecular input rather than a measured carbon quantity. ATP and ATP biosynthesis use active reference identities without cellular-speciation or flux claims. PATO:0001717 denotes emission intensity and is removed from incident light locally. Proton motive force and biomass identifiers remain explicit repository proposal placeholders; METPO:1007503 denotes reducing power and is not substituted for a gradient. Global mapping owners and full locked ontology inputs remain unchanged.

### Representative mechanism with explicit unresolved causal details

completeness: supported. Targets: traitmech:000194.

The graph replaces a missing-protein rationale with a source-backed representative apparatus/energy mechanism and separate physiological carbon responses. Protein presence is not the sole basis for mechanistic status. The whole graph is scoped to identified organisms and preparations, with every edge evaluated. Universal irradiance benefits, oxygen thresholds, QA-redox explanation, enzyme identity for ATP synthesis, complete budgets and direct carboxylase causality remain unasserted and are recorded in an anchored discussion.

### Guarded mutation, exact products and publication state

provenance: supported. Targets: traitmech:000194.

Nineteen originals and eighteen exact quotation occurrences were verified with immutable library records and pending publication receipts. Native access limits, reuse and proposal semantics are preserved. The guarded writer, per-record event, append-only repository history, nineteen maintained preparation commands, focused P26279 audit, generated products and exact-source full QC passed. No paid call, independent review, status promotion or library-policy change occurred. Retained CBORG failures were respected without retries.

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
| source-5 | DOI:10.1128/jb.05845-11; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjb.05845-11&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native primary abstract and identity/access metadata inspected. Detailed methods, figures and raw data are outside this abstract assessment. |
| source-6 | DOI:10.1128/jb.168.3.1142-1146.1986; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3782035+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native primary abstract and identity/access metadata inspected. Detailed methods, figures and raw data are outside this abstract assessment. |
| source-7 | source:uniprot:taxon237727-puf-search-json-20261212; https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A237727%29+AND+%28%28gene%3ApufL%29+OR+%28gene%3ApufM%29%29&amp;format=json&amp;size=25 | context_only | Complete native JSON response for the exact taxon-and-gene-symbol query, including empty results and fuzzy suggestions. The response is a bounded lookup, not an exhaustive sequence/genome inventory. |
| source-8 | DOI:10.1128/jb.168.3.1142-1146.1986; https://pmc.ncbi.nlm.nih.gov/articles/PMC213614/ | supports | Native bibliographic metadata, abstract and five explicitly embedded original page-image links inspected. The full main text exists as scans and was visually inspected in separate PNG objects; this HTML is not represented as a complete textual transcription. The PDF endpoint returned a rejected non-PDF response; the separate Europe PMC PDF endpoint returned403. |
| source-9 | DOI:10.1128/jb.168.3.1142-1146.1986; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/ba66db11f799/jbacter00205-0102.png | supports | The entire original page1142 PNG was visually inspected, including journal/title/authors, abstract, Introduction and beginning of Methods. This is one original scanned page, not the unavailable PDF or a complete-paper assessment. |
| source-10 | DOI:10.1128/jb.168.3.1142-1146.1986; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/9aa8d83875b9/jbacter00205-0103.png | supports | Entire original scanned page1143 visually inspected, including all text, figures, captions and legends on that page. These original PNGs are distinct from the unavailable PDF. Raw data and externally cited experimental sources were not inspected. |
| source-11 | DOI:10.1128/jb.168.3.1142-1146.1986; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/6ba2ff51de22/jbacter00205-0104.png | supports | Entire original scanned page1144 visually inspected, including all text, figures, captions and legends on that page. These original PNGs are distinct from the unavailable PDF. Raw data and externally cited experimental sources were not inspected. |
| source-12 | DOI:10.1128/jb.168.3.1142-1146.1986; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/e7c32af5bdad/jbacter00205-0105.png | supports | Entire original scanned page1145 visually inspected, including all text, figures, captions and legends on that page. These original PNGs are distinct from the unavailable PDF. Raw data and externally cited experimental sources were not inspected. |
| source-13 | DOI:10.1128/jb.168.3.1142-1146.1986; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/506e6468c4e5/jbacter00205-0106.png | supports | Entire original scanned page1146 visually inspected, including all text, figures, captions and legends on that page. These original PNGs are distinct from the unavailable PDF. Raw data and externally cited experimental sources were not inspected. |
| source-14 | DOI:10.1186/s40168-024-01786-0; https://link.springer.com/article/10.1186/s40168-024-01786-0 | supports | Native citation identity, complete abstract, Introduction/Background, opening sampling-methods paragraph, and Rights and permissions paragraph inspected. Remaining detailed methods/results, figures, tables, supplements and underlying community data were not assessed. |
| source-15 | DOI:10.1186/s40793-024-00573-6; https://link.springer.com/article/10.1186/s40793-024-00573-6 | supports | Native citation identity, complete abstract, Introduction/Background, opening sampling-methods paragraph, and Rights and permissions paragraph inspected. Remaining detailed methods/results, figures, tables, supplements and underlying community data were not assessed. |
| source-16 | CHEBI:50860; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A50860 | context_only | Complete native term response inspected, including identity, definition, active status, synonyms and alternative IDs; linked hierarchy and individual substrate identities were not followed. |
| source-17 | GO:0006754; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006754 | context_only | Complete native term identity, definition, namespace, nonobsolete status, synonyms, annotations and citations inspected; linked hierarchy pages and cited originals were not acquired through this response. |
| source-18 | CHEBI:15422; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422 | context_only | Native identifier, active status, label, definition when present, formula, charge, stereochemical structure and cross-references inspected. The reference form does not establish measured assay speciation, concentration, flux or a balanced complete cellular reaction. |
| source-19 | source:obo:pato-2025-05-14-obo; https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo | context_only | Exact full PATO snapshot matches the unchanged lock. Selected PATO:0001717 stanza was read for identifier, label, definition, parent and obsolete flag; no manual review of all terms is claimed. |

## Limits And Additional Notes

- Author self-review; no independent/human scientific sign-off, status promotion, paid research, delegation, PR or merge.
- The preserved definition concerns auxiliary light energy with required organic carbon. The graph combines explicitly separate OCh114 membrane/ATP experiments and NAP1 carbon-limited physiology, not one reconstructed organism or complete ATP/carbon/redox budget.
- Okamura1986 was assessed through its native abstract/index and all five original scanned PNG pages1142-1146, including Figures1-5. No PDF was acquired: the native PDF endpoint returned a rejected HTML challenge and the EuropePMC PDF endpoint returned403. No challenge was executed; no raw data or externally cited experiments were assessed.
- OCh114 chromatophore proton uptake, reported intact-cell proton efflux, pH ATP measurement and luciferase ATP endpoints are distinct. The proton-motive-force interpretation is supported by proton/ionophore responses but separate voltage/pH contributions and coupling stoichiometry were not measured. CCCP was tested on proton translocation, not in a paired ATP-coupling assay. Antimycin inhibition belongs to the pH ATP assay. Dark NADH/succinate oxidative ATP formation, ATP hydrolysis and adenylate interconversion are separate experiments; they do not identify a named ATP synthase complex.
- The OCh114 oxygen requirement belongs to the tested preparations. Oxygen is not assigned as the photochemical donor or a universal AAP threshold. The proposed QA-reduction explanation for anaerobic failure remains unresolved and is not an edge.
- P26279 entry155/sequence1 is a reviewed330-aa OCh114 PufM reference, not the entire reaction center or an authenticated historical stock sequence. The Liebetanz1991 complete abstract reports331 residues and multigene-fragment rescue. Current UniProt warns about older alternative-initiation translations. No PufM-only intervention or detailed rescue-methods assessment is claimed.
- Hauruseu2012 native abstract and all main-text blocks, five figure captions and the BGE-equation HTML table were inspected. Figure pixels, supplementary FiguresS1-S3 and raw data were not assessed. Glutamate/pyruvate light-dark chemostats differ from the dark-glucose flask comparison. Biomass carbon yield is not growth rate fixed by dilution; analytical samples are not asserted to be independent cultures.
- The NAP1 light benefit depends on substrate and irradiance; high light inhibits glutamate-grown yield. Oxygen consumption, FRR-derived electron flow and biomass yield are separate readouts. The assumed36 BChl-a molecules per reaction center and near-one-for-one low-light relation do not measure ATP flux or universal stoichiometry. Carbon sparing is an interpretation; no same-cell energy/carbon balance is established. Minor radiobicarbonate incorporation is not autotrophic growth. Genome-proposed carboxylases, a malformed vitamin exponent and a questionable main-text percentage formula are not curated as measured mechanism.
- The exact current UniProt NAP1 taxon/pufL/pufM query returned an empty result with irrelevant fuzzy suggestions. This is a bounded annotation lookup, not biological absence. The Koblizek2011 native genome-announcement abstract reports a photosynthesis cluster; genomic annotation is not new measured catalytic flux or authentication of the2012 stock.
- Villena-Alemany2024 and Stojan2024 were inspected for native identity, complete abstract, Introduction/Background, opening sampling methods and rights. Their remaining detailed results/figures/data were not assessed. Their background supports terminology, not enzyme-specific causality from community correlations or neural-network associations.
- Registry identities support node semantics, not physiological flux. CHEBI:50860 denotes organic molecules rather than a carbon quantity; ATP uses CHEBI:15422 without a cellular-protonation claim. PATO:0001717 is an emission-intensity quality and is removed from incident light locally. METPO:1007500 and1007501 are repository proposal placeholders. Global mapping owners and locked ontology inputs are unchanged.
- 19 originals and immutable local library records were verified, with 19 publication receipts pending. Pending is not shared. Raw source bodies remain private. Empty local catalog results plus generic get exit1 do not establish remote absence; acquisition snapshots and terminal lookups are retained.
- CBORG Tavily/Valency/Context7 budget failures and the prior Elsevier429 were respected without retry. No library bounds, timeouts or pins changed; the earlier oversized full-ChEBI import remains outside current shared-source claims.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T192524Z-aap-energy-conversion-and-carbon-yield
kind: record
repository: culturebotai/TraitMech
title: 'Aerobic anoxygenic phototrophy: membrane energy conversion and conditional
  carbon yield'
started_at: '2026-12-12T18:35:57Z'
finished_at: '2026-12-12T19:25:24Z'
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
summary: Assess separate OCh114 membrane/ATP evidence and NAP1 carbon-yield/respiration
  responses while preserving the auxiliary-energy definition and organic-carbon requirement.
  Retain the boundaries between direct endpoints, mechanistic interpretations, reference
  proteins and unresolved quantitative coupling.
source:
  git_revision: 451fddc3e5b3d89a8e4cf2b40801b44c071c0d3b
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
    sha256: 3c5fec21d9cf2970303a6ac378ae22ee3dfebd7cd3ae7164f32dfa8710ac0cd8
    role: context
  - path: app/discussions/data.js
    sha256: 42acd8b005a5127cefe0536d07bf654ad44eaa80f158d97ded34877ad8dcb7e8
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/anoxygenic_photosynthesis.yaml
    sha256: 58dec8d6dcd9ed469638caa3c298ead876ecd06745e13079b253566c27601625
    role: context
  - path: data/traits/physiology/aerobic_anoxygenic_phototrophy.yaml
    sha256: 12ec6fa4d195c0061da57653d521526f0cfb3f53bcb8a9174aad15788260ad19
    role: target
  - path: data/traits/physiology/photoheterotrophic.yaml
    sha256: c02b56bf3ff5aad803c0efdb970ccb77978609c09c3a8a0c9d9171823a60d5e4
    role: context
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
  - path: history/records/aerobic_anoxygenic_phototrophy/2026-12-12T190731Z-codex-dfe93e.yaml
    sha256: 9335eeedd1a2dc270a3e4a88c4570d16100ebc166d6d7778c21885999caef0cd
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
    sha256: caa51fbfb5d1408affea5cc134e7286e9adc401e5a38b27591c5a208dc83f14c
    role: context
  - path: pages/category/physiology.html
    sha256: dd5d1bc0834f2e09b2d636d004a8dbf7059cc69a1da2a5a32a35deaf8cc7fffe
    role: context
  - path: pages/data/traits.json
    sha256: 2632510a39db9ce057bdb44f860139523657a3844f2e9783fb7697431ecba7db
    role: context
  - path: pages/traits/physiology/aerobic_anoxygenic_phototrophy.html
    sha256: 8303934fbb6a332ffcb34dc50a84bce4c7a912e0ad99d50cf7509bd25d897085
    role: context
  - path: proposals/metpo_traitmech_v3/metpo_proposal_classes_robot.tsv
    sha256: 1a1cc789782cfae195c1fc81ddaf848d06d162c7434d94cceb66838de98ab6fa
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: cfbe24d4a120539293c9e5a12c474e63bc977ef3d50dd80e38ec6193bb3cb58c
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 8c73e574378a06e5e8ce1120a8b494ea61564d2067448ce2170ef4862921ee6f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: ff578e42422bc887e03f2b12791750b57898bc0765b1edb4e6482cd8f9eef7b4
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c2a3e1efde81c147f38265f9030efbe9b2f7241d702a8e74dfbb4122a3dfe5b0
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 7e711b10ba69708b2668e6fbad4e4fd489a3d06c331b3d250fa8662f6df732f3
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 681510f414b3b60361bad9a8ac63883eecfcb403758a9fd1007a727da699c3d3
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
    sha256: 5e92f9801a44864673c066d6fdbc3609f9d4a27424f46919289eb81e2bf76909
    role: context
  - path: research/aerobic-anoxygenic-phototrophy-causal-research-2026-12-12.md
    sha256: 02622d7c867e8984af2268eb20b56af181803ee5df7e6fc8c76d61a144a8d938
    role: context
  - path: research/aerobic-anoxygenic-phototrophy-causal-sources-2026-12-12.json
    sha256: 3749577c2fc216f0043bc8bc58810368b652886d1cc22b5de2f1adc02f1d9a24
    role: context
  - path: research/traits/physiology/photoheterotrophic-deep-research-falcon.md
    sha256: 50952fdef6b1c63e9694827e080f18edc59f9d26e484ad245e50d7d3aa809446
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
- target_id: traitmech:000194
  path: data/traits/physiology/aerobic_anoxygenic_phototrophy.yaml
  label: aerobic anoxygenic phototrophy
  kind: maintained
  ownership_note: Authorized physiology-record curation through the guarded writer;
    definition, hierarchy, PROPOSED status and mapping owners preserved.
scope:
  description: The complete 11-node,13-edge graph, retained definition/hierarchy,
    NAP1 example, new OCh114 PufM reference, evidence, discussions, history and affected
    products.
  selection: One complete physiology record; no target sampling or edits to related
    trait records.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000194
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Complete AAP energy/carbon budget and universal mechanism
    reason: Distinct organisms/preparations are represented. ATP synthase identity,
      full electron-carrier cycle, quantitative coupling, carboxylase flux, exact
      oxygen threshold and same-cell ATP/carbon balance remain outside demonstrated
      scope.
  - target: Uninspected source material
    reason: No Okamura PDF/raw data, Liebetanz detailed full text, Hauruseu figure
      pixels/supplements/raw data, or detailed2024 community results were assessed.
      Original Okamura PNG pages were inspected in full.
  - target: Global incident-light mapping
    reason: The local emission-intensity grounding is retracted without changing the
      legacy corpus mapping owner.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000194
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000194
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The declared public review inputs match exact committed regular-file blobs.
  target_ids:
  - traitmech:000194
  command: uv run --offline python .temp/causal-20261210/inspect_aap_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entries match the record. Unrelated protein uses,
    definition, mapping owners and ontology lock are preserved; affected reports were
    regenerated.
  target_ids:
  - traitmech:000194
  command: uv run --offline python .temp/causal-20261210/verify_aap_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Nineteen originals and immutable local library records were verified. Publication
    receipts were pending; no pending object is reported as shared.
  target_ids:
  - traitmech:000194
  command: uv run --offline python .temp/causal-20261210/verify_aap_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Eighteen exact excerpt occurrences, graph and predicate semantics, anchors,
    snippet quality and corpus type compatibility passed without validator or baseline
    changes.
  target_ids:
  - traitmech:000194
  command: uv run --offline python .temp/causal-20261210/check_aap_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: P26279 passed the maintained live audit with zero findings. It is an OCh114
    component reference, not a whole-complex identity or historical-stock authentication.
  target_ids:
  - traitmech:000194
  command: uv run --offline python .temp/causal-20261210/run_aap_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: DOI:10.1128/AEM.01747-12
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A22885759+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T19:04:36.238092Z'
  support: supports
  summary: Complete native primary abstract and identity/access metadata inspected.
    Full native main-text methods and results are assessed separately; abstract alone
    does not establish exact endpoints or enzyme assignments.
  snapshot_sha256: 27e6bc618061418a35a0b8cc74bcc66aa1a9f2a98140c07746c2776c780608d2
- evidence_id: source-2
  kind: primary_source
  reference: DOI:10.1128/AEM.01747-12
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3457121/
  accessed_at: '2026-12-12T19:04:36.240412Z'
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
  accessed_at: '2026-12-12T19:04:36.241201Z'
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
  accessed_at: '2026-12-12T19:04:36.241898Z'
  support: supports
  summary: Complete native primary abstract and identity/access metadata inspected.
    Detailed methods, figures and raw data are outside this abstract assessment.
  snapshot_sha256: 2dcfcb4fe108f42c9e0df6e0f01bc508d77e69e4226ddfdb76b3d0e0feec50dc
- evidence_id: source-5
  kind: primary_source
  reference: DOI:10.1128/jb.05845-11
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjb.05845-11&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T19:04:36.242583Z'
  support: supports
  summary: Complete native primary abstract and identity/access metadata inspected.
    Detailed methods, figures and raw data are outside this abstract assessment.
  snapshot_sha256: 03279dd5e8790be6ca8e9545de71aad139742d395860867182db870e47938708
- evidence_id: source-6
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A3782035+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T19:04:36.243273Z'
  support: supports
  summary: Complete native primary abstract and identity/access metadata inspected.
    Detailed methods, figures and raw data are outside this abstract assessment.
  snapshot_sha256: ebeda89d5f7718a5278272ec1a00e14d1ca290b3a49e3a13c8f041f2db89042f
- evidence_id: source-7
  kind: database
  reference: source:uniprot:taxon237727-puf-search-json-20261212
  locator: https://rest.uniprot.org/uniprotkb/search?query=%28organism_id%3A237727%29+AND+%28%28gene%3ApufL%29+OR+%28gene%3ApufM%29%29&format=json&size=25
  accessed_at: '2026-12-12T19:04:36.244371Z'
  support: context_only
  summary: Complete native JSON response for the exact taxon-and-gene-symbol query,
    including empty results and fuzzy suggestions. The response is a bounded lookup,
    not an exhaustive sequence/genome inventory.
  snapshot_sha256: e418df8b13880b1f2f7f24590c5e9aa456d82b23d652dcf0c8958510b9a8b529
- evidence_id: source-8
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC213614/
  accessed_at: '2026-12-12T19:04:36.245901Z'
  support: supports
  summary: Native bibliographic metadata, abstract and five explicitly embedded original
    page-image links inspected. The full main text exists as scans and was visually
    inspected in separate PNG objects; this HTML is not represented as a complete
    textual transcription. The PDF endpoint returned a rejected non-PDF response;
    the separate Europe PMC PDF endpoint returned403.
  snapshot_sha256: 1a3c136fe547ff20124adb4231f536a3269ec4376e67004dfb719875b9f815ac
- evidence_id: source-9
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/ba66db11f799/jbacter00205-0102.png
  accessed_at: '2026-12-12T19:04:36.248286Z'
  support: supports
  summary: The entire original page1142 PNG was visually inspected, including journal/title/authors,
    abstract, Introduction and beginning of Methods. This is one original scanned
    page, not the unavailable PDF or a complete-paper assessment.
  snapshot_sha256: ff08e2468ddeddacf7934acb6adbf286b8d5fad84949d11c263d624093ec5151
- evidence_id: source-10
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/9aa8d83875b9/jbacter00205-0103.png
  accessed_at: '2026-12-12T19:04:36.249628Z'
  support: supports
  summary: Entire original scanned page1143 visually inspected, including all text,
    figures, captions and legends on that page. These original PNGs are distinct from
    the unavailable PDF. Raw data and externally cited experimental sources were not
    inspected.
  snapshot_sha256: c5f21b61f3bbb65e4490bdaeba979f5a9ba1075564a3cef4631bfefc4f0a3a64
- evidence_id: source-11
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/6ba2ff51de22/jbacter00205-0104.png
  accessed_at: '2026-12-12T19:04:36.251391Z'
  support: supports
  summary: Entire original scanned page1144 visually inspected, including all text,
    figures, captions and legends on that page. These original PNGs are distinct from
    the unavailable PDF. Raw data and externally cited experimental sources were not
    inspected.
  snapshot_sha256: 786a4d20b6cc0faa5046b8915b4de54a7f4038d263e13be6f575912b42a67328
- evidence_id: source-12
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/e7c32af5bdad/jbacter00205-0105.png
  accessed_at: '2026-12-12T19:04:36.253122Z'
  support: supports
  summary: Entire original scanned page1145 visually inspected, including all text,
    figures, captions and legends on that page. These original PNGs are distinct from
    the unavailable PDF. Raw data and externally cited experimental sources were not
    inspected.
  snapshot_sha256: 2e83e88562a481716a4ce13811d1b01fe273dec8008ed3ca93d0547783192d35
- evidence_id: source-13
  kind: primary_source
  reference: DOI:10.1128/jb.168.3.1142-1146.1986
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ad70/213614/506e6468c4e5/jbacter00205-0106.png
  accessed_at: '2026-12-12T19:04:36.254444Z'
  support: supports
  summary: Entire original scanned page1146 visually inspected, including all text,
    figures, captions and legends on that page. These original PNGs are distinct from
    the unavailable PDF. Raw data and externally cited experimental sources were not
    inspected.
  snapshot_sha256: 83828c32d14e69bd79075a7178d00ae77cac156d9a833c6f7ee775ba6a144c3c
- evidence_id: source-14
  kind: primary_source
  reference: DOI:10.1186/s40168-024-01786-0
  locator: https://link.springer.com/article/10.1186/s40168-024-01786-0
  accessed_at: '2026-12-12T19:04:36.258935Z'
  support: supports
  summary: Native citation identity, complete abstract, Introduction/Background, opening
    sampling-methods paragraph, and Rights and permissions paragraph inspected. Remaining
    detailed methods/results, figures, tables, supplements and underlying community
    data were not assessed.
  snapshot_sha256: 85ed7c0ae4e35dae31c868731e7ec28a708a5bf7e1abdbd5e39859b62bba6ff8
- evidence_id: source-15
  kind: primary_source
  reference: DOI:10.1186/s40793-024-00573-6
  locator: https://link.springer.com/article/10.1186/s40793-024-00573-6
  accessed_at: '2026-12-12T19:04:36.263499Z'
  support: supports
  summary: Native citation identity, complete abstract, Introduction/Background, opening
    sampling-methods paragraph, and Rights and permissions paragraph inspected. Remaining
    detailed methods/results, figures, tables, supplements and underlying community
    data were not assessed.
  snapshot_sha256: 6144e513de7f7ff58249e06ddba8f310ce3c7114999105958db9c481a083d903
- evidence_id: source-16
  kind: database
  reference: CHEBI:50860
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A50860
  accessed_at: '2026-12-12T19:04:36.264244Z'
  support: context_only
  summary: Complete native term response inspected, including identity, definition,
    active status, synonyms and alternative IDs; linked hierarchy and individual substrate
    identities were not followed.
  snapshot_sha256: 0999cb485d40f723cb0daeb2756d898e961514f78e539be018632b483ee9f569
- evidence_id: source-17
  kind: database
  reference: GO:0006754
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006754
  accessed_at: '2026-12-12T19:04:36.265001Z'
  support: context_only
  summary: Complete native term identity, definition, namespace, nonobsolete status,
    synonyms, annotations and citations inspected; linked hierarchy pages and cited
    originals were not acquired through this response.
  snapshot_sha256: 758bdd7b81ddac30d75cb6e6d25e1d4cf9b77f70ad59ff4e74f45f56599220e0
- evidence_id: source-18
  kind: database
  reference: CHEBI:15422
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422
  accessed_at: '2026-12-12T19:04:36.265736Z'
  support: context_only
  summary: Native identifier, active status, label, definition when present, formula,
    charge, stereochemical structure and cross-references inspected. The reference
    form does not establish measured assay speciation, concentration, flux or a balanced
    complete cellular reaction.
  snapshot_sha256: 783618fc6890484fb381de57717b91035e1eed105e7f9f6598de0c3915cfa526
- evidence_id: source-19
  kind: database
  reference: source:obo:pato-2025-05-14-obo
  locator: https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo
  accessed_at: '2026-12-12T19:04:36.270967Z'
  support: context_only
  summary: Exact full PATO snapshot matches the unchanged lock. Selected PATO:0001717
    stanza was read for identifier, label, definition, parent and obsolete flag; no
    manual review of all terms is claimed.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
assessments:
- assessment_id: identity-and-scope
  area: identity
  topic: Auxiliary light energy and required organic carbon
  outcome: supported
  summary: The retained definition and parent relations concern an aerobic anoxygenic
    photoheterotrophic functional trait. Native Hauruseu and2024 background passages
    support auxiliary energy and external organic-carbon dependence. Polyphyly is
    not a lineage claim. The exact-xref discussion remains open; no exact ontology
    equivalence or status promotion is added.
  target_ids:
  - traitmech:000194
  evidence_ids:
  - source-1
  - source-14
  - source-15
- assessment_id: reaction-center-component
  area: grounding
  topic: OCh114 complex and corrected M-chain reference
  outcome: supported
  summary: The reviewed-label-only complex remains taxon agnostic. P26279 is a reviewed330-aa
    OCh114 PufM reference at entry155/sequence1, taxon375451. Liebetanz identifies
    puf structural products and rescue by a multigene2.728-kbp fragment; this does
    not isolate PufM-specific causality. The abstract reports331 residues while UniProt
    flags older alternative initiation. The current reference is not an authenticated
    historical stock sequence or a NAP1 example. Detailed rescue controls outside
    the abstract were not assessed.
  target_ids:
  - traitmech:000194
  evidence_ids:
  - source-3
  - source-4
  - source-9
- assessment_id: membrane-and-atp
  area: graph
  topic: Direct endpoints and inferred chemiosmotic coupling
  outcome: supported
  summary: Light/apparatus-to-energization and energization-to-proton-motive-force
    edges are bounded by OCh114 proton measurements and the authors electrochemical-potential
    interpretation. The PMF-to-ATP edge is an explicit coupling interpretation across
    separate assays; CCCP was tested on proton translocation, not in a paired ATP
    intervention. Direct light-to-ATP and process-to-product edges use pH and luciferase
    endpoints. Intact cells and chromatophores, aerobic/anaerobic comparisons and
    pH antimycin inhibition are kept distinct. Neither dark oxidative ATP formation
    nor ATPase/adenylate-kinase assays establishes a named ATP synthase complex, full
    carrier cycle or universal stoichiometry.
  target_ids:
  - traitmech:000194
  evidence_ids:
  - source-6
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
- assessment_id: carbon-yield-and-respiration
  area: evidence
  topic: NAP1 conditional yield versus growth and ATP flux
  outcome: supported
  summary: 'Organic-substrate input and incorporation-to-biomass edges represent net
    carbon yield. Light contributes conditionally: glutamate responds differently
    from pyruvate at high irradiance. Glutamate/pyruvate chemostats and dark-glucose
    flasks differ in geometry. Growth rate fixed by dilution is distinct from yield,
    and analytical samples are not asserted as independent cultures. The glucose oxygen-consumption
    response is direct; fluorescence-derived electron flow, assumed36 BChl-a/RC and
    a near-one-for-one low-light relation are not direct ATP flux. Carbon sparing
    is an interpretation of separate endpoints, not a matched same-cell ATP/carbon
    balance. Minor bicarbonate incorporation and genome-proposed carboxylases do not
    establish autotrophic growth or enzyme-resolved flux.'
  target_ids:
  - traitmech:000194
  evidence_ids:
  - source-1
  - source-2
- assessment_id: source-scope-and-negative-lookup
  area: evidence
  topic: Native acquisition coverage and bounded empty query
  outcome: supported
  summary: All five original Okamura PNG pages and their figures were inspected; the
    HTML is an index/abstract rather than a full textual transcription. The challenge
    response and403 PDF result were rejected and not imported as PDFs. Hauruseu main
    text/captions/equation were read without figure pixels or supplements. Liebetanz
    and Koblizek are complete-abstract evidence. The exact NAP1 UniProt gene-symbol
    query returned no entries; fuzzy taxon substitutions were rejected. The native
    genome-announcement abstract reports a photosynthesis cluster, so the empty query
    cannot establish biological absence.
  target_ids:
  - traitmech:000194
  evidence_ids:
  - source-8
  - source-9
  - source-13
  - source-2
  - source-4
  - source-7
  - source-5
- assessment_id: ontology-semantics
  area: grounding
  topic: Incident light, organic molecules and process/product identities
  outcome: supported
  summary: CHEBI:50860 supports organic molecular input rather than a measured carbon
    quantity. ATP and ATP biosynthesis use active reference identities without cellular-speciation
    or flux claims. PATO:0001717 denotes emission intensity and is removed from incident
    light locally. Proton motive force and biomass identifiers remain explicit repository
    proposal placeholders; METPO:1007503 denotes reducing power and is not substituted
    for a gradient. Global mapping owners and full locked ontology inputs remain unchanged.
  target_ids:
  - traitmech:000194
  evidence_ids:
  - source-16
  - source-18
  - source-17
  - source-19
- assessment_id: scope-completeness
  area: completeness
  topic: Representative mechanism with explicit unresolved causal details
  outcome: supported
  summary: The graph replaces a missing-protein rationale with a source-backed representative
    apparatus/energy mechanism and separate physiological carbon responses. Protein
    presence is not the sole basis for mechanistic status. The whole graph is scoped
    to identified organisms and preparations, with every edge evaluated. Universal
    irradiance benefits, oxygen thresholds, QA-redox explanation, enzyme identity
    for ATP synthesis, complete budgets and direct carboxylase causality remain unasserted
    and are recorded in an anchored discussion.
  target_ids:
  - traitmech:000194
  evidence_ids:
  - source-4
  - source-11
  - source-13
  - source-2
- assessment_id: provenance-and-validation
  area: provenance
  topic: Guarded mutation, exact products and publication state
  outcome: supported
  summary: Nineteen originals and eighteen exact quotation occurrences were verified
    with immutable library records and pending publication receipts. Native access
    limits, reuse and proposal semantics are preserved. The guarded writer, per-record
    event, append-only repository history, nineteen maintained preparation commands,
    focused P26279 audit, generated products and exact-source full QC passed. No paid
    call, independent review, status promotion or library-policy change occurred.
    Retained CBORG failures were respected without retries.
  target_ids:
  - traitmech:000194
  evidence_ids:
  - source-8
  - source-3
  - source-2
  - source-14
  - source-16
  - source-19
findings: []
actions: []
links:
- research/aerobic-anoxygenic-phototrophy-causal-research-2026-12-12.md
- research/aerobic-anoxygenic-phototrophy-causal-sources-2026-12-12.json
- history/records/aerobic_anoxygenic_phototrophy/2026-12-12T190731Z-codex-dfe93e.yaml
limitations:
- Author self-review; no independent/human scientific sign-off, status promotion,
  paid research, delegation, PR or merge.
- The preserved definition concerns auxiliary light energy with required organic carbon.
  The graph combines explicitly separate OCh114 membrane/ATP experiments and NAP1
  carbon-limited physiology, not one reconstructed organism or complete ATP/carbon/redox
  budget.
- 'Okamura1986 was assessed through its native abstract/index and all five original
  scanned PNG pages1142-1146, including Figures1-5. No PDF was acquired: the native
  PDF endpoint returned a rejected HTML challenge and the EuropePMC PDF endpoint returned403.
  No challenge was executed; no raw data or externally cited experiments were assessed.'
- OCh114 chromatophore proton uptake, reported intact-cell proton efflux, pH ATP measurement
  and luciferase ATP endpoints are distinct. The proton-motive-force interpretation
  is supported by proton/ionophore responses but separate voltage/pH contributions
  and coupling stoichiometry were not measured. CCCP was tested on proton translocation,
  not in a paired ATP-coupling assay. Antimycin inhibition belongs to the pH ATP assay.
  Dark NADH/succinate oxidative ATP formation, ATP hydrolysis and adenylate interconversion
  are separate experiments; they do not identify a named ATP synthase complex.
- The OCh114 oxygen requirement belongs to the tested preparations. Oxygen is not
  assigned as the photochemical donor or a universal AAP threshold. The proposed QA-reduction
  explanation for anaerobic failure remains unresolved and is not an edge.
- P26279 entry155/sequence1 is a reviewed330-aa OCh114 PufM reference, not the entire
  reaction center or an authenticated historical stock sequence. The Liebetanz1991
  complete abstract reports331 residues and multigene-fragment rescue. Current UniProt
  warns about older alternative-initiation translations. No PufM-only intervention
  or detailed rescue-methods assessment is claimed.
- Hauruseu2012 native abstract and all main-text blocks, five figure captions and
  the BGE-equation HTML table were inspected. Figure pixels, supplementary FiguresS1-S3
  and raw data were not assessed. Glutamate/pyruvate light-dark chemostats differ
  from the dark-glucose flask comparison. Biomass carbon yield is not growth rate
  fixed by dilution; analytical samples are not asserted to be independent cultures.
- The NAP1 light benefit depends on substrate and irradiance; high light inhibits
  glutamate-grown yield. Oxygen consumption, FRR-derived electron flow and biomass
  yield are separate readouts. The assumed36 BChl-a molecules per reaction center
  and near-one-for-one low-light relation do not measure ATP flux or universal stoichiometry.
  Carbon sparing is an interpretation; no same-cell energy/carbon balance is established.
  Minor radiobicarbonate incorporation is not autotrophic growth. Genome-proposed
  carboxylases, a malformed vitamin exponent and a questionable main-text percentage
  formula are not curated as measured mechanism.
- The exact current UniProt NAP1 taxon/pufL/pufM query returned an empty result with
  irrelevant fuzzy suggestions. This is a bounded annotation lookup, not biological
  absence. The Koblizek2011 native genome-announcement abstract reports a photosynthesis
  cluster; genomic annotation is not new measured catalytic flux or authentication
  of the2012 stock.
- Villena-Alemany2024 and Stojan2024 were inspected for native identity, complete
  abstract, Introduction/Background, opening sampling methods and rights. Their remaining
  detailed results/figures/data were not assessed. Their background supports terminology,
  not enzyme-specific causality from community correlations or neural-network associations.
- Registry identities support node semantics, not physiological flux. CHEBI:50860
  denotes organic molecules rather than a carbon quantity; ATP uses CHEBI:15422 without
  a cellular-protonation claim. PATO:0001717 is an emission-intensity quality and
  is removed from incident light locally. METPO:1007500 and1007501 are repository
  proposal placeholders. Global mapping owners and locked ontology inputs are unchanged.
- 19 originals and immutable local library records were verified, with 19 publication
  receipts pending. Pending is not shared. Raw source bodies remain private. Empty
  local catalog results plus generic get exit1 do not establish remote absence; acquisition
  snapshots and terminal lookups are retained.
- CBORG Tavily/Valency/Context7 budget failures and the prior Elsevier429 were respected
  without retry. No library bounds, timeouts or pins changed; the earlier oversized
  full-ChEBI import remains outside current shared-source claims.
tags:
- microbiology
- aerobic-anoxygenic-phototrophy
- reaction-center
- photophosphorylation
- carbon-yield
- primary-evidence
```
