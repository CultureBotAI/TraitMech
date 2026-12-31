# Pinocytosis: IqgC regulation of microbial fluid uptake

- Review: 20261214T085518Z-pinocytosis-iqgc-fluid-uptake
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-14T07:23:33Z
- Finished UTC: 2026-12-14T08:55:18Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Assess distinct IqgC biochemical and cellular claims while preserving the broader fluid-uptake phenotype and historical Neff example.

## Scope And Provenance

Whole record and every four-node/three-edge graph element, one protein reference, two qualified canonical examples, eight new and three retained excerpts, discussions, history and products assessed.

Selection: One whole microbial phenotype record; no node or edge sampling.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6be1708e8a30449eed2863c10977baa1a0ff1def.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000635 | data/traits/physiology/pinocytosis.yaml | maintained | pinocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000635 | Maintained validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000635 | Full QC passed at the exact source commit. |
| committed-inputs | passed | True | traitmech:000635 | Public review inputs match committed blobs. |
| derived-products | passed | True | traitmech:000635 | Rendered graph and search entry agree; unrelated protein uses, mappings and ontology lock are preserved; exactness changes are target-only. |
| source-integrity | passed | True | traitmech:000635 | Fourteen native objects, actual publication receipts, eight new and three retained excerpts verified with representation limits. |
| candidate-science | passed | True | traitmech:000635 | Closed schema, graph structure, predicate semantics, snippets, grounding, anchors and corpus compatibility passed. |
| focused-uniprot | passed | True | traitmech:000635 | One unreviewed IqgC reference with verified native proteome membership passed the live audit with explicit historical construct limits. |

## Scientific And Domain Assessments

### Fluid-internalization phenotype and its narrower process

identity: supported. Targets: traitmech:000635.

The unchanged broad phenotype includes ruffle-mediated fluid uptake but does not require IqgC, NF1, a particular vesicle size, nutritional sufficiency or a universal uptake rate. GO:0044351 represents macropinocytosis within GO:0006907; it is not an exact phenotype mapping. Legacy Acanthamoeba evidence supports fluid internalization with its original assay and access limits.

### IqgC enables GAP activity; edge 0

graph: supported. Targets: traitmech:000635.

The 2019 and 2024 original main figures support stimulation of RasG GTP consumption by recombinant IqgC. Both use coupled residual-GTP endpoints with background, immobilization and substrate controls, not steady-state kinetics. The broad active GO function is qualified by the assayed RasG substrate. Rab5A association without stimulation is not Rab5A GAP activity, and excess-Rab5A interference is not established physiological competition.

### Whole IqgC contributes negatively to uptake; edge 1

graph: supported. Targets: traitmech:000635.

Loss/overexpression in AX2 and loss/re-expression in DdB support a negative protein contribution to macropinocytosis. The strains have different NF1 backgrounds, and rescue dosage is not endogenous. R205A also loses binding/recruitment, so the graph keeps biochemical and cellular edges separate and asserts no GAP-activity-to-uptake relation. Residual uptake, unchanged cup frequency and nonsignificant selected comparisons are retained. NF1 background literature does not supply a direct RasG-specific biochemical result.

### Macropinocytosis realizes the broader phenotype; edge 2

graph: supported. Targets: traitmech:000635.

Dextran uptake, cup-closure imaging and separate dye-release controls support conditional vesicular fluid internalization. Relative fluorescence, cup-axis length, event frequency and retention differ; none establishes a universal absolute fluid-volume flux. The DdB example is qualified by adaptation, medium, tracer and sampling conditions. The protein inhibitor reference is not itself substituted for a positive canonical assay example.

### Whole protein, active function and reference sequence

grounding: supported. Targets: traitmech:000635.

Q54I64 is an unreviewed 817-residue DDB_G0288977/iqgC AX4 genome reference, entry 107/sequence 1, with native UP000002195 membership and retained preliminary-sequence/predicted-status cautions. Focused live audit passes. It is distinct from AX2/DdB constructs. Checked domain links are not accepted as exact whole-IqgC family identity, so the protein remains reviewed label-only. GO:0005099 is an alternate ID under active GO:0005096. Reviewed P15064 is contextual RasG identity only.

### Assays, cell backgrounds and uninspected material

evidence: supported. Targets: traitmech:000635.

All 2019 main pages and all five 2024 figures were visually inspected; explicit 2024 page limits and unread SI remain. Vesicles are not independent cultures; two null-clone growth comparisons do not replicate every uptake assay. Relative accumulation, dye release, growth, cup geometry and reporter lifetimes are distinct. Lipid-strip context, residual PIP3, Rab5A construct truncation, assay luminescence and overexpression/knockout asymmetry constrain proposed alternatives. No raw-data reanalysis or exact stock sequence authentication is claimed.

### Preserved Neff example and unresolved taxonomy

evidence: supported. Targets: traitmech:000635.

Current native abstracts verify all three retained quotes. The 1972 paper supports Neff fluid uptake; the 1976 study supports condition dependence without identifying a protein. The 2024 taxonomy abstract transfers Neff to A. terricola, while UniProt retains strain 1257118 under A. castellanii. This is not a fresh NCBI authority check or proof of the 1972 stock identity. Preserve the old canonical example and open taxonomy/native-Acanthamoeba questions.

### Native evidence, actual receipts and reproducible checks

provenance: supported. Targets: traitmech:000635.

