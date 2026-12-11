# Huc hydrogen oxidation with explicitly bounded respiratory coupling

- Review: 20261211T061857Z-huc-hydrogen-mechanism
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-11T05:12:35Z
- Finished UTC: 2026-12-11T06:18:57Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Purified-enzyme, structural and cellular studies support Huc subunit membership, hydrogen/quinone chemistry and native respiratory coupling. ATP synthesis is scoped to the demonstrated mixed-species liposome reconstitution. Native yield, exclusive oxidase routing and atomistic structural models remain outside the established graph.

## Scope And Provenance

Every new graph node/edge, protein example, canonical example and changed discussion; preserved definition-level and older ecological-review claims are outside comprehensive revalidation.

Selection: One graphless microbiology metabolism record selected after methanol curation; target and selected source inputs were captured before guarded mutation.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base dfae3ce35a50147b895643a57642db17fe8c6d73.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000131 | data/traits/metabolism/dark_hydrogen_oxidation.yaml | maintained | dark hydrogen oxidation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| audit-graphs | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| audit-graph-protein-taxa | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| audit-predicate-domains | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| audit-snippets | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| audit-uniprot | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| ground-nodes | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| ground-predicates | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| audit-proposals | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| check-biolink-coverage | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| gen-pages | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| gen-priority-dashboard | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| gen-discussions-data | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| validate-history | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| validate-products | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| audit-writers | passed | True | traitmech:000131 | Maintained command passed on the corrected curation; structural validity does not certify scientific support for pre-existing corpus claims. |
| qc | passed | True | traitmech:000131 | Full repository QC passed on the exact source commit. |
| committed-inputs | passed | True | traitmech:000131 | All public input hashes match exact committed blobs; selected private source hashes are pinned in the manifest. |
| source-canary | passed | True | traitmech:000131 | Corrected candidate passed schema, graph, predicate, snippet, native identity and protein-coverage checks. Ten excerpts match retained text; maintained scientific fields equal the candidate. |
| derived-products | passed | True | traitmech:000131 | Search entry equals the record and rendered graph scientific fields match it; other changed pages contain corpus timestamps only. |
| Cordero2019 original PDF and separate supplement | unavailable | False | traitmech:000131 | Retained public PMC main-text/Methods derivative, all figure legends and native Figures 2–4 were inspected. Original PDF, separate supplement, reference section and native Figures 1/5 are not comprehensively certified. |

## Scientific And Domain Assessments

### nodes huc_l/huc_s/huc_complex and edges 0–1

graph: supported. Targets: traitmech:000131.

Purification and structural assignments support HucL/HucS membership. NiFe and three 3Fe-4S cofactors are supported by structure/spectroscopy. HucM deletion retains lower-molecular-weight activity; its complete stalk is not high-resolution experimental structure. No HucM absolute catalytic necessity, isolated-subunit catalysis or native oxidase supercomplex is inferred.

### node huc_hydrogenase_acceptor_activity and edges 2–3

graph: supported. Targets: traitmech:000131.

Purified Huc gas-consumption/electrode assays and no-enzyme controls support H2-oxidizing activity. Different acceptors and gas conditions prevent an unqualified rate ranking. Atmospheric affinity does not establish autonomous H2-only growth or a matched light/dark growth phenotype.

### nodes quinone/quinol and edges 4–5

graph: supported. Targets: traitmech:000131.

Published spectroscopic assays and supplementary no-Huc control support reduction of tested quinone analogues. DUQ reoxidation by bd-I supports the redox cycle. Native beta-dihydromenaquinone-9 binding is complementary structural/MS evidence, not direct bulk native-product flux. Activity is not extended to every quinone.

### node respiratory_atp_synthesis and edge 6

graph: supported. Targets: traitmech:000131.

Huc-driven ATP formation is demonstrated with mycobacterial Huc, E. coli bd-I/ATP synthase and synthetic quinone-containing liposomes. No-Huc, uncoupler and ionophore controls support the chain; the supplemental additional-preparation reactions are not independent biological replicates. Huc is not a proton pump and the native ATP/H2 yield is calculated, not measured Huc-specific flux.

### edge 7, canonical_examples[0] and OPEN discussion

