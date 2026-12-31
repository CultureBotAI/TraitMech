# Epr1 and Npr1 in fission yeast nucleophagy

- Review: 20261219T211705Z-fission-yeast-nucleophagy-receptors
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-19T20:20:36Z
- Finished UTC: 2026-12-19T21:17:05Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Either receptor supported turnover of Pus1 and Bqt4 in fission yeast. Nup82 retained substantial processing in the absence of both receptors. The two yeast graphs represent distinct mechanisms for nuclear cargo turnover.

## Scope And Provenance

Check both yeast graphs, protein and laboratory examples, evidence, ontology scope and open distinctions among cargoes.

Selection: The prior assessment covered Atg39. Full article, figures, workbooks and reviewed sequence entries now support a separate fission yeast graph.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2577ff02908eeee856ebbfec34507601be4b5ec2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000643 | data/traits/physiology/nucleophagy.yaml | maintained | nucleophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000643 | The maintained check or regeneration completed successfully. |
| qc | passed | True | traitmech:000643 | Full QC passed at the source commit. |
| originals | passed | True | traitmech:000643 | All seven new excerpts and seven earlier excerpts matched original article XML. |
| reporters | passed | True | traitmech:000643 | Recalculated the four sets of reporter summaries and checked strain table rows, figures and library receipts for the manifest. |
| candidate | passed | True | traitmech:000643 | The candidate passed the graph, predicate, snippet, protein coverage and node type checks in the source corpus. |
| products | passed | True | traitmech:000643 | The rendered evidence matches the record. The two protein examples match their entries. The earlier graph and unrelated search entries are unchanged. |
| committed-inputs | passed | True | traitmech:000643 | The inspected files match the source commit. |
| Abstract comparison | passed | True | traitmech:000643 | Ten excerpts matched Europe PMC abstracts, including the five legacy excerpts. All nine others matched primary full text. |
| Reference sequences | passed | True | traitmech:000643 | All three accession, taxon and version checks passed in the private candidate. |

## Scientific And Domain Assessments

### What does the trait cover?

identity: supported. Targets: traitmech:000643.

Turnover of parts of the nucleus fits the existing definition. The graph represents one macroautophagic route. Whole nuclei, microautophagy and universal selectivity remain separate questions.

### Does the new evidence change the Atg39 mechanism?

graph: supported. Targets: traitmech:000643.

The existing graph still links Atg39 to an adaptor activity, that activity to nucleophagy, and nuclear turnover to the phenotype. Its chain is unchanged. The two follow-up studies qualify membrane release and completion.

### Why assign an adaptor role to Epr1?

graph: supported. Targets: traitmech:000643.

In the joint absence of both receptors, Epr1 restored Pus1 and Bqt4 processing. An interaction-defective form failed in that comparison. This supports Epr1 as an alternative contributor in the cell. It does not require the two receptors to form a complex.

### What establishes the Npr1 contribution?

graph: supported. Targets: traitmech:000643.

Physical association with Atg8 and restoration of reporter processing by Npr1 support an adaptor function. The failed restoration by an interaction-defective version provides a functional comparison. Proximity by itself would be insufficient.

### How does receptor action relate to turnover?

graph: supported. Targets: traitmech:000643.

Pus1 and Bqt4 retain substantial processing with either receptor alone. Joint loss leaves about 3% and 4% processing, respectively. Nup82 retains about 60% processing in that comparison. The edge to nucleophagy covers selected reporters.

### Which endpoint supports the phenotype?

graph: supported. Targets: traitmech:000643.

Release of free tag from nuclear reporters, with an Atg5 comparison, supports nuclear cargo processing. The timing of envelope protrusions supplies context. Some puncta fail to progress, so imaging alone would not establish turnover.

### How reproducible are the published summaries?

evidence: supported. Targets: traitmech:000643.

The 20 means and sample deviations agree within 0.005 percentage points. Rounding degrees of freedom down reproduces all 16 displayed p values. That is an inference about rounding. The observations do not show equivalence for Nup82 or identical roles for Ker1.

### Which organisms and stocks do the examples identify?

grounding: supported. Targets: traitmech:000643.

