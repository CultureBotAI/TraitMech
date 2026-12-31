# Acetate activation and ACDS cleavage with bounded methanogenic-growth evidence

- Review: 20261211T065958Z-acetoclastic-activation-acds-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T06:28:33Z
- Finished UTC: 2026-12-11T06:59:58Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Purified TM1 enzyme chemistry and isotope exchange support acetate activation and ACDS cleavage. Independent C2A-derived deletion/complementation studies connect those systems to growth on acetate. The branch preserves cross-species, assay and engineered-stock boundaries; terminal methane chemistry and energy conservation remain OPEN.

## Scope And Provenance

Every new graph node/edge, protein and canonical example, new GO process xref and changed discussions. Preserved definition-level overview claims are outside comprehensive revalidation.

Selection: One graphless microbiology metabolism record; target/context/source inputs captured before guarded mutation and committed inputs verified after QC.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 013ba4fd05f52d75c58a8e81c02ea043c5dd6a63.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000191 | data/traits/metabolism/acetoclastic_methanogenesis.yaml | maintained | acetoclastic methanogenesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| audit-graphs | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| audit-graph-protein-taxa | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| audit-predicate-domains | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| audit-snippets | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| audit-uniprot | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| ground-nodes | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| ground-predicates | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| audit-proposals | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| check-biolink-coverage | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| gen-pages | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| gen-priority-dashboard | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| gen-discussions-data | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| validate-history | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| validate-products | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| audit-writers | passed | True | traitmech:000191 | Maintained command passed on the curated target; structural validation does not certify scientific support for pre-existing corpus claims. |
| qc | passed | True | traitmech:000191 | Full repository QC passed on the exact source commit. |
| committed-inputs | passed | True | traitmech:000191 | Public input hashes match exact committed blobs; private sources are pinned in the manifest. |
| source-canary | passed | True | traitmech:000191 | Schema, graph, predicate, snippet, native identity and protein-coverage checks passed. Twelve short excerpts were verified against retained text or the inspected native page6823 image. |
| derived-products | passed | True | traitmech:000191 | Search entry equals the curated record and rendered graph scientific fields match; other changed pages contain corpus timestamps only. |
| Separate original PDFs and supplementary material | unavailable | False | traitmech:000191 | 2010/2012 original PDFs and separate supplements were unavailable through attempted routes. Native PMC text and all main figures were inspected. Four Downing2026 EMF supplement figures and full workbook visual QA were not completed; no dependent claim is certified. |

## Scientific And Domain Assessments

### Ack/Pta nodes and edges0–5

graph: supported. Targets: traitmech:000191.

All eight native Latimer1993 pages support cloned TM1 genes, recombinant E. coli enzyme purification and measured acetate+ATP to acetyl-phosphate and acetyl-phosphate+HS-CoA to acetyl-CoA chemistry. Pta was refolded from inclusion bodies. These assays do not establish C2A rates, irreversible chemistry, in-vivo flux, an Ack/Pta physical complex or specific residue causality.

### ACDS nodes and edges6–7

graph: supported. Targets: traitmech:000191.

Gencic2010 native Figure1 and Methods support acetyl carbon-carbon cleavage through carbonyl isotope exchange by native TM1 ACDS with M. barkeri ferredoxin and specified artificial reducing conditions. Exchange is not net CO2 or methane output. Recombinant beta lacks its C-terminal75 residues; bacterial ACS comparisons and modeled spectra/conformations are not native isolated-beta sufficiency or proven atomistic mechanism.

### edge8 and canonical example

scope: supported. Targets: traitmech:000191.

Downing2026 combined ack-pta deletion and native-pair rescue connect the module to acetate growth and lysate activity in engineered C2A-derived WWM60. This is joint-module evidence, not Pta-alone sufficiency or direct methane flux. The 40mM-acetate assay follows TMA pregrowth with inoculum carryover; long lags and batch growth-rate differences constrain comparisons. Acs-substitution negatives do not establish universal failure of Acs routes.

### edge9

scope: supported. Targets: traitmech:000191.

Matschiavelli2012 whole-operon deletions and native Figures2–4 show an acetate-growth requirement for either Cdh system in C2A-derived WWM1. Single losses can be compensated after adaptation; both systems are not simultaneously essential. The six-month double-loss negative is data not shown. Crude CO/methylviologen activity is not purified acetyl-CoA cleavage; the physiological and biochemical studies are complementary rather than one reconstructed C2A pathway.

### AckA/Pta reference-protein examples

grounding: supported. Targets: traitmech:000191.

Q8TK19 and Q8TK18 match native C2A loci MA_3606/MA_3607, taxon188937 and reference proteomeUP000002487. Entry122/104, sequence1 and reviewed/unreviewed status are preserved. Both native annotations report homology-level protein existence; the independent experimental source establishes the module role. Reference sequences are not exact WWM60 stock certificates. No CdhA accession is substituted for the full complex.