Fourteen original objects represent six primary studies and seven registry responses. Eight new and three retained excerpts verify literally. Actual publication counts are {'pending': 13, 'shared': 1}; pending is not shared. Empty supplement responses and failed requests are not accepted evidence or absence claims. Guarded writing, both histories, maintained regeneration, target-scoped products and exact-source full QC pass. This is author self-review and PROPOSED status remains.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.7554/elife.04940; https://pmc-oa-opendata.s3.amazonaws.com/PMC4374526.1/PMC4374526.1.xml?md5=4976e7c9eed80c7a9f51928074421e07 | supports | Complete scientific Abstract, Introduction, seven Results sections, Discussion, thirteen Methods subsections, all eight main/eighteen supplemental figure captions, two complete tables and back-matter source descriptions read from original JATS. The eLife digest is not scientific evidence. Original PDF pixels, separate supplement images, code/data files, genomic reads, exact sequences and peer-review subarticles are not assessed in this text canary. |
| source-2 | doi:10.7554/elife.04940; https://pmc-oa-opendata.s3.amazonaws.com/PMC4374526.1/PMC4374526.1.pdf?md5=0b4a6fbe9039161b52ecc0cd085ead79 | supports | Original 25-page PDF acquired and extracted; sixteen pages 1, 3–14, 16, 18–19 visually inspected, covering all eight main figures, both full tables and selected assay/construct Methods. Complete scientific main text and all supplemental captions were read separately in native JATS. Other PDF pages, separate supplemental image pixels, source-code/spreadsheet files, genomic reads, exact stock sequences and peer-review subarticles are not visually assessed here. |
| source-3 | doi:10.1073/pnas.1810268116; https://fulir.irb.hr/5032/1/Marinovic%20et%20al.%202019..pdf | supports | Original author-deposited published ten-page PDF: complete main scientific text, all nine main figures and legends, Methods access statement and references read; all ten pages visually inspected. Main Methods refer to SI Appendix. Separate SI Appendix, its seven figures and Table S1, Dataset S1, nine movies and PRIDE raw data have not been acquired or read at this assessment. Selected main captions provide limited assay methods; no complete Methods or raw-data validation is claimed. |
| source-4 | doi:10.1098/rsob.230372; https://fulir.irb.hr/11473/1/rsob.230372.pdf | supports | Original published 17-page PDF from FULIR: all main scientific text on pages 1–15, all five main figures/captions, complete sections 4.1–4.10 Methods and backmatter on page 15 read. Ten original pages 1,2,3,5,6,7,9,13,14,15 visually inspected. Remaining original pages and reference-list continuation on pages 16–17 were not visually assessed. Separate supplementary figures, oligonucleotide Table S1, 21 movies, raw measurements and stock sequences remain uninspected here. Figshare lists supplementary item 24982959 version 3, 28 November 2024; native supplement acquisition is separate. |
| source-5 | source:uniprot:Q54I64-json; https://rest.uniprot.org/uniprotkb/Q54I64.json | context_only | Native primary accession, review status, organism, gene/locus mapping, entry and sequence versions, sequence checksum, selected comments/features and cross-references read. Q54I64 GO evidence and P15064 selected functional annotations inspected; not every P15064 annotation or linked publication was reviewed. |
| source-6 | source:uniprot:P15064-json; https://rest.uniprot.org/uniprotkb/P15064.json | context_only | Native primary accession, review status, organism, gene/locus mapping, entry and sequence versions, sequence checksum, selected comments/features and cross-references read. Q54I64 GO evidence and P15064 selected functional annotations inspected; not every P15064 annotation or linked publication was reviewed. |
| source-7 | source:ols:GO0005096-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0005096 | context_only | Native OLS active identity, definition, namespace, synonyms and alternate IDs read and compared with pinned GO. Linked endpoints and cited literature not separately acquired. |
| source-8 | source:ols:GO0044351-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0044351 | context_only | Native OLS active identity, definition, namespace, synonyms and alternate IDs read and compared with pinned GO. Linked endpoints and cited literature not separately acquired. |
| source-9 | source:ols:GO0006907-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0006907 | context_only | Native OLS active identity, definition, namespace, synonyms and alternate IDs read and compared with pinned GO. Linked endpoints and cited literature not separately acquired. |
| source-10 | source:uniprot-taxonomy:44689-json; https://rest.uniprot.org/taxonomy/44689.json | context_only | Native UniProt taxonomy active identity, rank, parent, names and strain list read. This is not a fresh NCBI EFetch authority check or a stock authentication. |
| source-11 | source:uniprot-taxonomy:1257118-json; https://rest.uniprot.org/taxonomy/1257118.json | context_only | Native UniProt taxonomy active identity, rank, parent, names and strain list read. This is not a fresh NCBI EFetch authority check or a stock authentication. |
| source-12 | doi:10.1083/jcb.53.3.681; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=5028259&amp;retmode=xml | supports | Current native identifiers, title and complete scientific abstract read; retained quote verified literally. No full text, original figures, stock sequences or phylogenetic data reacquired. Historical record inspection notes retain their original dates/scope. |
| source-13 | doi:10.1099/00221287-92-2-246; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=1255130&amp;retmode=xml | supports | Current native identifiers, title and complete scientific abstract read; retained quote verified literally. No full text, original figures, stock sequences or phylogenetic data reacquired. Historical record inspection notes retain their original dates/scope. |
| source-14 | doi:10.1016/j.ejop.2024.126091; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=38772052&amp;retmode=xml | supports | Current native identifiers, title and complete scientific abstract read; retained quote verified literally. No full text, original figures, stock sequences or phylogenetic data reacquired. Historical record inspection notes retain their original dates/scope. |