The species examples refer to particular published reporters. The UniProt reference strains supply protein identities. DY51166 and DY51168 are separate entries. The earlier BY4741 example likewise remains distinct from S288c.

### Does the registry establish the receptor names?

grounding: supported. Targets: traitmech:000643.

The study links Npr1 to SPCC70.04c, the ORF name in O74525. Epr1 is named in O14213. Reference sequences, partial domain matches and biological functions cannot replace the whole receptor identities. The reviewed labels keep each protein distinct.

### What was reverified?

provenance: supported. Targets: traitmech:000643.

Seven earlier excerpts and seven new excerpts matched article XML. Five older citations were checked at abstract level. Multiple representations of a single study supply complementary checks. They do not constitute independent replication.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| mochida2022xml | doi:10.1083/jcb.202103178; https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/PMC8789198.1.xml?md5=92116b1a00584567f5edf44d5f0e0353 — Results on Atg39, Atg8 and Tal1 | supports | The budding yeast example connects Atg39 and Atg8 association to turnover of nuclear material. The graph preserves the qualifications in the prior review. |
| mochida2022pdf | doi:10.1083/jcb.202103178; https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/PMC8789198.1.pdf?md5=079394fd87bba5e49f8b2c114e1d708e — Published figures cited in the earlier review | supports | The earlier review separates membrane geometry from degradation. This pass verified the identity of the archived PDF. |
| mochida2022strains | source:nucph-mochida2022strains:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/JCB_202103178_TableS1.docx?md5=f3342911b73c28a726b0998fc2160b30 — Table S1, YKM1535 | supports | The earlier assessment identifies the BY4741 reporter example and separates it from the S288c reference. |
| mochida2022plasmids | source:nucph-mochida2022plasmids:original; https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/JCB_202103178_TableS2.docx?md5=2f6fbae9209f14114042e82f4689c85a — Earlier construct inventory | supports | The listed constructs do not establish sequence identity of each assayed stock. |
| timeline2025xml | doi:10.1038/s41556-025-01612-1; https://pmc-oa-opendata.s3.amazonaws.com/PMC11908896.1/PMC11908896.1.xml?md5=8c996d5609bf55d653513961f8bda843 — Excerpt on Dnm1 and nuclear membrane fission | supports | Perturbation can affect a stage after inner membrane fission. Cargo association alone does not demonstrate efficient completion. |
| liu2026xml | doi:10.1073/pnas.2620353123; https://pmc-oa-opendata.s3.amazonaws.com/PMC13643140.1/PMC13643140.1.xml?md5=9c5dbe9b97e9c52e195eb75dde7fe9e8 — Excerpt on attachment to the envelope | supports | Receptor puncta can extend without release. The earlier graph avoids assigning a scission activity to Atg39. |
| Q06159 | source:uniprot:Q06159-json; https://rest.uniprot.org/uniprotkb/Q06159.json — Budding yeast Atg39 | supports | The earlier example retains its reviewed name and reference taxon. The live audit confirms version 133. |
| GO0160247 | source:ols:GO0160247-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0160247 — Term and definition | supports | The activity links cargo to a phagophore. The annotation here interprets the combined cellular evidence. |
| GO0044804 | source:ols:GO0044804-json; https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0044804 — Term and definition | supports | The process covers turnover of parts or the whole nucleus. The fission yeast graph represents partial turnover. |
| taxonomy4932 | source:uniprot-taxonomy:4932-json; https://rest.uniprot.org/taxonomy/4932.json — Budding yeast species | supports | The earlier laboratory example remains at species level. |
| maxml | doi:10.1038/s41467-026-71237-x; https://pmc-oa-opendata.s3.amazonaws.com/PMC13201548.1/PMC13201548.1.xml — Figures 1–4 and associated Results | supports | Restoration of Pus1 and Bqt4 processing supports the overlapping role of the receptors. Nup82 retains substantial processing. |
| mapdf | doi:10.1038/s41467-026-71237-x; https://pmc-oa-opendata.s3.amazonaws.com/PMC13201548.1/PMC13201548.1.pdf — Pages 3, 4, 6 and 8 | supports | Free tag, receptor interaction, loss and restoration of processing, and envelope movements are different observations. |
| eprentry | source:uniprot:O14213-json; https://rest.uniprot.org/uniprotkb/O14213.json — O14213, entry 151, sequence 1 | supports | The reviewed entry identifies epr1 at SPAC6B12.08. The protein name refers to ER-phagy. Ma and colleagues supply the nuclear role in the tested condition. |
| nprentry | source:uniprot:O74525-json; https://rest.uniprot.org/uniprotkb/O74525.json — O74525, entry 88, sequence 1 | supports | SPCC70.04c matches the locus in Figure 2a. The entry has an ORF name and no primary gene name. |
| madata | source:pmc:PMC13201548-moesm11-xlsx; https://pmc-oa-opendata.s3.amazonaws.com/PMC13201548.1/41467_2026_71237_MOESM11_ESM.xlsx — Source Data, sheet 7, D4:H6, D12:H14, D20:H22 and D28:H30 | supports | The comparison includes 60 values. Means and sample deviations were checked independently. The labels for the statistical tests depend on how degrees of freedom are handled. |
| mafig | source:pmc:PMC13201548-moesm1-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC13201548.1/41467_2026_71237_MOESM1_ESM.pdf — Supplementary Figures 3 and 4, pages 5–8 | supports | The reporter comparisons include expression controls. Only a subset of envelope-associated Atg8 puncta coincided with protrusions. |
| mabg | source:pmc:PMC13201548-moesm4-xlsx; https://pmc-oa-opendata.s3.amazonaws.com/PMC13201548.1/41467_2026_71237_MOESM4_ESM.xlsx — Supplementary Data 2, Sheet1, rows 2–9 and 32–43 | supports | DY51166 and DY51168 carry different reporters. The receptor comparisons also have separate entries. |
| reftaxon | source:uniprot:taxonomy-284812-json; https://rest.uniprot.org/taxonomy/284812.json — NCBITaxon:284812 | supports | Strain 972 is linked to the species through its parent. |
| refproteome | source:uniprot:UP000002485-json; https://rest.uniprot.org/proteomes/UP000002485.json — UP000002485 | supports | The reference proteome belongs to the strain taxon of both accessions. |
| taxonomy4896 | source:uniprot-taxonomy:4896-json; https://rest.uniprot.org/taxonomy/4896.json — NCBITaxon:4896 | supports | The species entry identifies Schizosaccharomyces pombe. |
| earlier | reviews/structured/20261214T060100Z-nucleophagy-atg39-adaptor/review.yaml; Budding yeast receptor review | supports | The prior assessment documents the independent Atg39 route, the scope of the initial evidence and open questions about release. |
| go | Gene Ontology; GO:0160247 and GO:0044804 | supports | An adaptor activity and the biological process to which it contributes are distinct from the microbial phenotype. |

