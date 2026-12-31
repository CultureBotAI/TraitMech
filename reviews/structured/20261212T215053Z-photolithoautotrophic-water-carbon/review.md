# Photolithoautotrophic: water donation and carbon fixation

- Review: 20261212T215053Z-photolithoautotrophic-water-carbon
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T21:12:27Z
- Finished UTC: 2026-12-12T21:50:53Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess water donation, light-driven energy supply, CBB chemistry and separate PCC7942 carbon-status perturbations. Distinguish prepared-extract capacity, protein abundance and reporter organization from intrinsic turnover, native fixation flux and a complete cellular budget.

## Scope And Provenance

Complete representative graph, definition/source, canonical example, versioned protein reference, evidence, discussion, history and affected generated products.

Selection: One complete physiology record, not sampled edges or a bulk cohort.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3ee17a811dc095d2151da707b3ccdb0ceea06c43.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000665 | data/traits/physiology/photolithoautotrophic.yaml | maintained | photolithoautotrophic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1000665 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | METPO:1000665 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | METPO:1000665 | Public review inputs match the exact committed regular-file blobs. |
| derived-products | passed | True | METPO:1000665 | Graph/search fields and unchanged definition text agree across record and rendered indexes. Unrelated protein uses, mapping owners and ontology lock are preserved. |
| source-integrity | passed | True | METPO:1000665 | Twenty-two originals and immutable local library records verified; publication pending is not shared. |
| candidate-science | passed | True | METPO:1000665 | Thirty-six exact evidence occurrences and full graph, predicate, anchor and grounding audits passed. |
| focused-uniprot | passed | True | METPO:1000665 | P16033 and Q31NB3 passed the maintained live audit. Component references do not authenticate historical stocks or inserted reporters. |

## Scientific And Domain Assessments

### Light energy, inorganic donors and inorganic carbon

identity: supported. Targets: METPO:1000665.

The unchanged broad definition combines three axes. Assessed primary oxygenic physiology refreshes its citation. Synechocystis and PCC7942 examples represent a water-donor realization; the separate sucrose-import perturbation is mixotrophic and does not confer the trait. Removing the prior Chlorobaculum example does not establish incapability. Water, PSII/PSI, CBB and carboxysomes are not universal requirements.

### Donor oxidation and separate ATP/NADPH products

graph: supported. Targets: METPO:1000665.

PSII water oxidation, electron transfer, proton-motive-force generation and ATP synthesis have separate process identities. Water donation is distinguished from water as a Rubisco reaction participant. P16033 identifies a D1 component, not the full complex. The Anbudurai abstract supports donor-side function without new full Methods or figure inspection. Canonical PSI/FNR context is separate from engineered PSI-less physiology. No direct PSII-to-NADP shortcut or measured matched proton/ATP budget is claimed.

### Enzyme, molecular function and complete pathway

graph: supported. Targets: METPO:1000665.

Functional Rubisco catalyzes a separately represented carboxylase activity. CO2, RuBP and water inputs and 3-phosphoglycerate/hydron outputs follow biological carboxylation direction. Reduction and RuBP regeneration remain separate from fixation and growth. ATP/NADPH inputs to the CBB pathway are chemical requirements, not a matched organism-specific budget. Berg supplies secondary biochemical context; native GO display order and reference forms do not establish assay speciation or a complete balanced net model.

### Export and uptake effects on prepared-extract capacity

evidence: supported. Targets: METPO:1000665.

Singh2022 supports increased prepared-extract Rubisco capacity during induced sucrose export and decreased capacity during uptake. Export activity is chlorophyll-normalized; import activity and protein abundance use different denominators. Bicarbonate/Mg preactivation and the coupled NADH-oxidation assay do not establish native fixation flux or intrinsic turnover. NADH is the reporting reagent, not the Rubisco substrate. Protein abundance and apparent PSII fluorescence are separate endpoints; an endogenous carbon sensor or direct transcriptional mediator is not identified.

### Beta-carboxysomal enzyme and reporter limits

graph: supported. Targets: METPO:1000665.

PCC7942 Rubisco is represented in a beta-carboxysome context. RbcS-mNeonGreen foci support organization observations but do not measure carboxysome size or prove native-like subunit packing. Resolution, focal-plane and missed-focus effects remain. No McdA/McdB causal chain, shell-disruption mechanism, alpha-CsoSCA allostery, ectopic human-CA effect or generic transporter mechanism is imported into this graph.

### Versioned components and broad functional identities

grounding: supported. Targets: METPO:1000665.

Q31NB3 entry114/sequence1 is a 472-residue cbbL/rbcL component for PCC7942, locus Synpcc7942_1426 and current proteome UP000889800. The paper used UP000002717 and does not name Q31NB3; no historical proteome equivalence or stock authentication is inferred. Native PDB links are registry metadata, not newly reviewed structures. P16033 entry188/sequence1 is a Kazusa D1 reference. Functional Rubisco remains locally reviewed because IPR033966 includes broader relatives. Incident light, shared mapping owners and the ontology lock are preserved.

### All edges and source-specific scope

completeness: supported. Targets: METPO:1000665.

All 33 edges are assessed. Other inorganic donors and fixation pathways remain outside the representative graph. Singh main text, Methods and six main figure captions were inspected through retained publisher PDF extraction; original PDF/XML/HTML, figure pixels, supplements and raw proteomics were unavailable. Encoding and column-order defects were not silently corrected. The native abstract and earlier source-specific inspection limits remain explicit. Engineered PSI-less observations do not establish the proposed alternative transfer route, natural occurrence or a complete cellular budget.

### Retained evidence and guarded generated products

provenance: supported. Targets: METPO:1000665.