## Limits And Additional Notes

- This is a representative microbial fluid-uptake branch. IqgC biochemical activity and its cellular negative contribution are separate outgoing edges. There is no activity-to-uptake edge assigning exclusive catalytic mediation: R205A also impairs RasG binding and recruitment. Other machinery, routes and scaffolding functions remain possible. Macropinocytosis is a narrower biological process, not an exact mapping to the broad phenotype. Definition, definition source, hierarchy, identifier, PROPOSED status and earlier history remain unchanged.
- Marinovic 2019: all ten original main-paper PDF pages, nine figures/captions and main scientific text were inspected. Detailed methods are delegated to unread SI. Proteomics and lysate binding differ from purified-protein catalysis; pull-downs preferentially recover inactive RasG in some assays, whereas live complementation favors WT/Q61L. A two-hour residual-GTP/luciferase endpoint supports stimulation of immobilized GST-RasG and human H-Ras, with IqgC background and Q61L controls; it is not a kinetic constant or universal specificity test. AX2 is NF1-defective. Relative dextran uptake changes, cup-axis differences and unchanged cup frequency are distinct. WT-versus-overexpression cup size is nonsignificant, all cells retain uptake, and sampled vesicles are not independent cultures. The reported timing aggregate measures peak separation, not simply disappearance. Raw data, PXD006311, separate SI and nine movies remain uninspected.
- Putar 2024: main scientific text on pages 1–15, all five main figures/captions and complete Methods 4.1–4.10 were read. Ten original pages 1,2,3,5,6,7,9,13,14,15 were visually inspected; other page pixels and reference continuation on 16–17 were not. The study partly shares authors with the 2019 paper and is not independent taxon replication. DdB is a supplied laboratory NF1-positive stock. Two null clones were compared for growth, not every assay. Re-expression is extrachromosomal and undershoots WT cup size; it is not endogenous-dose restoration. DdB maintenance uses bacteria at 22 C; its separate liquid-growth assay uses glucose-free HL5 with maltose and FBS. Uptake Methods specify 24 h adaptation to HL5 plus FBS without restating glucose replacement. These conditions are kept separate, correcting ambiguous earlier canary wording. Relative dextran normalization, Methods/caption replicate discrepancy and vesicle-level size samples remain explicit. Similar dye release constrains retention alternatives but does not directly measure absolute fluid volume.
- Putar biochemical and imaging branches remain distinct. Lipid strips using lysates and purified protein disagree and are not native-membrane affinity constants. PI3K mutants retain residual PIP3, and plasmanylinositol chemistry is qualified. Recombinant Rab5A omits its last three codons. Rab5A binding does not stimulate its GTPase activity; apparent inhibition has assay-background confounding. Large excess Rab5A Q68L inhibits IqgC-dependent RasG consumption in vitro, with different H-Ras behavior. Rab5A overexpression shortens IqgC residence, but knockout does not prolong it; separately sampled WT Ras/IqgC residence differences are nonsignificant. The paper explicitly leaves physiological competition, retention, release and maturation unresolved. RapA in-preparation data, separate supplemental figures/table and 21 movies are not asserted evidence.
- Bloomfield 2015 supplies separately assessed NF1 background, not a direct RasG-specific biochemical result. Complete native main scientific text, seven Results sections, thirteen Methods sections, eight main and eighteen supplement captions and two tables were read. Sixteen original PDF pages 1,3–14,16,18–19 were visually inspected; separate supplement pixels, spreadsheet source data, code and raw reads were not. Gene deletions and active/inactive NF1 constructs differ from exact catalytic specificity; local Ras-reporter patches differ from bulk pulldowns. Relative dextran uptake, major-axis lengths, membrane-label uptake, proteolysis and particle ingestion are distinct endpoints. Technical cells/events are not independent cultures. Stock genealogy, deletion boundaries and original caption/method discrepancies remain in source findings. NF1 does not become an additional asserted protein node.
- Native Q54I64 is unreviewed, 817 residues, entry 107/sequence 1, locus DDB_G0288977 and proteome UP000002195. The preliminary-genome caution and predicted protein-existence label remain despite experimental GO annotations. It is a genome reference associated with AX4, not an authenticated AX2/DdB construct. Whole IqgC remains reviewed label-only because checked domain links are not accepted as an exact family anchor. Reviewed P15064 RasG is contextual identity evidence, not another graph node. GO:0005096 is active; RasGAP GO:0005099 is an alternate ID. GO:0044351 is the process nested under pinocytosis GO:0006907, not a universal vesicle-size threshold. Registry metadata is not independent functional replication.
- Bowers 1972, the 1976 Acanthamoeba study and the 2024 Neff taxonomy paper were reacquired as native PubMed abstracts only. All three retained quotes verify literally. Historical full-text/figure-access and NCBI-check notes remain historical, not freshly revalidated. Neff remains a qualified canonical strain example and its taxonomy issue stays open. Current UniProt taxonomy retains A. castellanii/ATCC 30010 wording, whereas the 2024 paper transfers Neff to A. terricola; this does not authenticate the 1972 stock or justify renaming from a different issuing authority. Taxonomy is not a new fluid-uptake experiment.
- Fourteen native objects represent six primary studies and seven registry responses; duplicate NF1 XML/PDF representations are not independent studies. Eight new excerpts total ten words from Marinovic and ten from Putar. Three retained excerpts include the Neff taxonomy discussion. Selected originals and actual local record/receipt hashes are verified. Pending publication is not shared; failed catalog get does not establish remote absence. Taxonomy request metadata uses the library-approved id parameter after dry-run validation rejected taxon_id, without changing native response bytes.
- The 2019 supplement attempts returned 404, 403 and an archive timeout. The 2024 version-3 Figshare download returned HTTP 202 with zero bytes and was never accepted as a PDF. Browser challenges and access failures do not demonstrate absence of evidence. Bounded web discovery and retained CBORG budget failures do not establish exhaustive literature or notice clearance. No paid research, author contact, independent scientific sign-off, PR or merge is claimed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T085518Z-pinocytosis-iqgc-fluid-uptake
kind: record
repository: culturebotai/TraitMech
title: 'Pinocytosis: IqgC regulation of microbial fluid uptake'
started_at: '2026-12-14T07:23:33Z'
finished_at: '2026-12-14T08:55:18Z'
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
summary: Assess distinct IqgC biochemical and cellular claims while preserving the
  broader fluid-uptake phenotype and historical Neff example.
