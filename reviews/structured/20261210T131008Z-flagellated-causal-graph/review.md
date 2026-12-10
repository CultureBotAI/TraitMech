# Representative Salmonella flagellar assembly and retention review

- Review: 20261210T131008Z-flagellated-causal-graph
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-10T12:16:22Z
- Finished UTC: 2026-12-10T13:10:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The representative graph separates cap-mediated incorporation and junction-dependent retention of cell-attached flagella from motility regulation. Native references, three family groundings, residual filament phenotypes, replication and construct limits are explicit.

## Scope And Provenance

All nine nodes and nine edges of the replacement graph, four native protein examples, three family groundings, the added qualified LT2 canonical example and new discussion. Existing definition, hierarchy, mapping status, record evidence and previous examples remain unchanged context.

Selection: Live inspection identified motor/signaling-to-morphology edges in a broad graph. Recent primary structural and functional experiments were assessed to replace these with directly observed assembly and retention contributions.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4cb60c9c0586edc6415abfa52e6fdc09d9732cba.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000704 | data/traits/morphology/flagellated.yaml | maintained | flagellated |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-graphs | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-graph-protein-taxa | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-predicate-domains | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-snippets | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-uniprot | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| ground-nodes | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| ground-predicates | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| audit-proposals | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| check-biolink-coverage | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| gen-pages | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| gen-priority-dashboard | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| gen-discussions-data | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| validate-history | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| validate-products | passed | True | METPO:1000704 | Maintained validation or regeneration passed; corpus checks do not confer scientific review on other records. |
| Source and graph canary | passed | True | METPO:1000704 | Thirteen graph/protein excerpts match preserved primary text. Isolated graph, predicate, snippet and protein/taxon checks pass. A first canary flagged a too-short FliC excerpt; its result is retained and the excerpt now describes elongation. Three inspected family groundings and a qualified label-only FliC decision are checked separately from native sequence references. |
| Full repository QC | passed | True | METPO:1000704 | Full QC passed on committed source and regenerated products. |

## Scientific And Domain Assessments

### FliD supports productive incorporation rather than export alone

graph: supported. Targets: METPO:1000704.

The FliD-to-incorporation edge combines original structural ensembles, native-site perturbations, morphology and fractionation. V9R/F440R retain filaments of reduced length and release more monomer; they are not simply nonflagellated. Expression and secretion controls do not prove equal folding or eliminate every regulatory effect. Main Figure4 morphology has three biological replicates; some Extended Data observations have one. Original ED5 antibody labels differ from its caption, and leakage denominators differ between prose and Methods; disputed exact quantities are not encoded.

### FliC and FlgL contributions with construct boundaries

graph: supported. Targets: METPO:1000704.

The FliC/FlgL-to-incorporation edges use domain-binding and interface perturbation together with negative-stain structural phenotypes in complemented LT2 derivatives. Isolated domains and fusion-stabilized 5:5/10:10 complexes do not establish native 5:11 architecture or whole-cap avidity by themselves. TEM is distinct from soft-agar motility. Figure6h axis/caption differences and source residue-number discrepancies preclude disputed exact percentages or labels. Individual imaged cells are not biological replicates.

### Conditional resistance to mechanical breakage

evidence: supported. Targets: METPO:1000704.

FlgK and FlgL contribute to the operational retention process. Original Figure5 compares FlgL I44S/L260S with wild type before and after 40 needle passes across three biological replicates: untreated counts are similar, challenged counts differ. FlgK D519R and the broader ED8 series have one biological replicate, retained explicitly on the edge. Secretion controls and structural interfaces provide context without proving universal necessity, every break site, elastic modulus or torque transmission.

### Assembly and retention lead to observed appendages

scope: supported. Targets: METPO:1000704.

Mechanical challenge modulates retention; incorporation and retention contribute to observed cell-attached filament state; that state anchors the represented morphology. These aggregate operational links do not invent additional molecular reactions or claim either branch alone is sufficient. Monomeric/aggregated FliC signal is not assembled filament. Visible short filaments and reduced swimming can coexist. Motor switching, torque, colony expansion and appendage presence remain distinct; the existing ontology definition and hierarchy are not revised by this graph assessment.

### Ensembles and engineered constructs do not establish a unique native kinetic model

evidence: supported. Targets: METPO:1000704.

All relevant main Methods/Results/Discussion and selected original figures were inspected. Structural ensembles are not time-resolved movies; AlphaFold-initialized fitting and variable local resolution limit atomic interpretation. Structural particle counts are not independent replicates. Species/stage comparisons, hyperflagellation, phase locking, cysteine labels and pulsed expression retain separate scopes. Some enhanced-binding mutants are nonsignificant; partial in-vitro crosslinking plus preserved phenotype does not prove native rigidity is necessary or every cap static. No universal rotation/folding sequence or affinity threshold is encoded. Original Chen supplements were not inspected.

### Native LT2 sequence references versus experimental alleles

