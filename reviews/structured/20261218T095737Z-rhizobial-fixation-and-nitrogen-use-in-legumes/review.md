# When does a nitrogen-fixing nodule benefit the plant?

- Review: 20261218T095737Z-rhizobial-fixation-and-nitrogen-use-in-legumes
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-17T09:46:51Z
- Finished UTC: 2026-12-18T09:57:37Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The main association is Sinorhizobium meliloti with alfalfa. Pea, Lotus and soybean studies provide independent evidence for particular host contributions. The reaction sequence comes from a purified enzyme study.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein references where present, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f21139f437992589feb04237a5324f04cf58e9ae.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000044 | data/traits/ecology/nitrogen_fixing_symbiosis.yaml | maintained | nitrogen-fixing symbiosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | traitmech:000044 | Repository validation or regeneration completed successfully. |
| qc | passed | True | traitmech:000044 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | traitmech:000044 | The inspected public files match the committed contents. |
| derived-products | passed | True | traitmech:000044 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | traitmech:000044 | The source check verified 19 retained files and 52 excerpt occurrences for this record. |
| candidate-science | passed | True | traitmech:000044 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | traitmech:000044 | The live reference check passed for UniProtKB:P00460. |
| live-abstract-attempt-1 | failed | False | traitmech:000044 | 44 verified in abstracts, 3 absent from abstracts, 5 unresolved. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | traitmech:000044 | 7 unresolved, 41 verified in abstracts, 4 absent from abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | failed | False | traitmech:000044 | 43 verified in abstracts, 4 absent from abstracts, 5 unresolved. The full text of the enzyme study supplies the order of events in the reaction cycle. The local selection from the alfalfa paper supplies the strain and nifH passages. The indexed abstracts describe the host comparisons. The live abstract service returned HTTP 503, HTTP 504 and gateway timeouts across 3 attempts. The final check left 2 references unresolved. The retained sources provide the evidence for the excerpts. |

## Scientific And Domain Assessments

### What the partners exchange

identity: supported. Targets: traitmech:000044.

The host supplies carbon and receives fixed nitrogen. A comparison in alfalfa demonstrates that measurable fixation and transfer to the shoot can coincide with poor nitrogen retention and little plant growth.

### The Fe protein in strain 1021

grounding: supported. Targets: traitmech:000044.

The reviewed entry identifies nifH in taxon 266834. The strain comparison names the Fe protein. In the enzyme study the Fe protein transfers electrons to the catalytic MoFe protein. The whole complex has a separate GO identity.

### A nodule can form without fixing nitrogen

graph: supported. Targets: traitmech:000044.

Alfalfa exudate induces expression of bacterial nodulation genes. Nod factors elicit organ development. Microscopy shows where bacteria enter developing tissue. Another study identifies nodulated plants that lack fixation.

### Carbon supply to bacteroids

graph: supported. Targets: traitmech:000044.

Malate uptake can support fixation by the alfalfa partner. The comparison of two malic enzymes distinguishes the role of NAD-dependent activity. The sucrose synthase comparison in pea separates detectable nitrogenase protein from enzyme activity.

### Balancing respiration and nitrogenase function

graph: supported. Targets: traitmech:000044.

The soybean cortex contributes to the oxygen gradient. The Lotus comparison links oxygen buffering to functioning nodules. Bacteroid measurements in soybean show how oxygen delivery supports respiration at low free oxygen.

### Host and microbial iron requirements

graph: supported. Targets: traitmech:000044.

Plant hemoglobin and bacterial nitrogenase both require iron. A soybean comparison addresses delivery to the symbiosome. It does not identify all subsequent steps to the bacterial enzyme.

### Use of newly fixed nitrogen

graph: supported. Targets: traitmech:000044.

The isotope studies distinguish ammonia in bacteroids, plant assimilation and the accumulation of nitrogen in asparagine. A separate experiment establishes that movement of labeled nitrogen alone need not predict retention.

### Source coverage and record history

provenance: supported. Targets: traitmech:000044.

