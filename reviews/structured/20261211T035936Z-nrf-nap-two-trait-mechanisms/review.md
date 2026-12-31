# Distinct NrfAH nitrite respiration and Nap/Nrf nitrate ammonification branches

- Review: 20261211T035936Z-nrf-nap-two-trait-mechanisms
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T02:50:00Z
- Finished UTC: 2026-12-11T03:59:36Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Original biochemistry, reconstitution and distinct genotype-qualified physiological experiments support bounded Wolinella mechanisms. DNRA now separates NapA nitrate reduction from Nrf nitrite ammonification and corrects its legacy oxidation assertion and activity-as-protein grounding.

## Scope And Provenance

All newly curated graph nodes/edges, protein and canonical examples, changed discussions and preserved concept boundaries of the two named records. Pre-existing definition and record-level evidence claims are not comprehensively revalidated.

Selection: Two individually inspected coupled microbiology records: graphless nitrite respiration and a flawed existing DNRA graph. They are retained as distinct concepts, not lumped as synonyms.
Coverage: full; 2 reviewed / 2 in the declared population.
Source: git_commit at Git base d372a3e833cf92e67b04e1bf93aa2e8452e2f147.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000123 | data/traits/metabolism/nitrite_respiration.yaml | maintained | nitrite respiration |
| traitmech:000030 | data/traits/metabolism/dissimilatory_nitrate_reduction_to_ammonium.yaml | maintained | dissimilatory nitrate reduction to ammonium |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| audit-graphs | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| audit-graph-protein-taxa | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| audit-predicate-domains | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| audit-snippets | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| audit-uniprot | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| ground-nodes | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| ground-predicates | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| audit-proposals | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| check-biolink-coverage | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| gen-pages | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| gen-priority-dashboard | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| gen-discussions-data | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| validate-history | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| validate-products | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| audit-writers | passed | True | traitmech:000123, traitmech:000030 | Maintained command passed. Structural validity is separate from source-based scientific support; pre-existing record-level snippet warnings are retained. |
| qc | passed | True | traitmech:000123, traitmech:000030 | Full repository QC passed on the exact source commit. |
| committed-inputs | passed | True | traitmech:000123, traitmech:000030 | Public input hashes match exact committed blobs; private original-source hashes are retained separately. |
| source-canary | passed | True | traitmech:000123, traitmech:000030 | All21 new excerpts match retained originals. Graph, predicate, protein and grounding checks passed. The sole retained snippet warning is unchanged DNRA evidence[1], outside the new graph evidence. |
| derived-products | passed | True | traitmech:000123, traitmech:000030 | Exactly two search entries changed and equal the records; rendered graphs match scientific fields. Other page changes are corpus timestamps only. |

## Scientific And Domain Assessments

### Both graphs: NrfA/H family nodes, activity node and edges0–1

graph: supported. Targets: traitmech:000123, traitmech:000030.

Purified NrfAH supports quinol-analogue turnover whereas NrfA-only material retains artificial-viologen activity. Native-quinone reconstitution and the independent stopH separation support a functional NrfH-to-NrfA delivery link. This does not resolve individual heme transfers or make NrfH a directly demonstrated proton pump. Whole-chain TPP+ uptake has substrate/protonophore controls and volume assumptions; no ATP yield is measured.

### Both graphs: nitrite/ammonium nodes and edges2–3

graph: supported. Targets: traitmech:000123, traitmech:000030.

Original whole-cell assays follow nitrite depletion, whereas artificial-donor assays follow donor oxidation. Product identity is the established ammonifying Nrf reaction described by the originals, not a newly measured ammonium balance. Ammonium is an explicit chemical identity with pH-dependent speciation; no complete intermediate sequence or quantitative yield is asserted.

### Nitrite graph: edge4, edge5 and N2 canonical example

graph: supported. Targets: traitmech:000123.

WT/N2 grow by nitrite respiration, whereas the polar deletion and stopH do not. The deletion loses NrfA as well as NrfH; stopH retains NrfA and artificial-donor activity, distinguishing physiological electron delivery. N2 restores the deletion, not a separately demonstrated rescue of stopH. Table2 lacks growth curves, replicate counts and quantitative error estimates. The example is species-level engineered N2 because the main paper does not explicitly identify a deposited WT stock.