### Exact chemical/function identities, label-only nodes and GO0019385 xref

grounding: supported. Targets: traitmech:000191.

Native GO/ChEBI identities are active with appropriate namespaces. Pta GO reaction is written in the reverse convention but the source establishes the illustrated direction. Chemical charge labels do not assert measured assay protonation. IPR004372 is a broader kinase family, IPR004614 a domain and IPR004460 an alpha-subunit family; they are not exact full protein/complex equivalents. GO0043884 covers partial chemistry. Active GO0019385 precisely names methanogenesis from acetate and resolves the historical xref gap without changing PROPOSED status.

### Manifest, guarded writer, history and inspected-source boundaries

provenance: supported. Targets: traitmech:000191.

Twenty-two selected source objects have verified local hashes and pending library receipts; no Drive publication is claimed. Twelve graph/example snippets were verified, including six manual native-image checks. Guarded mutation, per-record event, append-only history and maintained regeneration preserve identity, definition, hierarchy and PROPOSED status. Task-created ZIPs preserve original native images and are not called publisher archives.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/jb.00448-25; https://pmc-oa-opendata.s3.amazonaws.com/PMC12918732.1/PMC12918732.1.pdf | supports | Complete retained published text, Methods and references inspected; all five main figures and all three tables visually inspected on native PDF pages 3, 5, 6, 8, 9, 10, 11 and 14. Growth, cell-lysate hydroxamate activity and proposed evolution/energy routing are distinguished. Supplementary material is a separate acquisition. |
| source-2 | source:pmc-cloud:PMC12918732-metadata-json; https://pmc-oa-opendata.s3.amazonaws.com/PMC12918732.1/PMC12918732.1.json | context_only | Official NLM manifest verifies the published DOI/PMCID, version, CC BY license and selected source-object checksums. |
| source-3 | source:pmc:PMC206805-native-images; https://pmc.ncbi.nlm.nih.gov/articles/PMC206805/ | supports | All eight native scanned article pages 6822–6829, Figures1–5, Table1, Methods and references visually inspected. TM1 genes expressed in E. coli establish the tested enzyme chemistry; these are not purified C2A enzymes or an established Ack/Pta membrane complex. |
| source-4 | source:pmc:PMC3457241-native-images; https://pmc.ncbi.nlm.nih.gov/articles/PMC3457241/ | supports | Retained main-text Methods, Results, Discussion, all six figure legends and native figures inspected. Whole-operon genetics and CO/methyl-viologen assays are distinguished from purified acetyl-CoA cleavage; original PDF and separate supplement remain unavailable. Reference list not comprehensively assessed. |
| source-5 | doi:10.1128/jb.00881-12; https://pmc.ncbi.nlm.nih.gov/articles/PMC3457241/ | supports | Retained main-text Methods, Results, Discussion, all six figure legends and native figures inspected. Whole-operon genetics and CO/methyl-viologen assays are distinguished from purified acetyl-CoA cleavage; original PDF and separate supplement remain unavailable. Reference list not comprehensively assessed. |
| source-6 | source:pmc:PMC2865265-native-images; https://pmc.ncbi.nlm.nih.gov/articles/PMC2865265/ | supports | Complete retained main-text Methods, Results, Discussion and references read; all five native figures, five schemes and two reaction equations visually inspected. Figure1 measures carbonyl isotope exchange, not net methane flux. Recombinant beta is truncated; Figure5 whole-complex spectrum is simulated from earlier work; Schemes3–5 are models. Separate supplementary FiguresS1/S2 not acquired. |
| source-7 | doi:10.1074/jbc.m109.080994; https://pmc.ncbi.nlm.nih.gov/articles/PMC2865265/ | supports | Complete retained main-text Methods, Results, Discussion and references read; all five native figures, five schemes and two reaction equations visually inspected. Figure1 measures carbonyl isotope exchange, not net methane flux. Recombinant beta is truncated; Figure5 whole-complex spectrum is simulated from earlier work; Schemes3–5 are models. Separate supplementary FiguresS1/S2 not acquired. |
| source-8 | source:ols:GO0008776-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776 | context_only | Native identity inspected; ontology scope is distinct from primary experimental support. |
| source-9 | source:ols:GO0008959-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008959 | context_only | Native identity inspected; ontology scope is distinct from primary experimental support. |
| source-10 | source:ols:GO0019385-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019385 | context_only | Active biological process methanogenesis, from acetate; native name, definition, synonyms and MetaCyc reference inspected for exact trait cross-reference. |
| source-11 | source:ols:GO0043884-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043884 | context_only | Active MF denotes CO-methylating acetyl-CoA synthase partial chemistry, not the complete ACDS reaction with CO2 and reduced ferredoxin; not used as exact whole-complex grounding. |
| source-12 | source:ols:CHEBI30089-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089 | context_only | Native identity inspected; ontology scope is distinct from primary experimental support. Explicit native charge/formula inspected; graph does not certify the dominant protonation state of an assay. |
| source-13 | source:ols:CHEBI22191-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A22191 | context_only | Native identity inspected; ontology scope is distinct from primary experimental support. Explicit native charge/formula inspected; graph does not certify the dominant protonation state of an assay. |
| source-14 | source:ols:CHEBI15351-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15351 | context_only | Native identity inspected; ontology scope is distinct from primary experimental support. Explicit native charge/formula inspected; graph does not certify the dominant protonation state of an assay. |
| source-15 | source:ols:CHEBI16526-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526 | context_only | Native identity inspected; ontology scope is distinct from primary experimental support. Explicit native charge/formula inspected; graph does not certify the dominant protonation state of an assay. |
| source-16 | source:interpro:IPR004372-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004372/ | context_only | Broader acetate/propionate kinase family; not exact equivalence to the acetate-kinase functional protein class. |
| source-17 | source:interpro:IPR004614-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004614/ | context_only | Native entry is a domain, despite its phosphate acetyltransferase name; not equated to an entire Pta protein. |
| source-18 | source:interpro:IPR004460-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004460/ | context_only | CdhA alpha-subunit family; not an entire ACDS complex. |
| source-19 | source:uniprot:UP000002487-proteome-json; https://rest.uniprot.org/proteomes/UP000002487.json | context_only | Reference proteome, C2A taxon188937 and assembly GCA_000007345.1 verified; does not certify the exact engineered WWM60 stock or experimentally establish every protein annotation. |
| source-20 | source:uniprot:acetoclastic-c2a-underscore-locus-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AMA_3606+OR+gene_exact%3AMA_3607+OR+gene_exact%3AMA_1016+OR+gene_exact%3AMA_3860&amp;format=json&amp;size=500 | context_only | Four native C2A entries inspected: accessions, loci, taxon, review/entry/sequence versions, sequences, reference-proteome links and cited genome paper. All entries report homology-level protein existence; the independent primary study, not these annotations, establishes the experimental role. Q8TK18 is unreviewed with reference-proteome support. |
| source-21 | source:pmc:PMC12918732-supplement-docx; https://pmc-oa-opendata.s3.amazonaws.com/PMC12918732.1/jb.00448-25-s0001.docx | supports | All six supplementary legends read from original OOXML; embedded native Figure S1 JPEG and Figure S3 PNG visually inspected. Four EMF figures S2/S4/S5/S6 have not been visually inspected; no complete DOCX rendering is claimed. S5 legend identifies replacement-promoter expression estimates, not direct engineered-strain expression measurements. |
| source-22 | source:pmc:PMC12918732-supplement-xlsx; https://pmc-oa-opendata.s3.amazonaws.com/PMC12918732.1/jb.00448-25-s0002.xlsx | supports | Read-only OOXML inspection preserving cell values and formulas: complete Tables S2, S3, S4, S5, S7 and S9; Table S10 A1:C2 and A15:C29. S4 D3:D7 are literal-plus formulas with matching cached values. No formula recalculation, independent statistical replication or workbook visual QA is claimed. Genome-wide Tables S1/S6, HMM list S8 and primer list S11 are outside the detailed assessment. |

