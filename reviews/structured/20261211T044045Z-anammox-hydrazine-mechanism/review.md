# A bounded Kuenenia anammox mechanism through hydrazine

- Review: 20261211T044045Z-anammox-hydrazine-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T03:33:45Z
- Finished UTC: 2026-12-11T04:40:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Qualitatively reported whole-cell isotope experiments, coupled assays, purified Hdh and the inspected HZS structure support a bounded hydrazine pathway. Protein families, activities and chemicals are distinct; NirS is not asserted as a required carrier and source-access limitations are explicit.

## Scope And Provenance

Every new graph node/edge and protein/canonical example, changed discussion scope and corrected Kartal2011 source classification. Preserved definition, hierarchy and older record-level claims are not comprehensively revalidated.

Selection: One graphless microbiology metabolism record selected after the nitrogen-respiration cohort, with existing target/source inputs inspected before curation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base fcaf814b29328217edd90191fee2261c1960a584.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000188 | data/traits/metabolism/anaerobic_ammonium_oxidation.yaml | maintained | anaerobic ammonium oxidation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| audit-graphs | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| audit-graph-protein-taxa | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| audit-predicate-domains | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| audit-snippets | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| audit-uniprot | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| ground-nodes | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| ground-predicates | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| audit-proposals | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| check-biolink-coverage | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| gen-pages | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| gen-priority-dashboard | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| gen-discussions-data | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| validate-history | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| validate-products | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| audit-writers | passed | True | traitmech:000188 | Maintained command passed; structural validity is separate from source-based scientific support. Existing corpus snippet baselines are not certified by this result. |
| qc | passed | True | traitmech:000188 | Full repository QC passed on the exact source commit. |
| committed-inputs | passed | True | traitmech:000188 | Public input hashes match exact committed blobs; selected private source hashes are retained in the manifest. |
| source-canary | passed | True | traitmech:000188 | The private pre-mutation candidate passed graph, predicate, snippet, native identity and protein-coverage checks. All seventeen new excerpts match retained source text; the maintained scientific fields equal that candidate. |
| derived-products | passed | True | traitmech:000188 | The single changed search entry equals the maintained record; its rendered graph matches all scientific fields. Other page changes are corpus timestamps only. |
| Original plot images and separate supplements | unavailable | False | traitmech:000188 | Kartal2011 original figure images and separate supplement, Maalcke2016 plotted figures/alignment, and Dietl2015 separate Supplementary Text were unavailable. The review is bounded to qualitatively reported experiments and inspected structure images; no claim depends on uninspected numerical plots or supplementary details. |

## Scientific And Domain Assessments

### causal_graphs[0].nodes[0:3] and edges[0:3]

graph: supported. Targets: traitmech:000188.

The isolated complex and substrate-free structure support alpha/beta/gamma component membership. All thirteen PDF pages, main figures and Extended Data were inspected. Component contribution is represented without assigning isolated-subunit necessity or sufficiency. The proposed hydroxylamine tunnel, gating and docked intermediate remain models; the separate Supplementary Text is unavailable.

### nodes hdh/hydrazine_oxidation/hydrazine/dinitrogen; edges3,9,10

graph: supported. Targets: traitmech:000188.

The accepted manuscript reports purified-protein assignment by discriminating peptides, selective hydrazine turnover and labelled N2 formation with artificial cytochrome c. Hdh is distinct from HOX and its close paralog. Complete text, Methods, legends and tables were inspected, but plotted images were unavailable. Conflicting enzyme quantities and purification yields are not adopted, and neither native acceptor identity nor diagnostic sufficiency is asserted.

### nodes nitrite_to_no/nitrite/nitric_oxide; edges4–5

graph: supported. Targets: traitmech:000188.

Substrate-dependent NO observations and scavenger perturbation support the represented upstream conversion. Fluorescent-probe specificity is limited and expression is not a carrier-necessity test. The graph therefore retains a broad activity identity and leaves the protein and physiological donor unresolved.

### nodes hydrazine_synthesis/ammonium/nitric_oxide/hydrazine; edges6–8,11