scope: supported. Targets: traitmech:000131.

Hydrogenase/terminal-oxidase strains, H2/O2 assays and inhibitors support Huc coupling to native aerobic respiration through the quinone pool. Residual azide activity, metabolic compensation and other substrates limit exclusive bcc-aa3-routing claims. Cellular valinomycin sensitivity is not an intrinsic catalytic requirement; co-migration is not a resolved stable complex.

### HucL/HucS protein examples and gene symbols

grounding: supported. Targets: traitmech:000131.

A0QUM7/hybC and A0QUM6/hybA are locus-matched unreviewed references with protein-level evidence, experimental EM PDB7UTD and primary Grinter DOI/PMID links. Entry120/121, sequence1 and taxon246196 are preserved. Source aliases hucL/hucS differ from native hybC/hybA; reference sequences, resolved residues, PRC1 gylR/hhyS alterations and N-terminal tag are distinguished from the earlier C-terminal construct.

### All exact complex/activity/process/chemical identities and label-only nodes

grounding: supported. Targets: traitmech:000131.

Native GO/ChEBI terms are active and have matching semantic namespaces. The generic hydrogenase complex/activity and quinone class are restricted to the represented Huc branch. Broader InterPro subunit families are not exact Huc identities. CHEBI24646 specifically denotes 1,4-benzenediols and is rejected for a generic corresponding-quinol product. No exhaustive absence of another term is claimed.

### Manifest, guarded writer, history and corrected corpus audit

provenance: supported. Targets: traitmech:000131.

Eighteen selected source objects have verified local library hashes and receipt states; ten excerpts match retained text. Drive publication remains pending. Guarded curation and append-only history preserve PROPOSED status. A corpus node-ID collision was corrected before the successful maintained preparation; historical failed checks were retained privately.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1038/s41586-023-05781-7; https://www.nature.com/articles/s41586-023-05781-7.pdf | supports | Published Nature article: complete main text, Methods and Extended Data legends; main Figures 1–4 and Extended Data 1–9 inspected. Other reporting material and videos not comprehensively reviewed. Structural models and simulated channel mutants are separated from demonstrated chemistry. |
| source-2 | source:nature:hydrogen-grinter2023-supplement-pdf; https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-023-05781-7/MediaObjects/41586_2023_5781_MOESM1_ESM.pdf | supports | Publisher-linked 17-page supplement: complete extracted text including Notes 1–4 and references read; native pages 1–11, all five figures and four tables inspected. Text pages 12–17 were not separately visually inspected. |
| source-3 | source:uniprot:hydrogen-huc-locus-search-json; https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AMSMEG_2261+OR+gene_exact%3AMSMEG_2262+OR+gene_exact%3AMSMEG_2263&amp;format=json&amp;size=500 | context_only | Native Huc locus query: three entries, no pagination continuation. HucL A0QUM7 and HucS A0QUM6 use unreviewed experimental-structure examples; HucM A0QUM5 remains context. Taxon, primary citation, EM structure, entry/sequence versions and resolved-residue limits checked. |
| source-4 | doi:10.1073/pnas.2506353122; https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/PMC12318194.1.pdf | supports | Published PNAS nine-page article: complete text, Methods, all three figures and Table 1 inspected. Direct quinone-analogue reduction and mixed-species liposome ATP production are distinguished from calculated native ATP yield. |
| source-5 | source:pmc-cloud:PMC12318194-metadata-json; https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/PMC12318194.1.json | context_only | Official NLM manifest matches published DOI/PMCID, article version and main/supplement MD5 checksums; it is provenance evidence, not a biological experiment. |
| source-6 | source:pmc:hydrogen-soom2025-supplement-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/pnas.2506353122.sapp.pdf | supports | Published 13-page supplement: complete text, native title, Table S1 and all six supplementary figures inspected. No-Huc, uncoupler, ionophore and additional-preparation controls assessed; technical reactions are not reclassified as independent biological replicates. |
| source-7 | doi:10.1074/jbc.ra119.011076; https://pmc.ncbi.nlm.nih.gov/articles/PMC6916507 | supports | Public PMC main-text/Methods derivative from CBORG Tavily: complete retained body and all five figure legends read. Reference section, original PDF and separate supplement not obtained; native figures are separately retained. Cellular inhibition/deletion data do not establish universal exclusive terminal-oxidase transfer. |
| source-8 | source:pmc:hydrogen-cordero2019-figure2-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d437/6916507/b4c6462d91d4/zbc9991915120002.jpg | supports | Native article Figure 2: fractionation and co-migration inspected; these do not establish a structurally resolved Huc/terminal-oxidase complex. |
| source-9 | source:pmc:hydrogen-cordero2019-figure3-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d437/6916507/8dd406ec195b/zbc9991915120003.jpg | supports | Native article Figure 3: cellular respiratory measurements, inhibitor responses and controls inspected with main text; residual activity and co-substrate context retained. |
| source-10 | source:pmc:hydrogen-cordero2019-figure4-jpg; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d437/6916507/de97d62ed385/zbc9991915120004.jpg | supports | Native article Figure 4: hydrogenase/terminal-oxidase mutant comparisons inspected; compensation and cellular context limit exclusive-route claims. |
| source-11 | source:ols:GO0033748-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0033748 | context_only | Active molecular-function identity: hydrogenase (acceptor) activity, restricted here to quinone-accepting Huc. |
| source-12 | source:ols:GO0044569-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0044569 | context_only | Active broader NiFe hydrogenase complex identity; native Huc composition is stated separately and generic stoichiometry is not imposed. |
| source-13 | source:ols:GO0015986-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015986 | context_only | Active proton motive force-driven ATP synthesis process; the graph edge is conditional on the demonstrated mixed-species liposome system. |
| source-14 | source:ols:CHEBI18276-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18276 | context_only | Active neutral molecular hydrogen identity, formula H2 and charge zero checked. |
| source-15 | source:ols:CHEBI36141-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A36141 | context_only | Active broader quinone identity; not every member is asserted to be a Huc substrate. |
| source-16 | source:ols:CHEBI24646-json; https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A24646 | context_only | Rejected exact generic-quinol mapping: this term specifically denotes 1,4-benzenediols. |
| source-17 | source:interpro:IPR001501-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001501/ | context_only | Broader nickel-dependent hydrogenase large-subunit family inspected; not forced onto the narrower HucL functional protein class. |
| source-18 | source:interpro:IPR001821-json; https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001821/ | context_only | Broader NiFe hydrogenase small-subunit family inspected; generic family FeS/anaerobic annotations are not transferred to HucS. |