All 52 excerpt occurrences matched the retained sources. The manifest covers 19 files, with 14 awaiting receipt verification, 5 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:uniprot:p00460-json; https://rest.uniprot.org/uniprotkb/P00460.json — Protein identity | context_only | Entry 160, sequence 2, identifies the product of nifH on the 1021 replicon. The entry uses the name Rhizobium meliloti. Taxon 266834 is the strain called Sinorhizobium meliloti 1021 in the record. |
| source-2 | doi:10.1128/jb.01425-06; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, malic enzyme comparison | supports | The NAD-dependent malic enzyme is more abundant than the NADP-dependent enzyme in the bacteroids. Increasing the latter activity did not restore symbiotic nitrogen fixation in the reported comparison. |
| source-3 | doi:10.1094/mpmi-06-25-0074-r; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract | supports | Alfalfa nodules include terminally differentiated bacteria that fix nitrogen and other cells that can resume growth. Nonfixing bacteria can obtain resources in a mixed nodule. |
| source-4 | DOI:10.1094/MPMI-06-25-0074-R; https://apsjournals.apsnet.org/doi/10.1094/MPMI-06-25-0074-R — Strains in the publisher text | supports | The authors identify the strain series as Sinorhizobium meliloti 1021. |
| source-5 | doi:10.1073/pnas.0808048105; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, nutritional context | supports | Plant photosynthesis supplies carbon to the bacteria, which return reduced nitrogen. |
| source-6 | doi:10.1128/aem.01561-17; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, alfalfa association | supports | Selective malate import in Rm1021 derivatives supported partial acetylene reduction in the association with Medicago sativa. The authors interpret plant carbon as a source of reductant. |
| source-7 | DOI:10.1073/pnas.1311218110; https://pmc.ncbi.nlm.nih.gov/articles/PMC3799366/ — Significance, abstract and opening paragraph on the nitrogenase cycle | supports | The Fe protein transfers electrons to the MoFe protein in an ATP-dependent cycle. In these measurements electron transfer preceded ATP hydrolysis. |
| source-8 | doi:10.1073/pnas.91.18.8418; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, genetic and biochemical evidence | supports | Formation of the lipid-linked signals depends on nod gene products. Metabolic tracing connected two of those products to processing of the carbohydrate moiety. |
| source-9 | doi:10.1126/science.3738520; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, signal identity | supports | The authors identify luteolin from alfalfa as an inducer of nodABC expression in the rhizobium. |
| source-10 | doi:10.1104/pp.120.1.83; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparison with natural signals | supports | The active synthetic signals elicited the formation of nodules in alfalfa. Related structures differed in activity. |
| source-11 | doi:10.1139/m81-006; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, regions of the nodule | supports | The central zone contains bacteroids in host cells. Bacteria continue to enter recently formed tissue. |
| source-12 | doi:10.1128/jb.156.3.1025-1034.1983; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, sentences 3-5 | supports | Some strains induced nodules that failed to fix nitrogen. The study related nifHDK expression to the presence of the nitrogenase proteins. |
| source-13 | doi:10.1104/pp.120.3.867; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, growth and nodule development | supports | Pea plants with little sucrose synthase activity formed nodules but did not sustain effective fixation. |
| source-14 | doi:10.1099/00221287-91-2-345; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, respiration | supports | In CB1809 suspensions, oxygenated leghemoglobin sustained oxygen consumption at lower free oxygen concentrations. |
| source-15 | doi:10.1016/j.cub.2005.01.042; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, nodule phenotype | supports | Lotus nodules lacking symbiotic leghemoglobins had more free oxygen, a lower ATP to ADP ratio, loss of detectable nitrogenase protein and no symbiotic fixation. |
| source-16 | doi:10.1104/pp.80.4.1002; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, initial labeling results | supports | Among the reported products, ammonia carried the greatest nitrogen flux in bacteroids. In the host cytosol asparagine labeling predominated. |
| source-17 | doi:10.1111/nph.16506; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, localization and iron measurements | supports | GmVTL1a localizes to symbiosomes. The mutant comparison associates lower iron in peribacteroid units with impaired symbiotic function. |
| source-18 | doi:10.3389/fpls.2013.00359; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, iron demand | supports | The host needs iron for leghemoglobin and the bacteroid needs it for nitrogenase and respiratory proteins. |
| source-19 | doi:10.1007/bf00388335; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, oxygen profiles | supports | Microelectrode readings showed a steep decline across the cortex and a low central oxygen signal in air. |

## Limits And Additional Notes