## Limits And Additional Notes

- Author self-review without independent or human scientific sign-off; PROPOSED status preserved.
- The connected branch is not a complete net acetate-to-methane reconstruction. Methyl-carrier transfer, Mtr/Mcr, energy conservation and alternative Acs routes remain OPEN.
- Purified TM1 enzyme chemistry, carbonyl isotope exchange, lysate hydroxamate assays and engineered C2A-derived growth are distinct evidence tiers. Native reference proteins are not exact stock-sequence certificates.
- Downing2026 DOCX legends and native S1/S3 rasters inspected; four EMF figures were not visually inspected. Spreadsheet scope: complete S2/S3/S4/S5/S7/S9 and selected S10 ranges, with no full workbook visual QA or independent statistics.
- Source inconsistencies in unused Rnf/Fpo stock labels and estimated promoter output prevent stronger energy-module claims; Acs-substitution negatives remain condition-specific.
- Matschiavelli2012 was inspected through retained PMC text and six native figures; original PDF, separate supplement and complete reference assessment unavailable. The long double-deletion negative is data not shown.
- Gencic2010 retained main text and all native main figures/schemes/equations inspected; original PDF and supplementary FiguresS1/S2 unavailable. Exchange does not measure net methane production; conformational schemes remain models.
- Latimer1993 all eight native scanned pages inspected. Original PDF route returned rejected captcha HTML; native page bytes are retained in a task-created lossless ZIP.
- Grahame1991 remained an unselected lead after unsuccessful full-text routes; no claim depends on its unverified Methods.
- Pending library receipts establish local durability only; Drive publication is not verified. Failed prior registration attempts remain privately retained.
- The assessment covers the bounded added branch, not all known mechanisms or all preserved record claims.
- Green corpus checks do not certify pre-existing scientific/snippet baselines.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T065958Z-acetoclastic-activation-acds-mechanism
kind: record
repository: culturebotai/TraitMech
title: Acetate activation and ACDS cleavage with bounded methanogenic-growth evidence
started_at: '2026-12-11T06:28:33Z'
finished_at: '2026-12-11T06:59:58Z'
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
summary: Purified TM1 enzyme chemistry and isotope exchange support acetate activation
  and ACDS cleavage. Independent C2A-derived deletion/complementation studies connect
  those systems to growth on acetate. The branch preserves cross-species, assay and
  engineered-stock boundaries; terminal methane chemistry and energy conservation
  remain OPEN.