grounding: supported. Targets: METPO:1000704.

P06179/FliC, P16328/FliD, P0A1J5/FlgK and P16326/FlgL are individually verified reviewed native LT2 references, taxon99287/proteomeUP000001014, lengths495/467/553/317, entry182/146/116/142 and sequence4/2/2/1. They are not relabeled substitutions, fragments, fusions or tags. Exact equality to every experimental derivative is unverified. A lineage-qualified LT2 canonical example is added while previous canonical examples remain unchanged context.

### Whole-protein families versus domains and broader assignments

grounding: supported. Targets: METPO:1000704.

Inspected InterPro definitions, types, signatures and hierarchies support IPR040026/FliD, IPR002371/FlgK and IPR013384/FlgL. These are whole-protein families rather than complete cap/junction complexes or shared domains. The narrower FliC node remains reviewed label-only because the inspected broader IPR001492 also appears on native FlgL, and terminal-domain entries are not whole FliC. No absence of all possible narrower identifiers is claimed. Context7 had no matching InterPro documentation; official API documentation supplied the acquisition contract.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:pmc:flagellum2025-fig11_esm-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_Fig11_ESM.jpg | supports | Original figure visually inspected with relevant Results, Discussion and Methods. Structural ensembles, native-site substitutions and engineered expression backgrounds remain distinct.; Original source figure JPEG |
| source-2 | source:pmc:flagellum2025-fig14_esm-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_Fig14_ESM.jpg | supports | Original figure visually inspected with relevant Results, Discussion and Methods. Structural ensembles, native-site substitutions and engineered expression backgrounds remain distinct.; Original source figure JPEG |
| source-3 | source:pmc:flagellum2025-fig3_html-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_Fig3_HTML.jpg | supports | Original figure visually inspected with relevant Results, Discussion and Methods. Structural ensembles, native-site substitutions and engineered expression backgrounds remain distinct.; Original source figure JPEG |
| source-4 | source:pmc:flagellum2025-fig4_html-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_Fig4_HTML.jpg | supports | Original figure visually inspected with relevant Results, Discussion and Methods. Structural ensembles, native-site substitutions and engineered expression backgrounds remain distinct.; Original source figure JPEG |
| source-5 | source:pmc:flagellum2025-fig5_html-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_Fig5_HTML.jpg | supports | Original figure visually inspected with relevant Results, Discussion and Methods. Structural ensembles, native-site substitutions and engineered expression backgrounds remain distinct.; Original source figure JPEG |
| source-6 | source:pmc:flagellum2025-fig7_esm-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_Fig7_ESM.jpg | supports | Original figure visually inspected with relevant Results, Discussion and Methods. Structural ensembles, native-site substitutions and engineered expression backgrounds remain distinct.; Original source figure JPEG |
| source-7 | source:pmc:flagellum2025-moesm2_esm-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_MOESM2_ESM.pdf | supports | Original three-page reporting summary visually inspected; structural particle selection and absence of independent structural replicates distinguished from functional assay replicates.; Original reporting-summary PDF |
| source-8 | source:pmc:flagellum2025-moesm4_esm-xlsx; https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_MOESM4_ESM.xlsx | supports | Original supplementary strain/primer workbook retained; selected Table S2 strain rows inspected, including LT2, hyperflagellation, phase-lock, cysteine label and mutant backgrounds. Primer table not reviewed.; Original supplementary workbook |
| source-9 | source:pmc-cloud:PMC12221982-metadata-json; https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/PMC12221982.1.json | context_only | Official article identity and advertised source-object digests; metadata is access provenance, not experimental evidence.; Original public API or metadata JSON |
| source-10 | source:pmc-cloud:PMC12855180-metadata-json; https://pmc-oa-opendata.s3.amazonaws.com/PMC12855180.1/PMC12855180.1.json | context_only | Official article identity and advertised source-object digests; metadata is access provenance, not experimental evidence.; Original public API or metadata JSON |
| source-11 | source:uniprot:P06179-json; https://rest.uniprot.org/uniprotkb/P06179.json | context_only | Native reviewed LT2 reference identity, gene, length, proteome and versions verified; exact experimental derivative/construct sequence equality is not asserted.; Original public API or metadata JSON |
| source-12 | source:uniprot:P16328-json; https://rest.uniprot.org/uniprotkb/P16328.json | context_only | Native reviewed LT2 reference identity, gene, length, proteome and versions verified; exact experimental derivative/construct sequence equality is not asserted.; Original public API or metadata JSON |
| source-13 | source:uniprot:P0A1J5-json; https://rest.uniprot.org/uniprotkb/P0A1J5.json | context_only | Native reviewed LT2 reference identity, gene, length, proteome and versions verified; exact experimental derivative/construct sequence equality is not asserted.; Original public API or metadata JSON |
| source-14 | source:uniprot:P16326-json; https://rest.uniprot.org/uniprotkb/P16326.json | context_only | Native reviewed LT2 reference identity, gene, length, proteome and versions verified; exact experimental derivative/construct sequence equality is not asserted.; Original public API or metadata JSON |
| source-15 | source:uniprot:flagellated-native-proteins-search-json; https://rest.uniprot.org/uniprotkb/search | context_only | Reviewed Salmonella candidate discovery; four LT2 native references individually verified. GET also used size=100, retained here because size is not an allowed structured parameter.; Original public API or metadata JSON |
| source-16 | source:pmc:cap2025-fig3_html-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC12855180.1/41467_2025_67887_Fig3_HTML.jpg | supports | Original figure visually inspected alongside all main Results, Discussion and Methods. Domain NMR, fusion-stabilized structures, plasmid complementation and native context are distinguished; source discrepancies are retained in private notes.; Original source figure JPEG |
| source-17 | source:pmc:cap2025-fig4_html-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC12855180.1/41467_2025_67887_Fig4_HTML.jpg | supports | Original figure visually inspected alongside all main Results, Discussion and Methods. Domain NMR, fusion-stabilized structures, plasmid complementation and native context are distinguished; source discrepancies are retained in private notes.; Original source figure JPEG |
| source-18 | source:pmc:cap2025-fig6_html-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC12855180.1/41467_2025_67887_Fig6_HTML.jpg | supports | Original figure visually inspected alongside all main Results, Discussion and Methods. Domain NMR, fusion-stabilized structures, plasmid complementation and native context are distinguished; source discrepancies are retained in private notes.; Original source figure JPEG |
| source-19 | source:pmc:cap2025-fig7_html-jpg; https://pmc-oa-opendata.s3.amazonaws.com/PMC12855180.1/41467_2025_67887_Fig7_HTML.jpg | supports | Original figure visually inspected alongside all main Results, Discussion and Methods. Domain NMR, fusion-stabilized structures, plasmid complementation and native context are distinguished; source discrepancies are retained in private notes.; Original source figure JPEG |
| source-20 | source:interpro:IPR001492-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001492/ | context_only | Original InterPro family definition, type, member signatures and hierarchy inspected. Broader flagellin-family context; the native FlgL entry also carries this family, so it is not asserted exact for the narrower FliC node.; Original public API or metadata JSON |
| source-21 | source:interpro:IPR040026-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR040026/ | context_only | Original InterPro family definition, type, member signatures and hierarchy inspected. The family denotes the named whole FliD, FlgK or FlgL protein rather than a shared domain or assembled cap/junction.; Original public API or metadata JSON |
| source-22 | source:interpro:IPR002371-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002371/ | context_only | Original InterPro family definition, type, member signatures and hierarchy inspected. The family denotes the named whole FliD, FlgK or FlgL protein rather than a shared domain or assembled cap/junction.; Original public API or metadata JSON |
| source-23 | source:interpro:IPR013384-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013384/ | context_only | Original InterPro family definition, type, member signatures and hierarchy inspected. The family denotes the named whole FliD, FlgK or FlgL protein rather than a shared domain or assembled cap/junction.; Original public API or metadata JSON |
| source-24 | source:europepmc:PMC12221982-fulltext-xml; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12221982/fullTextXML | supports | All relevant main Results, Discussion and Methods read; native-locus and expression variants, structural ensembles, direct morphology and controlled mechanical challenge distinguished.; Original Europe PMC JATS XML |
| source-25 | source:europepmc:PMC12855180-fulltext-xml; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12855180/fullTextXML | supports | All main Results, Discussion and Methods read; domain NMR, fusion-stabilized structures, plasmid complementation and native contextual fits distinguished. Source discrepancies retained; original supplements not inspected.; Original Europe PMC JATS XML |

