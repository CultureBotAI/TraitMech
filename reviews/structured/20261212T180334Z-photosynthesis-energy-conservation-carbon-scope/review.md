# Photosynthesis: reaction-center energy conservation and conditional carbon assimilation

- Review: 20261212T180334Z-photosynthesis-energy-conservation-carbon-scope
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-12T17:27:16Z
- Finished UTC: 2026-12-12T18:03:34Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the reaction-center energy-conservation graph, explicitly conditional carbon-assimilation branch and rejected exact GO mapping at the committed source revision. Distinguish primary observations, canonical biochemical context, terminology authority and database identity.

## Scope And Provenance

The complete 14-node, 17-edge graph, clarified definition, canonical examples, D1/PufM references, evidence, discussions, curation history, one mapping-owner row and affected products.

Selection: One complete photosynthesis parent record; no record sampling or child-record edits.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 89878b20574de375fac47a176215c73b8e8c5d0b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000038 | data/traits/metabolism/photosynthesis.yaml | maintained | photosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000038 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000038 | Full maintained QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000038 | Public review inputs match exact committed blobs. |
| derived-products | passed | True | traitmech:000038 | Rendered graph and definition/search indexes match the record. The single mapping-owner rejection and regenerated ontology reports are checked against the unchanged snapshot lock; unrelated protein uses are preserved. |
| source-integrity | passed | True | traitmech:000038 | Nineteen selected/reused originals verified. Eighteen local library records have pending receipts. The full ChEBI operational dependency exceeds the unchanged object bound; its failed import and privately retained original are explicit. |
| candidate-science | passed | True | traitmech:000038 | Twenty-two exact excerpt occurrences, graph typing, anchors, snippet quality and corpus compatibility verified. The first private candidate failed missing/repeated quotation-anchor checks; v2 fixes the anchors without changing maintained validators or baselines. |
| focused-uniprot | passed | True | traitmech:000038 | P0C0Y9 and P16033 passed the maintained live accession audit with zero findings. Component examples do not authenticate historical stocks. |
| Full ChEBI dependency library import | failed | False | traitmech:000038 | The 270759721-byte original exceeds the configured 268435456-byte import bound. The source is privately retained at its locked hash. No import/publication success or policy change is claimed; scientific source registration and report regeneration are unaffected. |

## Scientific And Domain Assessments

### Local umbrella and exact GO identity

identity: supported. Targets: traitmech:000038.

The existing local class encompasses chlorophyll/bacteriochlorophyll reaction-center energy conservation. The definition now makes that operational scope explicit and carbon fixation conditional. Bryant-Frigaard glossary/Box 1 and GO:0015979 require CO2 assimilation; their narrower definition does not support an exact parent mapping. The trait xref and its approving owner row are retracted while the correctly scoped biological-process node retains GO:0015979. The native Bryant abstract anchors review context; the separate extracted Box 1 supplies terminology, not primary experimental evidence. An anchored discussion requests coordinated nomenclature/hierarchy reconciliation without silently narrowing the parent or editing its children.

### Early photochemistry versus complete cyclic transfer

graph: supported. Targets: traitmech:000038.

Light and the intact L/M/H complex enable bounded charge separation. Pawlowicz isolated-reaction-center spectra and target models support this early step; excitation-dependent cofactor details remain in the child graph. The subsequent cyclic RC/quinone/bc1/c2 chain is canonical biochemical context in Altamura, not intermediate flux newly measured by the ATP assay. Neither isolated-center spectroscopy nor artificial vesicles establish whole-cell carbon fixation.

### Canonical pathway context and experimental boundaries

graph: supported. Targets: traitmech:000038.

PSII supplies water-derived electrons to the represented oxygenic chain. Kato native abstract supplies water-to-quinone context for a QB-potential measurement; the old charge-separation quotation was not verified there and is removed. Ludwiczak introduction/Figure 1 supplies canonical electron-transfer and energy context. The engineered/evolved PSI-independent carbon-fixation phenotype does not prove the proposed reverse-NDH-1 route or require PSI universally. Purple cyclic ATP production does not imply net NADPH output.

### Membrane energization, ATP process and product

graph: supported. Targets: traitmech:000038.

Representative electron-transfer branches converge on proton motive force. Saphon abstract reports valinomycin-associated potential decay and ATP inhibition in chromatophores, supporting an electrical-component dependency. ATP synthase enables an ATP-synthesis process with ATP output. Altamura luciferase ATP and separate pyranine proton-uptake readouts remain distinct; calculated voltage/turnover do not become directly measured intermediates or universal coupling ratios. No complete cellular energy budget is asserted.

### Conditional autotrophic downstream branch

graph: supported. Targets: traitmech:000038.

ATP and canonical oxygenic reducing equivalents contribute to the separately scoped light-supported CO2-assimilation process. The inspected whole-cell bicarbonate-incorporation phenotype supports the oxygenic context, while the proposed PSI-independent molecular route remains unresolved. This branch does not assign one fixation pathway or universal NADPH dependence to every reaction-center phototroph and does not infer carbon fixation from chromatophore ATP alone.

### Components, reference taxa and experimental stocks

grounding: supported. Targets: traitmech:000038.

P0C0Y9 entry 110/sequence 2 identifies a reviewed Cereibacter sphaeroides M-chain component; it is an example on a reviewed label-only whole-complex node. P16033 entry 188/sequence 1 is a Kazusa D1 reference including psbA2 and psbA3, paired with taxon 1111708 and proteome UP000001425. Neither denotes the complete complex or authenticates the experimental stock. Canonical examples use cyanobacterial species context and the R26 purple-bacterial preparation without equating registry references with historical strain sequences.

### Source lock and mapping ownership

provenance: supported. Targets: traitmech:000038.

All six full ontology inputs match unchanged locked hashes. The report generator uses those complete inputs and the corrected decision owner; one-term fixtures and hand-edited products are not used. Regeneration also refreshes inherited stale report rows from existing maintained records; this does not claim scientific review of those other records. Selected GO/ATP identities support scope distinctions, not biological experiments or intracellular speciation. Full ontology hashes are operational provenance, not manual semantic review of every term. The METPO proton-motive-force identifier remains explicitly a repository proposal placeholder.

