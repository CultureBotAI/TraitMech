# Conditional thermotaxis pathway, motor and migration review

- Review: 20261210T133026Z-thermotaxis-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T12:37:01Z
- Finished UTC: 2026-12-10T13:30:26Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The refined graph connects Tar/Tsr and chemical adaptation to thermal pathway output, motor control and migration, while explicitly labeling the cross-assay mechanism inference and avoiding a model-derived molecular chain.

## Scope And Provenance

All nine nodes and eight edges of the replacement graph, two qualified native protein examples and new scope discussion. Definition, hierarchy, proposed status, prior evidence and AW405-qualified canonical example remain context.

Selection: Live target inspection followed by original primary-source and identity review for the explicitly represented microbiological branch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0fce28e72da868d985a0ae8788d5d7e76eb76306.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000580 | data/traits/physiology/thermotaxis.yaml | maintained | thermotaxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000580 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| Primary excerpts and isolated graph checks | passed | True | traitmech:000580 | 11 graph/protein excerpts match preserved primary text; isolated graph, predicate, snippet and protein/taxon checks pass. Identity and assay limitations were assessed separately. |
| Full repository QC | passed | True | traitmech:000580 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### Conditional Tar/Tsr contributions

graph: supported. Targets: traitmech:000580.

Receptor-only strains support contributions from both Tar and Tsr. Buffer-adapted cells remain warm-seeking over the tested flow-assay range; chemical adaptation can weaken, null or invert responses. Approximately matched dual stimulation differs from asymmetric ligand exposure. Mixed-receptor cells can show temperature crossover and intermediate accumulation; sole-receptor strains can invert with ligand concentration without the same fixed-ligand crossover. No universally warm-only Tsr, preferred temperature or complete microbial mechanism is asserted.

### Thermal pathway output versus fluorophore baseline

evidence: supported. Targets: traitmech:000580.

CheY-YFP/CheZ-CFP interaction is a proxy for pathway kinase activity. A cheA deletion distinguishes a signaling transient from direct fluorophore temperature effects; the ratio baseline is not itself the signaling response. VS223 is an engineered cheY-cheZ/flgM deletion reporter called wild type, receptor-only VS181 uses plasmids, AW405 is the behavioral strain and MG1655 the growth strain. Different backgrounds and endpoints are not conflated.

### Upstream signaling contribution within tethered-cell impulse assays

graph: supported. Targets: traitmech:000580.

Paster measures tethered-cell CCW bias under thermal impulses; a CheY** bypass strain near half bias lacks the response, supporting upstream pathway involvement in this assay. Repeated cycles within cells are not independent biological replicates. High ambient temperature and ligand exposure can invert the response, including paired same-cell measurements. These results do not rule out every direct thermal motor effect, define a universal temperature cutoff or measure spatial migration. Main text strain names do not establish complete genotypes.

### Explicitly bounded motor-to-migration mechanism inference

graph: supported. Targets: traitmech:000580.

The motor-to-migration edge cites both Paster motor switching and Paulick separate AW405 gradient behavior. It is a mechanism inference across complementary assays, not same-cell mediation, full run statistics or exclusion of every speed effect. Paulick includes a no-gradient control and condition-dependent spatial distributions. Motile-track filtering and brief per-cell exposure limit the readout. Migration realizes the trait through an operational process-to-disposition link; MG1655 growth and passive thermophoresis are not substituted for it.

### Measured methylation shifts versus modeled kinetic causality

evidence: supported. Targets: traitmech:000580.

Mobility profiles show condition-associated methylation shifts without establishing each site rate or exclusive mediation. The saturation/imperfect-adaptation model uses simplifying receptor parameters; it is not encoded as an experimentally demonstrated molecular chain. Growth-phase manipulation does not isolate receptor ratio. Earlier abstract-led deamidation/site-modification edges are outside this reassessment, not declared false; original-study inspection is required before extending that mechanism.

### Preserve assay disagreements and avoid disputed numerical claims

evidence: supported. Targets: traitmech:000580.

Paulick TMC sign conventions, a supplementary gradient caption and growth-delay descriptions differ across source sections; Paster time-constant units and response-classification detail also limit quantitative reuse. Qualitative observations are retained without propagating disputed values. Data-not-shown swimming ramps are not treated as inspected measurements. Residual chemical stimulation and growth optimization remain interpretations; they do not prove a correction to earlier thermal responses. Selected original figures were inspected without raw-data or source-code reanalysis.

### K-12 references and reviewed label-only receptor identities

