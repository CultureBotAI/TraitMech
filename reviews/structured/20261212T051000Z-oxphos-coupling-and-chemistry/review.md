# Oxidative phosphorylation: respiratory coupling and ATP chemistry

- Review: 20261212T051000Z-oxphos-coupling-and-chemistry
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T02:51:57Z
- Finished UTC: 2026-12-12T05:10:00Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Separate bo3 redox chemistry, proton motive force, ATP synthase and ATP formation; correct the definition while retaining construct, product-detection, coupling-stoichiometry and alternative-chain limits.

## Scope And Provenance

One fourteen-node, fourteen-edge graph; a supported definition correction; one current protein-component reference; two added evidence entries; one added species-level canonical example; an OPEN discussion; both histories and affected products.

Selection: Existing microbial energy-metabolism record with twenty-three selected objects: fourteen acquired for respiratory review, eight checked same-session reuses and one existing-library water identity. No paid research or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base fa2831fefce9e33082d83487cb22cc11bd87c0a6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000803 | data/traits/metabolism/oxidative_phosphorylation.yaml | maintained | Oxidative phosphorylation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000803 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000803 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1000803 | All declared public inputs, including pinned METPO and proposal context, match their exact committed blobs. |
| derived-products | passed | True | METPO:1000803 | Rendered graph fields, search entry and the two generated definition summaries equal the record. Remaining page changes are corpus timestamps only; unrelated protein-use metadata is preserved. |
| source-canary | passed | True | METPO:1000803 | Nineteen selected excerpt occurrences match native XML, PDF or GO JSON after case-sensitive Unicode/whitespace normalization, within 25 quoted words per paper. Graph, predicate, snippet and protein-coverage checks pass. |
| native-identities | passed | True | METPO:1000803 | Complex, activity, process, chemical and protein identities were checked independently of experimental claims. ATP reference chemistry balances atoms and charge; the definition correction preserves respiratory gradient coupling. |
| focused-uniprot | passed | True | METPO:1000803 | The single new P0ABB4 reference use passes with zero findings. The maintained merge audit checks changed uses without unnecessarily refreshing unrelated historical entries. |

## Scientific And Domain Assessments

### Conditional respiratory ATP-forming direction

graph: supported. Targets: METPO:1000803.

Meyrat calibrated ATP formation and cyanide/CCCP controls support the bo3-driven membrane coupling core. Deutschmann supplies separate reconstitution evidence. The Q1/DTT donor system is artificial, NDH-2 is distinct from complex I, and the FRD assay direction does not establish a universal physiological Sdh role. No intact-cell ATP flux or fixed yield is inferred.

### Gradient coupling without obligatory pumping

identity: supported. Targets: METPO:1000803.

The revised definition explicitly names respiratory ADP/phosphate phosphorylation through a membrane electrochemical proton gradient. Native GO supports this scope, while the Soom nonpumping bd-I reconstitution establishes why obligatory proton pumping is too restrictive. The mixed-species preparation and theoretical ATP/H2 yield remain bounded. Identifier, hierarchy and exact xref remain preserved; upstream METPO is unchanged.

### Reference reaction and measured products

graph: supported. Targets: METPO:1000803.

ADP(3-) plus hydrogenphosphate plus hydron yields ATP(4-) plus water with identical atoms and charge on both sides. Chemical proton uptake is separate from vectorial transport. ATP is detected; water and quinone are chemically assigned coproducts. Native isotope-unspecified hydron is distinct from the proton entry specifying hydrogen-1. No assay Mg speciation or proton/ATP ratio is asserted.

### Complexes, functions, processes and the gradient state

grounding: supported. Targets: METPO:1000803.

GO:0009319 and GO:0045259 identify protein complexes; GO:0009486 names the bo3 activity and GO:0015986 names proton-motive-force-driven ATP synthesis. The gradient powers the assembled complex without claiming regulation of its abundance. The PMF METPO identifier remains explicitly a repository proposal placeholder. Native reaction coefficients are not newly measured stoichiometry.

### Current reference and historical experimental context

provenance: supported. Targets: METPO:1000803.

P0ABB4 is the current K12 beta component, not the whole complex or a demonstrated complete match to the cysteine-free tagged pFV2 construct. Sobti reverse hydrolysis-driven pumping is kept separate from Meyrat and Deutschmann synthesis. NCBITaxon:562 independently identifies the E. coli species example; the protein reference is strain-level 83333 and the audit truthfully records zero exact taxon matches.

### Bounded removal and retained follow-up

