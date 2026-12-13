# Beta-galactosidase: LacZ hydrolysis, reaction inputs and citation scope

- Review: 20261213T025948Z-beta-galactosidase-lacz-lactose-hydrolysis
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-13T02:08:16Z
- Finished UTC: 2026-12-13T02:59:48Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the representative LacZ lactose-hydrolysis graph, broader enzyme-activity definition, exact molecular identities and independently supported strain phenotypes. Distinguish direct structural observations from interpreted net chemistry and correct an unrelated citation.

## Scope And Provenance

Complete record, all seven graph nodes and six edges, protein reference, definition, citations, canonical examples, discussions, history and affected derived products.

Selection: One microbial enzyme-activity record; not a whole-family or corpus completion claim.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3fc4111968a7af0ea3ed0e11ec938e2e096d2c1c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000148 | data/traits/physiology/beta_galactosidase_activity.yaml | maintained | beta-galactosidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000148 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000148 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000148 | Public review inputs match committed regular-file blobs. |
| derived-products | passed | True | traitmech:000148 | Rendered graph fields and changed definition indexes agree; unrelated protein uses, mapping owners and the ontology lock remain preserved. |
| source-integrity | passed | True | traitmech:000148 | Fourteen source objects and fourteen exact evidence occurrences verify; library publication is pending. |
| candidate-science | passed | True | traitmech:000148 | Focused maintained validators were rerun on the unchanged private candidate after prior PTY terminal output became unavailable. The actual recheck passed with no findings; the earlier snippet warning and its correction remain recorded. |
| focused-uniprot | passed | True | traitmech:000148 | Current P00722 primary accession, taxon, reviewed status and entry/sequence versions passed the live audit. |

## Scientific And Domain Assessments

### Organism phenotype and broader activity definition

identity: supported. Targets: traitmech:000148.

The definition now denotes cellular production of enzymes hydrolyzing terminal non-reducing beta-D-galactosides, with lactose as an example. Juers describes varied aglycons and the native GO definition supports the molecular-function scope. GO0004565 is not an equivalent organism-trait xref. Identifier, phenotype parent, canonical taxa and PROPOSED disposition are retained.

### LacZ function and lactose recognition

graph: supported. Targets: traitmech:000148.

Graph beta_galactosidase_lacz_sketch edges0/1 connect the LacZ family to function and lactose input. Primary modified-substrate covalent adducts and the directly observed lactose-bound E537Q complex support the representative mechanism. Deliberately impaired mutant binding is not wild-type turnover or product measurement. Native, N-terminally substituted and mutant preparations remain distinct.

### Hydrolytic water input and both monosaccharides

graph: supported. Targets: traitmech:000148.

Edges2-4 express the hydrolysis branch as water input and D-glucose/D-galactose outputs. The primary paper presents the net reaction as established biochemical context; water attack is its mechanistic interpretation. Neutral formulas balance C12H22O11 plus H2O to two C6H12O6 molecules. This is not a new stoichiometric, isotope, product-yield or initial-anomer experiment. Supplied galactose in a crystal is distinguished from quantified lactose-derived product.

### Exact family, current protein reference and historical numbering

grounding: supported. Targets: traitmech:000148.

Native InterPro IPR023933 is a beta-galactosidase family including the lacZ HAMAP model and is linked from P00722. Current P00722 is reviewed K-12 LacZ, entry231/sequence2, 1024 residues, taxon83333, b0344/JW0335, UP000000625 and protein-existence level1. Traditional E461/E537 correspond to current E462/E538 in UniProt annotations, without an independently complete construct alignment. Kalnins abstract reports 1023 residues and does not independently name K-12; it is not treated as exact contemporary reference identity.

### Independent diagnostic phenotype and organism scope

evidence: supported. Targets: traitmech:000148.

Edge5 connects enzyme activity to the diagnostic phenotype. Tanner supports Selenomonas sputigena strain1304 positivity in API ZYM after four hours at37C with controls and repeat tests. Publisher prose extraction was inspected; no native PDF pixels were available and corrupted table/Greek OCR was not used for new quantitative claims. NCBITaxon69823 identifies the species, not equivalence of1304 with its type strain. No LacZ assignment, lactose growth or species-wide phenotype is inferred.

### Withdraw unrelated PNAS mechanism citation

evidence: supported. Targets: traitmech:000148.

