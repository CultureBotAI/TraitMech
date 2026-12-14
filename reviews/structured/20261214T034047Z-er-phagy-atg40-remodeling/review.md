# ER-phagy: conditional Atg40 membrane remodeling in yeast

- Review: 20261214T034047Z-er-phagy-atg40-remodeling
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T02:09:34Z
- Finished UTC: 2026-12-14T03:40:47Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess the representative Atg40-associated remodeling branch while distinguishing receptor delivery, membrane deformation, cargo capture and degradative reporter readouts.

## Scope And Provenance

Whole record and all four nodes/three edges assessed, with one reviewed protein reference, one laboratory example, all seven new excerpts, discussions, history and generated products. Three legacy citations retain historical source scope.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 8d13866ace96c3e4fb713d97705d59bfea07971e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000642 | data/traits/physiology/er_phagy.yaml | maintained | ER-phagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000642 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000642 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000642 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000642 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000642 | Fourteen native objects, actual publication receipts and seven bounded excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000642 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000642 | One reviewed S288c Atg40 reference passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### A macro route within a route-inclusive phenotype

identity: supported. Targets: traitmech:000642.

The unchanged microbial phenotype includes selective ER degradation through broader routes. GO:0061709 denotes autophagosome-mediated reticulophagy and is a process node rather than an exact trait synonym. The graph contributes a representative yeast branch without making Atg40 universal across micro-ER-phagy or all taxa. Older definition-source inspection remains historical.

### Atg40 contributes to membrane bending; edge 0

graph: supported. Targets: traitmech:000642.

Cysteine topology, overexpression morphology rescue and Atg8-associated local deformation support a positive protein-to-process contribution. Figure 1b uses a quadruple deletion despite abbreviated prose. Atg40 loss alone does not alter gross ER morphology; detergent dimers, engineered Atg8 tetramers and short peptide structures do not establish exact native oligomerization or direct scission. RO:0004032 captures a positive contribution without asserting isolated physical sufficiency.

### Deformation contributes within selective turnover; edge 1

graph: supported. Targets: traitmech:000642.

The 2020 TMD/reticulon chimeras, ER-lumen FRAP and Sec63 reporter assays integrate into a conditional deformation-to-turnover interpretation. The 2026 study shows that Atg40 delivery and crosslinked assemblies persist despite impaired cargo capture. Its Rtn1 fusion does not restore independent cargo processing under two promoters, differing from 2020 Figure 2c. Exact constructs, tags, backgrounds and assay conditions differ; this is retained rather than reconciled by assumption. Temperature rescue and lipid ratios do not independently establish bending mechanics.

### Reporter turnover supports a bounded phenotype bridge; edge 2

graph: supported. Targets: traitmech:000642.

Sec63 and Rtn1 processing, vacuolar fluorescence and genetic comparisons support selective ER turnover within a functioning autophagic system. Residual mutant activity prevents complete-absence claims. Receptor turnover, ypt7-blocked puncta and membrane morphology alone are insufficient; complete ER mass balance and all cargo species are not measured. The terminal edge is scoped to the macro route.

### A qualified SFNY reporter example

evidence: supported. Targets: traitmech:000642.

Internal strain Table S1 lists SFNY3651 Sec63-GFP and SFNY3655 Rtn1-GFP controls with explicit auxotrophies. Figure 1 and S1/S2 support a laboratory reporter phenotype after 16 h rapamycin in glucose synthetic medium at 30 C; Methods give 200-400 ng/ml rather than one unique panel concentration. The species-taxonomy response establishes naming only. Natural-isolate prevalence and identity with the S288c reference stock are not asserted.

### One native reference and separate process identities

grounding: supported. Targets: traitmech:000642.

Q99325 entry 143/sequence 1 is a reviewed 256-residue S288c reference, taxon 559292 and proteome UP000002311. The live focused audit passes. The primary Y242A/M245A construct qualifies a registry partner-label discrepancy. IPR062649 is used for whole-family identity, without adopting unchecked functional claims. GO:0097753 bending differs from broader GO:0090158 organization and from the narrower macroautophagic GO:0061709 process.

### Original panels, tables and reporting differences remain bounded

evidence: supported. Targets: traitmech:000642.

Original microbial main and supplemental figures were inspected in both studies. All relevant 2020 strain/plasmid rows and all 87 original 2026 strain rows were read. Archive filenames differ from internal table numbers; native originals remain unchanged. Full lipid matrices were extracted but not scientifically reanalyzed. The 2020 reporting summary reports its own replication and blinding rationale, not independent sign-off. Missing-font diagnostics, construct order, panel labels, peptide lengths, medium and statistical-reporting differences remain explicit.

### Verified source integrity and exact-source validation

provenance: supported. Targets: traitmech:000642.

