# Whi5 and delayed division in aging yeast mothers

- Review: 20261216T110421Z-replicative-aging-whi5
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T04:14:31Z
- Finished UTC: 2026-12-16T11:04:21Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The division timing, Whi5 signal and depletion studies support a contribution to G1 prolongation in budding yeast. Separate lifespan experiments leave the effect on lifetime reproductive output open.

## Scope And Provenance

Complete trait record, three nodes, two edges, organism example, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f50445be66b6874611665011fe3bdccaf2607ec9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000709 | data/traits/physiology/replicative_aging.yaml | maintained | replicative aging with functional decline |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000709 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000709 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000709 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000709 | Both rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000709 | The paired check verified 26 native files, one derived text extraction and 15 excerpt occurrences across the two records. |
| candidate-science | passed | True | traitmech:000709 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000709 | The live reference check passed for UniProtKB:Q12416. |
| live-abstract-snippets | passed | False | traitmech:000709 | Five excerpts matched abstracts and three were verified in full text. |

## Scientific And Domain Assessments

### Decline with replicative age

identity: supported. Targets: traitmech:000709.

The evidence distinguishes declining performance from a division count alone. The bacterial comparisons and the divergent yeast outcomes bound this representative mechanism.

### A delay in completed divisions

graph: supported. Targets: traitmech:000709.

In A35242, time in G1 and time in S/G2/M both rose in the comparison of divisions 2–5 with the final completed division. The phase of later arrest is a separate readout. This supports a partial G1 contribution to slowing.

### Accumulation before the last divisions

graph: supported. Targets: traitmech:000709.

Reporter intensity rose near the end of life. Analysis of the threshold-defined signal excluded two of 20 mothers. The alternative reporter and background controls support the trend but do not establish a single cause for the terminal rise.

### What depletion changes

graph: supported. Targets: traitmech:000709.

The strong-promoter degron comparison supports a contribution from Whi5. It also changes the marker used to identify G1. Intervention timing was measured from loading. Its elapsed time cannot assign a division number or identify how much of the delay depends on Whi5.

### Lifespan as a separate outcome

evidence: supported. Targets: traitmech:000709.

Independent haploid and diploid comparisons did not show significant lifespan extension after WHI5 deletion. The endpoint was offspring produced over a lifetime. It does not isolate the duration of G1 in the other study.

### S288c sequence and W303 derivatives

grounding: supported. Targets: traitmech:000709.

Q12416 supplies a reference for Whi5. The laboratory strains in the aging experiments derive from W303. The species example concerns the observed timing and leaves their exact tagged sequences open.

### Source coverage and record history

provenance: supported. Targets: traitmech:000709.

Eight excerpts matched native text. The manifest covers 14 files, with 12 locally imported with publication pending, 2 awaiting receipt verification. Each yeast record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:UP000002311-json; https://rest.uniprot.org/proteomes/UP000002311.json — Reference proteome and genome assembly | context_only | The S288c assembly GCA_000146045.2 and P38862 use NCBITaxon 559292 and proteome UP000002311. The parent species is Saccharomyces cerevisiae, NCBITaxon 4932. |
| source-2 | doi:10.1186/1471-2148-7-126; https://pmc-oa-opendata.s3.amazonaws.com/PMC2174458.1/PMC2174458.1.xml — Background in the scientific abstract | supports | The retained line defines aging by declining reproduction and survival with age. The experimental readout combines both components. |
| source-3 | doi:10.1371/journal.pbio.3002245; https://pmc-oa-opendata.s3.amazonaws.com/PMC10464975.1/PMC10464975.1.xml — Results on age-linked changes and Figure 1A–C | supports | The glucose and galactose groups reached similar average replicative ages by bud scar measurements while showing different changes in senescence markers. The paper reports gated imaging of enriched mother-cell populations. The retained sentence concludes this Results section. |
| source-4 | doi:10.1098/rstb.2018.0442; https://pmc-oa-opendata.s3.amazonaws.com/PMC6792439.1/PMC6792439.1.xml — Figure 2a–b and Results on progressive slowing | supports | The two-run analysis covers generations 2–11 in 20 channels. Division time rose in both groups and was longer for daughters inheriting the older pole. Run B extends to generation 24 and supports an approach to a plateau. The original Figure 2 passage matches the record. |
| source-5 | doi:10.7554/elife.20340; https://pmc-oa-opendata.s3.amazonaws.com/PMC5332158.1/PMC5332158.1.xml — Scientific abstract and Results on aging-associated phenotypes | supports | The authors found no progressive deterioration in doubling time, size or sibling health preceding death under the tested fission yeast conditions. The retained quotation is in the scientific abstract. |
| source-6 | source:pmc:PMC6075151-Material-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Material.pdf — Whole-lifespan imaging, pp. 3–4 | supports | The depletion experiment added auxin 22 hours after loading cells. This is elapsed time. It does not fix the number of divisions undergone by each cell. The default imaging interval is 5 to 7.5 minutes. |
| source-7 | doi:10.1101/gad.312140.118; https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/PMC6075151.1.pdf — Figure 1A–G, p. 1076 | supports | A36566 cells carry both Whi5-tdTomato and a CLN2 promoter reporter. The first reporter defines nuclear residence and the second supplies the minima used to time whole cycles in panel D. The final three complete cycles constitute the very old group. The separate mRNA experiment uses bud scars. |
| source-8 | source:pmc:PMC6075151-Figure_S1-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Figure_S1.pdf — S1A–C | supports | In A35242 the authors compare divisions 2–5 with the final completed division and distinguish terminal arrest. Nuclear Whi5 marks G1. Both nuclear and cytoplasmic intervals lengthen in the last completed cycle. The terminal phase split is 55 percent versus 45 percent among 40 cells. |
| source-9 | source:pmc:PMC6075151-Figure_S6-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Figure_S6.pdf — S6A | supports | Average reporter intensity rises near death in both mothers and daughters. This measurement differs from total intensity in Figure 5A. The same selection excludes two cells that died before the signal threshold, leaving 18 A36566 cells. |
| source-10 | source:pmc:PMC6075151-Figure_S7-pdf; https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Figure_S7.pdf — S7A and B | supports | The cell volume distribution shifts with strong expression of the degron construct. The depletion traces are for four young and four old A39867 cells. The signal falls and individual traces differ. These eight cells are a depletion check and cannot be assigned as the sample size for the main G1 comparison. |
| source-11 | doi:10.1101/gad.312140.118; https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/PMC6075151.1.xml — Results on age-related delays and Figure 1 | supports | The longitudinal reporter measurements classify divisions relative to death. The last complete division includes an extension of G1 and of the remaining phases combined. Cells differ in the phase of terminal arrest. Time between CLN2 reporter minima is a different measure from the period of nuclear Whi5. |
| source-12 | doi:10.1016/j.tma.2019.10.002; https://pmc-oa-opendata.s3.amazonaws.com/PMC7080187.1/PMC7080187.1.xml — Results and Figure 1D | supports | Crane and colleagues report no significant increase in replicative lifespan for homozygous diploid WHI5 deletion relative to matched BY4743 controls. The Figure 1C cell-size caption mentions BY4741. I use the explicitly specified lifespan comparator in panel D. |
| source-13 | source:uniprot:Q12416-json; https://rest.uniprot.org/uniprotkb/Q12416.json — Entry version 159 and sequence version 1 | context_only | The reviewed 295-residue WHI5 product is YOR083W on chromosome XV of the S288c reference. The entry links SGD S000005609, NP_014726.1 and UP000002311. |
| source-14 | source:uniprot:taxonomy-559292-json; https://rest.uniprot.org/taxonomy/559292 — Authority and resolution | context_only | Active strain-level authority 559292 names S. cerevisiae S288c and lists BY4741, BY4742 and BY4743 under it. Parent species is 4932. This broad laboratory lineage identifier does not identify the exact genomic FLAG, inducible AGY714 derivative, UCC8613 marking construct or Berry deletion stock. No natural-isolate or lineage-wide phenotype is implied. |