graph: supported. Targets: METPO:1000803.

Alternative complex-I, Sdh and Paracoccus branches are outside the selected core, not asserted absent. Nicoletti abstract evidence distinguishes two-/four-subunit preparations and detergent effects; it does not resolve the P08306 stock or direct ATP coupling. The thirteen-subunit GO complex-IV definition is not treated as an exact bacterial identity. Exact constructs, bo3 accessions, additional matched chains and direct coupling stoichiometry remain OPEN.

### Retained originals and exact-source validation

provenance: supported. Targets: METPO:1000803.

All twenty-three originals, immutable local records and pending receipts were checked. Nineteen excerpt occurrences match their actual native representations. Same-session reuse, existing-library water with unknown retrieval time, bounded abstract evidence and unread source components remain explicit. Guarded writing, both histories, maintained regeneration and exact-source QC cover the change. Successful Drive publication and independent sign-off are not claimed.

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
| source-22 | doi:10.1073/pnas.2506353122; https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/PMC12318194.1.pdf | supports | All nine native pages and complete published text inspected, including all three figures, Table1, Methods and references. Mixed-species reconstitution and theoretical native ATP yield are distinct; preprint is unselected. |
| source-23 | source:pmc:hydrogen-soom2025-supplement-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/pnas.2506353122.sapp.pdf | supports | Complete supplementary text, Notes1–3 and references inspected; native title page, TableS1 and all six supplementary figures visually inspected. Native maintenance estimates depend on biomass/ATP calculations; reconstitution controls and noncovalent HisTag/trisNTA orientation method are distinguished. |

## Limits And Additional Notes

- Meyrat engineered inverted membranes, Deutschmann reconstituted vesicles, Sobti structural/hydrolysis material and the mixed-species Soom reconstitution are separate preparations. No complete historical construct alignment or common experimental stock is asserted.
- Meyrat, Sobti and Deutschmann native main text and captions were read. Their figure pixels, unread supplementary files, raw measurements and cited older preparation protocols are not newly authenticated. Nicoletti is bounded native author-abstract evidence; publisher full-text requests failed.
- The published Soom main article and supplement were previously read in this session, including rendered pages. This target reuses that assessment with targeted rereading; it is not a second complete pixel audit. Its theoretical ATP/H2 yield is not a measured cellular yield.
- ATP luminescence directly measures ATP formation with source-specific controls. Water and quinone are assigned chemical products, not independently quantified outputs in those ATP assays. Luciferase oxygen dependence is not a direct oxidase oxygen-consumption assay.
- Reference ATP chemistry balances atoms and charge. Chemical hydron uptake is separate from transmembrane proton transport, Mg binding, isotope-specific proton identity and an experimentally measured proton/ATP ratio.
- Q1/DTT is an artificial donor system. NDH-2 is not complex I; the experimental FRD direction does not establish a universal succinate-dehydrogenase role. Zeta potential describes surface charge, not membrane potential.
- P0ABB4 is a current K12 beta-component reference. The species-level canonical example and strain-level reference deliberately differ in taxonomic resolution; the audit reports zero exact taxon matches. No bo3 subunit accession or complete tagged construct is inferred.
- The P08306 precursor and the two-/four-subunit Paracoccus abstract do not establish exact historical stocks or fit the thirteen-subunit native GO complex-IV definition exactly. These are bounded correction context, not newly authenticated whole-chain evidence.
- The local definition correction preserves the identifier, hierarchy and existing xref. Pinned upstream METPO and the metabolism parent remain unchanged. METPO:1007500 is explicitly a repository proposal placeholder, not an assertion of upstream acceptance.
- The historical Mitchell evidence and earlier Paracoccus canonical example are preserved, not newly authenticated. Alternative respiratory branches, exact constructs and direct coupling stoichiometry remain OPEN follow-up.
- Twenty-three objects have verified local records and pending publication receipts. Existing-library water has no provider retrieval timestamp; its import timestamp is not substituted. Failed remote retrieval does not prove remote absence or successful Drive sharing.
- The review is author self-review without independent or human scientific sign-off. No paid research or delegation was used.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T051000Z-oxphos-coupling-and-chemistry
kind: record
repository: culturebotai/TraitMech
title: 'Oxidative phosphorylation: respiratory coupling and ATP chemistry'
started_at: '2026-12-12T02:51:57Z'
finished_at: '2026-12-12T05:10:00Z'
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
summary: Separate bo3 redox chemistry, proton motive force, ATP synthase and ATP formation;
  correct the definition while retaining construct, product-detection, coupling-stoichiometry
  and alternative-chain limits.