Twenty-two selected source objects and immutable local library records plus thirty-six exact evidence occurrences are retained. Guarded history, maintained preparation, focused protein checks, product verification and full source-commit QC passed. Available failed XML/PDF/HTML bodies and the original provider extraction were preserved. Empty catalog results and get failures do not establish remote absence; publication remains pending. CBORG budget and Elsevier failures were respected without retries or policy changes. No paid research, independent sign-off or status promotion is claimed.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | DOI:10.1038/s41467-026-74903-2; https://www.nature.com/articles/s41467-026-74903-2.pdf | supports | All 15 pages of the original publisher PDF were visually inspected, including title/date/abstract, complete Introduction/Results/Discussion/Methods, Figures 1-7, Tables 1-3, references and rights notice; layout text was cross-checked. Supplementary figures/tables, reporting summary, source-data spreadsheets, raw sequencing/proteomics repositories and individual construct sequences were not acquired or independently reanalysed. |
| source-2 | source:uniprot:P16033-json; https://rest.uniprot.org/uniprotkb/P16033.json | context_only | Inspected native accession/status, names, taxon/strain, both gene/locus entries, entry and sequence versions, complete 360-aa sequence, chain/propeptide features, protein-existence level, function/subunit/PTM summaries, Proteomes/InterPro/PDB cross-references, and all nine reference titles with selected DOI/PMID links. No original structures or causal experiments were inspected through this database entry. |
| source-3 | DOI:10.1073/pnas.91.17.8082; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8058761+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native Europe PMC MED abstract and bibliographic/access metadata inspected. Original full Methods/results/figures, growth and assay conditions, construct sequences, detection limits and raw data were not inspected. Publisher/institutional PDF access failures are retained separately; no remote-library absence is inferred from the generic get failure. |
| source-4 | GO:0009523; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009523 | context_only | Complete returned GO term inspected: exact identifier/label, defining ontology, nonobsolete status, cellular-component namespace, definition, taxonomic exclusions, definition citations and links. No primary literature body or ontology ancestry expansion was inspected through this response. |
| source-5 | CHEBI:15422; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422 | context_only | Native identifier, active status, label, definition when present, formula, charge, stereochemical structure and cross-references inspected. The reference form does not establish measured assay speciation, concentration, flux or a balanced complete cellular reaction. |
| source-6 | GO:0006754; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006754 | context_only | Complete native term identity, definition, namespace, nonobsolete status, synonyms, annotations and citations inspected; linked hierarchy pages and cited originals were not acquired through this response. |
| source-7 | DOI:10.1128/AEM.02473-10; https://pmc.ncbi.nlm.nih.gov/articles/PMC3067309/ | context_only | Complete PMC narrative lines 64-233, abstract and all six figure captions read from retained line-numbered web text. Publisher abstract and initial CBB narrative independently corroborate identity and core text. Source images, linked papers and full native XML/PDF were not inspected; the original ladder body was a CAPTCHA and was rejected. |
| source-8 | source:interpro:IPR033966-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR033966/ | context_only | Complete native JSON identity, description, namespace or family scope, hierarchy and cross-references read. Database membership or definition is not primary phenotype evidence. |
| source-9 | source:ols:GO0019253-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019253 | context_only | Complete native JSON identity, description, namespace or family scope, hierarchy and cross-references read. Database membership or definition is not primary phenotype evidence. |
| source-10 | source:ols:GO0016984-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016984 | context_only | Complete native JSON identity, description, namespace or family scope, hierarchy and cross-references read. Database membership or definition is not primary phenotype evidence. |
| source-11 | source:ols:GO0031470-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0031470 | context_only | Native term identity, active status, definition, namespace or formula/charge, stereochemical structure and cross-references read. Chemical reference form is not measured assay speciation. |
| source-12 | source:ols:CHEBI57870-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57870 | context_only | Native term identity, active status, definition, namespace or formula/charge, stereochemical structure and cross-references read. Chemical reference form is not measured assay speciation. |
| source-13 | source:ols:CHEBI58272-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58272 | context_only | Native term identity, active status, definition, namespace or formula/charge, stereochemical structure and cross-references read. Chemical reference form is not measured assay speciation. |
| source-14 | source:ols:GO0045259-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-15 | source:ols:CHEBI16474-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16474 | context_only | Native term identity, active status, definition, namespace or formula/charge, stereochemical structure and cross-references read. Chemical reference form is not measured assay speciation. |
| source-16 | source:ols:CHEBI15379-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379 | context_only | Native OLS chemical identity, definition, formula and charge reread for respiratory chemistry. This reference form does not establish exact magnesium binding, protonation in the assay, turnover rate, chemical-product measurement or in vivo flux. |
| source-17 | source:deoxyadenosine-hydrolysis:CHEBI_15377-json; https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/ | context_only | Retained native ChEBI water entry read in full, with H2O, zero charge and matching InChI. Original provider retrieval time is unavailable in the selected registration; its library import time is kept separate. No current release upgrade, independently measured water product or exact assay speciation is inferred. |
| source-18 | source:obo:pato-2025-05-14-obo; https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo | context_only | Exact full PATO snapshot matches the unchanged lock. Selected PATO:0001717 stanza was read for identifier, label, definition, parent and obsolete flag; no manual review of all terms is claimed. |
| source-19 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Retained native chemical identity, formula and charge; reference form does not establish assay speciation or biological flux. |
| source-20 | source:ols:CHEBI15378-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378 | context_only | Retained native chemical identity, formula and charge; reference form does not establish assay speciation or biological flux. |
| source-21 | DOI:10.1093/plphys/kiac065; https://doi.org/10.1093/plphys/kiac065 | supports | Publisher PDF text extracted through the OpenAI web tool, with complete main-text lines0-1202 read: identity, abstract, Introduction, Results, Discussion, all main Methods, six figure captions, data/accession statements and supplementary-material inventory. Selected bibliography was encountered, not comprehensively reviewed. Original PDF/XML/HTML, figure pixels, supplementary bodies and raw proteomics were not acquired. The provider extraction has reordered two-column passages and corrupt comparison/unit symbols; exact uncertain numerical values are not silently repaired. |
| source-22 | source:uniprot:Q31NB3-json; https://rest.uniprot.org/uniprotkb/Q31NB3.json | context_only | Native identity/status, strain/locus, versions, complete sequence/checksum, comments, all citation titles/identifiers/positions, selected Proteomes/EMBL/RefSeq/KEGG/InterPro/PDB cross-references and functional-residue features inspected. Secondary-structure features were inventoried, not independently validated against coordinates. No linked structure coordinates, cited full papers, historical proteome archive or experimental-stock sequence were acquired through this registry. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off, paid research, delegation, PR, merge or mapping-status promotion.
- The unchanged broad definition combines light energy, inorganic electron donation and inorganic-carbon assimilation. Its citation is replaced by assessed primary oxygenic physiology. The representative cyanobacterial graph does not make water, PSII/PSI, CBB or a carboxysome universal. Other inorganic donors and fixation routes remain outside this graph. Removing the prior Chlorobaculum canonical example does not establish incapability.
- Synechocystis physiology and engineered PCC7942 carbon-status experiments are separate contexts. Whole-cell growth, bicarbonate incorporation into sucrose, net oxygen release and artificial-acceptor PSII assays are distinct endpoints. No matched donor-to-ATP/NADPH/carbon budget or direct one-step cycle-to-biomass output is claimed.
- Canonical PSII/PSI/FNR light-reaction context is separate from engineered/evolved PSI-less growth. Reverse NDH-1 transfer, co-mutation effects, oxidase contributions, proton partitioning and natural occurrence remain unresolved or modeled. D1 P16033 entry188/sequence1 is a reviewed Kazusa component reference, not the whole complex or an authenticated experimental stock. The Anbudurai source is a complete native abstract, not newly inspected full Methods or figures.
- Berg supplies secondary CBB biochemical context. Functional Rubisco, carboxylase molecular activity and the full pathway have distinct identities. Native GO reaction display direction is interpreted using the biological carboxylation direction; reference forms and selected participants do not establish physiological ionic speciation or a complete atom/charge/energy model.
- Singh2022 was inspected through preserved publisher PDF text extraction covering complete main text, all main Methods, six figure captions and data/accession statements. Original PDF/XML/HTML, figure pixels, supplementary bodies and raw proteomics were not acquired. Two-column ordering and comparison/unit encoding defects are retained rather than silently repaired.
- The first native XML attempt timed out without a body; a single separately recorded retry returned HTTP500 with its150-byte body retained. The observed publisher PDF link returned an expired-session HTTP400 response with92bytes retained. Canonical PMC HTML returned a21485-byte browser challenge that was not executed. The provider extraction is not an original PDF. Empty catalog results and generic get failures do not establish remote absence; library timeouts and policy were unchanged.
- The PCC7942 perturbations concern prepared-extract carboxylase capacity, with different export/import normalization. Bicarbonate/Mg preactivation and coupled NADH oxidation do not measure native fixation flux or intrinsic turnover per enzyme; NADH is a reporting reagent. Sucrose uptake is explicitly mixotrophic. Protein abundance, apparent PSII fluorescence and reporter organization are separate endpoints. No endogenous carbon sensor, direct transcriptional mediator, McdA/McdB mechanism or shell-disruption pathway is established.
- RbcS-mNeonGreen foci do not directly determine carboxysome size or prove identical native-subunit packaging. The beta-carboxysomal context does not inherit alpha-CsoSCA allostery, ectopic human-CA effects or an exact generic transporter identity. No newly reconstructed inorganic-carbon transport/CA mechanism is asserted.
- Reviewed Q31NB3 entry114/sequence1 is a472-residue PCC7942 cbbL/rbcL component, locusSynpcc7942_1426 and current proteomeUP000889800. The2022paper names UP000002717 as its search database and does not explicitly cite Q31NB3. Native6HBC/6SMH experimental links are verified registry metadata, not newly inspected coordinates or full papers. Historical proteome equivalence, experimental stocks and inserted reporters are not sequence-authenticated.
- Incident light and functional Rubisco retain local reviewed identities; shared mapping owners and the locked ontology snapshot are unchanged. IPR033966 includes broader component/relative identities and does not by itself identify the functional holoenzyme. All selected source objects and source-specific prior inspection limits were reverified for current-target reuse.
- 22 selected source objects and immutable local library records verified; 22 publication receipts pending. Pending is not shared. No prior CBORG Tavily/Valency/Context7 budget failure or Elsevier429 was retried, and no library limits, timeouts or pinned implementation changed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T215053Z-photolithoautotrophic-water-carbon
kind: record
repository: culturebotai/TraitMech
title: 'Photolithoautotrophic: water donation and carbon fixation'
started_at: '2026-12-12T21:12:27Z'
finished_at: '2026-12-12T21:50:53Z'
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
summary: Assess water donation, light-driven energy supply, CBB chemistry and separate
  PCC7942 carbon-status perturbations. Distinguish prepared-extract capacity, protein
  abundance and reporter organization from intrinsic turnover, native fixation flux
  and a complete cellular budget.