### DNRA: NapA/activity/nitrate nodes and edges6–9

graph: supported. Targets: traitmech:000030.

The napA interruption loses medium nitrate conversion and nitrate-respiratory growth, with a corresponding missing anti-NapA antigen and reduced Table3 activity. Fumarate growth and nitrite reduction are retained. Residual membrane nitrate-reducing activity does not sustain nitrate respiration. No cognate rescue or direct downstream-polarity exclusion is supplied, so the graph represents a convergent conditional Nap-associated contribution rather than isolated-protein sufficiency or universal gene necessity.

### DNRA: shared nitrite intermediate and edges4–5

graph: supported. Targets: traitmech:000030.

ΔnrfHA retains the nitrate-respiratory first step but loses subsequent ammonification, while napA::kan loses the first step. These distinguish complete DNRA from nitrate respiration or nitrite reduction alone. The graph fixes the previous oxidation label through explicit input/output activities, without joining a generic Nar/FNR/NarXL model to the Wolinella experiments. NrfH/FccC dispensability for nitrate respiration prevents an obligatory NrfH-to-NapA link.

### DNRA canonical example and cross-paper stock limits

scope: supported. Targets: traitmech:000030.

The2003 Methods explicitly name Frankfurt wild type DSM1740. Mixed-medium Table3 cultures include formate/fumarate/nitrate and general ammonium/brain-heart-infusion supplements, so these activity assays are not sole-nitrogen-source growth tests. The strain statement does not retroactively establish exact stocks in the earlier papers or certify engineered genomes.

### All protein examples and family/activity/chemical identities

grounding: supported. Targets: traitmech:000123, traitmech:000030.

Native family identifiers are distinct from GO activities and ChEBI substrates/products. Q9S1E5 entry165/sequence2 has the retained AJ245540 residue45K-to-referenceE difference; Q9S1E6 entry128/sequence1 matches its original translation. Q7M962 entry120/sequence2 matches all928residues of CAD55547.1. The unrelated napA gene-name hit Q7M8K8 is excluded. Generalized InterPro NapC descriptions do not override the Wolinella primary evidence. Exact reference equality does not certify engineered stock genomes.

### Retained E. coli electrochemistry and uninspected follow-up

evidence: supported. Targets: traitmech:000123, traitmech:000030.

The complete van Wonderen original supports purified-enzyme electrochemistry, not Wolinella respiratory growth. Electrodes replace native donors; NO volatility, film-transfer corrections, inferred turnover and a concentration-caption discrepancy constrain extrapolation. Earlier cited purification/media protocols and later Nap papers remain uninspected leads. Figure3 in Simon2003 and Figure4 in Simon2000 contain proposed topology, not resolved graph evidence.

### Original sources, exact excerpts, histories and open limits

provenance: supported. Targets: traitmech:000123, traitmech:000030.