source:
  git_revision: 013ba4fd05f52d75c58a8e81c02ea043c5dd6a63
  state: git_commit
  inputs:
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 81ad9130b0132766a09e30fb62235cc82bd097148604825d7666bccaf459faae
    role: context
  - path: app/dashboard/priority.json
    sha256: 39fc82a13f64d44ea070359140ebcfb023c5ea84e2a5d6c0f3c63266d922c907
    role: context
  - path: app/discussions/data.js
    sha256: 00f4d93a6e624e6f52f689deedafff7e4294092fda90e2d29b462c763037aa56
    role: context
  - path: data/traits/metabolism/acetoclastic_methanogenesis.yaml
    sha256: 55b049e6016ca76f7274dcc5b3b39c9eb273f4be7bca5888bbf9b517edd30379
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
  - path: history/records/acetoclastic_methanogenesis/2026-12-11T063022Z-codex-640548.yaml
    sha256: 52f35fb81220e28285412fc783c3c42e70856b9d625ea2dacc5d63f7136e7f8a
    role: context
  - path: pages/data/traits.json
    sha256: ca16012dca5f9f9b358f13a46f79ece3fb7135d22e944924c1fbde9f9fc2c607
    role: context
  - path: pages/traits/metabolism/acetoclastic_methanogenesis.html
    sha256: 02896e58b94bb17792d6e6952583944033b2ad627e430a5c7cded24e1f6b04d0
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: fd4d18293f03694b979475bdd14c538e8809198d0fe131b0649f0229a779bbb3
    role: context
  - path: research/acetoclastic-causal-research-2026-12-11.md
    sha256: 97e8915ae7a880433e2009be7056391640da1b6f103087691a632dd2091b4fcd
    role: context
  - path: research/acetoclastic-causal-sources-2026-12-11.json
    sha256: 8220ef045331be213be8033f30bd9971715136694a6f9be3758130a0f86a5a5a
    role: context
  - path: research/traits/metabolism/methanogenesis-deep-research-falcon.md
    sha256: ffa0ee4cf8003190b8acf904e17f12b1b5a1ca2b59e6353b4fc90c0049aff69e
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  target_id: traitmech:000191
  label: acetoclastic methanogenesis
  path: data/traits/metabolism/acetoclastic_methanogenesis.yaml
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/metabolism/acetoclastic_methanogenesis.yaml
    role: authoritative trait record
scope:
  description: Every new graph node/edge, protein and canonical example, new GO process
    xref and changed discussions. Preserved definition-level overview claims are outside
    comprehensive revalidation.
  selection: One graphless microbiology metabolism record; target/context/source inputs
    captured before guarded mutation and committed inputs verified after QC.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000191
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Methyl-carrier transfer, Mtr/Mcr, native energetics and alternative Methanothrix
      Acs routes
    reason: Outside this bounded branch; OPEN follow-up retained.
  - target: Unacquired original PDFs/supplements and uninspected Downing EMF figures/workbook
      ranges
    reason: No dependent claim certified; manifest specifies inspected substitutes
      and detailed ranges.
  - target: Preserved definition, synonym and overview citations
    reason: Outside comprehensive revalidation of this new-graph assessment.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just audit-uniprot --merge-existing --accession Q8TK19 --accession Q8TK18
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed on the curated target; structural validation
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000191
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed on the exact source commit.
  target_ids:
  - traitmech:000191
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public input hashes match exact committed blobs; private sources are pinned
    in the manifest.
  target_ids:
  - traitmech:000191
  command: uv run python .temp/causal-20261210/inspect_acetoclastic_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Schema, graph, predicate, snippet, native identity and protein-coverage
    checks passed. Twelve short excerpts were verified against retained text or the
    inspected native page6823 image.
  target_ids:
  - traitmech:000191
  command: uv run python .temp/causal-20261210/check_acetoclastic_draft.py
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Search entry equals the curated record and rendered graph scientific fields
    match; other changed pages contain corpus timestamps only.
  target_ids:
  - traitmech:000191
  command: uv run python .temp/causal-20261210/verify_acetoclastic_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: original-supplement-limits
  name: Separate original PDFs and supplementary material
  status: unavailable
  required: false
  target_ids:
  - traitmech:000191
  summary: 2010/2012 original PDFs and separate supplements were unavailable through
    attempted routes. Native PMC text and all main figures were inspected. Four Downing2026
    EMF supplement figures and full workbook visual QA were not completed; no dependent
    claim is certified.
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/jb.00448-25
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12918732.1/PMC12918732.1.pdf
  accessed_at: '2026-12-11T05:56:45.797141Z'
  support: supports
  summary: Complete retained published text, Methods and references inspected; all
    five main figures and all three tables visually inspected on native PDF pages
    3, 5, 6, 8, 9, 10, 11 and 14. Growth, cell-lysate hydroxamate activity and proposed
    evolution/energy routing are distinguished. Supplementary material is a separate
    acquisition.
  snapshot_sha256: 4dfe35dc2df6da6e6000ec296cd3aba7ba03ab933bdec29d2829d8a94d5d43f7