Fourteen objects represent two primary studies plus protein/family/ontology and reused species identity. Seven new excerpts verify; three legacy citations remain historical. Actual library counts are {'pending': 13, 'shared': 1}; pending is not shared. The corrected 2020 fusion-rescue locator is retained explicitly. Guarded writing, both histories, maintained regeneration, scoped product checks and exact-source full QC passed. This is author self-review with PROPOSED status retained.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s41467-020-17163-y; https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/PMC7335187.1.xml?md5=0d26e1f6bac0b554674576613cbd48db | supports | Complete native title/identifiers/license, scientific abstract, Introduction, ResultsSec3-Sec8, DiscussionSec9, MethodsSec10, all main figure captions, availability, funding and competing-interest statements were read. Reference entries are citation leads, not independently verified primary evidence. Only native JATS and its faithful text extraction are assessed here. Original article PDF/pixels, supplemental material, strains/plasmids/peptide tables, reporting summary, original source-data archive, ImageJ scripts and movie have not yet been inspected. Do not claim exact constructs or original visual verification. |
| source-2 | doi:10.1038/s41467-020-17163-y; https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/PMC7335187.1.pdf?md5=23d1163f7416153621cf6686646f3cdd | supports | Native publisher PDF pages1,3,4,5,6,7,9,11 visually inspected: cover/identity, all yeast main Figures1-5 and Figure7 model with corresponding captions. Complete main scientific text was previously read in native JATS. Mammalian Figure6/page10 and all other PDF pixels were not inspected. |
| source-3 | source:erph-mochida2020:supplementary-information; https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/41467_2020_17163_MOESM1_ESM.pdf?md5=9ff672445e1123dee6395c2a9cad5264 | supports | Original PDF pages1-7,13-18,21-23 visually inspected: yeast Supplementary Figures1-6 and11, all strain/plasmid table rows, peptide Table4 and crystallographic Table5. Table1/2 extracted text was also read. Pages8-12(mammalian/comparative figures),19-20(primers),24-26(ImageJ scripts) remain unread. |
| source-4 | source:erph-mochida2020:reporting-summary; https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/41467_2020_17163_MOESM3_ESM.pdf?md5=19b0bef2065eb527c5eff1dd692bfb29 | supports | All seven original image-only PDF pages visually inspected. Blank text extraction is not evidence of absent content. No OCR reconstruction or editing performed. |
| source-5 | doi:10.1126/sciadv.aee9856; https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/PMC13262609.1.xml?md5=3be5bdc4900b327440fdb46dfaae213f | supports | Native identifiers, title, license, scientific abstract, complete Introduction, all four Results subsections and embedded main figure captions, Discussion, all Methods subsections, statistics, availability, funding and competing-interest text were read. Reference-list entries were not independently retrieved. This assessment covers native JATS and its faithful extraction. Original PDF pixels, supplemental Figures S1-S10, Tables S1-S3, raw measurements and custom image-analysis code remain unread; exact strain and plasmid provenance is not yet assigned. |
| source-6 | doi:10.1126/sciadv.aee9856; https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/PMC13262609.1.pdf?md5=7e936e2326a0cc3312fce213c4af0ca4 | supports | Original publisher PDF pages 1,2,4,5,7,8 visually inspected, covering cover/identity and all main Figures 1-5 with captions. Complete main scientific text was read in native JATS; the other six original PDF pages were rendered but not visually inspected. |
| source-7 | source:erph-chen2026:supplementary-materials; https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/sciadv.aee9856_sm.pdf?md5=2bb292a8a9e616293db45551e680a8cd | supports | All original supplemental Figures S1-S10 visually inspected on pages 2,4,6,8,10,12,14,16,18,20. All corresponding captions and table legends on pages 1-21 were read in faithful extracted text. Other page pixels, the reference-list sources and raw measurements were not independently inspected. |
| source-8 | source:erph-chen2026:tables-s1-s3; https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/sciadv.aee9856_tables_s1_to_s3.zip?md5=eda0bc1f5ff8086d3cc67fe5ca306151 | supports | Original archive integrity, all three embedded-file identities, internal labels, all 87 strain rows and all Word text paragraphs were read. For the lipid workbooks, sheet names, group headers, merged ranges and the first twenty populated cells per sheet were inspected; all cells were preserved in a read-only extraction but not all scientifically reviewed. |
| source-9 | source:uniprot:Q99325-json; https://rest.uniprot.org/uniprotkb/Q99325.json | context_only | Native identity, audit/version, sequence/checksum, protein existence, functional comments, relevant features, citation identifiers/titles and GO/InterPro/PDB/proteome links inspected. Referenced articles and PDB coordinates were not independently inspected through this entry. |
| source-10 | source:interpro:IPR062649-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR062649/ | context_only | Complete native entry metadata read: identity, type, hierarchy, member database, description and checked/LLM flags, counters and empty literature field. Member alignments and structures not inspected. |
| source-11 | source:ols:GO0061709-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0061709 | context_only | Native OLS identifier, active status, label, definition, namespace, synonyms, alternateIDs, xrefs and definition citations read. Linked papers/hierarchy endpoints were not independently followed as experimental evidence. |
| source-12 | source:ols:GO0090158-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0090158 | context_only | Native OLS identifier, active status, label, definition, namespace, synonyms, alternateIDs, xrefs and definition citations read. Linked papers/hierarchy endpoints were not independently followed as experimental evidence. |
| source-13 | source:ols:GO0097753-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0097753 | context_only | Native OLS identifier, active status, label, definition, namespace, synonyms, alternateIDs, xrefs and definition citations read. Linked papers/hierarchy endpoints were not independently followed as experimental evidence. |
| source-14 | source:uniprot:taxonomy-4932-json; https://rest.uniprot.org/taxonomy/4932.json | context_only | Previously inspected native taxonomy JSON reused with current hash/receipt and active species-identity checks. Other fields retain their earlier inspection scope. Supplies species identity only, not phenotype, exact stock authentication or a natural-isolate claim. |