All four complete originals and their main figures/tables were inspected. Eighteen selected originals/identity artifacts are hash-pinned with verified local library objects; pending receipts and failed selected-record sync attempts are not Drive publication. All21 new snippets match the originals. Guarded writes, per-record events and two repository histories preserve curation provenance. The existing record-level DNRA evidence[1] missing-snippet warning is unchanged and explicitly excluded from new-graph certification.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1046/j.1365-2958.2000.01742.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1046%2Fj.1365-2958.2000.01742.x | supports | Complete original11pages, all4figures/2tables/captions inspected. Purified NrfAH versus NrfA-only donor specificity, complete-chain reconstitution and multigene mutants; no direct NrfH pumping or isolated-gene necessity. |
| source-2 | doi:10.1046/j.0014-2956.2001.02520.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1046%2Fj.0014-2956.2001.02520.x | supports | Complete original7pages, all3figures/3tables/captions inspected. Polar deletion, N2 restoration and separate stopH construct distinguish physiological electron delivery, artificial-donor activity and nitrite-supported growth; exact deposited WT stock and cognate stopH rescue not established. |
| source-3 | doi:10.1046/j.1365-2958.2003.03544.x; https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1046%2Fj.1365-2958.2003.03544.x | supports | Complete original11pages, all3figures/3tables/captions inspected. DSM1740, napA interruption, ΔnrfHA and anti-NapA antigen/activity controls distinguish sequential pathway steps; no cognate napA rescue, demonstrated downstream polarity exclusion or resolved NapFGHL donor chain. |
| source-4 | doi:10.1074/jbc.M709090200; https://ueaeprints.uea.ac.uk/id/eprint/193/1/10.1074_jbc.M709090200.pdf | context_only | Complete original8pages, all6figures/2tables/captions inspected. Purified E. coli NrfA electrochemistry and NO-focused limitations; context only, not Wolinella genotype-qualified growth evidence. |
| source-5 | source:uniprot:Q9S1E5-json; https://rest.uniprot.org/uniprotkb/Q9S1E5.json | context_only | Reviewed NrfA reference entry165/sequence2 taxon273121; original deposited residue45K differs from current45E. Not exact experimental-stock certification. |
| source-6 | source:uniprot:Q9S1E6-json; https://rest.uniprot.org/uniprotkb/Q9S1E6.json | context_only | Reviewed NrfH reference entry128/sequence1 taxon273121; AJ245540 deposited translation matches. |
| source-7 | source:ena:AJ245540-embl; https://www.ebi.ac.uk/ena/browser/api/embl/AJ245540?download=false | context_only | Original species-level Nrf deposit with Simon2000 citation; NrfA/H translation comparisons preserve the real reference difference. |
| source-8 | source:ols:GO0042279-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0042279 | context_only | Active molecular-function identity, separately represented from its protein carrier. |
| source-9 | source:ols4:CHEBI-28938-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:28938 | context_only | Active ammonium cation identity; assay pH governs ammonia/ammonium speciation. |
| source-10 | source:interpro:IPR017570-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017570/ | context_only | Native InterPro111.0 NrfA family identity, not universal donor or phenotype proof. |
| source-11 | source:interpro:IPR017571-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017571/ | context_only | Native InterPro111.0 NrfH family identity, not a directly demonstrated proton pump. |
| source-12 | source:uniprot:wsu-nrfH-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene%3AnrfH%20AND%20organism_id%3A273121&amp;format=json | context_only | Native source-taxonomy protein discovery query, retaining accession match rather than gene-name inference. |
| source-13 | source:ena:AJ512686-embl; https://www.ebi.ac.uk/ena/browser/api/embl/AJ512686?download=false | context_only | Original Nap locus deposit linked to Simon2003; CAD55547.1 translation matches Q7M962. |
| source-14 | source:uniprot:wsu-napA-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene%3AnapA%20AND%20organism_id%3A273121&amp;format=json | context_only | Native query identifies reviewed Q7M962 entry120/sequence2 at taxon273121 and unrelated Q7M8K8. Only the source-matched nitrate reductase is adopted. |
| source-15 | source:interpro:IPR010051-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010051/ | context_only | Native InterPro111.0 NapA family identity. Its generalized NapC description is not transferred to the distinct Wolinella chain. |
| source-16 | source:ols:GO0008940-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0008940 | context_only | Reused active GO nitrate reductase molecular-function identity, inspected in the preceding nitrate cohort. |
| source-17 | source:ols4:CHEBI-17632-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native active anion identity; original retrieval time and verified local receipt preserved. |
| source-18 | source:ols4:CHEBI-16301-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms | context_only | Reused native active anion identity; original retrieval time and verified local receipt preserved. |

## Limits And Additional Notes

- Author self-review without independent or human scientific sign-off; mapping statuses unchanged.
- Alternative branches, full native donor chains, direct energy coupling, ATP yield and ecological competition remain OPEN follow-up.
- No cognate napA or stopH rescue, comprehensive downstream-polarity exclusion or engineered-stock genome certification is claimed.
- Product identity is supported, but the inspected assays do not independently establish an ammonium mass balance.
- Earlier cited protocols and later Nap studies remain uninspected; no new edge depends on unseen details.
- Pre-existing definitions and record-level citations are preserved rather than fully revalidated; DNRA evidence[1] retains its missing-snippet warning.
- Pending library status means local durability with successful Drive publication unverified.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T035936Z-nrf-nap-two-trait-mechanisms
kind: batch
repository: culturebotai/TraitMech
title: Distinct NrfAH nitrite respiration and Nap/Nrf nitrate ammonification branches
started_at: '2026-12-11T02:50:00Z'
finished_at: '2026-12-11T03:59:36Z'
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
summary: Original biochemistry, reconstitution and distinct genotype-qualified physiological
  experiments support bounded Wolinella mechanisms. DNRA now separates NapA nitrate
  reduction from Nrf nitrite ammonification and corrects its legacy oxidation assertion
  and activity-as-protein grounding.
