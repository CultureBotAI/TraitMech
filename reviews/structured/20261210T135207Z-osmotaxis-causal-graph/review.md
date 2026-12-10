# Representative E. coli mild osmotic response and spatial-coupling review

- Review: 20261210T135207Z-osmotaxis-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T13:01:55Z
- Finished UTC: 2026-12-10T13:52:07Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The added graph distinguishes receptor-dependent mild-upshift responses and clockwise motor behavior from large-shock pseudotumbling, with an explicit mechanism inference connecting separate spatial assays.

## Scope And Provenance

All nine nodes and eight edges, three qualified native reference-protein examples, an AW405-qualified K12 canonical example, updated Rosko inspection note and scope discussion. Definition, hierarchy, proposed status and existing abstract evidence are preserved context.

Selection: Live target inspection followed by original primary-source and identity review for the explicitly represented microbiological branch.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d4e34d64cc624c651ffb54b041a2d57c8f620f89.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000592 | data/traits/physiology/osmotaxis.yaml | maintained | osmotaxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000592 | Maintained command passed. Corpus validation does not confer scientific review on other records. |
| Primary excerpts and isolated graph checks | passed | True | traitmech:000592 | 12 graph/protein excerpts verified against original scanned pages or native API fields; isolated graph, predicate, snippet and protein/taxon checks pass. Identity and assay limitations were assessed separately. |
| Full repository QC | passed | True | traitmech:000592 | Full QC passed on the committed source and regenerated products. |

## Scientific And Domain Assessments

### Conditional complementation rather than a universal sensor set

graph: supported. Targets: traitmech:000592.

CP362 plasmid complementation by Tsr, Tar or Trg supports strong mild-upshift responses with retained downstream machinery. Induced expression was checked by Western blot. Individual necessity, native expression levels and direct osmolyte binding are not established. Residual salt responses in the four-receptor deletion and weak Tap complementation prevent treating the represented set as complete. Tap abundance and basal smooth swimming confound sensory interpretation; glycerol can contribute chemical responses.

### True tumbling differs from large-shock pseudotumbling

graph: supported. Targets: traitmech:000592.

The gutted strain lacks the mild response, supporting aggregate chemotaxis-pathway involvement. Tethered-cell observations associate true tumbling with clockwise rotation, while large-shock pseudotumbling occurs after stopping with counterclockwise rotation and can persist without the chemotaxis system. The graph does not claim individual kinase/phosphotransfer measurements. Plasmolysis, bundle failure and mechanosensitive channels remain hypotheses; assay thresholds are not universal.

### Cross-assay motor-to-migration connection

graph: supported. Targets: traitmech:000592.

AW405 spatial clearance/rings, ribitol and varied-solute controls, and nonmotile/mutant patterns support an osmotic migration phenotype. Chemical responses can coexist. Smooth or tumbly mutant baseline behavior complicates loss-of-ring interpretation. The connection to the later receptor/motor experiments is explicitly a mechanism inference across separate assays, not same-cell mediation, a drift law or proof that a uniform-shock endpoint alone is taxis. Plug concentration is not cell-experienced local osmolarity.

### Readout, replication and later motor context

evidence: supported. Targets: traitmech:000592.

Original Li pages include all tables and figures. The 1993 Figure1 range bars summarize two to six experiments and exclude very weakly motile cells through the analysis threshold; the older tracking experiment counts cell-frames rather than cultures. Rosko main text was inspected but original figures/supplement were not. Its motor and DDM strains, uniform-shock assays, viscosity, recovery selection and sealed-capillary oxygen effects remain distinct. Modeled accumulation is not direct spatial evidence and does not supply a new spatial graph edge.

### Native K12 references and broader family grounding

grounding: supported. Targets: traitmech:000592.

AW405 behavior and RP437/CP362 signaling assays use distinct K12 derivatives. Reviewed native Tsr P02942, Tar P07017 and Trg P05704 share taxon83333/proteomeUP000000625, with independently verified names, loci, lengths and versions. Their exact equality to experimental or plasmid alleles is unverified. Protein API citations support identity while primary edge citations support roles. IPR004090 includes these receptors, Tap and related proteins, so all named nodes remain reviewed label-only rather than using a broader family or partial domain as an exact identity.

