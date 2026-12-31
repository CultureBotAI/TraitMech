# Phototrophy: reaction-center and proteorhodopsin energy conservation

- Review: 20261212T182652Z-phototrophy-energy-conservation-mechanisms
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T17:48:11Z
- Finished UTC: 2026-12-12T18:26:52Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the committed parent graph separating canonical oxygenic, purple-bacterial cyclic and proteorhodopsin mechanisms, with explicit membrane energization, ATP synthesis and ATP output. Distinguish native growth from recombinant or isolated-membrane readouts, and experimental support from biochemical background and registry identity.

## Scope And Provenance

The complete 13-node, 17-edge graph, existing definition and hierarchy, canonical examples, D1 and proteorhodopsin references, evidence, discussions, history and affected products.

Selection: One complete phototrophy parent record; no record sampling or child-record edits.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9d63d75fba20e489d00653aa92189f7f93554ef6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000037 | data/traits/metabolism/phototrophy.yaml | maintained | phototrophy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000037 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000037 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000037 | Public review inputs match exact committed blobs. |
| derived-products | passed | True | traitmech:000037 | Rendered scientific graph fields and search entries match the record. Unrelated protein uses, definition, mapping owners and locked ontology manifest are preserved; reports were regenerated through the maintained recipe. |
| source-integrity | passed | True | traitmech:000037 | Seventeen scientific/identity originals plus the separately assessed PATO original and local library records were verified. All eighteen receipts are pending; no shared-publication claim is made. |
| candidate-science | passed | True | traitmech:000037 | Twenty-four exact excerpt occurrences, graph and predicate typing, discussion anchors, snippet quality and corpus compatibility passed. An initial private quote spanning a PDF column boundary was corrected before the frozen candidate; no maintained validator was changed. |
| focused-uniprot | passed | True | traitmech:000037 | Q9F7P4 and P16033 passed the maintained live accession audit with zero findings. Reference entries do not authenticate experimental stocks or constructs. |

## Scientific And Domain Assessments

### Light-energy conservation, carbon assimilation and growth

identity: supported. Targets: traitmech:000037.

The existing broad definition and parent identity are retained. Bryant-Frigaard terminology distinguishes phototrophy from CO2-fixing photosynthesis; it is review authority, not an experimental mechanism. The parent represents alternative energy-conservation branches without making carbon fixation or enhanced growth universal. Illumination, pigment presence or a generic rhodopsin annotation alone does not establish the trait.

### Retinal-dependent pumping in defined recombinant systems

graph: supported. Targets: traitmech:000037.

Edges light_energy/proteorhodopsin -&gt; proton_pumping, proton_pumping -&gt; all_trans_retinal (depends on), and proton_pumping -&gt; proton_motive_force describe the original EBAC31A08 mechanism. Beja Figures 3-5 and Methods notes distinguish external acidification from electrical potential in right-side-out vesicles. The all-trans-retinal identity is a chromophore reference, not a consumed substrate per proton. The branch is restricted to a proton pump; channels, sensors, all other ion specificities and universal pH-independent direction are excluded.

### Oxygenic and purple-bacterial context

graph: supported. Targets: traitmech:000037.

Light-supported photosynthetic_electron_transport and phototrophy_purple_cyclic_transfer are distinct represented pathways. PSII contributes water-derived electrons in the oxygenic branch, rather than being mandatory for all phototrophy. Ludwiczak canonical Introduction/Figure 1 context is distinguished from evolved PSI-independent physiology and its unresolved reverse-NDH-1 proposal. Altamura cyclic RC/quinone/bc1/c2 organization is biochemical background; chromatophore ATP output and separate pyranine proton-uptake experiments do not directly measure every intermediate flux. Net NADPH production is not attributed to the proton gradient.

### Membrane energy, ATP-synthesis process and product

graph: supported. Targets: traitmech:000037.

The proton_motive_force -&gt; atp_synthesis and atp_synthase -&gt; atp_synthesis edges separate energy supply from the catalyst; atp_synthesis -&gt; atp explicitly represents output. Martinez environmental alphaproteobacterial fosmids HF10_19P19/HF10_25F10 in EPI300 are not the original EBAC31A08 construct. CCCP abolished pH and ATP responses; DCCD blocked ATP accumulation while preserving pH change. Luciferase measures net ATP pools, not gross flux. Saphon abstract independently links valinomycin-enhanced electrical-potential decay with ATP inhibition in chromatophores. Inhibitors do not establish a subunit knockout, purified reconstitution or universal coupling ratio.

### Conditional Dokdonia MED134 physiology

evidence: supported. Targets: traitmech:000037.

The MED134 canonical example is supported by the complete Kimura abstract: light-enhanced growth under low-carbon conditions, retinal-biosynthesis inhibition and sodium-linked NQR involvement. These conditions are retained rather than transferred to all cells carrying proteorhodopsin. Retinal inhibition is not a PR-gene deletion. Native taxonomy 313590 supplies an active registry name with species rank and historical alternative names; it neither proves phototrophy nor authenticates a historical stock or genome. Synechocystis remains an oxygenic model at species context.

### Family, complex, components and source taxa

grounding: supported. Targets: traitmech:000037.

The taxon-agnostic proteorhodopsin family is grounded by InterPro, with Q9F7P4 entry 99/sequence 1 as the EBAC31A08 example. Its electronic channel annotation is not adopted as the active-pump mechanism. P16033 entry 188/sequence 1 is a Kazusa D1 reference, proteome UP000001425, including psbA2 and psbA3; it denotes one PSII component rather than the whole complex. Canonical taxa need not equal these reference-protein taxa. Neither entry authenticates environmental fosmids or every experimental stock; Anbudurai is bounded complete-abstract evidence for D1 membership in PSII.

### Incident energy versus emission-intensity quality

grounding: supported. Targets: traitmech:000037.