source:
  git_revision: 6be1708e8a30449eed2863c10977baa1a0ff1def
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
    sha256: 047027dc525d6d3ec4fc4002ae68aef284d10fbd50630e7b6fa32771e77fbce5
    role: context
  - path: app/dashboard/priority.json
    sha256: aa40f61b125c1151b842aa1019a08ed23353ff6204182ed0fbef5b81289c94ef
    role: context
  - path: app/discussions/data.js
    sha256: 6e5448b263bb841566c94433b96bcdb107b6d1e5953fa0a146ab39c8ef44c333
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/macropinocytosis.yaml
    sha256: a9d9b732bab38a666d99d50f50b7bc5056af17c0393d33d35636b1e1a7c753fa
    role: context
  - path: data/traits/physiology/pinocytosis.yaml
    sha256: 9c69583cb028a1837fe3a60ccbc1c0266910466e0b34e64654d287efe409bbc7
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: c49364d74b1d29bfeae56db5f6ab9f6640b9c06a79b6f081d74315fb59bf2d30
    role: context
  - path: docs/record-review-profile.md
    sha256: cac714488cad03263ca3847737d5f70d174d40b5be677a09e0c1d9c814d9bc6a
    role: context
  - path: docs/record-reviews.md
    sha256: 452a19ab688276747b7c4308523a14d4d99c1c39ef6909ae8a90b85b7a9b3e9b
    role: context
  - path: history/records/pinocytosis/2026-12-14T083416Z-codex-6935db.yaml
    sha256: b3d9f069c6f3bac16d366bf56f5f18b04bd074b0ee6bf60bc634f9bb11ffa887
    role: context
  - path: pages/browse.html
    sha256: 6a3696210be0a67171b112532395502642c04c904f31082dec9bb9b3b926cb28
    role: context
  - path: pages/category/physiology.html
    sha256: 20790e7502f3a5e75c3d4cc413ead21c94b302f5238b4702c6c5c79ee2dc6a0b
    role: context
  - path: pages/data/traits.json
    sha256: 8f913baedff3bc416b693a16354fac84c07857e38f09a26c2871bcd5b1b7ceab
    role: context
  - path: pages/traits/physiology/pinocytosis.html
    sha256: a58811b8c8e5011a6896477eb653603c60a5d0c63669f5b7fce93260a53ac807
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 553a89846e45275ad97fa2852c8e0257482120271ff92bde5cb6779bc6808f2e
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 5416c1b3888c7d7c25aa05a7f560b1b9d6693d1d97dd7f026c1d66968e79d877
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a052f2066585bd71a2def8f318684de4122e0388355674cd0d80a4cb73098418
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: c57443661d5f41bf53968d288c48d8a7154163fb14a75fe1bd2ab679ce3c523d
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 98b9a3552a94e1f2d3c4de444650427b7cd79040dcc21b465e0e91e11ae8a129
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 7d1e926e4e018fa0c548f3981ba63cc6fd652229aa232298aaf07ba38463c7fe
    role: context
  - path: research/pinocytosis-causal-research-2026-12-14.md
    sha256: 194e21777a12c884b0e5995d96b4fbb90bf73de243cec1b3128e3d896aff1d74
    role: context
  - path: research/pinocytosis-causal-sources-2026-12-14.json
    sha256: 7e73564174919e21a9da1c57b03a44e9b1e5760cdddc63e257c4a08f4d5b8669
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
- target_id: traitmech:000635
  path: data/traits/physiology/pinocytosis.yaml
  label: pinocytosis
  kind: maintained
  ownership_note: Authorized microbial graph curation with preserved identity and
    guarded provenance.