## Limits And Additional Notes

- Division timing and degron depletion were measured in different W303 derivatives. The depletion experiment used a strong promoter and reduced the signal used for phase assignment. Elapsed time after loading does not identify an exact replicative age.
- The timing comparison cannot establish that Whi5 causes the delay in other phases, terminal arrest or shorter lifespan. Data from other organisms establish the boundaries of the phenotype.
- The S288c reference protein supplies a sequence example. It cannot certify the tagged W303 alleles.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T110421Z-replicative-aging-whi5
kind: record
repository: culturebotai/TraitMech
title: Whi5 and delayed division in aging yeast mothers
started_at: '2026-12-16T04:14:31Z'
finished_at: '2026-12-16T11:04:21Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The author reviewed the record. It has no independent or human
    scientific sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The division timing, Whi5 signal and depletion studies support a contribution
  to G1 prolongation in budding yeast. Separate lifespan experiments leave the effect
  on lifetime reproductive output open.
source:
  git_revision: f50445be66b6874611665011fe3bdccaf2607ec9
  state: git_commit
  inputs:
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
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
    sha256: b0432d7c0ea366bd42b59be1b7c2bd0365f246b3afff73f7d863d28ad090b823
    role: context
  - path: app/dashboard/priority.json
    sha256: 0d7a5559bd9d3cd754dea2a89faea3c72e03a236c6d946b18dee854ab039aa79
    role: context
  - path: app/discussions/data.js
    sha256: a3cfa0141f169c651075f40e2a1b20d99395500310a2aea0d2358439823f8ed5
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/physiology/replicative_aging.yaml
    sha256: d95ee325171aa7fb488921008ecd99b953760ac99e38341b529818ce47d11167
    role: target
  - path: data/traits/physiology/unequal_protein_aggregate_inheritance.yaml
    sha256: 2717488fa8209c71c5966cecf5dbe3c14242649fcd04abc1b2542664774338c8
    role: context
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
  - path: history/records/replicative_aging/2026-12-16T093355Z-codex-02a35c.yaml
    sha256: 2deb7fd920b88968c53ac4683f91d9434a57dbca418498799a6c612ee04eeba6
    role: context
  - path: history/records/unequal_protein_aggregate_inheritance/2026-10-12T144228Z-codex-c658f7.yaml
    sha256: 96826a4c43fb14daa9d14d3376e5dc79aea390a49c9622b237062b0ae623d0b8
    role: context
  - path: history/records/unequal_protein_aggregate_inheritance/2026-10-12T182646Z-codex-9c4b15.yaml
    sha256: 35b0aca1707d798efbed6c17802fc659790c3a235231ed675ab2a6ffb226ae0f
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: f7c20858c87bdd7d553b68ed237d282ae5f5dc0eb35756c865713dbdee966d65
    role: context
  - path: pages/category/physiology.html
    sha256: 91dbf80111508f7977e31639502accf50b34bb14b67dc2ab1352095422eb3d9a
    role: context
  - path: pages/data/traits.json
    sha256: 90f121467c87e488d9ecf584c1e652842b824ba6631c6e0d70bdc43a3f64f384
    role: context
  - path: pages/traits/physiology/replicative_aging.html
    sha256: 653e7c4d061dedf46b62fc10fcbba4c39c723c8550d108644c3f69c5fa872ae9
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 04f4cdf3432d2f36dcd2de165c787346c8913995d2f7c0fe54baf41b13003f7d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 890c153bba24eec0a5fafa52e42ee25d48b79ec8cf22f69c357de8fddcc424ab
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 152c1ac420fb41ed83e6faeed30a6148d4847fc120e335264fe75c15d8a84026
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 2934530298f07ea3793d71f7d9bb8f1a1ae452fb58220d9b28e0227f0a9cc34a
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 437efabcd2c7a1e419f587cddc60a1cb5304e7e7f357d1f4ecbaa12e721b16a5
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 00b7c239c45985aad0ae13584f46723544771fa586bdc549d67488878152e4a9
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 9846beb33468eeeb226e8db3630787191023385cb0f34740fccc8e983813996e
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 15dcb0b41f494909887066e7f272fd558099b76495cb02da18fcd31bb6695f2e
    role: context
  - path: research/acquired_stress_resistance_memory-causal-sources-2026-12-13.json
    sha256: 253db112736cadf063d712d200aa22999e0c4696d4015d1cd3056d5d9a4ba55b
    role: context
  - path: research/replicative_aging-causal-research-2026-12-16.md
    sha256: 279b7fe8a6eee75067dec5289dbfc9a5e527e8c981f82bc9ec98be3cf3ac528f
    role: context
  - path: research/replicative_aging-causal-sources-2026-12-16.json
    sha256: 2d3154965119e5df0f8b37d96dfe2a43ecfa43477ceccdefb23d2aa7b09b8f24
    role: context
  - path: research/traits/physiology/acquired_stress_resistance_memory-source-verification.json
    sha256: f004854a1f707c8ce9260cb196b71b718d11f950928de56a07e72f9546d1a227
    role: context
  - path: research/traits/physiology/behavioral_habituation-source-verification.json
    sha256: 5749d4d2e44321b842d568bcfcba14a560881a840e8d88f5fbd2f263d2b438f0
    role: context
  - path: research/traits/physiology/enhanced_transcriptional_reactivation_memory-source-verification.json
    sha256: 28414fcfe056fb974273dbf64f53a15c290b937760d5211bfd62e116a145bb0d
    role: context
  - path: research/traits/physiology/extracellular_trail_based_spatial_memory-source-verification.json
    sha256: 65b79ec4590e6c80749c703e392d6da9db26ff5068a07cffe43b13ab7e5f404e
    role: context
  - path: research/traits/physiology/replicative_aging-source-verification.json
    sha256: c350362e884bfac1b8172d861d0b3b61cb0108639d77546f57198ac44e6516f7
    role: context
  - path: research/traits/physiology/unequal_protein_aggregate_inheritance-source-verification.json
    sha256: 9b70713c700e8b6d0dbe7fe532b2189628cba107e86fac48580d6c31c464426b
    role: context
  - path: reviews/structured/20261012T150115Z-unequal-protein-aggregate-inheritance/review.md
    sha256: 5257caf2efb154d78b0e0bafc62dd5e42bd02adfcfecfe37bb6df9df3a51dd9f
    role: context
  - path: reviews/structured/20261012T150115Z-unequal-protein-aggregate-inheritance/review.yaml
    sha256: a19ab148249e7d2a80a2be067f97f83afc210e6aa6d0f632582d891eb0f506c9
    role: context
  - path: reviews/structured/20261012T182317Z-aggregate-reporter-bias-finding/review.md
    sha256: 1d594c89c255e13258c7e273de219b26f061bc8f0e47aecf6131fb7bbf929b59
    role: context
  - path: reviews/structured/20261012T182317Z-aggregate-reporter-bias-finding/review.yaml
    sha256: 10f796bc88bf9e84ac349a1447c5e3d53fae11149d946f21d889f433d6664802
    role: context
  - path: reviews/structured/20261012T184416Z-aggregate-inheritance-reporter-successor/review.md
    sha256: 4b74eb3549a43db891469faf370fda6d8c77be75b5db919364fdf167c53e4d3c
    role: context
  - path: reviews/structured/20261012T184416Z-aggregate-inheritance-reporter-successor/review.yaml
    sha256: 2876cf52a343af5c8f86ec8ada3de242b14d4d1a371cd07284f5aba7b4965879
    role: context
  - path: reviews/structured/20261012T212659Z-acquired-stress-resistance-memory/review.md
    sha256: 9185b1e08bf359ff6cb409e479a8612ca00154377f283532c60302a1ceda3eba
    role: context
  - path: reviews/structured/20261012T212659Z-acquired-stress-resistance-memory/review.yaml
    sha256: 32de065a01b443379f28533f3eb909d5e740543f9b245ab9feec6a8ce27f72c7
    role: context
  - path: reviews/structured/20261012T215358Z-stress-memory-diagnostic-successor/review.md
    sha256: b1683f65649fadc7d129cf1f558713e3bf2922aa2c23ef3049e753bab80ac28c
    role: context
  - path: reviews/structured/20261012T215358Z-stress-memory-diagnostic-successor/review.yaml
    sha256: a15c07c938e8cc4b6cdcdd4e276721cbdb2465653967465cc43ca96d231886e8
    role: context
  - path: reviews/structured/20261013T010510Z-transcriptional-reactivation-memory/review.md
    sha256: dcc64f35253d60c66e2948452a3d9ab88c3bc6a2cd3bdae90eff1dade2eba45e
    role: context
  - path: reviews/structured/20261013T010510Z-transcriptional-reactivation-memory/review.yaml
    sha256: c8a3eab5039ac0c50b26e87fb01b89fd2f588e71e9ef30c500c25565e7342012
    role: context
  - path: reviews/structured/20261013T013510Z-transcriptional-memory-primary-result-resolution/review.md
    sha256: ec82b3c886eea7f3033b48f05f76224e36588e79007c1e320f025f279e7c4c49
    role: context
  - path: reviews/structured/20261013T013510Z-transcriptional-memory-primary-result-resolution/review.yaml
    sha256: 98aa2d3321dc5d0aeb572e5f379e7a76f813d7262f4e6bea375430abac2d6665
    role: context
  - path: reviews/structured/20261013T022227Z-transcriptional-memory-self-contained-resolution/review.md
    sha256: 85546a8e0ecfce601e1abbf14c4167d5d6ec59e12eb8a2cf74b777025cb7d77a
    role: context
  - path: reviews/structured/20261013T022227Z-transcriptional-memory-self-contained-resolution/review.yaml
    sha256: 48e7047bd3783582f26b3a03eb1e1cbadabbae9bb59784c535224a18aca2a744
    role: context
  - path: reviews/structured/20261013T025727Z-transcriptional-memory-provenance-resolution/review.md
    sha256: 4cb6bca2c837881aa71f094115bfec41353f9f93fd0435b8dd5b74211f8003d1
    role: context
  - path: reviews/structured/20261013T025727Z-transcriptional-memory-provenance-resolution/review.yaml
    sha256: 41bdae75df73c06da3a6c2b99916aafa5fdf0d4cdaee915486beae0e018015c1
    role: context
  - path: reviews/structured/20261013T051306Z-behavioral-habituation/review.md
    sha256: 6a9da1604f43b13c781caef5ff15732d472685d178b5324148599889b24b8f12
    role: context
  - path: reviews/structured/20261013T051306Z-behavioral-habituation/review.yaml
    sha256: b398edb8587f517b38bc7383dc8e0e7309f86544573ae1c2dc39434f6e7e2836
    role: context
  - path: reviews/structured/20261013T070924Z-extracellular-trail-memory/review.md
    sha256: d4334fef70005aa552ae0ad3b346602cdd8a5bed2d213f9b4aa9a8e4f9b76ecb
    role: context
  - path: reviews/structured/20261013T070924Z-extracellular-trail-memory/review.yaml
    sha256: 8f65b752bfe6362d89eb57453421bfec6f9888f73d0dff620df3f39e465b8fdc
    role: context
  - path: reviews/structured/20261013T094238Z-kin-discrimination-final/review.md
    sha256: 7df0bc8d1a62f62b4031ed80a1580ace4cf51a77000402e58b91e282b50ab1e7
    role: context
  - path: reviews/structured/20261013T094238Z-kin-discrimination-final/review.yaml
    sha256: 22b15f9b9651beb82789671f0ff22ac1e3a7baed9f7ffed06155f59fad3992d4
    role: context
  - path: reviews/structured/20261013T114612Z-nutritional-fungal-mycoparasitism/review.md
    sha256: a476e3faccbfd6a8e18601fdb55fd41e0ff8adc35e0f3a963510675ee44dace7
    role: context
  - path: reviews/structured/20261013T114612Z-nutritional-fungal-mycoparasitism/review.yaml
    sha256: d298f2c08560d0c013be9c7e2ab17aec5090588a3894c8ff59d1594198c8f88b
    role: context
  - path: reviews/structured/20261013T135332Z-fungal-nematode-trap-formation/review.md
    sha256: 4a901c61d71c872cf7d53ccf8070b38e2c7a1cac2972a4233127b1513a4e2043
    role: context
  - path: reviews/structured/20261013T135332Z-fungal-nematode-trap-formation/review.yaml
    sha256: f07c05f286683fe95297c9bc5fcef8703b655be3f724d1a9079b9c341130cbe9
    role: context
  - path: reviews/structured/20261013T160405Z-fungal-nematophagy/review.md
    sha256: 379cfa8747c51a2bbb3842a2f7f4e7bede436228371ffb219abb43847c2040a0
    role: context
  - path: reviews/structured/20261013T160405Z-fungal-nematophagy/review.yaml
    sha256: aa42e1268d03f9230dab0a861f8ab4a0fa1aba2c488a45d637f0d067f6e8b8cc
    role: context
  - path: reviews/structured/20261013T175850Z-lethal-nematicidal-activity/review.md
    sha256: d065a34a0a269fa3773f35da37131cd166663764807a923aed965f1e66bed5f4
    role: context
  - path: reviews/structured/20261013T175850Z-lethal-nematicidal-activity/review.yaml
    sha256: 2138d0e52333856659262879c5d1cc506857d9f460bbac720461acfcf7dd05a0
    role: context
  - path: reviews/structured/20261013T181400Z-nematicidal-evidence-role-finding/review.md
    sha256: ea0ce499dc06c13bd00b70bf9211eeee4939ae06342e816801bcae41fca619e1
    role: context
  - path: reviews/structured/20261013T181400Z-nematicidal-evidence-role-finding/review.yaml
    sha256: b20ab1ab3c72d262c14ea5ef433cd2a2bcfab09cdc807a39ba9c7eb53b7a6128
    role: context
  - path: reviews/structured/20261013T183629Z-nematicidal-evidence-role-resolution/review.md
    sha256: 32987e76028e5c56e9f9f55b1da7f0ec9a87b311ab53d4984574a4ae800b50d5
    role: context
  - path: reviews/structured/20261013T183629Z-nematicidal-evidence-role-resolution/review.yaml
    sha256: cc73e2693b47b2e41414fa75cc96a965282d2753ab1f6c41bd55eabe64c3952c
    role: context
  - path: reviews/structured/20261013T185353Z-nematicidal-producer-excerpt-finding/review.md
    sha256: 6db1e3959d25164ac2d90d18068b4a71a011a7f094842a7a06bf22c2049c9f46
    role: context
  - path: reviews/structured/20261013T185353Z-nematicidal-producer-excerpt-finding/review.yaml
    sha256: d2271b36b768abe1b1f561d9166e2a6ec7a2e649a92e1cc7c2230aee52328b9c
    role: context
  - path: reviews/structured/20261013T191543Z-nematicidal-producer-excerpt-resolution/review.md
    sha256: 552df060145bd8b14d6e192f2cff069ef8089fd55adac061f79b94233d4c3457
    role: context
  - path: reviews/structured/20261013T191543Z-nematicidal-producer-excerpt-resolution/review.yaml
    sha256: c5835d843d4cdc80879f865268e1c75859ca680d31f24252dd2cbf0c13f4168f
    role: context
  - path: reviews/structured/20261013T193928Z-nematicidal-lethal-excerpt-finding/review.md
    sha256: 4c30e3a29d3becfa3c849d5d4239826131bace73c623880f019d0dab1102db14
    role: context
  - path: reviews/structured/20261013T193928Z-nematicidal-lethal-excerpt-finding/review.yaml
    sha256: 5240a1ec6b3dd04d5f2f3f2c85031f76dc7f5ee6526489dfcbe44c9747ea6156
    role: context
  - path: reviews/structured/20261013T200249Z-nematicidal-lethal-excerpt-resolution/review.md
    sha256: a0bd979c8fda55dc93b68fa32be2654b81433d25f5ed467152e9b59b528448fb
    role: context
  - path: reviews/structured/20261013T200249Z-nematicidal-lethal-excerpt-resolution/review.yaml
    sha256: b4a05ae08df8123f50df8e399ae3429334c4a707084fd716e288e63ad825204f
    role: context
  - path: reviews/structured/20261013T202309Z-nematicidal-self-contained-authority-finding/review.md
    sha256: 00eac55c618bdfffc3ad9b65b9bf89dfd4be17ca38652c9dd8c5c5c8a5f35c3c
    role: context
  - path: reviews/structured/20261013T202309Z-nematicidal-self-contained-authority-finding/review.yaml
    sha256: 5f33cd2a4739acc43b533a637c0167276a9ff67953c891e1ee3a3046af8580a6
    role: context
  - path: reviews/structured/20261013T204752Z-nematicidal-definition-authority-resolution/review.md
    sha256: af58c532e8e4a819a837404fd3f2bda26d5bf1d430af3631cd7a3cce8c1bd198
    role: context
  - path: reviews/structured/20261013T204752Z-nematicidal-definition-authority-resolution/review.yaml
    sha256: b8aacfd47ed7a7228fa59e756b693c10c585d4b1050d6eedf838eb0df2aa34b3
    role: context
  - path: reviews/structured/20261013T205712Z-nematicidal-proposal-narrative-finding/review.md
    sha256: 0e742a76b66e135c30c54f2a71ded525d6595c55cd3609615aeafd48242b2091
    role: context
  - path: reviews/structured/20261013T205712Z-nematicidal-proposal-narrative-finding/review.yaml
    sha256: 6fdcd1fd7970fd7604ae070a762023a78a5a9fc815b94801e2ce79263e05e8da
    role: context
  - path: reviews/structured/20261013T210420Z-nematicidal-history-issue-links-finding/review.md
    sha256: 455b0e30f95f19fe0cc7a45c0c8a81c7504175a1e7916f6e636dfa8ce0d47c5f
    role: context
  - path: reviews/structured/20261013T210420Z-nematicidal-history-issue-links-finding/review.yaml
    sha256: 15ec2588d90c5631bf7b1e8a192e940abfe36f2cb3c0966d1812d53c64a65517
    role: context
  - path: reviews/structured/20261013T212638Z-nematicidal-proposal-and-history-resolution/review.md
    sha256: 28fbd16d383b908a73475e85f65c32395dcb343280f8344b6e4d553a34621249
    role: context
  - path: reviews/structured/20261013T212638Z-nematicidal-proposal-and-history-resolution/review.yaml
    sha256: 468c6ca1d859793741c06241cfa0a3bd46aabd943be247251e39a7dedb25574e
    role: context
  - path: reviews/structured/20261013T233841Z-nematode-attracting-activity/review.md
    sha256: f9f36ce46f31c3866725de021ebe9c8fbac5f90b499a9f9a65ab29c8c6c584ed
    role: context
  - path: reviews/structured/20261013T233841Z-nematode-attracting-activity/review.yaml
    sha256: ff7ab949f2a473669d5084d75613bcf4aa96e3ddf47ce0767f94be991d185d7f
    role: context
  - path: reviews/structured/20261014T013353Z-reversible-nematode-paralyzing-activity/review.md
    sha256: 913e30e26cfcd42efe484142f66fdd333a492d3002260e21063f4853f2e09ac0
    role: context
  - path: reviews/structured/20261014T013353Z-reversible-nematode-paralyzing-activity/review.yaml
    sha256: fc0b20f79d5028505aacfc0df4b6902832c10151261754f474919f88caf6f896
    role: context
  - path: reviews/structured/20261014T034553Z-nematode-egg-hatching-inhibitory-activity/review.md
    sha256: e9404e1da78c49d72f21f5ce86587b55f17b8fc3b47f7b52f2217a7e09dc3925
    role: context
  - path: reviews/structured/20261014T034553Z-nematode-egg-hatching-inhibitory-activity/review.yaml
    sha256: fdcc6a8a8bb5c131eb9f7d007d652e90fdc72e7db4b8dffb3c544b1b7626699b
    role: context
  - path: reviews/structured/20261014T065554Z-nematode-egg-hatching-stimulatory-activity/review.md
    sha256: 550b621a98ac99a2aa0aefa4e89fdcf4cb97312bb3f677b06b1488559567821b
    role: context
  - path: reviews/structured/20261014T065554Z-nematode-egg-hatching-stimulatory-activity/review.yaml
    sha256: 8883287d2c66dc7af8b80845e253047c19cbf74b1770a8f973bbb6d36262bb4e
    role: context
  - path: reviews/structured/20261014T095604Z-nematode-repelling-activity/review.md
    sha256: 360012398dd937a7c5340febec2a779a2601bbd7142df6feb7325d5238910e08
    role: context
  - path: reviews/structured/20261014T095604Z-nematode-repelling-activity/review.yaml
    sha256: 38ca24c1a621467d15fcd3e6063251b856a8007bee0e2abad4f46e7d28867b2f
    role: context
  - path: reviews/structured/20261014T123102Z-fungal-nematode-egg-parasitism/review.md
    sha256: 443a167ea4a807da6fb16abe31f37c00227f3118d0e84392f4ac2c92fb790dda
    role: context
  - path: reviews/structured/20261014T123102Z-fungal-nematode-egg-parasitism/review.yaml
    sha256: 61c2632cd3521f8fbb971fba10f8db22cf793d7ef06e8585562bec02442db460
    role: context
  - path: reviews/structured/20261014T132955Z-fungal-nematode-egg-parasitism-followup/review.md
    sha256: 9a25c32691a05287fbe0b638f0e5ebe8a77baafbe0ec269181e2656ea35dc73e
    role: context
  - path: reviews/structured/20261014T132955Z-fungal-nematode-egg-parasitism-followup/review.yaml
    sha256: 499caea812ef8a7a3917afe3603470234551d52751641361c8878688e717000b
    role: context
  - path: reviews/structured/20261014T155208Z-fungal-nematode-endoparasitism/review.md
    sha256: 0a5a663f5698ea792269c9e07bec6bdd09bafbdf17fcba91ed56834cc2296301
    role: context
  - path: reviews/structured/20261014T155208Z-fungal-nematode-endoparasitism/review.yaml
    sha256: 66ff502d25c69a5e7b24c846ff2e3685dae6bfe8098b8001245a003e1aff3a21
    role: context
  - path: reviews/structured/20261014T175722Z-cell-body-contraction-notation-finding/review.md
    sha256: 2ee7317f9d1e69d3d889648c276c3c70c6f0874da921dcffbbf0e1566f38e87e
    role: context
  - path: reviews/structured/20261014T175722Z-cell-body-contraction-notation-finding/review.yaml
    sha256: abc8135fbdac64d421cf7c6157324d66c6fe3700266607d3a5fad3bac852b67e
    role: context
  - path: reviews/structured/20261014T183549Z-cell-body-contraction-resolution/review.md
    sha256: ea7d0bc03367c02a0efc69652373bb16e1c5e6e14bbf05e053040c6f43124132
    role: context
  - path: reviews/structured/20261014T183549Z-cell-body-contraction-resolution/review.yaml
    sha256: 0c4fa169fd799dbddc3942ab146427aa3e4d5fe1b9de58b81975e261edc0f366
    role: context
  - path: reviews/structured/20261014T192502Z-cell-body-contraction-external-resolution/review.md
    sha256: 84dc2b5a89a8fee24aa96741cc61b123ac4f0ed5ef61d5c8802b949b33e5e3cd
    role: context
  - path: reviews/structured/20261014T192502Z-cell-body-contraction-external-resolution/review.yaml
    sha256: 3d824d66746dc4cc119b90e4df364966b5104c570087b240ae4f1e73202ddc33
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.md
    sha256: 7bc09d2c87e476d1cf8312bc7a3177ca4c068d67ba47da8187c7ff5f3331fe04
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.md
    sha256: c0d7d7787799fbceb01930a06da8129fa76f39b4523fa1f9c37df118c0b59125
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.md
    sha256: 1bca6c916cdb834c06897f0a6f238ce474044d3f53f9eeb35586bff9ef3fc9fb
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.md
    sha256: 9ed985f0655c94b67fe6919fd69077780a5249b2071ba318babb97fec6a02453
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.md
    sha256: 420c3ede9207d88e079dd290d584b29dd0de4efc4bbb2cc2f2820d8b15e25a6a
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.md
    sha256: d3adc7fec4a388fca1050e758306b7713d4c5d3bf030026e91e6aab438429b9c
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.md
    sha256: ae3f4783291eba4365eb234b69d53b6309edafe2583b4d2f8b66bb0c5d0bfe71
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.md
    sha256: 78e788325c2b0dc04f08343c9bdcc0137bb78a74e75d2925da39cd785ed3b313
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.md
    sha256: f0d48b5b6d3b13ac39c414bd3ed61a880becae673c54d1cabd30e19fa10bdc89
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.md
    sha256: 3e8d2f374e8ccbfc4e13a94514cd19ee70dbe36cb93cebaa3ceeda7caa9d2f1a
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.md
    sha256: 37372cacaada216660651d459142099eb530e9c3229f9043ddd3992f24236cb8
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: reviews/structured/20261215T164923Z-cellular-rejuvenation-er-phagy/review.md
    sha256: 03832381c32e1b5ee1515f0762c3a4e9bb0e4718479987aad61015a0608ed820
    role: context
  - path: reviews/structured/20261215T164923Z-cellular-rejuvenation-er-phagy/review.yaml
    sha256: b9c6cdb0ebfaeb6157ec9c778b0fc27f6ffa0ebdf4253d7d0907f62d72982b53
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_unequal_protein_aggregate_inheritance_trait.py
    sha256: 3ed72340598442ed8632d9c796e36fc163b0fefe386d64f84f3eb0e87e709325
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: e0c26506c9de712700317284f142097e7bf69334806b8010db5d6517e905e834
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: f572cd579a30855fb960aecf9a45a6e410b396ba2e782fb82809a65003711f9e
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/qualify_aggregate_inheritance_reporter.py
    sha256: 4e2083c49e07a48fa1420a5f7943e9f2c8b1b2fb1097b0eca93e25675f73d8e8
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 1752f429e9c59b1f797c824a4e5300aa1f19c114f7776c8f53c792e59dfcba7a
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 68cfeb876a60d67fd72d5a2800cd29e41b5cf563be5a27b698398a5bb3e67231
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/replicative_aging.yaml
  target_id: traitmech:000709
  label: replicative aging with functional decline
  ownership_note: Assess declining performance across divisions and distinguish age-dependent
    slowing from total replicative lifespan.