## Limits And Additional Notes

- One representative Atg40-associated macro-ER-phagy branch is covered. The route-inclusive phenotype definition, definition source, parent, identifier and PROPOSED status remain unchanged. Three older evidence entries retain historical text and were not freshly source-verified.
- The complete 2020 main text/Methods, original yeast Figures 1-5 and model 7, supplemental yeast Figures 1-6/11, all strain/plasmid rows, peptide/crystallography tables and all seven reporting-summary pages were inspected. Mammalian figure pixels, the original source-data archive, movie, primer table and analysis scripts remain outside this inspection. Supplemental page 7 retains Poppler missing-font diagnostics; readable panels were inspected without claiming perfect rendering.
- Atg40 topology and overexpression rescue support a reticulon-like contribution, not a requirement for all ER morphology. The original Figure 1b includes four deletions where prose names three. Short Atg40 peptide/Atg8 K26P crystals, detergent SEC-MALS, artificial Atg8 tetramers and atg4/ypt7 perturbations differ from native whole-cell pathways. Direct Atg40 scission and exact membrane oligomer stoichiometry remain unresolved.
- The membrane-bending-to-turnover edge integrates genetic, chimera and reporter results. It is not isolated physical reconstitution or whole-pathway sufficiency. The 2020 reticulon-fusion rescue is Figure 2c, corrected from one private assessment locator that said 2b; the frozen assessment is retained and its correction is explicit.
- The 2026 complete main text/Methods, original main Figures 1-5 and supplemental Figures S1-S10 were inspected. Neutral-lipid depletion and lst1 deletion separate Atg40 turnover from independent cargo processing. Mutant cleavage and fluorescence often remain nonzero. Atg40/Atg8 puncta and crosslinking are distinct from cargo capture; GFP processing is not complete ER mass balance.
- The 2020 Rtn1-40C rescue and 2026 Rtn1-Atg40Ct failure to restore Sec63/Lst1 reporter processing differ across constructs, tags, backgrounds, promoters and assay conditions. No head-to-head reconciliation was performed. Both studies constrain claims of universal fusion-protein sufficiency.
- The 2026 native archive filenames are cyclically mismatched: table_s3.docx contains internal strain Table S1, table_s1.xlsx contains internal ER-lipid Table S2, and table_s2.xlsx contains internal whole-cell Table S3. All 87 strain rows were read. For the lipid workbooks, headers, sheet names, merged ranges and initial populated cells were inspected; the complete stored matrices were extracted but not scientifically reanalyzed. Native ZIP/XML reading does not imply rendering, spreadsheet recalculation, Word layout verification or sequence authentication.
- The qualified SFNY3651 Sec63-GFP and supporting SFNY3655 Rtn1-GFP examples are auxotrophic laboratory reporter strains tested after 16 h of rapamycin in glucose synthetic medium at 30 C. The Methods give 200-400 ng/ml rather than one uniquely assigned concentration for every panel. Species taxonomy is identity support only, not phenotype evidence or equivalence to S288c.
- Q99325 is a reviewed 256-residue S288c reference, entry 143/sequence 1, taxon 559292 and proteome UP000002311. Primary Y242A/M245A constructs take precedence over an apparent registry M245/A245 self-reference. IPR062649 supplies whole-family identity; its unchecked functional description is not mechanism evidence. GO0097753 identifies bending, while GO0061709 specifies an autophagosome route narrower than the phenotype. GO0090158 was inspected as broader organization context and is not substituted for bending.
- ER versus whole-cell lipid preparations, 0/3/6 versus 16 h endpoints, 20 versus 30 C rescue and receptor-versus-Sec61 FRAP remain distinct. Membrane bendability and negatively curved cargo-entry geometry are proposed from correlations and prior modeling, not measured here. Temperature rescue is not selective manipulation of PE:PC. Statistical-method, medium, panel-label, peptide-length and construct-order differences remain source-qualified.
- Fourteen original objects include eight representations/supplements of two primary studies, five protein/family/ontology responses and one reused species-taxonomy response. Duplicate representations are not independent studies. Seven new excerpt occurrences were verified: 22 words from the 2020 study and nine from the 2026 study. Actual publication receipts distinguish shared objects from durable local imports with pending publication.
- Bounded web discovery, cached source reuse and retained CBORG budget failures do not establish exhaustive literature or correction/retraction clearance. No paid research, author contact, independent scientific sign-off, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T034047Z-er-phagy-atg40-remodeling
kind: record
repository: culturebotai/TraitMech
title: 'ER-phagy: conditional Atg40 membrane remodeling in yeast'
started_at: '2026-12-14T02:09:34Z'
finished_at: '2026-12-14T03:40:47Z'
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
summary: Assess the representative Atg40-associated remodeling branch while distinguishing
  receptor delivery, membrane deformation, cargo capture and degradative reporter
  readouts.