grounding: supported. Targets: traitmech:000580.

Native reviewed Tar P07017 and Tsr P02942 have taxon83333/proteomeUP000000625, lengths553/551, entry209/210 and sequence2/2. Exact identity to every RP437 derivative, AW405 cell, plasmid construct or modification-site mutant is unverified. IPR004090 is broader than the named receptors and includes Trg/Tap; shared domains do not ground whole named proteins. Both remain reviewed label-only, with no exhaustive absence claim. Exact-taxonomy audit matches do not establish experimental allele equality.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.0709903105; https://pmc.ncbi.nlm.nih.gov/articles/PMC2291076/ | supports | All main Results/Discussion/Methods read; original Figures2/3/4 inspected separately. Tethered-cell motor bias, bypass control, repeated-cycle sampling and assay-specific inversion are distinguished from spatial migration.; Original PMC article HTML |
| source-2 | source:europepmc:PMC5578741-fulltext-xml; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5578741/fullTextXML | supports | All main Results/Discussion and relevant experimental Methods/strain tables read; model assumptions assessed. Original Figures1/2/3 and supplements1-1/1-2/3-1 inspected separately. FRET proxies, fluorophore controls, separate behavioral strains and methylation measurements retain distinct scopes.; Original public XML source |
| source-3 | source:pmc:paulick2017-elife-26607-fig1-figsupp1-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/elife-26607-fig1-figsupp1.jpg | supports | Original selected figure inspected with the article Results and Methods. Experimental observations are distinguished from cartoons, structural predictions and mathematical models.; Original source figure JPEG |
| source-4 | source:pmc:paulick2017-elife-26607-fig1-figsupp2-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/elife-26607-fig1-figsupp2.jpg | supports | Original selected figure inspected with the article Results and Methods. Experimental observations are distinguished from cartoons, structural predictions and mathematical models.; Original source figure JPEG |
| source-5 | source:pmc:paulick2017-elife-26607-fig1-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/elife-26607-fig1.jpg | supports | Original selected figure inspected with the article Results and Methods. Experimental observations are distinguished from cartoons, structural predictions and mathematical models.; Original source figure JPEG |
| source-6 | source:pmc:paulick2017-elife-26607-fig2-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/elife-26607-fig2.jpg | supports | Original selected figure inspected with the article Results and Methods. Experimental observations are distinguished from cartoons, structural predictions and mathematical models.; Original source figure JPEG |
| source-7 | source:pmc:paulick2017-elife-26607-fig3-figsupp1-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/elife-26607-fig3-figsupp1.jpg | supports | Original selected figure inspected with the article Results and Methods. Experimental observations are distinguished from cartoons, structural predictions and mathematical models.; Original source figure JPEG |
| source-8 | source:pmc:paulick2017-elife-26607-fig3-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/elife-26607-fig3.jpg | supports | Original selected figure inspected with the article Results and Methods. Experimental observations are distinguished from cartoons, structural predictions and mathematical models.; Original source figure JPEG |
| source-9 | source:pmc-cloud:PMC5578741-metadata-json; https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/PMC5578741.1.json | context_only | Official article identity and advertised object MD5 checksums verified; article reuse license read from original JATS.; Original public API or metadata JSON |
| source-10 | source:pmc:paster2008-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b884/2291076/41a29102c26f/zpq0070895540002.jpg | supports | Original selected motor impulse-response figure visually inspected with main Results/Discussion/Methods. Tethered-cell CCW bias and repeated cycles are distinguished from spatial migration and independent biological replicates.; Original source figure JPEG |
| source-11 | source:pmc:paster2008-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b884/2291076/f1c5a3c86c11/zpq0070895540003.jpg | supports | Original selected motor impulse-response figure visually inspected with main Results/Discussion/Methods. Tethered-cell CCW bias and repeated cycles are distinguished from spatial migration and independent biological replicates.; Original source figure JPEG |
| source-12 | source:pmc:paster2008-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b884/2291076/75ebaac5971e/zpq0070895540004.jpg | supports | Original selected motor impulse-response figure visually inspected with main Results/Discussion/Methods. Tethered-cell CCW bias and repeated cycles are distinguished from spatial migration and independent biological replicates.; Original source figure JPEG |
| source-13 | source:uniprot:P07017-json; https://rest.uniprot.org/uniprotkb/P07017.json | context_only | Reviewed native K12 Tar,553aa,taxon83333/proteomeUP000000625,entry209/sequence2. Reference not asserted identical to every RP437-derived reporter, AW405 allele or receptor modification construct.; Original public API or metadata JSON |
| source-14 | source:uniprot:P02942-json; https://rest.uniprot.org/uniprotkb/P02942.json | context_only | Native reviewed K12 reference identity and version, not experimental-derivative or construct identity; Original public API JSON |
| source-15 | source:interpro:IPR004090-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004090/ | context_only | Component identity only; no component identifier stands for an aggregate; Original public API JSON |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide scientific completion is implied.
- Representative conditional E. coli branch; no universal temperature optimum, direct receptor binding mechanism or complete adaptation chemistry is claimed.
- The motor-to-migration connection is an explicit cross-assay mechanism inference, not directly demonstrated same-cell causal mediation.
- Engineered reporter, receptor-only, behavioral and growth strains remain distinct; exact allele equality to native reference sequences is unverified.
- Selected original figures and main scientific text were inspected, without raw-data reanalysis or evaluation of every supplemental file.
- Earlier abstract evidence, definition, hierarchy and prior canonical citation are unchanged context; omitted molecular legs are not declared false.
- Original rights and actual library receipts are preserved. Pending Drive publication is not called shared; no paid call, author contact or access-control bypass was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T133026Z-thermotaxis-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Conditional thermotaxis pathway, motor and migration review
started_at: '2026-12-10T12:37:01Z'
finished_at: '2026-12-10T13:30:26Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this source-based review; it is neither
    independent review nor human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The refined graph connects Tar/Tsr and chemical adaptation to thermal pathway
  output, motor control and migration, while explicitly labeling the cross-assay mechanism
  inference and avoiding a model-derived molecular chain.
