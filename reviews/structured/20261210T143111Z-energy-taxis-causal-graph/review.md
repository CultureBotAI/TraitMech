# Sp7 energy taxis and Tlp1 modulation review

- Review: 20261210T143111Z-energy-taxis-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T13:25:21Z
- Finished UTC: 2026-12-10T14:31:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The representative graph combines electron-transport-dependent locomotor control with Tlp1/c-di-GMP modulation, without inventing a molecular connection between electron transport and the primary receptor input.

## Scope And Provenance

All ten nodes and eleven edges, one sequence-verified native reference example, qualified Sp7 canonical context, updated source-inspection notes and discussions. Identity, definition, hierarchy and proposed mapping status are preserved.

Selection: Live target inspection followed by original primary-source and identity review for the explicitly represented microbiological branch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4601a41c071d1163ca74cfb16e2bc1c98d6ad569.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000590 | data/traits/physiology/energy_taxis.yaml | maintained | energy taxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000590 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| Primary excerpts and isolated graph checks | passed | True | traitmech:000590 | 15 graph/protein excerpts verified against original article text or native API fields; isolated graph, predicate, snippet and protein/taxon checks pass. Identity and assay limitations were assessed separately. |
| Full repository QC | passed | True | traitmech:000590 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### Electron transport as behavioral information

graph: supported. Targets: traitmech:000590.

Original metabolic controls, respiratory inhibition and transient ascorbate/TMPD bypass support locomotor regulation beyond motor power. The bypass is transient; redox-state versus ion-motive-force sensing remains unresolved. CytN effects depend on aeration, PHB and growth phase covary, and capillary aerotaxis can confound apparent substrate attraction. The pathway cartoon is not direct measurement of every reaction.

### Mutant and complementation evidence

graph: supported. Targets: traitmech:000590.

SG323 is an insertion mutant with residual taxis and reported baseline swimming/growth controls. Swarm diameter includes growth, and fructose differs among assays. Complementation is supplied by the later primary study. The two studies report different directions of mutant band displacement; no universal direction is assigned. Root colonization is not encoded as exclusive chemotactic mediation or host specificity.

### Fragment binding and qualified cellular response

graph: supported. Targets: traitmech:000590.

Purified MBP fusion binding and ligand-binding variants directly support the C-terminal-region interaction. The measured affinity is not intact-receptor occupancy. Variant baseline speed/reversal bias and reported abundance/degradation constrain cellular interpretation. Air addition and removal differ, and a main-table Che-background comparison retains a response in a binding-defective variant. No complete Che1/other-pathway split or individual phosphotransfer chain is certified from unavailable supplementary originals.

### Modulation rather than a direct intracellular taxis cue

graph: supported. Targets: traitmech:000590.

Optogenetic perturbations, light/vector controls, response timing and complementation support c-di-GMP-dependent receptor contribution. The tested steady-state pulses do not directly evoke speed/reversal responses. Global perturbations can affect other receptors; the vector changes baseline speed. Tlp1 mutants retain taxis. Timing, initial atmosphere and genetic background prevent a universal monotonic motility rule. Carbon-history results do not isolate exclusive c-di-GMP mediation.

### Exact deposited-sequence identity and partial-domain scope

grounding: supported. Targets: traitmech:000590.

Original Sp7 deposit AY584240 identifies Tlp1/AAT76671.1 and Q64I05. The complete 664-residue translation exactly matches the active unreviewed UniProt entry 79/sequence 1, now named Cache domain-containing protein with locus SIM66_30110. The reference-proteome API independently identifies ATCC 29145/taxon 192. Earlier negative or off-target searches are bounded discovery context. Later stocks/plasmids were not independently sequenced. PilZ and other domain annotations do not identify whole named Tlp1, and similarly named proteins in other taxa are not equated.

### Existing curated chemical mapping and protonation boundary

grounding: supported. Targets: traitmech:000590.