- The measured carbon sources and oxygen gradients depend on the host. The role of malate in alfalfa cannot determine the contributions of other organic acids in every association.
- The timing of electron transfer and ATP hydrolysis comes from a purified enzyme. The sequence example identifies strain 1021 in a different study.
- The transport route and the form of fixed nitrogen crossing each membrane remain open. Asparagine is a major transport compound in alfalfa.
- The indexed abstract and a small selection of passages from the web rendering of the strain study are two representations of one paper. The latter is a local excerpt.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261218T095737Z-rhizobial-fixation-and-nitrogen-use-in-legumes
kind: record
repository: culturebotai/TraitMech
title: When does a nitrogen-fixing nodule benefit the plant?
started_at: '2026-12-17T09:46:51Z'
finished_at: '2026-12-18T09:57:37Z'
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
summary: The main association is Sinorhizobium meliloti with alfalfa. Pea, Lotus and
  soybean studies provide independent evidence for particular host contributions.
  The reaction sequence comes from a purified enzyme study.
source:
  git_revision: f21139f437992589feb04237a5324f04cf58e9ae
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
    sha256: 0410b46117e4895b6e356f1258d3f4fecd58f4f049897cde5eea365f5494259e
    role: context
  - path: app/dashboard/priority.json
    sha256: 7fc5b7b8eae37fdd54705cc54eaeb8939c9436001f165f092075c04561badafe
    role: context
  - path: app/discussions/data.js
    sha256: b80bccf80f55fc13e66cafccdf965572c3128df2add95093adc68bb781f26024
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/ecology/nitrogen_fixing_symbiosis.yaml
    sha256: 699ab7700248b4bd50e0aac630014fda00bd84d37cbfbd359898c7b4945cb194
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
  - path: history/records/nitrogen_fixing_symbiosis/2026-12-18T085001Z-codex-12d7d8.yaml
    sha256: ab63bcf6b2265e4a7cab1c753896f0bdc8b581f02012f0ab00b247d6c38aa5da
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 1480b77bb136ac8810267aeb23a5893cec6481bd54d567cfcb43025f7dff030b
    role: context
  - path: pages/category/ecology.html
    sha256: c638e39dca1ec66574242c54a5ef071557c42d9c7c5374843dac8621c3e66394
    role: context
  - path: pages/data/traits.json
    sha256: 6418eb135c5ad4a83baa38b5c419a37864f49a74fa86397ca0fecb66ad35cb1b
    role: context
  - path: pages/traits/ecology/nitrogen_fixing_symbiosis.html
    sha256: a5d0067d35d3da13dc0cc822139977ff8b5a9a2511cfb53df60454abdcb662ab
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 3af25a800e79e61ec8bd5d72a394a07e59e53d375f2bb763e5afc93e3d9121ce
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: b8de905a5d7750f396bdd9606dbdeffa5342b9fcf33f9c81feae731f0692883e
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 638fa293a79174d5657d8d784a408d69107856de6292f0ee42fe30285b287d5f
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ba59eaa4cae043fe65246973d54532997f2279e05821b0616f773f29474d2bef
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: c0bda84011869b5ecf3945a146141e7dbf08df1c37b40db787e0fc64adc952cd
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 78fcd4b531ff0746db5b39a658556170fa56dc40168a84aa6b6930f87d641de1
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 422caca5e405c81c92732cedebf3ec653e2325352982e3fc783c25e791f9a1b9
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: fd5673445994f69068ae10b42e5d61061c43117b9b05832a8961b7cf95d88715
    role: context
  - path: research/circular_colony-causal-sources-2026-12-16.json
    sha256: 6e002a83e56bf6804d5134936168c1b725cd95cd442027f9904092e2e0a344bf
    role: context
  - path: research/colony_morphology-causal-sources-2026-12-13.json
    sha256: 4979ba766909cb007f1ce89a8cb150d245f1f8a6cbf6dca0dfb86ac72e43b984
    role: context
  - path: research/colony_shape-causal-sources-2026-12-16.json
    sha256: a15b8bb81a55a0c7692739cb768504bbb2d368b4096f9320cf4a5f525b3c61f1
    role: context
  - path: research/irregular_colony-causal-sources-2026-12-16.json
    sha256: b9ac5d71e5e3f49875c916273d919fd85b13139a033ee51b76d63ad4235c327b
    role: context
  - path: research/nitrogen-fixation-causal-research-2026-12-12.md
    sha256: f0e5f3b83fee346f6b6e0d8f885d54540dfabcd578f078db7c7907c2e97e942a
    role: context
  - path: research/nitrogen-fixation-causal-sources-2026-12-12.json
    sha256: 63c7a3f31b5d262951abc6fbb966bf7874601eb1273961b2134dfa138729fd0f
    role: context
  - path: research/nitrogen_fixing_symbiosis-causal-research-2026-12-18.md
    sha256: d30d224afb6af53b7f75a9c2bcaa46b658a6e7afed089b007d545f5cec589fd3
    role: context
  - path: research/nitrogen_fixing_symbiosis-causal-sources-2026-12-18.json
    sha256: e27628155965901cead6798bc6fa381f0537a61171ccc624ef389d258c9d43f4
    role: context
  - path: research/traits/ecology/endosymbiosis-deep-research-falcon.md
    sha256: 820d08acd650d7cc907ed2174a4d3c8e91b1b72807e5de0ea1d22cf3b08dab8d
    role: context
  - path: research/traits/ecology/nitrogen_fixing_symbiosis-deep-research-falcon.md
    sha256: 572ea0c6910655f00cbb4e862082f151761d4f59f05599d7aaeef3d073b2539d
    role: context
  - path: research/traits/environment/microaerophilic-deep-research-falcon.md
    sha256: 447fca1601ce0ccde6343ebf39b645630250bf2d3d320d9a3611e86d515da70c
    role: context
  - path: research/traits/environment/nacl_range_low-deep-research-falcon.md
    sha256: 910a002785e114ca591170caf3be0ffc069802a1aea49d153b5fc6aee6830567
    role: context
  - path: research/traits/genomics/genome_size-deep-research-falcon.md
    sha256: cce78dd505aa136765ccab0f3af6b981332c5d0420f3efbb4a9bff68a8e26e84
    role: context
  - path: research/traits/genomics/genomic_island-deep-research-falcon.md
    sha256: 4b8f488941d027b7ded38046dc2dcf8234ffea81693aa6166c1b64d5945cdfac
    role: context
  - path: research/traits/metabolism/nitrogen_fixation-deep-research-falcon.md
    sha256: e6c9f9990f039ef2a98ad249cb34467c3b6fbd81f8f2e4b0c339e75331346e52
    role: context
  - path: research/traits/metabolism/nitrogen_fixation-edison-literature-protein-taxon-pilot-meta.yaml
    sha256: 01f5046374276e0f5b9d8ba8121f0b96e4888a021569916448bf67036fcfb63d
    role: context
  - path: research/traits/morphology/heterocyst-deep-research-falcon.md
    sha256: be35462d1cd193bb0768dea2c33290fbfe867dcd50228e55c3b084f683584861
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261031T105000Z-cycle8-stage5-remediated-records-review/review.yaml
    sha256: 6447930891221aad5c8f5913cb27c72a8cf3467a29bc1fda86f822c537c43ec2
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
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
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/run_trait_graph_audit.py
    sha256: ed4d1d36057c5b0278f410cb83fdcccd864c28e895fdc4a711dbb06a71472d7c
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
  path: data/traits/ecology/nitrogen_fixing_symbiosis.yaml
  target_id: traitmech:000044
  label: nitrogen-fixing symbiosis
  ownership_note: Distinguish exchange of plant carbon for fixed nitrogen from the
    roles of nodule oxygen handling and catalytic electron transfer.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein references where present, all excerpts, discussions, history and regenerated
    pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - traitmech:000044
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The formation of a nodule, detection of nitrogenase protein and movement
      of labeled nitrogen into the shoot each leave the question of sustained plant
      benefit open.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - traitmech:000044
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - traitmech:000044
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - traitmech:000044
  command: uv run --offline python .temp/causal-20261210/inspect_legumes_final_v1.py
    legumes v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - traitmech:000044
  command: uv run --offline python .temp/causal-20261210/verify_legumes_products_v1.py
    legumes v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 19 retained files and 52 excerpt occurrences
    for this record.
  target_ids:
  - traitmech:000044
  command: uv run --offline python .temp/causal-20261210/verify_legumes_nodule_sources_v1.py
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
  - traitmech:000044
  command: uv run --offline python .temp/causal-20261210/check_legumes_candidates_v1.py
    legumes check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:P00460.
  target_ids:
  - traitmech:000044
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/nodules-canary-v2 --out .temp/causal-20261210/nodules-canary-uniprot-v2.tsv
    --accession P00460
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 44 verified in abstracts, 3 absent from abstracts, 5 unresolved. The original-source
    checks are recorded separately.
  target_ids:
  - traitmech:000044
  command: just verify-snippets --record .temp/causal-20261210/nodules-record-draft-v2.yaml
    --out .temp/causal-20261210/nodules-live-snippets.tsv --delay 7
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 7 unresolved, 41 verified in abstracts, 4 absent from abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - traitmech:000044
  command: just verify-snippets --record .temp/causal-20261210/nodules-record-draft-v2.yaml
    --out .temp/causal-20261210/nodules-live-snippets-v2.tsv --delay 17
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: failed
  required: false
  summary: 43 verified in abstracts, 4 absent from abstracts, 5 unresolved. The full
    text of the enzyme study supplies the order of events in the reaction cycle. The
    local selection from the alfalfa paper supplies the strain and nifH passages.
    The indexed abstracts describe the host comparisons. The live abstract service
    returned HTTP 503, HTTP 504 and gateway timeouts across 3 attempts. The final
    check left 2 references unresolved. The retained sources provide the evidence
    for the excerpts.
  target_ids:
  - traitmech:000044
  command: just verify-snippets --record .temp/causal-20261210/nodules-record-draft-v2.yaml
    --out .temp/causal-20261210/nodules-live-snippets-v3.tsv --delay 27
  exit_code: 2
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: database
  reference: source:uniprot:p00460-json
  locator: https://rest.uniprot.org/uniprotkb/P00460.json — Protein identity
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: context_only
  summary: Entry 160, sequence 2, identifies the product of nifH on the 1021 replicon.
    The entry uses the name Rhizobium meliloti. Taxon 266834 is the strain called
    Sinorhizobium meliloti 1021 in the record.
  snapshot_sha256: f75643135a41ff2f266cbc9b277502def853f83800f175005fda3b2a12481503
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1128/jb.01425-06
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, malic
    enzyme comparison
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: The NAD-dependent malic enzyme is more abundant than the NADP-dependent
    enzyme in the bacteroids. Increasing the latter activity did not restore symbiotic
    nitrogen fixation in the reported comparison.
  snapshot_sha256: 2cf1fee822bafad3c9f3d85a3fff84d1dc484771b381c2207a86a8d2b54d3704
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1094/mpmi-06-25-0074-r
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: Alfalfa nodules include terminally differentiated bacteria that fix nitrogen
    and other cells that can resume growth. Nonfixing bacteria can obtain resources
    in a mixed nodule.
  snapshot_sha256: 09f1c3770b5389d687e6ea34edb47748680adb900ef28b3e0062f2695d7ef077