source:
  git_revision: 0fce28e72da868d985a0ae8788d5d7e76eb76306
  state: git_commit
  inputs:
  - path: data/traits/physiology/thermotaxis.yaml
    sha256: 3fe365be60d215d9afe15c03316801aa46d3a46c919882676809f74fe210f98e
    role: target
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: 891678c983c2283a47c81c47950b35753981e9339d105f3bbdda92a1f5ab7f42
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: 800492750fb3c025dfdf7164813e7a00b3bd72dc8cc6f8e754e2aed5d7bbf414
    role: context
  - path: history/records/thermotaxis/2026-12-10T131112Z-codex-b690b7.yaml
    sha256: b75ac8e5fd8a2cead7f4d61d493690de85baa730fbd9a623eb77fd21c469c6b4
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/thermotaxis-causal-curation-2026-12-10.md
    sha256: f148edc8e8383b5ed8efb50471c98b4a329d60ad412e6576d1a7ea6eaea58e41
    role: context
  - path: research/thermotaxis-causal-sources-2026-12-10.json
    sha256: 4ef27f8510cb656c7b79499b93e80ff994056055484342a3f01f9b4fe9ed36d7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All nine nodes and eight edges of the replacement graph, two qualified
    native protein examples and new scope discussion. Definition, hierarchy, proposed
    status, prior evidence and AW405-qualified canonical example remain context.
  selection: Live target inspection followed by original primary-source and identity
    review for the explicitly represented microbiological branch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000580
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this scientific observation.
targets:
- target_id: traitmech:000580
  path: data/traits/physiology/thermotaxis.yaml
  label: thermotaxis
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/thermotaxis.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just audit-uniprot --merge-existing --accession P39214 --accession P39215
    --accession P39216 --accession P39217 --accession Q05522 --accession P07017 --accession
    P02942
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000580
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Primary excerpts and isolated graph checks
  status: passed
  required: true
  summary: 11 graph/protein excerpts match preserved primary text; isolated graph,
    predicate, snippet and protein/taxon checks pass. Identity and assay limitations
    were assessed separately.
  target_ids:
  - traitmech:000580
  command: uv run python .temp/causal-20261210/check_thermotaxis_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000580
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.0709903105
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2291076/
  accessed_at: '2026-12-10T12:39:29.677243Z'
  support: supports
  summary: All main Results/Discussion/Methods read; original Figures2/3/4 inspected
    separately. Tethered-cell motor bias, bypass control, repeated-cycle sampling
    and assay-specific inversion are distinguished from spatial migration.; Original
    PMC article HTML
  snapshot_sha256: d862e63ba2ad582836566a058e1ef82c8dbee172c4adf54fcfb16eda4365d1dc