The former scope DOI10.1073/pnas.91.11.4915 resolves to Brys and Maizels, LR1 regulates c-myc transcription in B-cell lymphomas. It is withdrawn as mechanism support and retained only as correction provenance. Juers provides the relevant LacZ structural source. Zhou characterizes Bacillus BY02 Gal42 expressed in BL21(DE3); that distinct protein is independent phenotype context and its model, kinetics and metal responses are not transferred to LacZ.

### Supported graph and unresolved atomic or physiological detail

completeness: supported. Targets: traitmech:000148.

The six represented relationships have scoped support. Modified-substrate traps do not image an unmodified lactose intermediate in turnover. Proton transfer, pKa cycling and transition-state geometry remain interpretation. Quantitative kinetics, native transport/regulation, complete allele identity and allolactose selectivity require further targeted evidence before new edges. Original curation events remain intact; current discussion rationales qualify historical overstatements.

### Guarded mutation, source verification and derived products

provenance: supported. Targets: traitmech:000148.

Fourteen selected source objects and immutable library records verify, with fourteen exact evidence occurrences after documented XML/PDF/web text handling. The initial private snippet-reuse warning was resolved with the direct substrate-complex caption; its prior output is preserved. Guarded curation, append-only history, maintained regeneration, current protein audit, product verification and committed-source QC passed. The LBNL ladder CAPTCHA and native403 responses were rejected as evidence. Library publication remains pending; no independent sign-off or status promotion is implied.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.3389/fmicb.2021.742300; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8573354/fullTextXML | supports | Native identifiers, title, license, abstract, introduction, complete Methods, Results/Discussion, conclusion, data availability and embedded main-figure captions assessed. Original figure pixels, supplementary figures, raw measurements, full deposit sequence and independently authenticated strains were not inspected. The existing definition excerpt occurs in introductory background, while the experiments concern recombinant Bacillus Gal42 rather than E. coli LacZ. |
| source-2 | doi:10.1021/bi011727i; https://juerslab.github.io/papers/P2001b_Bgal-Mech_Biochem%20.pdf | supports | All fourteen text pages; original rendered pages2,4,5,6,7,8,10. Tables1-3 and Figures1,3-7,9 visually assessed. No raw diffraction reanalysis. ACS copyright retained; private original only. |
| source-3 | source:uniprot:P00722-json; https://rest.uniprot.org/uniprotkb/P00722.json | context_only | Identity, versions, taxon, gene/loci, protein existence, catalytic/cofactor/regulation/subunit annotations, active-site features, selected primary-reference scopes, native family/proteome cross-references and five selected PDB mappings inspected. Full sequence alignment to historical constructs and all other features/structures were not independently assessed. |
| source-4 | source:ols:GO0004565-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0004565 | context_only | Complete exact OLS response, definition, active status, namespace, synonyms and cross-references inspected. |
| source-5 | source:interpro:IPR023933-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023933/ | context_only | Complete exact InterPro response, type, description, hierarchy and HAMAP member inspected; no independent profile search or universal-specificity analysis. |
| source-6 | doi:10.1128/jcm.22.3.333-335.1985; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjcm.22.3.333-335.1985&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete returned native citation metadata, abstract, author list, identifiers, journal/pages, publication type and available full-text links inspected; experimental full text is outside this object. |
| source-7 | doi:10.1002/j.1460-2075.1983.tb01468.x; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1002%2Fj.1460-2075.1983.tb01468.x&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete returned native citation metadata, abstract, author list, identifiers, journal/pages, publication type and available full-text links inspected; experimental full text is outside this object. |
| source-8 | doi:10.1073/pnas.91.11.4915; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1073%2Fpnas.91.11.4915&amp;format=json&amp;resultType=core&amp;pageSize=1 | refutes | Citation-identity correction only: the PNAS DOI resolves to Brys and Maizels on lymphoma transcription, not a LacZ mechanism. Complete returned native citation metadata, abstract, author list, identifiers, journal/pages, publication type and available full-text links inspected; experimental full text is outside this object. |
| source-9 | source:web:tanner1985-pdf-extraction; https://journals.asm.org/doi/pdf/10.1128/jcm.22.3.333-335.1985 | supports | All254 lines of publisher PDF text extraction read, covering three pages. Native PDF downloads returned403; the LBNL ladder saved a CAPTCHA page, rejected. Screenshot tool responses contained references only and no visible or locally acquired image pixels, so no original table/figure pixels are claimed. OCR misrenders alpha/beta glyphs and the table layout. Use prose for positive assay interpretation and short ASCII quotes only. |
| source-10 | source:ols:CHEBI17716-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17716 | context_only | Native exact active identity, definition, formula, charge, structural strings and available cross-references inspected; registry citations were not separately assessed. |
| source-11 | source:ols:CHEBI12936-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:12936 | context_only | Complete exact native OLS response inspected; active D-galactose class has no textual definition in this response and does not fix a product anomer. |
| source-12 | source:ncbi:taxon69823-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=69823 | context_only | Complete native taxonomy response inspected: exact scientific name, species rank, synonyms, type-material names and bacterial lineage. No phenotype or mapping of experimental strain1304 to a type strain is asserted. |
| source-13 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Native water identity, formula, charge and structure read. One water per lactose hydrolysis is chemical interpretation; the selected sources did not directly quantify water consumption. Original provider retrieval time remains unknown. |
| source-14 | source:ols:CHEBI17634-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17634 | context_only | Native D-glucose class, active identity, formula, charge, synonyms and available cross-references read. This class does not assert a single initial anomer. D-glucose is a lactose-hydrolysis product. The current graph will not assign an initial glucose anomer, isotope result, glucose-inhibition edge or quantitative product ratio. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off, paid research or status promotion.
- Juers et al. (2001) distinguish native enzyme, an eight-residue N-terminal substitution, E537Q and F601A preparations. Lactose-bound E537Q is direct substrate-recognition evidence. Covalent adducts were trapped with modified substrates, not unmodified lactose in turnover. Proton transfer, pKa cycling, transition-state geometry and loop-driven allolactose selectivity remain mechanistic interpretations; the paper explicitly notes uncertainty.
- Current reviewed P00722 is K-12 LacZ, entry 231/sequence 2, 1024 residues, taxon 83333, b0344/JW0335, UP000000625, with protein-existence level 1. Native UniProt maps traditional E461/E537 to E462/E538. Selected structure mappings and citation scopes support the numbering correspondence without a complete independent experimental-construct alignment. The Kalnins1983 abstract reports a historical 1023-residue sequence; its full PDF download returned403 and the abstract does not specify K-12.
- The net lactose reaction in the primary structural paper is established biochemical context, not a new product-ratio assay. Water input and neutral formula balance are chemical interpretation. Supplied galactose in a crystal is not independently quantified lactose-derived product. No initial product-anomer measurement or isotope tracing is asserted. LacZ transgalactosylation, native transport and lac-operon induction are outside the represented hydrolysis branch.
- The definition is broadened from lactose-only to terminal non-reducing beta-D-galactosides. Juers et al. describe varied aglycons, with the native GO molecular-function definition providing independent scope context. GO:0004565 is not an equivalent organism-trait xref. InterPro IPR023933 is a family containing the lacZ HAMAP model and is independently linked from P00722; family membership does not establish identical specificity in every homolog.
- Zhou2021 characterizes Bacillus sp. BY02 Gal42 expressed in BL21(DE3), not LacZ. Its lactose/ONPG experiments support separate phenotype and biochemical context; its metal effects, modeled residues and quantitative kinetics are not transferred. The model-based cysteine numbering is internally inconsistent. Mass alone does not distinguish glucose and galactose isomers, and clinical or industrial efficacy is not inferred.
- Tanner1985 publisher text extraction supports the API ZYM phenotype of Selenomonas sputigena strain1304. The result does not identify LacZ or establish lactose growth, type-strain equivalence or a species-wide property. Native PDF requests returned403; the LBNL access ladder saved a CAPTCHA page despite exit0, which was rejected. Screenshot responses supplied no usable pixels. Table OCR and Greek glyphs are not claimed independently verified; short ASCII excerpts and prose context are used.
- The old DOI10.1073/pnas.91.11.4915 resolves to Brys and Maizels, LR1 regulates c-myc transcription in B-cell lymphomas. It is withdrawn from mechanism support; its native metadata is retained solely to document the correction. No unrelated full text was collected.
- Fourteen selected source objects and immutable library records verify locally; fourteen evidence occurrences verify case-sensitively with documented XML, PDF line-wrap and web line-prefix handling. The first private candidate triggered a reused-snippet warning; the revised substrate edge uses the directly observed lactose complex. Library publication remains pending. Failed gets and empty catalog lists do not prove remote absence. Original provider retrieval times are unknown for reused water and the web extraction. Previously recorded CBORG budget failures and Elsevier rate limits remain respected.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T025948Z-beta-galactosidase-lacz-lactose-hydrolysis
kind: record
repository: culturebotai/TraitMech
title: 'Beta-galactosidase: LacZ hydrolysis, reaction inputs and citation scope'
started_at: '2026-12-13T02:08:16Z'
finished_at: '2026-12-13T02:59:48Z'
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
summary: Assess the representative LacZ lactose-hydrolysis graph, broader enzyme-activity
  definition, exact molecular identities and independently supported strain phenotypes.
  Distinguish direct structural observations from interpreted net chemistry and correct
  an unrelated citation.