## Limits And Additional Notes

- The group means describe three measurements each. Residual nuclear pore processing does not identify the route, and the reported comparison cannot establish equivalence.
- Tagged proteins and reference sequences serve different roles. The newer receptor assignment for SPCC70.04c comes from the study.
- The five legacy citations were checked against abstracts only. The route questions in the previous review remain open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T211705Z-fission-yeast-nucleophagy-receptors
kind: record
repository: culturebotai/TraitMech
title: Epr1 and Npr1 in fission yeast nucleophagy
started_at: '2026-12-19T20:20:36Z'
finished_at: '2026-12-19T21:17:05Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the sources, reporter data, accession records
    and previous review. No independent reviewer signed off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Either receptor supported turnover of Pus1 and Bqt4 in fission yeast. Nup82
  retained substantial processing in the absence of both receptors. The two yeast
  graphs represent distinct mechanisms for nuclear cargo turnover.
source:
  git_revision: 2577ff02908eeee856ebbfec34507601be4b5ec2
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
    sha256: fe87766f884ba1f9a578b3927f887a2537405055415e3aebd49e69f53702e9b1
    role: context
  - path: app/dashboard/priority.json
    sha256: 8d990dd79e49bd30c21ae88191652b4e488174463dd6558b9767229caff9cde3
    role: context
  - path: app/discussions/data.js
    sha256: 2066dd914c4d5c8c26a48a3feb95dc851e20a8904f0f8b1c238291a7fd11b0cf
    role: context
  - path: data/traits/physiology/nucleophagy.yaml
    sha256: 56b4b5bb61b3de169aaff2f9e3b2bf5f7affc43bc977fa07fbab0eb59b0241b1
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/nucleophagy/2026-12-19T202116Z-codex-963715.yaml
    sha256: 6d23f55db1b6a14566e0df9df501bd4e972f98d15b954f96d07470bd66d2b594
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: a195f29f333f32811a7dfe33148b771d7108e063910014a9b863f289fb6698cc
    role: context
  - path: pages/category/physiology.html
    sha256: c773209ec3c258c03a16e5fae2bd9fffc2613a56f00bbd44ee328b96e8cb5a40
    role: context
  - path: pages/data/traits.json
    sha256: 3471ba317564fb0643c05399060b61b677e693e75968c3c52cc2acacb5e52cf7
    role: context
  - path: pages/traits/physiology/nucleophagy.html
    sha256: 12cf089b1ac1808fb8060f5b9fdef9b6e59889cfc4959409c31677906587d780
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: a4f7ba504dc6f64967a32e8dce1cd03cde7ed6a073bc404f2fa2830bc784e8dc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6f0d2dad78bd80ce164448d4a6a58cc0bca0c555c82268aaf678589beb1e3e57
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: dac6c51a44e3dfd08c6a56ec4ddd1cf1660977553e1f470268fcfcc2a93b50df
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 397f0ad7b5251e539817b298329fcdd8e906233d3d6989ebcd7b9175da4eb974
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 7df5988ecde3f2901f5349befbbb5e6499af2a8cc9ae40eeb46f85c996bed688
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 31874a8bf332d5e69e0cf69d7f5676d6fef5aff9e09652937bbba54964e598e7
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: ce5005b48eb1517de6c957a598326f0961ad037c85b39018cbf4592451936bf5
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 5f842621d870f704be3bf6023b1e6bfbbdcb2112a358d0fc230209c28a7ba3e0
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 21c1e527b570f8fb76919ff63bdb3f998fee8265d31236ffedd1445030a86ff9
    role: context
  - path: research/nucleophagy-causal-research-2026-12-14.md
    sha256: 2e7e853d737eda14422fa13a649684c3825257870b937b742fc05f19e16c76de
    role: context
  - path: research/nucleophagy-causal-research-2026-12-19.md
    sha256: 2e66d54d08b86804b2a0187981c641d63d3da6a3dc1695919151031b49b143cd
    role: context
  - path: research/nucleophagy-causal-sources-2026-12-14.json
    sha256: d497919dee0f0d7170f0c8ce9ae9989fbc719fe1ef5a8a840253d64a32b08aca
    role: context
  - path: research/nucleophagy-causal-sources-2026-12-19.json
    sha256: 020acc123eecd4de21b59eb445b929b0900310bbf83f81c1b6006834252338a6
    role: context
  - path: reviews/structured/20261214T060100Z-nucleophagy-atg39-adaptor/review.yaml
    sha256: 4f9f1c6c5c13e10011d7655bb8d46488c0df9f9a68c13fbe5ae67676dfb10e69
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/nucleophagy.yaml
  target_id: traitmech:000643
  label: nucleophagy
  ownership_note: Review the evidence for overlapping receptor functions in fission
    yeast. Keep reporter processing distinct from membrane deformation and preserve
    the budding yeast graph.