source:
  git_revision: 3ee17a811dc095d2151da707b3ccdb0ceea06c43
  state: git_commit
  inputs:
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 9d27b52376a6b983fa02a4f38aeba5f59ed1a74fed5d4dbe51c9f161c5e1baa6
    role: context
  - path: app/dashboard/priority.json
    sha256: 661424c8349bacceb2995b78f54266b099cfbb2cf71f6f232d458b9a4195c23d
    role: context
  - path: app/discussions/data.js
    sha256: 6c25ac2d8ba58cb003b101b6428d8b2c6d0fdef97676d82480249b75ab302699
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/calvin_benson_bassham_cycle.yaml
    sha256: 7a3b165d2dd73147fc4c1e486067c35764f7542ba3f1a1d1e71498ccc78904b6
    role: context
  - path: data/traits/metabolism/oxygenic_photosynthesis.yaml
    sha256: 4ea59c7a2af2df539a95435bf533f42ee424715d8c5da6048cc9cd3de2d2f54a
    role: context
  - path: data/traits/metabolism/reductive_tca_cycle.yaml
    sha256: f72071761fa3b0fb75f1922dd7cf94946ef3c83bf337f7f4d2f108582c3f1e82
    role: context
  - path: data/traits/physiology/photoautotrophic.yaml
    sha256: 303c7686cc0dc8a43aa88fa8412694957038dd0a9d165bc13743837e7310933a
    role: context
  - path: data/traits/physiology/photolithoautotrophic.yaml
    sha256: e1a7fbb86b78c53b563f52ae9911dbdb8f96b91821541b719d3074cafb5f4acd
    role: target
  - path: data/traits/physiology/photolithotrophic.yaml
    sha256: 0072e65e926039b1310cc37c1424ae705f5ab580c4e8024c9a9cc6d3b1e93daa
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
  - path: history/records/photolithoautotrophic/2026-12-12T213222Z-codex-4394ae.yaml
    sha256: 72967d7947975aac0cdee185303d98ba433db4ab8541d8ff0ad6978856747db3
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
    sha256: 54278b79934a7608402331e7cfc8ee4033bcf5c3842a4f52c8990888c5b40ba0
    role: context
  - path: pages/category/physiology.html
    sha256: 93966f5c8113df9bf527a2501c0858d0c4bfce6f7fb890a436668624d0a16358
    role: context
  - path: pages/data/traits.json
    sha256: 90a635ec40d31635cd5e7056bb20383af05d06a2bd9714c86df5494e2fa37ed2
    role: context
  - path: pages/traits/physiology/photolithoautotrophic.html
    sha256: 0f1adf7eb3f3b8a6e5d6ee61bfab7926a4c57bc1d85c62e9a131bf1e39cdacb8
    role: context
  - path: proposals/metpo_traitmech_v3/metpo_proposal_classes_robot.tsv
    sha256: 1a1cc789782cfae195c1fc81ddaf848d06d162c7434d94cceb66838de98ab6fa
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: a950c60d6649a54817119f6a2f58b8d0242e3aa1f5635c33aa80da27c4f06476
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 59263a7e6595375c4910c25c971809f0d61dd087d6966422786cec6e84e161ca
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 38136416317f3731079c2782cbccf86d878c2682dbc032799133a3099156ec17
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 462544028319d3171a39260ce41f70ff519030e713777439bb1a877a57c99276
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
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
    sha256: b2a468c65f5a09dbba473bd00f1db2fde55f4f6b24cd5eb6a9df54b24cd7d4ad
    role: context
  - path: research/photoautotrophic-causal-sources-2026-12-12.json
    sha256: 597d88b7103a9c995d6eeb129019b5754f19cccb6bf2c63af3eafe0a66d6c282
    role: context
  - path: research/photolithoautotrophic-causal-research-2026-12-12.md
    sha256: dc8af2b16841b020d54088b92a669ed13e27e5644458d812cdccc82177a56f45
    role: context
  - path: research/photolithoautotrophic-causal-sources-2026-12-12.json
    sha256: c6c18dc960b674f66c5498a0608502e154004366d589b7b0b77d5f0722f8434a
    role: context
  - path: research/photolithotrophic-causal-sources-2026-12-12.json
    sha256: 2f0a38bac495b36a03199bd69b5f7326cd6e1e3f56ffe1774f040f5ed81d0dcc
    role: context
  - path: research/reductive-tca-causal-sources-2026-12-12.json
    sha256: 7092b375d712944b286c0b5b0596cebae1ae779c62d01beb56c5338998263dae
    role: context
  - path: research/traits/physiology/photolithoautotrophic-deep-research-falcon.md
    sha256: c3dfe6a061f379f8e8060949511458de304359d47a136bfda1174e59b55a9d4d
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
- target_id: METPO:1000665
  path: data/traits/physiology/photolithoautotrophic.yaml
  label: photolithoautotrophic
  kind: maintained
  ownership_note: Authorized guarded curation of one physiology record; broad definition,
    identifier, hierarchy and REVIEWED disposition retained.