PATO:0001717 describes radiation-emitting intensity, so the incident light_energy node is left ungrounded after retracting that mismatched identity. This does not change the corpus-wide closeMatch owner. Selected ATP/retinal and ATP-process/complex registries establish reference semantics rather than physiological flux, chemical speciation or exact whole-cell stoichiometry. The proton-motive-force METPO identifier is explicitly a repository proposal placeholder. The exact full PATO hash is provenance for the selected stanza, not a manual audit of every term.

### Guarded curation and bounded source inspection

provenance: supported. Targets: traitmech:000037.

All 18 selected/reused originals, local library records and 24 exact excerpt occurrences were verified, with publication pending. Original PDF coverage from prior child reviews is distinguished from current rereading and abstract/web-extraction limits. The guarded writer, per-record event, append-only history, 19 maintained preparation commands, focused protein audit, regenerated products and exact-source full QC are verified. Full locked ontology inputs were reused without changing pins; the prior oversized ChEBI import limitation remains documented in photosynthesis provenance and is not presented as a new successful import. No paid call, independent review or status promotion occurred, and retained CBORG budget failures were respected.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | DOI:10.1016/j.tim.2006.09.001; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1016%2Fj.tim.2006.09.001&amp;format=json&amp;resultType=core&amp;pageSize=1 | context_only | Complete native MED abstract and identity/access metadata inspected. This is a narrative review, not a new primary experiment. The abstract alone does not authenticate the detailed definition, Box 1, reaction-center pathways, carbon-fixation requirement or historical taxon-specific claims. |
| source-2 | DOI:10.1016/j.tim.2006.09.001; https://www.academia.edu/13716917/Prokaryotic_photosynthesis_and_phototrophy_illuminated | context_only | Author-associated Academia page text extraction inspected for title/DOI, opening glossary, Box1 and surrounding discussion. Columns are interleaved and OCR contains defects. No original PDF bytes, page images, figures or supplements were acquired; complete original-paper inspection is not claimed. The native MED abstract separately verifies identity and review classification. Do not use this extraction for exact quotation anchors or primary experimental evidence. |
| source-3 | doi:10.1126/science.289.5486.1902; https://hahana.soest.hawaii.edu/cmoreserver/summercourse/2012/documents/delong_06-07-12/bejascirhodop.pdf | supports | All five original PDF pages1902–1906 were rendered and visually read, including the complete target article, Figures1–5 and experimental notes17/20/34. Native layout text was checked as a search aid. The beginning of page1902 contains the preceding article references and the end of page1906 begins a different article; these incidental adjacent materials are preserved in the original PDF but excluded from the scientific assessment. Raw experimental data and cited external protocols were not independently inspected. Title/authors/journal/pages/date match the selected primary PubMed identity; the DOI is bibliographic identity, not a claim that a DOI string is printed inside this2000 PDF. |
| source-4 | doi:10.1073/pnas.0611470104; https://pmc.ncbi.nlm.nih.gov/articles/PMC1838496/ | supports | Native bibliographic identity, complete scientific main text (h2/h3/p blocks17–68) and all three figure captions were read, including Methods, Results and Discussion. Truncated discussion blocks50–51 were separately reread in full. Figure pixels, supplementary tables and raw data were not inspected. PMC HTML was read directly; the web-browser access challenge and search discovery remain separate provenance. |
| source-5 | source:uniprot:Q9F7P4-json; https://rest.uniprot.org/uniprotkb/Q9F7P4.json | context_only | Native accession, reviewed status, entry/sequence versions, taxon, recommended protein name, sequence length and residue231, function/subcellular/PTM comments, signal and modified-residue features, all GO/InterPro cross-references and bibliography titles/identifiers were inspected. Linked InterPro/GO pages and all cited papers were not thereby inspected; bibliography entries are discovery leads only. |
| source-6 | doi:10.1038/ismej.2011.36; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:21472017%20AND%20SRC:MED&amp;resultType=core&amp;format=json | supports | Native Europe PMC MED bibliographic identity and complete primary abstract were read. The API marks the paper isOpenAccess=N. Full detailed Methods, figure pixels, supplements, raw data and exact inhibitor/strain construction details were not inspected. Initial web-reader access showed only an abstract and partial article window; subsequent full-window requests returned browser challenges. Native HTML and XML access failures are preserved; no full-text inspection is claimed. |
| source-7 | DOI:10.1038/s41467-026-74903-2; https://www.nature.com/articles/s41467-026-74903-2.pdf | supports | All 15 pages of the original publisher PDF were visually inspected, including title/date/abstract, complete Introduction/Results/Discussion/Methods, Figures 1-7, Tables 1-3, references and rights notice; layout text was cross-checked. Supplementary figures/tables, reporting summary, source-data spreadsheets, raw sequencing/proteomics repositories and individual construct sequences were not acquired or independently reanalysed. |
| source-8 | source:uniprot:P16033-json; https://rest.uniprot.org/uniprotkb/P16033.json | context_only | Inspected native accession/status, names, taxon/strain, both gene/locus entries, entry and sequence versions, complete 360-aa sequence, chain/propeptide features, protein-existence level, function/subunit/PTM summaries, Proteomes/InterPro/PDB cross-references, and all nine reference titles with selected DOI/PMID links. No original structures or causal experiments were inspected through this database entry. |
| source-9 | DOI:10.1073/pnas.91.17.8082; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8058761+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native Europe PMC MED abstract and bibliographic/access metadata inspected. Original full Methods/results/figures, growth and assay conditions, construct sequences, detection limits and raw data were not inspected. Publisher/institutional PDF access failures are retained separately; no remote-library absence is inferred from the generic get failure. |
| source-10 | CHEBI:15422; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422 | context_only | Native identifier, active status, label, definition when present, formula, charge, stereochemical structure and cross-references inspected. The reference form does not establish measured assay speciation, concentration, flux or a balanced complete cellular reaction. |
| source-11 | DOI:10.1073/pnas.2012170118; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A33526592+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native MED abstract and bibliographic/access metadata inspected. Verbatim anchors may use this native abstract. Detailed preparation, controls and mechanism are assessed separately through a bounded web-extraction artifact; original PDF bytes, figure pixels, supplements and raw data remain unavailable. |
| source-12 | DOI:10.1073/pnas.2012170118; https://iris.cnr.it/retrieve/8d347271-fa0a-49ac-a221-347cb0eb0f27/2021%20Altamura%20PNAS.pdf | supports | Web-tool text excerpts from the institutional PDF span identity, main sections, Methods, figure captions and bibliography. Original PDF bytes and figure pixels were not acquired; page-screenshot attempts did not supply inspectable pixels. The extraction has encoding defects and small line omissions, so complete-original inspection and quantitative figure verification are not claimed. Exact quotation anchors require the separately acquired native abstract. |
| source-13 | DOI:10.1016/0005-2728(75)90158-9; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A1080674+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native MED abstract and bibliographic/access metadata inspected. The opening sentence is malformed in the native abstract; it is preserved and not used for quantitative inference. Full Methods, figures, exact strain, buffer/ion concentrations, ATP assay chemistry, uncertainty estimates and raw data were not inspected. |
| source-14 | GO:0006754; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006754 | context_only | Complete native term identity, definition, namespace, nonobsolete status, synonyms, annotations and citations inspected; linked hierarchy pages and cited originals were not acquired through this response. |
| source-15 | source:uniprot-taxonomy:313590-json; https://rest.uniprot.org/taxonomy/313590.json | context_only | Complete native UniProt taxonomy JSON inspected: taxon identifier, current scientific name, active/hidden flags, rank, parent, alternate names, lineage and statistics. Registry taxonomy is distinct from sequence authentication of a historical experimental stock and does not establish phototrophy. |
| source-16 | source:ols:CHEBI17898-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17898 | context_only | Native identifier, active status, label, definition and namespace inspected; chemical formula, formal charge and structure fields inspected where supplied. This is identity evidence, not an organism-specific experiment. The definition specifies all four exocyclic double bonds as trans; use this exact identity for the all-trans-retinal chromophore and formal cleavage product. |
| source-17 | source:ols:GO0045259-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259 | context_only | Native term metadata, definition, namespace, synonyms and citations read; semantic identity is separate from strain-specific experimental support and measured stoichiometry. |
| source-18 | source:obo:pato-2025-05-14-obo; https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo | context_only | Exact full PATO snapshot matches the unchanged lock. Selected PATO:0001717 stanza was read for identifier, label, definition, parent and obsolete flag; no manual review of all terms is claimed. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off, status promotion, paid research, delegation, PR or merge.
- Representative oxygenic, purple-bacterial and proteorhodopsin branches come from distinct experimental systems. They do not constitute one reconstructed organism or cover every phototrophic architecture, ion specificity, carbon-assimilation pathway or energy budget.
- Beja 2000 original five-page PDF and figures were inspected in the prior child review; relevant native passages were reread here. Recombinant EBAC31A08 expression and right-side-out vesicles establish retinal-dependent pumping, not native SAR86 growth or ATP production. Detailed proton-relay chemistry and universal pH-dependent direction are not asserted.
- Martinez 2007 complete native main text and three figure captions were inspected. Figure pixels, supplements and raw data were not assessed. The environmental alphaproteobacterial fosmids in EPI300 differ from the original EBAC31A08 clone. Luciferase measures net ATP pools; CCCP/DCCD evidence is not a subunit knockout or purified reconstitution.
- Altamura 2021 is supported by a complete native abstract and bounded institutional extraction. Original PDF pixels, supplements and raw data were unavailable. Cyclic-chain background, separate proton-uptake readouts, ATP endpoint and calculated turnover/voltage are distinguished.
- Saphon 1975 is a complete native abstract inspection supporting the electrical-component/ATP dependency under valinomycin perturbation. Full Methods, figure pixels, exact strain and partition controls were not inspected. The malformed opening sentence and quantitative thresholds are not reused.
- Ludwiczak 2026 full main paper was inspected in the oxygenic child review; relevant native context was reread here. Canonical electron-transfer background is distinct from engineered/evolved PSI-independent carbon fixation. Reverse NDH-1 flux, modeled energy allocations and background-dependent effects remain unresolved; supplements and raw data were not inspected.
- Anbudurai 1994 is complete-abstract evidence for D1 within PSII. P16033 and Q9F7P4 are refreshed reference examples; neither authenticates every experimental stock, locus or construct, and P16033 includes both psbA2 and psbA3.
- Kimura 2011 is a complete primary abstract inspection. MED134 growth benefits are conditional on low-carbon conditions and involve both retinal-dependent and sodium-linked processes. Retinal inhibition is not a PR knockout; detailed Methods and figures were unavailable. Native taxonomy 313590 confirms the registry name and species rank, not stock or genome identity.
- Bryant-Frigaard 2006 is secondary terminology/context evidence from a complete native abstract and selected author-associated extraction. Original PDF pixels were not acquired. Phototrophy is broader than CO2-fixing photosynthesis; the existing parent definition, synonym and hierarchy are preserved.
- PATO:0001717 denotes an emission-intensity quality, not the incident light-energy input. Its grounding is removed from this record. The legacy close-match mapping for the label light remains a separate corpus-level topic; no global mapping change is claimed. Other identity registries do not establish organismal mechanism or intracellular chemical speciation.
- 18 selected or reused originals and library records were verified; 18 receipts were pending publication. No pending object is reported as shared. Full locked ontology files used for report generation were recovered previously; the oversized ChEBI dependency remains private and unimported as documented in the photosynthesis provenance.
- Retained CBORG Tavily, Valency and Context7 budget failures were respected without retries or configuration changes. No library bound, pin or timeout was changed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T182652Z-phototrophy-energy-conservation-mechanisms
kind: record
repository: culturebotai/TraitMech
title: 'Phototrophy: reaction-center and proteorhodopsin energy conservation'
started_at: '2026-12-12T17:48:11Z'
finished_at: '2026-12-12T18:26:52Z'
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
summary: Assess the committed parent graph separating canonical oxygenic, purple-bacterial
  cyclic and proteorhodopsin mechanisms, with explicit membrane energization, ATP
  synthesis and ATP output. Distinguish native growth from recombinant or isolated-membrane
  readouts, and experimental support from biochemical background and registry identity.