### Glucose accumulation does not establish an isolated osmotic mechanism

scope: supported. Targets: traitmech:000592.

Selected Figarella original Results/Discussion/Methods and pages7/10 were inspected. L.major LmAQP1 was expressed in L.donovani LdBob; donor and host differ. Glucose-capillary accumulation is not measured swimming speed, mutants retain response, and separate volume recovery does not prove mediation. Chemical versus osmotic specificity is unresolved by that assay alone. No Leishmania molecular graph is added. Existing Leslie/Barros abstract evidence remains context; unavailable or challenge-page acquisitions are not treated as full text.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:pmc:li1988-page9451-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e88b/282770/518691bd54c5/pnas00303-0087.png | supports | Original full article page visually inspected, including Methods, Results, figures, tables and Discussion where present. Spatial gradient, temporal shock and tethered-cell assays remain distinct; mechanistic interpretation and untested hypotheses are bounded explicitly.; Original PMC full-page scan PNG |
| source-2 | source:pmc:li1988-page9452-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e88b/282770/46b6e893818b/pnas00303-0088.png | supports | Original full article page visually inspected, including Methods, Results, figures, tables and Discussion where present. Spatial gradient, temporal shock and tethered-cell assays remain distinct; mechanistic interpretation and untested hypotheses are bounded explicitly.; Original PMC full-page scan PNG |
| source-3 | source:pmc:li1988-page9453-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e88b/282770/e8338a853e7e/pnas00303-0089.png | supports | Original full article page visually inspected, including Methods, Results, figures, tables and Discussion where present. Spatial gradient, temporal shock and tethered-cell assays remain distinct; mechanistic interpretation and untested hypotheses are bounded explicitly.; Original PMC full-page scan PNG |
| source-4 | source:pmc:li1988-page9454-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e88b/282770/a15340f8f14b/pnas00303-0090.png | supports | Original full article page visually inspected, including Methods, Results, figures, tables and Discussion where present. Spatial gradient, temporal shock and tethered-cell assays remain distinct; mechanistic interpretation and untested hypotheses are bounded explicitly.; Original PMC full-page scan PNG |
| source-5 | source:pmc:li1988-page9455-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e88b/282770/b523b6995a2a/pnas00303-0091.png | supports | Original full article page visually inspected, including Methods, Results, figures, tables and Discussion where present. Spatial gradient, temporal shock and tethered-cell assays remain distinct; mechanistic interpretation and untested hypotheses are bounded explicitly.; Original PMC full-page scan PNG |
| source-6 | source:pmc:li1993-page2564-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf68/204557/f1b479d1e220/jbacter00051-0092.png | supports | Original full article page visually inspected, including Methods, Results, figures, tables and Discussion where present. Spatial gradient, temporal shock and tethered-cell assays remain distinct; mechanistic interpretation and untested hypotheses are bounded explicitly.; Original PMC full-page scan PNG |
| source-7 | source:pmc:li1993-page2565-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf68/204557/d0ab5f15aa1d/jbacter00051-0093.png | supports | Original full article page visually inspected, including Methods, Results, figures, tables and Discussion where present. Spatial gradient, temporal shock and tethered-cell assays remain distinct; mechanistic interpretation and untested hypotheses are bounded explicitly.; Original PMC full-page scan PNG |
| source-8 | source:pmc:li1993-page2566-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf68/204557/1cd6f07ad890/jbacter00051-0094.png | supports | Original full article page visually inspected, including Methods, Results, figures, tables and Discussion where present. Spatial gradient, temporal shock and tethered-cell assays remain distinct; mechanistic interpretation and untested hypotheses are bounded explicitly.; Original PMC full-page scan PNG |
| source-9 | source:pmc:li1993-page2567-png; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf68/204557/872f5584d117/jbacter00051-0095.png | supports | Original full article page visually inspected, including Methods, Results, figures, tables and Discussion where present. Spatial gradient, temporal shock and tethered-cell assays remain distinct; mechanistic interpretation and untested hypotheses are bounded explicitly.; Original PMC full-page scan PNG |
| source-10 | source:uniprot:osmotaxis-trg-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Native Trg candidate discovery and reviewed K12 identity, locus b1421/JW1417, taxon83333/proteomeUP000000625,546aa,entry193/sequence3. Exact RP437, AW405 and plasmid allele equivalence is unverified.; Original UniProt API JSON |
| source-11 | source:uniprot:P05704-json; https://rest.uniprot.org/uniprotkb/P05704.json | context_only | Native Trg candidate discovery and reviewed K12 identity, locus b1421/JW1417, taxon83333/proteomeUP000000625,546aa,entry193/sequence3. Exact RP437, AW405 and plasmid allele equivalence is unverified.; Original UniProt API JSON |
| source-12 | source:uniprot:P07017-json; https://rest.uniprot.org/uniprotkb/P07017.json | context_only | Native K12 reference identity only, not exact experimental allele equivalence or an osmotaxis assay.; Original public API or metadata JSON |
| source-13 | source:uniprot:P02942-json; https://rest.uniprot.org/uniprotkb/P02942.json | context_only | Native K12 reference identity only, not exact experimental allele equivalence or an osmotaxis assay.; Original public API JSON |
| source-14 | source:interpro:IPR004090-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004090/ | context_only | Inspected family includes Tar/Tsr/Trg/Tap and related receptors; broader than each named receptor. Partial domains do not ground whole named proteins.; Original public API JSON |
| source-15 | doi:10.1073/pnas.1620945114; https://pmc.ncbi.nlm.nih.gov/articles/PMC5617246/ | supports | All main Results/Discussion/Methods inspected. Original figures and supplement not inspected. Uniform-shock motor and DDM assays and proposed/model accumulation are context, not direct spatial migration evidence.; Original PMC article HTML |
| source-16 | doi:10.1111/j.1365-2958.2007.05845.x; https://onlinelibrary.wiley.com/doi/10.1111/j.1365-2958.2007.05845.x | supports | LBNL Wiley TDM original; selected osmotaxis/volume Results, Discussion and Methods read and original pages7/10 inspected. Transport/localization figures not fully reviewed. L.major LmAQP1 expressed in L.donovani LdBob affects glucose-capillary accumulation; chemical/osmotic mediation and direct swimming speed are unresolved. No Leishmania molecular graph derived.; Original licensed Wiley TDM PDF; bibliographic source URL shown, original access-route receipt retained privately |