source:
  git_revision: 3fc4111968a7af0ea3ed0e11ec938e2e096d2c1c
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
    sha256: 4fe6e2cc1af43ba2795e6630951a7be7047576ac80c33842de04c5ba52069053
    role: context
  - path: app/discussions/data.js
    sha256: c70e5b4711f73ff16021370025acba9ce58ccfe4fe72d998a41a2e815a7ec1ba
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/alpha_galactosidase_activity.yaml
    sha256: 626535d3394c09fd5781012b66cb0da56745370d85119ac0be69cdffcfe3c073
    role: context
  - path: data/traits/physiology/beta_galactosidase_activity.yaml
    sha256: ab360b451375c4e2920257db43f3fb22284f339481ff92f4b5c4a90d0108c0f5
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
  - path: history/records/beta_galactosidase_activity/2026-12-13T024124Z-codex-e0791d.yaml
    sha256: 91e6aad6a79ca7debb8776ac64363dfd2fd9ae01a5675b500db66536cad7568b
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 6574d7e2a0c69beb3b90b2edcd2580b98e49ad3f545d1a997ab14a571a9acee8
    role: context
  - path: pages/category/physiology.html
    sha256: 49ce2ec87f5a0854e8530c4c400273e27039f194b750af4b0cbf8775b9b09de5
    role: context
  - path: pages/data/traits.json
    sha256: 7bf1ffa6e1fba8d38df156d9442634520937512a4a8695d6873ba00978596032
    role: context
  - path: pages/traits/physiology/beta_galactosidase_activity.html
    sha256: 7b1bb59d06c4b9c9c6a72b5f35c60310e2c819b0097c6f43621f50aa1a17a4ce
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 906d6f48ea5fe934ad1c83dd40533b515593835207b610698672a0dc76873edf
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 7b4e5dc369213a7269c5e6ea82b6e7fdf997bfa9b15a538aa18b1768cb7b4974
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 522419fb3e806adf7cdc1e9ee2b58ad4c6701c26e9a97da3abbe1e02bd2598b7
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 91aa632e9dd916ad296134baaf1008f4510d027d789f820ff141779373c43a87
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: ea64ef46dd83fa39726e9e863208c6a5f6863db3c02151c0824ec50511533f80
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: f25baa0e58e410587f73638d9cc61151103f0284520295db0c30a19d39e57f11
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 01013df3f2683dc98b13864fab2c39152efdc4dac5f1446da2b992b7a854ddf3
    role: context
  - path: research/beta_galactosidase_activity-causal-research-2026-12-13.md
    sha256: 2db07db037ab126633ad44b877cafbd3f272c27ae3d02d4f4d0a25ffe592b3ab
    role: context
  - path: research/beta_galactosidase_activity-causal-sources-2026-12-13.json
    sha256: 87962f8f556f2129ca1cdc3adba026a60e03111bfd21fa4377ef2d988f573b46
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
- target_id: traitmech:000148
  path: data/traits/physiology/beta_galactosidase_activity.yaml
  label: beta-galactosidase activity
  kind: maintained
  ownership_note: Guarded curation of one physiology record; definition broadened
    beyond lactose while identifier, parent, canonical taxa and PROPOSED status are
    retained.
