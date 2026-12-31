# TMAO respiration: terminal biochemistry, culture responses and pressure-context limits

- Review: 20261211T113724Z-tmao-terminal-biochemistry-native-physiology
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T10:35:41Z
- Finished UTC: 2026-12-11T11:37:24Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The TMAO graph separates direct TorCA biochemistry from native mixed-metabolism growth and transcription. Two semantic mismatches are corrected; two K-12 references have direct primary citations and qualified peptide identity. Pressure-associated omics remain contextual. Native energetic coupling, genetic necessity and full-complex architecture remain open.

## Scope And Provenance

One graph with seven nodes, seven edges and two protein examples; canonical/discussion notes and one overview-evidence note; record/repository histories and affected generated products.

Selection: One existing microbiology metabolism record selected after DMSO respiration. Native primary articles, figures, selected supplementary evidence and identity records were inspected. No paid research, batch expansion or delegation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 27e1f0dae167d912431d61375edc0e07c9a6b351.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000199 | data/traits/metabolism/trimethylamine_n_oxide_respiration.yaml | maintained | trimethylamine N-oxide respiration |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-graphs | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-graph-protein-taxa | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-predicate-domains | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-snippets | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-uniprot | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| ground-nodes | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| ground-predicates | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-proposals | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| check-biolink-coverage | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| gen-pages | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| gen-priority-dashboard | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| gen-discussions-data | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| validate-history | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| validate-products | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| audit-writers | passed | True | traitmech:000199 | Maintained validation or regeneration passed for the curated record and affected products. |
| qc | passed | True | traitmech:000199 | Full repository QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000199 | Every declared public input hash equals its committed blob. |
| derived-products | passed | True | traitmech:000199 | The search entry and rendered graph scientific fields equal the maintained record; other changed pages contain only a corpus timestamp change. |
| source-identity-canary | passed | True | traitmech:000199 | Schema, graph, predicate, snippet and protein checks passed. Nine excerpts match native JATS. Native identities, primary-citation links and seven unique peptide matches were checked. |

## Scientific And Domain Assessments

### Edges1–3: TorCA enables activity, input and product

graph: supported. Targets: traitmech:000199.

Purified engineered soluble TorC with TorA/TorD and menadiol supports measured derivatized TMA formation. Supplement S6 provides the TorC-plus-TMAO-alone control and subsequent TorA-dependent reoxidation. S5 establishes the product trace. S7A product kinetics and S7B/C viologen donor-oxidation readouts are distinct. Concentration inconsistencies, partial heme occupancy and analog donation preclude native-rate or energetic extrapolation.

### Edges0,4,5: acceptor use and mixed-metabolism growth

graph: supported. Targets: traitmech:000199.

MG1655 TMAO supplementation in anaerobic glucose-limited chemostats yields extracellular TMA, TMAO depletion and increased steady-state biomass in three biological replicates. Continued fermentation qualifies the response. No torA/torC intervention or direct ATP/proton measurement supports module-only sufficiency. The separate frmRAB fitness experiment is not used as a torCAD necessity test.

### Edge6: TMAO-induced torCAD transcription

graph: supported. Targets: traitmech:000199.

The culture perturbation directly increases torCAD transcript abundance; TorA immunoblot and intact-cell viologen activity are accompanying readouts. Inferred regulator activity, quinone-pool changes and specific TorTSR signaling steps are not asserted as directly tested mechanisms. Sampling-time and malformed numerical entries are retained as limits.

### Qualified Qiu overview note and exclusion from causal edges

evidence: supported. Targets: traitmech:000199.

Oxygen-supplied YLB-09 pressure/temperature comparisons measure intracellular metabolites and transcripts. Supplement S7 differs by temperature: torC/torA increase at15 C but decrease at4 C, while TMAO depletion is significant only in the15 C pressure comparison. S1 has no TMAO-treatment growth arm and a strain-name caption inconsistency. This supports context qualification without a direct TMA product, respiratory-growth or survival claim.

### Module description, scope and open architecture gap

graph: supported. Targets: traitmech:000199.

TorA crystallography, soluble-protein binding and crosslink-constrained AI complex models are distinct evidence. The selected sources do not observe a full TorCA structure or domain-motion trajectory. Supplement S8 shows prediction confidence/PAE; Table S1 is a TorA crystal and has a wavelength differing from main Methods. No raw structural or model reanalysis is claimed.

### Chemical, activity and whole-complex identities

grounding: supported. Targets: traitmech:000199.

CHEBI15724/18139 retain neutral TMAO/TMA identities without solution-protonation claims. Active GO0008810 is cellulase and is replaced by cytochrome-c-linked activity GO0050626; the reverse-written ontology equation is not used to infer proton stoichiometry. IPR041954 is a shared domain, replaced by the whole activity-defined complex GO1904852. TorA/TorC family entries are contextual; the TorC family label/description heme-count discrepancy does not become experimental evidence.

### Two reviewed K-12 reference components

grounding: supported. Targets: traitmech:000199.

Native P33225/P33226 entries have taxon83333, proteome UP000000625, PE1 and direct Panwar PMID/DOI citations. Complete sequence MD5s and seven selected unique Table3 peptide matches were verified. Engineered soluble TorC boundaries, tags, incomplete heme occupancy and inconsistent residue numbering are explicit. Complete experimental constructs, all crosslink assignments and historical stocks are not certified.