- evidence_id: source-2
  kind: primary_source
  reference: source:europepmc:PMC5578741-fulltext-xml
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5578741/fullTextXML
  accessed_at: '2026-12-10T12:38:52.752816Z'
  support: supports
  summary: All main Results/Discussion and relevant experimental Methods/strain tables
    read; model assumptions assessed. Original Figures1/2/3 and supplements1-1/1-2/3-1
    inspected separately. FRET proxies, fluorophore controls, separate behavioral
    strains and methylation measurements retain distinct scopes.; Original public
    XML source
  snapshot_sha256: 14436db87580146a8feef682f30871a3c0e00bc4573ae29b8481daa22ce2619d
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:paulick2017-elife-26607-fig1-figsupp1-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/elife-26607-fig1-figsupp1.jpg
  accessed_at: '2026-12-10T12:43:07.133407Z'
  support: supports
  summary: Original selected figure inspected with the article Results and Methods.
    Experimental observations are distinguished from cartoons, structural predictions
    and mathematical models.; Original source figure JPEG
  snapshot_sha256: 896cf39fe2e2efdce1e021f30e796335973a9956a1f7fc159a5c4462062177a1
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:paulick2017-elife-26607-fig1-figsupp2-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/elife-26607-fig1-figsupp2.jpg
  accessed_at: '2026-12-10T12:43:07.575708Z'
  support: supports
  summary: Original selected figure inspected with the article Results and Methods.
    Experimental observations are distinguished from cartoons, structural predictions
    and mathematical models.; Original source figure JPEG
  snapshot_sha256: a3d540f854484722c52f13da73bb39c2fed193af1826b3c785cb74bdf25b82a8
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:paulick2017-elife-26607-fig1-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/elife-26607-fig1.jpg
  accessed_at: '2026-12-10T12:43:08.184729Z'
  support: supports
  summary: Original selected figure inspected with the article Results and Methods.
    Experimental observations are distinguished from cartoons, structural predictions
    and mathematical models.; Original source figure JPEG
  snapshot_sha256: 3ee15e7245190804105fa7524b4793d2a5447db574001b298413ca1e8a7b2ae2
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:paulick2017-elife-26607-fig2-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/elife-26607-fig2.jpg
  accessed_at: '2026-12-10T12:43:08.655945Z'
  support: supports
  summary: Original selected figure inspected with the article Results and Methods.
    Experimental observations are distinguished from cartoons, structural predictions
    and mathematical models.; Original source figure JPEG
  snapshot_sha256: a43a27a59f5bb7ed76551530bb281f41da6ed0b715457138e5bae1544d290d47
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:paulick2017-elife-26607-fig3-figsupp1-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/elife-26607-fig3-figsupp1.jpg
  accessed_at: '2026-12-10T12:43:09.154570Z'
  support: supports
  summary: Original selected figure inspected with the article Results and Methods.
    Experimental observations are distinguished from cartoons, structural predictions
    and mathematical models.; Original source figure JPEG
  snapshot_sha256: 6a551638db30c6abe3a18ae6a453a8902aee0a11e79a88713ec9b2e515ce1437
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:paulick2017-elife-26607-fig3-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/elife-26607-fig3.jpg
  accessed_at: '2026-12-10T12:43:09.728798Z'
  support: supports
  summary: Original selected figure inspected with the article Results and Methods.
    Experimental observations are distinguished from cartoons, structural predictions
    and mathematical models.; Original source figure JPEG
  snapshot_sha256: 6609dc98af6d7fb837ceddd4eb76a699a5b289d2eeb6831557fa583cf3e3531c
- evidence_id: source-9
  kind: database
  reference: source:pmc-cloud:PMC5578741-metadata-json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5578741.1/PMC5578741.1.json
  accessed_at: '2026-12-10T12:42:39.324871Z'
  support: context_only
  summary: Official article identity and advertised object MD5 checksums verified;
    article reuse license read from original JATS.; Original public API or metadata
    JSON
  snapshot_sha256: 87daa3a5892461ad6d05e95c1414827279f8d3ad4029a7bd14337d9680b9291f
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:paster2008-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b884/2291076/41a29102c26f/zpq0070895540002.jpg
  accessed_at: '2026-12-10T12:46:11.527070Z'
  support: supports
  summary: Original selected motor impulse-response figure visually inspected with
    main Results/Discussion/Methods. Tethered-cell CCW bias and repeated cycles are
    distinguished from spatial migration and independent biological replicates.; Original
    source figure JPEG
  snapshot_sha256: d33c87623b43c34e23ff4a1d90da4fa83ab31df92f046cefae113b831e82bd84