### Guarded mutation and exact committed products

provenance: supported. Targets: traitmech:000038.

Nineteen selected/reused originals and 22 quotation occurrences were checked; 18 library records have pending receipts. ChEBI exceeds the unchanged library bound and its failed import is explicit. The guarded record writer, per-record event, append-only history, 19 maintained preparation commands, live protein audit, generated products and exact-source full QC are verified. No paid call, independent review or human status promotion occurred; retained CBORG budget failures were respected.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | DOI:10.1073/pnas.1520211113; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1073%2Fpnas.1520211113&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native Europe PMC MED abstract and bibliographic/access metadata inspected. The selected JATS endpoint failed and BioC returned an error page; search-index body excerpts are discovery only. Full original Methods, figures, supplements, exact protein/strain constructs, electrode reference, assay temperature and raw data were not inspected. |
| source-2 | DOI:10.1016/0005-2728(75)90158-9; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A1080674+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native MED abstract and bibliographic/access metadata inspected. The opening sentence is malformed in the native abstract; it is preserved and not used for quantitative inference. Full Methods, figures, exact strain, buffer/ion concentrations, ATP assay chemistry, uncertainty estimates and raw data were not inspected. |
| source-3 | DOI:10.1073/pnas.2012170118; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A33526592+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native MED abstract and bibliographic/access metadata inspected. Verbatim anchors may use this native abstract. Detailed preparation, controls and mechanism are assessed separately through a bounded web-extraction artifact; original PDF bytes, figure pixels, supplements and raw data remain unavailable. |
| source-4 | DOI:10.1073/pnas.2012170118; https://iris.cnr.it/retrieve/8d347271-fa0a-49ac-a221-347cb0eb0f27/2021%20Altamura%20PNAS.pdf | supports | Web-tool text excerpts from the institutional PDF span identity, main sections, Methods, figure captions and bibliography. Original PDF bytes and figure pixels were not acquired; page-screenshot attempts did not supply inspectable pixels. The extraction has encoding defects and small line omissions, so complete-original inspection and quantitative figure verification are not claimed. Exact quotation anchors require the separately acquired native abstract. |
| source-5 | DOI:10.1016/j.tim.2006.09.001; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1016%2Fj.tim.2006.09.001&amp;format=json&amp;resultType=core&amp;pageSize=1 | context_only | Complete native MED abstract and identity/access metadata inspected. This is a narrative review, not a new primary experiment. The abstract alone does not authenticate the detailed definition, Box 1, reaction-center pathways, carbon-fixation requirement or historical taxon-specific claims. |
| source-6 | DOI:10.1016/j.tim.2006.09.001; https://www.academia.edu/13716917/Prokaryotic_photosynthesis_and_phototrophy_illuminated | context_only | Author-associated Academia page text extraction inspected for title/DOI, opening glossary, Box1 and surrounding discussion. Columns are interleaved and OCR contains defects. No original PDF bytes, page images, figures or supplements were acquired; complete original-paper inspection is not claimed. The native MED abstract separately verifies identity and review classification. Do not use this extraction for exact quotation anchors or primary experimental evidence. |
| source-7 | GO:0015979; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015979 | context_only | Complete native term identity, definition, namespace, nonobsolete status, synonyms, annotations and citations inspected; linked hierarchy pages and cited originals were not acquired through this response. |
| source-8 | GO:0006754; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006754 | context_only | Complete native term identity, definition, namespace, nonobsolete status, synonyms, annotations and citations inspected; linked hierarchy pages and cited originals were not acquired through this response. |
| source-9 | source:obo:go-2026-07-26-obo; https://release.geneontology.org/2026-08-05/ontology/go-basic.obo | context_only | Full file size/SHA256 and data-version match the unchanged repository lock. Selected GO0015979 and GO0006754 stanzas were inspected; the whole ontology is an operational input to the maintained report generator, not a claim of manual scientific review of every term. |
| source-10 | source:obo:chebi-254-obo; https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo | context_only | Full source byte count, SHA256 and OBO header/data-version checked against the unchanged repository lock. This is an operational dependency for maintained report regeneration; it is not a manual semantic review of all ontology terms or experimental mechanism evidence. |
| source-11 | source:obo:envo-2026-06-26-obo; https://raw.githubusercontent.com/EnvironmentOntology/envo/v2026-06-26/envo.obo | context_only | Full source byte count, SHA256 and OBO header/data-version checked against the unchanged repository lock. This is an operational dependency for maintained report regeneration; it is not a manual semantic review of all ontology terms or experimental mechanism evidence. |
| source-12 | source:obo:pato-2025-05-14-obo; https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo | context_only | Full source byte count, SHA256 and OBO header/data-version checked against the unchanged repository lock. This is an operational dependency for maintained report regeneration; it is not a manual semantic review of all ontology terms or experimental mechanism evidence. |
| source-13 | source:obo:ro-2025-12-17-obo; https://raw.githubusercontent.com/oborel/obo-relations/v2025-12-17/ro.obo | context_only | Full source byte count, SHA256 and OBO header/data-version checked against the unchanged repository lock. This is an operational dependency for maintained report regeneration; it is not a manual semantic review of all ontology terms or experimental mechanism evidence. |
| source-14 | DOI:10.1529/biophysj.108.130880; https://www.nat.vu.nl/~ivo/pub/2008/Pawlowicz_BJ95_1268.pdf | supports | All 17 original PDF pages (printed 1268-1284), including identity/abstract, complete Introduction, Materials and Methods, Results, Discussion, Conclusions, Figures 1-11, Tables 1-2 and bibliography, were visually inspected. Layout text extraction was cross-checked for selected details. Supplemental Figures S1/S2, Data S1 and raw spectra were not acquired or reviewed. No quantitative refitting or independent sequence analysis was performed. |
| source-15 | source:uniprot:P0C0Y9-json; https://rest.uniprot.org/uniprotkb/P0C0Y9.json | context_only | Inspected native primary accession, reviewed status, names, organism/taxon, pufM gene, entry/sequence versions, protein existence, complete sequence, chain feature, InterPro cross-references and selected citation-DOI lookup. This is a species-level wild-type reference, not independently sequenced historical R26, AM260W or suppressor material. |
| source-16 | DOI:10.1038/s41467-026-74903-2; https://www.nature.com/articles/s41467-026-74903-2.pdf | supports | All 15 pages of the original publisher PDF were visually inspected, including title/date/abstract, complete Introduction/Results/Discussion/Methods, Figures 1-7, Tables 1-3, references and rights notice; layout text was cross-checked. Supplementary figures/tables, reporting summary, source-data spreadsheets, raw sequencing/proteomics repositories and individual construct sequences were not acquired or independently reanalysed. |
| source-17 | source:uniprot:P16033-json; https://rest.uniprot.org/uniprotkb/P16033.json | context_only | Inspected native accession/status, names, taxon/strain, both gene/locus entries, entry and sequence versions, complete 360-aa sequence, chain/propeptide features, protein-existence level, function/subunit/PTM summaries, Proteomes/InterPro/PDB cross-references, and all nine reference titles with selected DOI/PMID links. No original structures or causal experiments were inspected through this database entry. |
| source-18 | DOI:10.1073/pnas.91.17.8082; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8058761+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1 | supports | Complete native Europe PMC MED abstract and bibliographic/access metadata inspected. Original full Methods/results/figures, growth and assay conditions, construct sequences, detection limits and raw data were not inspected. Publisher/institutional PDF access failures are retained separately; no remote-library absence is inferred from the generic get failure. |
| source-19 | CHEBI:15422; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422 | context_only | Native identifier, active status, label, definition when present, formula, charge, stereochemical structure and cross-references inspected. The reference form does not establish measured assay speciation, concentration, flux or a balanced complete cellular reaction. |