### Seventeen selected assets, nine excerpts and derived products

provenance: supported. Targets: traitmech:000199.

Native original hashes, library objects/records and pending receipt states were verified. All main figures, all Panwar supplemental figures/Table S1 and selected Qiu supplement panels were assessed. Task-created main-image bundles are distinguished from unchanged provider supplementary ZIPs. HTML challenge responses are excluded. Guarded curation, append-only history, regeneration and exact-commit QC accompany the source manifest.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1111/1462-2920.12726; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4949985/fullTextXML | supports | Native JATS identifiers and title verified; main scientific text, Methods, Tables 1–2 and all seven main figures assessed. MG1655 culture perturbation, extracellular NMR, biomass, transcription and artificial-donor activity are distinct from inferred regulatory and energetic mechanisms. Figures 1 and 7 are models; frmRAB fitness and copper phenotypes are separate. No direct ATP/proton flux or tor-gene necessity/rescue. Numerical and timepoint inconsistencies retained; raw ArrayExpress data and full bibliography unassessed. |
| source-2 | doi:10.3389/fmicb.2024.1467153; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11527400/fullTextXML | supports | Native JATS identifiers and title verified; main scientific text, Methods, captions and all seven main figures assessed. The YLB-09 pressure/temperature comparison uses oxygen-supplied FC40, intracellular NMR and transcripts. Main text reports tor-associated changes in supplements; direct TMA product, TMAO-dependent growth and tor-gene necessity are not established. Figure 6 TMAO significance differs across comparisons. Supplementary acquisition and assessment are recorded separately; no raw omics reanalysis or broad pathway validation. |
| source-3 | doi:10.3390/ijms252413331; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11727998/fullTextXML | supports | Native JATS identifiers and title verified; main scientific text, Methods, Tables 1–4 and all six main figures (seven image files) assessed. Engineered soluble TorC with partial heme occupancy and TorAD2 assays support binding, electron transfer and TMA product formation. Menadiol is a quinone analog; kinetic, concentration and construct-numbering discrepancies are retained. TorA crystallography is distinct from AI complex models and proposed hinge motion. Supplements are assessed separately; raw MS, image integrity, model reproduction, physiological ATP/proton flux and complete construct sequences are unassessed. |
| source-4 | source:ols:CHEBI15724-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15724 | context_only | Active neutral trimethylamine N-oxide identity, formula C3H9NO and charge 0 verified. Chemical identity does not establish a biological reaction or solution protonation. |
| source-5 | source:ols:CHEBI18139-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18139 | context_only | Active neutral trimethylamine identity, formula C3H9N and charge 0 verified. The analytical product name does not certify solution protonation or a balanced reaction. |
| source-6 | source:ols:GO0008810-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008810 | context_only | Active cellulase activity; rejects the previous TMAO reductase mapping. No claim that the correct term is absent. |
| source-7 | source:ols:GO0050626-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050626 | context_only | Active trimethylamine-N-oxide reductase (cytochrome c) molecular function; the assay uses reduced TorC. The ontology equation is written in reverse; the graph follows measured TMAO reduction without asserting proton stoichiometry. |
| source-8 | source:ols:GO1904852-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A1904852 | context_only | Active trimethylamine-N-oxide reductase (cytochrome c) complex; the native definition and K-12 TorA example match the taxon-agnostic TorCA terminal system. Exact membrane architecture remains unresolved. |
| source-9 | source:interpro:IPR041954-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR041954/ | context_only | Molybdopterin-binding C-terminal domain shared among TMAO, DMSO and biotin sulfoxide reductases. It does not identify the whole TorCA complex; the previous mapping is retracted. |
| source-10 | source:interpro:IPR011887-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011887/ | context_only | TorA protein family/TIGR02164, checked as a candidate component identity. The whole TorCA graph node uses GO1904852; family description text is not treated as primary experimental evidence. |
| source-11 | source:interpro:IPR009154-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR009154/ | context_only | TorC/YecK family, checked as component context. The native tetrahaem label differs from its pentaheme description/member TIGR02162; this is not a whole TorCA identifier. No mechanistic conclusion relies on family prose. |
| source-12 | source:uniprot:tmao-torca-reference-json; https://rest.uniprot.org/uniprotkb/search?query=accession%3AP33225+OR+accession%3AP33226&amp;format=json&amp;size=500 | context_only | Two reviewed K-12 references: P33225 TorA, 848 aa, entry196/sequence2, b0997; P33226 TorC, 390 aa, entry197/sequence3, b0996. Both have taxon83333, proteome UP000000625 and PE1 and directly index Panwar PMID39769096/DOI. MD5s verified; seven selected Table3 peptides match uniquely. Reference identity does not certify complete experimental constructs or historical stocks; domain/crosslink numbering limitations remain. |
| source-13 | source:pmc:PMC4949985-native-main-supplement-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC4949985/ | supports | Native JATS identifiers and title verified; main scientific text, Methods, Tables 1–2 and all seven main figures assessed. MG1655 culture perturbation, extracellular NMR, biomass, transcription and artificial-donor activity are distinct from inferred regulatory and energetic mechanisms. Figures 1 and 7 are models; frmRAB fitness and copper phenotypes are separate. No direct ATP/proton flux or tor-gene necessity/rescue. Numerical and timepoint inconsistencies retained; raw ArrayExpress data and full bibliography unassessed. Seven unchanged native JPEGs in a task-created ZIP with a manifest; this is not a publisher archive. All main figures were visually assessed. No supplementary asset links were present in the inspected article. |
| source-14 | source:pmc:PMC11527400-native-main-supplement-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC11527400/ | supports | Native JATS identifiers and title verified; main scientific text, Methods, captions and all seven main figures assessed. The YLB-09 pressure/temperature comparison uses oxygen-supplied FC40, intracellular NMR and transcripts. Main text reports tor-associated changes in supplements; direct TMA product, TMAO-dependent growth and tor-gene necessity are not established. Figure 6 TMAO significance differs across comparisons. Supplementary acquisition and assessment are recorded separately; no raw omics reanalysis or broad pathway validation. Seven unchanged native JPEGs in a task-created ZIP with a manifest; this is not a publisher archive. All main figures were visually assessed. The observed PMC supplement request returned an HTML reCAPTCHA challenge, retained privately and excluded from ZIP evidence. No challenge was solved. Separate public API acquisition and assessment are documented separately. |
| source-15 | source:pmc:PMC11727998-native-main-supplement-assets; https://pmc.ncbi.nlm.nih.gov/articles/PMC11727998/ | supports | Native JATS identifiers and title verified; main scientific text, Methods, Tables 1–4 and all six main figures (seven image files) assessed. Engineered soluble TorC with partial heme occupancy and TorAD2 assays support binding, electron transfer and TMA product formation. Menadiol is a quinone analog; kinetic, concentration and construct-numbering discrepancies are retained. TorA crystallography is distinct from AI complex models and proposed hinge motion. Supplements are assessed separately; raw MS, image integrity, model reproduction, physiological ATP/proton flux and complete construct sequences are unassessed. Seven unchanged native JPEGs in a task-created ZIP with a manifest; this is not a publisher archive. All main figures were visually assessed. The observed PMC supplement request returned an HTML reCAPTCHA challenge, retained privately and excluded from ZIP evidence. No challenge was solved. Separate public API acquisition and assessment are documented separately. |
| source-16 | source:europepmc:PMC11527400-supplementary-archive; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11527400/supplementaryFiles | supports | The Europe PMC package contains the original Data_Sheet_1.zip and main-figure derivatives. Supplementary DOCX title/authors match Qiu and Tang; all captions and the TMAO rows of Tables S1/S2 were read, and Figures S1 and S7 were visually assessed. S7 shows all six tor transcripts increased at 15 C under pressure, whereas at 4 C torR increases, torC/torA decrease and the other three comparisons are nonsignificant. The intracellular TMAO comparison is significant at 15 C but not 4 C. S1 measures pressure/temperature growth without a TMAO-treatment arm; its methods caption inconsistently names YLB-01. These are context-dependent associations, not proof of TMA product, TMAO-dependent growth or tor necessity. Other supplementary images, S3-S6 spreadsheets and raw omics were not assessed. Native nested archives and member hashes are preserved. |
| source-17 | source:europepmc:PMC11727998-supplementary-archive; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11727998/supplementaryFiles | supports | The Europe PMC package contains the original ijms-25-13331-s001.zip and main-figure derivatives. The nested ten-page PDF title/authors match Panwar et al.; all eight supplementary figures and Table S1 were visually assessed with their text. S6 shows reduced TorC unchanged after TMAO alone and reoxidized after TorA addition, at 10 uM proteins and 50 mM TMAO. S5 shows the derivatized TMA product; S7A measures TMA formation while the viologen assays in S7B/C monitor donor oxidation according to Methods. S3 stock concentration differs from the main Results; S8 is AI confidence/PAE evidence, not an observed complex structure or motion. Table S1 reports the TorA crystal, with a wavelength differing from the main Methods. No raw fits, model reproduction, image-integrity analysis, coordinates or diffraction reanalysis was performed. Native nested archives and member hashes are preserved. |