scope:
  description: Complete trait record, three nodes, two edges, organism example, protein
    reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000709
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The marker comparison does not establish a general cause of lifespan,
      arrest or bacterial aging. The reviewed source sections and supplementary figures
      are listed separately for each file.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000709
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000709
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000709
  command: uv run --offline python .temp/causal-20261210/inspect_division_final_v1.py
    division v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: Both rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000709
  command: uv run --offline python .temp/causal-20261210/verify_division_products_v1.py
    division v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The paired check verified 26 native files, one derived text extraction
    and 15 excerpt occurrences across the two records.
  target_ids:
  - traitmech:000709
  command: uv run --offline python .temp/causal-20261210/verify_division_sources_v1.py
    verify v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate-science
  name: candidate-science
  status: passed
  required: true
  summary: Checks of graph structure, predicate use, excerpts, grounding, discussion
    anchors and cross-record identifiers passed.
  target_ids:
  - traitmech:000709
  command: uv run --offline python .temp/causal-20261210/check_division_candidates_v1.py
    division check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:Q12416.
  target_ids:
  - traitmech:000709
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/repage-canary --out .temp/causal-20261210/repage-canary-uniprot.tsv
    --accession Q12416
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-snippets
  name: live-abstract-snippets
  status: passed
  required: false
  summary: Five excerpts matched abstracts and three were verified in full text.
  target_ids:
  - traitmech:000709
  command: just verify-snippets --record .temp/causal-20261210/repage-record-draft.yaml
    --out .temp/causal-20261210/repage-live-snippets.tsv --delay 3
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:UP000002311-json
  locator: https://rest.uniprot.org/proteomes/UP000002311.json — Reference proteome
    and genome assembly
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: context_only
  summary: The S288c assembly GCA_000146045.2 and P38862 use NCBITaxon 559292 and
    proteome UP000002311. The parent species is Saccharomyces cerevisiae, NCBITaxon
    4932.
  snapshot_sha256: 8c920c3b3be88de74cd850e140e4f5dc6a5fbffd9630d719d6b319b2b2707d04
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1186/1471-2148-7-126
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC2174458.1/PMC2174458.1.xml
    — Background in the scientific abstract
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: supports
  summary: The retained line defines aging by declining reproduction and survival
    with age. The experimental readout combines both components.
  snapshot_sha256: 0799b06dccef0361378375a1bcbd48217c365dc63aa38571453efa8100b26caf
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1371/journal.pbio.3002245
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10464975.1/PMC10464975.1.xml
    — Results on age-linked changes and Figure 1A–C
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: supports
  summary: The glucose and galactose groups reached similar average replicative ages
    by bud scar measurements while showing different changes in senescence markers.
    The paper reports gated imaging of enriched mother-cell populations. The retained
    sentence concludes this Results section.
  snapshot_sha256: 9bc657d0eecfc35892d93ab567f006e41fa2a0c770e0fdeda18f67f1368ec762
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1098/rstb.2018.0442
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6792439.1/PMC6792439.1.xml
    — Figure 2a–b and Results on progressive slowing
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: supports
  summary: The two-run analysis covers generations 2–11 in 20 channels. Division time
    rose in both groups and was longer for daughters inheriting the older pole. Run
    B extends to generation 24 and supports an approach to a plateau. The original
    Figure 2 passage matches the record.
  snapshot_sha256: b7b8a08fb1f50425c5bc07b5ab7ce80d6bbda3e1ab3816dfe3bc803068f87213
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.7554/elife.20340
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5332158.1/PMC5332158.1.xml
    — Scientific abstract and Results on aging-associated phenotypes
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: supports
  summary: The authors found no progressive deterioration in doubling time, size or
    sibling health preceding death under the tested fission yeast conditions. The
    retained quotation is in the scientific abstract.
  snapshot_sha256: 35a29a4e13eff404d7d7bc40d8eccd218e1cca7178e585d142730a7497538dbd