scope:
  description: Complete representative graph, definition/source, canonical example,
    versioned protein reference, evidence, discussion, history and affected generated
    products.
  selection: One complete physiology record, not sampled edges or a bulk cohort.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000665
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other photolithoautotrophic implementations
    reason: The representative cyanobacterial graph does not exhaust anoxygenic routes,
      carbon-fixation pathways or natural lineages.
  - target: Uninspected source material
    reason: Source-specific limits include supplementary data, raw datasets and some
      figure pixels; all original Ludwiczak PDF pages were previously inspected.
  - target: Global mapping owners
    reason: Incident-light and functional-enzyme grounding are reviewed locally without
      altering shared owners or the locked ontology snapshot.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - METPO:1000665
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - METPO:1000665
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match the exact committed regular-file blobs.
  target_ids:
  - METPO:1000665
  command: uv run --offline python .temp/causal-20261210/inspect_plauto_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Graph/search fields and unchanged definition text agree across record and
    rendered indexes. Unrelated protein uses, mapping owners and ontology lock are
    preserved.
  target_ids:
  - METPO:1000665
  command: uv run --offline python .temp/causal-20261210/verify_plauto_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Twenty-two originals and immutable local library records verified; publication
    pending is not shared.
  target_ids:
  - METPO:1000665
  command: uv run --offline python .temp/causal-20261210/verify_plauto_sources.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Thirty-six exact evidence occurrences and full graph, predicate, anchor
    and grounding audits passed.
  target_ids:
  - METPO:1000665
  command: uv run --offline python .temp/causal-20261210/check_plauto_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: P16033 and Q31NB3 passed the maintained live audit. Component references
    do not authenticate historical stocks or inserted reporters.
  target_ids:
  - METPO:1000665
  command: uv run --offline python .temp/causal-20261210/run_plauto_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: DOI:10.1038/s41467-026-74903-2
  locator: https://www.nature.com/articles/s41467-026-74903-2.pdf
  accessed_at: '2026-12-12T21:23:03.957726Z'
  support: supports
  summary: All 15 pages of the original publisher PDF were visually inspected, including
    title/date/abstract, complete Introduction/Results/Discussion/Methods, Figures
    1-7, Tables 1-3, references and rights notice; layout text was cross-checked.
    Supplementary figures/tables, reporting summary, source-data spreadsheets, raw
    sequencing/proteomics repositories and individual construct sequences were not
    acquired or independently reanalysed.
  snapshot_sha256: c40e19e210c583d998a858caae208bf5a13781e56c6e6e4ae5bea7c0fc7625ba