graph: supported. Targets: traitmech:000188.

Whole-cell isotope work and a coupled enzyme assay link hydrazine formation to the trait. The assay contains HOX, artificial cytochrome c and a hydrazine seed; it is not a minimal HZS/Hdh reconstruction. Omission/background controls are qualitatively inspected in the text derivative. No numerical inference or claimed plot inspection is made.

### canonical_examples[0], protein_examples and edge12

scope: supported. Targets: traitmech:000188.

The Kuenenia planktonic enrichment is represented at species taxon174633. It is not a pure culture or a verified deposited strain. Database references are source-locus matched, without assigning MBR1 or certifying stock genomes. Nitrite acceptor identity describes the bounded pathway context, not a measured proton-pump mechanism or ATP yield.

### All four protein families and native examples

grounding: supported. Targets: traitmech:000188.

Current UniProt source-locus assignments and versions match: HZS alpha Q1Q0T2 entry56/sequence1, beta Q1Q0T4 entry60/sequence1, gamma Q1Q0T3 entry65/sequence1 and Hdh Q1PW30 entry59/sequence2. Native InterPro families are distinct from organism-specific examples and GO activities. The Hdh alternative-start caution is retained; no full original-deposition sequence equality is asserted.

### Three activities, five chemicals and rejected candidates

grounding: supported. Targets: traitmech:000188.

Active native GO/ChEBI identities were checked separately. HZS direction comes from the primary evidence because GO writes the reverse convention. GO0008942 is rejected as an ammonium-forming NAD(P)H activity; GO0050421 is narrower through its cytochrome-c reaction. Broad GO0098809 is used for the unresolved donor/carrier step; its imprecise generic definition is not reaction evidence.

### Source manifest, event/history and unchanged mapping status

provenance: supported. Targets: traitmech:000188.