- evidence_id: source-4
  kind: primary_source
  reference: DOI:10.1094/MPMI-06-25-0074-R
  locator: https://apsjournals.apsnet.org/doi/10.1094/MPMI-06-25-0074-R — Strains
    in the publisher text
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: The authors identify the strain series as Sinorhizobium meliloti 1021.
  snapshot_sha256: 796fd026e5263989b88e0d0741512155f20c33cf9e07c15949c9c372e3792484
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1073/pnas.0808048105
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, nutritional
    context
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: Plant photosynthesis supplies carbon to the bacteria, which return reduced
    nitrogen.
  snapshot_sha256: f00211ca7eaf500df0cc900e75bb930148f47c7a138dd920a99111da6c19405f
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/aem.01561-17
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, alfalfa
    association
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: Selective malate import in Rm1021 derivatives supported partial acetylene
    reduction in the association with Medicago sativa. The authors interpret plant
    carbon as a source of reductant.
  snapshot_sha256: 8a30444acf8d8afc23afddbe5215e7426ea733db65c0d312a78040bca987a7df
- evidence_id: source-7
  kind: primary_source
  reference: DOI:10.1073/pnas.1311218110
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3799366/ — Significance, abstract
    and opening paragraph on the nitrogenase cycle
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: The Fe protein transfers electrons to the MoFe protein in an ATP-dependent
    cycle. In these measurements electron transfer preceded ATP hydrolysis.
  snapshot_sha256: 3bf153f6543c47cf5b96886a37a1bcca725406c9dbf70993ee747abfa63eb1dc
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1073/pnas.91.18.8418
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, genetic
    and biochemical evidence
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: Formation of the lipid-linked signals depends on nod gene products. Metabolic
    tracing connected two of those products to processing of the carbohydrate moiety.
  snapshot_sha256: bf63ac22abe8f057697244d25e301de9f90ef3af7ea3720ba969c91897a8c75e
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1126/science.3738520
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, signal
    identity
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: The authors identify luteolin from alfalfa as an inducer of nodABC expression
    in the rhizobium.
  snapshot_sha256: 637dae740f5f8b8a71e2f0e575a12ca892552894619001723802f20431e8fd30