## Limits And Additional Notes

- MG1655 mixed respiratory/fermentative growth and engineered soluble TorC/TorAD2 biochemistry are complementary experimental contexts, not a single native genetic sufficiency test.
- Direct native tor-gene necessity/rescue, membrane electron transfer, ATP/proton stoichiometry and full TorCA structure remain unresolved. TorC domain motion is modeled, not directly observed.
- TorC heme occupancy is incomplete. Menadiol is a soluble quinone analog, while viologen comparisons monitor donor oxidation. Concentration, numerical, timepoint, construct-numbering and wavelength discrepancies are retained without silent correction.
- YLB-09 pressure-associated intracellular metabolites and transcripts differ by temperature and do not establish TMA product, TMAO-dependent growth or causal survival. The selected supplement has no TMAO-treatment growth arm.
- Reviewed K-12 references directly cite the biochemical study and selected peptides match uniquely; this does not certify complete experimental constructs, historical stocks or all residue-number conventions.
- All main figures, all Panwar supplementary figures/Table S1 and selected Qiu supplementary figures S1/S7 and TMAO table entries were assessed. Other Qiu supplementary images/spreadsheets, raw datasets, full bibliographies, image integrity and structural/model reanalysis remain unassessed.
- Publication receipts represent exact last-attempt states. Deferred durable local ingestion is not verified Drive publication; rejected acquisition bodies are excluded from evidence.
- Inherited definition, hierarchy, synonym, PROPOSED status and other overview evidence remain outside comprehensive revalidation. Author self-review is not independent or human scientific approval.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T113724Z-tmao-terminal-biochemistry-native-physiology
kind: record
repository: culturebotai/TraitMech
title: 'TMAO respiration: terminal biochemistry, culture responses and pressure-context
  limits'