- evidence_id: source-2
  kind: database
  reference: source:uniprot:P16033-json
  locator: https://rest.uniprot.org/uniprotkb/P16033.json
  accessed_at: '2026-12-12T21:23:03.959667Z'
  support: context_only
  summary: Inspected native accession/status, names, taxon/strain, both gene/locus
    entries, entry and sequence versions, complete 360-aa sequence, chain/propeptide
    features, protein-existence level, function/subunit/PTM summaries, Proteomes/InterPro/PDB
    cross-references, and all nine reference titles with selected DOI/PMID links.
    No original structures or causal experiments were inspected through this database
    entry.
  snapshot_sha256: 002d879f5e81a66b28618161fa80d4ce4c4e99e5e4cf256b47628aa6aeaf8a02
- evidence_id: source-3
  kind: primary_source
  reference: DOI:10.1073/pnas.91.17.8082
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8058761+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T21:23:03.960961Z'
  support: supports
  summary: Complete native Europe PMC MED abstract and bibliographic/access metadata
    inspected. Original full Methods/results/figures, growth and assay conditions,
    construct sequences, detection limits and raw data were not inspected. Publisher/institutional
    PDF access failures are retained separately; no remote-library absence is inferred
    from the generic get failure.
  snapshot_sha256: 4ceeb4eca4039e499bac6ad78dbbc88a7c565ecac96767cae2b6b415d0c504f1
- evidence_id: source-4
  kind: database
  reference: GO:0009523
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009523
  accessed_at: '2026-12-12T21:23:03.961960Z'
  support: context_only
  summary: 'Complete returned GO term inspected: exact identifier/label, defining
    ontology, nonobsolete status, cellular-component namespace, definition, taxonomic
    exclusions, definition citations and links. No primary literature body or ontology
    ancestry expansion was inspected through this response.'
  snapshot_sha256: c6ce4061cd8f07d54163d5e699ce3131524be2b6beceadae7ea902d7be730be8
- evidence_id: source-5
  kind: database
  reference: CHEBI:15422
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422
  accessed_at: '2026-12-12T21:23:03.963031Z'
  support: context_only
  summary: Native identifier, active status, label, definition when present, formula,
    charge, stereochemical structure and cross-references inspected. The reference
    form does not establish measured assay speciation, concentration, flux or a balanced
    complete cellular reaction.
  snapshot_sha256: 783618fc6890484fb381de57717b91035e1eed105e7f9f6598de0c3915cfa526
- evidence_id: source-6
  kind: database
  reference: GO:0006754
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006754
  accessed_at: '2026-12-12T21:23:03.963921Z'
  support: context_only
  summary: Complete native term identity, definition, namespace, nonobsolete status,
    synonyms, annotations and citations inspected; linked hierarchy pages and cited
    originals were not acquired through this response.
  snapshot_sha256: 758bdd7b81ddac30d75cb6e6d25e1d4cf9b77f70ad59ff4e74f45f56599220e0