First full QC detected an unapplied existing mapping on the new c-di-GMP node. The original ChEBI entity page confirms CHEBI:49537, its neutral reference formula and its conjugate-base relationship to CHEBI:58805. Applying that curated mapping does not establish cellular protonation or local receptor occupancy. The failed first QC is retained; the corrected state passed the repeated full gate and a strengthened private canary.

### Spatial inference, replication and access limits

evidence: supported. Targets: traitmech:000590.

Temporal swimming control and spatial migration are connected by an explicit cross-assay mechanism inference. Bands and image intensity do not measure local oxygen, ATP or individual trajectories. Video frames/cell counts differ from biological replicates; metabolite and behavioral growth media differ. Original main texts/tables and selected figures were inspected. Failed supplementary downloads are excluded; textual inconsistencies are not converted into quantitative claims. Actual source hashes and library receipts establish durable local provenance with truthful pending publication status.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1128/jb.186.19.6595-6604.2004; https://pmc.ncbi.nlm.nih.gov/articles/PMC516605/ | supports | Main Methods, Results, Discussion and tables inspected. Selected original figures separately listed. Experimental interventions, baseline behavior, taxon scope and temporal versus spatial measurements qualified in the curation note.; Original PMC article HTML |
| source-2 | doi:10.1128/jb.182.21.6042-6048.2000; https://pmc.ncbi.nlm.nih.gov/articles/PMC94737/ | supports | Main Methods, Results, Discussion and tables inspected. Selected original figures separately listed. Experimental interventions, baseline behavior, taxon scope and temporal versus spatial measurements qualified in the curation note.; Original PMC article HTML |
| source-3 | source:pmc:greer2004-figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0b8/516605/713e100c2cc8/zjb0190440740001.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-4 | source:pmc:greer2004-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0b8/516605/5cf5e6c1f3ad/zjb0190440740004.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-5 | source:pmc:greer2004-figure5-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0b8/516605/3be2071a3219/zjb0190440740005.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-6 | source:pmc:greer2004-figure6-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0b8/516605/9ed2411c24f3/zjb0190440740006.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-7 | source:pmc:alexandre2000-figure1-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a9be/94737/3b6556c9e33f/jb2100739001.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-8 | source:pmc:alexandre2000-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a9be/94737/c071ad27e9ec/jb2100739002.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-9 | source:pmc:alexandre2000-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a9be/94737/a17ef7749569/jb2100739003.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-10 | source:uniprot:energy-taxis-proteins-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Bounded candidate query; negative or off-target results are discovery context, not proof that a native entry does not exist.; Original API JSON |
| source-11 | doi:10.1128/mbio.00001-13; https://pmc.ncbi.nlm.nih.gov/articles/PMC3604760/ | supports | Main Methods, Results, Discussion and tables inspected. Selected original figures separately listed. Experimental interventions, baseline behavior, taxon scope and temporal versus spatial measurements qualified in the curation note.; Original PMC article HTML |
| source-12 | source:uniprot:energy-taxis-locus-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Bounded candidate query; negative or off-target results are discovery context, not proof that a native entry does not exist.; Original API JSON |
| source-13 | source:pmc:russell2013-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b718/3604760/28ccd60ae1b0/mbo0021314630002.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-14 | source:pmc:russell2013-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b718/3604760/e042ac51517c/mbo0021314630003.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-15 | source:pmc:russell2013-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b718/3604760/3f647f191224/mbo0021314630004.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-16 | source:pmc:russell2013-figure5-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b718/3604760/0a48ffd2b0e0/mbo0021314630005.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-17 | doi:10.1128/jb.00020-17; https://pmc.ncbi.nlm.nih.gov/articles/PMC5573079/ | supports | Main Methods, Results, Discussion and tables inspected. Selected original figures separately listed. Experimental interventions, baseline behavior, taxon scope and temporal versus spatial measurements qualified in the curation note.; Original PMC article HTML |
| source-18 | source:uniprot:energy-taxis-embl-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Bounded candidate query; negative or off-target results are discovery context, not proof that a native entry does not exist.; Original API JSON |
| source-19 | source:pmc:oneal2017-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/07c0/5573079/7461333ecd6e/zjb9990943870002.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-20 | source:pmc:oneal2017-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/07c0/5573079/853ade109fbb/zjb9990943870003.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-21 | source:pmc:oneal2017-figure4-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/07c0/5573079/4df5b09cf57a/zjb9990943870004.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-22 | source:pmc:oneal2017-figure5-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/07c0/5573079/adcbe33e3d7a/zjb9990943870005.jpg | supports | Original selected figure visually inspected with main-text methods and limitations. Predicted models, binding-fragment assays, population band images, motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG |
| source-23 | source:ena:AY584240-embl; https://www.ebi.ac.uk/ena/browser/api/text/AY584240 | context_only | Original Sp7 deposit identifies Tlp1/AAT76671.1 and Q64I05; its complete664-residue translation exactly matches the current protein entry. Neighboring genes are distinct.; Original ENA EMBL flat-file annotation |
| source-24 | source:uniprot:energy-taxis-strain-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Bounded candidate query; negative or off-target results are discovery context, not proof that a native entry does not exist.; Original API JSON |
| source-25 | source:uniprot:Q64I05-json; https://rest.uniprot.org/uniprotkb/Q64I05.json | context_only | Current native reference identity or proteome/domain scope, not independent functional proof. Q64I05 is unreviewed entry79/sequence1 with the exact deposited Tlp1 sequence; UP001277471 explicitly identifies ATCC29145. PilZ is a partial domain, not whole-receptor identity.; Original API JSON |
| source-26 | source:uniprot:UP001277471-json; https://rest.uniprot.org/proteomes/UP001277471 | context_only | Current native reference identity or proteome/domain scope, not independent functional proof. Q64I05 is unreviewed entry79/sequence1 with the exact deposited Tlp1 sequence; UP001277471 explicitly identifies ATCC29145. PilZ is a partial domain, not whole-receptor identity.; Original API JSON |
| source-27 | source:interpro:IPR009875-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR009875/ | context_only | Current native reference identity or proteome/domain scope, not independent functional proof. Q64I05 is unreviewed entry79/sequence1 with the exact deposited Tlp1 sequence; UP001277471 explicitly identifies ATCC29145. PilZ is a partial domain, not whole-receptor identity.; Original API JSON |
| source-28 | source:chebi:CHEBI49537-html; https://www.ebi.ac.uk/chebi/CHEBI:49537 | context_only | Native c-di-GMP reference identity, formula and conjugate-acid relationship inspected for the existing curated CHEBI:49537 mapping. The neutral reference structure is not a measurement of cellular or assay protonation.; Original ChEBI entity HTML |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide scientific completion is implied.
- Representative Sp7 mechanism only; the primary molecular coupling from electron transport to Tlp1, other receptors, other taxa and full phosphorelay chemistry remain unresolved.
- Direct ligand binding was measured with a C-terminal fusion; cellular variants and global perturbations do not exhaustively isolate receptor occupancy or exclusive mediation.
- Spatial coupling is a bounded cross-assay inference. Baseline motor behavior, assay timing, growth conditions and population measurements limit quantitative interpretation.
- Original selected figures were inspected; the 2004 root image and later supplementary originals were not. No raw-data reanalysis was performed.
- Current native reference identity matches the original deposited sequence, but later laboratory stocks and constructs were not independently sequence-verified.
- Original rights and actual library receipts are preserved. Pending Drive publication is not called shared; no paid call, author contact or access-control bypass was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T143111Z-energy-taxis-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Sp7 energy taxis and Tlp1 modulation review
started_at: '2026-12-10T13:25:21Z'
finished_at: '2026-12-10T14:31:11Z'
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
summary: The representative graph combines electron-transport-dependent locomotor
  control with Tlp1/c-di-GMP modulation, without inventing a molecular connection
  between electron transport and the primary receptor input.