Twenty-one selected source/identity captures, including rejected grounding candidates, have verified local library objects. Actual pending receipts and any still-running publication attempt are recorded without claiming Drive sharing. Seventeen new excerpts match retained source text. The guarded write and append-only history preserve curation provenance; the PROPOSED status and exact-mapping gap remain unchanged.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1074/jbc.M116.735530; https://ueaeprints.uea.ac.uk/id/eprint/59637/1/Characterization_of_anammox_hydrazine_dehydrogenase.pdf | supports | Complete accepted-manuscript text/Methods, legends and tables inspected. Main plotted images and supplementary alignment absent. Purified Hdh specificity and labelled product are reported; quantity/yield discrepancies and artificial acceptor retained as limits. |
| source-2 | doi:10.1038/nature15517; https://csclub.uwaterloo.ca/~pbarfuss/nature15517_hydrazine_synthase.pdf | supports | Published thirteen-page PDF fully read and visually inspected, including main and Extended Data figures/tables. Separate Supplementary Text unavailable. Subunit structure supports membership; proposed intracomplex chemistry is not promoted to established edges. |
| source-3 | doi:10.1038/nature10453; https://www.academia.edu/13734452/Molecular_mechanism_of_anaerobic_ammonium_oxidation | supports | Public text derivative including Methods and captions, not original PDF or figure images. Qualitative isotope/coupled-assay and pathway context inspected; damaged units and unavailable supplement constrain interpretation. |
| source-4 | source:uniprot:anammox-kustc0694-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene%3Akustc0694&amp;format=json | context_only | Native source-locus-matched protein reference; species taxon174633 and entry/sequence versions checked. Not exact experimental-stock certification. The Hdh alternative-start caution is retained. |
| source-5 | source:uniprot:anammox-kuste2859-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene%3Akuste2859&amp;format=json | context_only | Native source-locus-matched HZS subunit reference at species taxon174633; native structure/citation and version metadata checked, without single-subunit sufficiency or stock-genome inference. |
| source-6 | source:uniprot:anammox-kuste2860-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene%3Akuste2860&amp;format=json | context_only | Native source-locus-matched HZS subunit reference at species taxon174633; native structure/citation and version metadata checked, without single-subunit sufficiency or stock-genome inference. |
| source-7 | source:uniprot:anammox-kuste2861-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene%3Akuste2861&amp;format=json | context_only | Native source-locus-matched HZS subunit reference at species taxon174633; native structure/citation and version metadata checked, without single-subunit sufficiency or stock-genome inference. |
| source-8 | source:interpro:IPR064221-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR064221/ | context_only | Native InterPro111.0 full protein-family identity, distinct from molecular function and organism-specific reference. |
| source-9 | source:interpro:IPR064216-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR064216/ | context_only | Native InterPro111.0 full protein-family identity, distinct from molecular function and organism-specific reference. |
| source-10 | source:interpro:IPR064217-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR064217/ | context_only | Native InterPro111.0 full protein-family identity, distinct from molecular function and organism-specific reference. |
| source-11 | source:interpro:IPR064219-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR064219/ | context_only | Native InterPro111.0 full protein-family identity, distinct from molecular function and organism-specific reference. |
| source-12 | source:ols4:GO-0140287-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0140287 | context_only | Active Hdh molecular-function identity; native reaction uses cytochrome c. |
| source-13 | source:ols4:GO-0140304-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0140304 | context_only | Active HZS molecular-function identity; native reaction convention is reverse to the represented direction. |
| source-14 | source:ols4:GO-0098809-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0098809 | context_only | Broad active nitrite-reductase activity identity chosen to avoid an unverified specific donor/carrier assertion. |
| source-15 | source:ols4:GO-0008942-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0008942 | context_only | Rejected candidate: NAD(P)H-dependent ammonium-forming activity, not the represented NO-producing step. |
| source-16 | source:ols4:GO-0050421-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0050421 | context_only | Narrower NO-forming activity candidate with cytochrome-c reaction definition; not selected because the represented upstream donor/carrier remains unresolved. |
| source-17 | source:ols4:CHEBI-15571-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15571 | context_only | Active hydrazine chemical identity. |
| source-18 | source:ols4:CHEBI-17997-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17997 | context_only | Active dinitrogen chemical identity. |
| source-19 | source:ols4:CHEBI-16480-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16480 | context_only | Active nitric oxide chemical identity. |
| source-20 | source:ols4:CHEBI-16301-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native active nitrite or ammonium chemical identity; original acquisition and receipt preserved. |
| source-21 | source:ols4:CHEBI-28938-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:28938 | context_only | Reused native active nitrite or ammonium chemical identity; original acquisition and receipt preserved. |

## Limits And Additional Notes

- Author self-review, not independent or human sign-off; mapping status unchanged.
- Kartal2011 is a public derived extraction, with original images and supplement unavailable.
- Maalcke2016 accepted manuscript lacks main plots and supplementary alignment; selected numerical inconsistencies are not adopted.
- Dietl2015 separate Supplementary Text is unavailable; proposed chemistry is not established by the substrate-free structure.
- Native references do not certify experimental stock genomes; Hdh alternative-start caution retained.
- No required NirS carrier, isolated-subunit sufficiency, resolved physiological donor chain, direct proton pump or ATP yield asserted.
- Pending library receipts mean local durability; Drive publication is unverified.
- The completed assessment is confined to the explicitly bounded new graph, not all known mechanisms or all pre-existing record claims.
- Green corpus checks do not certify existing baseline scientific or snippet findings.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T044045Z-anammox-hydrazine-mechanism
kind: record
repository: culturebotai/TraitMech
title: A bounded Kuenenia anammox mechanism through hydrazine
started_at: '2026-12-11T03:33:45Z'
finished_at: '2026-12-11T04:40:45Z'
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
summary: Qualitatively reported whole-cell isotope experiments, coupled assays, purified
  Hdh and the inspected HZS structure support a bounded hydrazine pathway. Protein
  families, activities and chemicals are distinct; NirS is not asserted as a required
  carrier and source-access limitations are explicit.