## Limits And Additional Notes

- Author self-review; no independent or human scientific sign-off, status promotion, paid research, delegation, PR or merge.
- The record retains its existing broad reaction-center umbrella. Bryant-Frigaard Box 1 and GO:0015979 instead require light-supported CO2 assimilation. The false exact trait mapping is retracted; a future coordinated nomenclature/hierarchy decision remains open.
- The graph connects representative purple-bacterial and canonical oxygenic branches, not all reaction-center architectures or one experimentally reconstructed organism. TypeI details remain in the child record. Complete native cyclic flux, donor budgets and carbon-assimilation pathways remain outside this parent summary.
- Pawlowicz 2008 original author-hosted PDF was inspected across all 17 main pages. Its early isolated-RC spectroscopy and target-model conclusions do not demonstrate a complete cyclic chain, ATP flux or carbon fixation; detailed excitation-dependent steps remain in the child graph. Supplements and raw spectra were not inspected.
- Altamura2021 is supported by a complete native abstract and bounded institutional text extraction. Original PDF bytes, figure pixels, supplements and raw data were unavailable. Cyclic-chain context is background; luciferase ATP and separate pyranine proton-uptake readouts are distinct experiments. Estimated voltage and turnover are not direct measurements of every intermediate or a universal coupling ratio.
- Saphon1975 complete native abstract supports an electrical-component dependency through valinomycin effects on potential decay and ATP formation. Full Methods, figure pixels, exact strain, assay chemistry and concentration/partition controls were not inspected. The malformed opening sentence and per-vesicle quantitative thresholds are not used.
- Kato2016 complete native abstract supplies PSII water-to-quinone context and a QB-potential measurement. The former record quote about chlorophyll/pheophytin charge separation was not present in that abstract and is removed. No uninspected full-text, construct or figure claim is made.
- Ludwiczak 2026 full 15-page main paper was inspected, with canonical-chain context distinguished from engineered/evolved PSI-independent carbon fixation. Reverse NDH-1 direction, modeled allocations, background-dependent mutations and incompletely segregated ndhB perturbation do not establish a universal alternative route. Supplements/raw data remain uninspected.
- The D1 example reuses the bounded Anbudurai1994 primary abstract and native P16033 reference. P16033 includes both psbA2 and psbA3; PufM P0C0Y9 is a species-level reference. Neither accession authenticates a historical experimental stock or denotes an entire reaction-center complex.
- Bryant-Frigaard2006 is a narrative review. Native abstract identity is separate from the selected author-associated glossary/Box1 text extraction, which has interleaved columns/OCR defects and no original PDF or figures. Its native abstract quotation is a context anchor, not a verbatim Box1 quotation or primary experimental result.
- Native GO/ChEBI/UniProt identities do not establish experimental mechanism, dominant intracellular chemical speciation or universal stoichiometry. Full locked ontology files are report dependencies; only selected terms were manually interpreted.
- 19 selected/reused source originals were verified; 18 local library records had pending publication receipts. The full ChEBI operational report dependency exceeds the configured 256 MiB object bound and its import failed; its original remains privately retained and matches the repository lock. No limit was changed. Neither pending nor unimported objects are reported as shared.
- Existing CBORG Tavily, Valency and Context7 budget failures were retained without retries or configuration changes. The ontology lock was preserved; failed default-User-Agent GO requests were retained and the successful request truthfully identified TraitMech.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T180334Z-photosynthesis-energy-conservation-carbon-scope
kind: record
repository: culturebotai/TraitMech
title: 'Photosynthesis: reaction-center energy conservation and conditional carbon
  assimilation'
started_at: '2026-12-12T17:27:16Z'
finished_at: '2026-12-12T18:03:34Z'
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
summary: Assess the reaction-center energy-conservation graph, explicitly conditional
  carbon-assimilation branch and rejected exact GO mapping at the committed source
  revision. Distinguish primary observations, canonical biochemical context, terminology
  authority and database identity.