## Limits And Additional Notes

- Curator self-review only; no independent review, human approval or corpus-wide scientific completion is implied.
- Representative E.coli mild-upshift branch, not a universal microbial osmosensor, complete phosphorelay or explanation of large-shock pseudotumbling.
- Motor-to-spatial-migration coupling is an explicit cross-assay mechanism inference; direct same-cell mediation and all baseline motor-bias confounds remain unresolved.
- Native reference sequences do not establish exact experimental alleles. Broader family/domain candidates are not exact named-protein identities.
- All Li original pages were inspected; Rosko original figures/supplement and all Figarella transport/localization figures were not. No raw-data reanalysis was performed.
- Leslie/Barros abstract context and other microbial branches are not newly certified molecular mechanisms. Selected lawful access failures remain explicit.
- Original rights and actual library receipts are preserved. Pending Drive publication is not called shared; no paid call, author contact or access-control bypass was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T135207Z-osmotaxis-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Representative E. coli mild osmotic response and spatial-coupling review
started_at: '2026-12-10T13:01:55Z'
finished_at: '2026-12-10T13:52:07Z'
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
summary: The added graph distinguishes receptor-dependent mild-upshift responses and
  clockwise motor behavior from large-shock pseudotumbling, with an explicit mechanism
  inference connecting separate spatial assays.