source:
  git_revision: 8d13866ace96c3e4fb713d97705d59bfea07971e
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
  - path: AGENTS.md
    sha256: 6771ed07ef5ae68deecbf50ae6123e2e3a4834e05b2dbc13faa96ec2329a6f93
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 07f34cfab28fd93397662eb45ca547ef91aaa466e770266b04bcd52124e91cac
    role: context
  - path: app/dashboard/priority.json
    sha256: 59ba50e9d22d875363bfd08e54823bf780a8336c8d4ba73a050018fc8f9e9816
    role: context
  - path: app/discussions/data.js
    sha256: 04f8292fabfde6079c9a3393dd461c9b864b148ffccccaf84036af95dfcffc91
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/er_phagy.yaml
    sha256: 4aac625b83e0d54d508da8131c10cd45a6603c296eda30f47c0289abdee4e7c7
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
  - path: history/records/er_phagy/2026-12-14T031607Z-codex-d060d5.yaml
    sha256: 355c323e0afabeef04ca8525adaf793f6e2c98600d5be8f568ce808a747a95a8
    role: context
  - path: pages/browse.html
    sha256: d7da131f7789bb5d51ffe5a17aa7e2c477f3c591324bf4a712c0d123ddaf04ec
    role: context
  - path: pages/category/physiology.html
    sha256: 34cf20c67e5043b773adb27d47cf3718f931654934110e11bb6c92fca371e3fa
    role: context
  - path: pages/data/traits.json
    sha256: aec087e57ca028939379ed5ead7f0b081938dd4333b48fe93293240725c00a33
    role: context
  - path: pages/traits/physiology/er_phagy.html
    sha256: cdd188baa89db530f26c8e13f3abbb79758d026403a8bfc0fa9d30ebdceb25de
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: ad5b6eee3dd9643405b7b8a9319fa9f95762009c5c57f9b7b0abfff58cc2945c
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 7479eb24c8b4e18e628a69db64fb1b6857939537e0fdd7b7f5e62133264ff7c3
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e0871b2654fdb9bdfbfbc92a197149f4fb1a1680a5aca87f9e403a3f3d6bebf4
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 1643869f53f9aca00c4d15911cb82949fccc80ee431cb58e815ba1747efcaef1
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: c77837b412c4a6b69dc14121d1422f1934f767e64ced0a675972e32f2be5143a
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: e20af411b1f9dd5d4fafa4b8d2dcfee8eedbddf0a30800966c322e3d8354edb5
    role: context
  - path: research/er_phagy-causal-research-2026-12-14.md
    sha256: 39ccdc7f006179e0f6e64bd09527f9d3b0c9ef361041084861a79981aa6ec117
    role: context
  - path: research/er_phagy-causal-sources-2026-12-14.json
    sha256: 1a9a5d81b13f0ca0babebc6dc7732dd3e5fba72173e6f184ac5c837074f52776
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
- target_id: traitmech:000642
  path: data/traits/physiology/er_phagy.yaml
  label: ER-phagy
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record and all four nodes/three edges assessed, with one reviewed
    protein reference, one laboratory example, all seven new excerpts, discussions,
    history and generated products. Three legacy citations retain historical source
    scope.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000642
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Legacy source reacquisition
    reason: Three pre-existing citations remain unchanged without fresh acquisition.
  - target: Uninspected primary material
    reason: 2020 mammalian figure pixels, raw source-data archive, movie, primers
      and analysis scripts; raw images, complete lipid-matrix reanalysis, exact stock
      sequences and 2026 custom localization code.
  - target: Unrepresented pathways and sufficiency
    reason: Micro-ER-phagy, other organisms, direct Atg40 scission, universal receptor/fusion
      sufficiency, complete cargo mass balance and direct lipid-mechanics causation.
  - target: Comprehensive surveillance
    reason: Bounded discovery and retained CBORG budget failures do not establish
      exhaustive literature or notice clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000642
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000642
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000642
  command: uv run --offline python .temp/causal-20261210/inspect_erph_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000642
  command: uv run --offline python .temp/causal-20261210/verify_erph_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fourteen native objects, actual publication receipts and seven bounded
    excerpts verified with representation limits.
  target_ids:
  - traitmech:000642
  command: uv run --offline python .temp/causal-20261210/verify_erph_sources_v2.py
    verify --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Closed schema, graph structure, predicate semantics, snippets, grounding,
    anchors and corpus compatibility passed.
  target_ids:
  - traitmech:000642
  command: uv run --offline python .temp/causal-20261210/check_erph_candidate.py check
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One reviewed S288c Atg40 reference passed the live audit with explicit
    historical construct limits.
  target_ids:
  - traitmech:000642
  command: uv run --offline python .temp/causal-20261210/run_erph_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s41467-020-17163-y
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/PMC7335187.1.xml?md5=0d26e1f6bac0b554674576613cbd48db
  accessed_at: '2026-12-14T02:57:05.120299Z'
  support: supports
  summary: Complete native title/identifiers/license, scientific abstract, Introduction,
    ResultsSec3-Sec8, DiscussionSec9, MethodsSec10, all main figure captions, availability,
    funding and competing-interest statements were read. Reference entries are citation
    leads, not independently verified primary evidence. Only native JATS and its faithful
    text extraction are assessed here. Original article PDF/pixels, supplemental material,
    strains/plasmids/peptide tables, reporting summary, original source-data archive,
    ImageJ scripts and movie have not yet been inspected. Do not claim exact constructs
    or original visual verification.
  snapshot_sha256: b97f38d8ce15cb90bffa49bc0225199458fa072c4ec586ec885a913f8b8d436d
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/s41467-020-17163-y
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/PMC7335187.1.pdf?md5=23d1163f7416153621cf6686646f3cdd
  accessed_at: '2026-12-14T02:57:05.154549Z'
  support: supports
  summary: 'Native publisher PDF pages1,3,4,5,6,7,9,11 visually inspected: cover/identity,
    all yeast main Figures1-5 and Figure7 model with corresponding captions. Complete
    main scientific text was previously read in native JATS. Mammalian Figure6/page10
    and all other PDF pixels were not inspected.'
  snapshot_sha256: ff02c5d717dc1ad44f41236672a043bd7e39322fc26501ccb02d837511d3d428