source:
  git_revision: d372a3e833cf92e67b04e1bf93aa2e8452e2f147
  state: git_commit
  inputs:
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 13d3c967703055e9606ff5a188305a580397a8e8d50727b81f590e8c8a9895ec
    role: context
  - path: app/dashboard/priority.json
    sha256: cc982d98cc289c628376a1ffcdadf4879661914d2b9e303809c6fe5cefd90b2a
    role: context
  - path: app/discussions/data.js
    sha256: 16043417246546c9b6d90b013007f4883490437c376a0016a4fa2c2d9302142c
    role: context
  - path: data/traits/metabolism/dissimilatory_nitrate_reduction_to_ammonium.yaml
    sha256: e40b33dd0f6e2ef89122949639a95429cb7399f96d398a7cfdc8e6d8584393da
    role: target
  - path: data/traits/metabolism/nitrite_respiration.yaml
    sha256: f58403ffaa4ded946752b2b8bf35682d2da776f9bcafcbbfaf5c053e0af26b31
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
  - path: history/records/dissimilatory_nitrate_reduction_to_ammonium/2026-12-11T033107Z-codex-1b194a.yaml
    sha256: 1d9059862492f751b2115108328eaea3b70b8f2cc0676390b8835a887f367514
    role: context
  - path: history/records/nitrite_respiration/2026-12-11T033104Z-codex-9dd05c.yaml
    sha256: fb4151be2f0b81c1f0b38a966ac125725266eb400c9c90560cbcaff5e03aad9a
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 056bd73248b92ff356f3ace97e94e8277efed59929c6bda31296ee597d49fb5d
    role: context
  - path: pages/traits/metabolism/dissimilatory_nitrate_reduction_to_ammonium.html
    sha256: e84a76cda4f32b849a59a74ffc2cfd1d9c96f6838dff95d5b74a12bf64127041
    role: context
  - path: pages/traits/metabolism/nitrite_respiration.html
    sha256: e99d5e888691bd605042ff3b84c195af3d2b2b99059cad9e998f7f646d5601dc
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 9e89eef6890dad2f5ecae07ce0a8aaf1ee86715cd27cfbb594a2f9268e8c42a2
    role: context
  - path: research/nrf-nap-causal-research-2026-12-11.md
    sha256: 2c201f9d0ca43ab67e008a979054a51f18a7b66ab086ff598f58a5a91fd8c9d2
    role: context
  - path: research/nrf-nap-causal-sources-2026-12-11.json
    sha256: fcd90e941fdba0c0e7481c2b79eceeb1686e6304cb9f0ea722dd540357aae34b
    role: context
  - path: research/traits/metabolism/dissimilatory_nitrate_reduction_to_ammonium-deep-research-falcon.md
    sha256: 7c393531bf799b1840aaf7d14879008f9e5ce9c9467853245c831f7aa8cf1f2f
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  target_id: traitmech:000123
  label: nitrite respiration
  path: data/traits/metabolism/nitrite_respiration.yaml
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/metabolism/nitrite_respiration.yaml
    role: authoritative trait record
- kind: maintained
  target_id: traitmech:000030
  label: dissimilatory nitrate reduction to ammonium
  path: data/traits/metabolism/dissimilatory_nitrate_reduction_to_ammonium.yaml
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/metabolism/dissimilatory_nitrate_reduction_to_ammonium.yaml
    role: authoritative trait record
