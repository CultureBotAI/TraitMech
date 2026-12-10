# Representative Aer/Tsr aerotaxis mechanism review

- Review: 20261210T120413Z-aerotaxis-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T11:02:47Z
- Finished UTC: 2026-12-10T12:04:13Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

A primary-evidence E. coli graph separates Aer-bound FAD state, coupled CheA/CheY phosphotransfer, motor switching and oxygen-directed migration, with a parallel Tsr-associated behavioral contribution. Physiological redox partners and direct Tsr sensing chemistry remain bounded gaps.

## Scope And Provenance

All nodes and edges of the new graph, two native protein examples, qualified K12 canonical anchor and new discussion. Definition, mapping status, older citations and unnamed Burkholderia example remain unchanged context.

Selection: Live inspection found no graph in this microbiological trait. Primary genetic, biochemical and motor studies were compared with the existing molecular-evidence and isolate-grounding discussion.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2559f2327d0957b3e38d82d6fe472269671fee53.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000589 | data/traits/physiology/aerotaxis.yaml | maintained | aerotaxis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-graphs | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-predicate-domains | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-snippets | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-uniprot | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| ground-nodes | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| ground-predicates | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-proposals | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| check-biolink-coverage | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| gen-pages | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| gen-discussions-data | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| validate-history | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| validate-products | passed | True | traitmech:000589 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| Source and graph canary | passed | True | traitmech:000589 | Fifteen graph/protein excerpts match the acquired sources. Isolated graph, predicate, snippet and protein/taxon checks pass. The initially vague Tsr excerpt was replaced with the primary transducer statement. The first corpus audit detected a node-ID type collision; guarded alignment to the existing chey_phosphorylation_state concept resolved it. Failed receipts are retained. |
| Full repository QC | passed | True | traitmech:000589 | Full QC passed on committed source and regenerated products. |

## Scientific And Domain Assessments

### Receptor, cofactor state and coupled reaction

graph: supported. Targets: traitmech:000589.

aer and chea_chew contribute/enable phosphotransfer, aer_fad_state modulates it and chey supplies substrate. Recombinant His-tagged Aer nanodiscs, chemical reduction, spectra and radiolabeled CheY support the branch. ASQ reduces activity and reoxidation recovers a majority, not all. Dithionite controls, construct scope and the difference between coupled phosphotransfer and isolated autophosphorylation are retained.

### State, switching competence and movement

graph: supported. Targets: traitmech:000589.

phosphotransfer supplies chey_phosphorylation_state, which promotes clockwise_switching; motor_switch enables switching and switching modulates run_tumble. Separate binding, D57A, full-length FliM mutant, liquid-swimming and tethered-motor assays support the synthesis. Native total CheY is distinct from phosphorylation state and fusion proteins. No atomic trajectory, precise stoichiometry or simultaneous all-motor measurement is claimed.

### Temporal response versus directional phenotype

evidence: supported. Targets: traitmech:000589.

oxygen_conditions modulate run_tumble and provide the spatial context for oxygen_biased_migration; movement contributes to migration, which confers the trait. Receptor perturbations were tested in separate temporal motion-analysis and spatial capillary assays. Bands are not inferred from growth or respiration alone, no single-cell oxygen tracking is claimed, and no universal preferred oxygen concentration is assigned.

### Parallel receptor contribution without invented sensing chemistry

scope: supported. Targets: traitmech:000589.

tsr contributes to oxygen-dependent run_tumble behavior based on single/double mutants and plasmid rescue. Neither receptor is universally necessary alone. PMF/behavior comparisons use separate assays and media; tsr-7021 flanking deletions and later in-frame controls are distinguished. NDH1 and terminal oxidase effects do not become universal requirements. Direct proton binding, exact native electron partners and stable hydroquinone signaling are not encoded.

### Native reference versus domain and experimental construct

grounding: supported. Targets: traitmech:000589.

P50466 and P02942 are reviewed native K12 taxon83333/proteomeUP000000625 references, entry186/210 and sequence1/2. The primary paper explicitly identifies P50466. References are not every derivative allele, deletion, tagged protein or truncated PAS-GVV mutant. IPR004090 is broad receptor-family context. Five protein/assembly nodes remain reviewed label-only; two native examples match the qualified K12 canonical anchor.

### Source provenance and scope of inspected data

evidence: supported. Targets: traitmech:000589.