- evidence_id: source-7
  kind: authority
  reference: DOI:10.1128/AEM.02473-10
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3067309/
  accessed_at: '2026-12-12T21:23:03.965913Z'
  support: context_only
  summary: Complete PMC narrative lines 64-233, abstract and all six figure captions
    read from retained line-numbered web text. Publisher abstract and initial CBB
    narrative independently corroborate identity and core text. Source images, linked
    papers and full native XML/PDF were not inspected; the original ladder body was
    a CAPTCHA and was rejected.
  snapshot_sha256: 9a39411e41c3648408867077381ef1f6cf6c583983bced1399d17b273471cce8
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR033966-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR033966/
  accessed_at: '2026-12-12T21:23:03.966970Z'
  support: context_only
  summary: Complete native JSON identity, description, namespace or family scope,
    hierarchy and cross-references read. Database membership or definition is not
    primary phenotype evidence.
  snapshot_sha256: 8a6e252b1097e8d8398a92be9f9dd218f767a6126b9038291d9c01796afa125f
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0019253-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019253
  accessed_at: '2026-12-12T21:23:03.967904Z'
  support: context_only
  summary: Complete native JSON identity, description, namespace or family scope,
    hierarchy and cross-references read. Database membership or definition is not
    primary phenotype evidence.
  snapshot_sha256: 1ef3f1183d70f87e6b981b47bdc7534b94c0a2842669e11315e96a8f0282fd71
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0016984-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0016984
  accessed_at: '2026-12-12T21:23:03.969271Z'
  support: context_only
  summary: Complete native JSON identity, description, namespace or family scope,
    hierarchy and cross-references read. Database membership or definition is not
    primary phenotype evidence.
  snapshot_sha256: 5552e88a1d39b1d85cfe6a186d4de3adc9b95ec697c9e018e67e77c0b43b1c9b
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0031470-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0031470
  accessed_at: '2026-12-12T21:23:03.970239Z'
  support: context_only
  summary: Native term identity, active status, definition, namespace or formula/charge,
    stereochemical structure and cross-references read. Chemical reference form is
    not measured assay speciation.
  snapshot_sha256: 3cba0bd28ecc849e6f3b4cd79e3259eb770927b889bf429fcb87834543ec0e81
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI57870-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A57870
  accessed_at: '2026-12-12T21:23:03.971113Z'
  support: context_only
  summary: Native term identity, active status, definition, namespace or formula/charge,
    stereochemical structure and cross-references read. Chemical reference form is
    not measured assay speciation.
  snapshot_sha256: 9aebddfa6d88efb04b415f7b7a00a602a7e4a08c4ecf2dfd7bddfc7377ad44b3
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI58272-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A58272
  accessed_at: '2026-12-12T21:23:03.971948Z'
  support: context_only
  summary: Native term identity, active status, definition, namespace or formula/charge,
    stereochemical structure and cross-references read. Chemical reference form is
    not measured assay speciation.
  snapshot_sha256: bbb13544e2a0d9ce299e65d90afed8dfbc5dbbdc33455a035ef745c56dc52807
- evidence_id: source-14
  kind: database
  reference: source:ols:GO0045259-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259
  accessed_at: '2026-12-12T21:23:03.972763Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: e98a58c789be65326841bc6ab9e481f1167635e602a5446626326b2f4890db80
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI16474-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16474
  accessed_at: '2026-12-12T21:23:03.973607Z'
  support: context_only
  summary: Native term identity, active status, definition, namespace or formula/charge,
    stereochemical structure and cross-references read. Chemical reference form is
    not measured assay speciation.
  snapshot_sha256: a1839034f4cd55fb350860ea336b97884d8b7f9cd7cce8f3630a6ce0425ee22c
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI15379-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15379
  accessed_at: '2026-12-12T21:23:03.974432Z'
  support: context_only
  summary: Native OLS chemical identity, definition, formula and charge reread for
    respiratory chemistry. This reference form does not establish exact magnesium
    binding, protonation in the assay, turnover rate, chemical-product measurement
    or in vivo flux.
  snapshot_sha256: fc0387e661cf0642e8e8f3d9887774d972ff60ed592f22b1b9baffb4f27453b9
- evidence_id: source-17
  kind: database
  reference: source:deoxyadenosine-hydrolysis:CHEBI_15377-json
  locator: https://www.ebi.ac.uk/chebi/backend/api/public/compound/15377/
  accessed_at: '2026-12-12T21:23:03.975301Z'
  support: context_only
  summary: Retained native ChEBI water entry read in full, with H2O, zero charge and
    matching InChI. Original provider retrieval time is unavailable in the selected
    registration; its library import time is kept separate. No current release upgrade,
    independently measured water product or exact assay speciation is inferred.
  snapshot_sha256: 8a29ef84d40faf5514d59e855b6f5a0b3706151ea816ceac680ac2f186be04da
- evidence_id: source-18
  kind: database
  reference: source:obo:pato-2025-05-14-obo
  locator: https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo
  accessed_at: '2026-12-12T21:23:03.983488Z'
  support: context_only
  summary: Exact full PATO snapshot matches the unchanged lock. Selected PATO:0001717
    stanza was read for identifier, label, definition, parent and obsolete flag; no
    manual review of all terms is claimed.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: source-19
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-12T21:23:03.984600Z'
  support: context_only
  summary: Retained native chemical identity, formula and charge; reference form does
    not establish assay speciation or biological flux.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
- evidence_id: source-20
  kind: database
  reference: source:ols:CHEBI15378-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15378
  accessed_at: '2026-12-12T21:23:03.985619Z'
  support: context_only
  summary: Retained native chemical identity, formula and charge; reference form does
    not establish assay speciation or biological flux.
  snapshot_sha256: 4a1e24cb6ebfcc5a250143ca13fe1014873a12a7201abc650c10a37d4cd32aed
- evidence_id: source-21
  kind: primary_source
  reference: DOI:10.1093/plphys/kiac065
  locator: https://doi.org/10.1093/plphys/kiac065
  accessed_at: '2026-12-12T21:23:03.987659Z'
  support: supports
  summary: 'Publisher PDF text extracted through the OpenAI web tool, with complete
    main-text lines0-1202 read: identity, abstract, Introduction, Results, Discussion,
    all main Methods, six figure captions, data/accession statements and supplementary-material
    inventory. Selected bibliography was encountered, not comprehensively reviewed.
    Original PDF/XML/HTML, figure pixels, supplementary bodies and raw proteomics
    were not acquired. The provider extraction has reordered two-column passages and
    corrupt comparison/unit symbols; exact uncertain numerical values are not silently
    repaired.'
  snapshot_sha256: 34a35df7b214a79ce0eeef489573a81930aaa13522ccb12767a41a6f07999d1c