started_at: '2026-12-11T10:35:41Z'
finished_at: '2026-12-11T11:37:24Z'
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
summary: The TMAO graph separates direct TorCA biochemistry from native mixed-metabolism
  growth and transcription. Two semantic mismatches are corrected; two K-12 references
  have direct primary citations and qualified peptide identity. Pressure-associated
  omics remain contextual. Native energetic coupling, genetic necessity and full-complex
  architecture remain open.
source:
  git_revision: 27e1f0dae167d912431d61375edc0e07c9a6b351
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
    sha256: f0aff542d8c7ed66672612035eeaafaf977c252bf840624b8a4c63780adf3043
    role: context
  - path: app/dashboard/priority.json
    sha256: ec5149c53990b3a9e597002652ad62d13106246023ae58b2203c49ff60143fb4
    role: context
  - path: app/discussions/data.js
    sha256: 1d1f6b75ffc8e75f6c6f075f15ebe8233e5f4ed1dbcb277e22dce126f20d05aa
    role: context
  - path: data/traits/metabolism/trimethylamine_n_oxide_respiration.yaml
    sha256: 2afa75bedcd0a062917c4d08889b7432cc5cfa94c1270bb2de769f1807d2264b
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
  - path: history/records/trimethylamine_n_oxide_respiration/2026-09-15T020145Z-codex-45b255.yaml
    sha256: f30ed97d0879e14111d51d1266ccf757237b440b5bdfbfc8d74f4ee53b244d22
    role: context
  - path: history/records/trimethylamine_n_oxide_respiration/2026-12-11T111745Z-codex-8d71d3.yaml
    sha256: 7da74c5ac48a0c66d81634937d4f3ad0f9942fcd2d2eb41a8c1abf2d2bc8ac38
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 2d8626782a11b98b7f62afe4dec5c37be94194d7eb09fc453a114f3eb6b3ee36
    role: context
  - path: pages/traits/metabolism/trimethylamine_n_oxide_respiration.html
    sha256: 420d6e14162706595138c2e57bba583702e29f9f11e111d5edf02ead004499b3
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8584a4d1c0e6668f9f85ea2790548e8efe1671087caf98c7add92d51dab13efb
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 17b6e157bf98a7888497d425db8dc944bd5079ac48009b0ae9d2def69df9b14f
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 8532b6fd236cea9cf6e1a3059bdf359d1362e9e002649fb5ed801325f2ccc719
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1a803f42bb3ab58db2eb9ed120771fabe9e187d395bd72ca298df47ce14cd0ed
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 045d9fca3b774e0a0b51b762208cc8e0ec29c4d6d7e4a66c9f48cc74c3830953
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 1a42bd7021b3d7e989a0ff6082957e8f133cb9ee2a3ad126d583d9b269aa519f
    role: context
  - path: research/tmao-causal-research-2026-12-11.md
    sha256: e96bd2a10acbff46c34537a41b0ba271b1cb643ed0a16e6a24c82cfc3871aabb
    role: context
  - path: research/tmao-causal-sources-2026-12-11.json
    sha256: bae0e8d3c18f3cc1ef53460fbea0702d69a9179b53303c44ecef6c19898e8783
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_trimethylamine_n_oxide_respiration_trait.py
    sha256: 92ef1bc42f26b9df73d94939a7823a655a2c0dd72cbb25087d31e93a6c5921b7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- target_id: traitmech:000199
  path: data/traits/metabolism/trimethylamine_n_oxide_respiration.yaml
  label: trimethylamine N-oxide respiration
  kind: maintained
  ownership_note: Maintained TraitRecord; guarded writer and both history layers required.