source:
  git_revision: fcaf814b29328217edd90191fee2261c1960a584
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: b6ca726b920469a3df02b45ba71811a9e3094475228bfd66732dac07cea99807
    role: context
  - path: app/dashboard/priority.json
    sha256: 987938a03b9682d72828bd963066493414501e3725b91fc92ac4f0074241e050
    role: context
  - path: app/discussions/data.js
    sha256: 9443502a15f31d076e65382621a833461f5171addbbe67e2070b31d34681bfa2
    role: context
  - path: data/traits/metabolism/anaerobic_ammonium_oxidation.yaml
    sha256: 64d4ff5e4b5e8506c5859e528b37902eaf113ab71b57a1ded123b0b932c6f54b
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
  - path: history/records/anaerobic_ammonium_oxidation/2026-12-11T041531Z-codex-3662f4.yaml
    sha256: 23ca6f961a002ef272dbd552719c741148a560b240d4de85bb1eea3aa986d372
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 9b8a50b8150cbb13026e522794bca724bed506377cd1b6fb9b9b5a14420e7920
    role: context
  - path: pages/traits/metabolism/anaerobic_ammonium_oxidation.html
    sha256: 1f0d2bb4949e50224bcf0c662260f59835596845fe503fbe66afe9959215c647
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: ed18643d8b698ec27f95d5ee782099f9dcaa5f743e68850fefef004606e30552
    role: context
  - path: research/anammox-causal-research-2026-12-11.md
    sha256: babb9bc34b8ebf9b34f32477dbc254c1a3365310f441105a11649e6dffe3f8ff
    role: context
  - path: research/anammox-causal-sources-2026-12-11.json
    sha256: 5dbd3ded2c4001b08bb8de4162daa0b95b4dc4f190dcbcebd2f0b01b6a28f30e
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  target_id: traitmech:000188
  label: anaerobic ammonium oxidation
  path: data/traits/metabolism/anaerobic_ammonium_oxidation.yaml
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/metabolism/anaerobic_ammonium_oxidation.yaml
    role: authoritative trait record