scope:
  description: Check both yeast graphs, protein and laboratory examples, evidence,
    ontology scope and open distinctions among cargoes.
  selection: The prior assessment covered Atg39. Full article, figures, workbooks
    and reviewed sequence entries now support a separate fission yeast graph.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000643
  exclusions:
  - target: New densitometry and reassessment of the original five papers beyond their
      abstracts
    reason: The reporter comparison uses the released source data. The initial references
      are retained for their existing scope and supply no new receptor edges.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: The maintained check or regeneration completed successfully.
  target_ids:
  - traitmech:000643
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed at the source commit.
  target_ids:
  - traitmech:000643
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: originals
  name: originals
  status: passed
  required: true
  summary: All seven new excerpts and seven earlier excerpts matched original article
    XML.
  target_ids:
  - traitmech:000643
  command: uv run --offline python .temp/causal-20261210/verify_fisscargo_sources_v243.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: reporters
  name: reporters
  status: passed
  required: true
  summary: Recalculated the four sets of reporter summaries and checked strain table
    rows, figures and library receipts for the manifest.
  target_ids:
  - traitmech:000643
  command: uv run --offline python .temp/causal-20261210/write_fisscargo_provenance_v257.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed the graph, predicate, snippet, protein coverage and
    node type checks in the source corpus.
  target_ids:
  - traitmech:000643
  command: uv run --offline python .temp/causal-20261210/check_nuclearcargo_candidates_v257.py
    nuclearcargo check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The rendered evidence matches the record. The two protein examples match
    their entries. The earlier graph and unrelated search entries are unchanged.
  target_ids:
  - traitmech:000643
  command: uv run --offline python .temp/causal-20261210/verify_nuclearcargo_products_v257.py
    nuclearcargo v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected files match the source commit.
  target_ids:
  - traitmech:000643
  command: uv run --offline python .temp/causal-20261210/inspect_nuclearcargo_final_v1.py
    nuclearcargo v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: abstracts
  name: Abstract comparison
  status: passed
  required: true
  summary: Ten excerpts matched Europe PMC abstracts, including the five legacy excerpts.
    All nine others matched primary full text.
  target_ids:
  - traitmech:000643
  command: just verify-snippets --record .temp/causal-20261210/fisscargo-record-draft.yaml
    --out .temp/causal-20261210/fisscargo-live-snippets.tsv --delay 12
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-examples
  name: Reference sequences
  status: passed
  required: true
  summary: All three accession, taxon and version checks passed in the private candidate.
  target_ids:
  - traitmech:000643
  command: just audit-uniprot --traits-dir .temp/causal-20261210/nuclearcargo-joint-pilot243-candidates
    --out .temp/causal-20261210/fisscargo-canary-uniprot.tsv --accession Q06159,O14213,O74525
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: mochida2022xml
  kind: primary_source
  reference: doi:10.1083/jcb.202103178
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/PMC8789198.1.xml?md5=92116b1a00584567f5edf44d5f0e0353
    — Results on Atg39, Atg8 and Tal1
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The budding yeast example connects Atg39 and Atg8 association to turnover
    of nuclear material. The graph preserves the qualifications in the prior review.
  snapshot_sha256: 068332de8b522a533c1b36955783d539119494959058a53561d8e5d703009a73