scope:
  description: Complete record, all seven graph nodes and six edges, protein reference,
    definition, citations, canonical examples, discussions, history and affected derived
    products.
  selection: One microbial enzyme-activity record; not a whole-family or corpus completion
    claim.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000148
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Uninspected or unavailable source material
    reason: Native Tanner PDF pixels, complete Kalnins full text, raw experimental
      measurements and complete historical construct sequence alignments were unavailable
      or not assessed.
  - target: Other beta-galactosidases and LacZ physiological branches
    reason: No universal family substrate-specificity claim. Transgalactosylation,
      allolactose selectivity, lac-operon regulation, native transport and lactose-growth
      mechanisms are outside this hydrolysis graph.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000148
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000148
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed regular-file blobs.
  target_ids:
  - traitmech:000148
  command: uv run --offline python .temp/causal-20261210/inspect_bgal_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph fields and changed definition indexes agree; unrelated protein
    uses, mapping owners and the ontology lock remain preserved.
  target_ids:
  - traitmech:000148
  command: uv run --offline python .temp/causal-20261210/verify_bgal_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fourteen source objects and fourteen exact evidence occurrences verify;
    library publication is pending.
  target_ids:
  - traitmech:000148
  command: uv run --offline python .temp/causal-20261210/verify_bgal_sources_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Focused maintained validators were rerun on the unchanged private candidate
    after prior PTY terminal output became unavailable. The actual recheck passed
    with no findings; the earlier snippet warning and its correction remain recorded.
  target_ids:
  - traitmech:000148
  command: uv run --offline python .temp/causal-20261210/check_bgal_completed_candidate.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Current P00722 primary accession, taxon, reviewed status and entry/sequence
    versions passed the live audit.
  target_ids:
  - traitmech:000148
  command: uv run --offline python .temp/causal-20261210/run_bgal_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.3389/fmicb.2021.742300
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8573354/fullTextXML
  accessed_at: '2026-12-13T02:10:49.663897Z'
  support: supports
  summary: Native identifiers, title, license, abstract, introduction, complete Methods,
    Results/Discussion, conclusion, data availability and embedded main-figure captions
    assessed. Original figure pixels, supplementary figures, raw measurements, full
    deposit sequence and independently authenticated strains were not inspected. The
    existing definition excerpt occurs in introductory background, while the experiments
    concern recombinant Bacillus Gal42 rather than E. coli LacZ.
  snapshot_sha256: 5b834ac4efbed9a722b67baf3bb73c68b0217c546b7c24430fc9a00b189afa5e
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1021/bi011727i
  locator: https://juerslab.github.io/papers/P2001b_Bgal-Mech_Biochem%20.pdf
  accessed_at: '2026-12-13T02:17:19.784724Z'
  support: supports
  summary: All fourteen text pages; original rendered pages2,4,5,6,7,8,10. Tables1-3
    and Figures1,3-7,9 visually assessed. No raw diffraction reanalysis. ACS copyright
    retained; private original only.
  snapshot_sha256: 2d7cb8e6347bc6a7bf91ccf84e9dc81b3e9cae3f23085b8de39fcaa2877995a7