## Limits And Additional Notes

- Curator self-review only; no independent review, human sign-off or corpus-wide scientific completion is implied.
- Representative LT2-derived cap/junction branch, not complete flagellar biogenesis or a universal bacterial or archaeal appendage mechanism.
- The FlgK mechanical-retention result has one biological replicate and remains explicitly qualified; individual cells or particles do not substitute for independent replication.
- Domain binding, fusion structures, structural ensembles and partial crosslinking do not establish one complete native kinetic cycle, universal rigidity requirement or exact affinity threshold.
- Selected original figures, reporting summary and strain rows were inspected; original Chen supplements and unselected raw data were not independently reanalyzed.
- Source caption, residue-number, denominator and statistical discrepancies are recorded; disputed exact quantities and blanket claims are not propagated.
- Native references are not asserted identical to every experimental allele. FliC remains label-only relative to the inspected candidates.
- Existing definition wording, hierarchy, old evidence and earlier canonical citations are unchanged context; the graph-focused pass does not certify all of them.
- Original rights and actual library receipts are retained. Pending publication is not called shared; no paid call, author contact or access-control bypass was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T131008Z-flagellated-causal-graph
kind: record
repository: culturebotai/TraitMech
title: Representative Salmonella flagellar assembly and retention review
started_at: '2026-12-10T12:16:22Z'
finished_at: '2026-12-10T13:10:08Z'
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
summary: The representative graph separates cap-mediated incorporation and junction-dependent
  retention of cell-attached flagella from motility regulation. Native references,
  three family groundings, residual filament phenotypes, replication and construct
  limits are explicit.