- evidence_id: source-6
  kind: primary_source
  reference: source:pmc:PMC6075151-Material-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Material.pdf
    — Whole-lifespan imaging, pp. 3–4
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: supports
  summary: The depletion experiment added auxin 22 hours after loading cells. This
    is elapsed time. It does not fix the number of divisions undergone by each cell.
    The default imaging interval is 5 to 7.5 minutes.
  snapshot_sha256: 92f823d8b35deb3bb224479302a0ac3706a5b3d63df094e01aaa9117c8b9370e
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1101/gad.312140.118
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/PMC6075151.1.pdf
    — Figure 1A–G, p. 1076
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: supports
  summary: A36566 cells carry both Whi5-tdTomato and a CLN2 promoter reporter. The
    first reporter defines nuclear residence and the second supplies the minima used
    to time whole cycles in panel D. The final three complete cycles constitute the
    very old group. The separate mRNA experiment uses bud scars.
  snapshot_sha256: a098a980abdb77daa4d4b7b9d66554512badc40ee855bb992c741f2655c0e758
- evidence_id: source-8
  kind: primary_source
  reference: source:pmc:PMC6075151-Figure_S1-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Figure_S1.pdf
    — S1A–C
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: supports
  summary: In A35242 the authors compare divisions 2–5 with the final completed division
    and distinguish terminal arrest. Nuclear Whi5 marks G1. Both nuclear and cytoplasmic
    intervals lengthen in the last completed cycle. The terminal phase split is 55
    percent versus 45 percent among 40 cells.
  snapshot_sha256: 97730d936d37ff6cb5278a7bee5d9c07cc056727c693874d34824945dedf572e