source:
  git_revision: fa2831fefce9e33082d83487cb22cc11bd87c0a6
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
    sha256: b455b3df5f8bbd4876c1d05b64ddb0cdf096bc9a09a41f738e013464e3bbc9e0
    role: context
  - path: app/dashboard/priority.json
    sha256: df36c0348f8615c3932d2713cd545870c33ff980bad4e72417d5e136d24e79b8
    role: context
  - path: app/discussions/data.js
    sha256: 888a1c1b5b58447e2520aea89a2809d753630fa2bb1b136947391ff3cebd74e8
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
  - path: data/traits/metabolism/metabolism.yaml
    sha256: 3075426b0b6ce34b064ea16b6aaf0dee6ef701d076b1b6afdbc007c52cc05783
    role: context
  - path: data/traits/metabolism/mixed_acid_fermentation.yaml
    sha256: db01d31f9f5817aba8ad15ab533dd24be93d42c46cfc9c1852c2a40a5e8f5fb8
    role: context
  - path: data/traits/metabolism/oxidative_phosphorylation.yaml
    sha256: 81267143aad41dc914ea1e220854edc4bb4769a4ec1148fbfadcba7e23bdd25c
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
  - path: history/records/oxidative_phosphorylation/2026-12-12T044706Z-codex-d45230.yaml
    sha256: a109d1618918dda3f169ee56ceebacf95a01bf6a5e840d32115b69b80d479e23
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 7de34448db6aec5c2412fec0818a9a2bbf631dcffedef1a56f309baf8a918ac0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: c35e8735cd3bafada0151c7cd620a293daf4080763cff9309a73ba50b45d770a
    role: context
  - path: pages/category/metabolism.html
    sha256: 1592761bbf5842add193250df430cb1210ce5f6dd9b191d4e6347a716ae34f6c
    role: context
  - path: pages/data/traits.json
    sha256: 7c3372a722059b70ef410d9aa7b9297fd6e2383032ef37837f6203edb7f28a1a
    role: context
  - path: pages/traits/metabolism/oxidative_phosphorylation.html
    sha256: abb3fff9958b36d80aa38efccb4384dc3786439f0f89b8db92d9073a8b7d2f3b
    role: context
  - path: proposals/metpo_traitmech_v3/metpo_proposal_classes_robot.tsv
    sha256: 1a1cc789782cfae195c1fc81ddaf848d06d162c7434d94cceb66838de98ab6fa
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: d49bc0ce754b8834195c004ff3c6318cf6a8c97de34f1d5d9a686a2c0f12fe9d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: c0648e930c2d5536661eef01c9d1746fdcecf10e207fc461a4a83d98f83d0771
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 5dffbd146352e2e402316c3839141684f78e03ab2d83b4729ebdb9ccb7a48173
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 06f77d859282470f7a527c250ba60d2e62dd4ef4e127fc3cf0f910765586c669
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: e0aead9865cf7c84fe3c3e65b816251ad6afc9d8c46f55ccdd685b889a279ef9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: fd60ebb96413674034e401580045ebeffa2f8be0042c835f80efb4e8e044d506
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 1826b278416ac6157728123fd05b3930f1e152ae1d399e8d835ee1d58985b33f
    role: context
  - path: research/oxphos-causal-research-2026-12-12.md
    sha256: e015d34b15abc00132d80679bdd56540f6ef70e535d7ad4f3072a4d661302e11
    role: context
  - path: research/oxphos-causal-sources-2026-12-12.json
    sha256: 74f727546e7e07e6dc6e4c5ab89207739cf5eb3eee229939d1d90091a1930ee4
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
- target_id: METPO:1000803
  path: data/traits/metabolism/oxidative_phosphorylation.yaml
  label: Oxidative phosphorylation
  kind: maintained
  ownership_note: Authorized causal-graph curation includes a source-supported definition
    correction when needed to represent the mechanism. The maintained trait writer
    owns changes; upstream METPO and the parent record remain separate.