scope:
  description: All newly curated graph nodes/edges, protein and canonical examples,
    changed discussions and preserved concept boundaries of the two named records.
    Pre-existing definition and record-level evidence claims are not comprehensively
    revalidated.
  selection: 'Two individually inspected coupled microbiology records: graphless nitrite
    respiration and a flawed existing DNRA graph. They are retained as distinct concepts,
    not lumped as synonyms.'
  coverage: full
  population_size: 2
  reviewed_target_ids:
  - traitmech:000123
  - traitmech:000030
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Alternative NirS/NirK, Nar/NirBD, lineage-specific regulatory and environmental
      competition mechanisms
    reason: Outside the bounded Wolinella branch, retained as OPEN follow-up.
  - target: Full native donor machinery, heme sequence, direct proton pumping and
      ATP yield
    reason: Not established as complete mechanistic steps by these experiments.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just audit-uniprot --merge-existing --accession Q9S1E5 --accession Q9S1E6
    --accession Q7M962
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed. Structural validity is separate from source-based
    scientific support; pre-existing record-level snippet warnings are retained.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed on the exact source commit.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: Public input hashes match exact committed blobs; private original-source
    hashes are retained separately.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: uv run python .temp/causal-20261210/inspect_nrf_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: All21 new excerpts match retained originals. Graph, predicate, protein
    and grounding checks passed. The sole retained snippet warning is unchanged DNRA
    evidence[1], outside the new graph evidence.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: uv run python .temp/causal-20261210/check_nrf_drafts.py --with-event --include-dnra
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Exactly two search entries changed and equal the records; rendered graphs
    match scientific fields. Other page changes are corpus timestamps only.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  command: uv run python .temp/causal-20261210/verify_nrf_products.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1046/j.1365-2958.2000.01742.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1046%2Fj.1365-2958.2000.01742.x
  accessed_at: '2026-12-11T02:59:46Z'
  support: supports
  summary: Complete original11pages, all4figures/2tables/captions inspected. Purified
    NrfAH versus NrfA-only donor specificity, complete-chain reconstitution and multigene
    mutants; no direct NrfH pumping or isolated-gene necessity.
  snapshot_sha256: 71decd6c628f5576aab82d1b157a863afc561c35fc03be47cfc5876d54f0e22f
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1046/j.0014-2956.2001.02520.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1046%2Fj.0014-2956.2001.02520.x
  accessed_at: '2026-12-11T03:02:25Z'
  support: supports
  summary: Complete original7pages, all3figures/3tables/captions inspected. Polar
    deletion, N2 restoration and separate stopH construct distinguish physiological
    electron delivery, artificial-donor activity and nitrite-supported growth; exact
    deposited WT stock and cognate stopH rescue not established.
  snapshot_sha256: b28aa9e931ed6b1b6ce11bf04fa4c1fdab7139e081f9d708a99f4a1814109918
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1046/j.1365-2958.2003.03544.x
  locator: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1046%2Fj.1365-2958.2003.03544.x
  accessed_at: '2026-12-11T03:13:27Z'
  support: supports
  summary: Complete original11pages, all3figures/3tables/captions inspected. DSM1740,
    napA interruption, ΔnrfHA and anti-NapA antigen/activity controls distinguish
    sequential pathway steps; no cognate napA rescue, demonstrated downstream polarity
    exclusion or resolved NapFGHL donor chain.
  snapshot_sha256: 7fa3e1d173ae75f6ee5493b3b99d8d69c3283659a37c692151d927f73ce75f11
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1074/jbc.M709090200
  locator: https://ueaeprints.uea.ac.uk/id/eprint/193/1/10.1074_jbc.M709090200.pdf
  accessed_at: '2026-12-11T02:51:13Z'
  support: context_only
  summary: Complete original8pages, all6figures/2tables/captions inspected. Purified
    E. coli NrfA electrochemistry and NO-focused limitations; context only, not Wolinella
    genotype-qualified growth evidence.
  snapshot_sha256: a5adb107cb94ddb6d0157cb74a12ba7f946c006bcc18b849017b45c8b19a8e8a
- evidence_id: source-5
  kind: database
  reference: source:uniprot:Q9S1E5-json
  locator: https://rest.uniprot.org/uniprotkb/Q9S1E5.json
  accessed_at: '2026-12-11T03:07:38Z'
  support: context_only
  summary: Reviewed NrfA reference entry165/sequence2 taxon273121; original deposited
    residue45K differs from current45E. Not exact experimental-stock certification.
  snapshot_sha256: e491b6228441db1edc7de6311f28ef59197ccffebf960b1f935c21abcaf20c5a