## Limits And Additional Notes

- Author self-review, without independent or human scientific sign-off; PROPOSED status preserved.
- Cordero2019 was inspected through a retained public text derivative and native Figures 2–4; original PDF, separate supplement, reference section and native Figures 1/5 were not comprehensively inspected.
- Grinter2023 reporting material and videos were not comprehensively reviewed. Channel mutations are simulations; long-range quinone transport and stable native oxidase association are not established causal edges.
- Soom2025 ATP reconstitution mixes mycobacterial Huc with E. coli bd-I/ATP synthase and synthetic quinone-containing liposomes. Calculated native ATP/H2 yield is not directly measured Huc-specific flux.
- Reference taxon/accessions and complete sequences do not certify experimental stock, tagged construct or resolved residue range. Unreviewed examples use the checked experimental-structure route.
- Other hydrogenases, terminal acceptors, exclusive native electron-transfer routing, matched light/dark growth and autonomous H2-only growth remain outside the represented branch.
- Pending library receipts establish local durability only; Drive publication is not verified. Failed prior registration attempts are retained privately with corrected successful local imports.
- This assessment covers the bounded new branch, not every known mechanism or all pre-existing record claims.
- Green corpus checks do not certify pre-existing scientific/snippet baselines.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T061857Z-huc-hydrogen-mechanism
kind: record
repository: culturebotai/TraitMech
title: Huc hydrogen oxidation with explicitly bounded respiratory coupling
started_at: '2026-12-11T05:12:35Z'
finished_at: '2026-12-11T06:18:57Z'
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
summary: Purified-enzyme, structural and cellular studies support Huc subunit membership,
  hydrogen/quinone chemistry and native respiratory coupling. ATP synthesis is scoped
  to the demonstrated mixed-species liposome reconstitution. Native yield, exclusive
  oxidase routing and atomistic structural models remain outside the established graph.