source:
  git_revision: 4601a41c071d1163ca74cfb16e2bc1c98d6ad569
  state: git_commit
  inputs:
  - path: data/traits/physiology/energy_taxis.yaml
    sha256: b45048aebfa5e6de76aa9394d51e494b6ab7b14e2ea81d0fbf692d00495c8982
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
  - path: history/records/energy_taxis/2026-12-10T135310Z-codex-618654.yaml
    sha256: 217e10aee63edf474c0452e0dfe371dfc61acb7cf984484c17816ca94901df78
    role: context
  - path: history/records/energy_taxis/2026-12-10T141320Z-codex-e4d1dc.yaml
    sha256: 4e8e9587d21816326b6ce994acf4f8126f1a63a68c26a1ffa0e29f888ce9e4ba
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/energy_taxis-causal-curation-2026-12-10.md
    sha256: 15e43e08292676a34979da498898f8b3a8334627437141f4fa5f3618c3d84472
    role: context
  - path: research/energy_taxis-causal-sources-2026-12-10.json
    sha256: 2ffce8db8c4c50ece74bb9478a7a03a31b718cef650b013a29baf4481ae18261
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All ten nodes and eleven edges, one sequence-verified native reference
    example, qualified Sp7 canonical context, updated source-inspection notes and
    discussions. Identity, definition, hierarchy and proposed mapping status are preserved.
  selection: Live target inspection followed by original primary-source and identity
    review for the explicitly represented microbiological branch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000590
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this scientific observation.
targets:
- target_id: traitmech:000590
  path: data/traits/physiology/energy_taxis.yaml
  label: energy taxis
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/energy_taxis.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000590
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
  - traitmech:000590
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
  - traitmech:000590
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
  - traitmech:000590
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
  - traitmech:000590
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
  - traitmech:000590
  command: just audit-uniprot --merge-existing --accession Q64I05
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000590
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
  - traitmech:000590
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
  - traitmech:000590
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
  - traitmech:000590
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
  - traitmech:000590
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
  - traitmech:000590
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
  - traitmech:000590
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
  - traitmech:000590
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
  - traitmech:000590
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Primary excerpts and isolated graph checks
  status: passed
  required: true
  summary: 15 graph/protein excerpts verified against original article text or native
    API fields; isolated graph, predicate, snippet and protein/taxon checks pass.
    Identity and assay limitations were assessed separately.
  target_ids:
  - traitmech:000590
  command: uv run python .temp/causal-20261210/check_energy_taxis_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000590
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1128/jb.186.19.6595-6604.2004
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC516605/
  accessed_at: '2026-12-10T13:26:06Z'
  support: supports
  summary: Main Methods, Results, Discussion and tables inspected. Selected original
    figures separately listed. Experimental interventions, baseline behavior, taxon
    scope and temporal versus spatial measurements qualified in the curation note.;
    Original PMC article HTML
  snapshot_sha256: 521b3de1a2ef92e55550225ae47c9f120a2a38c685292832a1733b8cb84e2595
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/jb.182.21.6042-6048.2000
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC94737/
  accessed_at: '2026-12-10T13:26:07Z'
  support: supports
  summary: Main Methods, Results, Discussion and tables inspected. Selected original
    figures separately listed. Experimental interventions, baseline behavior, taxon
    scope and temporal versus spatial measurements qualified in the curation note.;
    Original PMC article HTML
  snapshot_sha256: 75f91f6052e1220b1b75eff4a0bf8edd18be6406c6c305bc6813c9aa3a0e931e
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:greer2004-figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0b8/516605/713e100c2cc8/zjb0190440740001.jpg
  accessed_at: '2026-12-10T13:27:47Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: 3dd40585321f9986e6c430bb96f5d615168701840a568af700eee3c36e2cbbd9
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:greer2004-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0b8/516605/5cf5e6c1f3ad/zjb0190440740004.jpg
  accessed_at: '2026-12-10T13:31:04Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: c1737055cc5e4a9ced27cfc9c1590a5fa418144d30bf30095c8535b17ab26f57
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:greer2004-figure5-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0b8/516605/3be2071a3219/zjb0190440740005.jpg
  accessed_at: '2026-12-10T13:31:17Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: 3bf206bc7042791286db67bc370ee7e917e25ccfe76afa54ee41f422ee20d389
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:greer2004-figure6-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0b8/516605/9ed2411c24f3/zjb0190440740006.jpg
  accessed_at: '2026-12-10T13:31:29Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: e2b99accd9ca031225f29a16f68c3f40e3d51b027e70b167c26d7c5511b7bb02
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:alexandre2000-figure1-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a9be/94737/3b6556c9e33f/jb2100739001.jpg
  accessed_at: '2026-12-10T13:31:40Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: 877879aa3ca135b31f71b0412acc47684066be3d9200abf27c6471a992ed5b62
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:alexandre2000-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a9be/94737/c071ad27e9ec/jb2100739002.jpg
  accessed_at: '2026-12-10T13:31:53Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: 1864ea414d1f08e3051f7a5300e3473669d714e5461344c55240c2f8fdbdd650
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:alexandre2000-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/a9be/94737/a17ef7749569/jb2100739003.jpg
  accessed_at: '2026-12-10T13:32:14Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: bca0e621fce61c358a24bd29835cd97c7d4e676a48438b921056283f36920936