scope:
  description: One fourteen-node, fourteen-edge graph; a supported definition correction;
    one current protein-component reference; two added evidence entries; one added
    species-level canonical example; an OPEN discussion; both histories and affected
    products.
  selection: 'Existing microbial energy-metabolism record with twenty-three selected
    objects: fourteen acquired for respiratory review, eight checked same-session
    reuses and one existing-library water identity. No paid research or delegation.'
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000803
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Historical Mitchell evidence, earlier Paracoccus canonical context and
      previous history
    reason: Preserved context rather than newly authenticated complete mechanisms.
  - target: Upstream METPO, metabolism parent and proposal-wide PMF definition
    reason: Separate owners or targets; exact pinned definitions inspected but unchanged.
  - target: Exact constructs, complete alternative chains, cellular ATP yield and
      unread figure pixels, supplements or raw data
    reason: Explicit source-specific evidence boundaries remain in the graph, manifest
      and OPEN discussion.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000803
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - METPO:1000803
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All declared public inputs, including pinned METPO and proposal context,
    match their exact committed blobs.
  target_ids:
  - METPO:1000803
  command: uv run --offline python .temp/causal-20261210/inspect_oxphos_final_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph fields, search entry and the two generated definition summaries
    equal the record. Remaining page changes are corpus timestamps only; unrelated
    protein-use metadata is preserved.
  target_ids:
  - METPO:1000803
  command: uv run --offline python .temp/causal-20261210/verify_oxphos_products_v2.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Nineteen selected excerpt occurrences match native XML, PDF or GO JSON
    after case-sensitive Unicode/whitespace normalization, within 25 quoted words
    per paper. Graph, predicate, snippet and protein-coverage checks pass.
  target_ids:
  - METPO:1000803
  command: uv run --offline --with pymupdf==1.26.7 python .temp/causal-20261210/check_oxphos_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: native-identities
  name: native-identities
  status: passed
  required: true
  summary: Complex, activity, process, chemical and protein identities were checked
    independently of experimental claims. ATP reference chemistry balances atoms and
    charge; the definition correction preserves respiratory gradient coupling.
  target_ids:
  - METPO:1000803
  command: uv run --offline --with pymupdf==1.26.7 python .temp/causal-20261210/check_oxphos_draft.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The single new P0ABB4 reference use passes with zero findings. The maintained
    merge audit checks changed uses without unnecessarily refreshing unrelated historical
    entries.
  target_ids:
  - METPO:1000803
  command: uv run --offline python .temp/causal-20261210/run_oxphos_canary_uniprot.py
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
  support: supports
  summary: All nine native pages and complete published text inspected, including
    all three figures, Table1, Methods and references. Mixed-species reconstitution
    and theoretical native ATP yield are distinct; preprint is unselected.
  snapshot_sha256: 122facc7b780391ada067509d8e01be39cf555cb1297cad048dc71cab0434c63
- evidence_id: source-23
  kind: primary_source
  reference: source:pmc:hydrogen-soom2025-supplement-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/pnas.2506353122.sapp.pdf
  accessed_at: '2026-12-12T02:58:12.522053Z'
  support: supports
  summary: Complete supplementary text, Notes1–3 and references inspected; native
    title page, TableS1 and all six supplementary figures visually inspected. Native
    maintenance estimates depend on biomass/ATP calculations; reconstitution controls
    and noncovalent HisTag/trisNTA orientation method are distinguished.
  snapshot_sha256: 9000f484547c7d9fba262d5ba8800a2615257e8001b069d41f663aa71dd8297a
assessments:
- assessment_id: respiratory-coupling
  area: graph
  topic: Conditional respiratory ATP-forming direction
  outcome: supported
  summary: Meyrat calibrated ATP formation and cyanide/CCCP controls support the bo3-driven
    membrane coupling core. Deutschmann supplies separate reconstitution evidence.
    The Q1/DTT donor system is artificial, NDH-2 is distinct from complex I, and the
    FRD assay direction does not establish a universal physiological Sdh role. No
    intact-cell ATP flux or fixed yield is inferred.
  target_ids:
  - METPO:1000803
  evidence_ids:
  - source-3
  - source-4
  - source-10
  - source-11
- assessment_id: definition-correction
  area: identity
  topic: Gradient coupling without obligatory pumping
  outcome: supported
  summary: The revised definition explicitly names respiratory ADP/phosphate phosphorylation
    through a membrane electrochemical proton gradient. Native GO supports this scope,
    while the Soom nonpumping bd-I reconstitution establishes why obligatory proton
    pumping is too restrictive. The mixed-species preparation and theoretical ATP/H2
    yield remain bounded. Identifier, hierarchy and exact xref remain preserved; upstream
    METPO is unchanged.
  target_ids:
  - METPO:1000803
  evidence_ids:
  - source-3
  - source-22
  - source-23
  - source-13