source:
  git_revision: 4cb60c9c0586edc6415abfa52e6fdc09d9732cba
  state: git_commit
  inputs:
  - path: data/traits/morphology/flagellated.yaml
    sha256: 2159a8338d98f0b17758ff66515042489c8651f7dc2fe6f2ac6620a8dfb4d48f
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
  - path: history/records/flagellated/2026-12-10T124901Z-codex-ccb9d9.yaml
    sha256: eea3162e6b8a74c873bb811e1543dba4908d59443b820605fe6b2233df2d3312
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: research/flagellated-causal-curation-2026-12-10.md
    sha256: 7cea549a2d4ae3683c274ea5418d0adfaed355b9956609ad36eee076bd67a378
    role: context
  - path: research/flagellated-causal-sources-2026-12-10.json
    sha256: 7596fbda73a57647f2586d645b2f32fc4e38043c8b6fc6d2e4a0a76011686525
    role: context
  - path: research/traits/morphology/flagellated-deep-research-falcon.md
    sha256: 19efcaab63bf52c5d03897ed132d8d747dc413375b416d1f2870bcd62bb280f7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 46c47fc627b80ccbba1e8ab3fb6f2aee93bc2aef7aaf72fe9aadc3257f2c02dd
    role: context
scope:
  description: All nine nodes and nine edges of the replacement graph, four native
    protein examples, three family groundings, the added qualified LT2 canonical example
    and new discussion. Existing definition, hierarchy, mapping status, record evidence
    and previous examples remain unchanged context.
  selection: Live inspection identified motor/signaling-to-morphology edges in a broad
    graph. Recent primary structural and functional experiments were assessed to replace
    these with directly observed assembly and retention contributions.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000704
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other corpus records
    reason: Outside this scientific observation.
targets:
- target_id: METPO:1000704
  path: data/traits/morphology/flagellated.yaml
  label: flagellated
  kind: maintained
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/morphology/flagellated.yaml
    role: authoritative trait record
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - METPO:1000704
  command: just validate-strict data/traits/morphology/flagellated.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - METPO:1000704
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
  - METPO:1000704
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
  - METPO:1000704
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
  - METPO:1000704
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
  - METPO:1000704
  command: just audit-uniprot --merge-existing --accession P06179 --accession P16328
    --accession P0A1J5 --accession P16326
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained validation or regeneration passed; corpus checks do not confer
    scientific review on other records.
  target_ids:
  - METPO:1000704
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
  - METPO:1000704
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
  - METPO:1000704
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
  - METPO:1000704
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
  - METPO:1000704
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
  - METPO:1000704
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
  - METPO:1000704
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
  - METPO:1000704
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
  - METPO:1000704
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: Source and graph canary
  status: passed
  required: true
  summary: Thirteen graph/protein excerpts match preserved primary text. Isolated
    graph, predicate, snippet and protein/taxon checks pass. A first canary flagged
    a too-short FliC excerpt; its result is retained and the excerpt now describes
    elongation. Three inspected family groundings and a qualified label-only FliC
    decision are checked separately from native sequence references.
  target_ids:
  - METPO:1000704
  command: uv run python .temp/causal-20261210/check_flagellated_preview.py
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: Full repository QC
  status: passed
  required: true
  summary: Full QC passed on committed source and regenerated products.
  target_ids:
  - METPO:1000704
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:pmc:flagellum2025-fig11_esm-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_Fig11_ESM.jpg
  accessed_at: '2026-12-10T12:19:05.406542Z'
  support: supports
  summary: Original figure visually inspected with relevant Results, Discussion and
    Methods. Structural ensembles, native-site substitutions and engineered expression
    backgrounds remain distinct.; Original source figure JPEG
  snapshot_sha256: 9a7f25dc4a95107e9a012aecf65da8b0da2d8504e3ec1554e703282713ae653c
- evidence_id: source-2
  kind: primary_source
  reference: source:pmc:flagellum2025-fig14_esm-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_Fig14_ESM.jpg
  accessed_at: '2026-12-10T12:19:05.925714Z'
  support: supports
  summary: Original figure visually inspected with relevant Results, Discussion and
    Methods. Structural ensembles, native-site substitutions and engineered expression
    backgrounds remain distinct.; Original source figure JPEG
  snapshot_sha256: 0ef63ced9ef47bf80234e59ef8f8781b5b7ee275d865265117662639d1523d27