scope:
  description: Whole record and every four-node/three-edge graph element, one protein
    reference, two qualified canonical examples, eight new and three retained excerpts,
    discussions, history and products assessed.
  selection: One whole microbial phenotype record; no node or edge sampling.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000635
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and unchanged.
  - target: Historical full-text claims
    reason: Older Acanthamoeba and taxonomy sources were reacquired as abstracts only;
      historical full-text and authority-check notes retain their original scope.
  - target: Separate supplements and raw data
    reason: IqgC supplementary requests failed or returned empty content. Separate
      NF1 supplement pixels, source data/code, movies, raw measurements and exact
      stock sequences were not inspected. Main-PDF visual page limits remain explicit.
  - target: Other mechanisms
    reason: Exclusive catalytic mediation, resolved Rab5A physiology, native Acanthamoeba
      dependencies, all microbial uptake routes and natural prevalence remain outside
      this representative branch.
  - target: Comprehensive surveillance
    reason: Bounded web discovery and retained CBORG budget failures do not establish
      exhaustive literature or notice clearance.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained validation or regeneration completed successfully.
  target_ids:
  - traitmech:000635
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the exact source commit.
  target_ids:
  - traitmech:000635
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public review inputs match committed blobs.
  target_ids:
  - traitmech:000635
  command: uv run --offline python .temp/causal-20261210/inspect_pinoph_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Rendered graph and search entry agree; unrelated protein uses, mappings
    and ontology lock are preserved; exactness changes are target-only.
  target_ids:
  - traitmech:000635
  command: uv run --offline python .temp/causal-20261210/verify_pinoph_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: Fourteen native objects, actual publication receipts, eight new and three
    retained excerpts verified with representation limits.
  target_ids:
  - traitmech:000635
  command: uv run --offline python .temp/causal-20261210/verify_pinoph_sources.py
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
  - traitmech:000635
  command: uv run --offline python .temp/causal-20261210/check_pinoph_candidate.py
    check --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: One unreviewed IqgC reference with verified native proteome membership
    passed the live audit with explicit historical construct limits.
  target_ids:
  - traitmech:000635
  command: uv run --offline python .temp/causal-20261210/run_pinoph_protein_check.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.7554/elife.04940
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4374526.1/PMC4374526.1.xml?md5=4976e7c9eed80c7a9f51928074421e07
  accessed_at: '2026-12-14T08:33:04.288836Z'
  support: supports
  summary: Complete scientific Abstract, Introduction, seven Results sections, Discussion,
    thirteen Methods subsections, all eight main/eighteen supplemental figure captions,
    two complete tables and back-matter source descriptions read from original JATS.
    The eLife digest is not scientific evidence. Original PDF pixels, separate supplement
    images, code/data files, genomic reads, exact sequences and peer-review subarticles
    are not assessed in this text canary.
  snapshot_sha256: 1ebe81dcc6cf61cf1020e779e8193f5fb9fc08d638026fac6506627c2068041c
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.7554/elife.04940
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4374526.1/PMC4374526.1.pdf?md5=0b4a6fbe9039161b52ecc0cd085ead79
  accessed_at: '2026-12-14T08:33:04.315857Z'
  support: supports
  summary: Original 25-page PDF acquired and extracted; sixteen pages 1, 3–14, 16,
    18–19 visually inspected, covering all eight main figures, both full tables and
    selected assay/construct Methods. Complete scientific main text and all supplemental
    captions were read separately in native JATS. Other PDF pages, separate supplemental
    image pixels, source-code/spreadsheet files, genomic reads, exact stock sequences
    and peer-review subarticles are not visually assessed here.
  snapshot_sha256: 4fced558c20f5484f92d430c0fb8f70e34ab09dfee3bf6b80e36b584038b2436
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1073/pnas.1810268116
  locator: https://fulir.irb.hr/5032/1/Marinovic%20et%20al.%202019..pdf
  accessed_at: '2026-12-14T08:33:04.329567Z'
  support: supports
  summary: 'Original author-deposited published ten-page PDF: complete main scientific
    text, all nine main figures and legends, Methods access statement and references
    read; all ten pages visually inspected. Main Methods refer to SI Appendix. Separate
    SI Appendix, its seven figures and Table S1, Dataset S1, nine movies and PRIDE
    raw data have not been acquired or read at this assessment. Selected main captions
    provide limited assay methods; no complete Methods or raw-data validation is claimed.'
  snapshot_sha256: 2b310de20e0271b99775f85b3c530113d4a6c63ff9d0bc45ccf186f292e075df
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1098/rsob.230372
  locator: https://fulir.irb.hr/11473/1/rsob.230372.pdf
  accessed_at: '2026-12-14T08:33:04.339810Z'
  support: supports
  summary: 'Original published 17-page PDF from FULIR: all main scientific text on
    pages 1–15, all five main figures/captions, complete sections 4.1–4.10 Methods
    and backmatter on page 15 read. Ten original pages 1,2,3,5,6,7,9,13,14,15 visually
    inspected. Remaining original pages and reference-list continuation on pages 16–17
    were not visually assessed. Separate supplementary figures, oligonucleotide Table
    S1, 21 movies, raw measurements and stock sequences remain uninspected here. Figshare
    lists supplementary item 24982959 version 3, 28 November 2024; native supplement
    acquisition is separate.'
  snapshot_sha256: 4e71c21f447d8c900422ce1b8683f67147cc8f9bf6bd01cd045dc6d535399261
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Q54I64-json
  locator: https://rest.uniprot.org/uniprotkb/Q54I64.json
  accessed_at: '2026-12-14T08:33:04.340805Z'
  support: context_only
  summary: Native primary accession, review status, organism, gene/locus mapping,
    entry and sequence versions, sequence checksum, selected comments/features and
    cross-references read. Q54I64 GO evidence and P15064 selected functional annotations
    inspected; not every P15064 annotation or linked publication was reviewed.
  snapshot_sha256: c0e63e2db30983ebf3e57737839ab9c81d711c3fee8ac184da4f61d9e7404abc