source:
  git_revision: 89878b20574de375fac47a176215c73b8e8c5d0b
  state: git_commit
  inputs:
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
    sha256: 70b8b58ef6ac7b3c4f7a25f3ea7d13a1259b9c2397762f00993e6b35ed930be0
    role: context
  - path: app/dashboard/priority.json
    sha256: 1438fb731b9e0a159afad1f01bda02220ff8a4ba719e3004ebab0d9ff4b39f31
    role: context
  - path: app/discussions/data.js
    sha256: a7da7bb35ca3ee8b76e254b442e2b45953ef83605830af67836c3df06def7c33
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/trait_priority.yaml
    sha256: ec041710b63331902ac2730fe2b0d8d2b2d28626933b56fe8441407b26b218d0
    role: context
  - path: data/traits/metabolism/anoxygenic_photosynthesis.yaml
    sha256: 58dec8d6dcd9ed469638caa3c298ead876ecd06745e13079b253566c27601625
    role: context
  - path: data/traits/metabolism/oxygenic_photosynthesis.yaml
    sha256: 4ea59c7a2af2df539a95435bf533f42ee424715d8c5da6048cc9cd3de2d2f54a
    role: context
  - path: data/traits/metabolism/photosynthesis.yaml
    sha256: 72c1a2f6a9efb5c9651fc7f1c9f4c75f393240d446ac17de62777d470b130b62
    role: target
  - path: data/traits/metabolism/phototrophy.yaml
    sha256: 877c15bb8654ed7f20eb98dff83b4cda4e5842ca399dc6728e2ceb6ad79e6bf5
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
  - path: history/records/photosynthesis/2026-12-12T174131Z-codex-e6d4ec.yaml
    sha256: 96680a918e8ef6bc5e54173dfe71958adcf062b0cad4e0b8699941e0c1046581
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
    sha256: 8959915d0a5c38d5030217c377059fffe116e89c2186b9af0f8e6c059fe6c287
    role: context
  - path: pages/category/metabolism.html
    sha256: 462b1eeef24307ab3cbe6304697b86d8999b9d25784a9d306634a28fc9a5d134
    role: context
  - path: pages/data/traits.json
    sha256: 7873b6913a05163045a050a2ae2ab6468cbc3eed77045603709440d8805b90b5
    role: context
  - path: pages/traits/metabolism/photosynthesis.html
    sha256: 098cae1db56d9c15d171efcf4facb7f4009cbe1c86185e926252a566b129e168
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 41786aaa33fbae57dfc0b2406ff4a02ef6196b6905b1c1687ba24c8698775552
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: a6892117bcdcc65096ed970320a7ecfc70380b72de8ecdc321b56cf903627af4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 4d5dc37a8935f797f32230de9f3ad46a7a84cb6e393f6cfb1a2a95249f590b48
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_enrichment_backlog.md
    sha256: 6c179cf7eed4b7dba38f54975bec0b528d0286770dd3f4ce05fbe05e21035c1b
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 1986a5bced135defecc266810408f3c596b215585e368a4d18f2f47f83334c92
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 33b0ef3dedadc252ec2f1e43b742fdd2045e24c6a1897c0f90c7087a7a346c51
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 28c75bbb96998101f9918b7d63b8821ca81c919e31d53d646cc9926b68abd33c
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
    sha256: b4e7e716b827e59e0e37f41ee1492fc775cb59977ea16073640c356ffc7702ee
    role: context
  - path: research/anoxygenic-photosynthesis-causal-sources-2026-12-12.json
    sha256: e6e27648dde8361661ee48f785b9dbfdabcb1df51e5d287b8402ed92bc22a3b5
    role: context
  - path: research/oxygenic-photosynthesis-causal-sources-2026-12-12.json
    sha256: a8988fe8693a967eceb5769ecdbf9b8d779fa0f2a1226a8c6414264869af082f
    role: context
  - path: research/photosynthesis-causal-research-2026-12-12.md
    sha256: 964afae0e7838f26ae59a6fc18f4c41a08802ad152aad1a8c9d7011cf55046a2
    role: context
  - path: research/photosynthesis-causal-sources-2026-12-12.json
    sha256: 8c33072795dbebfa4aecf7dcfc083a7c763010de59a375f5d007eee00a175b97
    role: context
  - path: research/traits/metabolism/photosynthesis-deep-research-falcon.md
    sha256: bf987d575fdff169c5826789162bb0e494d22e8c396a13fd4a7e70c0bdbe1b50
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/apply_trait_exact_matches.py
    sha256: f79d0ade9fd5baab5c11a5c54f6f400c6927ba78c82806ad97ee51f70e944c92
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
  - path: scripts/audit_exact_synonyms.py
    sha256: 29a1fee4cbcc52abd5568646a4b68331bb07329962e2a8c78a9e13d9e10922f3
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/fetch_exact_synonym_snapshots.py
    sha256: 3dff72970ca3edf59b25f001caf0b7b5a88248dfaf77e2a5a4965588e206e8de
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
  - path: tests/test_exact_synonym_audit.py
    sha256: 14bee478f0617c6fcdb68c2a99e51e6a4c2948562294aaaa73d373a41275dedb
    role: context
targets:
- target_id: traitmech:000038
  path: data/traits/metabolism/photosynthesis.yaml
  label: photosynthesis
  kind: maintained
  ownership_note: Authorized parent-record curation. The exact-match decision belongs
    to mappings/trait_exact_match_review.tsv; its reports are regenerated from full
    locked ontology inputs.