- evidence_id: source-9
  kind: primary_source
  reference: source:pmc:PMC6075151-Figure_S6-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Figure_S6.pdf
    — S6A
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: supports
  summary: Average reporter intensity rises near death in both mothers and daughters.
    This measurement differs from total intensity in Figure 5A. The same selection
    excludes two cells that died before the signal threshold, leaving 18 A36566 cells.
  snapshot_sha256: 894744a56342547e780d7cded9790d07bc90c9e1daabd92758de3128e93ba9cb
- evidence_id: source-10
  kind: primary_source
  reference: source:pmc:PMC6075151-Figure_S7-pdf
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/supp_gad.312140.118_Supplemental_Figure_S7.pdf
    — S7A and B
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: supports
  summary: The cell volume distribution shifts with strong expression of the degron
    construct. The depletion traces are for four young and four old A39867 cells.
    The signal falls and individual traces differ. These eight cells are a depletion
    check and cannot be assigned as the sample size for the main G1 comparison.
  snapshot_sha256: 7c3d51eebf1beff164e196348756b456cf079f447d88610b636e85628d1fbf20
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1101/gad.312140.118
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC6075151.1/PMC6075151.1.xml
    — Results on age-related delays and Figure 1
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: supports
  summary: The longitudinal reporter measurements classify divisions relative to death.
    The last complete division includes an extension of G1 and of the remaining phases
    combined. Cells differ in the phase of terminal arrest. Time between CLN2 reporter
    minima is a different measure from the period of nuclear Whi5.
  snapshot_sha256: d0852c16d07cf9d3228feef8ae4bf3321a65b6beb27c2b09975d200a04d241f4
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1016/j.tma.2019.10.002
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC7080187.1/PMC7080187.1.xml
    — Results and Figure 1D
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: supports
  summary: Crane and colleagues report no significant increase in replicative lifespan
    for homozygous diploid WHI5 deletion relative to matched BY4743 controls. The
    Figure 1C cell-size caption mentions BY4741. I use the explicitly specified lifespan
    comparator in panel D.
  snapshot_sha256: ba31fa22df39ecc6f295164438d68b3c09e98eccee71368c69af73bbbb0bdbe9