Bibikov original five-page PDF and original PMC articles/selected figures were inspected. Maschmann was initially read through saved CBORG Tavily extraction; the original PDF and Figure 5 were subsequently recovered through the documented PMC Cloud Service, digest-verified, and used to check key Results, Table 2 and Methods. Its native/full-length and engineered-PAS experiments are distinguished. Failed access receipts and a Y111C prose/table discrepancy are retained. Detailed later structural work is outside this graph, not declared nonexistent.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1073/pnas.94.20.10541; https://pmc.ncbi.nlm.nih.gov/articles/PMC23396/ | supports | Primary Aer/Tsr single/double-mutant and complementation responses; spatial and temporal assays distinguished; Original PMC HTML |
| source-2 | doi:10.1111/j.1365-2958.2006.05411.x; https://pmc.ncbi.nlm.nih.gov/articles/PMC1858650/ | context_only | Context for respiratory and PMF scope limits; separate media/assays and deletion-flank controls retained; Original PMC HTML |
| source-3 | doi:10.1074/jbc.C116.757492; https://pmc.ncbi.nlm.nih.gov/articles/PMC5207056/ | supports | Primary reconstituted Aer redox-dependent CheA-to-CheY phosphotransfer, not native single-cell oxygen tracking; Original PMC HTML |
| source-4 | doi:10.1128/jb.179.12.4075-4079.1997; https://chemotaxis.biology.utah.edu/publications/PDFs/Bibikov%20et%20al%2C%201997.pdf | context_only | Primary Aer deletion/complementation and membrane-associated FAD evidence; five publication pages visually inspected; Original author-hosted publication PDF |
| source-5 | source:pmc:rebbapragada1997-figure2-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/229b/23396/479ff414e1a5/pq1971394002.jpg | supports | Inspected spatial and temporal receptor-mutant phenotypes; Original source figure JPEG |
| source-6 | source:pmc:edwards2006-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ce62/1858650/7d6809dae476/nihms-17595-0003.jpg | context_only | Inspected PMF/behavior genotype comparison; not simultaneous cellular measurements; Original source figure JPEG |
| source-7 | source:pmc:edwards2006-figure5-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ce62/1858650/057248ff6003/nihms-17595-0005.jpg | context_only | Inspected respiratory-mutant capillary bands; no universal NDH1/cytochrome requirement; Original source figure JPEG |
| source-8 | source:pmc:samanta2016-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/57ab/5207056/a4d09af92945/zbc0011758200003.jpg | supports | Inspected redox spectra, phosphotransfer output and incomplete reoxidation recovery; Original source figure JPEG |
| source-9 | source:cborg-tavily:maschmann2022-markdown-json; https://pmc.ncbi.nlm.nih.gov/articles/PMC9668731/ | context_only | Context for DOI:10.1016/j.jbc.2022.102598: full-length nanodisc redox/overexpression ENDOR versus engineered PAS-GVV structure; unresolved physiological donor and third-state constraints; Preserved CBORG Tavily MCP response with extracted full text; not original publisher HTML/PDF |
| source-10 | source:uniprot:P50466-json; https://rest.uniprot.org/uniprotkb/P50466.json | context_only | Native reviewed K12 reference identity and version, not experimental-derivative or construct identity; Original public API JSON |
| source-11 | source:uniprot:P02942-json; https://rest.uniprot.org/uniprotkb/P02942.json | context_only | Native reviewed K12 reference identity and version, not experimental-derivative or construct identity; Original public API JSON |
| source-12 | source:uniprot:aerotaxis-proteins-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Native Aer/Tsr candidate discovery; Original public API JSON |
| source-13 | source:pmc:sarkar2010-figure3-jpeg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9381/2889077/ba838476bbcb/pnas.1000935107fig03.jpg | supports | Inspected binding and soft-agar panel; not an image of a direct liquid-swimming assay; Original source figure JPEG |
| source-14 | doi:10.1073/pnas.1000935107; https://pmc.ncbi.nlm.nih.gov/articles/PMC2889077/ | supports | Primary CheY/switch binding and motor-direction experiments; Original PMC HTML |
| source-15 | source:interpro:IPR004090-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004090/ | context_only | Component identity only; no component identifier stands for an aggregate; Original public API JSON |
| source-16 | doi:10.1016/j.jbc.2022.102598; https://pmc-oa-opendata.s3.amazonaws.com/PMC9668731.1/PMC9668731.1.pdf | context_only | Original publication recovered after tool extraction; key redox Results, Table 2 and Methods checked against the PDF; Original PMC Cloud Service publication PDF |
| source-17 | source:pmc:maschmann2022-figure5-jpeg; https://pmc-oa-opendata.s3.amazonaws.com/PMC9668731.1/gr5.jpg | context_only | Original redox titration and replicate data visually inspected; Original source figure JPEG |
| source-18 | source:pmc-cloud:PMC9668731-metadata-json; https://pmc-oa-opendata.s3.amazonaws.com/PMC9668731.1/PMC9668731.1.json | context_only | Official article identity, license and source-object MD5 digests verified on download; Original public API JSON |