- evidence_id: source-3
  kind: database
  reference: source:uniprot:P00722-json
  locator: https://rest.uniprot.org/uniprotkb/P00722.json
  accessed_at: '2026-12-13T02:17:51.272426Z'
  support: context_only
  summary: Identity, versions, taxon, gene/loci, protein existence, catalytic/cofactor/regulation/subunit
    annotations, active-site features, selected primary-reference scopes, native family/proteome
    cross-references and five selected PDB mappings inspected. Full sequence alignment
    to historical constructs and all other features/structures were not independently
    assessed.
  snapshot_sha256: 70bc737c158d2516da8ccd532a9b1fb3983d84bfbe786e93a35e10399221dda2
- evidence_id: source-4
  kind: database
  reference: source:ols:GO0004565-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0004565
  accessed_at: '2026-12-13T02:17:51.276027Z'
  support: context_only
  summary: Complete exact OLS response, definition, active status, namespace, synonyms
    and cross-references inspected.
  snapshot_sha256: 45fb6efa56ece81d02a17b245cc11dc31cb103dcbea2740ac85694381b04c3f0
- evidence_id: source-5
  kind: database
  reference: source:interpro:IPR023933-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023933/
  accessed_at: '2026-12-13T02:17:51.278574Z'
  support: context_only
  summary: Complete exact InterPro response, type, description, hierarchy and HAMAP
    member inspected; no independent profile search or universal-specificity analysis.
  snapshot_sha256: 51c62e9178d45824a04d36d502c9d5967309078732024e5627ca193372341c97
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/jcm.22.3.333-335.1985
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1128%2Fjcm.22.3.333-335.1985&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T02:23:39.984673Z'
  support: supports
  summary: Complete returned native citation metadata, abstract, author list, identifiers,
    journal/pages, publication type and available full-text links inspected; experimental
    full text is outside this object.
  snapshot_sha256: f9e81f1ab25be9b77f2188124634d6b63eab1c5a4f7daea2c1315afeb054bd95
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1002/j.1460-2075.1983.tb01468.x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1002%2Fj.1460-2075.1983.tb01468.x&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T02:23:39.986581Z'
  support: supports
  summary: Complete returned native citation metadata, abstract, author list, identifiers,
    journal/pages, publication type and available full-text links inspected; experimental
    full text is outside this object.
  snapshot_sha256: 266ed524ff35fcf289de6174925357d62a72d9aa6c27e89100f9565d14c1f6c3