- evidence_id: source-2
  kind: database
  reference: source:pmc-cloud:PMC12918732-metadata-json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12918732.1/PMC12918732.1.json
  accessed_at: '2026-12-11T05:55:51.251770Z'
  support: context_only
  summary: Official NLM manifest verifies the published DOI/PMCID, version, CC BY
    license and selected source-object checksums.
  snapshot_sha256: b693c80ea9de787f388062a421b6fdfb0210440b94749707372ea7c38f5602a8
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:PMC206805-native-images
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC206805/
  accessed_at: '2026-12-11T06:14:41.133481Z'
  support: supports
  summary: All eight native scanned article pages 6822–6829, Figures1–5, Table1, Methods
    and references visually inspected. TM1 genes expressed in E. coli establish the
    tested enzyme chemistry; these are not purified C2A enzymes or an established
    Ack/Pta membrane complex.
  snapshot_sha256: 468056aefb0a449823c31d5faed20e67af9ce6120d3e4d7a25fc4c83de7bf319
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:PMC3457241-native-images
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3457241/
  accessed_at: '2026-12-11T06:14:44.852243Z'
  support: supports
  summary: Retained main-text Methods, Results, Discussion, all six figure legends
    and native figures inspected. Whole-operon genetics and CO/methyl-viologen assays
    are distinguished from purified acetyl-CoA cleavage; original PDF and separate
    supplement remain unavailable. Reference list not comprehensively assessed.
  snapshot_sha256: 89cb5c4ac3a91ae136747a1a0d84c382c23bab56cf4d6e0006254d657561beb2
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/jb.00881-12
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3457241/
  accessed_at: '2026-12-11T06:04:36.770001Z'
  support: supports
  summary: Retained main-text Methods, Results, Discussion, all six figure legends
    and native figures inspected. Whole-operon genetics and CO/methyl-viologen assays
    are distinguished from purified acetyl-CoA cleavage; original PDF and separate
    supplement remain unavailable. Reference list not comprehensively assessed.
  snapshot_sha256: 632471cbbf632f9177dded3f0eb6412023d419ad7225c6898856935ff9f3c8d6
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:PMC2865265-native-images
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2865265/
  accessed_at: '2026-12-11T06:18:48.556648Z'
  support: supports
  summary: Complete retained main-text Methods, Results, Discussion and references
    read; all five native figures, five schemes and two reaction equations visually
    inspected. Figure1 measures carbonyl isotope exchange, not net methane flux. Recombinant
    beta is truncated; Figure5 whole-complex spectrum is simulated from earlier work;
    Schemes3–5 are models. Separate supplementary FiguresS1/S2 not acquired.
  snapshot_sha256: eb091aa6a42713c5b9e8963ec4a2ff044cd0cc5d692cfef2c22994369cd22e7b
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1074/jbc.m109.080994
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2865265/
  accessed_at: '2026-12-11T06:04:36.770001Z'
  support: supports
  summary: Complete retained main-text Methods, Results, Discussion and references
    read; all five native figures, five schemes and two reaction equations visually
    inspected. Figure1 measures carbonyl isotope exchange, not net methane flux. Recombinant
    beta is truncated; Figure5 whole-complex spectrum is simulated from earlier work;
    Schemes3–5 are models. Separate supplementary FiguresS1/S2 not acquired.
  snapshot_sha256: 59d9ca3768801c7350a1c5c036ed437364fa784d65d50417a9752071660227f0
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0008776-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008776
  accessed_at: '2026-12-11T06:15:30.183403Z'
  support: context_only
  summary: Native identity inspected; ontology scope is distinct from primary experimental
    support.
  snapshot_sha256: 5b76d72ed893ecbf97a79f2f4ba3f01381fab380d81827bfc34582e423af2e79