- evidence_id: source-3
  kind: primary_source
  reference: source:pmc:flagellum2025-fig3_html-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_Fig3_HTML.jpg
  accessed_at: '2026-12-10T12:19:06.683266Z'
  support: supports
  summary: Original figure visually inspected with relevant Results, Discussion and
    Methods. Structural ensembles, native-site substitutions and engineered expression
    backgrounds remain distinct.; Original source figure JPEG
  snapshot_sha256: 2f9ab4947a3fa9e50f38c00a51da4a5bdb207fa22d78318e413919d6ee3236d5
- evidence_id: source-4
  kind: primary_source
  reference: source:pmc:flagellum2025-fig4_html-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_Fig4_HTML.jpg
  accessed_at: '2026-12-10T12:19:07.368694Z'
  support: supports
  summary: Original figure visually inspected with relevant Results, Discussion and
    Methods. Structural ensembles, native-site substitutions and engineered expression
    backgrounds remain distinct.; Original source figure JPEG
  snapshot_sha256: a6feac36c579cb1f8b08cc5e154b4b96ea5b02b503f201fa49b8add293c84bf3
- evidence_id: source-5
  kind: primary_source
  reference: source:pmc:flagellum2025-fig5_html-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_Fig5_HTML.jpg
  accessed_at: '2026-12-10T12:19:08.225518Z'
  support: supports
  summary: Original figure visually inspected with relevant Results, Discussion and
    Methods. Structural ensembles, native-site substitutions and engineered expression
    backgrounds remain distinct.; Original source figure JPEG
  snapshot_sha256: 18c79776089cf2dbfb1a5878687584fe126565090347f6720f57841b30408434
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:flagellum2025-fig7_esm-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_Fig7_ESM.jpg
  accessed_at: '2026-12-10T12:19:08.858595Z'
  support: supports
  summary: Original figure visually inspected with relevant Results, Discussion and
    Methods. Structural ensembles, native-site substitutions and engineered expression
    backgrounds remain distinct.; Original source figure JPEG
  snapshot_sha256: 1bc92bbde6818ddb0262008114180d0d97b1a00bbad6af6aa7f3c5c8933a1e31
- evidence_id: source-7
  kind: primary_source
  reference: source:pmc:flagellum2025-moesm2_esm-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_MOESM2_ESM.pdf
  accessed_at: '2026-12-10T12:19:11.281960Z'
  support: supports
  summary: Original three-page reporting summary visually inspected; structural particle
    selection and absence of independent structural replicates distinguished from
    functional assay replicates.; Original reporting-summary PDF
  snapshot_sha256: c400f72d91f4a63aed757b3c02cd6b1c9060a1ec1eec197d63668b3a910a9cee
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:flagellum2025-moesm4_esm-xlsx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/41564_2025_2037_MOESM4_ESM.xlsx
  accessed_at: '2026-12-10T12:19:11.620963Z'
  support: supports
  summary: Original supplementary strain/primer workbook retained; selected Table
    S2 strain rows inspected, including LT2, hyperflagellation, phase-lock, cysteine
    label and mutant backgrounds. Primer table not reviewed.; Original supplementary
    workbook
  snapshot_sha256: 028e4d60d0562420cdf23ea08972c1a3f9b1e7030c30d111a1e13e79d9fdbf42
- evidence_id: source-9
  kind: database
  reference: source:pmc-cloud:PMC12221982-metadata-json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12221982.1/PMC12221982.1.json
  accessed_at: '2026-12-10T12:19:04.485919Z'
  support: context_only
  summary: Official article identity and advertised source-object digests; metadata
    is access provenance, not experimental evidence.; Original public API or metadata
    JSON
  snapshot_sha256: 123239561faced2c996828181abcf2d8702833ce50e95f092f8ce1b08946f5f2
- evidence_id: source-10
  kind: database
  reference: source:pmc-cloud:PMC12855180-metadata-json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12855180.1/PMC12855180.1.json
  accessed_at: '2026-12-10T12:19:12.063325Z'
  support: context_only
  summary: Official article identity and advertised source-object digests; metadata
    is access provenance, not experimental evidence.; Original public API or metadata
    JSON
  snapshot_sha256: 8d7ed150737d7d668b43cd9c42a68a3e963cbe505864196713af094c6fcd6168
- evidence_id: source-11
  kind: database
  reference: source:uniprot:P06179-json
  locator: https://rest.uniprot.org/uniprotkb/P06179.json
  accessed_at: '2026-12-10T12:21:16.370115Z'
  support: context_only
  summary: Native reviewed LT2 reference identity, gene, length, proteome and versions
    verified; exact experimental derivative/construct sequence equality is not asserted.;
    Original public API or metadata JSON
  snapshot_sha256: 0bbace65d8042767b7e127e07584b49becf380cec474675a382390522071ac56
- evidence_id: source-12
  kind: database
  reference: source:uniprot:P16328-json
  locator: https://rest.uniprot.org/uniprotkb/P16328.json
  accessed_at: '2026-12-10T12:21:17.224984Z'
  support: context_only
  summary: Native reviewed LT2 reference identity, gene, length, proteome and versions
    verified; exact experimental derivative/construct sequence equality is not asserted.;
    Original public API or metadata JSON
  snapshot_sha256: b1c38dcd12df544db4e947e278ba88167b07f06df3da2e620f51a2ac0c74e2b1