- evidence_id: source-8
  kind: database
  reference: doi:10.1073/pnas.91.11.4915
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1073%2Fpnas.91.11.4915&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-13T02:23:39.987924Z'
  support: refutes
  summary: 'Citation-identity correction only: the PNAS DOI resolves to Brys and Maizels
    on lymphoma transcription, not a LacZ mechanism. Complete returned native citation
    metadata, abstract, author list, identifiers, journal/pages, publication type
    and available full-text links inspected; experimental full text is outside this
    object.'
  snapshot_sha256: 58bb5c74788cb2f34b2f503917ca74043431e1ac56979c039740df14a239a5f0
- evidence_id: source-9
  kind: primary_source
  reference: source:web:tanner1985-pdf-extraction
  locator: https://journals.asm.org/doi/pdf/10.1128/jcm.22.3.333-335.1985
  accessed_at: '2026-12-13T02:27:45.197235Z'
  support: supports
  summary: All254 lines of publisher PDF text extraction read, covering three pages.
    Native PDF downloads returned403; the LBNL ladder saved a CAPTCHA page, rejected.
    Screenshot tool responses contained references only and no visible or locally
    acquired image pixels, so no original table/figure pixels are claimed. OCR misrenders
    alpha/beta glyphs and the table layout. Use prose for positive assay interpretation
    and short ASCII quotes only.
  snapshot_sha256: 16ad73993656e4f52679762dd09ad066a988e52fad4986f775262ab210e3e96e
- evidence_id: source-10
  kind: database
  reference: source:ols:CHEBI17716-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17716
  accessed_at: '2026-12-13T02:29:21.279363Z'
  support: context_only
  summary: Native exact active identity, definition, formula, charge, structural strings
    and available cross-references inspected; registry citations were not separately
    assessed.
  snapshot_sha256: 85b7f69d66f35ed7d2e74d533b95cbabddbd087bab9c2bd7881134d2408c02d4
- evidence_id: source-11
  kind: database
  reference: source:ols:CHEBI12936-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:12936
  accessed_at: '2026-12-13T02:29:21.280575Z'
  support: context_only
  summary: Complete exact native OLS response inspected; active D-galactose class
    has no textual definition in this response and does not fix a product anomer.
  snapshot_sha256: f2c0a2ed33be6328d6b5e6dff90785c7e911c3df3471fc10a3a2e7ef8cf96211
- evidence_id: source-12
  kind: database
  reference: source:ncbi:taxon69823-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=69823
  accessed_at: '2026-12-13T02:30:47.999152Z'
  support: context_only
  summary: 'Complete native taxonomy response inspected: exact scientific name, species
    rank, synonyms, type-material names and bacterial lineage. No phenotype or mapping
    of experimental strain1304 to a type strain is asserted.'
  snapshot_sha256: 2fa419c16f36f40a1c5b9ccacf9852f551cd94cc20034dc7d4a0ac4c47733679
- evidence_id: source-13
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-13T02:25:31.452796Z'
  support: context_only
  summary: Native water identity, formula, charge and structure read. One water per
    lactose hydrolysis is chemical interpretation; the selected sources did not directly
    quantify water consumption. Original provider retrieval time remains unknown.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI17634-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17634
  accessed_at: '2026-12-13T02:25:31.452796Z'
  support: context_only
  summary: Native D-glucose class, active identity, formula, charge, synonyms and
    available cross-references read. This class does not assert a single initial anomer.
    D-glucose is a lactose-hydrolysis product. The current graph will not assign an
    initial glucose anomer, isotope result, glucose-inhibition edge or quantitative
    product ratio.
  snapshot_sha256: a557836e39f28a1be2a6105b65ff759776a5c90d3f247e09e87812f39e310d8d
assessments:
- assessment_id: identity
  area: identity
  topic: Organism phenotype and broader activity definition
  outcome: supported
  summary: The definition now denotes cellular production of enzymes hydrolyzing terminal
    non-reducing beta-D-galactosides, with lactose as an example. Juers describes
    varied aglycons and the native GO definition supports the molecular-function scope.
    GO0004565 is not an equivalent organism-trait xref. Identifier, phenotype parent,
    canonical taxa and PROPOSED disposition are retained.
  target_ids:
  - traitmech:000148
  evidence_ids:
  - source-2
  - source-4