scope:
  description: The complete 14-node, 17-edge graph, clarified definition, canonical
    examples, D1/PufM references, evidence, discussions, curation history, one mapping-owner
    row and affected products.
  selection: One complete photosynthesis parent record; no record sampling or child-record
    edits.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000038
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Children and coordinated nomenclature revision
    reason: Existing parent/child identifiers and membership are preserved. The broader
      local usage is explicit; a coordinated terminology/hierarchy decision remains
      open.
  - target: Uninspected primary materials
    reason: Kato, Saphon and Anbudurai are bounded complete-abstract inspections.
      Altamura original PDF pixels and all supplements/raw data remain uninspected.
      Bryant is secondary review context through native abstract and selected author-associated
      extraction.
  - target: Universal pathway coverage and quantitative budgets
    reason: Representative purple-bacterial and canonical cyanobacterial branches
      do not establish all reaction-center architectures, exact historical stocks,
      universal coupling ratios or complete carbon pathways.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000038
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full maintained QC passed at the exact source commit.
  target_ids:
  - traitmech:000038
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match exact committed blobs.
  target_ids:
  - traitmech:000038
  command: uv run --offline python .temp/causal-20261210/inspect_photosynthesis_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and definition/search indexes match the record. The single
    mapping-owner rejection and regenerated ontology reports are checked against the
    unchanged snapshot lock; unrelated protein uses are preserved.
  target_ids:
  - traitmech:000038
  command: uv run --offline python .temp/causal-20261210/verify_photosynthesis_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Nineteen selected/reused originals verified. Eighteen local library records
    have pending receipts. The full ChEBI operational dependency exceeds the unchanged
    object bound; its failed import and privately retained original are explicit.
  target_ids:
  - traitmech:000038
  command: python3 .temp/causal-20261210/verify_photosynthesis_sources.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Twenty-two exact excerpt occurrences, graph typing, anchors, snippet quality
    and corpus compatibility verified. The first private candidate failed missing/repeated
    quotation-anchor checks; v2 fixes the anchors without changing maintained validators
    or baselines.
  target_ids:
  - traitmech:000038
  command: uv run --offline python .temp/causal-20261210/check_photosynthesis_candidate_v2.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: P0C0Y9 and P16033 passed the maintained live accession audit with zero
    findings. Component examples do not authenticate historical stocks.
  target_ids:
  - traitmech:000038
  command: uv run --offline python .temp/causal-20261210/run_photosynthesis_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: chebi-library-import
  name: Full ChEBI dependency library import
  status: failed
  required: false
  summary: The 270759721-byte original exceeds the configured 268435456-byte import
    bound. The source is privately retained at its locked hash. No import/publication
    success or policy change is claimed; scientific source registration and report
    regeneration are unaffected.
  target_ids:
  - traitmech:000038
  command: /Users/marcin/.local/bin/literature ingest-artifact .temp/causal-20261210/sources/photosynthesis-lockedchebi.obo
    --id source:obo:chebi-254-obo --media-type text/obo --rights unknown --source-url
    https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo --defer
    --provenance-file .temp/causal-20261210/photosynthesis-lockedchebi-selected-provenance.json
    --title CHEBI locked ontology 254
  exit_code: 1
  expected_exit_code: 2
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: DOI:10.1073/pnas.1520211113
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1073%2Fpnas.1520211113&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T17:38:58.439000Z'
  support: supports
  summary: Complete native Europe PMC MED abstract and bibliographic/access metadata
    inspected. The selected JATS endpoint failed and BioC returned an error page;
    search-index body excerpts are discovery only. Full original Methods, figures,
    supplements, exact protein/strain constructs, electrode reference, assay temperature
    and raw data were not inspected.
  snapshot_sha256: 1d22a544b935eb5251af8b84f10efe5224f6178233bb6dbe05f87e4e6ff9ad75
- evidence_id: source-2
  kind: primary_source
  reference: DOI:10.1016/0005-2728(75)90158-9
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A1080674+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T17:38:58.440090Z'
  support: supports
  summary: Complete native MED abstract and bibliographic/access metadata inspected.
    The opening sentence is malformed in the native abstract; it is preserved and
    not used for quantitative inference. Full Methods, figures, exact strain, buffer/ion
    concentrations, ATP assay chemistry, uncertainty estimates and raw data were not
    inspected.
  snapshot_sha256: 1382771c380717b1e9b38d8221f124293444e4218480cdbab0579fe582df9ee9
- evidence_id: source-3
  kind: primary_source
  reference: DOI:10.1073/pnas.2012170118
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A33526592+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T17:38:58.441224Z'
  support: supports
  summary: Complete native MED abstract and bibliographic/access metadata inspected.
    Verbatim anchors may use this native abstract. Detailed preparation, controls
    and mechanism are assessed separately through a bounded web-extraction artifact;
    original PDF bytes, figure pixels, supplements and raw data remain unavailable.
  snapshot_sha256: 4788ef4a4e3126aa31a3410b4ac30e4b406b745003b0ebd7f062d571d40732e2
- evidence_id: source-4
  kind: primary_source
  reference: DOI:10.1073/pnas.2012170118
  locator: https://iris.cnr.it/retrieve/8d347271-fa0a-49ac-a221-347cb0eb0f27/2021%20Altamura%20PNAS.pdf
  accessed_at: '2026-12-12T17:38:58.442988Z'
  support: supports
  summary: Web-tool text excerpts from the institutional PDF span identity, main sections,
    Methods, figure captions and bibliography. Original PDF bytes and figure pixels
    were not acquired; page-screenshot attempts did not supply inspectable pixels.
    The extraction has encoding defects and small line omissions, so complete-original
    inspection and quantitative figure verification are not claimed. Exact quotation
    anchors require the separately acquired native abstract.
  snapshot_sha256: 41c8e857bfd9ab4a8d82f304f418d2d6196b746802fbfa0da3eadbf5832d132d
- evidence_id: source-5
  kind: authority
  reference: DOI:10.1016/j.tim.2006.09.001
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI%3A10.1016%2Fj.tim.2006.09.001&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T17:38:58.444164Z'
  support: context_only
  summary: Complete native MED abstract and identity/access metadata inspected. This
    is a narrative review, not a new primary experiment. The abstract alone does not
    authenticate the detailed definition, Box 1, reaction-center pathways, carbon-fixation
    requirement or historical taxon-specific claims.
  snapshot_sha256: 1c4646cd9e193cc0538c771d8d36f1a8a50e3e290a1a7535d17116f5f2571e91