- evidence_id: source-6
  kind: database
  reference: source:uniprot:Q9S1E6-json
  locator: https://rest.uniprot.org/uniprotkb/Q9S1E6.json
  accessed_at: '2026-12-11T03:13:06Z'
  support: context_only
  summary: Reviewed NrfH reference entry128/sequence1 taxon273121; AJ245540 deposited
    translation matches.
  snapshot_sha256: cae3175a4e876e2f2e63c01ad1c5b47be853ed290f27d4547b44c1c2fb020fa4
- evidence_id: source-7
  kind: database
  reference: source:ena:AJ245540-embl
  locator: https://www.ebi.ac.uk/ena/browser/api/embl/AJ245540?download=false
  accessed_at: '2026-12-11T03:09:41Z'
  support: context_only
  summary: Original species-level Nrf deposit with Simon2000 citation; NrfA/H translation
    comparisons preserve the real reference difference.
  snapshot_sha256: ade3c163e7fc2c15cfb547ac84cea1deeb034e39239a075a83a71980abd191af
- evidence_id: source-8
  kind: database
  reference: source:ols:GO0042279-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0042279
  accessed_at: '2026-12-11T03:07:55Z'
  support: context_only
  summary: Active molecular-function identity, separately represented from its protein
    carrier.
  snapshot_sha256: 47dc299385beefac8a70223a547ab47cbd99c5ee90643e6acaf8341a05b112b5
- evidence_id: source-9
  kind: database
  reference: source:ols4:CHEBI-28938-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI:28938
  accessed_at: '2026-12-11T03:11:40Z'
  support: context_only
  summary: Active ammonium cation identity; assay pH governs ammonia/ammonium speciation.
  snapshot_sha256: 71bd52ab5055edd84af1b802c7efd9bc53d6eee16c96b16ace4c0da501d0ac3b
- evidence_id: source-10
  kind: database
  reference: source:interpro:IPR017570-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017570/
  accessed_at: '2026-12-11T03:10:59Z'
  support: context_only
  summary: Native InterPro111.0 NrfA family identity, not universal donor or phenotype
    proof.
  snapshot_sha256: 7859d5f0822e38a6afbc4a6228de27792cca6ddf12ddf59a11eace769b9bec5c
- evidence_id: source-11
  kind: database
  reference: source:interpro:IPR017571-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR017571/
  accessed_at: '2026-12-11T03:13:38Z'
  support: context_only
  summary: Native InterPro111.0 NrfH family identity, not a directly demonstrated
    proton pump.
  snapshot_sha256: 90f41f643cb964a8c60e3f1baf6039f0acf4a34cd454f8e6aa2ffbf1aef4b8c5
- evidence_id: source-12
  kind: database
  reference: source:uniprot:wsu-nrfH-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3AnrfH%20AND%20organism_id%3A273121&format=json
  accessed_at: '2026-12-11T03:11:53Z'
  support: context_only
  summary: Native source-taxonomy protein discovery query, retaining accession match
    rather than gene-name inference.
  snapshot_sha256: 8d5d180eb2738fc39e2ac3d9bd64836d01c1793acf9f1f30f5eb6b5622ac33d9
- evidence_id: source-13
  kind: database
  reference: source:ena:AJ512686-embl
  locator: https://www.ebi.ac.uk/ena/browser/api/embl/AJ512686?download=false
  accessed_at: '2026-12-11T03:21:11Z'
  support: context_only
  summary: Original Nap locus deposit linked to Simon2003; CAD55547.1 translation
    matches Q7M962.
  snapshot_sha256: 9b116560bc99199f50b4149f1c81519f08faa38a6bfc9a7a25a5ca851929f296
- evidence_id: source-14
  kind: database
  reference: source:uniprot:wsu-napA-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene%3AnapA%20AND%20organism_id%3A273121&format=json
  accessed_at: '2026-12-11T03:22:15Z'
  support: context_only
  summary: Native query identifies reviewed Q7M962 entry120/sequence2 at taxon273121
    and unrelated Q7M8K8. Only the source-matched nitrate reductase is adopted.
  snapshot_sha256: 3f4189c4c15d723a3b4bb51f092a5accfe5393a6d1e4b74ba3d7db216a4763a8
- evidence_id: source-15
  kind: database
  reference: source:interpro:IPR010051-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR010051/
  accessed_at: '2026-12-11T03:26:41Z'
  support: context_only
  summary: Native InterPro111.0 NapA family identity. Its generalized NapC description
    is not transferred to the distinct Wolinella chain.
  snapshot_sha256: bd48df365a0de1bb806346ad4d28b53310158db529a9520f6932007ad55560d8