scope:
  description: Every new graph node/edge and protein/canonical example, changed discussion
    scope and corrected Kartal2011 source classification. Preserved definition, hierarchy
    and older record-level claims are not comprehensively revalidated.
  selection: One graphless microbiology metabolism record selected after the nitrogen-respiration
    cohort, with existing target/source inputs inspected before curation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000188
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Uninspected original plot images, separate supplements and their numerical
      details
    reason: Not required for the bounded qualitative claims; availability limitations
      are retained explicitly.
  - target: Required upstream protein assignment, complete native electron-transfer
      chain, energy coupling, detailed intracomplex chemistry and all-lineage mechanisms
    reason: Not established by this source set; retained as OPEN follow-up.
  - target: Pre-existing definition-level Strous citations and exact trait-ontology
      equivalence
    reason: Preserved outside new-graph certification; the mapping gap remains OPEN.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just audit-uniprot --merge-existing --accession Q1PW30 --accession Q1Q0T2
    --accession Q1Q0T3 --accession Q1Q0T4
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed; structural validity is separate from source-based
    scientific support. Existing corpus snippet baselines are not certified by this
    result.
  target_ids:
  - traitmech:000188
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed on the exact source commit.
  target_ids:
  - traitmech:000188
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public input hashes match exact committed blobs; selected private source
    hashes are retained in the manifest.
  target_ids:
  - traitmech:000188
  command: uv run python .temp/causal-20261210/inspect_anammox_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: The private pre-mutation candidate passed graph, predicate, snippet, native
    identity and protein-coverage checks. All seventeen new excerpts match retained
    source text; the maintained scientific fields equal that candidate.
  target_ids:
  - traitmech:000188
  command: uv run python .temp/causal-20261210/check_anammox_draft.py --identities
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The single changed search entry equals the maintained record; its rendered
    graph matches all scientific fields. Other page changes are corpus timestamps
    only.
  target_ids:
  - traitmech:000188
  command: uv run python .temp/causal-20261210/verify_anammox_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: unavailable-source-images
  name: Original plot images and separate supplements
  status: unavailable
  required: false
  summary: Kartal2011 original figure images and separate supplement, Maalcke2016
    plotted figures/alignment, and Dietl2015 separate Supplementary Text were unavailable.
    The review is bounded to qualitatively reported experiments and inspected structure
    images; no claim depends on uninspected numerical plots or supplementary details.
  target_ids:
  - traitmech:000188
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1074/jbc.M116.735530
  locator: https://ueaeprints.uea.ac.uk/id/eprint/59637/1/Characterization_of_anammox_hydrazine_dehydrogenase.pdf
  accessed_at: '2026-12-11T03:45:00Z'
  support: supports
  summary: Complete accepted-manuscript text/Methods, legends and tables inspected.
    Main plotted images and supplementary alignment absent. Purified Hdh specificity
    and labelled product are reported; quantity/yield discrepancies and artificial
    acceptor retained as limits.
  snapshot_sha256: 13d3adabf9e9d9b88cdcbcfc4e77726d64aad53a51fb57c35547278eaaa42be5
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1038/nature15517
  locator: https://csclub.uwaterloo.ca/~pbarfuss/nature15517_hydrazine_synthase.pdf
  accessed_at: '2026-12-11T03:52:40Z'
  support: supports
  summary: Published thirteen-page PDF fully read and visually inspected, including
    main and Extended Data figures/tables. Separate Supplementary Text unavailable.
    Subunit structure supports membership; proposed intracomplex chemistry is not
    promoted to established edges.
  snapshot_sha256: 5aa24bf923f2dbf3fb093c04f762645c8e0eb1f782c4d6a9648c02f1145e99bd
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1038/nature10453
  locator: https://www.academia.edu/13734452/Molecular_mechanism_of_anaerobic_ammonium_oxidation
  accessed_at: '2026-12-11T03:53:58Z'
  support: supports
  summary: Public text derivative including Methods and captions, not original PDF
    or figure images. Qualitative isotope/coupled-assay and pathway context inspected;
    damaged units and unavailable supplement constrain interpretation.
  snapshot_sha256: 8f913a09a951ec014c75f26e7e02900b18ca35d849737249308d71ed1cb2c99c
- evidence_id: source-4
  kind: database
  reference: source:uniprot:anammox-kustc0694-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3Akustc0694&format=json
  accessed_at: '2026-12-11T03:56:39Z'
  support: context_only
  summary: Native source-locus-matched protein reference; species taxon174633 and
    entry/sequence versions checked. Not exact experimental-stock certification. The
    Hdh alternative-start caution is retained.
  snapshot_sha256: 6063cca6140322d51a2842b43a285eeda11d0692592ee385acdb8183710bb168
- evidence_id: source-5
  kind: database
  reference: source:uniprot:anammox-kuste2859-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3Akuste2859&format=json
  accessed_at: '2026-12-11T03:59:34Z'
  support: context_only
  summary: Native source-locus-matched HZS subunit reference at species taxon174633;
    native structure/citation and version metadata checked, without single-subunit
    sufficiency or stock-genome inference.
  snapshot_sha256: d9fa72810175fd045e4ae375aad69e51633ec2c046d0ab7d692b06b5a239e96c
- evidence_id: source-6
  kind: database
  reference: source:uniprot:anammox-kuste2860-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3Akuste2860&format=json
  accessed_at: '2026-12-11T04:00:07Z'
  support: context_only
  summary: Native source-locus-matched HZS subunit reference at species taxon174633;
    native structure/citation and version metadata checked, without single-subunit
    sufficiency or stock-genome inference.
  snapshot_sha256: d1c0822e9afea3aa722dd01ce7cf5e4a20eeb10d9e4da778e0078fbc4e10909e
- evidence_id: source-7
  kind: database
  reference: source:uniprot:anammox-kuste2861-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3Akuste2861&format=json
  accessed_at: '2026-12-11T04:00:54Z'
  support: context_only
  summary: Native source-locus-matched HZS subunit reference at species taxon174633;
    native structure/citation and version metadata checked, without single-subunit
    sufficiency or stock-genome inference.
  snapshot_sha256: a1cc6836701f60b0564078925feecbfbfe56bb08fc1f28506947f8c9cda03936