- evidence_id: source-10
  kind: database
  reference: source:uniprot:energy-taxis-proteins-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T13:32:28Z'
  support: context_only
  summary: Bounded candidate query; negative or off-target results are discovery context,
    not proof that a native entry does not exist.; Original API JSON
  snapshot_sha256: 8fa31e54bf9e30c5d947d41f1d35db74f5870145aa07e80521aaaa58364e4725
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1128/mbio.00001-13
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3604760/
  accessed_at: '2026-12-10T13:34:04Z'
  support: supports
  summary: Main Methods, Results, Discussion and tables inspected. Selected original
    figures separately listed. Experimental interventions, baseline behavior, taxon
    scope and temporal versus spatial measurements qualified in the curation note.;
    Original PMC article HTML
  snapshot_sha256: c627d296e7a161d53ca359a3c2ca2bc84fa9bc98acabfac54f21da9f4872175b
- evidence_id: source-12
  kind: database
  reference: source:uniprot:energy-taxis-locus-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T13:34:20Z'
  support: context_only
  summary: Bounded candidate query; negative or off-target results are discovery context,
    not proof that a native entry does not exist.; Original API JSON
  snapshot_sha256: e967fb560ed38ab87f13e84ec4b9ea974cfe45f091a9dd93c56119446d34b028
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:russell2013-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b718/3604760/28ccd60ae1b0/mbo0021314630002.jpg
  accessed_at: '2026-12-10T13:37:23Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: 212c22ec531742df07c7358e6492c0f65e15093709f5f8bf77699569b1946375