- evidence_id: source-16
  kind: database
  reference: source:ols:GO0008940-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0008940
  accessed_at: '2026-12-11T02:39:40Z'
  support: context_only
  summary: Reused active GO nitrate reductase molecular-function identity, inspected
    in the preceding nitrate cohort.
  snapshot_sha256: 42df7d80bce26048f6e7fc5a4d09c0417e77a014dbf798ae02ec3e045432e139
- evidence_id: source-17
  kind: database
  reference: source:ols4:CHEBI-17632-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-10T08:31:25.995291Z'
  support: context_only
  summary: Reused native active anion identity; original retrieval time and verified
    local receipt preserved.
  snapshot_sha256: c95e89368f43bacc14a4b3d503bba7e0f0aa2d6a5cbbf12852f015a310bf7ca3
- evidence_id: source-18
  kind: database
  reference: source:ols4:CHEBI-16301-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms
  accessed_at: '2026-12-10T08:31:24.219056Z'
  support: context_only
  summary: Reused native active anion identity; original retrieval time and verified
    local receipt preserved.
  snapshot_sha256: 3cc7ffe6a1ff81afc8976e6f306cf49f6cf9a01d5577242a6465d8f35bd9b320
assessments:
- assessment_id: nrf-delivery
  area: graph
  topic: 'Both graphs: NrfA/H family nodes, activity node and edges0–1'
  outcome: supported
  summary: Purified NrfAH supports quinol-analogue turnover whereas NrfA-only material
    retains artificial-viologen activity. Native-quinone reconstitution and the independent
    stopH separation support a functional NrfH-to-NrfA delivery link. This does not
    resolve individual heme transfers or make NrfH a directly demonstrated proton
    pump. Whole-chain TPP+ uptake has substrate/protonophore controls and volume assumptions;
    no ATP yield is measured.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  evidence_ids:
  - source-1
  - source-2
- assessment_id: nrf-reaction
  area: graph
  topic: 'Both graphs: nitrite/ammonium nodes and edges2–3'
  outcome: supported
  summary: Original whole-cell assays follow nitrite depletion, whereas artificial-donor
    assays follow donor oxidation. Product identity is the established ammonifying
    Nrf reaction described by the originals, not a newly measured ammonium balance.
    Ammonium is an explicit chemical identity with pH-dependent speciation; no complete
    intermediate sequence or quantitative yield is asserted.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  evidence_ids:
  - source-1
  - source-2
- assessment_id: nitrite-phenotype
  area: graph
  topic: 'Nitrite graph: edge4, edge5 and N2 canonical example'
  outcome: supported
  summary: WT/N2 grow by nitrite respiration, whereas the polar deletion and stopH
    do not. The deletion loses NrfA as well as NrfH; stopH retains NrfA and artificial-donor
    activity, distinguishing physiological electron delivery. N2 restores the deletion,
    not a separately demonstrated rescue of stopH. Table2 lacks growth curves, replicate
    counts and quantitative error estimates. The example is species-level engineered
    N2 because the main paper does not explicitly identify a deposited WT stock.
  target_ids:
  - traitmech:000123
  evidence_ids:
  - source-1
  - source-2
- assessment_id: nap-first-step
  area: graph
  topic: 'DNRA: NapA/activity/nitrate nodes and edges6–9'
  outcome: supported
  summary: The napA interruption loses medium nitrate conversion and nitrate-respiratory
    growth, with a corresponding missing anti-NapA antigen and reduced Table3 activity.
    Fumarate growth and nitrite reduction are retained. Residual membrane nitrate-reducing
    activity does not sustain nitrate respiration. No cognate rescue or direct downstream-polarity
    exclusion is supplied, so the graph represents a convergent conditional Nap-associated
    contribution rather than isolated-protein sufficiency or universal gene necessity.
  target_ids:
  - traitmech:000030
  evidence_ids:
  - source-3