- evidence_id: mochida2022pdf
  kind: primary_source
  reference: doi:10.1083/jcb.202103178
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/PMC8789198.1.pdf?md5=079394fd87bba5e49f8b2c114e1d708e
    — Published figures cited in the earlier review
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The earlier review separates membrane geometry from degradation. This pass
    verified the identity of the archived PDF.
  snapshot_sha256: 825022bf0b5a8a1ca0ff7ddcae0c720c7cc3f8100018ceae509f90288d2589cc
- evidence_id: mochida2022strains
  kind: primary_source
  reference: source:nucph-mochida2022strains:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/JCB_202103178_TableS1.docx?md5=f3342911b73c28a726b0998fc2160b30
    — Table S1, YKM1535
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The earlier assessment identifies the BY4741 reporter example and separates
    it from the S288c reference.
  snapshot_sha256: affb78d7d116ec4702c98be1ddd6326bd1c9a20cb5f0126ea9b59a74f5045ae3
- evidence_id: mochida2022plasmids
  kind: primary_source
  reference: source:nucph-mochida2022plasmids:original
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC8789198.1/JCB_202103178_TableS2.docx?md5=2f6fbae9209f14114042e82f4689c85a
    — Earlier construct inventory
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The listed constructs do not establish sequence identity of each assayed
    stock.
  snapshot_sha256: faf1e6b9db7717b1656e97b1684d90752e8b5393552d5a378e27b8b2e213525a