- evidence_id: source-3
  kind: primary_source
  reference: source:erph-mochida2020:supplementary-information
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/41467_2020_17163_MOESM1_ESM.pdf?md5=9ff672445e1123dee6395c2a9cad5264
  accessed_at: '2026-12-14T02:57:05.315394Z'
  support: supports
  summary: 'Original PDF pages1-7,13-18,21-23 visually inspected: yeast Supplementary
    Figures1-6 and11, all strain/plasmid table rows, peptide Table4 and crystallographic
    Table5. Table1/2 extracted text was also read. Pages8-12(mammalian/comparative
    figures),19-20(primers),24-26(ImageJ scripts) remain unread.'
  snapshot_sha256: 926328faa8593d5737ae0308f968cb38127f16a0f10c428d6cb40798f9c2b493
- evidence_id: source-4
  kind: primary_source
  reference: source:erph-mochida2020:reporting-summary
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7335187.1/41467_2020_17163_MOESM3_ESM.pdf?md5=19b0bef2065eb527c5eff1dd692bfb29
  accessed_at: '2026-12-14T02:57:05.368446Z'
  support: supports
  summary: All seven original image-only PDF pages visually inspected. Blank text
    extraction is not evidence of absent content. No OCR reconstruction or editing
    performed.
  snapshot_sha256: 966d689bbc8fecbbe13f02e7e411c37c10dd8ae5a1a520e7a32b378854cf84e8
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1126/sciadv.aee9856
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/PMC13262609.1.xml?md5=3be5bdc4900b327440fdb46dfaae213f
  accessed_at: '2026-12-14T02:57:05.370541Z'
  support: supports
  summary: Native identifiers, title, license, scientific abstract, complete Introduction,
    all four Results subsections and embedded main figure captions, Discussion, all
    Methods subsections, statistics, availability, funding and competing-interest
    text were read. Reference-list entries were not independently retrieved. This
    assessment covers native JATS and its faithful extraction. Original PDF pixels,
    supplemental Figures S1-S10, Tables S1-S3, raw measurements and custom image-analysis
    code remain unread; exact strain and plasmid provenance is not yet assigned.
  snapshot_sha256: 102ae6529db15cb7c73ac1d52615f88abcd34e897b7d496678d11c1cc9580b1b
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1126/sciadv.aee9856
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/PMC13262609.1.pdf?md5=7e936e2326a0cc3312fce213c4af0ca4
  accessed_at: '2026-12-14T02:57:05.384269Z'
  support: supports
  summary: Original publisher PDF pages 1,2,4,5,7,8 visually inspected, covering cover/identity
    and all main Figures 1-5 with captions. Complete main scientific text was read
    in native JATS; the other six original PDF pages were rendered but not visually
    inspected.
  snapshot_sha256: 9f94b6fd7417865005abea6295cfdeb135be98fab586247fde839902466ccf97