source:
  git_revision: dfae3ce35a50147b895643a57642db17fe8c6d73
  state: git_commit
  inputs:
  - path: .claude/skills/research-causal-graphs/SKILL.md
    sha256: 994b50634948f5cae0d8a5a57eee4dc2c840e2ade5c563495315caae62822629
    role: context
  - path: DO_NOT_WORK.md
    sha256: 9ae0b05cc06f4ce8938801287a568d535e471d06dda5e258fcdbbed222abf712
    role: context
  - path: app/dashboard/priority.html
    sha256: 114e31d8e2904d632688ca008512b09764c8638cebda8a71548a265e24769d7c
    role: context
  - path: app/dashboard/priority.json
    sha256: 541bc0fe0bc736b367fd1b6694fe40a5fc71fd42184b54515e8b31c3dbb1c2d3
    role: context
  - path: app/discussions/data.js
    sha256: 1cbe63f183c21431f36c3326537eaf6a159a2bd1d7fba34dc607d5705f3dda4f
    role: context
  - path: data/traits/metabolism/aerobic_respiration.yaml
    sha256: b5675dfc0d85e6026c145669b889b3a0d8b4b4f4882a1b13874535a658dba003
    role: context
  - path: data/traits/metabolism/dark_hydrogen_oxidation.yaml
    sha256: 2ba06a0429146af9f02d8383818b79dc894cf35f6fc0fd81edae775c7f43e3e3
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
  - path: history/records/dark_hydrogen_oxidation/2026-12-11T054250Z-codex-28520a.yaml
    sha256: 0793b8fe346eba61ecda94103491d2782d9222980ba556e978bad35e6b329eaa
    role: context
  - path: mappings/node_grounding.tsv
    sha256: d7de9b3ab04960c4775a5bc295a945bd1a72d81467830459f4793e654f82b3d0
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/data/traits.json
    sha256: 3ec06bdb660316b7d3235c8aaae705399fe0580a62b0b4acb57901f586412010
    role: context
  - path: pages/traits/metabolism/dark_hydrogen_oxidation.html
    sha256: f010faca89214a08f7149abc36a19ea1cc5ec7dac6bed6a7da7ec37c991327d0
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 0bd81ba515724e40091560be7b7a7f370b1899660d38e30a4b33bd0dbd4a7201
    role: context
  - path: research/hydrogen-causal-research-2026-12-11.md
    sha256: 9976679948314809503db516471914dc7165ee293cbe0db25304b176f58ee8b7
    role: context
  - path: research/hydrogen-causal-sources-2026-12-11.json
    sha256: bc15b48e8166f71859b66f697ed008bfc74a670360b108befeab0396d10352cc
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  target_id: traitmech:000131
  label: dark hydrogen oxidation
  path: data/traits/metabolism/dark_hydrogen_oxidation.yaml
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/metabolism/dark_hydrogen_oxidation.yaml
    role: authoritative trait record
scope:
  description: Every new graph node/edge, protein example, canonical example and changed
    discussion; preserved definition-level and older ecological-review claims are
    outside comprehensive revalidation.
  selection: One graphless microbiology metabolism record selected after methanol
    curation; target and selected source inputs were captured before guarded mutation.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000131
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected and untouched.
  - target: Other hydrogenases, terminal acceptors and complete native ATP-yield pathway
    reason: Outside this supported Huc branch; OPEN follow-up retained.
  - target: Cordero2019 original PDF, separate supplement, reference section and native
      Figures 1/5; Grinter reporting material and videos
    reason: Not comprehensively inspected; no dependent claim certified.
  - target: Preserved definition-level source and older review citation
    reason: Not comprehensively revalidated by this new-graph assessment.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just audit-uniprot --merge-existing --accession A0QUM7 --accession A0QUM6
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Maintained command passed on the corrected curation; structural validity
    does not certify scientific support for pre-existing corpus claims.
  target_ids:
  - traitmech:000131
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full repository QC passed on the exact source commit.
  target_ids:
  - traitmech:000131
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: All public input hashes match exact committed blobs; selected private source
    hashes are pinned in the manifest.
  target_ids:
  - traitmech:000131
  command: uv run python .temp/causal-20261210/inspect_hydrogen_final.py
  exit_code: 0
  expected_exit_code: 0