- evidence_id: source-13
  kind: database
  reference: source:uniprot:Q12416-json
  locator: https://rest.uniprot.org/uniprotkb/Q12416.json — Entry version 159 and
    sequence version 1
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: context_only
  summary: The reviewed 295-residue WHI5 product is YOR083W on chromosome XV of the
    S288c reference. The entry links SGD S000005609, NP_014726.1 and UP000002311.
  snapshot_sha256: 63b5703cafe2b1b5fd1dd0031db5a58c19ea02b4ac2c40c70c8315f6a71a084b
- evidence_id: source-14
  kind: database
  reference: source:uniprot:taxonomy-559292-json
  locator: https://rest.uniprot.org/taxonomy/559292 — Authority and resolution
  accessed_at: '2026-12-16T09:31:38.504454Z'
  support: context_only
  summary: Active strain-level authority 559292 names S. cerevisiae S288c and lists
    BY4741, BY4742 and BY4743 under it. Parent species is 4932. This broad laboratory
    lineage identifier does not identify the exact genomic FLAG, inducible AGY714
    derivative, UCC8613 marking construct or Berry deletion stock. No natural-isolate
    or lineage-wide phenotype is implied.
  snapshot_sha256: 9ebcfe8a317cc0c25c329a3a6a7cc9eaa863bb2dfebe5eaff9a34628c6684810