## Limits And Additional Notes

- Curator self-review only; no independent or human approval and no corpus-wide scientific completion is implied.
- Representative E. coli pathway assembled across different strains and assays; not a universal oxygen sensor, aerotaxis apparatus or single simultaneously measured causal chain.
- Physiological Aer electron donor/oxidant and any third cofactor signaling state are unassigned. Direct Tsr sensing chemistry and native single-cell oxygen/redox/motor coupling need further evidence.
- Selected source sections and original figures were inspected; unselected supplementary data and raw experiments were not independently reanalyzed.
- Definition, mapping status, old record-level evidence and unnamed Burkholderia example remain unchanged. The pre-existing combined molecular/isolate discussion stays open for its unresolved remainder.
- Original rights and actual library receipts are preserved. Pending Drive publication is not reported as shared; no author request or paid call was made. Raw experimental data were not independently reanalyzed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T120413Z-aerotaxis-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Representative Aer/Tsr aerotaxis mechanism review
started_at: '2026-12-10T11:02:47Z'
finished_at: '2026-12-10T12:04:13Z'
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
summary: A primary-evidence E. coli graph separates Aer-bound FAD state, coupled CheA/CheY
  phosphotransfer, motor switching and oxygen-directed migration, with a parallel
  Tsr-associated behavioral contribution. Physiological redox partners and direct
  Tsr sensing chemistry remain bounded gaps.