source:
  git_revision: d4e34d64cc624c651ffb54b041a2d57c8f620f89
  state: git_commit
  inputs:
  - path: data/traits/physiology/osmotaxis.yaml
    sha256: fedccf07d960c13990b8b8ec75ab81c486ef562abe324bd9351471f42a81ab7a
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
  - path: history/records/osmotaxis/2026-12-10T133147Z-codex-d290a2.yaml
    sha256: 4c585443a8e68232520fbb6933547e754a00d50e3aac066ff9dadc637c8a7360
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/osmotaxis-causal-curation-2026-12-10.md
    sha256: 2329776414f80c9eafed5da6fe2fbb12e4c1cecdde55f59f3e0f477410130c6f
    role: context
  - path: research/osmotaxis-causal-sources-2026-12-10.json
    sha256: 9276f39f326fd677532737bcb659ba7fa317f16f82e0ae1849f9fee8f8f3a79b
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All nine nodes and eight edges, three qualified native reference-protein
    examples, an AW405-qualified K12 canonical example, updated Rosko inspection note
    and scope discussion. Definition, hierarchy, proposed status and existing abstract
    evidence are preserved context.
  selection: Live target inspection followed by original primary-source and identity
    review for the explicitly represented microbiological branch.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000592
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this scientific observation.
targets:
- target_id: traitmech:000592
  path: data/traits/physiology/osmotaxis.yaml
  label: osmotaxis
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/osmotaxis.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000592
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
  - traitmech:000592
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
  - traitmech:000592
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
  - traitmech:000592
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
  - traitmech:000592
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
  - traitmech:000592
  command: just audit-uniprot --merge-existing --accession P07017 --accession P02942
    --accession P05704
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Corpus validation does not confer scientific
    review on other records.
  target_ids:
  - traitmech:000592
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
  - traitmech:000592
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
  - traitmech:000592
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
  - traitmech:000592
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
  - traitmech:000592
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
  - traitmech:000592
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
  - traitmech:000592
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
  - traitmech:000592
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
  - traitmech:000592
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Primary excerpts and isolated graph checks
  status: passed
  required: true
  summary: 12 graph/protein excerpts verified against original scanned pages or native
    API fields; isolated graph, predicate, snippet and protein/taxon checks pass.
    Identity and assay limitations were assessed separately.
  target_ids:
  - traitmech:000592
  command: uv run python .temp/causal-20261210/check_osmotaxis_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on the committed source and regenerated products.
  target_ids:
  - traitmech:000592
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:pmc:li1988-page9451-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e88b/282770/518691bd54c5/pnas00303-0087.png
  accessed_at: '2026-12-10T13:06:51.123128Z'
  support: supports
  summary: Original full article page visually inspected, including Methods, Results,
    figures, tables and Discussion where present. Spatial gradient, temporal shock
    and tethered-cell assays remain distinct; mechanistic interpretation and untested
    hypotheses are bounded explicitly.; Original PMC full-page scan PNG
  snapshot_sha256: 7dfc0db1e650a2667259c988e55cfbeaf63a6a94a5fc80cc89ac3c02479929aa
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:li1988-page9452-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e88b/282770/46b6e893818b/pnas00303-0088.png
  accessed_at: '2026-12-10T13:06:51.582014Z'
  support: supports
  summary: Original full article page visually inspected, including Methods, Results,
    figures, tables and Discussion where present. Spatial gradient, temporal shock
    and tethered-cell assays remain distinct; mechanistic interpretation and untested
    hypotheses are bounded explicitly.; Original PMC full-page scan PNG
  snapshot_sha256: 07d936bd0d83d3b9248f046cc7e6356adf824e60cf7a809f43755c1424f3c2f0
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:li1988-page9453-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e88b/282770/e8338a853e7e/pnas00303-0089.png
  accessed_at: '2026-12-10T13:06:52.088108Z'
  support: supports
  summary: Original full article page visually inspected, including Methods, Results,
    figures, tables and Discussion where present. Spatial gradient, temporal shock
    and tethered-cell assays remain distinct; mechanistic interpretation and untested
    hypotheses are bounded explicitly.; Original PMC full-page scan PNG
  snapshot_sha256: 8675ac35683b16947b70109821a78de022f7d9f718c30cab886a621e73715ba7
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:li1988-page9454-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e88b/282770/a15340f8f14b/pnas00303-0090.png
  accessed_at: '2026-12-10T13:06:52.520905Z'
  support: supports
  summary: Original full article page visually inspected, including Methods, Results,
    figures, tables and Discussion where present. Spatial gradient, temporal shock
    and tethered-cell assays remain distinct; mechanistic interpretation and untested
    hypotheses are bounded explicitly.; Original PMC full-page scan PNG
  snapshot_sha256: 30d4f3e1aabbfd47fb898939e2327466d121c3d4c62eb06df9f81e22dbdc4bcf
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:li1988-page9455-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e88b/282770/b523b6995a2a/pnas00303-0091.png
  accessed_at: '2026-12-10T13:06:53.084883Z'
  support: supports
  summary: Original full article page visually inspected, including Methods, Results,
    figures, tables and Discussion where present. Spatial gradient, temporal shock
    and tethered-cell assays remain distinct; mechanistic interpretation and untested
    hypotheses are bounded explicitly.; Original PMC full-page scan PNG
  snapshot_sha256: 3c3e96a58c6674b4086f482a9c6e3b1030c2c1256f179aac38977509fea5216a
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:li1993-page2564-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf68/204557/f1b479d1e220/jbacter00051-0092.png
  accessed_at: '2026-12-10T13:13:09.722846Z'
  support: supports
  summary: Original full article page visually inspected, including Methods, Results,
    figures, tables and Discussion where present. Spatial gradient, temporal shock
    and tethered-cell assays remain distinct; mechanistic interpretation and untested
    hypotheses are bounded explicitly.; Original PMC full-page scan PNG
  snapshot_sha256: 1779f0851904c395ab389d40119017276eb1c88af945c1451c6633ab8c834462
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:li1993-page2565-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf68/204557/d0ab5f15aa1d/jbacter00051-0093.png
  accessed_at: '2026-12-10T13:13:10.171960Z'
  support: supports
  summary: Original full article page visually inspected, including Methods, Results,
    figures, tables and Discussion where present. Spatial gradient, temporal shock
    and tethered-cell assays remain distinct; mechanistic interpretation and untested
    hypotheses are bounded explicitly.; Original PMC full-page scan PNG
  snapshot_sha256: d4e05cd7f2db8d42df5eaef066ab6d2d16995040bd8a3bc008a0339127f45d3c
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:li1993-page2566-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf68/204557/1cd6f07ad890/jbacter00051-0094.png
  accessed_at: '2026-12-10T13:13:10.821640Z'
  support: supports
  summary: Original full article page visually inspected, including Methods, Results,
    figures, tables and Discussion where present. Spatial gradient, temporal shock
    and tethered-cell assays remain distinct; mechanistic interpretation and untested
    hypotheses are bounded explicitly.; Original PMC full-page scan PNG
  snapshot_sha256: a4a13ee3a5cd8f6d18ed1d1c8ab9b2f228b3b56075d7fedf0f06e6320f72a61d
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:li1993-page2567-png
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf68/204557/872f5584d117/jbacter00051-0095.png
  accessed_at: '2026-12-10T13:13:11.222000Z'
  support: supports
  summary: Original full article page visually inspected, including Methods, Results,
    figures, tables and Discussion where present. Spatial gradient, temporal shock
    and tethered-cell assays remain distinct; mechanistic interpretation and untested
    hypotheses are bounded explicitly.; Original PMC full-page scan PNG
  snapshot_sha256: b44f97ac9f423656e87c784855cb3548da8d3239bd20d7e3438352d44499ad43