- evidence_id: source-11
  kind: primary_source
  reference: source:pmc:paster2008-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b884/2291076/f1c5a3c86c11/zpq0070895540003.jpg
  accessed_at: '2026-12-10T12:46:12.156920Z'
  support: supports
  summary: Original selected motor impulse-response figure visually inspected with
    main Results/Discussion/Methods. Tethered-cell CCW bias and repeated cycles are
    distinguished from spatial migration and independent biological replicates.; Original
    source figure JPEG
  snapshot_sha256: 8d6714242d2feccc1f8ee8031a6cb0042ddcffb296bf24f647e1543d8e0f6992
- evidence_id: source-12
  kind: primary_source
  reference: source:pmc:paster2008-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b884/2291076/75ebaac5971e/zpq0070895540004.jpg
  accessed_at: '2026-12-10T12:46:12.474139Z'
  support: supports
  summary: Original selected motor impulse-response figure visually inspected with
    main Results/Discussion/Methods. Tethered-cell CCW bias and repeated cycles are
    distinguished from spatial migration and independent biological replicates.; Original
    source figure JPEG
  snapshot_sha256: 0444f3e8d733d6b57c81999dbaf60a16380332b12560bd2979cf5008d461d536
- evidence_id: source-13
  kind: database
  reference: source:uniprot:P07017-json
  locator: https://rest.uniprot.org/uniprotkb/P07017.json
  accessed_at: '2026-12-10T12:51:22.457276Z'
  support: context_only
  summary: Reviewed native K12 Tar,553aa,taxon83333/proteomeUP000000625,entry209/sequence2.
    Reference not asserted identical to every RP437-derived reporter, AW405 allele
    or receptor modification construct.; Original public API or metadata JSON
  snapshot_sha256: 24203cb0a2c7bf07cab29730219b76f3e92b362b77d422e23421b7411a762cee
- evidence_id: source-14
  kind: database
  reference: source:uniprot:P02942-json
  locator: https://rest.uniprot.org/uniprotkb/P02942.json
  accessed_at: '2026-12-10T11:18:21.804166Z'
  support: context_only
  summary: Native reviewed K12 reference identity and version, not experimental-derivative
    or construct identity; Original public API JSON
  snapshot_sha256: 68b65b7ff1a0ea58a4d097ae4f8e1357863ffd968db6ab7661b04401a0783ac9
- evidence_id: source-15
  kind: database
  reference: source:interpro:IPR004090-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004090/
  accessed_at: '2026-12-10T10:37:57.038482Z'
  support: context_only
  summary: Component identity only; no component identifier stands for an aggregate;
    Original public API JSON
  snapshot_sha256: ee61ebc5b50e101956335581974e08e4ceebd4a29f558dc3b74f445581b3c957
assessments:
- assessment_id: receptor-and-adaptation
  area: graph
  topic: Conditional Tar/Tsr contributions
  outcome: supported
  summary: Receptor-only strains support contributions from both Tar and Tsr. Buffer-adapted
    cells remain warm-seeking over the tested flow-assay range; chemical adaptation
    can weaken, null or invert responses. Approximately matched dual stimulation differs
    from asymmetric ligand exposure. Mixed-receptor cells can show temperature crossover
    and intermediate accumulation; sole-receptor strains can invert with ligand concentration
    without the same fixed-ligand crossover. No universally warm-only Tsr, preferred
    temperature or complete microbial mechanism is asserted.
  target_ids:
  - traitmech:000580
  evidence_ids:
  - source-2
  - source-5
  - source-6
  - source-8
- assessment_id: reporter-control
  area: evidence
  topic: Thermal pathway output versus fluorophore baseline
  outcome: supported
  summary: CheY-YFP/CheZ-CFP interaction is a proxy for pathway kinase activity. A
    cheA deletion distinguishes a signaling transient from direct fluorophore temperature
    effects; the ratio baseline is not itself the signaling response. VS223 is an
    engineered cheY-cheZ/flgM deletion reporter called wild type, receptor-only VS181
    uses plasmids, AW405 is the behavioral strain and MG1655 the growth strain. Different
    backgrounds and endpoints are not conflated.
  target_ids:
  - traitmech:000580
  evidence_ids:
  - source-2
  - source-3
  - source-4