scope:
  description: One graph with seven nodes, seven edges and two protein examples; canonical/discussion
    notes and one overview-evidence note; record/repository histories and affected
    generated products.
  selection: One existing microbiology metabolism record selected after DMSO respiration.
    Native primary articles, figures, selected supplementary evidence and identity
    records were inspected. No paid research, batch expansion or delegation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000199
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Inherited definition, synonym, hierarchy, PROPOSED status and other overview
      evidence
    reason: Preserved outside this bounded graph assessment.
  - target: Native genetic necessity/rescue, membrane electron transfer, direct ATP/proton
      balance and TorC domain motion
    reason: Not established by the selected experiments; an OPEN gap is retained.
  - target: Other Qiu supplementary images/spreadsheets, raw datasets, full bibliographies,
      image integrity, model reproduction and full construct sequences
    reason: Outside the assessed evidence scope.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just audit-uniprot --merge-existing --accession P33225 --accession P33226
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration passed for the curated record and
    affected products.
  target_ids:
  - traitmech:000199
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed at the exact source commit.
  target_ids:
  - traitmech:000199
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Every declared public input hash equals its committed blob.
  target_ids:
  - traitmech:000199
  command: uv run --offline python .temp/causal-20261210/inspect_tmao_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The search entry and rendered graph scientific fields equal the maintained
    record; other changed pages contain only a corpus timestamp change.
  target_ids:
  - traitmech:000199
  command: uv run --offline python .temp/causal-20261210/verify_tmao_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-identity-canary
  name: source-identity-canary
  status: passed
  required: true
  summary: Schema, graph, predicate, snippet and protein checks passed. Nine excerpts
    match native JATS. Native identities, primary-citation links and seven unique
    peptide matches were checked.
  target_ids:
  - traitmech:000199
  command: uv run --offline python .temp/causal-20261210/check_tmao_draft.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1111/1462-2920.12726
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4949985/fullTextXML
  accessed_at: '2026-12-11T10:48:48.554281Z'
  support: supports
  summary: Native JATS identifiers and title verified; main scientific text, Methods,
    Tables 1–2 and all seven main figures assessed. MG1655 culture perturbation, extracellular
    NMR, biomass, transcription and artificial-donor activity are distinct from inferred
    regulatory and energetic mechanisms. Figures 1 and 7 are models; frmRAB fitness
    and copper phenotypes are separate. No direct ATP/proton flux or tor-gene necessity/rescue.
    Numerical and timepoint inconsistencies retained; raw ArrayExpress data and full
    bibliography unassessed.
  snapshot_sha256: b22e3e3e8ab664ad4add20f8e67d865954d0b6bb8efbe2b853bcb40f867a5168
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.3389/fmicb.2024.1467153
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11527400/fullTextXML
  accessed_at: '2026-12-11T10:51:27.552987Z'
  support: supports
  summary: Native JATS identifiers and title verified; main scientific text, Methods,
    captions and all seven main figures assessed. The YLB-09 pressure/temperature
    comparison uses oxygen-supplied FC40, intracellular NMR and transcripts. Main
    text reports tor-associated changes in supplements; direct TMA product, TMAO-dependent
    growth and tor-gene necessity are not established. Figure 6 TMAO significance
    differs across comparisons. Supplementary acquisition and assessment are recorded
    separately; no raw omics reanalysis or broad pathway validation.
  snapshot_sha256: fd66c1cf12e2b7a746e56a889d1e8a589f0e863fe43afa5b0a56a28faf242154
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.3390/ijms252413331
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11727998/fullTextXML
  accessed_at: '2026-12-11T10:52:11.964768Z'
  support: supports
  summary: Native JATS identifiers and title verified; main scientific text, Methods,
    Tables 1–4 and all six main figures (seven image files) assessed. Engineered soluble
    TorC with partial heme occupancy and TorAD2 assays support binding, electron transfer
    and TMA product formation. Menadiol is a quinone analog; kinetic, concentration
    and construct-numbering discrepancies are retained. TorA crystallography is distinct
    from AI complex models and proposed hinge motion. Supplements are assessed separately;
    raw MS, image integrity, model reproduction, physiological ATP/proton flux and
    complete construct sequences are unassessed.
  snapshot_sha256: 146e63ef4bbc8e7bf0850294d5b15c361aac9941fcf8229bb64b753f7a887bc7
- evidence_id: source-4
  kind: database
  reference: source:ols:CHEBI15724-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15724
  accessed_at: '2026-12-11T10:52:35.623434Z'
  support: context_only
  summary: Active neutral trimethylamine N-oxide identity, formula C3H9NO and charge
    0 verified. Chemical identity does not establish a biological reaction or solution
    protonation.
  snapshot_sha256: 0935e3e98d86e5749abe6e1670e25dd331cb63df8d0970ea886f0a3247e56431
- evidence_id: source-5
  kind: database
  reference: source:ols:CHEBI18139-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18139
  accessed_at: '2026-12-11T10:52:36.629948Z'
  support: context_only
  summary: Active neutral trimethylamine identity, formula C3H9N and charge 0 verified.
    The analytical product name does not certify solution protonation or a balanced
    reaction.
  snapshot_sha256: 503ac2c686e41588b8e4cebbade0f7be073f9ab697e600f5aba3274d4e2121a7
- evidence_id: source-6
  kind: database
  reference: source:ols:GO0008810-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008810
  accessed_at: '2026-12-11T10:52:37.374545Z'
  support: context_only
  summary: Active cellulase activity; rejects the previous TMAO reductase mapping.
    No claim that the correct term is absent.
  snapshot_sha256: 86ac30608a03ea576474e07fe7d688db653e19dff0d27b7bef632f4ee14a22db
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0050626-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050626
  accessed_at: '2026-12-11T10:58:22.633465Z'
  support: context_only
  summary: Active trimethylamine-N-oxide reductase (cytochrome c) molecular function;
    the assay uses reduced TorC. The ontology equation is written in reverse; the
    graph follows measured TMAO reduction without asserting proton stoichiometry.
  snapshot_sha256: 7364932016bce112c6a44d38faeec6f734656388860f0df074d9bcfc5c15513d