- evidence_id: source-10
  kind: database
  reference: source:uniprot:osmotaxis-trg-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T13:19:41Z'
  support: context_only
  summary: Native Trg candidate discovery and reviewed K12 identity, locus b1421/JW1417,
    taxon83333/proteomeUP000000625,546aa,entry193/sequence3. Exact RP437, AW405 and
    plasmid allele equivalence is unverified.; Original UniProt API JSON
  snapshot_sha256: 51dcc0ebf610b5984deecdc44a9fac4735f4c500a5fa01e9746bf20a0878f779
- evidence_id: source-11
  kind: database
  reference: source:uniprot:P05704-json
  locator: https://rest.uniprot.org/uniprotkb/P05704.json
  accessed_at: '2026-12-10T13:19:53Z'
  support: context_only
  summary: Native Trg candidate discovery and reviewed K12 identity, locus b1421/JW1417,
    taxon83333/proteomeUP000000625,546aa,entry193/sequence3. Exact RP437, AW405 and
    plasmid allele equivalence is unverified.; Original UniProt API JSON
  snapshot_sha256: 8310ee2786bc57e8725dd7156b4aa4f2604594520d1ae3a3dd13c05577398410
- evidence_id: source-12
  kind: database
  reference: source:uniprot:P07017-json
  locator: https://rest.uniprot.org/uniprotkb/P07017.json
  accessed_at: '2026-12-10T12:51:22.457276Z'
  support: context_only
  summary: Native K12 reference identity only, not exact experimental allele equivalence
    or an osmotaxis assay.; Original public API or metadata JSON
  snapshot_sha256: 24203cb0a2c7bf07cab29730219b76f3e92b362b77d422e23421b7411a762cee