- assessment_id: dnra-sequence
  area: graph
  topic: 'DNRA: shared nitrite intermediate and edges4–5'
  outcome: supported
  summary: ΔnrfHA retains the nitrate-respiratory first step but loses subsequent
    ammonification, while napA::kan loses the first step. These distinguish complete
    DNRA from nitrate respiration or nitrite reduction alone. The graph fixes the
    previous oxidation label through explicit input/output activities, without joining
    a generic Nar/FNR/NarXL model to the Wolinella experiments. NrfH/FccC dispensability
    for nitrate respiration prevents an obligatory NrfH-to-NapA link.
  target_ids:
  - traitmech:000030
  evidence_ids:
  - source-3
  - source-1
  - source-2
- assessment_id: canonical-strain
  area: scope
  topic: DNRA canonical example and cross-paper stock limits
  outcome: supported
  summary: The2003 Methods explicitly name Frankfurt wild type DSM1740. Mixed-medium
    Table3 cultures include formate/fumarate/nitrate and general ammonium/brain-heart-infusion
    supplements, so these activity assays are not sole-nitrogen-source growth tests.
    The strain statement does not retroactively establish exact stocks in the earlier
    papers or certify engineered genomes.
  target_ids:
  - traitmech:000030
  evidence_ids:
  - source-3
  - source-2
- assessment_id: native-identities
  area: grounding
  topic: All protein examples and family/activity/chemical identities
  outcome: supported
  summary: Native family identifiers are distinct from GO activities and ChEBI substrates/products.
    Q9S1E5 entry165/sequence2 has the retained AJ245540 residue45K-to-referenceE difference;
    Q9S1E6 entry128/sequence1 matches its original translation. Q7M962 entry120/sequence2
    matches all928residues of CAD55547.1. The unrelated napA gene-name hit Q7M8K8
    is excluded. Generalized InterPro NapC descriptions do not override the Wolinella
    primary evidence. Exact reference equality does not certify engineered stock genomes.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  evidence_ids:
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
  - source-15
  - source-16
  - source-17
  - source-18
- assessment_id: context-separation
  area: evidence
  topic: Retained E. coli electrochemistry and uninspected follow-up
  outcome: supported
  summary: The complete van Wonderen original supports purified-enzyme electrochemistry,
    not Wolinella respiratory growth. Electrodes replace native donors; NO volatility,
    film-transfer corrections, inferred turnover and a concentration-caption discrepancy
    constrain extrapolation. Earlier cited purification/media protocols and later
    Nap papers remain uninspected leads. Figure3 in Simon2003 and Figure4 in Simon2000
    contain proposed topology, not resolved graph evidence.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  evidence_ids:
  - source-4
  - source-1
  - source-3
- assessment_id: provenance
  area: provenance
  topic: Original sources, exact excerpts, histories and open limits
  outcome: supported
  summary: All four complete originals and their main figures/tables were inspected.
    Eighteen selected originals/identity artifacts are hash-pinned with verified local
    library objects; pending receipts and failed selected-record sync attempts are
    not Drive publication. All21 new snippets match the originals. Guarded writes,
    per-record events and two repository histories preserve curation provenance. The
    existing record-level DNRA evidence[1] missing-snippet warning is unchanged and
    explicitly excluded from new-graph certification.
  target_ids:
  - traitmech:000123
  - traitmech:000030
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
findings: []
actions: []
links:
- research/nrf-nap-causal-research-2026-12-11.md
- research/nrf-nap-causal-sources-2026-12-11.json
- history/records/nitrite_respiration/2026-12-11T033104Z-codex-9dd05c.yaml
- history/records/dissimilatory_nitrate_reduction_to_ammonium/2026-12-11T033107Z-codex-1b194a.yaml
limitations:
- Author self-review without independent or human scientific sign-off; mapping statuses
  unchanged.
- Alternative branches, full native donor chains, direct energy coupling, ATP yield
  and ecological competition remain OPEN follow-up.
- No cognate napA or stopH rescue, comprehensive downstream-polarity exclusion or
  engineered-stock genome certification is claimed.
- Product identity is supported, but the inspected assays do not independently establish
  an ammonium mass balance.
- Earlier cited protocols and later Nap studies remain uninspected; no new edge depends
  on unseen details.
- Pre-existing definitions and record-level citations are preserved rather than fully
  revalidated; DNRA evidence[1] retains its missing-snippet warning.
- Pending library status means local durability with successful Drive publication
  unverified.
tags:
- microbiology
- nitrite-respiration
- dnra
- causal-graphs
- primary-evidence
```