source:
  git_revision: 9d63d75fba20e489d00653aa92189f7f93554ef6
  state: git_commit
  inputs:
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 3c95b6819e75fad7f1473a62943c5455e73a3c0b5789e37db01784e69605111f
    role: context
  - path: app/dashboard/priority.json
    sha256: 31470a20a5d339baad9327f25988ce5fa1da187464381359f8f340efb18e0a62
    role: context
  - path: app/discussions/data.js
    sha256: 1d07e517f0a70bcfd1e3d5d83def318279aac866dfc7af29fee8b73e5b21df9a
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/oxygenic_photosynthesis.yaml
    sha256: 4ea59c7a2af2df539a95435bf533f42ee424715d8c5da6048cc9cd3de2d2f54a
    role: context
  - path: data/traits/metabolism/photosynthesis.yaml
    sha256: 72c1a2f6a9efb5c9651fc7f1c9f4c75f393240d446ac17de62777d470b130b62
    role: context
  - path: data/traits/metabolism/phototrophy.yaml
    sha256: 625c692a228b5e37d5528682ec0ea1744eece3ee3bb0eb6524ad139b5b9b2188
    role: target
  - path: data/traits/metabolism/proteorhodopsin_phototrophy.yaml
    sha256: b6d5606d9080c0e5c692f24cb457447ee1b5e9089a02d295d014d312366ac2ad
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
  - path: history/records/phototrophy/2026-12-12T180926Z-codex-f91219.yaml
    sha256: 28ec9e24ba0ed4860cfb9c2188617672fe22abb03edc3c64621099f010599b32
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
    sha256: 9869c6bd702a00d1c7669ab14320f375156e8aed08c779b89f906a62a707844e
    role: context
  - path: pages/category/metabolism.html
    sha256: 9789d442dc187986a4ba5a9bcba9aa778e9aa1430a8a4570edf152228c376aae
    role: context
  - path: pages/data/traits.json
    sha256: 87b960a32979349b1c901b0a421be78b589131aa775905f05e4e221fc765d01b
    role: context
  - path: pages/traits/metabolism/phototrophy.html
    sha256: f4a319e0df49a323f4fdfb548700fb6557e045df3ddec056497d648b75b141f4
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: eaf4ac3e248e643c97599ff569e0e0203c9d440ee650b6e377e3d2af3b6114b3
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: a73df72653a7c2bf92f090fa63a80a285c4ea244582c9b267f1c27fc83695f82
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 69f58381217b4370ed1137d8987d55b5bff6e4e0426f2e2c626bafc67d55497d
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 933691b7c2f9c8a1d304110b69669c89291ffd12320291e03d262792a9551577
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: e5517fab7e271388e2e9f2ba2412fb8a20c50c97e8f3a80ad93b3e844ec16671
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 28011320e7778452eabc5ffbf4d76602f6a2e3e38078f768136e5c3828091b8c
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 454c3007869df993d36f42c0170faad352a383b8b731f1491df26471f89cc303
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 44b6f6c9deda0c0ddea6d6fe5bda06e695e3295a6cb21f0b020d291ca20679f4
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: bb6d908a7378484cbe8fa35082094e5cb8d61b7a6d54c547ba5d1d7293c33496
    role: context
  - path: research/phototrophy-causal-research-2026-12-12.md
    sha256: 0c850a5ffbf086e9bf135fe3d279d6a1ab1c67f10bd315b1e3512c80f6ae1ce2
    role: context
  - path: research/phototrophy-causal-sources-2026-12-12.json
    sha256: e54b8323954aa7663975960b83f77e160abb78af0eb9250d25630244951d4bd4
    role: context
  - path: research/proteorhodopsin-phototrophy-causal-research-2026-12-12.md
    sha256: 19fd73e9f7e7d5c2559ebf673112302de56b4ae765efd40d41f22e2052fb4f8b
    role: context
  - path: research/proteorhodopsin-phototrophy-causal-sources-2026-12-12.json
    sha256: 1b21f60e8912ac87621283d7b54c77da8532db725b170729ca052460b35ae0e0
    role: context
  - path: research/traits/metabolism/phototrophy-deep-research-falcon.md
    sha256: dbe835193f5e1ad658c3fe8eed13835f68361eefa7e9c58a59c31dc48a55fc1f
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
- target_id: traitmech:000037
  path: data/traits/metabolism/phototrophy.yaml
  label: phototrophy
  kind: maintained
  ownership_note: Authorized parent-record curation through the guarded writer. Incident-light
    grounding is corrected locally; mapping owners and trait identity remain unchanged.