- evidence_id: source-10
  kind: primary_source
  reference: doi:10.1104/pp.120.1.83
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, comparison
    with natural signals
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: The active synthetic signals elicited the formation of nodules in alfalfa.
    Related structures differed in activity.
  snapshot_sha256: 71c6517720419c51789ae8b513d9d86726b2186ea540a427756ac9fe7bac723c
- evidence_id: source-11
  kind: primary_source
  reference: doi:10.1139/m81-006
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, regions
    of the nodule
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: The central zone contains bacteroids in host cells. Bacteria continue to
    enter recently formed tissue.
  snapshot_sha256: 27ea24d250dbc48ebda13411f976b8d4cce98015891ca96c8c7b38248982f3db
- evidence_id: source-12
  kind: primary_source
  reference: doi:10.1128/jb.156.3.1025-1034.1983
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, sentences
    3-5
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: Some strains induced nodules that failed to fix nitrogen. The study related
    nifHDK expression to the presence of the nitrogenase proteins.
  snapshot_sha256: 5397cd906e8981bd0cd1f7224bcf71ef189e5c1072f21723a5505fb154c49a9b
- evidence_id: source-13
  kind: primary_source
  reference: doi:10.1104/pp.120.3.867
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, growth
    and nodule development
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: Pea plants with little sucrose synthase activity formed nodules but did
    not sustain effective fixation.
  snapshot_sha256: 1a36f96da90ab608873dbd289a95ea20325f5afd3cade6761abd74315c7b77a0