- evidence_id: source-7
  kind: primary_source
  reference: source:erph-chen2026:supplementary-materials
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/sciadv.aee9856_sm.pdf?md5=2bb292a8a9e616293db45551e680a8cd
  accessed_at: '2026-12-14T02:57:05.536106Z'
  support: supports
  summary: All original supplemental Figures S1-S10 visually inspected on pages 2,4,6,8,10,12,14,16,18,20.
    All corresponding captions and table legends on pages 1-21 were read in faithful
    extracted text. Other page pixels, the reference-list sources and raw measurements
    were not independently inspected.
  snapshot_sha256: 1e2c20002029cc6713aaf255425b99812c36efdd14468d87177d02a4d8433304
- evidence_id: source-8
  kind: primary_source
  reference: source:erph-chen2026:tables-s1-s3
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13262609.1/sciadv.aee9856_tables_s1_to_s3.zip?md5=eda0bc1f5ff8086d3cc67fe5ca306151
  accessed_at: '2026-12-14T02:57:05.538253Z'
  support: supports
  summary: Original archive integrity, all three embedded-file identities, internal
    labels, all 87 strain rows and all Word text paragraphs were read. For the lipid
    workbooks, sheet names, group headers, merged ranges and the first twenty populated
    cells per sheet were inspected; all cells were preserved in a read-only extraction
    but not all scientifically reviewed.
  snapshot_sha256: dae0845e6ac937bb4f7bf543cb26b51c4e3eeff8f85556ea849017017063c1c5
- evidence_id: source-9
  kind: database
  reference: source:uniprot:Q99325-json
  locator: https://rest.uniprot.org/uniprotkb/Q99325.json
  accessed_at: '2026-12-14T02:57:05.539420Z'
  support: context_only
  summary: Native identity, audit/version, sequence/checksum, protein existence, functional
    comments, relevant features, citation identifiers/titles and GO/InterPro/PDB/proteome
    links inspected. Referenced articles and PDB coordinates were not independently
    inspected through this entry.
  snapshot_sha256: bd355f0fd0c9d0f36053e2d4a70e88a298c7e36aa06cf8a5351052a8dd7835d4
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR062649-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR062649/
  accessed_at: '2026-12-14T02:57:05.540295Z'
  support: context_only
  summary: 'Complete native entry metadata read: identity, type, hierarchy, member
    database, description and checked/LLM flags, counters and empty literature field.
    Member alignments and structures not inspected.'
  snapshot_sha256: f446d69babba9bc0209dfd5c14a7eacb785dd373790064f8e69fe4dc2f02a2eb
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0061709-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0061709
  accessed_at: '2026-12-14T02:57:05.541383Z'
  support: context_only
  summary: Native OLS identifier, active status, label, definition, namespace, synonyms,
    alternateIDs, xrefs and definition citations read. Linked papers/hierarchy endpoints
    were not independently followed as experimental evidence.
  snapshot_sha256: a889ee42964a6340a1ae7d173ffed408ccde8c6da24b111ca8bb1a699533e502
- evidence_id: source-12
  kind: database
  reference: source:ols:GO0090158-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0090158
  accessed_at: '2026-12-14T02:57:05.542879Z'
  support: context_only
  summary: Native OLS identifier, active status, label, definition, namespace, synonyms,
    alternateIDs, xrefs and definition citations read. Linked papers/hierarchy endpoints
    were not independently followed as experimental evidence.
  snapshot_sha256: 1d43752b070279f0ab136edb815ea5eefc9ce5278caa09b24b8aa0bbf8348a4d
- evidence_id: source-13
  kind: database
  reference: source:ols:GO0097753-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0097753
  accessed_at: '2026-12-14T02:57:05.544293Z'
  support: context_only
  summary: Native OLS identifier, active status, label, definition, namespace, synonyms,
    alternateIDs, xrefs and definition citations read. Linked papers/hierarchy endpoints
    were not independently followed as experimental evidence.
  snapshot_sha256: f047791b63a0b866cc8c5d6bf316167399267d7c9262c0a4c3008a1860faf4ce
- evidence_id: source-14
  kind: database
  reference: source:uniprot:taxonomy-4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json
  accessed_at: '2026-12-14T02:57:05.545270Z'
  support: context_only
  summary: Previously inspected native taxonomy JSON reused with current hash/receipt
    and active species-identity checks. Other fields retain their earlier inspection
    scope. Supplies species identity only, not phenotype, exact stock authentication
    or a natural-isolate claim.
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
assessments:
- assessment_id: identity
  area: identity
  topic: A macro route within a route-inclusive phenotype
  outcome: supported
  summary: The unchanged microbial phenotype includes selective ER degradation through
    broader routes. GO:0061709 denotes autophagosome-mediated reticulophagy and is
    a process node rather than an exact trait synonym. The graph contributes a representative
    yeast branch without making Atg40 universal across micro-ER-phagy or all taxa.
    Older definition-source inspection remains historical.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - source-1
  - source-5
  - source-11