assessments:
- assessment_id: endpoint
  area: identity
  topic: Decline with replicative age
  outcome: supported
  summary: The evidence distinguishes declining performance from a division count
    alone. The bacterial comparisons and the divergent yeast outcomes bound this representative
    mechanism.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - source-4
  - source-2
  - source-5
  - source-3
- assessment_id: timing
  area: graph
  topic: A delay in completed divisions
  outcome: supported
  summary: In A35242, time in G1 and time in S/G2/M both rose in the comparison of
    divisions 2–5 with the final completed division. The phase of later arrest is
    a separate readout. This supports a partial G1 contribution to slowing.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - source-11
  - source-7
  - source-8
  - source-6
- assessment_id: accumulation
  area: graph
  topic: Accumulation before the last divisions
  outcome: supported
  summary: Reporter intensity rose near the end of life. Analysis of the threshold-defined
    signal excluded two of 20 mothers. The alternative reporter and background controls
    support the trend but do not establish a single cause for the terminal rise.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - source-11
  - source-7
  - source-9
- assessment_id: depletion
  area: graph
  topic: What depletion changes
  outcome: supported
  summary: The strong-promoter degron comparison supports a contribution from Whi5.
    It also changes the marker used to identify G1. Intervention timing was measured
    from loading. Its elapsed time cannot assign a division number or identify how
    much of the delay depends on Whi5.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - source-7
  - source-10
  - source-6