scope:
  description: The complete 13-node, 17-edge graph, existing definition and hierarchy,
    canonical examples, D1 and proteorhodopsin references, evidence, discussions,
    history and affected products.
  selection: One complete phototrophy parent record; no record sampling or child-record
    edits.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000037
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Uninspected primary materials
    reason: Kimura, Saphon and Anbudurai are bounded complete-abstract inspections.
      Altamura original PDF pixels, Martinez figure pixels, all supplements and raw
      data remain uninspected. Bryant is secondary terminology/context authority.
  - target: Universal mechanism and energy budgets
    reason: Distinct systems do not constitute one reconstructed organism, all rhodopsin
      functions, complete photocycles, universal growth or carbon fixation, or quantified
      whole-cell budgets.
  - target: Global light mapping
    reason: The legacy closeMatch for light is a separate corpus topic. Only this
      incident-light node loses the inappropriate emission-intensity grounding.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000037
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000037
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match exact committed blobs.
  target_ids:
  - traitmech:000037
  command: uv run --offline python .temp/causal-20261210/inspect_phototrophy_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered scientific graph fields and search entries match the record. Unrelated
    protein uses, definition, mapping owners and locked ontology manifest are preserved;
    reports were regenerated through the maintained recipe.
  target_ids:
  - traitmech:000037
  command: uv run --offline python .temp/causal-20261210/verify_phototrophy_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Seventeen scientific/identity originals plus the separately assessed PATO
    original and local library records were verified. All eighteen receipts are pending;
    no shared-publication claim is made.
  target_ids:
  - traitmech:000037
  command: python3 .temp/causal-20261210/verify_phototrophy_sources.py --apply; python3
    .temp/causal-20261210/assemble_phototrophy_source_manifest.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Twenty-four exact excerpt occurrences, graph and predicate typing, discussion
    anchors, snippet quality and corpus compatibility passed. An initial private quote
    spanning a PDF column boundary was corrected before the frozen candidate; no maintained
    validator was changed.
  target_ids:
  - traitmech:000037
  command: uv run --offline python .temp/causal-20261210/check_phototrophy_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: Q9F7P4 and P16033 passed the maintained live accession audit with zero
    findings. Reference entries do not authenticate experimental stocks or constructs.
  target_ids:
  - traitmech:000037
  command: uv run --offline python .temp/causal-20261210/run_phototrophy_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: authority
  reference: DOI:10.1016/j.tim.2006.09.001
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1016%2Fj.tim.2006.09.001&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T17:51:36.898411Z'
  support: context_only
  summary: Complete native MED abstract and identity/access metadata inspected. This
    is a narrative review, not a new primary experiment. The abstract alone does not
    authenticate the detailed definition, Box 1, reaction-center pathways, carbon-fixation
    requirement or historical taxon-specific claims.
  snapshot_sha256: 1c4646cd9e193cc0538c771d8d36f1a8a50e3e290a1a7535d17116f5f2571e91