- evidence_id: source-8
  kind: database
  reference: source:ols:GO1904852-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A1904852
  accessed_at: '2026-12-11T10:58:30.233478Z'
  support: context_only
  summary: Active trimethylamine-N-oxide reductase (cytochrome c) complex; the native
    definition and K-12 TorA example match the taxon-agnostic TorCA terminal system.
    Exact membrane architecture remains unresolved.
  snapshot_sha256: 68abd8d5505bae020cdcb2b5c43d5c2cf0710ba83354f13895fecedb491fe49a
- evidence_id: source-9
  kind: database
  reference: source:interpro:IPR041954-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR041954/
  accessed_at: '2026-12-11T10:52:38.237805Z'
  support: context_only
  summary: Molybdopterin-binding C-terminal domain shared among TMAO, DMSO and biotin
    sulfoxide reductases. It does not identify the whole TorCA complex; the previous
    mapping is retracted.
  snapshot_sha256: eb0dd3d5790f229b36d601d7ba23d4846a676b65cee6735cab9c6671f266dc76
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR011887-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011887/
  accessed_at: '2026-12-11T11:00:01.847323Z'
  support: context_only
  summary: TorA protein family/TIGR02164, checked as a candidate component identity.
    The whole TorCA graph node uses GO1904852; family description text is not treated
    as primary experimental evidence.
  snapshot_sha256: 0476be02a83904d8fce7ad6068b742bfc359b687915090e6860c1cf2811a140c
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR009154-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR009154/
  accessed_at: '2026-12-11T11:00:02.817774Z'
  support: context_only
  summary: TorC/YecK family, checked as component context. The native tetrahaem label
    differs from its pentaheme description/member TIGR02162; this is not a whole TorCA
    identifier. No mechanistic conclusion relies on family prose.
  snapshot_sha256: 4b801cb047b47d2a4bbc6f2b78c0c099f4b4ab938f147ffc9cb18b776be0243f
- evidence_id: source-12
  kind: database
  reference: source:uniprot:tmao-torca-reference-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=accession%3AP33225+OR+accession%3AP33226&format=json&size=500
  accessed_at: '2026-12-11T10:52:39.015825Z'
  support: context_only
  summary: 'Two reviewed K-12 references: P33225 TorA, 848 aa, entry196/sequence2,
    b0997; P33226 TorC, 390 aa, entry197/sequence3, b0996. Both have taxon83333, proteome
    UP000000625 and PE1 and directly index Panwar PMID39769096/DOI. MD5s verified;
    seven selected Table3 peptides match uniquely. Reference identity does not certify
    complete experimental constructs or historical stocks; domain/crosslink numbering
    limitations remain.'
  snapshot_sha256: 8cf0d14a56c5fd5c59ef683d29228245d9c204ea4e09225a353cb6b6a7e2ac61
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:PMC4949985-native-main-supplement-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC4949985/
  accessed_at: '2026-12-11T10:55:06.526634Z'
  support: supports
  summary: Native JATS identifiers and title verified; main scientific text, Methods,
    Tables 1–2 and all seven main figures assessed. MG1655 culture perturbation, extracellular
    NMR, biomass, transcription and artificial-donor activity are distinct from inferred
    regulatory and energetic mechanisms. Figures 1 and 7 are models; frmRAB fitness
    and copper phenotypes are separate. No direct ATP/proton flux or tor-gene necessity/rescue.
    Numerical and timepoint inconsistencies retained; raw ArrayExpress data and full
    bibliography unassessed. Seven unchanged native JPEGs in a task-created ZIP with
    a manifest; this is not a publisher archive. All main figures were visually assessed.
    No supplementary asset links were present in the inspected article.
  snapshot_sha256: af4e0399d55aa349ad986481e5aba1d9a096ee862546a2008a1542fa551e4ac4
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:PMC11527400-native-main-supplement-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11527400/
  accessed_at: '2026-12-11T10:55:58.308952Z'
  support: supports
  summary: Native JATS identifiers and title verified; main scientific text, Methods,
    captions and all seven main figures assessed. The YLB-09 pressure/temperature
    comparison uses oxygen-supplied FC40, intracellular NMR and transcripts. Main
    text reports tor-associated changes in supplements; direct TMA product, TMAO-dependent
    growth and tor-gene necessity are not established. Figure 6 TMAO significance
    differs across comparisons. Supplementary acquisition and assessment are recorded
    separately; no raw omics reanalysis or broad pathway validation. Seven unchanged
    native JPEGs in a task-created ZIP with a manifest; this is not a publisher archive.
    All main figures were visually assessed. The observed PMC supplement request returned
    an HTML reCAPTCHA challenge, retained privately and excluded from ZIP evidence.
    No challenge was solved. Separate public API acquisition and assessment are documented
    separately.
  snapshot_sha256: c7404f380ec0457f583e997ab1e87bb9fd539ae971fdfd0bb4090ed05ced8250
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:PMC11727998-native-main-supplement-assets
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC11727998/
  accessed_at: '2026-12-11T10:56:04.211760Z'
  support: supports
  summary: Native JATS identifiers and title verified; main scientific text, Methods,
    Tables 1–4 and all six main figures (seven image files) assessed. Engineered soluble
    TorC with partial heme occupancy and TorAD2 assays support binding, electron transfer
    and TMA product formation. Menadiol is a quinone analog; kinetic, concentration
    and construct-numbering discrepancies are retained. TorA crystallography is distinct
    from AI complex models and proposed hinge motion. Supplements are assessed separately;
    raw MS, image integrity, model reproduction, physiological ATP/proton flux and
    complete construct sequences are unassessed. Seven unchanged native JPEGs in a
    task-created ZIP with a manifest; this is not a publisher archive. All main figures
    were visually assessed. The observed PMC supplement request returned an HTML reCAPTCHA
    challenge, retained privately and excluded from ZIP evidence. No challenge was
    solved. Separate public API acquisition and assessment are documented separately.
  snapshot_sha256: f5428db76032ed519f51b70c269496bda14d66beba19e29544578ce3095194cf