- evidence_id: source-9
  kind: database
  reference: source:ols:GO0008959-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008959
  accessed_at: '2026-12-11T06:15:30.922873Z'
  support: context_only
  summary: Native identity inspected; ontology scope is distinct from primary experimental
    support.
  snapshot_sha256: f6f78148fa62d0f2bebcacef4584c378ca63b53d13046bea6bd63cc7908d4a12
- evidence_id: source-10
  kind: database
  reference: source:ols:GO0019385-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0019385
  accessed_at: '2026-12-11T06:15:31.647001Z'
  support: context_only
  summary: Active biological process methanogenesis, from acetate; native name, definition,
    synonyms and MetaCyc reference inspected for exact trait cross-reference.
  snapshot_sha256: 5f8d5955344fa1999030cdcbd9f1e3ed69267df63de427ef23b707805165d299
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0043884-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0043884
  accessed_at: '2026-12-11T06:15:32.435288Z'
  support: context_only
  summary: Active MF denotes CO-methylating acetyl-CoA synthase partial chemistry,
    not the complete ACDS reaction with CO2 and reduced ferredoxin; not used as exact
    whole-complex grounding.
  snapshot_sha256: 5f3130c4ed23fd25e39720c253165851678aa338462a2655811e30097f323efd
- evidence_id: source-12
  kind: database
  reference: source:ols:CHEBI30089-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A30089
  accessed_at: '2026-12-11T06:18:51.240490Z'
  support: context_only
  summary: Native identity inspected; ontology scope is distinct from primary experimental
    support. Explicit native charge/formula inspected; graph does not certify the
    dominant protonation state of an assay.
  snapshot_sha256: c746bb01aa92fe3e7dec17634cd63447c02d30c64dcbee8968d1b0fd225cc37a
- evidence_id: source-13
  kind: database
  reference: source:ols:CHEBI22191-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A22191
  accessed_at: '2026-12-11T06:18:51.991366Z'
  support: context_only
  summary: Native identity inspected; ontology scope is distinct from primary experimental
    support. Explicit native charge/formula inspected; graph does not certify the
    dominant protonation state of an assay.
  snapshot_sha256: 5721c531ea36977f69f5a409d59b6dec1a08a26e1aafa0816532916b31f5b75b
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI15351-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A15351
  accessed_at: '2026-12-11T06:18:52.706491Z'
  support: context_only
  summary: Native identity inspected; ontology scope is distinct from primary experimental
    support. Explicit native charge/formula inspected; graph does not certify the
    dominant protonation state of an assay.
  snapshot_sha256: 97393b17b750e0de6b45bdac3fee0faec29f3bbcd0cf6531a86223ebb31558ec
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI16526-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A16526
  accessed_at: '2026-12-11T06:18:53.448418Z'
  support: context_only
  summary: Native identity inspected; ontology scope is distinct from primary experimental
    support. Explicit native charge/formula inspected; graph does not certify the
    dominant protonation state of an assay.
  snapshot_sha256: eb1c5d61f5fa36916ff86e0362d986ab0a0f279bf4eaefe650767233a5a0b9d4
- evidence_id: source-16
  kind: database
  reference: source:interpro:IPR004372-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004372/
  accessed_at: '2026-12-11T06:18:54.135548Z'
  support: context_only
  summary: Broader acetate/propionate kinase family; not exact equivalence to the
    acetate-kinase functional protein class.
  snapshot_sha256: 07aac36a8dde34a0bd2fbad3c469917d09071c023886eba99387bef162441591
- evidence_id: source-17
  kind: database
  reference: source:interpro:IPR004614-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004614/
  accessed_at: '2026-12-11T06:18:54.884632Z'
  support: context_only
  summary: Native entry is a domain, despite its phosphate acetyltransferase name;
    not equated to an entire Pta protein.
  snapshot_sha256: 2746fde8ae14914184aaceb4819e160f6bec3ee42a23909b90fdb14e7c2fbedd
- evidence_id: source-18
  kind: database
  reference: source:interpro:IPR004460-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004460/
  accessed_at: '2026-12-11T06:18:55.686524Z'
  support: context_only
  summary: CdhA alpha-subunit family; not an entire ACDS complex.
  snapshot_sha256: d392b8501ecdb724b12ff767c0fecd96c69fcb6165a1eb9fd62e89bfda7cb521