- evidence_id: source-2
  kind: authority
  reference: DOI:10.1016/j.tim.2006.09.001
  locator: https://www.academia.edu/13716917/Prokaryotic_photosynthesis_and_phototrophy_illuminated
  accessed_at: '2026-12-12T17:51:36.900701Z'
  support: context_only
  summary: Author-associated Academia page text extraction inspected for title/DOI,
    opening glossary, Box1 and surrounding discussion. Columns are interleaved and
    OCR contains defects. No original PDF bytes, page images, figures or supplements
    were acquired; complete original-paper inspection is not claimed. The native MED
    abstract separately verifies identity and review classification. Do not use this
    extraction for exact quotation anchors or primary experimental evidence.
  snapshot_sha256: 7d3a83bd49203a6dc4cca6379527da4eb987a0041215ff9e823511ac0886983f
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1126/science.289.5486.1902
  locator: https://hahana.soest.hawaii.edu/cmoreserver/summercourse/2012/documents/delong_06-07-12/bejascirhodop.pdf
  accessed_at: '2026-12-12T17:51:36.906486Z'
  support: supports
  summary: All five original PDF pages1902–1906 were rendered and visually read, including
    the complete target article, Figures1–5 and experimental notes17/20/34. Native
    layout text was checked as a search aid. The beginning of page1902 contains the
    preceding article references and the end of page1906 begins a different article;
    these incidental adjacent materials are preserved in the original PDF but excluded
    from the scientific assessment. Raw experimental data and cited external protocols
    were not independently inspected. Title/authors/journal/pages/date match the selected
    primary PubMed identity; the DOI is bibliographic identity, not a claim that a
    DOI string is printed inside this2000 PDF.
  snapshot_sha256: a6c0a622bd0b97836b28a3c7cac914b05b3b4d5e9274f100c5c890a2d4d9986c
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1073/pnas.0611470104
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1838496/
  accessed_at: '2026-12-12T17:51:36.909788Z'
  support: supports
  summary: Native bibliographic identity, complete scientific main text (h2/h3/p blocks17–68)
    and all three figure captions were read, including Methods, Results and Discussion.
    Truncated discussion blocks50–51 were separately reread in full. Figure pixels,
    supplementary tables and raw data were not inspected. PMC HTML was read directly;
    the web-browser access challenge and search discovery remain separate provenance.
  snapshot_sha256: e26c581d05da0723e4bba65a646758af039265bcdeed4c1ecf4b37677d627523
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Q9F7P4-json
  locator: https://rest.uniprot.org/uniprotkb/Q9F7P4.json
  accessed_at: '2026-12-12T17:51:36.911510Z'
  support: context_only
  summary: Native accession, reviewed status, entry/sequence versions, taxon, recommended
    protein name, sequence length and residue231, function/subcellular/PTM comments,
    signal and modified-residue features, all GO/InterPro cross-references and bibliography
    titles/identifiers were inspected. Linked InterPro/GO pages and all cited papers
    were not thereby inspected; bibliography entries are discovery leads only.
  snapshot_sha256: a6287e4cd136d5166691a9f5fab76e6f9524ed077e51926d4b7df4f1e67bcf26
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1038/ismej.2011.36
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:21472017%20AND%20SRC:MED&resultType=core&format=json
  accessed_at: '2026-12-12T17:51:36.913091Z'
  support: supports
  summary: Native Europe PMC MED bibliographic identity and complete primary abstract
    were read. The API marks the paper isOpenAccess=N. Full detailed Methods, figure
    pixels, supplements, raw data and exact inhibitor/strain construction details
    were not inspected. Initial web-reader access showed only an abstract and partial
    article window; subsequent full-window requests returned browser challenges. Native
    HTML and XML access failures are preserved; no full-text inspection is claimed.
  snapshot_sha256: 0f14b6bbc20d1c3857b56f208d1d52ea766acc3a6d4e8942d5cce3254babe354