- evidence_id: source-16
  kind: primary_source
  reference: source:europepmc:PMC11527400-supplementary-archive
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11527400/supplementaryFiles
  accessed_at: '2026-12-11T11:01:25.875452Z'
  support: supports
  summary: The Europe PMC package contains the original Data_Sheet_1.zip and main-figure
    derivatives. Supplementary DOCX title/authors match Qiu and Tang; all captions
    and the TMAO rows of Tables S1/S2 were read, and Figures S1 and S7 were visually
    assessed. S7 shows all six tor transcripts increased at 15 C under pressure, whereas
    at 4 C torR increases, torC/torA decrease and the other three comparisons are
    nonsignificant. The intracellular TMAO comparison is significant at 15 C but not
    4 C. S1 measures pressure/temperature growth without a TMAO-treatment arm; its
    methods caption inconsistently names YLB-01. These are context-dependent associations,
    not proof of TMA product, TMAO-dependent growth or tor necessity. Other supplementary
    images, S3-S6 spreadsheets and raw omics were not assessed. Native nested archives
    and member hashes are preserved.
  snapshot_sha256: f793073b69b3c62d9805497f38b7130327954abc447479168f63e763bffd4fdb
- evidence_id: source-17
  kind: primary_source
  reference: source:europepmc:PMC11727998-supplementary-archive
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11727998/supplementaryFiles
  accessed_at: '2026-12-11T11:02:30.229174Z'
  support: supports
  summary: The Europe PMC package contains the original ijms-25-13331-s001.zip and
    main-figure derivatives. The nested ten-page PDF title/authors match Panwar et
    al.; all eight supplementary figures and Table S1 were visually assessed with
    their text. S6 shows reduced TorC unchanged after TMAO alone and reoxidized after
    TorA addition, at 10 uM proteins and 50 mM TMAO. S5 shows the derivatized TMA
    product; S7A measures TMA formation while the viologen assays in S7B/C monitor
    donor oxidation according to Methods. S3 stock concentration differs from the
    main Results; S8 is AI confidence/PAE evidence, not an observed complex structure
    or motion. Table S1 reports the TorA crystal, with a wavelength differing from
    the main Methods. No raw fits, model reproduction, image-integrity analysis, coordinates
    or diffraction reanalysis was performed. Native nested archives and member hashes
    are preserved.
  snapshot_sha256: 624fa0b492cd80de989b0114053b1f5bfc63f2c170d360ce2d2f5537c1c678ae
assessments:
- assessment_id: terminal-reaction
  area: graph
  topic: 'Edges1–3: TorCA enables activity, input and product'
  outcome: supported
  summary: Purified engineered soluble TorC with TorA/TorD and menadiol supports measured
    derivatized TMA formation. Supplement S6 provides the TorC-plus-TMAO-alone control
    and subsequent TorA-dependent reoxidation. S5 establishes the product trace. S7A
    product kinetics and S7B/C viologen donor-oxidation readouts are distinct. Concentration
    inconsistencies, partial heme occupancy and analog donation preclude native-rate
    or energetic extrapolation.
  target_ids:
  - traitmech:000199
  evidence_ids:
  - source-3
  - source-15
  - source-17
- assessment_id: native-physiology
  area: graph
  topic: 'Edges0,4,5: acceptor use and mixed-metabolism growth'
  outcome: supported
  summary: MG1655 TMAO supplementation in anaerobic glucose-limited chemostats yields
    extracellular TMA, TMAO depletion and increased steady-state biomass in three
    biological replicates. Continued fermentation qualifies the response. No torA/torC
    intervention or direct ATP/proton measurement supports module-only sufficiency.
    The separate frmRAB fitness experiment is not used as a torCAD necessity test.
  target_ids:
  - traitmech:000199
  evidence_ids:
  - source-1
  - source-13
- assessment_id: transcription
  area: graph
  topic: 'Edge6: TMAO-induced torCAD transcription'
  outcome: supported
  summary: The culture perturbation directly increases torCAD transcript abundance;
    TorA immunoblot and intact-cell viologen activity are accompanying readouts. Inferred
    regulator activity, quinone-pool changes and specific TorTSR signaling steps are
    not asserted as directly tested mechanisms. Sampling-time and malformed numerical
    entries are retained as limits.
  target_ids:
  - traitmech:000199
  evidence_ids:
  - source-1
  - source-13