- evidence_id: timeline2025xml
  kind: primary_source
  reference: doi:10.1038/s41556-025-01612-1
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11908896.1/PMC11908896.1.xml?md5=8c996d5609bf55d653513961f8bda843
    — Excerpt on Dnm1 and nuclear membrane fission
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: Perturbation can affect a stage after inner membrane fission. Cargo association
    alone does not demonstrate efficient completion.
  snapshot_sha256: b1ed261cd2082b4c19400fecf03e6ae8463412cfc3122d505c0698d853a754ca
- evidence_id: liu2026xml
  kind: primary_source
  reference: doi:10.1073/pnas.2620353123
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13643140.1/PMC13643140.1.xml?md5=9c5dbe9b97e9c52e195eb75dde7fe9e8
    — Excerpt on attachment to the envelope
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: Receptor puncta can extend without release. The earlier graph avoids assigning
    a scission activity to Atg39.
  snapshot_sha256: d4345edd3b9656b4ae75c6948665d44ad0c26162a39d5d62b3ea52b76676e1a1
- evidence_id: Q06159
  kind: database
  reference: source:uniprot:Q06159-json
  locator: https://rest.uniprot.org/uniprotkb/Q06159.json — Budding yeast Atg39
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The earlier example retains its reviewed name and reference taxon. The
    live audit confirms version 133.
  snapshot_sha256: 611d86e7d6d342041c3e528536dd04bfa8d7dd4807eb59b779a99817b9ca3421
- evidence_id: GO0160247
  kind: database
  reference: source:ols:GO0160247-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0160247 —
    Term and definition
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The activity links cargo to a phagophore. The annotation here interprets
    the combined cellular evidence.
  snapshot_sha256: e5c026d2b999a33ef46f1df9e41b5fc0608c0d1a4181bf20659ed493dd0c617c
- evidence_id: GO0044804
  kind: database
  reference: source:ols:GO0044804-json
  locator: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO:0044804 —
    Term and definition
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The process covers turnover of parts or the whole nucleus. The fission
    yeast graph represents partial turnover.
  snapshot_sha256: 00fa7f08ed1a63b59cc75eb8c0a16d6a6d2c04521e6dd606a1defba159b73d90
- evidence_id: taxonomy4932
  kind: database
  reference: source:uniprot-taxonomy:4932-json
  locator: https://rest.uniprot.org/taxonomy/4932.json — Budding yeast species
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The earlier laboratory example remains at species level.
  snapshot_sha256: 1a6c0b4fc804f45969573b7d0cec1e375ac361a2aae51313e7bb76ecfbff3c0b
- evidence_id: maxml
  kind: primary_source
  reference: doi:10.1038/s41467-026-71237-x
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13201548.1/PMC13201548.1.xml
    — Figures 1–4 and associated Results
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: Restoration of Pus1 and Bqt4 processing supports the overlapping role of
    the receptors. Nup82 retains substantial processing.
  snapshot_sha256: beb17e509b39f090a22a16b478324bf0fae1856b4f86e9551e8447544fb89e5d
- evidence_id: mapdf
  kind: primary_source
  reference: doi:10.1038/s41467-026-71237-x
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13201548.1/PMC13201548.1.pdf
    — Pages 3, 4, 6 and 8
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: Free tag, receptor interaction, loss and restoration of processing, and
    envelope movements are different observations.
  snapshot_sha256: 27b6089d36ec63e1625aa6c5140ab1ebfa6d120f700df7b260e528fdd5b34f79
- evidence_id: eprentry
  kind: database
  reference: source:uniprot:O14213-json
  locator: https://rest.uniprot.org/uniprotkb/O14213.json — O14213, entry 151, sequence
    1
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The reviewed entry identifies epr1 at SPAC6B12.08. The protein name refers
    to ER-phagy. Ma and colleagues supply the nuclear role in the tested condition.
  snapshot_sha256: 16d90b3e40cd8f5cdae6ab79ab9a9d97c4b471025a0983e615761a0a3a74fe24
- evidence_id: nprentry
  kind: database
  reference: source:uniprot:O74525-json
  locator: https://rest.uniprot.org/uniprotkb/O74525.json — O74525, entry 88, sequence
    1
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: SPCC70.04c matches the locus in Figure 2a. The entry has an ORF name and
    no primary gene name.
  snapshot_sha256: e949c69493023d9b0c53f105da381af303b9a9848d7ca31d421b0934fa9e8d57