- evidence_id: source-13
  kind: database
  reference: source:uniprot:P02942-json
  locator: https://rest.uniprot.org/uniprotkb/P02942.json
  accessed_at: '2026-12-10T11:18:21.804166Z'
  support: context_only
  summary: Native K12 reference identity only, not exact experimental allele equivalence
    or an osmotaxis assay.; Original public API JSON
  snapshot_sha256: 68b65b7ff1a0ea58a4d097ae4f8e1357863ffd968db6ab7661b04401a0783ac9
- evidence_id: source-14
  kind: database
  reference: source:interpro:IPR004090-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004090/
  accessed_at: '2026-12-10T10:37:57.038482Z'
  support: context_only
  summary: Inspected family includes Tar/Tsr/Trg/Tap and related receptors; broader
    than each named receptor. Partial domains do not ground whole named proteins.;
    Original public API JSON
  snapshot_sha256: ee61ebc5b50e101956335581974e08e4ceebd4a29f558dc3b74f445581b3c957
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1073/pnas.1620945114
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5617246/
  accessed_at: '2026-12-10T13:04:38.241464Z'
  support: supports
  summary: All main Results/Discussion/Methods inspected. Original figures and supplement
    not inspected. Uniform-shock motor and DDM assays and proposed/model accumulation
    are context, not direct spatial migration evidence.; Original PMC article HTML
  snapshot_sha256: 320e75233f2e9850cdcaee93a0996290ffc927686b295cf8d803705cceec24a6
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1111/j.1365-2958.2007.05845.x
  locator: https://onlinelibrary.wiley.com/doi/10.1111/j.1365-2958.2007.05845.x
  accessed_at: '2026-12-10T13:03:36.705236Z'
  support: supports
  summary: LBNL Wiley TDM original; selected osmotaxis/volume Results, Discussion
    and Methods read and original pages7/10 inspected. Transport/localization figures
    not fully reviewed. L.major LmAQP1 expressed in L.donovani LdBob affects glucose-capillary
    accumulation; chemical/osmotic mediation and direct swimming speed are unresolved.
    No Leishmania molecular graph derived.; Original licensed Wiley TDM PDF; bibliographic
    source URL shown, original access-route receipt retained privately
  snapshot_sha256: 37f0751c5c7d41e1583f22ba81729ec7425c5ac85f1a2df244a878adad124ca7
assessments:
- assessment_id: receptor-contributions
  area: graph
  topic: Conditional complementation rather than a universal sensor set
  outcome: supported
  summary: CP362 plasmid complementation by Tsr, Tar or Trg supports strong mild-upshift
    responses with retained downstream machinery. Induced expression was checked by
    Western blot. Individual necessity, native expression levels and direct osmolyte
    binding are not established. Residual salt responses in the four-receptor deletion
    and weak Tap complementation prevent treating the represented set as complete.
    Tap abundance and basal smooth swimming confound sensory interpretation; glycerol
    can contribute chemical responses.
  target_ids:
  - traitmech:000592
  evidence_ids:
  - source-6
  - source-7
- assessment_id: motor-regimes
  area: graph
  topic: True tumbling differs from large-shock pseudotumbling
  outcome: supported
  summary: The gutted strain lacks the mild response, supporting aggregate chemotaxis-pathway
    involvement. Tethered-cell observations associate true tumbling with clockwise
    rotation, while large-shock pseudotumbling occurs after stopping with counterclockwise
    rotation and can persist without the chemotaxis system. The graph does not claim
    individual kinase/phosphotransfer measurements. Plasmolysis, bundle failure and
    mechanosensitive channels remain hypotheses; assay thresholds are not universal.
  target_ids:
  - traitmech:000592
  evidence_ids:
  - source-6
  - source-7
  - source-8