source:
  git_revision: 2559f2327d0957b3e38d82d6fe472269671fee53
  state: git_commit
  inputs:
  - path: data/traits/physiology/aerotaxis.yaml
    sha256: 405d9bd8fbba79af793d84b7db1a4b3b156f68a92207405b1760b70d389c1c08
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
  - path: history/records/aerotaxis/2026-12-10T114423Z-codex-3238f1.yaml
    sha256: fb6e6d174c3cf5797db2f57933b343d0084cc68fa47157606725732d458c558d
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/aerotaxis-causal-curation-2026-12-10.md
    sha256: 9a3f464c08a96c865d133bca8b5adbcd6f3ff57d4d8c037540a3ec1b7d40bc0d
    role: context
  - path: research/aerotaxis-causal-sources-2026-12-10.json
    sha256: c985b7ca45d763bf07ed73e2350c713aa1bac441fdbdd67c4b07db2804a1555d
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All nodes and edges of the new graph, two native protein examples,
    qualified K12 canonical anchor and new discussion. Definition, mapping status,
    older citations and unnamed Burkholderia example remain unchanged context.
  selection: Live inspection found no graph in this microbiological trait. Primary
    genetic, biochemical and motor studies were compared with the existing molecular-evidence
    and isolate-grounding discussion.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000589
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this scientific review.
targets:
- target_id: traitmech:000589
  path: data/traits/physiology/aerotaxis.yaml
  label: aerotaxis
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/aerotaxis.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just validate-strict data/traits/physiology/aerotaxis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just audit-uniprot --merge-existing --accession P50466 --accession P02942
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - traitmech:000589
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Source and graph canary
  status: passed
  required: true
  summary: Fifteen graph/protein excerpts match the acquired sources. Isolated graph,
    predicate, snippet and protein/taxon checks pass. The initially vague Tsr excerpt
    was replaced with the primary transducer statement. The first corpus audit detected
    a node-ID type collision; guarded alignment to the existing chey_phosphorylation_state
    concept resolved it. Failed receipts are retained.
  target_ids:
  - traitmech:000589
  command: uv run python .temp/causal-20261210/check_aerotaxis_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on committed source and regenerated products.
  target_ids:
  - traitmech:000589
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1073/pnas.94.20.10541
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC23396/
  accessed_at: '2026-12-10T11:03:32.172477Z'
  support: supports
  summary: Primary Aer/Tsr single/double-mutant and complementation responses; spatial
    and temporal assays distinguished; Original PMC HTML
  snapshot_sha256: ef79d899ee3f0d82a01766367a681c09c866d02abc7d238852d9c6cb8afdae72
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1111/j.1365-2958.2006.05411.x
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC1858650/
  accessed_at: '2026-12-10T11:07:23.526669Z'
  support: context_only
  summary: Context for respiratory and PMF scope limits; separate media/assays and
    deletion-flank controls retained; Original PMC HTML
  snapshot_sha256: e43372121b0b15854302c8583562c9ebaf74b065eaa2f517fa1172c21f39afee
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1074/jbc.C116.757492
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC5207056/
  accessed_at: '2026-12-10T11:16:55.784264Z'
  support: supports
  summary: Primary reconstituted Aer redox-dependent CheA-to-CheY phosphotransfer,
    not native single-cell oxygen tracking; Original PMC HTML
  snapshot_sha256: b8f92d874e4e2d8f2f23444ac8cee2e28c54cac77f6b30de6ee69759eb9e03e4
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/jb.179.12.4075-4079.1997
  locator: https://chemotaxis.biology.utah.edu/publications/PDFs/Bibikov%20et%20al%2C%201997.pdf
  accessed_at: '2026-12-10T11:04:06.682675Z'
  support: context_only
  summary: Primary Aer deletion/complementation and membrane-associated FAD evidence;
    five publication pages visually inspected; Original author-hosted publication
    PDF
  snapshot_sha256: 8929a7cfeb0d77884fdc4a0fb52243d6a62edd164e919dc66c7f0432d2c94f71
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:rebbapragada1997-figure2-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/229b/23396/479ff414e1a5/pq1971394002.jpg
  accessed_at: '2026-12-10T11:05:16.474583Z'
  support: supports
  summary: Inspected spatial and temporal receptor-mutant phenotypes; Original source
    figure JPEG
  snapshot_sha256: f80d4d6dfac45ab4d27461afb6501a48a471f62db23ac67611aff98967c5424a
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:edwards2006-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ce62/1858650/7d6809dae476/nihms-17595-0003.jpg
  accessed_at: '2026-12-10T11:11:06.682215Z'
  support: context_only
  summary: Inspected PMF/behavior genotype comparison; not simultaneous cellular measurements;
    Original source figure JPEG
  snapshot_sha256: 0551e00f4bac066c40459eda55b5ae26d2c95a8dda4386303db393cb023fcfc5
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:edwards2006-figure5-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ce62/1858650/057248ff6003/nihms-17595-0005.jpg
  accessed_at: '2026-12-10T11:11:07.158785Z'
  support: context_only
  summary: Inspected respiratory-mutant capillary bands; no universal NDH1/cytochrome
    requirement; Original source figure JPEG
  snapshot_sha256: b41349c67a5da4d1d2b5b0b70353bfc7aeb5bd40889e9e00e5bd7810784b4bd4
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:samanta2016-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/57ab/5207056/a4d09af92945/zbc0011758200003.jpg
  accessed_at: '2026-12-10T11:17:39.335276Z'
  support: supports
  summary: Inspected redox spectra, phosphotransfer output and incomplete reoxidation
    recovery; Original source figure JPEG
  snapshot_sha256: a541c9d7f946238ec93e054fcde0ab74529d19b50fa1d0d6b809340c031b3f3a
- evidence_id: source-9
  kind: primary_source
  reference: source:cborg-tavily:maschmann2022-markdown-json
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC9668731/
  accessed_at: '2026-12-10T11:14:27.099759Z'
  support: context_only
  summary: 'Context for DOI:10.1016/j.jbc.2022.102598: full-length nanodisc redox/overexpression
    ENDOR versus engineered PAS-GVV structure; unresolved physiological donor and
    third-state constraints; Preserved CBORG Tavily MCP response with extracted full
    text; not original publisher HTML/PDF'
  snapshot_sha256: 6bc61f9798f046fc87726efd6c63e2a6b8f37179ace8adc8f126c91967d27019
- evidence_id: source-10
  kind: database
  reference: source:uniprot:P50466-json
  locator: https://rest.uniprot.org/uniprotkb/P50466.json
  accessed_at: '2026-12-10T11:18:20.813537Z'
  support: context_only
  summary: Native reviewed K12 reference identity and version, not experimental-derivative
    or construct identity; Original public API JSON
  snapshot_sha256: fee11e759417aae6f8cfe0e35e1c6cb252944ce1755cf6d315329dcd43b02334