- evidence_id: source-6
  kind: database
  reference: source:uniprot:P15064-json
  locator: https://rest.uniprot.org/uniprotkb/P15064.json
  accessed_at: '2026-12-14T08:33:04.341965Z'
  support: context_only
  summary: Native primary accession, review status, organism, gene/locus mapping,
    entry and sequence versions, sequence checksum, selected comments/features and
    cross-references read. Q54I64 GO evidence and P15064 selected functional annotations
    inspected; not every P15064 annotation or linked publication was reviewed.
  snapshot_sha256: cab925ae7a49c025aebf23173511247efa96fb57f99f29c98707b921628ec5c6
- evidence_id: source-7
  kind: database
  reference: source:ols:GO0005096-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0005096
  accessed_at: '2026-12-14T08:33:04.342856Z'
  support: context_only
  summary: Native OLS active identity, definition, namespace, synonyms and alternate
    IDs read and compared with pinned GO. Linked endpoints and cited literature not
    separately acquired.
  snapshot_sha256: e71bcd55a30c72bc4b384acbe84a665eb6a489b2de05dcda531d7f6f4a70fbe2
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0044351-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0044351
  accessed_at: '2026-12-14T08:33:04.343688Z'
  support: context_only
  summary: Native OLS active identity, definition, namespace, synonyms and alternate
    IDs read and compared with pinned GO. Linked endpoints and cited literature not
    separately acquired.
  snapshot_sha256: ed919c422884fd349ea680beb1fd0523614e985a17f45e6e1f1da0cb2056d536
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0006907-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0006907
  accessed_at: '2026-12-14T08:33:04.345078Z'
  support: context_only
  summary: Native OLS active identity, definition, namespace, synonyms and alternate
    IDs read and compared with pinned GO. Linked endpoints and cited literature not
    separately acquired.
  snapshot_sha256: 71c4635e59f1183f4578af998b3e102f66e6d53270580c0335a696ea3c6ea68b
- evidence_id: source-10
  kind: database
  reference: source:uniprot-taxonomy:44689-json
  locator: https://rest.uniprot.org/taxonomy/44689.json
  accessed_at: '2026-12-14T08:33:04.346711Z'
  support: context_only
  summary: Native UniProt taxonomy active identity, rank, parent, names and strain
    list read. This is not a fresh NCBI EFetch authority check or a stock authentication.
  snapshot_sha256: 56a9b648c9dc96841cf803e274d65992920ae5e2c9102d6452aea475dd716fa3
- evidence_id: source-11
  kind: database
  reference: source:uniprot-taxonomy:1257118-json
  locator: https://rest.uniprot.org/taxonomy/1257118.json
  accessed_at: '2026-12-14T08:33:04.348197Z'
  support: context_only
  summary: Native UniProt taxonomy active identity, rank, parent, names and strain
    list read. This is not a fresh NCBI EFetch authority check or a stock authentication.
  snapshot_sha256: 5025fafe1313b6f7a701a096a3f33e647e07b19c28b236ce7383b45aceed82cc
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1083/jcb.53.3.681
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=5028259&retmode=xml
  accessed_at: '2026-12-14T08:33:04.349116Z'
  support: supports
  summary: Current native identifiers, title and complete scientific abstract read;
    retained quote verified literally. No full text, original figures, stock sequences
    or phylogenetic data reacquired. Historical record inspection notes retain their
    original dates/scope.
  snapshot_sha256: d552440cc6f0d9de0f6334441f3c7528390619b637efc8a46b2235512dc926d1
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1099/00221287-92-2-246
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=1255130&retmode=xml
  accessed_at: '2026-12-14T08:33:04.349955Z'
  support: supports
  summary: Current native identifiers, title and complete scientific abstract read;
    retained quote verified literally. No full text, original figures, stock sequences
    or phylogenetic data reacquired. Historical record inspection notes retain their
    original dates/scope.
  snapshot_sha256: 45953447f2653299254cb5bd516c05392f5533573df4c55d28fd07e6d3812cb6
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1016/j.ejop.2024.126091
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38772052&retmode=xml
  accessed_at: '2026-12-14T08:33:04.350880Z'
  support: supports
  summary: Current native identifiers, title and complete scientific abstract read;
    retained quote verified literally. No full text, original figures, stock sequences
    or phylogenetic data reacquired. Historical record inspection notes retain their
    original dates/scope.
  snapshot_sha256: d2bf2e1bc2c867596c749b978d0151c3c7d857dc94bc390dc39a69dd9ea176fa
assessments:
- assessment_id: identity
  area: identity
  topic: Fluid-internalization phenotype and its narrower process
  outcome: supported
  summary: The unchanged broad phenotype includes ruffle-mediated fluid uptake but
    does not require IqgC, NF1, a particular vesicle size, nutritional sufficiency
    or a universal uptake rate. GO:0044351 represents macropinocytosis within GO:0006907;
    it is not an exact phenotype mapping. Legacy Acanthamoeba evidence supports fluid
    internalization with its original assay and access limits.
  target_ids:
  - traitmech:000635
  evidence_ids:
  - source-12
  - source-13
  - source-8
  - source-9
- assessment_id: biochemical
  area: graph
  topic: IqgC enables GAP activity; edge 0
  outcome: supported
  summary: The 2019 and 2024 original main figures support stimulation of RasG GTP
    consumption by recombinant IqgC. Both use coupled residual-GTP endpoints with
    background, immobilization and substrate controls, not steady-state kinetics.
    The broad active GO function is qualified by the assayed RasG substrate. Rab5A
    association without stimulation is not Rab5A GAP activity, and excess-Rab5A interference
    is not established physiological competition.
  target_ids:
  - traitmech:000635
  evidence_ids:
  - source-3
  - source-4
  - source-7