- evidence_id: source-7
  kind: primary_source
  reference: DOI:10.1038/s41467-026-74903-2
  locator: https://www.nature.com/articles/s41467-026-74903-2.pdf
  accessed_at: '2026-12-12T17:51:36.933776Z'
  support: supports
  summary: All 15 pages of the original publisher PDF were visually inspected, including
    title/date/abstract, complete Introduction/Results/Discussion/Methods, Figures
    1-7, Tables 1-3, references and rights notice; layout text was cross-checked.
    Supplementary figures/tables, reporting summary, source-data spreadsheets, raw
    sequencing/proteomics repositories and individual construct sequences were not
    acquired or independently reanalysed.
  snapshot_sha256: c40e19e210c583d998a858caae208bf5a13781e56c6e6e4ae5bea7c0fc7625ba
- evidence_id: source-8
  kind: database
  reference: source:uniprot:P16033-json
  locator: https://rest.uniprot.org/uniprotkb/P16033.json
  accessed_at: '2026-12-12T17:51:36.935825Z'
  support: context_only
  summary: Inspected native accession/status, names, taxon/strain, both gene/locus
    entries, entry and sequence versions, complete 360-aa sequence, chain/propeptide
    features, protein-existence level, function/subunit/PTM summaries, Proteomes/InterPro/PDB
    cross-references, and all nine reference titles with selected DOI/PMID links.
    No original structures or causal experiments were inspected through this database
    entry.
  snapshot_sha256: 002d879f5e81a66b28618161fa80d4ce4c4e99e5e4cf256b47628aa6aeaf8a02
- evidence_id: source-9
  kind: primary_source
  reference: DOI:10.1073/pnas.91.17.8082
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8058761+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T17:51:36.937367Z'
  support: supports
  summary: Complete native Europe PMC MED abstract and bibliographic/access metadata
    inspected. Original full Methods/results/figures, growth and assay conditions,
    construct sequences, detection limits and raw data were not inspected. Publisher/institutional
    PDF access failures are retained separately; no remote-library absence is inferred
    from the generic get failure.
  snapshot_sha256: 4ceeb4eca4039e499bac6ad78dbbc88a7c565ecac96767cae2b6b415d0c504f1
- evidence_id: source-10
  kind: database
  reference: CHEBI:15422
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422
  accessed_at: '2026-12-12T17:51:36.938978Z'
  support: context_only
  summary: Native identifier, active status, label, definition when present, formula,
    charge, stereochemical structure and cross-references inspected. The reference
    form does not establish measured assay speciation, concentration, flux or a balanced
    complete cellular reaction.
  snapshot_sha256: 783618fc6890484fb381de57717b91035e1eed105e7f9f6598de0c3915cfa526
- evidence_id: source-11
  kind: primary_source
  reference: DOI:10.1073/pnas.2012170118
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A33526592+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T17:51:36.940467Z'
  support: supports
  summary: Complete native MED abstract and bibliographic/access metadata inspected.
    Verbatim anchors may use this native abstract. Detailed preparation, controls
    and mechanism are assessed separately through a bounded web-extraction artifact;
    original PDF bytes, figure pixels, supplements and raw data remain unavailable.
  snapshot_sha256: 4788ef4a4e3126aa31a3410b4ac30e4b406b745003b0ebd7f062d571d40732e2
- evidence_id: source-12
  kind: primary_source
  reference: DOI:10.1073/pnas.2012170118
  locator: https://iris.cnr.it/retrieve/8d347271-fa0a-49ac-a221-347cb0eb0f27/2021%20Altamura%20PNAS.pdf
  accessed_at: '2026-12-12T17:51:36.943347Z'
  support: supports
  summary: Web-tool text excerpts from the institutional PDF span identity, main sections,
    Methods, figure captions and bibliography. Original PDF bytes and figure pixels
    were not acquired; page-screenshot attempts did not supply inspectable pixels.
    The extraction has encoding defects and small line omissions, so complete-original
    inspection and quantitative figure verification are not claimed. Exact quotation
    anchors require the separately acquired native abstract.
  snapshot_sha256: 41c8e857bfd9ab4a8d82f304f418d2d6196b746802fbfa0da3eadbf5832d132d
- evidence_id: source-13
  kind: primary_source
  reference: DOI:10.1016/0005-2728(75)90158-9
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A1080674+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T17:51:36.944836Z'
  support: supports
  summary: Complete native MED abstract and bibliographic/access metadata inspected.
    The opening sentence is malformed in the native abstract; it is preserved and
    not used for quantitative inference. Full Methods, figures, exact strain, buffer/ion
    concentrations, ATP assay chemistry, uncertainty estimates and raw data were not
    inspected.
  snapshot_sha256: 1382771c380717b1e9b38d8221f124293444e4218480cdbab0579fe582df9ee9
- evidence_id: source-14
  kind: database
  reference: GO:0006754
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006754
  accessed_at: '2026-12-12T17:51:36.946617Z'
  support: context_only
  summary: Complete native term identity, definition, namespace, nonobsolete status,
    synonyms, annotations and citations inspected; linked hierarchy pages and cited
    originals were not acquired through this response.
  snapshot_sha256: 758bdd7b81ddac30d75cb6e6d25e1d4cf9b77f70ad59ff4e74f45f56599220e0