- evidence_id: source-11
  kind: database
  reference: source:uniprot:P02942-json
  locator: https://rest.uniprot.org/uniprotkb/P02942.json
  accessed_at: '2026-12-10T11:18:21.804166Z'
  support: context_only
  summary: Native reviewed K12 reference identity and version, not experimental-derivative
    or construct identity; Original public API JSON
  snapshot_sha256: 68b65b7ff1a0ea58a4d097ae4f8e1357863ffd968db6ab7661b04401a0783ac9
- evidence_id: source-12
  kind: database
  reference: source:uniprot:aerotaxis-proteins-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T11:06:32.024493Z'
  support: context_only
  summary: Native Aer/Tsr candidate discovery; Original public API JSON
  snapshot_sha256: e93fe1547f3f3c93da4d1e3cdd6836f134d13875ca8ab0a9e452e1a8c2e29ac5
- evidence_id: source-13
  kind: primary_source
  reference: source:pmc:sarkar2010-figure3-jpeg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9381/2889077/ba838476bbcb/pnas.1000935107fig03.jpg
  accessed_at: '2026-12-10T09:36:09.484640Z'
  support: supports
  summary: Inspected binding and soft-agar panel; not an image of a direct liquid-swimming
    assay; Original source figure JPEG
  snapshot_sha256: f05331f690897794656803656c40860ae27c44b6c8cef7114e97866a989905fe
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1073/pnas.1000935107
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2889077/
  accessed_at: '2026-12-10T09:22:26.630758Z'
  support: supports
  summary: Primary CheY/switch binding and motor-direction experiments; Original PMC
    HTML
  snapshot_sha256: 88ad417a967e15b350ebe342d7a59679bd3c3f655a88782a96cd9e9ed6e1483e
- evidence_id: source-15
  kind: database
  reference: source:interpro:IPR004090-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR004090/
  accessed_at: '2026-12-10T10:37:57.038482Z'
  support: context_only
  summary: Component identity only; no component identifier stands for an aggregate;
    Original public API JSON
  snapshot_sha256: ee61ebc5b50e101956335581974e08e4ceebd4a29f558dc3b74f445581b3c957
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1016/j.jbc.2022.102598
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9668731.1/PMC9668731.1.pdf
  accessed_at: '2026-12-10T11:31:04.754058Z'
  support: context_only
  summary: Original publication recovered after tool extraction; key redox Results,
    Table 2 and Methods checked against the PDF; Original PMC Cloud Service publication
    PDF
  snapshot_sha256: e3083ce566aae224f35e1e616f3e49f8dd6ea044189698a4f90b2238cb32bf4e
- evidence_id: source-17
  kind: primary_source
  reference: source:pmc:maschmann2022-figure5-jpeg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9668731.1/gr5.jpg
  accessed_at: '2026-12-10T11:31:06.011434Z'
  support: context_only
  summary: Original redox titration and replicate data visually inspected; Original
    source figure JPEG
  snapshot_sha256: 6b7433bef284a8f1c52348374e08e81ed78fe320387245cb5d59fd6fbc11a13b
- evidence_id: source-18
  kind: database
  reference: source:pmc-cloud:PMC9668731-metadata-json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC9668731.1/PMC9668731.1.json
  accessed_at: '2026-12-10T11:30:39.685341Z'
  support: context_only
  summary: Official article identity, license and source-object MD5 digests verified
    on download; Original public API JSON
  snapshot_sha256: f669aba033fab99d27df8e998fa7fec82eb3a61465e8b43c16c4b6de68fb76d8
assessments:
- assessment_id: aer-redox-phosphotransfer
  area: graph
  topic: Receptor, cofactor state and coupled reaction
  outcome: supported
  summary: aer and chea_chew contribute/enable phosphotransfer, aer_fad_state modulates
    it and chey supplies substrate. Recombinant His-tagged Aer nanodiscs, chemical
    reduction, spectra and radiolabeled CheY support the branch. ASQ reduces activity
    and reoxidation recovers a majority, not all. Dithionite controls, construct scope
    and the difference between coupled phosphotransfer and isolated autophosphorylation
    are retained.
  target_ids:
  - traitmech:000589
  evidence_ids:
  - source-3
  - source-8