- assessment_id: lifespan
  area: evidence
  topic: Lifespan as a separate outcome
  outcome: supported
  summary: Independent haploid and diploid comparisons did not show significant lifespan
    extension after WHI5 deletion. The endpoint was offspring produced over a lifetime.
    It does not isolate the duration of G1 in the other study.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - source-12
  - source-11
- assessment_id: reference
  area: grounding
  topic: S288c sequence and W303 derivatives
  outcome: supported
  summary: Q12416 supplies a reference for Whi5. The laboratory strains in the aging
    experiments derive from W303. The species example concerns the observed timing
    and leaves their exact tagged sequences open.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - source-13
  - source-14
  - source-1
  - source-6
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: Eight excerpts matched native text. The manifest covers 14 files, with
    12 locally imported with publication pending, 2 awaiting receipt verification.
    Each yeast record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000709
  evidence_ids:
  - source-1
  - source-2
  - source-3
  - source-4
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
findings: []
actions: []
links:
- research/replicative_aging-causal-sources-2026-12-16.json
- research/replicative_aging-causal-research-2026-12-16.md
- history/records/replicative_aging/2026-12-16T093355Z-codex-02a35c.yaml
limitations:
- Division timing and degron depletion were measured in different W303 derivatives.
  The depletion experiment used a strong promoter and reduced the signal used for
  phase assignment. Elapsed time after loading does not identify an exact replicative
  age.
- The timing comparison cannot establish that Whi5 causes the delay in other phases,
  terminal arrest or shorter lifespan. Data from other organisms establish the boundaries
  of the phenotype.
- The S288c reference protein supplies a sequence example. It cannot certify the tagged
  W303 alleles.
tags:
- microbiology
- cell-division
- budding-yeast
- primary-evidence
```