- evidence_id: source-15
  kind: database
  reference: source:uniprot-taxonomy:313590-json
  locator: https://rest.uniprot.org/taxonomy/313590.json
  accessed_at: '2026-12-12T17:51:36.947950Z'
  support: context_only
  summary: 'Complete native UniProt taxonomy JSON inspected: taxon identifier, current
    scientific name, active/hidden flags, rank, parent, alternate names, lineage and
    statistics. Registry taxonomy is distinct from sequence authentication of a historical
    experimental stock and does not establish phototrophy.'
  snapshot_sha256: 0de37eb32cb6a6c51188ba24b359909e92ae723156e693a7f40333d6f9f9f81d
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI17898-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A17898
  accessed_at: '2026-12-12T17:51:36.949606Z'
  support: context_only
  summary: Native identifier, active status, label, definition and namespace inspected;
    chemical formula, formal charge and structure fields inspected where supplied.
    This is identity evidence, not an organism-specific experiment. The definition
    specifies all four exocyclic double bonds as trans; use this exact identity for
    the all-trans-retinal chromophore and formal cleavage product.
  snapshot_sha256: 6085ed9c25fd583672d2ee77c737950e7e433aec25bb8e8914521f9dff1d9398
- evidence_id: source-17
  kind: database
  reference: source:ols:GO0045259-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259
  accessed_at: '2026-12-12T17:51:36.951271Z'
  support: context_only
  summary: Native term metadata, definition, namespace, synonyms and citations read;
    semantic identity is separate from strain-specific experimental support and measured
    stoichiometry.
  snapshot_sha256: e98a58c789be65326841bc6ab9e481f1167635e602a5446626326b2f4890db80
- evidence_id: source-18
  kind: database
  reference: source:obo:pato-2025-05-14-obo
  locator: https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo
  accessed_at: '2026-12-12T17:53:52.434452Z'
  support: context_only
  summary: Exact full PATO snapshot matches the unchanged lock. Selected PATO:0001717
    stanza was read for identifier, label, definition, parent and obsolete flag; no
    manual review of all terms is claimed.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
assessments:
- assessment_id: identity-and-scope
  area: identity
  topic: Light-energy conservation, carbon assimilation and growth
  outcome: supported
  summary: The existing broad definition and parent identity are retained. Bryant-Frigaard
    terminology distinguishes phototrophy from CO2-fixing photosynthesis; it is review
    authority, not an experimental mechanism. The parent represents alternative energy-conservation
    branches without making carbon fixation or enhanced growth universal. Illumination,
    pigment presence or a generic rhodopsin annotation alone does not establish the
    trait.
  target_ids:
  - traitmech:000037
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-6
- assessment_id: proteorhodopsin-branch
  area: graph
  topic: Retinal-dependent pumping in defined recombinant systems
  outcome: supported
  summary: Edges light_energy/proteorhodopsin -> proton_pumping, proton_pumping ->
    all_trans_retinal (depends on), and proton_pumping -> proton_motive_force describe
    the original EBAC31A08 mechanism. Beja Figures 3-5 and Methods notes distinguish
    external acidification from electrical potential in right-side-out vesicles. The
    all-trans-retinal identity is a chromophore reference, not a consumed substrate
    per proton. The branch is restricted to a proton pump; channels, sensors, all
    other ion specificities and universal pH-independent direction are excluded.
  target_ids:
  - traitmech:000037
  evidence_ids:
  - source-3
  - source-5
  - source-16
- assessment_id: reaction-center-branches
  area: graph
  topic: Oxygenic and purple-bacterial context
  outcome: supported
  summary: Light-supported photosynthetic_electron_transport and phototrophy_purple_cyclic_transfer
    are distinct represented pathways. PSII contributes water-derived electrons in
    the oxygenic branch, rather than being mandatory for all phototrophy. Ludwiczak
    canonical Introduction/Figure 1 context is distinguished from evolved PSI-independent
    physiology and its unresolved reverse-NDH-1 proposal. Altamura cyclic RC/quinone/bc1/c2
    organization is biochemical background; chromatophore ATP output and separate
    pyranine proton-uptake experiments do not directly measure every intermediate
    flux. Net NADPH production is not attributed to the proton gradient.
  target_ids:
  - traitmech:000037
  evidence_ids:
  - source-7
  - source-11
  - source-12
- assessment_id: atp-coupling
  area: graph
  topic: Membrane energy, ATP-synthesis process and product
  outcome: supported
  summary: The proton_motive_force -> atp_synthesis and atp_synthase -> atp_synthesis
    edges separate energy supply from the catalyst; atp_synthesis -> atp explicitly
    represents output. Martinez environmental alphaproteobacterial fosmids HF10_19P19/HF10_25F10
    in EPI300 are not the original EBAC31A08 construct. CCCP abolished pH and ATP
    responses; DCCD blocked ATP accumulation while preserving pH change. Luciferase
    measures net ATP pools, not gross flux. Saphon abstract independently links valinomycin-enhanced
    electrical-potential decay with ATP inhibition in chromatophores. Inhibitors do
    not establish a subunit knockout, purified reconstitution or universal coupling
    ratio.
  target_ids:
  - traitmech:000037
  evidence_ids:
  - source-4
  - source-13
  - source-14
  - source-17
  - source-10
- assessment_id: native-growth-context
  area: evidence
  topic: Conditional Dokdonia MED134 physiology
  outcome: supported
  summary: 'The MED134 canonical example is supported by the complete Kimura abstract:
    light-enhanced growth under low-carbon conditions, retinal-biosynthesis inhibition
    and sodium-linked NQR involvement. These conditions are retained rather than transferred
    to all cells carrying proteorhodopsin. Retinal inhibition is not a PR-gene deletion.
    Native taxonomy 313590 supplies an active registry name with species rank and
    historical alternative names; it neither proves phototrophy nor authenticates
    a historical stock or genome. Synechocystis remains an oxygenic model at species
    context.'
  target_ids:
  - traitmech:000037
  evidence_ids:
  - source-6
  - source-15
  - source-7