- evidence_id: source-13
  kind: database
  reference: source:uniprot:P0A1J5-json
  locator: https://rest.uniprot.org/uniprotkb/P0A1J5.json
  accessed_at: '2026-12-10T12:21:18.087897Z'
  support: context_only
  summary: Native reviewed LT2 reference identity, gene, length, proteome and versions
    verified; exact experimental derivative/construct sequence equality is not asserted.;
    Original public API or metadata JSON
  snapshot_sha256: 8c1e19669a35f8381d9dbf849c23a305f7f0bb1d6e731edc1c6aeef0a13cf4d4
- evidence_id: source-14
  kind: database
  reference: source:uniprot:P16326-json
  locator: https://rest.uniprot.org/uniprotkb/P16326.json
  accessed_at: '2026-12-10T12:21:18.857289Z'
  support: context_only
  summary: Native reviewed LT2 reference identity, gene, length, proteome and versions
    verified; exact experimental derivative/construct sequence equality is not asserted.;
    Original public API or metadata JSON
  snapshot_sha256: cabe43097afb21507e3e119242b7310bce43c2d292338c4657400b5d56dade01
- evidence_id: source-15
  kind: database
  reference: source:uniprot:flagellated-native-proteins-search-json
  locator: https://rest.uniprot.org/uniprotkb/search
  accessed_at: '2026-12-10T12:20:02.352745Z'
  support: context_only
  summary: Reviewed Salmonella candidate discovery; four LT2 native references individually
    verified. GET also used size=100, retained here because size is not an allowed
    structured parameter.; Original public API or metadata JSON
  snapshot_sha256: 45e29a08c2bd5271443cfaf89ff7f45f0510a3adbc403c40defc2ffe9ad6541d
- evidence_id: source-16
  kind: primary_source
  reference: source:pmc:cap2025-fig3_html-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12855180.1/41467_2025_67887_Fig3_HTML.jpg
  accessed_at: '2026-12-10T12:22:26.859527Z'
  support: supports
  summary: Original figure visually inspected alongside all main Results, Discussion
    and Methods. Domain NMR, fusion-stabilized structures, plasmid complementation
    and native context are distinguished; source discrepancies are retained in private
    notes.; Original source figure JPEG
  snapshot_sha256: 58caa7033fe33ab0bf80e874f124428de29490ec6ff538484605fb372fc05304
- evidence_id: source-17
  kind: primary_source
  reference: source:pmc:cap2025-fig4_html-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12855180.1/41467_2025_67887_Fig4_HTML.jpg
  accessed_at: '2026-12-10T12:22:27.538708Z'
  support: supports
  summary: Original figure visually inspected alongside all main Results, Discussion
    and Methods. Domain NMR, fusion-stabilized structures, plasmid complementation
    and native context are distinguished; source discrepancies are retained in private
    notes.; Original source figure JPEG
  snapshot_sha256: b2a42f41033b1f6654f79251c05847b832ae5ac7e091ff2b41f67764cdaa85c2
- evidence_id: source-18
  kind: primary_source
  reference: source:pmc:cap2025-fig6_html-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12855180.1/41467_2025_67887_Fig6_HTML.jpg
  accessed_at: '2026-12-10T12:22:28.276345Z'
  support: supports
  summary: Original figure visually inspected alongside all main Results, Discussion
    and Methods. Domain NMR, fusion-stabilized structures, plasmid complementation
    and native context are distinguished; source discrepancies are retained in private
    notes.; Original source figure JPEG
  snapshot_sha256: 10a2d51dc3521dd93d727dd50b6b77abc0384a8decb4b8e0bb8c358ee2a641c2
- evidence_id: source-19
  kind: primary_source
  reference: source:pmc:cap2025-fig7_html-jpg
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12855180.1/41467_2025_67887_Fig7_HTML.jpg
  accessed_at: '2026-12-10T12:22:28.886270Z'
  support: supports
  summary: Original figure visually inspected alongside all main Results, Discussion
    and Methods. Domain NMR, fusion-stabilized structures, plasmid complementation
    and native context are distinguished; source discrepancies are retained in private
    notes.; Original source figure JPEG
  snapshot_sha256: 4cf2c9e57b741ccf5d5d0916023d49d5543ce400359c4c653b7225d4cc8d5b61
- evidence_id: source-20
  kind: database
  reference: source:interpro:IPR001492-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001492/
  accessed_at: '2026-12-10T12:32:59.416400Z'
  support: context_only
  summary: Original InterPro family definition, type, member signatures and hierarchy
    inspected. Broader flagellin-family context; the native FlgL entry also carries
    this family, so it is not asserted exact for the narrower FliC node.; Original
    public API or metadata JSON
  snapshot_sha256: 74b0cfa356e82e18cd62d7e24fad0834ce7b3de502648d82d87062e81af706fe