- evidence_id: source-14
  kind: primary_source
  reference: source:pmc:russell2013-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b718/3604760/e042ac51517c/mbo0021314630003.jpg
  accessed_at: '2026-12-10T13:37:38Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: 31111134fd513a362253e3f8862f8814a997b66b246afc3745375e49757f6127
- evidence_id: source-15
  kind: primary_source
  reference: source:pmc:russell2013-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b718/3604760/3f647f191224/mbo0021314630004.jpg
  accessed_at: '2026-12-10T13:37:53Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: 18047ab406b584610ceb455b0cd0f65c4dbf231efa2e1683a9fab6a5b4de67e0
- evidence_id: source-16
  kind: primary_source
  reference: source:pmc:russell2013-figure5-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b718/3604760/0a48ffd2b0e0/mbo0021314630005.jpg
  accessed_at: '2026-12-10T13:38:07Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: 65afff69d84b675cbce7a6b68e2ed9b9ff714c0220c2ae33b310c43e199c7b53
- evidence_id: source-17
  kind: primary_source
  reference: doi:10.1128/jb.00020-17
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5573079/
  accessed_at: '2026-12-10T13:39:04Z'
  support: supports
  summary: Main Methods, Results, Discussion and tables inspected. Selected original
    figures separately listed. Experimental interventions, baseline behavior, taxon
    scope and temporal versus spatial measurements qualified in the curation note.;
    Original PMC article HTML
  snapshot_sha256: de1560ae1f9885e58362372d1c394caeb613abaa0815b4358684d9f03b1ed5a4