- assessment_id: protein-and-substrate
  area: graph
  topic: LacZ function and lactose recognition
  outcome: supported
  summary: Graph beta_galactosidase_lacz_sketch edges0/1 connect the LacZ family to
    function and lactose input. Primary modified-substrate covalent adducts and the
    directly observed lactose-bound E537Q complex support the representative mechanism.
    Deliberately impaired mutant binding is not wild-type turnover or product measurement.
    Native, N-terminally substituted and mutant preparations remain distinct.
  target_ids:
  - traitmech:000148
  evidence_ids:
  - source-2
  - source-3
  - source-10
- assessment_id: water-and-products
  area: graph
  topic: Hydrolytic water input and both monosaccharides
  outcome: supported
  summary: Edges2-4 express the hydrolysis branch as water input and D-glucose/D-galactose
    outputs. The primary paper presents the net reaction as established biochemical
    context; water attack is its mechanistic interpretation. Neutral formulas balance
    C12H22O11 plus H2O to two C6H12O6 molecules. This is not a new stoichiometric,
    isotope, product-yield or initial-anomer experiment. Supplied galactose in a crystal
    is distinguished from quantified lactose-derived product.
  target_ids:
  - traitmech:000148
  evidence_ids:
  - source-2
  - source-10
  - source-13
  - source-14
  - source-11
- assessment_id: grounding-and-numbering
  area: grounding
  topic: Exact family, current protein reference and historical numbering
  outcome: supported
  summary: Native InterPro IPR023933 is a beta-galactosidase family including the
    lacZ HAMAP model and is linked from P00722. Current P00722 is reviewed K-12 LacZ,
    entry231/sequence2, 1024 residues, taxon83333, b0344/JW0335, UP000000625 and protein-existence
    level1. Traditional E461/E537 correspond to current E462/E538 in UniProt annotations,
    without an independently complete construct alignment. Kalnins abstract reports
    1023 residues and does not independently name K-12; it is not treated as exact
    contemporary reference identity.
  target_ids:
  - traitmech:000148
  evidence_ids:
  - source-5
  - source-3
  - source-2
  - source-7
- assessment_id: strain-phenotype
  area: evidence
  topic: Independent diagnostic phenotype and organism scope
  outcome: supported
  summary: Edge5 connects enzyme activity to the diagnostic phenotype. Tanner supports
    Selenomonas sputigena strain1304 positivity in API ZYM after four hours at37C
    with controls and repeat tests. Publisher prose extraction was inspected; no native
    PDF pixels were available and corrupted table/Greek OCR was not used for new quantitative
    claims. NCBITaxon69823 identifies the species, not equivalence of1304 with its
    type strain. No LacZ assignment, lactose growth or species-wide phenotype is inferred.
  target_ids:
  - traitmech:000148
  evidence_ids:
  - source-9
  - source-6
  - source-12
- assessment_id: citation-correction
  area: evidence
  topic: Withdraw unrelated PNAS mechanism citation
  outcome: supported
  summary: The former scope DOI10.1073/pnas.91.11.4915 resolves to Brys and Maizels,
    LR1 regulates c-myc transcription in B-cell lymphomas. It is withdrawn as mechanism
    support and retained only as correction provenance. Juers provides the relevant
    LacZ structural source. Zhou characterizes Bacillus BY02 Gal42 expressed in BL21(DE3);
    that distinct protein is independent phenotype context and its model, kinetics
    and metal responses are not transferred to LacZ.
  target_ids:
  - traitmech:000148
  evidence_ids:
  - source-8
  - source-2
  - source-1
- assessment_id: mechanism-boundaries
  area: completeness
  topic: Supported graph and unresolved atomic or physiological detail
  outcome: supported
  summary: The six represented relationships have scoped support. Modified-substrate
    traps do not image an unmodified lactose intermediate in turnover. Proton transfer,
    pKa cycling and transition-state geometry remain interpretation. Quantitative
    kinetics, native transport/regulation, complete allele identity and allolactose
    selectivity require further targeted evidence before new edges. Original curation
    events remain intact; current discussion rationales qualify historical overstatements.
  target_ids:
  - traitmech:000148
  evidence_ids:
  - source-2
  - source-3
  - source-7