- check_id: source-canary
  name: source-canary
  status: passed
  required: true
  summary: Corrected candidate passed schema, graph, predicate, snippet, native identity
    and protein-coverage checks. Ten excerpts match retained text; maintained scientific
    fields equal the candidate.
  target_ids:
  - traitmech:000131
  command: uv run python .temp/causal-20261210/check_hydrogen_draft.py
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Search entry equals the record and rendered graph scientific fields match
    it; other changed pages contain corpus timestamps only.
  target_ids:
  - traitmech:000131
  command: uv run python .temp/causal-20261210/verify_hydrogen_products.py
  exit_code: 0
  expected_exit_code: 0
- check_id: cordero-source-limits
  name: Cordero2019 original PDF and separate supplement
  status: unavailable
  required: false
  target_ids:
  - traitmech:000131
  summary: Retained public PMC main-text/Methods derivative, all figure legends and
    native Figures 2–4 were inspected. Original PDF, separate supplement, reference
    section and native Figures 1/5 are not comprehensively certified.
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1038/s41586-023-05781-7
  locator: https://www.nature.com/articles/s41586-023-05781-7.pdf
  accessed_at: '2026-12-11T05:14:07.042765Z'
  support: supports
  summary: 'Published Nature article: complete main text, Methods and Extended Data
    legends; main Figures 1–4 and Extended Data 1–9 inspected. Other reporting material
    and videos not comprehensively reviewed. Structural models and simulated channel
    mutants are separated from demonstrated chemistry.'
  snapshot_sha256: e7a94d9c7ec9a0131f3b31f99791c85aa09c148b591417e3cb093f4b87ffc25f
- evidence_id: source-2
  kind: primary_source
  reference: source:nature:hydrogen-grinter2023-supplement-pdf
  locator: https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-023-05781-7/MediaObjects/41586_2023_5781_MOESM1_ESM.pdf
  accessed_at: '2026-12-11T05:22:42.744954Z'
  support: supports
  summary: 'Publisher-linked 17-page supplement: complete extracted text including
    Notes 1–4 and references read; native pages 1–11, all five figures and four tables
    inspected. Text pages 12–17 were not separately visually inspected.'
  snapshot_sha256: 2896945c70d287b46e2e084be939f64e92277de86f0a1fd4dbc53b0075658fa1
- evidence_id: source-3
  kind: database
  reference: source:uniprot:hydrogen-huc-locus-search-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=gene_exact%3AMSMEG_2261+OR+gene_exact%3AMSMEG_2262+OR+gene_exact%3AMSMEG_2263&format=json&size=500
  accessed_at: '2026-12-11T05:22:32.266255Z'
  support: context_only
  summary: 'Native Huc locus query: three entries, no pagination continuation. HucL
    A0QUM7 and HucS A0QUM6 use unreviewed experimental-structure examples; HucM A0QUM5
    remains context. Taxon, primary citation, EM structure, entry/sequence versions
    and resolved-residue limits checked.'
  snapshot_sha256: 401a953d966b2bde9279f3366ff7c4cadcadd478c7c1865f68607cec44e6bd6c
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1073/pnas.2506353122
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/PMC12318194.1.pdf
  accessed_at: '2026-12-11T05:29:35.544467Z'
  support: supports
  summary: 'Published PNAS nine-page article: complete text, Methods, all three figures
    and Table 1 inspected. Direct quinone-analogue reduction and mixed-species liposome
    ATP production are distinguished from calculated native ATP yield.'
  snapshot_sha256: 122facc7b780391ada067509d8e01be39cf555cb1297cad048dc71cab0434c63