- assessment_id: protein-examples
  area: grounding
  topic: Family, complex, components and source taxa
  outcome: supported
  summary: The taxon-agnostic proteorhodopsin family is grounded by InterPro, with
    Q9F7P4 entry 99/sequence 1 as the EBAC31A08 example. Its electronic channel annotation
    is not adopted as the active-pump mechanism. P16033 entry 188/sequence 1 is a
    Kazusa D1 reference, proteome UP000001425, including psbA2 and psbA3; it denotes
    one PSII component rather than the whole complex. Canonical taxa need not equal
    these reference-protein taxa. Neither entry authenticates environmental fosmids
    or every experimental stock; Anbudurai is bounded complete-abstract evidence for
    D1 membership in PSII.
  target_ids:
  - traitmech:000037
  evidence_ids:
  - source-5
  - source-3
  - source-8
  - source-9
- assessment_id: light-and-registry-semantics
  area: grounding
  topic: Incident energy versus emission-intensity quality
  outcome: supported
  summary: PATO:0001717 describes radiation-emitting intensity, so the incident light_energy
    node is left ungrounded after retracting that mismatched identity. This does not
    change the corpus-wide closeMatch owner. Selected ATP/retinal and ATP-process/complex
    registries establish reference semantics rather than physiological flux, chemical
    speciation or exact whole-cell stoichiometry. The proton-motive-force METPO identifier
    is explicitly a repository proposal placeholder. The exact full PATO hash is provenance
    for the selected stanza, not a manual audit of every term.
  target_ids:
  - traitmech:000037
  evidence_ids:
  - source-18
  - source-16
  - source-10
  - source-14
  - source-17
- assessment_id: provenance-and-validation
  area: provenance
  topic: Guarded curation and bounded source inspection
  outcome: supported
  summary: All 18 selected/reused originals, local library records and 24 exact excerpt
    occurrences were verified, with publication pending. Original PDF coverage from
    prior child reviews is distinguished from current rereading and abstract/web-extraction
    limits. The guarded writer, per-record event, append-only history, 19 maintained
    preparation commands, focused protein audit, regenerated products and exact-source
    full QC are verified. Full locked ontology inputs were reused without changing
    pins; the prior oversized ChEBI import limitation remains documented in photosynthesis
    provenance and is not presented as a new successful import. No paid call, independent
    review or status promotion occurred, and retained CBORG budget failures were respected.
  target_ids:
  - traitmech:000037
  evidence_ids:
  - source-3
  - source-4
  - source-7
  - source-15
  - source-18
findings: []
actions: []
links:
- research/phototrophy-causal-research-2026-12-12.md
- research/phototrophy-causal-sources-2026-12-12.json
- history/records/phototrophy/2026-12-12T180926Z-codex-f91219.yaml
limitations:
- Author self-review; no independent or human scientific sign-off, status promotion,
  paid research, delegation, PR or merge.
- Representative oxygenic, purple-bacterial and proteorhodopsin branches come from
  distinct experimental systems. They do not constitute one reconstructed organism
  or cover every phototrophic architecture, ion specificity, carbon-assimilation pathway
  or energy budget.
- Beja 2000 original five-page PDF and figures were inspected in the prior child review;
  relevant native passages were reread here. Recombinant EBAC31A08 expression and
  right-side-out vesicles establish retinal-dependent pumping, not native SAR86 growth
  or ATP production. Detailed proton-relay chemistry and universal pH-dependent direction
  are not asserted.
- Martinez 2007 complete native main text and three figure captions were inspected.
  Figure pixels, supplements and raw data were not assessed. The environmental alphaproteobacterial
  fosmids in EPI300 differ from the original EBAC31A08 clone. Luciferase measures
  net ATP pools; CCCP/DCCD evidence is not a subunit knockout or purified reconstitution.
- Altamura 2021 is supported by a complete native abstract and bounded institutional
  extraction. Original PDF pixels, supplements and raw data were unavailable. Cyclic-chain
  background, separate proton-uptake readouts, ATP endpoint and calculated turnover/voltage
  are distinguished.
- Saphon 1975 is a complete native abstract inspection supporting the electrical-component/ATP
  dependency under valinomycin perturbation. Full Methods, figure pixels, exact strain
  and partition controls were not inspected. The malformed opening sentence and quantitative
  thresholds are not reused.
- Ludwiczak 2026 full main paper was inspected in the oxygenic child review; relevant
  native context was reread here. Canonical electron-transfer background is distinct
  from engineered/evolved PSI-independent carbon fixation. Reverse NDH-1 flux, modeled
  energy allocations and background-dependent effects remain unresolved; supplements
  and raw data were not inspected.
- Anbudurai 1994 is complete-abstract evidence for D1 within PSII. P16033 and Q9F7P4
  are refreshed reference examples; neither authenticates every experimental stock,
  locus or construct, and P16033 includes both psbA2 and psbA3.
- Kimura 2011 is a complete primary abstract inspection. MED134 growth benefits are
  conditional on low-carbon conditions and involve both retinal-dependent and sodium-linked
  processes. Retinal inhibition is not a PR knockout; detailed Methods and figures
  were unavailable. Native taxonomy 313590 confirms the registry name and species
  rank, not stock or genome identity.
- Bryant-Frigaard 2006 is secondary terminology/context evidence from a complete native
  abstract and selected author-associated extraction. Original PDF pixels were not
  acquired. Phototrophy is broader than CO2-fixing photosynthesis; the existing parent
  definition, synonym and hierarchy are preserved.
- PATO:0001717 denotes an emission-intensity quality, not the incident light-energy
  input. Its grounding is removed from this record. The legacy close-match mapping
  for the label light remains a separate corpus-level topic; no global mapping change
  is claimed. Other identity registries do not establish organismal mechanism or intracellular
  chemical speciation.
- 18 selected or reused originals and library records were verified; 18 receipts were
  pending publication. No pending object is reported as shared. Full locked ontology
  files used for report generation were recovered previously; the oversized ChEBI
  dependency remains private and unimported as documented in the photosynthesis provenance.
- Retained CBORG Tavily, Valency and Context7 budget failures were respected without
  retries or configuration changes. No library bound, pin or timeout was changed.
tags:
- microbiology
- phototrophy
- proteorhodopsin
- electron-transfer
- primary-evidence
```