- assessment_id: cellular
  area: graph
  topic: Whole IqgC contributes negatively to uptake; edge 1
  outcome: supported
  summary: Loss/overexpression in AX2 and loss/re-expression in DdB support a negative
    protein contribution to macropinocytosis. The strains have different NF1 backgrounds,
    and rescue dosage is not endogenous. R205A also loses binding/recruitment, so
    the graph keeps biochemical and cellular edges separate and asserts no GAP-activity-to-uptake
    relation. Residual uptake, unchanged cup frequency and nonsignificant selected
    comparisons are retained. NF1 background literature does not supply a direct RasG-specific
    biochemical result.
  target_ids:
  - traitmech:000635
  evidence_ids:
  - source-3
  - source-4
  - source-1
  - source-2
- assessment_id: phenotype
  area: graph
  topic: Macropinocytosis realizes the broader phenotype; edge 2
  outcome: supported
  summary: Dextran uptake, cup-closure imaging and separate dye-release controls support
    conditional vesicular fluid internalization. Relative fluorescence, cup-axis length,
    event frequency and retention differ; none establishes a universal absolute fluid-volume
    flux. The DdB example is qualified by adaptation, medium, tracer and sampling
    conditions. The protein inhibitor reference is not itself substituted for a positive
    canonical assay example.
  target_ids:
  - traitmech:000635
  evidence_ids:
  - source-4
  - source-8
  - source-10
- assessment_id: grounding
  area: grounding
  topic: Whole protein, active function and reference sequence
  outcome: supported
  summary: Q54I64 is an unreviewed 817-residue DDB_G0288977/iqgC AX4 genome reference,
    entry 107/sequence 1, with native UP000002195 membership and retained preliminary-sequence/predicted-status
    cautions. Focused live audit passes. It is distinct from AX2/DdB constructs. Checked
    domain links are not accepted as exact whole-IqgC family identity, so the protein
    remains reviewed label-only. GO:0005099 is an alternate ID under active GO:0005096.
    Reviewed P15064 is contextual RasG identity only.
  target_ids:
  - traitmech:000635
  evidence_ids:
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
- assessment_id: sampling
  area: evidence
  topic: Assays, cell backgrounds and uninspected material
  outcome: supported
  summary: All 2019 main pages and all five 2024 figures were visually inspected;
    explicit 2024 page limits and unread SI remain. Vesicles are not independent cultures;
    two null-clone growth comparisons do not replicate every uptake assay. Relative
    accumulation, dye release, growth, cup geometry and reporter lifetimes are distinct.
    Lipid-strip context, residual PIP3, Rab5A construct truncation, assay luminescence
    and overexpression/knockout asymmetry constrain proposed alternatives. No raw-data
    reanalysis or exact stock sequence authentication is claimed.
  target_ids:
  - traitmech:000635
  evidence_ids:
  - source-3
  - source-4
  - source-1
  - source-2
- assessment_id: legacy
  area: evidence
  topic: Preserved Neff example and unresolved taxonomy
  outcome: supported
  summary: Current native abstracts verify all three retained quotes. The 1972 paper
    supports Neff fluid uptake; the 1976 study supports condition dependence without
    identifying a protein. The 2024 taxonomy abstract transfers Neff to A. terricola,
    while UniProt retains strain 1257118 under A. castellanii. This is not a fresh
    NCBI authority check or proof of the 1972 stock identity. Preserve the old canonical
    example and open taxonomy/native-Acanthamoeba questions.
  target_ids:
  - traitmech:000635
  evidence_ids:
  - source-12
  - source-13
  - source-14
  - source-11
- assessment_id: provenance
  area: provenance
  topic: Native evidence, actual receipts and reproducible checks
  outcome: supported
  summary: 'Fourteen original objects represent six primary studies and seven registry
    responses. Eight new and three retained excerpts verify literally. Actual publication
    counts are {''pending'': 13, ''shared'': 1}; pending is not shared. Empty supplement
    responses and failed requests are not accepted evidence or absence claims. Guarded
    writing, both histories, maintained regeneration, target-scoped products and exact-source
    full QC pass. This is author self-review and PROPOSED status remains.'
  target_ids:
  - traitmech:000635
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
- research/pinocytosis-causal-sources-2026-12-14.json
- research/pinocytosis-causal-research-2026-12-14.md
- history/records/pinocytosis/2026-12-14T083416Z-codex-6935db.yaml
limitations:
- 'This is a representative microbial fluid-uptake branch. IqgC biochemical activity
  and its cellular negative contribution are separate outgoing edges. There is no
  activity-to-uptake edge assigning exclusive catalytic mediation: R205A also impairs
  RasG binding and recruitment. Other machinery, routes and scaffolding functions
  remain possible. Macropinocytosis is a narrower biological process, not an exact
  mapping to the broad phenotype. Definition, definition source, hierarchy, identifier,
  PROPOSED status and earlier history remain unchanged.'
- 'Marinovic 2019: all ten original main-paper PDF pages, nine figures/captions and
  main scientific text were inspected. Detailed methods are delegated to unread SI.
  Proteomics and lysate binding differ from purified-protein catalysis; pull-downs
  preferentially recover inactive RasG in some assays, whereas live complementation
  favors WT/Q61L. A two-hour residual-GTP/luciferase endpoint supports stimulation
  of immobilized GST-RasG and human H-Ras, with IqgC background and Q61L controls;
  it is not a kinetic constant or universal specificity test. AX2 is NF1-defective.
  Relative dextran uptake changes, cup-axis differences and unchanged cup frequency
  are distinct. WT-versus-overexpression cup size is nonsignificant, all cells retain
  uptake, and sampled vesicles are not independent cultures. The reported timing aggregate
  measures peak separation, not simply disappearance. Raw data, PXD006311, separate
  SI and nine movies remain uninspected.'