- assessment_id: pressure-boundary
  area: evidence
  topic: Qualified Qiu overview note and exclusion from causal edges
  outcome: supported
  summary: 'Oxygen-supplied YLB-09 pressure/temperature comparisons measure intracellular
    metabolites and transcripts. Supplement S7 differs by temperature: torC/torA increase
    at15 C but decrease at4 C, while TMAO depletion is significant only in the15 C
    pressure comparison. S1 has no TMAO-treatment growth arm and a strain-name caption
    inconsistency. This supports context qualification without a direct TMA product,
    respiratory-growth or survival claim.'
  target_ids:
  - traitmech:000199
  evidence_ids:
  - source-2
  - source-14
  - source-16
- assessment_id: complex-model-boundary
  area: graph
  topic: Module description, scope and open architecture gap
  outcome: supported
  summary: TorA crystallography, soluble-protein binding and crosslink-constrained
    AI complex models are distinct evidence. The selected sources do not observe a
    full TorCA structure or domain-motion trajectory. Supplement S8 shows prediction
    confidence/PAE; Table S1 is a TorA crystal and has a wavelength differing from
    main Methods. No raw structural or model reanalysis is claimed.
  target_ids:
  - traitmech:000199
  evidence_ids:
  - source-3
  - source-15
  - source-17
- assessment_id: grounding
  area: grounding
  topic: Chemical, activity and whole-complex identities
  outcome: supported
  summary: CHEBI15724/18139 retain neutral TMAO/TMA identities without solution-protonation
    claims. Active GO0008810 is cellulase and is replaced by cytochrome-c-linked activity
    GO0050626; the reverse-written ontology equation is not used to infer proton stoichiometry.
    IPR041954 is a shared domain, replaced by the whole activity-defined complex GO1904852.
    TorA/TorC family entries are contextual; the TorC family label/description heme-count
    discrepancy does not become experimental evidence.
  target_ids:
  - traitmech:000199
  evidence_ids:
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
- assessment_id: protein-identity
  area: grounding
  topic: Two reviewed K-12 reference components
  outcome: supported
  summary: Native P33225/P33226 entries have taxon83333, proteome UP000000625, PE1
    and direct Panwar PMID/DOI citations. Complete sequence MD5s and seven selected
    unique Table3 peptide matches were verified. Engineered soluble TorC boundaries,
    tags, incomplete heme occupancy and inconsistent residue numbering are explicit.
    Complete experimental constructs, all crosslink assignments and historical stocks
    are not certified.
  target_ids:
  - traitmech:000199
  evidence_ids:
  - source-3
  - source-12
- assessment_id: provenance-products
  area: provenance
  topic: Seventeen selected assets, nine excerpts and derived products
  outcome: supported
  summary: Native original hashes, library objects/records and pending receipt states
    were verified. All main figures, all Panwar supplemental figures/Table S1 and
    selected Qiu supplement panels were assessed. Task-created main-image bundles
    are distinguished from unchanged provider supplementary ZIPs. HTML challenge responses
    are excluded. Guarded curation, append-only history, regeneration and exact-commit
    QC accompany the source manifest.
  target_ids:
  - traitmech:000199
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - source-12
findings: []
actions: []
links:
- research/tmao-causal-research-2026-12-11.md
- research/tmao-causal-sources-2026-12-11.json
- history/records/trimethylamine_n_oxide_respiration/2026-12-11T111745Z-codex-8d71d3.yaml
limitations:
- MG1655 mixed respiratory/fermentative growth and engineered soluble TorC/TorAD2
  biochemistry are complementary experimental contexts, not a single native genetic
  sufficiency test.
- Direct native tor-gene necessity/rescue, membrane electron transfer, ATP/proton
  stoichiometry and full TorCA structure remain unresolved. TorC domain motion is
  modeled, not directly observed.
- TorC heme occupancy is incomplete. Menadiol is a soluble quinone analog, while viologen
  comparisons monitor donor oxidation. Concentration, numerical, timepoint, construct-numbering
  and wavelength discrepancies are retained without silent correction.
- YLB-09 pressure-associated intracellular metabolites and transcripts differ by temperature
  and do not establish TMA product, TMAO-dependent growth or causal survival. The
  selected supplement has no TMAO-treatment growth arm.
- Reviewed K-12 references directly cite the biochemical study and selected peptides
  match uniquely; this does not certify complete experimental constructs, historical
  stocks or all residue-number conventions.
- All main figures, all Panwar supplementary figures/Table S1 and selected Qiu supplementary
  figures S1/S7 and TMAO table entries were assessed. Other Qiu supplementary images/spreadsheets,
  raw datasets, full bibliographies, image integrity and structural/model reanalysis
  remain unassessed.
- Publication receipts represent exact last-attempt states. Deferred durable local
  ingestion is not verified Drive publication; rejected acquisition bodies are excluded
  from evidence.
- Inherited definition, hierarchy, synonym, PROPOSED status and other overview evidence
  remain outside comprehensive revalidation. Author self-review is not independent
  or human scientific approval.
tags:
- microbiology
- tmao
- respiration
- biochemistry
- primary-evidence
```