- evidence_id: source-21
  kind: database
  reference: source:interpro:IPR040026-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR040026/
  accessed_at: '2026-12-10T12:33:00.153375Z'
  support: context_only
  summary: Original InterPro family definition, type, member signatures and hierarchy
    inspected. The family denotes the named whole FliD, FlgK or FlgL protein rather
    than a shared domain or assembled cap/junction.; Original public API or metadata
    JSON
  snapshot_sha256: 6e7360e6f7a326b42045e325934bc70936b7b30639ad06899f26303892e79710
- evidence_id: source-22
  kind: database
  reference: source:interpro:IPR002371-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR002371/
  accessed_at: '2026-12-10T12:33:00.926766Z'
  support: context_only
  summary: Original InterPro family definition, type, member signatures and hierarchy
    inspected. The family denotes the named whole FliD, FlgK or FlgL protein rather
    than a shared domain or assembled cap/junction.; Original public API or metadata
    JSON
  snapshot_sha256: b6d5ffcd96188dd9bbaaefa97254c84287cdc4259cc4c4e717a51ccdb143a7e2
- evidence_id: source-23
  kind: database
  reference: source:interpro:IPR013384-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR013384/
  accessed_at: '2026-12-10T12:33:01.721979Z'
  support: context_only
  summary: Original InterPro family definition, type, member signatures and hierarchy
    inspected. The family denotes the named whole FliD, FlgK or FlgL protein rather
    than a shared domain or assembled cap/junction.; Original public API or metadata
    JSON
  snapshot_sha256: 21418ec44a03d2eab394843db9f86abea2340a5e7b74e592c127599e967725de
- evidence_id: source-24
  kind: primary_source
  reference: source:europepmc:PMC12221982-fulltext-xml
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12221982/fullTextXML
  accessed_at: '2026-12-10T12:18:02.301436Z'
  support: supports
  summary: All relevant main Results, Discussion and Methods read; native-locus and
    expression variants, structural ensembles, direct morphology and controlled mechanical
    challenge distinguished.; Original Europe PMC JATS XML
  snapshot_sha256: c8d05e1a03bf39c95b7b8e1da4b770b05c8152118e9ffafac7c088b40ced7896
- evidence_id: source-25
  kind: primary_source
  reference: source:europepmc:PMC12855180-fulltext-xml
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12855180/fullTextXML
  accessed_at: '2026-12-10T12:18:07.803255Z'
  support: supports
  summary: All main Results, Discussion and Methods read; domain NMR, fusion-stabilized
    structures, plasmid complementation and native contextual fits distinguished.
    Source discrepancies retained; original supplements not inspected.; Original Europe
    PMC JATS XML
  snapshot_sha256: f252b5f2e4e1c5ef0bf25dbf59613dde460dac525225d2a0d25a6edc3bb84f00
assessments:
- assessment_id: cap-incorporation
  area: graph
  topic: FliD supports productive incorporation rather than export alone
  outcome: supported
  summary: The FliD-to-incorporation edge combines original structural ensembles,
    native-site perturbations, morphology and fractionation. V9R/F440R retain filaments
    of reduced length and release more monomer; they are not simply nonflagellated.
    Expression and secretion controls do not prove equal folding or eliminate every
    regulatory effect. Main Figure4 morphology has three biological replicates; some
    Extended Data observations have one. Original ED5 antibody labels differ from
    its caption, and leakage denominators differ between prose and Methods; disputed
    exact quantities are not encoded.
  target_ids:
  - METPO:1000704
  evidence_ids:
  - source-24
  - source-3
  - source-4
  - source-1
- assessment_id: subunit-and-junction-assembly
  area: graph
  topic: FliC and FlgL contributions with construct boundaries
  outcome: supported
  summary: The FliC/FlgL-to-incorporation edges use domain-binding and interface perturbation
    together with negative-stain structural phenotypes in complemented LT2 derivatives.
    Isolated domains and fusion-stabilized 5:5/10:10 complexes do not establish native
    5:11 architecture or whole-cap avidity by themselves. TEM is distinct from soft-agar
    motility. Figure6h axis/caption differences and source residue-number discrepancies
    preclude disputed exact percentages or labels. Individual imaged cells are not
    biological replicates.
  target_ids:
  - METPO:1000704
  evidence_ids:
  - source-25
  - source-16
  - source-17
  - source-18
- assessment_id: junction-retention
  area: evidence
  topic: Conditional resistance to mechanical breakage
  outcome: supported
  summary: 'FlgK and FlgL contribute to the operational retention process. Original
    Figure5 compares FlgL I44S/L260S with wild type before and after 40 needle passes
    across three biological replicates: untreated counts are similar, challenged counts
    differ. FlgK D519R and the broader ED8 series have one biological replicate, retained
    explicitly on the edge. Secretion controls and structural interfaces provide context
    without proving universal necessity, every break site, elastic modulus or torque
    transmission.'
  target_ids:
  - METPO:1000704
  evidence_ids:
  - source-24
  - source-5
  - source-2