- evidence_id: source-5
  kind: database
  reference: source:pmc-cloud:PMC12318194-metadata-json
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/PMC12318194.1.json
  accessed_at: '2026-12-11T05:29:10.636936Z'
  support: context_only
  summary: Official NLM manifest matches published DOI/PMCID, article version and
    main/supplement MD5 checksums; it is provenance evidence, not a biological experiment.
  snapshot_sha256: e7f3d5fc3f870b2b4a1e7b25c66a5d6505f2b8b4ec8fa7549c9478042995639e
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:hydrogen-soom2025-supplement-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC12318194.1/pnas.2506353122.sapp.pdf
  accessed_at: '2026-12-11T05:31:58.808227Z'
  support: supports
  summary: 'Published 13-page supplement: complete text, native title, Table S1 and
    all six supplementary figures inspected. No-Huc, uncoupler, ionophore and additional-preparation
    controls assessed; technical reactions are not reclassified as independent biological
    replicates.'
  snapshot_sha256: 9000f484547c7d9fba262d5ba8800a2615257e8001b069d41f663aa71dd8297a
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1074/jbc.ra119.011076
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC6916507
  accessed_at: '2026-12-11T05:16:52.542809Z'
  support: supports
  summary: 'Public PMC main-text/Methods derivative from CBORG Tavily: complete retained
    body and all five figure legends read. Reference section, original PDF and separate
    supplement not obtained; native figures are separately retained. Cellular inhibition/deletion
    data do not establish universal exclusive terminal-oxidase transfer.'
  snapshot_sha256: 5118a4c3205cad17d7ac24a9a2a1abd9cd2dad8388ee5e74c13a61b898bd2787
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:hydrogen-cordero2019-figure2-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d437/6916507/b4c6462d91d4/zbc9991915120002.jpg
  accessed_at: '2026-12-11T05:32:01.094717Z'
  support: supports
  summary: 'Native article Figure 2: fractionation and co-migration inspected; these
    do not establish a structurally resolved Huc/terminal-oxidase complex.'
  snapshot_sha256: 106ab4142023f38b7ea9918ea131c289518d5c1b80242ab89276c3b5b69efdd1
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:hydrogen-cordero2019-figure3-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d437/6916507/8dd406ec195b/zbc9991915120003.jpg
  accessed_at: '2026-12-11T05:34:48.277329Z'
  support: supports
  summary: 'Native article Figure 3: cellular respiratory measurements, inhibitor
    responses and controls inspected with main text; residual activity and co-substrate
    context retained.'
  snapshot_sha256: 3d8956301a2a2ec4506f78902e02fe78abd3b57b131adfa19514b403f89935a0
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:hydrogen-cordero2019-figure4-jpg
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d437/6916507/de97d62ed385/zbc9991915120004.jpg
  accessed_at: '2026-12-11T05:32:01.518764Z'
  support: supports
  summary: 'Native article Figure 4: hydrogenase/terminal-oxidase mutant comparisons
    inspected; compensation and cellular context limit exclusive-route claims.'
  snapshot_sha256: ff0f7b5c0b42e40e672a14167afb78d3b8725a97e1f56914f3ce5f3e56db2a02
- evidence_id: source-11
  kind: database
  reference: source:ols:GO0033748-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0033748
  accessed_at: '2026-12-11T05:35:02.779588Z'
  support: context_only
  summary: 'Active molecular-function identity: hydrogenase (acceptor) activity, restricted
    here to quinone-accepting Huc.'
  snapshot_sha256: 60729e60792d12d2abdd9be1161d83faceca0bcf7aa2686f2ad2f429859015c2
- evidence_id: source-12
  kind: database
  reference: source:ols:GO0044569-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0044569
  accessed_at: '2026-12-11T05:35:03.618789Z'
  support: context_only
  summary: Active broader NiFe hydrogenase complex identity; native Huc composition
    is stated separately and generic stoichiometry is not imposed.
  snapshot_sha256: b03ebe2e41119018403c8f99cb74bcb1b3ad4edd971e9c1a4d7b24cdb798bb7e
- evidence_id: source-13
  kind: database
  reference: source:ols:GO0015986-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0015986
  accessed_at: '2026-12-11T05:35:04.322708Z'
  support: context_only
  summary: Active proton motive force-driven ATP synthesis process; the graph edge
    is conditional on the demonstrated mixed-species liposome system.
  snapshot_sha256: cdf49bae5592991e0fa74aff7895310568601c55994a43d22c3a58de9dab296c