- evidence_id: source-8
  kind: database
  reference: source:interpro:IPR064221-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR064221/
  accessed_at: '2026-12-11T04:05:40Z'
  support: context_only
  summary: Native InterPro111.0 full protein-family identity, distinct from molecular
    function and organism-specific reference.
  snapshot_sha256: 805d522f23b877f622eb223a588a1681bade18abf8bd696100d6edfc20c47780
- evidence_id: source-9
  kind: database
  reference: source:interpro:IPR064216-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR064216/
  accessed_at: '2026-12-11T04:09:13Z'
  support: context_only
  summary: Native InterPro111.0 full protein-family identity, distinct from molecular
    function and organism-specific reference.
  snapshot_sha256: 6363ae6304f60e53dcb1e967b2575a5b38768ed7a494b49ed2c44d8d0397bfb7
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR064217-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR064217/
  accessed_at: '2026-12-11T04:09:45Z'
  support: context_only
  summary: Native InterPro111.0 full protein-family identity, distinct from molecular
    function and organism-specific reference.
  snapshot_sha256: b46bbe2368a2a31d4529743725883d7566324cde2f0be755685b07a19836a065
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR064219-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR064219/
  accessed_at: '2026-12-11T04:09:46Z'
  support: context_only
  summary: Native InterPro111.0 full protein-family identity, distinct from molecular
    function and organism-specific reference.
  snapshot_sha256: fe6df093232380f2c4455e2affc4843abff30ce981f486cbc06f47cb57148682
- evidence_id: source-12
  kind: database
  reference: source:ols4:GO-0140287-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0140287
  accessed_at: '2026-12-11T04:06:58Z'
  support: context_only
  summary: Active Hdh molecular-function identity; native reaction uses cytochrome
    c.
  snapshot_sha256: 9a16772ebd50a6907175bfdb710b2927e5db44acdd2cb59bad2836562402d729
- evidence_id: source-13
  kind: database
  reference: source:ols4:GO-0140304-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0140304
  accessed_at: '2026-12-11T04:10:37Z'
  support: context_only
  summary: Active HZS molecular-function identity; native reaction convention is reverse
    to the represented direction.
  snapshot_sha256: 5a93f8660f55192ba22bd9a208d39d822aedf36854c6b922826efcac4cec2514
- evidence_id: source-14
  kind: database
  reference: source:ols4:GO-0098809-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0098809
  accessed_at: '2026-12-11T04:14:31Z'
  support: context_only
  summary: Broad active nitrite-reductase activity identity chosen to avoid an unverified
    specific donor/carrier assertion.
  snapshot_sha256: b9f6203864644923bb14bc1357c1d99e7bbcc034cb69fae7bc6c1aa52a58d7c2
- evidence_id: source-15
  kind: database
  reference: source:ols4:GO-0008942-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0008942
  accessed_at: '2026-12-11T04:11:35Z'
  support: context_only
  summary: 'Rejected candidate: NAD(P)H-dependent ammonium-forming activity, not the
    represented NO-producing step.'
  snapshot_sha256: 0b4d7df724eacae9f0c2fc578fde9febceb4b818482d7d2bcd71c03c1e781c54
- evidence_id: source-16
  kind: database
  reference: source:ols4:GO-0050421-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0050421
  accessed_at: '2026-12-11T04:14:31Z'
  support: context_only
  summary: Narrower NO-forming activity candidate with cytochrome-c reaction definition;
    not selected because the represented upstream donor/carrier remains unresolved.
  snapshot_sha256: 0d909cc695f215422be51c79147201b61de107e5f10ce64f5567711c92a657d8
- evidence_id: source-17
  kind: database
  reference: source:ols4:CHEBI-15571-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:15571
  accessed_at: '2026-12-11T04:11:58Z'
  support: context_only
  summary: Active hydrazine chemical identity.
  snapshot_sha256: 7b5fbfb4dc242b8bc6883bebb99f20c5eb001ce5ebb9006575383fa9d8c5235d