- assessment_id: structural-state-and-trait
  area: scope
  topic: Assembly and retention lead to observed appendages
  outcome: supported
  summary: Mechanical challenge modulates retention; incorporation and retention contribute
    to observed cell-attached filament state; that state anchors the represented morphology.
    These aggregate operational links do not invent additional molecular reactions
    or claim either branch alone is sufficient. Monomeric/aggregated FliC signal is
    not assembled filament. Visible short filaments and reduced swimming can coexist.
    Motor switching, torque, colony expansion and appendage presence remain distinct;
    the existing ontology definition and hierarchy are not revised by this graph assessment.
  target_ids:
  - METPO:1000704
  evidence_ids:
  - source-24
  - source-4
  - source-5
  - source-6
- assessment_id: models-and-assay-scope
  area: evidence
  topic: Ensembles and engineered constructs do not establish a unique native kinetic
    model
  outcome: supported
  summary: All relevant main Methods/Results/Discussion and selected original figures
    were inspected. Structural ensembles are not time-resolved movies; AlphaFold-initialized
    fitting and variable local resolution limit atomic interpretation. Structural
    particle counts are not independent replicates. Species/stage comparisons, hyperflagellation,
    phase locking, cysteine labels and pulsed expression retain separate scopes. Some
    enhanced-binding mutants are nonsignificant; partial in-vitro crosslinking plus
    preserved phenotype does not prove native rigidity is necessary or every cap static.
    No universal rotation/folding sequence or affinity threshold is encoded. Original
    Chen supplements were not inspected.
  target_ids:
  - METPO:1000704
  evidence_ids:
  - source-24
  - source-25
  - source-7
  - source-8
  - source-19
- assessment_id: native-references-and-canonical-anchor
  area: grounding
  topic: Native LT2 sequence references versus experimental alleles
  outcome: supported
  summary: P06179/FliC, P16328/FliD, P0A1J5/FlgK and P16326/FlgL are individually
    verified reviewed native LT2 references, taxon99287/proteomeUP000001014, lengths495/467/553/317,
    entry182/146/116/142 and sequence4/2/2/1. They are not relabeled substitutions,
    fragments, fusions or tags. Exact equality to every experimental derivative is
    unverified. A lineage-qualified LT2 canonical example is added while previous
    canonical examples remain unchanged context.
  target_ids:
  - METPO:1000704
  evidence_ids:
  - source-11
  - source-12
  - source-13
  - source-14
  - source-15
  - source-8
- assessment_id: semantic-families
  area: grounding
  topic: Whole-protein families versus domains and broader assignments
  outcome: supported
  summary: Inspected InterPro definitions, types, signatures and hierarchies support
    IPR040026/FliD, IPR002371/FlgK and IPR013384/FlgL. These are whole-protein families
    rather than complete cap/junction complexes or shared domains. The narrower FliC
    node remains reviewed label-only because the inspected broader IPR001492 also
    appears on native FlgL, and terminal-domain entries are not whole FliC. No absence
    of all possible narrower identifiers is claimed. Context7 had no matching InterPro
    documentation; official API documentation supplied the acquisition contract.
  target_ids:
  - METPO:1000704
  evidence_ids:
  - source-20
  - source-21
  - source-22
  - source-23
  - source-14
findings: []
actions: []
limitations:
- Curator self-review only; no independent review, human sign-off or corpus-wide scientific
  completion is implied.
- Representative LT2-derived cap/junction branch, not complete flagellar biogenesis
  or a universal bacterial or archaeal appendage mechanism.
- The FlgK mechanical-retention result has one biological replicate and remains explicitly
  qualified; individual cells or particles do not substitute for independent replication.
- Domain binding, fusion structures, structural ensembles and partial crosslinking
  do not establish one complete native kinetic cycle, universal rigidity requirement
  or exact affinity threshold.
- Selected original figures, reporting summary and strain rows were inspected; original
  Chen supplements and unselected raw data were not independently reanalyzed.
- Source caption, residue-number, denominator and statistical discrepancies are recorded;
  disputed exact quantities and blanket claims are not propagated.
- Native references are not asserted identical to every experimental allele. FliC
  remains label-only relative to the inspected candidates.
- Existing definition wording, hierarchy, old evidence and earlier canonical citations
  are unchanged context; the graph-focused pass does not certify all of them.
- Original rights and actual library receipts are retained. Pending publication is
  not called shared; no paid call, author contact or access-control bypass was made.
links:
- research/flagellated-causal-curation-2026-12-10.md
- research/flagellated-causal-sources-2026-12-10.json
- history/records/flagellated/2026-12-10T124901Z-codex-ccb9d9.yaml
tags:
- microbiology
- flagellated
- causal-graphs
```