- evidence_id: source-18
  kind: database
  reference: source:uniprot:energy-taxis-embl-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T13:39:22Z'
  support: context_only
  summary: Bounded candidate query; negative or off-target results are discovery context,
    not proof that a native entry does not exist.; Original API JSON
  snapshot_sha256: 5021e624e752b001ce3e3846e8f158ed4aeb93a4c9a72fdb35a0c5b14a0eea84
- evidence_id: source-19
  kind: primary_source
  reference: source:pmc:oneal2017-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/07c0/5573079/7461333ecd6e/zjb9990943870002.jpg
  accessed_at: '2026-12-10T13:40:47Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: 0776abcb53fc6f09633a85c2e158b0fa6dc1d21e18e56f246ffc346bebbfe860
- evidence_id: source-20
  kind: primary_source
  reference: source:pmc:oneal2017-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/07c0/5573079/853ade109fbb/zjb9990943870003.jpg
  accessed_at: '2026-12-10T13:41:01Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: a4fbfd2d94dd155ec9c767d7837de5b2c8b8ed963b2bef96bf74a9a2460bf822
- evidence_id: source-21
  kind: primary_source
  reference: source:pmc:oneal2017-figure4-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/07c0/5573079/4df5b09cf57a/zjb9990943870004.jpg
  accessed_at: '2026-12-10T13:41:15Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: c627450d0b6e6671f8d2cacc382cbeffa90ddf980f4086db59e9933277b68e6f
- evidence_id: source-22
  kind: primary_source
  reference: source:pmc:oneal2017-figure5-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/07c0/5573079/adcbe33e3d7a/zjb9990943870005.jpg
  accessed_at: '2026-12-10T13:41:30Z'
  support: supports
  summary: Original selected figure visually inspected with main-text methods and
    limitations. Predicted models, binding-fragment assays, population band images,
    motion tracking and aggregate averages remain distinct.; Original PMC figure JPEG
  snapshot_sha256: 288779f72057a1d1e88cdb194d9f73c6323f694f0bbeb27a8e68af800c514016
- evidence_id: source-23
  kind: database
  reference: source:ena:AY584240-embl
  locator: https://www.ebi.ac.uk/ena/browser/api/text/AY584240
  accessed_at: '2026-12-10T13:41:45Z'
  support: context_only
  summary: Original Sp7 deposit identifies Tlp1/AAT76671.1 and Q64I05; its complete664-residue
    translation exactly matches the current protein entry. Neighboring genes are distinct.;
    Original ENA EMBL flat-file annotation
  snapshot_sha256: 1ff51f5561b645a4aa2893085b8cbb1f8c400aa98511ca38d1efc5866f2e6f82
- evidence_id: source-24
  kind: database
  reference: source:uniprot:energy-taxis-strain-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T13:42:08Z'
  support: context_only
  summary: Bounded candidate query; negative or off-target results are discovery context,
    not proof that a native entry does not exist.; Original API JSON
  snapshot_sha256: 14efd3e1210fc418d8c6edc9b313f6ddde945fc48334a9a2fd8904531236bb7d
- evidence_id: source-25
  kind: database
  reference: source:uniprot:Q64I05-json
  locator: https://rest.uniprot.org/uniprotkb/Q64I05.json
  accessed_at: '2026-12-10T13:42:30Z'
  support: context_only
  summary: Current native reference identity or proteome/domain scope, not independent
    functional proof. Q64I05 is unreviewed entry79/sequence1 with the exact deposited
    Tlp1 sequence; UP001277471 explicitly identifies ATCC29145. PilZ is a partial
    domain, not whole-receptor identity.; Original API JSON
  snapshot_sha256: c727b574ff4cbbc7a148f7ef3f27f5de479a6f89102da6601e234bc78b857466