- assessment_id: spatial-inference
  area: graph
  topic: Cross-assay motor-to-migration connection
  outcome: supported
  summary: AW405 spatial clearance/rings, ribitol and varied-solute controls, and
    nonmotile/mutant patterns support an osmotic migration phenotype. Chemical responses
    can coexist. Smooth or tumbly mutant baseline behavior complicates loss-of-ring
    interpretation. The connection to the later receptor/motor experiments is explicitly
    a mechanism inference across separate assays, not same-cell mediation, a drift
    law or proof that a uniform-shock endpoint alone is taxis. Plug concentration
    is not cell-experienced local osmolarity.
  target_ids:
  - traitmech:000592
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-5
  - source-8
- assessment_id: measurement-boundaries
  area: evidence
  topic: Readout, replication and later motor context
  outcome: supported
  summary: Original Li pages include all tables and figures. The 1993 Figure1 range
    bars summarize two to six experiments and exclude very weakly motile cells through
    the analysis threshold; the older tracking experiment counts cell-frames rather
    than cultures. Rosko main text was inspected but original figures/supplement were
    not. Its motor and DDM strains, uniform-shock assays, viscosity, recovery selection
    and sealed-capillary oxygen effects remain distinct. Modeled accumulation is not
    direct spatial evidence and does not supply a new spatial graph edge.
  target_ids:
  - traitmech:000592
  evidence_ids:
  - source-1
  - source-3
  - source-8
  - source-15
- assessment_id: native-proteins
  area: grounding
  topic: Native K12 references and broader family grounding
  outcome: supported
  summary: AW405 behavior and RP437/CP362 signaling assays use distinct K12 derivatives.
    Reviewed native Tsr P02942, Tar P07017 and Trg P05704 share taxon83333/proteomeUP000000625,
    with independently verified names, loci, lengths and versions. Their exact equality
    to experimental or plasmid alleles is unverified. Protein API citations support
    identity while primary edge citations support roles. IPR004090 includes these
    receptors, Tap and related proteins, so all named nodes remain reviewed label-only
    rather than using a broader family or partial domain as an exact identity.
  target_ids:
  - traitmech:000592
  evidence_ids:
  - source-1
  - source-2
  - source-6
  - source-13
  - source-12
  - source-11
  - source-10
  - source-14
- assessment_id: leishmania-boundary
  area: scope
  topic: Glucose accumulation does not establish an isolated osmotic mechanism
  outcome: supported
  summary: Selected Figarella original Results/Discussion/Methods and pages7/10 were
    inspected. L.major LmAQP1 was expressed in L.donovani LdBob; donor and host differ.
    Glucose-capillary accumulation is not measured swimming speed, mutants retain
    response, and separate volume recovery does not prove mediation. Chemical versus
    osmotic specificity is unresolved by that assay alone. No Leishmania molecular
    graph is added. Existing Leslie/Barros abstract evidence remains context; unavailable
    or challenge-page acquisitions are not treated as full text.
  target_ids:
  - traitmech:000592
  evidence_ids:
  - source-16
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human approval or corpus-wide scientific
  completion is implied.
- Representative E.coli mild-upshift branch, not a universal microbial osmosensor,
  complete phosphorelay or explanation of large-shock pseudotumbling.
- Motor-to-spatial-migration coupling is an explicit cross-assay mechanism inference;
  direct same-cell mediation and all baseline motor-bias confounds remain unresolved.
- Native reference sequences do not establish exact experimental alleles. Broader
  family/domain candidates are not exact named-protein identities.
- All Li original pages were inspected; Rosko original figures/supplement and all
  Figarella transport/localization figures were not. No raw-data reanalysis was performed.
- Leslie/Barros abstract context and other microbial branches are not newly certified
  molecular mechanisms. Selected lawful access failures remain explicit.
- Original rights and actual library receipts are preserved. Pending Drive publication
  is not called shared; no paid call, author contact or access-control bypass was
  made.
links:
- research/osmotaxis-causal-curation-2026-12-10.md
- research/osmotaxis-causal-sources-2026-12-10.json
- history/records/osmotaxis/2026-12-10T133147Z-codex-d290a2.yaml
tags:
- microbiology
- osmotaxis
- causal-graphs
```