- evidence_id: madata
  kind: primary_source
  reference: source:pmc:PMC13201548-moesm11-xlsx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13201548.1/41467_2026_71237_MOESM11_ESM.xlsx
    — Source Data, sheet 7, D4:H6, D12:H14, D20:H22 and D28:H30
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The comparison includes 60 values. Means and sample deviations were checked
    independently. The labels for the statistical tests depend on how degrees of freedom
    are handled.
  snapshot_sha256: 47242f6ef7d14dd3d0521c2cc2471d40f43b91579fa1d9e34aabcdf688d9a83b
- evidence_id: mafig
  kind: primary_source
  reference: source:pmc:PMC13201548-moesm1-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13201548.1/41467_2026_71237_MOESM1_ESM.pdf
    — Supplementary Figures 3 and 4, pages 5–8
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The reporter comparisons include expression controls. Only a subset of
    envelope-associated Atg8 puncta coincided with protrusions.
  snapshot_sha256: 19492deeb3ef6939f4f91c26b14a51f189b567ce93907668207acb5a582c01de
- evidence_id: mabg
  kind: primary_source
  reference: source:pmc:PMC13201548-moesm4-xlsx
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC13201548.1/41467_2026_71237_MOESM4_ESM.xlsx
    — Supplementary Data 2, Sheet1, rows 2–9 and 32–43
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: DY51166 and DY51168 carry different reporters. The receptor comparisons
    also have separate entries.
  snapshot_sha256: 30f2541de77012088cf1cbc6dcadfc4d6d1fcd13831f31621446d2eff6492d1d
- evidence_id: reftaxon
  kind: database
  reference: source:uniprot:taxonomy-284812-json
  locator: https://rest.uniprot.org/taxonomy/284812.json — NCBITaxon:284812
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: Strain 972 is linked to the species through its parent.
  snapshot_sha256: 3b78267f00e0ce7d290c9899372e09e2cb7f25d9d13fb832d21f45c9e24a39ce
- evidence_id: refproteome
  kind: database
  reference: source:uniprot:UP000002485-json
  locator: https://rest.uniprot.org/proteomes/UP000002485.json — UP000002485
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The reference proteome belongs to the strain taxon of both accessions.
  snapshot_sha256: 3701ca8c208df94fb78bc9de40b3b797f783e551d68bceffad4486302f75ca03
- evidence_id: taxonomy4896
  kind: database
  reference: source:uniprot-taxonomy:4896-json
  locator: https://rest.uniprot.org/taxonomy/4896.json — NCBITaxon:4896
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The species entry identifies Schizosaccharomyces pombe.
  snapshot_sha256: 40efab4a26c4564d44f999cf690971857fa247eb31a12663ac2afe0886733438
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261214T060100Z-nucleophagy-atg39-adaptor/review.yaml
  locator: Budding yeast receptor review
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: The prior assessment documents the independent Atg39 route, the scope of
    the initial evidence and open questions about release.
  snapshot_sha256: 4f9f1c6c5c13e10011d7655bb8d46488c0df9f9a68c13fbe5ae67676dfb10e69
- evidence_id: go
  kind: authority
  reference: Gene Ontology
  locator: GO:0160247 and GO:0044804
  accessed_at: '2026-12-19T20:20:36Z'
  support: supports
  summary: An adaptor activity and the biological process to which it contributes
    are distinct from the microbial phenotype.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
assessments:
- assessment_id: identity
  area: identity
  topic: What does the trait cover?
  outcome: supported
  summary: Turnover of parts of the nucleus fits the existing definition. The graph
    represents one macroautophagic route. Whole nuclei, microautophagy and universal
    selectivity remain separate questions.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - earlier
  - GO0044804
  - maxml
- assessment_id: budding
  area: graph
  topic: Does the new evidence change the Atg39 mechanism?
  outcome: supported
  summary: The existing graph still links Atg39 to an adaptor activity, that activity
    to nucleophagy, and nuclear turnover to the phenotype. Its chain is unchanged.
    The two follow-up studies qualify membrane release and completion.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - mochida2022xml
  - mochida2022pdf
  - timeline2025xml
  - liu2026xml
  - earlier