- evidence_id: source-19
  kind: database
  reference: source:uniprot:UP000002487-proteome-json
  locator: https://rest.uniprot.org/proteomes/UP000002487.json
  accessed_at: '2026-12-11T06:18:56.388373Z'
  support: context_only
  summary: Reference proteome, C2A taxon188937 and assembly GCA_000007345.1 verified;
    does not certify the exact engineered WWM60 stock or experimentally establish
    every protein annotation.
  snapshot_sha256: 88a0eeebe1691b28bb8664e49985ea428af49f4d2821cb9ff51be8b7ed2655ca
- evidence_id: source-20
  kind: database
  reference: source:uniprot:acetoclastic-c2a-underscore-locus-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AMA_3606+OR+gene_exact%3AMA_3607+OR+gene_exact%3AMA_1016+OR+gene_exact%3AMA_3860&format=json&size=500
  accessed_at: '2026-12-11T05:57:38.158592Z'
  support: context_only
  summary: 'Four native C2A entries inspected: accessions, loci, taxon, review/entry/sequence
    versions, sequences, reference-proteome links and cited genome paper. All entries
    report homology-level protein existence; the independent primary study, not these
    annotations, establishes the experimental role. Q8TK18 is unreviewed with reference-proteome
    support.'
  snapshot_sha256: 1d79dc909294750fddb49fe2ce26013ed133203b76fddb2421483132e2742f56
- evidence_id: source-21
  kind: primary_source
  reference: source:pmc:PMC12918732-supplement-docx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12918732.1/jb.00448-25-s0001.docx
  accessed_at: '2026-12-11T06:06:06.281748Z'
  support: supports
  summary: All six supplementary legends read from original OOXML; embedded native
    Figure S1 JPEG and Figure S3 PNG visually inspected. Four EMF figures S2/S4/S5/S6
    have not been visually inspected; no complete DOCX rendering is claimed. S5 legend
    identifies replacement-promoter expression estimates, not direct engineered-strain
    expression measurements.
  snapshot_sha256: 391b3c896d96163c262c7393e04701e360c4ee2ebfcea82cfae86f6bafb33de7
- evidence_id: source-22
  kind: primary_source
  reference: source:pmc:PMC12918732-supplement-xlsx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12918732.1/jb.00448-25-s0002.xlsx
  accessed_at: '2026-12-11T06:06:09.415354Z'
  support: supports
  summary: 'Read-only OOXML inspection preserving cell values and formulas: complete
    Tables S2, S3, S4, S5, S7 and S9; Table S10 A1:C2 and A15:C29. S4 D3:D7 are literal-plus
    formulas with matching cached values. No formula recalculation, independent statistical
    replication or workbook visual QA is claimed. Genome-wide Tables S1/S6, HMM list
    S8 and primer list S11 are outside the detailed assessment.'
  snapshot_sha256: eb6a18ea77da19ce57210b40ce03c1a4d1528f038d38fa8e85644d71e80001cc
assessments:
- assessment_id: ack-pta-chemistry
  area: graph
  topic: Ack/Pta nodes and edges0–5
  outcome: supported
  summary: All eight native Latimer1993 pages support cloned TM1 genes, recombinant
    E. coli enzyme purification and measured acetate+ATP to acetyl-phosphate and acetyl-phosphate+HS-CoA
    to acetyl-CoA chemistry. Pta was refolded from inclusion bodies. These assays
    do not establish C2A rates, irreversible chemistry, in-vivo flux, an Ack/Pta physical
    complex or specific residue causality.
  target_ids:
  - traitmech:000191
  evidence_ids:
  - source-3
- assessment_id: acds-cleavage
  area: graph
  topic: ACDS nodes and edges6–7
  outcome: supported
  summary: Gencic2010 native Figure1 and Methods support acetyl carbon-carbon cleavage
    through carbonyl isotope exchange by native TM1 ACDS with M. barkeri ferredoxin
    and specified artificial reducing conditions. Exchange is not net CO2 or methane
    output. Recombinant beta lacks its C-terminal75 residues; bacterial ACS comparisons
    and modeled spectra/conformations are not native isolated-beta sufficiency or
    proven atomistic mechanism.
  target_ids:
  - traitmech:000191
  evidence_ids:
  - source-7
  - source-6
- assessment_id: activation-physiology
  area: scope
  topic: edge8 and canonical example
  outcome: supported
  summary: Downing2026 combined ack-pta deletion and native-pair rescue connect the
    module to acetate growth and lysate activity in engineered C2A-derived WWM60.
    This is joint-module evidence, not Pta-alone sufficiency or direct methane flux.
    The 40mM-acetate assay follows TMA pregrowth with inoculum carryover; long lags
    and batch growth-rate differences constrain comparisons. Acs-substitution negatives
    do not establish universal failure of Acs routes.
  target_ids:
  - traitmech:000191
  evidence_ids:
  - source-1
  - source-22