- 'Putar 2024: main scientific text on pages 1–15, all five main figures/captions
  and complete Methods 4.1–4.10 were read. Ten original pages 1,2,3,5,6,7,9,13,14,15
  were visually inspected; other page pixels and reference continuation on 16–17 were
  not. The study partly shares authors with the 2019 paper and is not independent
  taxon replication. DdB is a supplied laboratory NF1-positive stock. Two null clones
  were compared for growth, not every assay. Re-expression is extrachromosomal and
  undershoots WT cup size; it is not endogenous-dose restoration. DdB maintenance
  uses bacteria at 22 C; its separate liquid-growth assay uses glucose-free HL5 with
  maltose and FBS. Uptake Methods specify 24 h adaptation to HL5 plus FBS without
  restating glucose replacement. These conditions are kept separate, correcting ambiguous
  earlier canary wording. Relative dextran normalization, Methods/caption replicate
  discrepancy and vesicle-level size samples remain explicit. Similar dye release
  constrains retention alternatives but does not directly measure absolute fluid volume.'
- Putar biochemical and imaging branches remain distinct. Lipid strips using lysates
  and purified protein disagree and are not native-membrane affinity constants. PI3K
  mutants retain residual PIP3, and plasmanylinositol chemistry is qualified. Recombinant
  Rab5A omits its last three codons. Rab5A binding does not stimulate its GTPase activity;
  apparent inhibition has assay-background confounding. Large excess Rab5A Q68L inhibits
  IqgC-dependent RasG consumption in vitro, with different H-Ras behavior. Rab5A overexpression
  shortens IqgC residence, but knockout does not prolong it; separately sampled WT
  Ras/IqgC residence differences are nonsignificant. The paper explicitly leaves physiological
  competition, retention, release and maturation unresolved. RapA in-preparation data,
  separate supplemental figures/table and 21 movies are not asserted evidence.
- Bloomfield 2015 supplies separately assessed NF1 background, not a direct RasG-specific
  biochemical result. Complete native main scientific text, seven Results sections,
  thirteen Methods sections, eight main and eighteen supplement captions and two tables
  were read. Sixteen original PDF pages 1,3–14,16,18–19 were visually inspected; separate
  supplement pixels, spreadsheet source data, code and raw reads were not. Gene deletions
  and active/inactive NF1 constructs differ from exact catalytic specificity; local
  Ras-reporter patches differ from bulk pulldowns. Relative dextran uptake, major-axis
  lengths, membrane-label uptake, proteolysis and particle ingestion are distinct
  endpoints. Technical cells/events are not independent cultures. Stock genealogy,
  deletion boundaries and original caption/method discrepancies remain in source findings.
  NF1 does not become an additional asserted protein node.
- Native Q54I64 is unreviewed, 817 residues, entry 107/sequence 1, locus DDB_G0288977
  and proteome UP000002195. The preliminary-genome caution and predicted protein-existence
  label remain despite experimental GO annotations. It is a genome reference associated
  with AX4, not an authenticated AX2/DdB construct. Whole IqgC remains reviewed label-only
  because checked domain links are not accepted as an exact family anchor. Reviewed
  P15064 RasG is contextual identity evidence, not another graph node. GO:0005096
  is active; RasGAP GO:0005099 is an alternate ID. GO:0044351 is the process nested
  under pinocytosis GO:0006907, not a universal vesicle-size threshold. Registry metadata
  is not independent functional replication.
- Bowers 1972, the 1976 Acanthamoeba study and the 2024 Neff taxonomy paper were reacquired
  as native PubMed abstracts only. All three retained quotes verify literally. Historical
  full-text/figure-access and NCBI-check notes remain historical, not freshly revalidated.
  Neff remains a qualified canonical strain example and its taxonomy issue stays open.
  Current UniProt taxonomy retains A. castellanii/ATCC 30010 wording, whereas the
  2024 paper transfers Neff to A. terricola; this does not authenticate the 1972 stock
  or justify renaming from a different issuing authority. Taxonomy is not a new fluid-uptake
  experiment.
- Fourteen native objects represent six primary studies and seven registry responses;
  duplicate NF1 XML/PDF representations are not independent studies. Eight new excerpts
  total ten words from Marinovic and ten from Putar. Three retained excerpts include
  the Neff taxonomy discussion. Selected originals and actual local record/receipt
  hashes are verified. Pending publication is not shared; failed catalog get does
  not establish remote absence. Taxonomy request metadata uses the library-approved
  id parameter after dry-run validation rejected taxon_id, without changing native
  response bytes.
- The 2019 supplement attempts returned 404, 403 and an archive timeout. The 2024
  version-3 Figshare download returned HTTP 202 with zero bytes and was never accepted
  as a PDF. Browser challenges and access failures do not demonstrate absence of evidence.
  Bounded web discovery and retained CBORG budget failures do not establish exhaustive
  literature or notice clearance. No paid research, author contact, independent scientific
  sign-off, PR or merge is claimed.
tags:
- microbiology
- amoebae
- pinocytosis
- IqgC
- primary-evidence
```