- evidence_id: source-18
  kind: database
  reference: source:ols4:CHEBI-17997-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:17997
  accessed_at: '2026-12-11T04:12:42Z'
  support: context_only
  summary: Active dinitrogen chemical identity.
  snapshot_sha256: 304f204398920b4b6bdc0a5acf2005e27101c2061d35dedb700321b69743ea6a
- evidence_id: source-19
  kind: database
  reference: source:ols4:CHEBI-16480-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:16480
  accessed_at: '2026-12-11T04:14:05Z'
  support: context_only
  summary: Active nitric oxide chemical identity.
  snapshot_sha256: 66e5c16b3913b158c4491b614b440c49515ef0f18c46b3a8d51570ebe4628493
- evidence_id: source-20
  kind: database
  reference: source:ols4:CHEBI-16301-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-10T08:31:24.219056Z'
  support: context_only
  summary: Reused native active nitrite or ammonium chemical identity; original acquisition
    and receipt preserved.
  snapshot_sha256: 3cc7ffe6a1ff81afc8976e6f306cf49f6cf9a01d5577242a6465d8f35bd9b320
- evidence_id: source-21
  kind: database
  reference: source:ols4:CHEBI-28938-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:28938
  accessed_at: '2026-12-11T03:11:40Z'
  support: context_only
  summary: Reused native active nitrite or ammonium chemical identity; original acquisition
    and receipt preserved.
  snapshot_sha256: 71bd52ab5055edd84af1b802c7efd9bc53d6eee16c96b16ace4c0da501d0ac3b
assessments:
- assessment_id: hzs-subunits
  area: graph
  topic: causal_graphs[0].nodes[0:3] and edges[0:3]
  outcome: supported
  summary: The isolated complex and substrate-free structure support alpha/beta/gamma
    component membership. All thirteen PDF pages, main figures and Extended Data were
    inspected. Component contribution is represented without assigning isolated-subunit
    necessity or sufficiency. The proposed hydroxylamine tunnel, gating and docked
    intermediate remain models; the separate Supplementary Text is unavailable.
  target_ids:
  - traitmech:000188
  evidence_ids:
  - source-2
  - source-3
- assessment_id: hdh-reaction
  area: graph
  topic: nodes hdh/hydrazine_oxidation/hydrazine/dinitrogen; edges3,9,10
  outcome: supported
  summary: The accepted manuscript reports purified-protein assignment by discriminating
    peptides, selective hydrazine turnover and labelled N2 formation with artificial
    cytochrome c. Hdh is distinct from HOX and its close paralog. Complete text, Methods,
    legends and tables were inspected, but plotted images were unavailable. Conflicting
    enzyme quantities and purification yields are not adopted, and neither native
    acceptor identity nor diagnostic sufficiency is asserted.
  target_ids:
  - traitmech:000188
  evidence_ids:
  - source-1
- assessment_id: nitrite-step
  area: graph
  topic: nodes nitrite_to_no/nitrite/nitric_oxide; edges4–5
  outcome: supported
  summary: Substrate-dependent NO observations and scavenger perturbation support
    the represented upstream conversion. Fluorescent-probe specificity is limited
    and expression is not a carrier-necessity test. The graph therefore retains a
    broad activity identity and leaves the protein and physiological donor unresolved.
  target_ids:
  - traitmech:000188
  evidence_ids:
  - source-3
  - source-14
- assessment_id: hzs-reaction
  area: graph
  topic: nodes hydrazine_synthesis/ammonium/nitric_oxide/hydrazine; edges6–8,11
  outcome: supported
  summary: Whole-cell isotope work and a coupled enzyme assay link hydrazine formation
    to the trait. The assay contains HOX, artificial cytochrome c and a hydrazine
    seed; it is not a minimal HZS/Hdh reconstruction. Omission/background controls
    are qualitatively inspected in the text derivative. No numerical inference or
    claimed plot inspection is made.
  target_ids:
  - traitmech:000188
  evidence_ids:
  - source-3
  - source-2