- assessment_id: acds-physiology
  area: scope
  topic: edge9
  outcome: supported
  summary: Matschiavelli2012 whole-operon deletions and native Figures2–4 show an
    acetate-growth requirement for either Cdh system in C2A-derived WWM1. Single losses
    can be compensated after adaptation; both systems are not simultaneously essential.
    The six-month double-loss negative is data not shown. Crude CO/methylviologen
    activity is not purified acetyl-CoA cleavage; the physiological and biochemical
    studies are complementary rather than one reconstructed C2A pathway.
  target_ids:
  - traitmech:000191
  evidence_ids:
  - source-5
  - source-4
- assessment_id: protein-identity
  area: grounding
  topic: AckA/Pta reference-protein examples
  outcome: supported
  summary: Q8TK19 and Q8TK18 match native C2A loci MA_3606/MA_3607, taxon188937 and
    reference proteomeUP000002487. Entry122/104, sequence1 and reviewed/unreviewed
    status are preserved. Both native annotations report homology-level protein existence;
    the independent experimental source establishes the module role. Reference sequences
    are not exact WWM60 stock certificates. No CdhA accession is substituted for the
    full complex.
  target_ids:
  - traitmech:000191
  evidence_ids:
  - source-1
  - source-19
  - source-20
- assessment_id: ontology-semantics
  area: grounding
  topic: Exact chemical/function identities, label-only nodes and GO0019385 xref
  outcome: supported
  summary: Native GO/ChEBI identities are active with appropriate namespaces. Pta
    GO reaction is written in the reverse convention but the source establishes the
    illustrated direction. Chemical charge labels do not assert measured assay protonation.
    IPR004372 is a broader kinase family, IPR004614 a domain and IPR004460 an alpha-subunit
    family; they are not exact full protein/complex equivalents. GO0043884 covers
    partial chemistry. Active GO0019385 precisely names methanogenesis from acetate
    and resolves the historical xref gap without changing PROPOSED status.
  target_ids:
  - traitmech:000191
  evidence_ids:
  - source-8
  - source-9
  - source-10
  - source-11
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - source-18
- assessment_id: provenance
  area: provenance
  topic: Manifest, guarded writer, history and inspected-source boundaries
  outcome: supported
  summary: Twenty-two selected source objects have verified local hashes and pending
    library receipts; no Drive publication is claimed. Twelve graph/example snippets
    were verified, including six manual native-image checks. Guarded mutation, per-record
    event, append-only history and maintained regeneration preserve identity, definition,
    hierarchy and PROPOSED status. Task-created ZIPs preserve original native images
    and are not called publisher archives.
  target_ids:
  - traitmech:000191
  evidence_ids:
  - source-3
  - source-1
  - source-7
  - source-5
findings: []
actions: []
links:
- research/acetoclastic-causal-research-2026-12-11.md
- research/acetoclastic-causal-sources-2026-12-11.json
- history/records/acetoclastic_methanogenesis/2026-12-11T063022Z-codex-640548.yaml
limitations:
- Author self-review without independent or human scientific sign-off; PROPOSED status
  preserved.
- The connected branch is not a complete net acetate-to-methane reconstruction. Methyl-carrier
  transfer, Mtr/Mcr, energy conservation and alternative Acs routes remain OPEN.
- Purified TM1 enzyme chemistry, carbonyl isotope exchange, lysate hydroxamate assays
  and engineered C2A-derived growth are distinct evidence tiers. Native reference
  proteins are not exact stock-sequence certificates.
- 'Downing2026 DOCX legends and native S1/S3 rasters inspected; four EMF figures were
  not visually inspected. Spreadsheet scope: complete S2/S3/S4/S5/S7/S9 and selected
  S10 ranges, with no full workbook visual QA or independent statistics.'
- Source inconsistencies in unused Rnf/Fpo stock labels and estimated promoter output
  prevent stronger energy-module claims; Acs-substitution negatives remain condition-specific.
- Matschiavelli2012 was inspected through retained PMC text and six native figures;
  original PDF, separate supplement and complete reference assessment unavailable.
  The long double-deletion negative is data not shown.
- Gencic2010 retained main text and all native main figures/schemes/equations inspected;
  original PDF and supplementary FiguresS1/S2 unavailable. Exchange does not measure
  net methane production; conformational schemes remain models.
- Latimer1993 all eight native scanned pages inspected. Original PDF route returned
  rejected captcha HTML; native page bytes are retained in a task-created lossless
  ZIP.
- Grahame1991 remained an unselected lead after unsuccessful full-text routes; no
  claim depends on its unverified Methods.
- Pending library receipts establish local durability only; Drive publication is not
  verified. Failed prior registration attempts remain privately retained.
- The assessment covers the bounded added branch, not all known mechanisms or all
  preserved record claims.
- Green corpus checks do not certify pre-existing scientific/snippet baselines.
tags:
- microbiology
- acetoclastic-methanogenesis
- acetate-activation
- acds
- causal-graphs
- primary-evidence
```