- evidence_id: source-14
  kind: primary_source
  reference: doi:10.1099/00221287-91-2-345
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, respiration
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: In CB1809 suspensions, oxygenated leghemoglobin sustained oxygen consumption
    at lower free oxygen concentrations.
  snapshot_sha256: e10d94dc67cf3302e4b04519ab045ef972541dccdf27305c7869cabbfa15925a
- evidence_id: source-15
  kind: primary_source
  reference: doi:10.1016/j.cub.2005.01.042
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, nodule
    phenotype
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: Lotus nodules lacking symbiotic leghemoglobins had more free oxygen, a
    lower ATP to ADP ratio, loss of detectable nitrogenase protein and no symbiotic
    fixation.
  snapshot_sha256: ece0d1af201e12802bd0d53f8ee7f50cd0094d0abe9803ff6971b1f4621a2075
- evidence_id: source-16
  kind: primary_source
  reference: doi:10.1104/pp.80.4.1002
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, initial
    labeling results
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: Among the reported products, ammonia carried the greatest nitrogen flux
    in bacteroids. In the host cytosol asparagine labeling predominated.
  snapshot_sha256: 777650fb99b2d048be6ce7f0776e7b1aa997dd46bc1424c107d111406de34c2f
- evidence_id: source-17
  kind: primary_source
  reference: doi:10.1111/nph.16506
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, localization
    and iron measurements
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: GmVTL1a localizes to symbiosomes. The mutant comparison associates lower
    iron in peribacteroid units with impaired symbiotic function.
  snapshot_sha256: eab80feab94f267b2ed6d2daecd790fb15381cb96ae0813959f0baeb086e24d6
- evidence_id: source-18
  kind: authority
  reference: doi:10.3389/fpls.2013.00359
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, iron
    demand
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: The host needs iron for leghemoglobin and the bacteroid needs it for nitrogenase
    and respiratory proteins.
  snapshot_sha256: 248c69f5fba9ccd2f93470d7d8ab02b5d400a50c03b10c2d6378585895dee564
- evidence_id: source-19
  kind: primary_source
  reference: doi:10.1007/bf00388335
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, oxygen
    profiles
  accessed_at: '2026-12-18T08:47:34.159074Z'
  support: supports
  summary: Microelectrode readings showed a steep decline across the cortex and a
    low central oxygen signal in air.
  snapshot_sha256: 6561f6ca6a5d5ef8d6fa78666b1bca98857d3451769474b63df7e85cb3c3b465