- evidence_id: source-26
  kind: database
  reference: source:uniprot:UP001277471-json
  locator: https://rest.uniprot.org/proteomes/UP001277471
  accessed_at: '2026-12-10T13:43:23Z'
  support: context_only
  summary: Current native reference identity or proteome/domain scope, not independent
    functional proof. Q64I05 is unreviewed entry79/sequence1 with the exact deposited
    Tlp1 sequence; UP001277471 explicitly identifies ATCC29145. PilZ is a partial
    domain, not whole-receptor identity.; Original API JSON
  snapshot_sha256: ed57b13208ab8ec2b6421bd66d81b63ee4c168db7d8909dc80d9d06a5fa30103
- evidence_id: source-27
  kind: database
  reference: source:interpro:IPR009875-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR009875/
  accessed_at: '2026-12-10T13:43:37Z'
  support: context_only
  summary: Current native reference identity or proteome/domain scope, not independent
    functional proof. Q64I05 is unreviewed entry79/sequence1 with the exact deposited
    Tlp1 sequence; UP001277471 explicitly identifies ATCC29145. PilZ is a partial
    domain, not whole-receptor identity.; Original API JSON
  snapshot_sha256: 0a6432fbe44976e9b4d412055dd759077d9d1d40bfb7bf69dd99645c25578718
- evidence_id: source-28
  kind: database
  reference: source:chebi:CHEBI49537-html
  locator: https://www.ebi.ac.uk/chebi/CHEBI:49537
  accessed_at: '2026-12-10T14:10:28Z'
  support: context_only
  summary: Native c-di-GMP reference identity, formula and conjugate-acid relationship
    inspected for the existing curated CHEBI:49537 mapping. The neutral reference
    structure is not a measurement of cellular or assay protonation.; Original ChEBI
    entity HTML
  snapshot_sha256: 2ae38c82badc2b69dfddd22c00d360ed1339e62169a5850be6e33ac3869d9218
assessments:
- assessment_id: transport-information
  area: graph
  topic: Electron transport as behavioral information
  outcome: supported
  summary: Original metabolic controls, respiratory inhibition and transient ascorbate/TMPD
    bypass support locomotor regulation beyond motor power. The bypass is transient;
    redox-state versus ion-motive-force sensing remains unresolved. CytN effects depend
    on aeration, PHB and growth phase covary, and capillary aerotaxis can confound
    apparent substrate attraction. The pathway cartoon is not direct measurement of
    every reaction.
  target_ids:
  - traitmech:000590
  evidence_ids:
  - source-2
  - source-7
  - source-8
- assessment_id: receptor-contribution
  area: graph
  topic: Mutant and complementation evidence
  outcome: supported
  summary: SG323 is an insertion mutant with residual taxis and reported baseline
    swimming/growth controls. Swarm diameter includes growth, and fructose differs
    among assays. Complementation is supplied by the later primary study. The two
    studies report different directions of mutant band displacement; no universal
    direction is assigned. Root colonization is not encoded as exclusive chemotactic
    mediation or host specificity.
  target_ids:
  - traitmech:000590
  evidence_ids:
  - source-1
  - source-11
  - source-4
  - source-5
- assessment_id: binding-and-output
  area: graph
  topic: Fragment binding and qualified cellular response
  outcome: supported
  summary: Purified MBP fusion binding and ligand-binding variants directly support
    the C-terminal-region interaction. The measured affinity is not intact-receptor
    occupancy. Variant baseline speed/reversal bias and reported abundance/degradation
    constrain cellular interpretation. Air addition and removal differ, and a main-table
    Che-background comparison retains a response in a binding-defective variant. No
    complete Che1/other-pathway split or individual phosphotransfer chain is certified
    from unavailable supplementary originals.
  target_ids:
  - traitmech:000590
  evidence_ids:
  - source-11
  - source-14
  - source-15
  - source-16