- evidence_id: source-6
  kind: authority
  reference: DOI:10.1016/j.tim.2006.09.001
  locator: https://www.academia.edu/13716917/Prokaryotic_photosynthesis_and_phototrophy_illuminated
  accessed_at: '2026-12-12T17:38:58.445390Z'
  support: context_only
  summary: Author-associated Academia page text extraction inspected for title/DOI,
    opening glossary, Box1 and surrounding discussion. Columns are interleaved and
    OCR contains defects. No original PDF bytes, page images, figures or supplements
    were acquired; complete original-paper inspection is not claimed. The native MED
    abstract separately verifies identity and review classification. Do not use this
    extraction for exact quotation anchors or primary experimental evidence.
  snapshot_sha256: 7d3a83bd49203a6dc4cca6379527da4eb987a0041215ff9e823511ac0886983f
- evidence_id: source-7
  kind: database
  reference: GO:0015979
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015979
  accessed_at: '2026-12-12T17:38:58.446295Z'
  support: context_only
  summary: Complete native term identity, definition, namespace, nonobsolete status,
    synonyms, annotations and citations inspected; linked hierarchy pages and cited
    originals were not acquired through this response.
  snapshot_sha256: 3a648701d94ade3d8e48b97a9f601de46ef5cd4c6381b8751f0b332cd0a8b9d5
- evidence_id: source-8
  kind: database
  reference: GO:0006754
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0006754
  accessed_at: '2026-12-12T17:38:58.447154Z'
  support: context_only
  summary: Complete native term identity, definition, namespace, nonobsolete status,
    synonyms, annotations and citations inspected; linked hierarchy pages and cited
    originals were not acquired through this response.
  snapshot_sha256: 758bdd7b81ddac30d75cb6e6d25e1d4cf9b77f70ad59ff4e74f45f56599220e0
- evidence_id: source-9
  kind: database
  reference: source:obo:go-2026-07-26-obo
  locator: https://release.geneontology.org/2026-08-05/ontology/go-basic.obo
  accessed_at: '2026-12-12T17:38:58.663386Z'
  support: context_only
  summary: Full file size/SHA256 and data-version match the unchanged repository lock.
    Selected GO0015979 and GO0006754 stanzas were inspected; the whole ontology is
    an operational input to the maintained report generator, not a claim of manual
    scientific review of every term.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: source-10
  kind: database
  reference: source:obo:chebi-254-obo
  locator: https://ftp.ebi.ac.uk/pub/databases/chebi/archive/rel254/ontology/chebi.obo
  accessed_at: '2026-12-12T17:38:59.412613Z'
  support: context_only
  summary: Full source byte count, SHA256 and OBO header/data-version checked against
    the unchanged repository lock. This is an operational dependency for maintained
    report regeneration; it is not a manual semantic review of all ontology terms
    or experimental mechanism evidence.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: source-11
  kind: database
  reference: source:obo:envo-2026-06-26-obo
  locator: https://raw.githubusercontent.com/EnvironmentOntology/envo/v2026-06-26/envo.obo
  accessed_at: '2026-12-12T17:38:59.448091Z'
  support: context_only
  summary: Full source byte count, SHA256 and OBO header/data-version checked against
    the unchanged repository lock. This is an operational dependency for maintained
    report regeneration; it is not a manual semantic review of all ontology terms
    or experimental mechanism evidence.
  snapshot_sha256: 7f5a6580d1b59166da07a54f9aa907a76f86079b7082e089192f04df91fd7d5b
- evidence_id: source-12
  kind: database
  reference: source:obo:pato-2025-05-14-obo
  locator: https://raw.githubusercontent.com/pato-ontology/pato/v2025-05-14/pato.obo
  accessed_at: '2026-12-12T17:38:59.453127Z'
  support: context_only
  summary: Full source byte count, SHA256 and OBO header/data-version checked against
    the unchanged repository lock. This is an operational dependency for maintained
    report regeneration; it is not a manual semantic review of all ontology terms
    or experimental mechanism evidence.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: source-13
  kind: database
  reference: source:obo:ro-2025-12-17-obo
  locator: https://raw.githubusercontent.com/oborel/obo-relations/v2025-12-17/ro.obo
  accessed_at: '2026-12-12T17:38:59.456392Z'
  support: context_only
  summary: Full source byte count, SHA256 and OBO header/data-version checked against
    the unchanged repository lock. This is an operational dependency for maintained
    report regeneration; it is not a manual semantic review of all ontology terms
    or experimental mechanism evidence.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: source-14
  kind: primary_source
  reference: DOI:10.1529/biophysj.108.130880
  locator: https://www.nat.vu.nl/~ivo/pub/2008/Pawlowicz_BJ95_1268.pdf
  accessed_at: '2026-12-12T17:38:59.463123Z'
  support: supports
  summary: All 17 original PDF pages (printed 1268-1284), including identity/abstract,
    complete Introduction, Materials and Methods, Results, Discussion, Conclusions,
    Figures 1-11, Tables 1-2 and bibliography, were visually inspected. Layout text
    extraction was cross-checked for selected details. Supplemental Figures S1/S2,
    Data S1 and raw spectra were not acquired or reviewed. No quantitative refitting
    or independent sequence analysis was performed.
  snapshot_sha256: 96f26bd43c9355c26c70014c653e1efcb172120633b8c6005700cb53b9678bcb
- evidence_id: source-15
  kind: database
  reference: source:uniprot:P0C0Y9-json
  locator: https://rest.uniprot.org/uniprotkb/P0C0Y9.json
  accessed_at: '2026-12-12T17:38:59.464402Z'
  support: context_only
  summary: Inspected native primary accession, reviewed status, names, organism/taxon,
    pufM gene, entry/sequence versions, protein existence, complete sequence, chain
    feature, InterPro cross-references and selected citation-DOI lookup. This is a
    species-level wild-type reference, not independently sequenced historical R26,
    AM260W or suppressor material.
  snapshot_sha256: f9fd67829a26f7ee2f4abb1f681c3e745f118eccd0f265f448851f074baa1363