- assessment_id: canonical-context
  area: scope
  topic: canonical_examples[0], protein_examples and edge12
  outcome: supported
  summary: The Kuenenia planktonic enrichment is represented at species taxon174633.
    It is not a pure culture or a verified deposited strain. Database references are
    source-locus matched, without assigning MBR1 or certifying stock genomes. Nitrite
    acceptor identity describes the bounded pathway context, not a measured proton-pump
    mechanism or ATP yield.
  target_ids:
  - traitmech:000188
  evidence_ids:
  - source-3
  - source-1
  - source-2
- assessment_id: protein-grounding
  area: grounding
  topic: All four protein families and native examples
  outcome: supported
  summary: 'Current UniProt source-locus assignments and versions match: HZS alpha
    Q1Q0T2 entry56/sequence1, beta Q1Q0T4 entry60/sequence1, gamma Q1Q0T3 entry65/sequence1
    and Hdh Q1PW30 entry59/sequence2. Native InterPro families are distinct from organism-specific
    examples and GO activities. The Hdh alternative-start caution is retained; no
    full original-deposition sequence equality is asserted.'
  target_ids:
  - traitmech:000188
  evidence_ids:
  - source-4
  - source-5
  - source-6
  - source-7
  - source-8
  - source-9
  - source-10
  - source-11
- assessment_id: activity-chemical-grounding
  area: grounding
  topic: Three activities, five chemicals and rejected candidates
  outcome: supported
  summary: Active native GO/ChEBI identities were checked separately. HZS direction
    comes from the primary evidence because GO writes the reverse convention. GO0008942
    is rejected as an ammonium-forming NAD(P)H activity; GO0050421 is narrower through
    its cytochrome-c reaction. Broad GO0098809 is used for the unresolved donor/carrier
    step; its imprecise generic definition is not reaction evidence.
  target_ids:
  - traitmech:000188
  evidence_ids:
  - source-12
  - source-13
  - source-14
  - source-15
  - source-16
  - source-17
  - source-18
  - source-19
  - source-20
  - source-21
- assessment_id: provenance-boundaries
  area: provenance
  topic: Source manifest, event/history and unchanged mapping status
  outcome: supported
  summary: Twenty-one selected source/identity captures, including rejected grounding
    candidates, have verified local library objects. Actual pending receipts and any
    still-running publication attempt are recorded without claiming Drive sharing.
    Seventeen new excerpts match retained source text. The guarded write and append-only
    history preserve curation provenance; the PROPOSED status and exact-mapping gap
    remain unchanged.
  target_ids:
  - traitmech:000188
  evidence_ids:
  - source-3
  - source-1
  - source-2
findings: []
actions: []
links:
- research/anammox-causal-research-2026-12-11.md
- research/anammox-causal-sources-2026-12-11.json
- history/records/anaerobic_ammonium_oxidation/2026-12-11T041531Z-codex-3662f4.yaml
limitations:
- Author self-review, not independent or human sign-off; mapping status unchanged.
- Kartal2011 is a public derived extraction, with original images and supplement unavailable.
- Maalcke2016 accepted manuscript lacks main plots and supplementary alignment; selected
  numerical inconsistencies are not adopted.
- Dietl2015 separate Supplementary Text is unavailable; proposed chemistry is not
  established by the substrate-free structure.
- Native references do not certify experimental stock genomes; Hdh alternative-start
  caution retained.
- No required NirS carrier, isolated-subunit sufficiency, resolved physiological donor
  chain, direct proton pump or ATP yield asserted.
- Pending library receipts mean local durability; Drive publication is unverified.
- The completed assessment is confined to the explicitly bounded new graph, not all
  known mechanisms or all pre-existing record claims.
- Green corpus checks do not certify existing baseline scientific or snippet findings.
tags:
- microbiology
- anammox
- hydrazine
- causal-graphs
- primary-evidence
```