- evidence_id: source-14
  kind: database
  reference: source:ols:CHEBI18276-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A18276
  accessed_at: '2026-12-11T05:35:05.029941Z'
  support: context_only
  summary: Active neutral molecular hydrogen identity, formula H2 and charge zero
    checked.
  snapshot_sha256: f7d397d8173862f8c448f1c00cf8595d93531a56b090becf85b33f3fa0ec3434
- evidence_id: source-15
  kind: database
  reference: source:ols:CHEBI36141-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A36141
  accessed_at: '2026-12-11T05:35:05.767762Z'
  support: context_only
  summary: Active broader quinone identity; not every member is asserted to be a Huc
    substrate.
  snapshot_sha256: d4d3e34968f881cc1c72ad588ea5aa0c03e4dc42abb6527b6fb0b08712daed3d
- evidence_id: source-16
  kind: database
  reference: source:ols:CHEBI24646-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A24646
  accessed_at: '2026-12-11T05:35:06.444554Z'
  support: context_only
  summary: 'Rejected exact generic-quinol mapping: this term specifically denotes
    1,4-benzenediols.'
  snapshot_sha256: f74a955fa19be1866d74c767c8fbe7576b628c04c76ade79c3539bdcbdeb46d9
- evidence_id: source-17
  kind: database
  reference: source:interpro:IPR001501-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001501/
  accessed_at: '2026-12-11T05:35:07.123009Z'
  support: context_only
  summary: Broader nickel-dependent hydrogenase large-subunit family inspected; not
    forced onto the narrower HucL functional protein class.
  snapshot_sha256: 908f703765c52d7fa02a151594b43811834dfddc5c5d42c598cf907872bf9d5c
- evidence_id: source-18
  kind: database
  reference: source:interpro:IPR001821-json
  locator: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR001821/
  accessed_at: '2026-12-11T05:35:07.899603Z'
  support: context_only
  summary: Broader NiFe hydrogenase small-subunit family inspected; generic family
    FeS/anaerobic annotations are not transferred to HucS.
  snapshot_sha256: 0f0bfd608485477b82fb2eb5e4251628014ab6ee2936e671f5cd119391328492
assessments:
- assessment_id: subunit-complex
  area: graph
  topic: nodes huc_l/huc_s/huc_complex and edges 0–1
  outcome: supported
  summary: Purification and structural assignments support HucL/HucS membership. NiFe
    and three 3Fe-4S cofactors are supported by structure/spectroscopy. HucM deletion
    retains lower-molecular-weight activity; its complete stalk is not high-resolution
    experimental structure. No HucM absolute catalytic necessity, isolated-subunit
    catalysis or native oxidase supercomplex is inferred.
  target_ids:
  - traitmech:000131
  evidence_ids:
  - source-1
- assessment_id: hydrogen-catalysis
  area: graph
  topic: node huc_hydrogenase_acceptor_activity and edges 2–3
  outcome: supported
  summary: Purified Huc gas-consumption/electrode assays and no-enzyme controls support
    H2-oxidizing activity. Different acceptors and gas conditions prevent an unqualified
    rate ranking. Atmospheric affinity does not establish autonomous H2-only growth
    or a matched light/dark growth phenotype.
  target_ids:
  - traitmech:000131
  evidence_ids:
  - source-1
- assessment_id: quinone-redox
  area: graph
  topic: nodes quinone/quinol and edges 4–5
  outcome: supported
  summary: Published spectroscopic assays and supplementary no-Huc control support
    reduction of tested quinone analogues. DUQ reoxidation by bd-I supports the redox
    cycle. Native beta-dihydromenaquinone-9 binding is complementary structural/MS
    evidence, not direct bulk native-product flux. Activity is not extended to every
    quinone.
  target_ids:
  - traitmech:000131
  evidence_ids:
  - source-4
  - source-1
- assessment_id: conditional-atp
  area: graph
  topic: node respiratory_atp_synthesis and edge 6
  outcome: supported
  summary: Huc-driven ATP formation is demonstrated with mycobacterial Huc, E. coli
    bd-I/ATP synthase and synthetic quinone-containing liposomes. No-Huc, uncoupler
    and ionophore controls support the chain; the supplemental additional-preparation
    reactions are not independent biological replicates. Huc is not a proton pump
    and the native ATP/H2 yield is calculated, not measured Huc-specific flux.
  target_ids:
  - traitmech:000131
  evidence_ids:
  - source-4