- evidence_id: source-22
  kind: database
  reference: source:uniprot:Q31NB3-json
  locator: https://rest.uniprot.org/uniprotkb/Q31NB3.json
  accessed_at: '2026-12-12T21:23:03.988895Z'
  support: context_only
  summary: Native identity/status, strain/locus, versions, complete sequence/checksum,
    comments, all citation titles/identifiers/positions, selected Proteomes/EMBL/RefSeq/KEGG/InterPro/PDB
    cross-references and functional-residue features inspected. Secondary-structure
    features were inventoried, not independently validated against coordinates. No
    linked structure coordinates, cited full papers, historical proteome archive or
    experimental-stock sequence were acquired through this registry.
  snapshot_sha256: 3eddfa58ae32c334dac51224f180dc63cc7f36428119bc1a5f76a35226527e6f
assessments:
- assessment_id: identity-and-physiology
  area: identity
  topic: Light energy, inorganic donors and inorganic carbon
  outcome: supported
  summary: The unchanged broad definition combines three axes. Assessed primary oxygenic
    physiology refreshes its citation. Synechocystis and PCC7942 examples represent
    a water-donor realization; the separate sucrose-import perturbation is mixotrophic
    and does not confer the trait. Removing the prior Chlorobaculum example does not
    establish incapability. Water, PSII/PSI, CBB and carboxysomes are not universal
    requirements.
  target_ids:
  - METPO:1000665
  evidence_ids:
  - source-1
  - source-3
  - source-21
- assessment_id: water-and-energy
  area: graph
  topic: Donor oxidation and separate ATP/NADPH products
  outcome: supported
  summary: PSII water oxidation, electron transfer, proton-motive-force generation
    and ATP synthesis have separate process identities. Water donation is distinguished
    from water as a Rubisco reaction participant. P16033 identifies a D1 component,
    not the full complex. The Anbudurai abstract supports donor-side function without
    new full Methods or figure inspection. Canonical PSI/FNR context is separate from
    engineered PSI-less physiology. No direct PSII-to-NADP shortcut or measured matched
    proton/ATP budget is claimed.
  target_ids:
  - METPO:1000665
  evidence_ids:
  - source-1
  - source-3
  - source-2
  - source-4
  - source-6
  - source-14
  - source-5
  - source-15
  - source-16
  - source-17
- assessment_id: carboxylation-and-cycle
  area: graph
  topic: Enzyme, molecular function and complete pathway
  outcome: supported
  summary: Functional Rubisco catalyzes a separately represented carboxylase activity.
    CO2, RuBP and water inputs and 3-phosphoglycerate/hydron outputs follow biological
    carboxylation direction. Reduction and RuBP regeneration remain separate from
    fixation and growth. ATP/NADPH inputs to the CBB pathway are chemical requirements,
    not a matched organism-specific budget. Berg supplies secondary biochemical context;
    native GO display order and reference forms do not establish assay speciation
    or a complete balanced net model.
  target_ids:
  - METPO:1000665
  evidence_ids:
  - source-7
  - source-9
  - source-10
  - source-12
  - source-13
  - source-19
  - source-17
  - source-20
- assessment_id: carbon-status-perturbations
  area: evidence
  topic: Export and uptake effects on prepared-extract capacity
  outcome: supported
  summary: Singh2022 supports increased prepared-extract Rubisco capacity during induced
    sucrose export and decreased capacity during uptake. Export activity is chlorophyll-normalized;
    import activity and protein abundance use different denominators. Bicarbonate/Mg
    preactivation and the coupled NADH-oxidation assay do not establish native fixation
    flux or intrinsic turnover. NADH is the reporting reagent, not the Rubisco substrate.
    Protein abundance and apparent PSII fluorescence are separate endpoints; an endogenous
    carbon sensor or direct transcriptional mediator is not identified.
  target_ids:
  - METPO:1000665
  evidence_ids:
  - source-21
  - source-10
- assessment_id: carboxysome-context
  area: graph
  topic: Beta-carboxysomal enzyme and reporter limits
  outcome: supported
  summary: PCC7942 Rubisco is represented in a beta-carboxysome context. RbcS-mNeonGreen
    foci support organization observations but do not measure carboxysome size or
    prove native-like subunit packing. Resolution, focal-plane and missed-focus effects
    remain. No McdA/McdB causal chain, shell-disruption mechanism, alpha-CsoSCA allostery,
    ectopic human-CA effect or generic transporter mechanism is imported into this
    graph.
  target_ids:
  - METPO:1000665
  evidence_ids:
  - source-21
  - source-22
  - source-11
- assessment_id: proteins-and-grounding
  area: grounding
  topic: Versioned components and broad functional identities
  outcome: supported
  summary: Q31NB3 entry114/sequence1 is a 472-residue cbbL/rbcL component for PCC7942,
    locus Synpcc7942_1426 and current proteome UP000889800. The paper used UP000002717
    and does not name Q31NB3; no historical proteome equivalence or stock authentication
    is inferred. Native PDB links are registry metadata, not newly reviewed structures.
    P16033 entry188/sequence1 is a Kazusa D1 reference. Functional Rubisco remains
    locally reviewed because IPR033966 includes broader relatives. Incident light,
    shared mapping owners and the ontology lock are preserved.
  target_ids:
  - METPO:1000665
  evidence_ids:
  - source-22
  - source-2
  - source-8
  - source-18
  - source-21
- assessment_id: coverage-and-access
  area: completeness
  topic: All edges and source-specific scope
  outcome: supported
  summary: All 33 edges are assessed. Other inorganic donors and fixation pathways
    remain outside the representative graph. Singh main text, Methods and six main
    figure captions were inspected through retained publisher PDF extraction; original
    PDF/XML/HTML, figure pixels, supplements and raw proteomics were unavailable.
    Encoding and column-order defects were not silently corrected. The native abstract
    and earlier source-specific inspection limits remain explicit. Engineered PSI-less
    observations do not establish the proposed alternative transfer route, natural
    occurrence or a complete cellular budget.
  target_ids:
  - METPO:1000665
  evidence_ids:
  - source-21
  - source-1
  - source-3
  - source-7