- evidence_id: source-16
  kind: primary_source
  reference: DOI:10.1038/s41467-026-74903-2
  locator: https://www.nature.com/articles/s41467-026-74903-2.pdf
  accessed_at: '2026-12-12T17:38:59.475118Z'
  support: supports
  summary: All 15 pages of the original publisher PDF were visually inspected, including
    title/date/abstract, complete Introduction/Results/Discussion/Methods, Figures
    1-7, Tables 1-3, references and rights notice; layout text was cross-checked.
    Supplementary figures/tables, reporting summary, source-data spreadsheets, raw
    sequencing/proteomics repositories and individual construct sequences were not
    acquired or independently reanalysed.
  snapshot_sha256: c40e19e210c583d998a858caae208bf5a13781e56c6e6e4ae5bea7c0fc7625ba
- evidence_id: source-17
  kind: database
  reference: source:uniprot:P16033-json
  locator: https://rest.uniprot.org/uniprotkb/P16033.json
  accessed_at: '2026-12-12T17:38:59.476656Z'
  support: context_only
  summary: Inspected native accession/status, names, taxon/strain, both gene/locus
    entries, entry and sequence versions, complete 360-aa sequence, chain/propeptide
    features, protein-existence level, function/subunit/PTM summaries, Proteomes/InterPro/PDB
    cross-references, and all nine reference titles with selected DOI/PMID links.
    No original structures or causal experiments were inspected through this database
    entry.
  snapshot_sha256: 002d879f5e81a66b28618161fa80d4ce4c4e99e5e4cf256b47628aa6aeaf8a02
- evidence_id: source-18
  kind: primary_source
  reference: DOI:10.1073/pnas.91.17.8082
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8058761+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  accessed_at: '2026-12-12T17:38:59.477519Z'
  support: supports
  summary: Complete native Europe PMC MED abstract and bibliographic/access metadata
    inspected. Original full Methods/results/figures, growth and assay conditions,
    construct sequences, detection limits and raw data were not inspected. Publisher/institutional
    PDF access failures are retained separately; no remote-library absence is inferred
    from the generic get failure.
  snapshot_sha256: 4ceeb4eca4039e499bac6ad78dbbc88a7c565ecac96767cae2b6b415d0c504f1
- evidence_id: source-19
  kind: database
  reference: CHEBI:15422
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15422
  accessed_at: '2026-12-12T17:38:59.478520Z'
  support: context_only
  summary: Native identifier, active status, label, definition when present, formula,
    charge, stereochemical structure and cross-references inspected. The reference
    form does not establish measured assay speciation, concentration, flux or a balanced
    complete cellular reaction.
  snapshot_sha256: 783618fc6890484fb381de57717b91035e1eed105e7f9f6598de0c3915cfa526
assessments:
- assessment_id: identity-and-scope
  area: identity
  topic: Local umbrella and exact GO identity
  outcome: supported
  summary: The existing local class encompasses chlorophyll/bacteriochlorophyll reaction-center
    energy conservation. The definition now makes that operational scope explicit
    and carbon fixation conditional. Bryant-Frigaard glossary/Box 1 and GO:0015979
    require CO2 assimilation; their narrower definition does not support an exact
    parent mapping. The trait xref and its approving owner row are retracted while
    the correctly scoped biological-process node retains GO:0015979. The native Bryant
    abstract anchors review context; the separate extracted Box 1 supplies terminology,
    not primary experimental evidence. An anchored discussion requests coordinated
    nomenclature/hierarchy reconciliation without silently narrowing the parent or
    editing its children.
  target_ids:
  - traitmech:000038
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - source-9
- assessment_id: purple-reaction-center
  area: graph
  topic: Early photochemistry versus complete cyclic transfer
  outcome: supported
  summary: Light and the intact L/M/H complex enable bounded charge separation. Pawlowicz
    isolated-reaction-center spectra and target models support this early step; excitation-dependent
    cofactor details remain in the child graph. The subsequent cyclic RC/quinone/bc1/c2
    chain is canonical biochemical context in Altamura, not intermediate flux newly
    measured by the ATP assay. Neither isolated-center spectroscopy nor artificial
    vesicles establish whole-cell carbon fixation.
  target_ids:
  - traitmech:000038
  evidence_ids:
  - source-14
  - source-3
  - source-4
- assessment_id: oxygenic-branch
  area: graph
  topic: Canonical pathway context and experimental boundaries
  outcome: supported
  summary: PSII supplies water-derived electrons to the represented oxygenic chain.
    Kato native abstract supplies water-to-quinone context for a QB-potential measurement;
    the old charge-separation quotation was not verified there and is removed. Ludwiczak
    introduction/Figure 1 supplies canonical electron-transfer and energy context.
    The engineered/evolved PSI-independent carbon-fixation phenotype does not prove
    the proposed reverse-NDH-1 route or require PSI universally. Purple cyclic ATP
    production does not imply net NADPH output.
  target_ids:
  - traitmech:000038
  evidence_ids:
  - source-1
  - source-16
- assessment_id: energy-coupling
  area: graph
  topic: Membrane energization, ATP process and product
  outcome: supported
  summary: Representative electron-transfer branches converge on proton motive force.
    Saphon abstract reports valinomycin-associated potential decay and ATP inhibition
    in chromatophores, supporting an electrical-component dependency. ATP synthase
    enables an ATP-synthesis process with ATP output. Altamura luciferase ATP and
    separate pyranine proton-uptake readouts remain distinct; calculated voltage/turnover
    do not become directly measured intermediates or universal coupling ratios. No
    complete cellular energy budget is asserted.
  target_ids:
  - traitmech:000038
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-8
  - source-19
- assessment_id: carbon-assimilation
  area: graph
  topic: Conditional autotrophic downstream branch
  outcome: supported
  summary: ATP and canonical oxygenic reducing equivalents contribute to the separately
    scoped light-supported CO2-assimilation process. The inspected whole-cell bicarbonate-incorporation
    phenotype supports the oxygenic context, while the proposed PSI-independent molecular
    route remains unresolved. This branch does not assign one fixation pathway or
    universal NADPH dependence to every reaction-center phototroph and does not infer
    carbon fixation from chromatophore ATP alone.
  target_ids:
  - traitmech:000038
  evidence_ids:
  - source-16
  - source-7
  - source-4