- assessment_id: atp-chemistry
  area: graph
  topic: Reference reaction and measured products
  outcome: supported
  summary: ADP(3-) plus hydrogenphosphate plus hydron yields ATP(4-) plus water with
    identical atoms and charge on both sides. Chemical proton uptake is separate from
    vectorial transport. ATP is detected; water and quinone are chemically assigned
    coproducts. Native isotope-unspecified hydron is distinct from the proton entry
    specifying hydrogen-1. No assay Mg speciation or proton/ATP ratio is asserted.
  target_ids:
  - METPO:1000803
  evidence_ids:
  - source-3
  - source-16
  - source-17
  - source-20
  - source-15
  - source-19
  - source-12
- assessment_id: complex-function
  area: grounding
  topic: Complexes, functions, processes and the gradient state
  outcome: supported
  summary: GO:0009319 and GO:0045259 identify protein complexes; GO:0009486 names
    the bo3 activity and GO:0015986 names proton-motive-force-driven ATP synthesis.
    The gradient powers the assembled complex without claiming regulation of its abundance.
    The PMF METPO identifier remains explicitly a repository proposal placeholder.
    Native reaction coefficients are not newly measured stoichiometry.
  target_ids:
  - METPO:1000803
  evidence_ids:
  - source-3
  - source-4
  - source-10
  - source-7
  - source-11
  - source-21
- assessment_id: construct-taxonomy
  area: provenance
  topic: Current reference and historical experimental context
  outcome: supported
  summary: P0ABB4 is the current K12 beta component, not the whole complex or a demonstrated
    complete match to the cysteine-free tagged pFV2 construct. Sobti reverse hydrolysis-driven
    pumping is kept separate from Meyrat and Deutschmann synthesis. NCBITaxon:562
    independently identifies the E. coli species example; the protein reference is
    strain-level 83333 and the audit truthfully records zero exact taxon matches.
  target_ids:
  - METPO:1000803
  evidence_ids:
  - source-3
  - source-4
  - source-2
  - source-5
  - source-14
- assessment_id: alternative-chains
  area: graph
  topic: Bounded removal and retained follow-up
  outcome: supported
  summary: Alternative complex-I, Sdh and Paracoccus branches are outside the selected
    core, not asserted absent. Nicoletti abstract evidence distinguishes two-/four-subunit
    preparations and detergent effects; it does not resolve the P08306 stock or direct
    ATP coupling. The thirteen-subunit GO complex-IV definition is not treated as
    an exact bacterial identity. Exact constructs, bo3 accessions, additional matched
    chains and direct coupling stoichiometry remain OPEN.
  target_ids:
  - METPO:1000803
  evidence_ids:
  - source-1
  - source-6
  - source-9
  - source-8
  - source-4
- assessment_id: provenance-products
  area: provenance
  topic: Retained originals and exact-source validation
  outcome: supported
  summary: All twenty-three originals, immutable local records and pending receipts
    were checked. Nineteen excerpt occurrences match their actual native representations.
    Same-session reuse, existing-library water with unknown retrieval time, bounded
    abstract evidence and unread source components remain explicit. Guarded writing,
    both histories, maintained regeneration and exact-source QC cover the change.
    Successful Drive publication and independent sign-off are not claimed.
  target_ids:
  - METPO:1000803
  evidence_ids:
  - source-1
  - source-4
  - source-3
  - source-22
  - source-2
  - source-23
findings: []
actions: []
links:
- research/oxphos-causal-research-2026-12-12.md
- research/oxphos-causal-sources-2026-12-12.json
- history/records/oxidative_phosphorylation/2026-12-12T044706Z-codex-d45230.yaml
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
- The local definition correction preserves the identifier, hierarchy and existing
  xref. Pinned upstream METPO and the metabolism parent remain unchanged. METPO:1007500
  is explicitly a repository proposal placeholder, not an assertion of upstream acceptance.
- The historical Mitchell evidence and earlier Paracoccus canonical example are preserved,
  not newly authenticated. Alternative respiratory branches, exact constructs and
  direct coupling stoichiometry remain OPEN follow-up.
- Twenty-three objects have verified local records and pending publication receipts.
  Existing-library water has no provider retrieval timestamp; its import timestamp
  is not substituted. Failed remote retrieval does not prove remote absence or successful
  Drive sharing.
- The review is author self-review without independent or human scientific sign-off.
  No paid research or delegation was used.
tags:
- microbiology
- energy-metabolism
- oxidative-phosphorylation
- primary-evidence
```