- assessment_id: remodeling
  area: graph
  topic: Atg40 contributes to membrane bending; edge 0
  outcome: supported
  summary: Cysteine topology, overexpression morphology rescue and Atg8-associated
    local deformation support a positive protein-to-process contribution. Figure 1b
    uses a quadruple deletion despite abbreviated prose. Atg40 loss alone does not
    alter gross ER morphology; detergent dimers, engineered Atg8 tetramers and short
    peptide structures do not establish exact native oligomerization or direct scission.
    RO:0004032 captures a positive contribution without asserting isolated physical
    sufficiency.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-13
- assessment_id: cargo-coupling
  area: graph
  topic: Deformation contributes within selective turnover; edge 1
  outcome: supported
  summary: The 2020 TMD/reticulon chimeras, ER-lumen FRAP and Sec63 reporter assays
    integrate into a conditional deformation-to-turnover interpretation. The 2026
    study shows that Atg40 delivery and crosslinked assemblies persist despite impaired
    cargo capture. Its Rtn1 fusion does not restore independent cargo processing under
    two promoters, differing from 2020 Figure 2c. Exact constructs, tags, backgrounds
    and assay conditions differ; this is retained rather than reconciled by assumption.
    Temperature rescue and lipid ratios do not independently establish bending mechanics.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - source-2
  - source-3
  - source-5
  - source-6
  - source-7
  - source-8
- assessment_id: phenotype
  area: graph
  topic: Reporter turnover supports a bounded phenotype bridge; edge 2
  outcome: supported
  summary: Sec63 and Rtn1 processing, vacuolar fluorescence and genetic comparisons
    support selective ER turnover within a functioning autophagic system. Residual
    mutant activity prevents complete-absence claims. Receptor turnover, ypt7-blocked
    puncta and membrane morphology alone are insufficient; complete ER mass balance
    and all cargo species are not measured. The terminal edge is scoped to the macro
    route.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - source-1
  - source-2
  - source-6
  - source-7
- assessment_id: laboratory-example
  area: evidence
  topic: A qualified SFNY reporter example
  outcome: supported
  summary: Internal strain Table S1 lists SFNY3651 Sec63-GFP and SFNY3655 Rtn1-GFP
    controls with explicit auxotrophies. Figure 1 and S1/S2 support a laboratory reporter
    phenotype after 16 h rapamycin in glucose synthetic medium at 30 C; Methods give
    200-400 ng/ml rather than one unique panel concentration. The species-taxonomy
    response establishes naming only. Natural-isolate prevalence and identity with
    the S288c reference stock are not asserted.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - source-8
  - source-14
- assessment_id: grounding
  area: grounding
  topic: One native reference and separate process identities
  outcome: supported
  summary: Q99325 entry 143/sequence 1 is a reviewed 256-residue S288c reference,
    taxon 559292 and proteome UP000002311. The live focused audit passes. The primary
    Y242A/M245A construct qualifies a registry partner-label discrepancy. IPR062649
    is used for whole-family identity, without adopting unchecked functional claims.
    GO:0097753 bending differs from broader GO:0090158 organization and from the narrower
    macroautophagic GO:0061709 process.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - source-9
  - source-10
  - source-13
  - source-12
  - source-11
- assessment_id: source-fidelity
  area: evidence
  topic: Original panels, tables and reporting differences remain bounded
  outcome: supported
  summary: Original microbial main and supplemental figures were inspected in both
    studies. All relevant 2020 strain/plasmid rows and all 87 original 2026 strain
    rows were read. Archive filenames differ from internal table numbers; native originals
    remain unchanged. Full lipid matrices were extracted but not scientifically reanalyzed.
    The 2020 reporting summary reports its own replication and blinding rationale,
    not independent sign-off. Missing-font diagnostics, construct order, panel labels,
    peptide lengths, medium and statistical-reporting differences remain explicit.
  target_ids:
  - traitmech:000642
  evidence_ids:
  - source-2
  - source-3
  - source-4
  - source-6
  - source-7
  - source-8
- assessment_id: provenance
  area: provenance
  topic: Verified source integrity and exact-source validation
  outcome: supported
  summary: 'Fourteen objects represent two primary studies plus protein/family/ontology
    and reused species identity. Seven new excerpts verify; three legacy citations
    remain historical. Actual library counts are {''pending'': 13, ''shared'': 1};
    pending is not shared. The corrected 2020 fusion-rescue locator is retained explicitly.
    Guarded writing, both histories, maintained regeneration, scoped product checks
    and exact-source full QC passed. This is author self-review with PROPOSED status
    retained.'
  target_ids:
  - traitmech:000642
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-14
findings: []
actions: []
links:
- research/er_phagy-causal-sources-2026-12-14.json
- research/er_phagy-causal-research-2026-12-14.md
- history/records/er_phagy/2026-12-14T031607Z-codex-d060d5.yaml
limitations:
- One representative Atg40-associated macro-ER-phagy branch is covered. The route-inclusive
  phenotype definition, definition source, parent, identifier and PROPOSED status
  remain unchanged. Three older evidence entries retain historical text and were not
  freshly source-verified.