- assessment_id: provenance-and-validation
  area: provenance
  topic: Retained evidence and guarded generated products
  outcome: supported
  summary: Twenty-two selected source objects and immutable local library records
    plus thirty-six exact evidence occurrences are retained. Guarded history, maintained
    preparation, focused protein checks, product verification and full source-commit
    QC passed. Available failed XML/PDF/HTML bodies and the original provider extraction
    were preserved. Empty catalog results and get failures do not establish remote
    absence; publication remains pending. CBORG budget and Elsevier failures were
    respected without retries or policy changes. No paid research, independent sign-off
    or status promotion is claimed.
  target_ids:
  - METPO:1000665
  evidence_ids:
  - source-21
  - source-22
  - source-1
findings: []
actions: []
links:
- research/photolithoautotrophic-causal-research-2026-12-12.md
- research/photolithoautotrophic-causal-sources-2026-12-12.json
- history/records/photolithoautotrophic/2026-12-12T213222Z-codex-4394ae.yaml
limitations:
- Author self-review; no independent or human scientific sign-off, paid research,
  delegation, PR, merge or mapping-status promotion.
- The unchanged broad definition combines light energy, inorganic electron donation
  and inorganic-carbon assimilation. Its citation is replaced by assessed primary
  oxygenic physiology. The representative cyanobacterial graph does not make water,
  PSII/PSI, CBB or a carboxysome universal. Other inorganic donors and fixation routes
  remain outside this graph. Removing the prior Chlorobaculum canonical example does
  not establish incapability.
- Synechocystis physiology and engineered PCC7942 carbon-status experiments are separate
  contexts. Whole-cell growth, bicarbonate incorporation into sucrose, net oxygen
  release and artificial-acceptor PSII assays are distinct endpoints. No matched donor-to-ATP/NADPH/carbon
  budget or direct one-step cycle-to-biomass output is claimed.
- Canonical PSII/PSI/FNR light-reaction context is separate from engineered/evolved
  PSI-less growth. Reverse NDH-1 transfer, co-mutation effects, oxidase contributions,
  proton partitioning and natural occurrence remain unresolved or modeled. D1 P16033
  entry188/sequence1 is a reviewed Kazusa component reference, not the whole complex
  or an authenticated experimental stock. The Anbudurai source is a complete native
  abstract, not newly inspected full Methods or figures.
- Berg supplies secondary CBB biochemical context. Functional Rubisco, carboxylase
  molecular activity and the full pathway have distinct identities. Native GO reaction
  display direction is interpreted using the biological carboxylation direction; reference
  forms and selected participants do not establish physiological ionic speciation
  or a complete atom/charge/energy model.
- Singh2022 was inspected through preserved publisher PDF text extraction covering
  complete main text, all main Methods, six figure captions and data/accession statements.
  Original PDF/XML/HTML, figure pixels, supplementary bodies and raw proteomics were
  not acquired. Two-column ordering and comparison/unit encoding defects are retained
  rather than silently repaired.
- The first native XML attempt timed out without a body; a single separately recorded
  retry returned HTTP500 with its150-byte body retained. The observed publisher PDF
  link returned an expired-session HTTP400 response with92bytes retained. Canonical
  PMC HTML returned a21485-byte browser challenge that was not executed. The provider
  extraction is not an original PDF. Empty catalog results and generic get failures
  do not establish remote absence; library timeouts and policy were unchanged.
- The PCC7942 perturbations concern prepared-extract carboxylase capacity, with different
  export/import normalization. Bicarbonate/Mg preactivation and coupled NADH oxidation
  do not measure native fixation flux or intrinsic turnover per enzyme; NADH is a
  reporting reagent. Sucrose uptake is explicitly mixotrophic. Protein abundance,
  apparent PSII fluorescence and reporter organization are separate endpoints. No
  endogenous carbon sensor, direct transcriptional mediator, McdA/McdB mechanism or
  shell-disruption pathway is established.
- RbcS-mNeonGreen foci do not directly determine carboxysome size or prove identical
  native-subunit packaging. The beta-carboxysomal context does not inherit alpha-CsoSCA
  allostery, ectopic human-CA effects or an exact generic transporter identity. No
  newly reconstructed inorganic-carbon transport/CA mechanism is asserted.
- Reviewed Q31NB3 entry114/sequence1 is a472-residue PCC7942 cbbL/rbcL component,
  locusSynpcc7942_1426 and current proteomeUP000889800. The2022paper names UP000002717
  as its search database and does not explicitly cite Q31NB3. Native6HBC/6SMH experimental
  links are verified registry metadata, not newly inspected coordinates or full papers.
  Historical proteome equivalence, experimental stocks and inserted reporters are
  not sequence-authenticated.
- Incident light and functional Rubisco retain local reviewed identities; shared mapping
  owners and the locked ontology snapshot are unchanged. IPR033966 includes broader
  component/relative identities and does not by itself identify the functional holoenzyme.
  All selected source objects and source-specific prior inspection limits were reverified
  for current-target reuse.
- 22 selected source objects and immutable local library records verified; 22 publication
  receipts pending. Pending is not shared. No prior CBORG Tavily/Valency/Context7
  budget failure or Elsevier429 was retried, and no library limits, timeouts or pinned
  implementation changed.
tags:
- microbiology
- photolithoautotrophic
- light-energy
- calvin-cycle
- carboxysome
- rubisco
- carbon-status
```