- assessment_id: native-trait-bridge
  area: scope
  topic: edge 7, canonical_examples[0] and OPEN discussion
  outcome: supported
  summary: Hydrogenase/terminal-oxidase strains, H2/O2 assays and inhibitors support
    Huc coupling to native aerobic respiration through the quinone pool. Residual
    azide activity, metabolic compensation and other substrates limit exclusive bcc-aa3-routing
    claims. Cellular valinomycin sensitivity is not an intrinsic catalytic requirement;
    co-migration is not a resolved stable complex.
  target_ids:
  - traitmech:000131
  evidence_ids:
  - source-7
  - source-1
  - source-4
- assessment_id: native-identities
  area: grounding
  topic: HucL/HucS protein examples and gene symbols
  outcome: supported
  summary: A0QUM7/hybC and A0QUM6/hybA are locus-matched unreviewed references with
    protein-level evidence, experimental EM PDB7UTD and primary Grinter DOI/PMID links.
    Entry120/121, sequence1 and taxon246196 are preserved. Source aliases hucL/hucS
    differ from native hybC/hybA; reference sequences, resolved residues, PRC1 gylR/hhyS
    alterations and N-terminal tag are distinguished from the earlier C-terminal construct.
  target_ids:
  - traitmech:000131
  evidence_ids:
  - source-1
  - source-3
- assessment_id: ontology-scope
  area: grounding
  topic: All exact complex/activity/process/chemical identities and label-only nodes
  outcome: supported
  summary: Native GO/ChEBI terms are active and have matching semantic namespaces.
    The generic hydrogenase complex/activity and quinone class are restricted to the
    represented Huc branch. Broader InterPro subunit families are not exact Huc identities.
    CHEBI24646 specifically denotes 1,4-benzenediols and is rejected for a generic
    corresponding-quinol product. No exhaustive absence of another term is claimed.
  target_ids:
  - traitmech:000131
  evidence_ids:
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
  topic: Manifest, guarded writer, history and corrected corpus audit
  outcome: supported
  summary: Eighteen selected source objects have verified local library hashes and
    receipt states; ten excerpts match retained text. Drive publication remains pending.
    Guarded curation and append-only history preserve PROPOSED status. A corpus node-ID
    collision was corrected before the successful maintained preparation; historical
    failed checks were retained privately.
  target_ids:
  - traitmech:000131
  evidence_ids:
  - source-1
  - source-4
  - source-7
findings: []
actions: []
links:
- research/hydrogen-causal-research-2026-12-11.md
- research/hydrogen-causal-sources-2026-12-11.json
- history/records/dark_hydrogen_oxidation/2026-12-11T054250Z-codex-28520a.yaml
limitations:
- Author self-review, without independent or human scientific sign-off; PROPOSED status
  preserved.
- Cordero2019 was inspected through a retained public text derivative and native Figures
  2–4; original PDF, separate supplement, reference section and native Figures 1/5
  were not comprehensively inspected.
- Grinter2023 reporting material and videos were not comprehensively reviewed. Channel
  mutations are simulations; long-range quinone transport and stable native oxidase
  association are not established causal edges.
- Soom2025 ATP reconstitution mixes mycobacterial Huc with E. coli bd-I/ATP synthase
  and synthetic quinone-containing liposomes. Calculated native ATP/H2 yield is not
  directly measured Huc-specific flux.
- Reference taxon/accessions and complete sequences do not certify experimental stock,
  tagged construct or resolved residue range. Unreviewed examples use the checked
  experimental-structure route.
- Other hydrogenases, terminal acceptors, exclusive native electron-transfer routing,
  matched light/dark growth and autonomous H2-only growth remain outside the represented
  branch.
- Pending library receipts establish local durability only; Drive publication is not
  verified. Failed prior registration attempts are retained privately with corrected
  successful local imports.
- This assessment covers the bounded new branch, not every known mechanism or all
  pre-existing record claims.
- Green corpus checks do not certify pre-existing scientific/snippet baselines.
tags:
- microbiology
- hydrogen-oxidation
- huc
- causal-graphs
- primary-evidence
```