- assessment_id: provenance
  area: provenance
  topic: Guarded mutation, source verification and derived products
  outcome: supported
  summary: Fourteen selected source objects and immutable library records verify,
    with fourteen exact evidence occurrences after documented XML/PDF/web text handling.
    The initial private snippet-reuse warning was resolved with the direct substrate-complex
    caption; its prior output is preserved. Guarded curation, append-only history,
    maintained regeneration, current protein audit, product verification and committed-source
    QC passed. The LBNL ladder CAPTCHA and native403 responses were rejected as evidence.
    Library publication remains pending; no independent sign-off or status promotion
    is implied.
  target_ids:
  - traitmech:000148
  evidence_ids:
  - source-2
  - source-3
  - source-9
  - source-1
findings: []
actions: []
links:
- research/beta_galactosidase_activity-causal-sources-2026-12-13.json
- research/beta_galactosidase_activity-causal-research-2026-12-13.md
- history/records/beta_galactosidase_activity/2026-12-13T024124Z-codex-e0791d.yaml
limitations:
- Author self-review; no independent or human scientific sign-off, paid research or
  status promotion.
- Juers et al. (2001) distinguish native enzyme, an eight-residue N-terminal substitution,
  E537Q and F601A preparations. Lactose-bound E537Q is direct substrate-recognition
  evidence. Covalent adducts were trapped with modified substrates, not unmodified
  lactose in turnover. Proton transfer, pKa cycling, transition-state geometry and
  loop-driven allolactose selectivity remain mechanistic interpretations; the paper
  explicitly notes uncertainty.
- Current reviewed P00722 is K-12 LacZ, entry 231/sequence 2, 1024 residues, taxon
  83333, b0344/JW0335, UP000000625, with protein-existence level 1. Native UniProt
  maps traditional E461/E537 to E462/E538. Selected structure mappings and citation
  scopes support the numbering correspondence without a complete independent experimental-construct
  alignment. The Kalnins1983 abstract reports a historical 1023-residue sequence;
  its full PDF download returned403 and the abstract does not specify K-12.
- The net lactose reaction in the primary structural paper is established biochemical
  context, not a new product-ratio assay. Water input and neutral formula balance
  are chemical interpretation. Supplied galactose in a crystal is not independently
  quantified lactose-derived product. No initial product-anomer measurement or isotope
  tracing is asserted. LacZ transgalactosylation, native transport and lac-operon
  induction are outside the represented hydrolysis branch.
- The definition is broadened from lactose-only to terminal non-reducing beta-D-galactosides.
  Juers et al. describe varied aglycons, with the native GO molecular-function definition
  providing independent scope context. GO:0004565 is not an equivalent organism-trait
  xref. InterPro IPR023933 is a family containing the lacZ HAMAP model and is independently
  linked from P00722; family membership does not establish identical specificity in
  every homolog.
- Zhou2021 characterizes Bacillus sp. BY02 Gal42 expressed in BL21(DE3), not LacZ.
  Its lactose/ONPG experiments support separate phenotype and biochemical context;
  its metal effects, modeled residues and quantitative kinetics are not transferred.
  The model-based cysteine numbering is internally inconsistent. Mass alone does not
  distinguish glucose and galactose isomers, and clinical or industrial efficacy is
  not inferred.
- Tanner1985 publisher text extraction supports the API ZYM phenotype of Selenomonas
  sputigena strain1304. The result does not identify LacZ or establish lactose growth,
  type-strain equivalence or a species-wide property. Native PDF requests returned403;
  the LBNL access ladder saved a CAPTCHA page despite exit0, which was rejected. Screenshot
  responses supplied no usable pixels. Table OCR and Greek glyphs are not claimed
  independently verified; short ASCII excerpts and prose context are used.
- The old DOI10.1073/pnas.91.11.4915 resolves to Brys and Maizels, LR1 regulates c-myc
  transcription in B-cell lymphomas. It is withdrawn from mechanism support; its native
  metadata is retained solely to document the correction. No unrelated full text was
  collected.
- Fourteen selected source objects and immutable library records verify locally; fourteen
  evidence occurrences verify case-sensitively with documented XML, PDF line-wrap
  and web line-prefix handling. The first private candidate triggered a reused-snippet
  warning; the revised substrate edge uses the directly observed lactose complex.
  Library publication remains pending. Failed gets and empty catalog lists do not
  prove remote absence. Original provider retrieval times are unknown for reused water
  and the web extraction. Previously recorded CBORG budget failures and Elsevier rate
  limits remain respected.
tags:
- microbiology
- beta-galactosidase
- lacz
- lactose-hydrolysis
- citation-correction
```