- The complete 2020 main text/Methods, original yeast Figures 1-5 and model 7, supplemental
  yeast Figures 1-6/11, all strain/plasmid rows, peptide/crystallography tables and
  all seven reporting-summary pages were inspected. Mammalian figure pixels, the original
  source-data archive, movie, primer table and analysis scripts remain outside this
  inspection. Supplemental page 7 retains Poppler missing-font diagnostics; readable
  panels were inspected without claiming perfect rendering.
- Atg40 topology and overexpression rescue support a reticulon-like contribution,
  not a requirement for all ER morphology. The original Figure 1b includes four deletions
  where prose names three. Short Atg40 peptide/Atg8 K26P crystals, detergent SEC-MALS,
  artificial Atg8 tetramers and atg4/ypt7 perturbations differ from native whole-cell
  pathways. Direct Atg40 scission and exact membrane oligomer stoichiometry remain
  unresolved.
- The membrane-bending-to-turnover edge integrates genetic, chimera and reporter results.
  It is not isolated physical reconstitution or whole-pathway sufficiency. The 2020
  reticulon-fusion rescue is Figure 2c, corrected from one private assessment locator
  that said 2b; the frozen assessment is retained and its correction is explicit.
- The 2026 complete main text/Methods, original main Figures 1-5 and supplemental
  Figures S1-S10 were inspected. Neutral-lipid depletion and lst1 deletion separate
  Atg40 turnover from independent cargo processing. Mutant cleavage and fluorescence
  often remain nonzero. Atg40/Atg8 puncta and crosslinking are distinct from cargo
  capture; GFP processing is not complete ER mass balance.
- The 2020 Rtn1-40C rescue and 2026 Rtn1-Atg40Ct failure to restore Sec63/Lst1 reporter
  processing differ across constructs, tags, backgrounds, promoters and assay conditions.
  No head-to-head reconciliation was performed. Both studies constrain claims of universal
  fusion-protein sufficiency.
- 'The 2026 native archive filenames are cyclically mismatched: table_s3.docx contains
  internal strain Table S1, table_s1.xlsx contains internal ER-lipid Table S2, and
  table_s2.xlsx contains internal whole-cell Table S3. All 87 strain rows were read.
  For the lipid workbooks, headers, sheet names, merged ranges and initial populated
  cells were inspected; the complete stored matrices were extracted but not scientifically
  reanalyzed. Native ZIP/XML reading does not imply rendering, spreadsheet recalculation,
  Word layout verification or sequence authentication.'
- The qualified SFNY3651 Sec63-GFP and supporting SFNY3655 Rtn1-GFP examples are auxotrophic
  laboratory reporter strains tested after 16 h of rapamycin in glucose synthetic
  medium at 30 C. The Methods give 200-400 ng/ml rather than one uniquely assigned
  concentration for every panel. Species taxonomy is identity support only, not phenotype
  evidence or equivalence to S288c.
- Q99325 is a reviewed 256-residue S288c reference, entry 143/sequence 1, taxon 559292
  and proteome UP000002311. Primary Y242A/M245A constructs take precedence over an
  apparent registry M245/A245 self-reference. IPR062649 supplies whole-family identity;
  its unchecked functional description is not mechanism evidence. GO0097753 identifies
  bending, while GO0061709 specifies an autophagosome route narrower than the phenotype.
  GO0090158 was inspected as broader organization context and is not substituted for
  bending.
- ER versus whole-cell lipid preparations, 0/3/6 versus 16 h endpoints, 20 versus
  30 C rescue and receptor-versus-Sec61 FRAP remain distinct. Membrane bendability
  and negatively curved cargo-entry geometry are proposed from correlations and prior
  modeling, not measured here. Temperature rescue is not selective manipulation of
  PE:PC. Statistical-method, medium, panel-label, peptide-length and construct-order
  differences remain source-qualified.
- 'Fourteen original objects include eight representations/supplements of two primary
  studies, five protein/family/ontology responses and one reused species-taxonomy
  response. Duplicate representations are not independent studies. Seven new excerpt
  occurrences were verified: 22 words from the 2020 study and nine from the 2026 study.
  Actual publication receipts distinguish shared objects from durable local imports
  with pending publication.'
- Bounded web discovery, cached source reuse and retained CBORG budget failures do
  not establish exhaustive literature or correction/retraction clearance. No paid
  research, author contact, independent scientific sign-off, PR or merge is claimed.
tags:
- microbiology
- yeast
- ER-phagy
- Atg40
- primary-evidence
```