- assessment_id: phosphorylation-motor
  area: graph
  topic: State, switching competence and movement
  outcome: supported
  summary: phosphotransfer supplies chey_phosphorylation_state, which promotes clockwise_switching;
    motor_switch enables switching and switching modulates run_tumble. Separate binding,
    D57A, full-length FliM mutant, liquid-swimming and tethered-motor assays support
    the synthesis. Native total CheY is distinct from phosphorylation state and fusion
    proteins. No atomic trajectory, precise stoichiometry or simultaneous all-motor
    measurement is claimed.
  target_ids:
  - traitmech:000589
  evidence_ids:
  - source-3
  - source-14
  - source-13
- assessment_id: oxygen-response-and-migration
  area: evidence
  topic: Temporal response versus directional phenotype
  outcome: supported
  summary: oxygen_conditions modulate run_tumble and provide the spatial context for
    oxygen_biased_migration; movement contributes to migration, which confers the
    trait. Receptor perturbations were tested in separate temporal motion-analysis
    and spatial capillary assays. Bands are not inferred from growth or respiration
    alone, no single-cell oxygen tracking is claimed, and no universal preferred oxygen
    concentration is assigned.
  target_ids:
  - traitmech:000589
  evidence_ids:
  - source-1
  - source-5
- assessment_id: tsr-and-respiratory-limits
  area: scope
  topic: Parallel receptor contribution without invented sensing chemistry
  outcome: supported
  summary: tsr contributes to oxygen-dependent run_tumble behavior based on single/double
    mutants and plasmid rescue. Neither receptor is universally necessary alone. PMF/behavior
    comparisons use separate assays and media; tsr-7021 flanking deletions and later
    in-frame controls are distinguished. NDH1 and terminal oxidase effects do not
    become universal requirements. Direct proton binding, exact native electron partners
    and stable hydroquinone signaling are not encoded.
  target_ids:
  - traitmech:000589
  evidence_ids:
  - source-1
  - source-2
  - source-6
  - source-7
  - source-16
  - source-17
- assessment_id: native-identity-and-constructs
  area: grounding
  topic: Native reference versus domain and experimental construct
  outcome: supported
  summary: P50466 and P02942 are reviewed native K12 taxon83333/proteomeUP000000625
    references, entry186/210 and sequence1/2. The primary paper explicitly identifies
    P50466. References are not every derivative allele, deletion, tagged protein or
    truncated PAS-GVV mutant. IPR004090 is broad receptor-family context. Five protein/assembly
    nodes remain reviewed label-only; two native examples match the qualified K12
    canonical anchor.
  target_ids:
  - traitmech:000589
  evidence_ids:
  - source-10
  - source-11
  - source-12
  - source-15
  - source-1
- assessment_id: representation-and-source-limits
  area: evidence
  topic: Source provenance and scope of inspected data
  outcome: supported
  summary: Bibikov original five-page PDF and original PMC articles/selected figures
    were inspected. Maschmann was initially read through saved CBORG Tavily extraction;
    the original PDF and Figure 5 were subsequently recovered through the documented
    PMC Cloud Service, digest-verified, and used to check key Results, Table 2 and
    Methods. Its native/full-length and engineered-PAS experiments are distinguished.
    Failed access receipts and a Y111C prose/table discrepancy are retained. Detailed
    later structural work is outside this graph, not declared nonexistent.
  target_ids:
  - traitmech:000589
  evidence_ids:
  - source-4
  - source-16
  - source-17
findings: []
actions: []
limitations:
- Curator self-review only; no independent or human approval and no corpus-wide scientific
  completion is implied.
- Representative E. coli pathway assembled across different strains and assays; not
  a universal oxygen sensor, aerotaxis apparatus or single simultaneously measured
  causal chain.
- Physiological Aer electron donor/oxidant and any third cofactor signaling state
  are unassigned. Direct Tsr sensing chemistry and native single-cell oxygen/redox/motor
  coupling need further evidence.
- Selected source sections and original figures were inspected; unselected supplementary
  data and raw experiments were not independently reanalyzed.
- Definition, mapping status, old record-level evidence and unnamed Burkholderia example
  remain unchanged. The pre-existing combined molecular/isolate discussion stays open
  for its unresolved remainder.
- Original rights and actual library receipts are preserved. Pending Drive publication
  is not reported as shared; no author request or paid call was made. Raw experimental
  data were not independently reanalyzed.
links:
- research/aerotaxis-causal-curation-2026-12-10.md
- research/aerotaxis-causal-sources-2026-12-10.json
- history/records/aerotaxis/2026-12-10T114423Z-codex-3238f1.yaml
tags:
- microbiology
- aerotaxis
- causal-graphs
```