assessments:
- assessment_id: definition
  area: identity
  topic: What the partners exchange
  outcome: supported
  summary: The host supplies carbon and receives fixed nitrogen. A comparison in alfalfa
    demonstrates that measurable fixation and transfer to the shoot can coincide with
    poor nitrogen retention and little plant growth.
  target_ids:
  - traitmech:000044
  evidence_ids:
  - source-5
  - source-3
  - source-16
- assessment_id: protein
  area: grounding
  topic: The Fe protein in strain 1021
  outcome: supported
  summary: The reviewed entry identifies nifH in taxon 266834. The strain comparison
    names the Fe protein. In the enzyme study the Fe protein transfers electrons to
    the catalytic MoFe protein. The whole complex has a separate GO identity.
  target_ids:
  - traitmech:000044
  evidence_ids:
  - source-1
  - source-4
  - source-3
  - source-7
  - source-12
- assessment_id: organ
  area: graph
  topic: A nodule can form without fixing nitrogen
  outcome: supported
  summary: Alfalfa exudate induces expression of bacterial nodulation genes. Nod factors
    elicit organ development. Microscopy shows where bacteria enter developing tissue.
    Another study identifies nodulated plants that lack fixation.
  target_ids:
  - traitmech:000044
  evidence_ids:
  - source-9
  - source-8
  - source-10
  - source-11
  - source-12
- assessment_id: carbon
  area: graph
  topic: Carbon supply to bacteroids
  outcome: supported
  summary: Malate uptake can support fixation by the alfalfa partner. The comparison
    of two malic enzymes distinguishes the role of NAD-dependent activity. The sucrose
    synthase comparison in pea separates detectable nitrogenase protein from enzyme
    activity.
  target_ids:
  - traitmech:000044
  evidence_ids:
  - source-6
  - source-2
  - source-13
- assessment_id: oxygen
  area: graph
  topic: Balancing respiration and nitrogenase function
  outcome: supported
  summary: The soybean cortex contributes to the oxygen gradient. The Lotus comparison
    links oxygen buffering to functioning nodules. Bacteroid measurements in soybean
    show how oxygen delivery supports respiration at low free oxygen.
  target_ids:
  - traitmech:000044
  evidence_ids:
  - source-19
  - source-15
  - source-14
- assessment_id: metal
  area: graph
  topic: Host and microbial iron requirements
  outcome: supported
  summary: Plant hemoglobin and bacterial nitrogenase both require iron. A soybean
    comparison addresses delivery to the symbiosome. It does not identify all subsequent
    steps to the bacterial enzyme.
  target_ids:
  - traitmech:000044
  evidence_ids:
  - source-18
  - source-17
- assessment_id: use
  area: graph
  topic: Use of newly fixed nitrogen
  outcome: supported
  summary: The isotope studies distinguish ammonia in bacteroids, plant assimilation
    and the accumulation of nitrogen in asparagine. A separate experiment establishes
    that movement of labeled nitrogen alone need not predict retention.
  target_ids:
  - traitmech:000044
  evidence_ids:
  - source-16
  - source-5
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 52 excerpt occurrences matched the retained sources. The manifest covers
    19 files, with 14 awaiting receipt verification, 5 locally imported with publication
    pending. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - traitmech:000044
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
  - source-15
  - source-16
  - source-17
  - source-18
  - source-19
findings: []
actions: []
links:
- research/nitrogen_fixing_symbiosis-causal-sources-2026-12-18.json
- research/nitrogen_fixing_symbiosis-causal-research-2026-12-18.md
- history/records/nitrogen_fixing_symbiosis/2026-12-18T085001Z-codex-12d7d8.yaml
limitations:
- The measured carbon sources and oxygen gradients depend on the host. The role of
  malate in alfalfa cannot determine the contributions of other organic acids in every
  association.
- The timing of electron transfer and ATP hydrolysis comes from a purified enzyme.
  The sequence example identifies strain 1021 in a different study.
- The transport route and the form of fixed nitrogen crossing each membrane remain
  open. Asparagine is a major transport compound in alfalfa.
- The indexed abstract and a small selection of passages from the web rendering of
  the strain study are two representations of one paper. The latter is a local excerpt.
tags:
- microbiology
- microbial-ecology
- nitrogen_fixing_symbiosis
- primary-evidence
```