- assessment_id: protein-and-taxon-context
  area: grounding
  topic: Components, reference taxa and experimental stocks
  outcome: supported
  summary: P0C0Y9 entry 110/sequence 2 identifies a reviewed Cereibacter sphaeroides
    M-chain component; it is an example on a reviewed label-only whole-complex node.
    P16033 entry 188/sequence 1 is a Kazusa D1 reference including psbA2 and psbA3,
    paired with taxon 1111708 and proteome UP000001425. Neither denotes the complete
    complex or authenticates the experimental stock. Canonical examples use cyanobacterial
    species context and the R26 purple-bacterial preparation without equating registry
    references with historical strain sequences.
  target_ids:
  - traitmech:000038
  evidence_ids:
  - source-15
  - source-14
  - source-17
  - source-18
  - source-16
  - source-4
- assessment_id: ontology-report-integrity
  area: provenance
  topic: Source lock and mapping ownership
  outcome: supported
  summary: All six full ontology inputs match unchanged locked hashes. The report
    generator uses those complete inputs and the corrected decision owner; one-term
    fixtures and hand-edited products are not used. Regeneration also refreshes inherited
    stale report rows from existing maintained records; this does not claim scientific
    review of those other records. Selected GO/ATP identities support scope distinctions,
    not biological experiments or intracellular speciation. Full ontology hashes are
    operational provenance, not manual semantic review of every term. The METPO proton-motive-force
    identifier remains explicitly a repository proposal placeholder.
  target_ids:
  - traitmech:000038
  evidence_ids:
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-7
  - source-8
  - source-19
- assessment_id: provenance-and-validation
  area: provenance
  topic: Guarded mutation and exact committed products
  outcome: supported
  summary: Nineteen selected/reused originals and 22 quotation occurrences were checked;
    18 library records have pending receipts. ChEBI exceeds the unchanged library
    bound and its failed import is explicit. The guarded record writer, per-record
    event, append-only history, 19 maintained preparation commands, live protein audit,
    generated products and exact-source full QC are verified. No paid call, independent
    review or human status promotion occurred; retained CBORG budget failures were
    respected.
  target_ids:
  - traitmech:000038
  evidence_ids:
  - source-14
  - source-3
  - source-2
  - source-16
  - source-10
findings: []
actions: []
links:
- research/photosynthesis-causal-research-2026-12-12.md
- research/photosynthesis-causal-sources-2026-12-12.json
- history/records/photosynthesis/2026-12-12T174131Z-codex-e6d4ec.yaml
limitations:
- Author self-review; no independent or human scientific sign-off, status promotion,
  paid research, delegation, PR or merge.
- The record retains its existing broad reaction-center umbrella. Bryant-Frigaard
  Box 1 and GO:0015979 instead require light-supported CO2 assimilation. The false
  exact trait mapping is retracted; a future coordinated nomenclature/hierarchy decision
  remains open.
- The graph connects representative purple-bacterial and canonical oxygenic branches,
  not all reaction-center architectures or one experimentally reconstructed organism.
  TypeI details remain in the child record. Complete native cyclic flux, donor budgets
  and carbon-assimilation pathways remain outside this parent summary.
- Pawlowicz 2008 original author-hosted PDF was inspected across all 17 main pages.
  Its early isolated-RC spectroscopy and target-model conclusions do not demonstrate
  a complete cyclic chain, ATP flux or carbon fixation; detailed excitation-dependent
  steps remain in the child graph. Supplements and raw spectra were not inspected.
- Altamura2021 is supported by a complete native abstract and bounded institutional
  text extraction. Original PDF bytes, figure pixels, supplements and raw data were
  unavailable. Cyclic-chain context is background; luciferase ATP and separate pyranine
  proton-uptake readouts are distinct experiments. Estimated voltage and turnover
  are not direct measurements of every intermediate or a universal coupling ratio.
- Saphon1975 complete native abstract supports an electrical-component dependency
  through valinomycin effects on potential decay and ATP formation. Full Methods,
  figure pixels, exact strain, assay chemistry and concentration/partition controls
  were not inspected. The malformed opening sentence and per-vesicle quantitative
  thresholds are not used.
- Kato2016 complete native abstract supplies PSII water-to-quinone context and a QB-potential
  measurement. The former record quote about chlorophyll/pheophytin charge separation
  was not present in that abstract and is removed. No uninspected full-text, construct
  or figure claim is made.
- Ludwiczak 2026 full 15-page main paper was inspected, with canonical-chain context
  distinguished from engineered/evolved PSI-independent carbon fixation. Reverse NDH-1
  direction, modeled allocations, background-dependent mutations and incompletely
  segregated ndhB perturbation do not establish a universal alternative route. Supplements/raw
  data remain uninspected.
- The D1 example reuses the bounded Anbudurai1994 primary abstract and native P16033
  reference. P16033 includes both psbA2 and psbA3; PufM P0C0Y9 is a species-level
  reference. Neither accession authenticates a historical experimental stock or denotes
  an entire reaction-center complex.
- Bryant-Frigaard2006 is a narrative review. Native abstract identity is separate
  from the selected author-associated glossary/Box1 text extraction, which has interleaved
  columns/OCR defects and no original PDF or figures. Its native abstract quotation
  is a context anchor, not a verbatim Box1 quotation or primary experimental result.
- Native GO/ChEBI/UniProt identities do not establish experimental mechanism, dominant
  intracellular chemical speciation or universal stoichiometry. Full locked ontology
  files are report dependencies; only selected terms were manually interpreted.
- 19 selected/reused source originals were verified; 18 local library records had
  pending publication receipts. The full ChEBI operational report dependency exceeds
  the configured 256 MiB object bound and its import failed; its original remains
  privately retained and matches the repository lock. No limit was changed. Neither
  pending nor unimported objects are reported as shared.
- Existing CBORG Tavily, Valency and Context7 budget failures were retained without
  retries or configuration changes. The ontology lock was preserved; failed default-User-Agent
  GO requests were retained and the successful request truthfully identified TraitMech.
tags:
- microbiology
- photosynthesis
- electron-transfer
- carbon-assimilation
- primary-evidence
```