- assessment_id: epr
  area: graph
  topic: Why assign an adaptor role to Epr1?
  outcome: supported
  summary: In the joint absence of both receptors, Epr1 restored Pus1 and Bqt4 processing.
    An interaction-defective form failed in that comparison. This supports Epr1 as
    an alternative contributor in the cell. It does not require the two receptors
    to form a complex.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - maxml
  - mapdf
  - mafig
  - GO0160247
- assessment_id: npr
  area: graph
  topic: What establishes the Npr1 contribution?
  outcome: supported
  summary: Physical association with Atg8 and restoration of reporter processing by
    Npr1 support an adaptor function. The failed restoration by an interaction-defective
    version provides a functional comparison. Proximity by itself would be insufficient.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - maxml
  - mapdf
  - mafig
  - GO0160247
- assessment_id: overlap
  area: graph
  topic: How does receptor action relate to turnover?
  outcome: supported
  summary: Pus1 and Bqt4 retain substantial processing with either receptor alone.
    Joint loss leaves about 3% and 4% processing, respectively. Nup82 retains about
    60% processing in that comparison. The edge to nucleophagy covers selected reporters.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - maxml
  - madata
  - mafig
- assessment_id: turnover
  area: graph
  topic: Which endpoint supports the phenotype?
  outcome: supported
  summary: Release of free tag from nuclear reporters, with an Atg5 comparison, supports
    nuclear cargo processing. The timing of envelope protrusions supplies context.
    Some puncta fail to progress, so imaging alone would not establish turnover.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - mapdf
  - maxml
  - mafig
  - GO0044804
- assessment_id: statistics
  area: evidence
  topic: How reproducible are the published summaries?
  outcome: supported
  summary: The 20 means and sample deviations agree within 0.005 percentage points.
    Rounding degrees of freedom down reproduces all 16 displayed p values. That is
    an inference about rounding. The observations do not show equivalence for Nup82
    or identical roles for Ker1.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - madata
  - mafig
- assessment_id: stocks
  area: grounding
  topic: Which organisms and stocks do the examples identify?
  outcome: supported
  summary: The species examples refer to particular published reporters. The UniProt
    reference strains supply protein identities. DY51166 and DY51168 are separate
    entries. The earlier BY4741 example likewise remains distinct from S288c.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - mabg
  - taxonomy4896
  - refproteome
  - reftaxon
  - taxonomy4932
  - mochida2022strains
  - mochida2022plasmids
  - Q06159
- assessment_id: names
  area: grounding
  topic: Does the registry establish the receptor names?
  outcome: supported
  summary: The study links Npr1 to SPCC70.04c, the ORF name in O74525. Epr1 is named
    in O14213. Reference sequences, partial domain matches and biological functions
    cannot replace the whole receptor identities. The reviewed labels keep each protein
    distinct.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - nprentry
  - eprentry
  - maxml
  - go
- assessment_id: sources
  area: provenance
  topic: What was reverified?
  outcome: supported
  summary: Seven earlier excerpts and seven new excerpts matched article XML. Five
    older citations were checked at abstract level. Multiple representations of a
    single study supply complementary checks. They do not constitute independent replication.
  target_ids:
  - traitmech:000643
  evidence_ids:
  - earlier
  - mochida2022xml
  - timeline2025xml
  - liu2026xml
  - maxml
  - mapdf
  - madata
findings: []
actions: []
links:
- research/nucleophagy-causal-sources-2026-12-19.json
- research/nucleophagy-causal-research-2026-12-19.md
- history/records/nucleophagy/2026-12-19T202116Z-codex-963715.yaml
- research/nucleophagy-causal-sources-2026-12-14.json
- reviews/structured/20261214T060100Z-nucleophagy-atg39-adaptor/review.yaml
limitations:
- The group means describe three measurements each. Residual nuclear pore processing
  does not identify the route, and the reported comparison cannot establish equivalence.
- Tagged proteins and reference sequences serve different roles. The newer receptor
  assignment for SPCC70.04c comes from the study.
- The five legacy citations were checked against abstracts only. The route questions
  in the previous review remain open.
tags:
- microbiology
- yeast
- nucleophagy
```