- assessment_id: motor-output
  area: graph
  topic: Upstream signaling contribution within tethered-cell impulse assays
  outcome: supported
  summary: Paster measures tethered-cell CCW bias under thermal impulses; a CheY**
    bypass strain near half bias lacks the response, supporting upstream pathway involvement
    in this assay. Repeated cycles within cells are not independent biological replicates.
    High ambient temperature and ligand exposure can invert the response, including
    paired same-cell measurements. These results do not rule out every direct thermal
    motor effect, define a universal temperature cutoff or measure spatial migration.
    Main text strain names do not establish complete genotypes.
  target_ids:
  - traitmech:000580
  evidence_ids:
  - source-1
  - source-10
  - source-11
  - source-12
- assessment_id: migration-inference
  area: graph
  topic: Explicitly bounded motor-to-migration mechanism inference
  outcome: supported
  summary: The motor-to-migration edge cites both Paster motor switching and Paulick
    separate AW405 gradient behavior. It is a mechanism inference across complementary
    assays, not same-cell mediation, full run statistics or exclusion of every speed
    effect. Paulick includes a no-gradient control and condition-dependent spatial
    distributions. Motile-track filtering and brief per-cell exposure limit the readout.
    Migration realizes the trait through an operational process-to-disposition link;
    MG1655 growth and passive thermophoresis are not substituted for it.
  target_ids:
  - traitmech:000580
  evidence_ids:
  - source-2
  - source-1
  - source-5
  - source-6
  - source-10
- assessment_id: model-limits
  area: evidence
  topic: Measured methylation shifts versus modeled kinetic causality
  outcome: supported
  summary: Mobility profiles show condition-associated methylation shifts without
    establishing each site rate or exclusive mediation. The saturation/imperfect-adaptation
    model uses simplifying receptor parameters; it is not encoded as an experimentally
    demonstrated molecular chain. Growth-phase manipulation does not isolate receptor
    ratio. Earlier abstract-led deamidation/site-modification edges are outside this
    reassessment, not declared false; original-study inspection is required before
    extending that mechanism.
  target_ids:
  - traitmech:000580
  evidence_ids:
  - source-2
  - source-8
  - source-7
- assessment_id: source-inconsistencies
  area: evidence
  topic: Preserve assay disagreements and avoid disputed numerical claims
  outcome: supported
  summary: Paulick TMC sign conventions, a supplementary gradient caption and growth-delay
    descriptions differ across source sections; Paster time-constant units and response-classification
    detail also limit quantitative reuse. Qualitative observations are retained without
    propagating disputed values. Data-not-shown swimming ramps are not treated as
    inspected measurements. Residual chemical stimulation and growth optimization
    remain interpretations; they do not prove a correction to earlier thermal responses.
    Selected original figures were inspected without raw-data or source-code reanalysis.
  target_ids:
  - traitmech:000580
  evidence_ids:
  - source-2
  - source-1
  - source-6
  - source-11
  - source-12
- assessment_id: native-proteins
  area: grounding
  topic: K-12 references and reviewed label-only receptor identities
  outcome: supported
  summary: Native reviewed Tar P07017 and Tsr P02942 have taxon83333/proteomeUP000000625,
    lengths553/551, entry209/210 and sequence2/2. Exact identity to every RP437 derivative,
    AW405 cell, plasmid construct or modification-site mutant is unverified. IPR004090
    is broader than the named receptors and includes Trg/Tap; shared domains do not
    ground whole named proteins. Both remain reviewed label-only, with no exhaustive
    absence claim. Exact-taxonomy audit matches do not establish experimental allele
    equality.
  target_ids:
  - traitmech:000580
  evidence_ids:
  - source-13
  - source-14
  - source-15
  - source-2
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide scientific
  completion is implied.
- Representative conditional E. coli branch; no universal temperature optimum, direct
  receptor binding mechanism or complete adaptation chemistry is claimed.
- The motor-to-migration connection is an explicit cross-assay mechanism inference,
  not directly demonstrated same-cell causal mediation.
- Engineered reporter, receptor-only, behavioral and growth strains remain distinct;
  exact allele equality to native reference sequences is unverified.
- Selected original figures and main scientific text were inspected, without raw-data
  reanalysis or evaluation of every supplemental file.
- Earlier abstract evidence, definition, hierarchy and prior canonical citation are
  unchanged context; omitted molecular legs are not declared false.
- Original rights and actual library receipts are preserved. Pending Drive publication
  is not called shared; no paid call, author contact or access-control bypass was
  made.
links:
- research/thermotaxis-causal-curation-2026-12-10.md
- research/thermotaxis-causal-sources-2026-12-10.json
- history/records/thermotaxis/2026-12-10T131112Z-codex-b690b7.yaml
tags:
- microbiology
- thermotaxis
- causal-graphs
```