- assessment_id: second-messenger-modulation
  area: graph
  topic: Modulation rather than a direct intracellular taxis cue
  outcome: supported
  summary: Optogenetic perturbations, light/vector controls, response timing and complementation
    support c-di-GMP-dependent receptor contribution. The tested steady-state pulses
    do not directly evoke speed/reversal responses. Global perturbations can affect
    other receptors; the vector changes baseline speed. Tlp1 mutants retain taxis.
    Timing, initial atmosphere and genetic background prevent a universal monotonic
    motility rule. Carbon-history results do not isolate exclusive c-di-GMP mediation.
  target_ids:
  - traitmech:000590
  evidence_ids:
  - source-17
  - source-19
  - source-20
  - source-21
  - source-22
- assessment_id: native-reference
  area: grounding
  topic: Exact deposited-sequence identity and partial-domain scope
  outcome: supported
  summary: Original Sp7 deposit AY584240 identifies Tlp1/AAT76671.1 and Q64I05. The
    complete 664-residue translation exactly matches the active unreviewed UniProt
    entry 79/sequence 1, now named Cache domain-containing protein with locus SIM66_30110.
    The reference-proteome API independently identifies ATCC 29145/taxon 192. Earlier
    negative or off-target searches are bounded discovery context. Later stocks/plasmids
    were not independently sequenced. PilZ and other domain annotations do not identify
    whole named Tlp1, and similarly named proteins in other taxa are not equated.
  target_ids:
  - traitmech:000590
  evidence_ids:
  - source-23
  - source-25
  - source-26
  - source-27
- assessment_id: chemical-reference
  area: grounding
  topic: Existing curated chemical mapping and protonation boundary
  outcome: supported
  summary: First full QC detected an unapplied existing mapping on the new c-di-GMP
    node. The original ChEBI entity page confirms CHEBI:49537, its neutral reference
    formula and its conjugate-base relationship to CHEBI:58805. Applying that curated
    mapping does not establish cellular protonation or local receptor occupancy. The
    failed first QC is retained; the corrected state passed the repeated full gate
    and a strengthened private canary.
  target_ids:
  - traitmech:000590
  evidence_ids:
  - source-28
- assessment_id: measurement-and-provenance
  area: evidence
  topic: Spatial inference, replication and access limits
  outcome: supported
  summary: Temporal swimming control and spatial migration are connected by an explicit
    cross-assay mechanism inference. Bands and image intensity do not measure local
    oxygen, ATP or individual trajectories. Video frames/cell counts differ from biological
    replicates; metabolite and behavioral growth media differ. Original main texts/tables
    and selected figures were inspected. Failed supplementary downloads are excluded;
    textual inconsistencies are not converted into quantitative claims. Actual source
    hashes and library receipts establish durable local provenance with truthful pending
    publication status.
  target_ids:
  - traitmech:000590
  evidence_ids:
  - source-2
  - source-1
  - source-11
  - source-17
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide scientific
  completion is implied.
- Representative Sp7 mechanism only; the primary molecular coupling from electron
  transport to Tlp1, other receptors, other taxa and full phosphorelay chemistry remain
  unresolved.
- Direct ligand binding was measured with a C-terminal fusion; cellular variants and
  global perturbations do not exhaustively isolate receptor occupancy or exclusive
  mediation.
- Spatial coupling is a bounded cross-assay inference. Baseline motor behavior, assay
  timing, growth conditions and population measurements limit quantitative interpretation.
- Original selected figures were inspected; the 2004 root image and later supplementary
  originals were not. No raw-data reanalysis was performed.
- Current native reference identity matches the original deposited sequence, but later
  laboratory stocks and constructs were not independently sequence-verified.
- Original rights and actual library receipts are preserved. Pending Drive publication
  is not called shared; no paid call, author contact or access-control bypass was
  made.
links:
- research/energy_taxis-causal-curation-2026-12-10.md
- research/energy_taxis-causal-sources-2026-12-10.json
- history/records/energy_taxis/2026-12-10T135310Z-codex-618654.yaml
- history/records/energy_taxis/2026-12-10T141320Z-codex-e4d1dc.yaml
tags:
- microbiology
- energy-taxis
- causal-graphs
```
