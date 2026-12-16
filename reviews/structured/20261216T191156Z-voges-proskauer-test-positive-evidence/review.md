# How two enzymes can supply enough acetoin for a positive reaction

- Review: 20261216T191156Z-voges-proskauer-test-positive-evidence
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T13:52:40Z
- Finished UTC: 2026-12-16T19:11:56Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Link two acetoin biosynthetic reactions to a positive test. The enzyme assignments, strain comparisons and color chemistry come from complementary experiments. The WN strain study did not isolate the effect of either enzyme in its positive isolates. The endpoint depends on net acetoin accumulation and can have other chemical contributors. The panel observation in K. oxytoca carries no enzyme assignment.

## Scope And Provenance

Complete trait record, all graph nodes and edges, any organism and protein examples, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 828acb09ec31930be1c6510fdeb4b05cec9a2d5b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1005017 | data/traits/other/voges_proskauer_test_positive.yaml | maintained | Voges-Proskauer test positive |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1005017 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1005017 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1005017 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1005017 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1005017 | The retained sources, extraction status, excerpt locations and registration snapshots were checked for the paired records. |
| candidate-science | passed | True | METPO:1005017 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| initial-taxon-comparison | failed | False | METPO:1005017 | The species identifier did not match the strain in both UniProt records. The examples were corrected and the full evidence and live reference checks were repeated. |
| focused-uniprot | passed | True | METPO:1005017 | The live check matched the strain, entry and sequence versions for Q04789, Q04777. The accessions represent strain 168. The separate species-level examples describe named isolates. |
| live-abstract-attempt-1 | passed | False | METPO:1005017 | 8 absent from abstracts, 6 verified in abstracts. The live comparison covers DOI citations only. Unresolved records and passages outside the abstract were checked against retained sources. The ASM manual was checked directly by page. |

## Scientific And Domain Assessments

### Meaning of the recorded term

identity: supported. Targets: METPO:1005017.

The positive test is an observed phenotype. The manual and independent culture comparison support acetoin as the intended analyte. Other compounds can contribute to the signal.

### Two catalytic steps

graph: supported. Targets: METPO:1005017.

The structural gene assignments and the biochemical account support a pyruvate to acetolactate step followed by decarboxylation to acetoin. The endpoint cannot establish the route on its own.

### Strain 168 proteins

grounding: supported. Targets: METPO:1005017.

The live check matched the strain 168 taxon and the versions of both protein entries. The synthase has transcript-level evidence in UniProt. The WN comparisons establish different facts about cultures.

### Concentration and specificity

evidence: supported. Targets: METPO:1005017.

The time course shows that acetoin concentration changes. The modified quantitative test and the study of nonexclusive chemical responses qualify the color reading.

### Historical panel

evidence: supported. Targets: METPO:1005017.

The three laboratory columns each give a positive result for the full K. oxytoca panel. The retained source is an extract and gives no direct evidence for the enzymes in that panel.

### Source coverage and record history

provenance: supported. Targets: METPO:1005017.

Verified 17 excerpt occurrences. Of these, 1 used retained publisher text extracts. The remainder matched source files or indexed abstracts. The manifest covers 10 files, with 8 awaiting receipt verification, 2 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | source:asm:mcdevitt-methyl-red-voges-proskauer-2009-pdf; https://asm.org/getmedia/40946f85-9357-4563-aa8a-994427efa825/Methyl-Red-and-Voges-Proskauer-Test-Protocols.pdf — Pages 2 and 3 | supports | The protocol describes acetoin as a fermentation intermediate and distinguishes its subsequent reduction from its oxidation during the color test. The methyl red result reflects a separate measurement of acidity. |
| source-2 | source:web:vp-hansen-2004-panel-text-extract; https://journals.asm.org/doi/10.1128/jcm.42.8.3665-3669.2004 — Publisher HTML, text before Table 1, extracted line 131 | supports | The existing panel excerpt matches the publisher text. The retained portion names the tests and includes the VP abbreviation. |
| source-3 | source:ncbi-taxonomy:1423-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Taxon, TaxId, ScientificName and Rank | context_only | Taxon 1423 denotes Bacillus subtilis at species rank. The strain names in the assay paper provide the narrower qualification. |
| source-4 | doi:10.1128/aem.00881-08; https://pmc.ncbi.nlm.nih.gov/articles/PMC2583490/ — Methods, quantitative acetoin assay | supports | The study compared culture supernatants with an acetoin standard and measured absorbance. The calibration supports detection over the range examined. |
| source-5 | doi:10.1128/AEM.00374-11; https://pmc.ncbi.nlm.nih.gov/articles/PMC3131648/ — Methods, Table 1 and Table 4 | supports | The authors distinguish two assay formats and identify isolates collected before and after a population shift. In WN716 the authors report 122-fold lower alsS and 87-fold lower alsD transcript levels relative to WN715. Many other genes changed. |
| source-6 | doi:10.1128/jb.175.12.3863-3875.1993; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, first four sentences | supports | The authors link the two enzyme activities in acetoin formation to alsS and alsD in the same operon and describe growth phase dependence. |
| source-7 | doi:10.1128/JB.06425-11; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, biological context | supports | The authors identify the two biosynthetic enzymes and their shared operon. They report a requirement for AlsR in expression under the tested conditions. |
| source-8 | doi:10.1128/aem.44.1.40-43.1982; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, substrate comparison | supports | Acetoin was positive and the authors inferred oxidation to diacetyl. Two longer diketones also gave signals. The color change therefore requires interpretation in the context of the sample. |
| source-9 | source:uniprot:Q04777-json; https://rest.uniprot.org/uniprotkb/Q04777.json — Identification | context_only | The reviewed alsD product in strain 168 has locus tag BSU36000, proteome UP000001570 and a link to PMID 7685336. |
| source-10 | source:uniprot:Q04789-json; https://rest.uniprot.org/uniprotkb/Q04789.json — Identification | context_only | The reviewed alsS product in strain 168 has locus tag BSU36010, proteome UP000001570 and a link to PMID 7685336. Sequence version 3 is listed at transcript evidence level. |

## Limits And Additional Notes

- The assay does not determine stereochemistry or prove that a particular pair of enzymes operated in an isolate.
- The archived extract of Hansen et al. supports the reported panel frequency. Its strain-specific metabolic basis remains open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T191156Z-voges-proskauer-test-positive-evidence
kind: record
repository: culturebotai/TraitMech
title: How two enzymes can supply enough acetoin for a positive reaction
started_at: '2026-12-16T13:52:40Z'
finished_at: '2026-12-16T19:11:56Z'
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
summary: Link two acetoin biosynthetic reactions to a positive test. The enzyme assignments,
  strain comparisons and color chemistry come from complementary experiments. The
  WN strain study did not isolate the effect of either enzyme in its positive isolates.
  The endpoint depends on net acetoin accumulation and can have other chemical contributors.
  The panel observation in K. oxytoca carries no enzyme assignment.
source:
  git_revision: 828acb09ec31930be1c6510fdeb4b05cec9a2d5b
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
    sha256: f7ef8ffb07c2396b8ed24549fadfef492e766cf8436218753141f50ef731b27a
    role: context
  - path: app/dashboard/priority.json
    sha256: 11c9e97d81d1cb4096dbbb1cec695b69ac8eb3da656cb3f49ed4988c589698ff
    role: context
  - path: app/discussions/data.js
    sha256: 452e5c66cb6004df06c70c72a2b0551b974be513000b08403d99772ec189872a
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/metabolism/butanediol_fermentation.yaml
    sha256: 07df0f35a3a5b2a2ef4ace1af32021b695844792ddc1af1da395482c75828be9
    role: context
  - path: data/traits/other/methyl_red_test.yaml
    sha256: 140e5296ccfb9f21568ef52f33808c7d2f75f10bb77c9c2e9dd656382e0349ad
    role: context
  - path: data/traits/other/methyl_red_test_negative.yaml
    sha256: d33b94c61f210e75524467c0a5a4ddfe7e6152bb15035b1eb74ec22134a6d9bd
    role: context
  - path: data/traits/other/methyl_red_test_positive.yaml
    sha256: 7ae6bb87ba584a7a581919a3b63c5f8161e8d88b221e51901140b6c86ffef61f
    role: context
  - path: data/traits/other/voges_proskauer_test.yaml
    sha256: 77670337ebfd15b248cf6717a543e2adbdaa1653ca21431a986e2d050ec0e77a
    role: context
  - path: data/traits/other/voges_proskauer_test_negative.yaml
    sha256: 0790062c4bfd2f22c976e3c74016c69467181c3b6ba018ae38e71e570d53fb12
    role: context
  - path: data/traits/other/voges_proskauer_test_positive.yaml
    sha256: c14042994f4ee23d6521f628fa951812360d83ab3e7cff2a7732cb583c93eb66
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
  - path: history/records/methyl_red_test/2026-09-12T201610Z-codex-c05695.yaml
    sha256: f1dbbb626fa70fcee2dc5c9f43f5547a64551cd4d3ac72be2d9b87402a2f01ea
    role: context
  - path: history/records/methyl_red_test/2026-09-12T203532Z-codex-5d68ff.yaml
    sha256: ccc86a52b491ecfacd40d8249839e4ac1595b13cbbb4253377117e07a0fe65ed
    role: context
  - path: history/records/methyl_red_test/2026-09-12T210037Z-claude-code-f51644.yaml
    sha256: 324791b6c410ac659fa234cfbac2c6a4507076a5335e73b2aa7adf32abf1e358
    role: context
  - path: history/records/methyl_red_test_negative/2026-09-12T184004Z-codex-d673c5.yaml
    sha256: 2962c03b94c12d39590667dc13a6086f9b921bde6a52854cc19dda79de16d791
    role: context
  - path: history/records/methyl_red_test_negative/2026-09-12T185726Z-codex-82be95.yaml
    sha256: 3c89a488110782f520dd22936cc6bec8bd0e1436dfe154ed4ffbcffb76206dbc
    role: context
  - path: history/records/methyl_red_test_negative/2026-09-12T201612Z-codex-ef584a.yaml
    sha256: 7b37b45185846d4338baf288c59a5b0ed46f45ae1be7475c0858c000a500a549
    role: context
  - path: history/records/methyl_red_test_negative/2026-09-12T204424Z-claude-code-9726e9.yaml
    sha256: fe8fef41591054d977e7083f8cdb7172f6c0276d6dcefd7e4db3ff012b3f0712
    role: context
  - path: history/records/methyl_red_test_positive/2026-09-12T191628Z-codex-fd7190.yaml
    sha256: 118d48be89b3c2c2506ff41e3f690a348d66b765d596aa9b59b7f22e6fa6c986
    role: context
  - path: history/records/methyl_red_test_positive/2026-09-12T193442Z-codex-f57529.yaml
    sha256: 31847ddabe27731b65cf6b1e38cf3ced5df186df84b2a07ba4f61133c2d0122c
    role: context
  - path: history/records/methyl_red_test_positive/2026-09-12T201611Z-codex-ae35da.yaml
    sha256: abd6fe72774c661417b3adb8ca2d0b10b38c5971b5e03ee604d9182cdc6e0c09
    role: context
  - path: history/records/methyl_red_test_positive/2026-09-12T204424Z-claude-code-1e4aa5.yaml
    sha256: 4134fc055f8876bda4e2d3a588a998795c46b2a361a6df9ac4fe4569ab5bcfd7
    role: context
  - path: history/records/voges_proskauer_test/2026-09-12T211600Z-codex-0feb8a.yaml
    sha256: 255265f9a8c5718714ab1cffef06740afa32fbd38750ce77ca84f01964b0fa6a
    role: context
  - path: history/records/voges_proskauer_test_negative/2026-09-12T220930Z-codex-e2fbce.yaml
    sha256: 5b5e56bc134520b7caef2e8d765311d28f857a8c14cc54726f51bbfb8d3b2eb6
    role: context
  - path: history/records/voges_proskauer_test_positive/2026-09-12T195050Z-codex-d5a5f6.yaml
    sha256: 9e3dfe73573e1e3319a6aa9fcebc14284a30a6799907fd4451c1d1dd20e70b07
    role: context
  - path: history/records/voges_proskauer_test_positive/2026-09-12T211601Z-codex-e7dee3.yaml
    sha256: 0d79d633c47c8f63b2739d64b35712e04737e91227def9d24443a487ac440305
    role: context
  - path: history/records/voges_proskauer_test_positive/2026-12-16T175949Z-codex-c62560.yaml
    sha256: 463d8bc3e8c32abad4f242cd37e6658b7e77e3d1112ce6efb815b05b70ef1898
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: f8e4fb5b994f3281e20629c630cb0cfc6d0bbb47ae7a52634251ad3fcc56de83
    role: context
  - path: pages/category/physiology.html
    sha256: 9efac019944c1d1086058171ea2e10b591aa006ac12d99788026db27136bb3d9
    role: context
  - path: pages/data/traits.json
    sha256: 908691c1421df2cff6b01543fc5716f98ae15e6e04a8f5ce5b5fd6fa22e49ce7
    role: context
  - path: pages/traits/other/voges_proskauer_test_positive.html
    sha256: d00ee893f6c55900ecf9f0219d826ac4aab71311cbcb60ea57e8750af53735df
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 863ea4b24a53520b79a4273a7bd6fe88bbab1056e3f610341f9fd09d3a7bd88f
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d00f430879c3449e7a061a42347529a9f3d5d7e7c2d1264ebe5b63a64fdbf279
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 37b2818ac6a9c02fcaa842ed4a3c51a22b27ff398e6b090fbbb13732965b56bd
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 496daad797907a52e59b8fdccfa36b299f497c88783a7f632cd47ce8d68a381d
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: c3ac1b0ded46f18973515b467542cbb1880efdd4d349d630c9a5223636693291
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 8f95e5852c7fae335f456f74b4ae16d6ae6680c0ad1f7586832111e0028593dc
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: b7be0011870c554ccf437efe864e4ec14a2959e0a02997adcf653d31b9b687fc
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 378afbfa0e3e19bf521c9c71f8ac1d1ff49e38d1430bd8b4080fbf265794bc32
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 8551ce841654bdf34c051d0c8d89779d0117cf15f35ee26f6ef0dea1db183e1a
    role: context
  - path: research/butanediol-causal-research-2026-12-11.md
    sha256: 9a102e3c04e86ea9c8baabb09fdc9439e103bac68dc672726245e1a7ce92d26b
    role: context
  - path: research/butanediol-causal-sources-2026-12-11.json
    sha256: 87b4fcdcada5a2e8ab7aa1ea04babcdf38637e75d1df996dd40e74acc8cfb574
    role: context
  - path: research/fermentation-parent-causal-sources-2026-12-11.json
    sha256: b356db5fa922349aba7a373ea691929ab14c491926a19dc4a1701bd95f6b6cd7
    role: context
  - path: research/methyl-causal-research-2026-12-11.md
    sha256: c390820f3740b76aa4141843d0f88c0c7dae39cabebca25905f720d94803aa43
    role: context
  - path: research/methyl-causal-sources-2026-12-11.json
    sha256: 5645332b33eec5c13f5287b22a3a86cd9998553f799673228fe6cb2661b4a347
    role: context
  - path: research/mixedacid-causal-research-2026-12-11.md
    sha256: c45f6efe9554842c4b3028371aae55eb7a221e15a355897c6d752a22493d9c8f
    role: context
  - path: research/mixedacid-causal-sources-2026-12-11.json
    sha256: aa79f5a2e2c7aeaf2411b566bcee6bacc97b002610409687ef9cd117b064bee6
    role: context
  - path: research/ph_taxis-causal-sources-2026-12-10.json
    sha256: 7c32313b5a584b0d7b7ab6aa50c1a0060df52178477af7d2357e63aaf213bfa1
    role: context
  - path: research/traits/environment/anaerobic-deep-research-falcon.md
    sha256: 88d19a671c32cb835159227abc0f17de7a8c531be56afa45717d35f79012fdea
    role: context
  - path: research/traits/environment/facultative_oxygen_preference-deep-research-falcon.md
    sha256: 5f63089c9e11d9d531591d00f4fef65502bd987d5c681e703e24a489e6af115d
    role: context
  - path: research/traits/environment/facultatively_aerobic-deep-research-falcon.md
    sha256: 47b1718ab68925a26210ba01a3016f36b15ae6fa60d6f818d635bc14b532387a
    role: context
  - path: research/traits/environment/facultatively_anaerobic-deep-research-falcon.md
    sha256: f0ceb3198305897de66642929899d6094669befa07f4565e6f1d5833ef7d7eee
    role: context
  - path: research/traits/environment/ph_delta_very_low-deep-research-falcon.md
    sha256: a79d5e0b939e89852167ffff769b51b22942180ea448e84b226ba8639e9fac09
    role: context
  - path: research/traits/environment/ph_growth_preference-deep-research-falcon.md
    sha256: 5aebb2859d000bff184a51d7096da9ffbfd9719e595a0c07e919314ad4c44cda
    role: context
  - path: research/traits/environment/ph_optimum_mid1-deep-research-falcon.md
    sha256: 03536cd2526a154ee64144724d160f542ac1c01a52585a3822c61b00320995c0
    role: context
  - path: research/traits/environment/ph_range-deep-research-falcon.md
    sha256: 0d3610a41b925db710c92320b754237bed4f8c435f3b0608d3198c3fdd9e21dc
    role: context
  - path: research/traits/metabolism/ethanol_fermentation-deep-research-falcon.md
    sha256: ee04376596c507f44a6440519100f9ab9b5c4dd5a0165766fee230847e40f8be
    role: context
  - path: research/traits/metabolism/fermentation-deep-research-falcon.md
    sha256: cbf638cd27d06bb37a9840734514a65265dd56510d69806804ec4543095051fb
    role: context
  - path: research/traits/metabolism/fermentative_hydrogen_production-deep-research-falcon.md
    sha256: 0fac1dce681b81bd8f1e08235312375e8ed9b64ce89dc4daf8d2a10a72597cfc
    role: context
  - path: research/traits/metabolism/lactic_acid_fermentation-deep-research-falcon.md
    sha256: 6d81b4c007d634a2e920a3e4de6ce87c3ae18dbb528f935377695fecc24a46c9
    role: context
  - path: research/traits/metabolism/methanogenesis-deep-research-falcon.md
    sha256: ffa0ee4cf8003190b8acf904e17f12b1b5a1ca2b59e6353b4fc90c0049aff69e
    role: context
  - path: research/traits/metabolism/mixed_acid_fermentation-deep-research-falcon.md
    sha256: aa8588c47da23560164c8c372f5c5b1962f10156d9d6a1554da8986a76a4f66d
    role: context
  - path: research/traits/metabolism/wood_ljungdahl_pathway-deep-research-falcon.md
    sha256: 41ea6b687c8d5ec828ee5d7eac86be88efb54047511c9f99853c7f1b360405ed
    role: context
  - path: research/traits/morphology/fungal_nematode_trap_formation-source-verification.json
    sha256: 7916da4542f094807d479014ebbfdeacccfe061269aac6762b85a37ce5b6fc55
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/voges_proskauer_test_positive-causal-research-2026-12-16.md
    sha256: 76720ea3bfc789f8b1f75bf646a538aee0542183ef01423727af5d6c64d8ef2f
    role: context
  - path: research/voges_proskauer_test_positive-causal-sources-2026-12-16.json
    sha256: ecd3a738f034d42c4c4a42b76a543367a497495b2659f56244aa7464549639dc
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
  - path: scripts/add_methyl_red_test_negative_trait.py
    sha256: 8de78514a7b90ee9243d4057e3561022c7ab5f719cd26a895d61938376fa6f0a
    role: context
  - path: scripts/add_methyl_red_test_positive_trait.py
    sha256: 9be6540b692a2fb45ca40976223b185cefb5bc0e5f18768a68d70cc5e75c543b
    role: context
  - path: scripts/add_methyl_red_test_trait.py
    sha256: 44daddaf9f197bd2fac243c9342fcb4eec821b526570a47d971062c472f056b5
    role: context
  - path: scripts/add_voges_proskauer_test_negative_trait.py
    sha256: 899ce01d3ab6c2e7244c68d156fbfbb46e79a3ad52ada0ac3c272796afb2d6ae
    role: context
  - path: scripts/add_voges_proskauer_test_positive_trait.py
    sha256: 7c6d59bfa513ceb8bfb7afc2f05f310594247865bb7b346f7d08d352fe7987cd
    role: context
  - path: scripts/add_voges_proskauer_test_trait.py
    sha256: c1126e5cfbbc33f4658391d79f4c052949b985441934dcb1c4c05d038cfb7a5b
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
  path: data/traits/other/voges_proskauer_test_positive.yaml
  target_id: METPO:1005017
  label: Voges-Proskauer test positive
  ownership_note: Determine how acetoin production and detection contribute to a positive
    result. Distinguish assay chemistry from a metabolic route and a reference-panel
    observation from the underlying enzymology.
scope:
  description: Complete trait record, all graph nodes and edges, any organism and
    protein examples, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1005017
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The review covers the supported examples and leaves additional pathways
      and untested strain assignments open.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1005017
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1005017
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1005017
  command: uv run --offline python .temp/causal-20261210/inspect_assays_final_v1.py
    assays v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1005017
  command: uv run --offline python .temp/causal-20261210/verify_assays_products_v1.py
    assays v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The retained sources, extraction status, excerpt locations and registration
    snapshots were checked for the paired records.
  target_ids:
  - METPO:1005017
  command: uv run --offline python .temp/causal-20261210/verify_assays_vpoutcomes_sources_v1.py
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
  - METPO:1005017
  command: uv run --offline python .temp/causal-20261210/check_assays_candidates_v1.py
    assays check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-taxon-comparison
  name: initial-taxon-comparison
  status: failed
  required: false
  summary: The species identifier did not match the strain in both UniProt records.
    The examples were corrected and the full evidence and live reference checks were
    repeated.
  target_ids:
  - METPO:1005017
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/vppos-canary --out .temp/causal-20261210/vppos-canary-uniprot.tsv
    --accession Q04789,Q04777
  exit_code: 1
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live check matched the strain, entry and sequence versions for Q04789,
    Q04777. The accessions represent strain 168. The separate species-level examples
    describe named isolates.
  target_ids:
  - METPO:1005017
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/vppos-canary-v2 --out .temp/causal-20261210/vppos-canary-uniprot-v2.tsv
    --accession Q04789,Q04777
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: passed
  required: false
  summary: 8 absent from abstracts, 6 verified in abstracts. The live comparison covers
    DOI citations only. Unresolved records and passages outside the abstract were
    checked against retained sources. The ASM manual was checked directly by page.
  target_ids:
  - METPO:1005017
  command: just verify-snippets --record .temp/causal-20261210/vppos-record-draft.yaml
    --out .temp/causal-20261210/vppos-live-snippets.tsv --delay 40
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: source:asm:mcdevitt-methyl-red-voges-proskauer-2009-pdf
  locator: https://asm.org/getmedia/40946f85-9357-4563-aa8a-994427efa825/Methyl-Red-and-Voges-Proskauer-Test-Protocols.pdf
    — Pages 2 and 3
  accessed_at: '2026-12-16T17:57:06.460434Z'
  support: supports
  summary: The protocol describes acetoin as a fermentation intermediate and distinguishes
    its subsequent reduction from its oxidation during the color test. The methyl
    red result reflects a separate measurement of acidity.
  snapshot_sha256: da2cdb7fcabc748c944d3851382972ed028f86e8860b5e477eb2d39c243077b0
- evidence_id: source-2
  kind: primary_source
  reference: source:web:vp-hansen-2004-panel-text-extract
  locator: https://journals.asm.org/doi/10.1128/jcm.42.8.3665-3669.2004 — Publisher
    HTML, text before Table 1, extracted line 131
  accessed_at: '2026-12-16T17:57:06.460434Z'
  support: supports
  summary: The existing panel excerpt matches the publisher text. The retained portion
    names the tests and includes the VP abbreviation.
  snapshot_sha256: c3786401036433aec815dcf96b4b733dd51b3738f48b4c3e06c7a86ed6f46015
- evidence_id: source-3
  kind: database
  reference: source:ncbi-taxonomy:1423-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Taxon, TaxId,
    ScientificName and Rank
  accessed_at: '2026-12-16T17:57:06.460434Z'
  support: context_only
  summary: Taxon 1423 denotes Bacillus subtilis at species rank. The strain names
    in the assay paper provide the narrower qualification.
  snapshot_sha256: 3acf923cb755e3184466b4dba362a904c6ecc91f785e3c8b6a41cf2f9c4e4c4b
- evidence_id: source-4
  kind: primary_source
  reference: doi:10.1128/aem.00881-08
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC2583490/ — Methods, quantitative
    acetoin assay
  accessed_at: '2026-12-16T17:57:06.460434Z'
  support: supports
  summary: The study compared culture supernatants with an acetoin standard and measured
    absorbance. The calibration supports detection over the range examined.
  snapshot_sha256: 9d523b45df08b7874f9f1159eaf600c41e4101a5914fe882c527f40f77d93917
- evidence_id: source-5
  kind: primary_source
  reference: doi:10.1128/AEM.00374-11
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC3131648/ — Methods, Table 1 and
    Table 4
  accessed_at: '2026-12-16T17:57:06.460434Z'
  support: supports
  summary: The authors distinguish two assay formats and identify isolates collected
    before and after a population shift. In WN716 the authors report 122-fold lower
    alsS and 87-fold lower alsD transcript levels relative to WN715. Many other genes
    changed.
  snapshot_sha256: dc280747cbe21fea7e2378ba27a3f783caf2c90346fd9fb0c938b83f7a2354f4
- evidence_id: source-6
  kind: primary_source
  reference: doi:10.1128/jb.175.12.3863-3875.1993
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, first
    four sentences
  accessed_at: '2026-12-16T17:57:06.460434Z'
  support: supports
  summary: The authors link the two enzyme activities in acetoin formation to alsS
    and alsD in the same operon and describe growth phase dependence.
  snapshot_sha256: 5ff15bb68c1a3630c8ef81f7675c543c998d392686a77fb8ad40ce10ab5094f1
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1128/JB.06425-11
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, biological
    context
  accessed_at: '2026-12-16T17:57:06.460434Z'
  support: supports
  summary: The authors identify the two biosynthetic enzymes and their shared operon.
    They report a requirement for AlsR in expression under the tested conditions.
  snapshot_sha256: cc5d31ab849ec59251b80326cab6f1835add2fa3292818675b571027aaea2de9
- evidence_id: source-8
  kind: primary_source
  reference: doi:10.1128/aem.44.1.40-43.1982
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — Abstract, substrate
    comparison
  accessed_at: '2026-12-16T17:57:06.460434Z'
  support: supports
  summary: Acetoin was positive and the authors inferred oxidation to diacetyl. Two
    longer diketones also gave signals. The color change therefore requires interpretation
    in the context of the sample.
  snapshot_sha256: 92c9c9fb6f187511c50307f6b7c215f4e7ad428d0f0d49c4868856c6f0b9332c
- evidence_id: source-9
  kind: database
  reference: source:uniprot:Q04777-json
  locator: https://rest.uniprot.org/uniprotkb/Q04777.json — Identification
  accessed_at: '2026-12-16T17:57:06.460434Z'
  support: context_only
  summary: The reviewed alsD product in strain 168 has locus tag BSU36000, proteome
    UP000001570 and a link to PMID 7685336.
  snapshot_sha256: ea83c7efa319fe3e9f7733d963fb4dc6cf81265c581453a84192cd5339381ece
- evidence_id: source-10
  kind: database
  reference: source:uniprot:Q04789-json
  locator: https://rest.uniprot.org/uniprotkb/Q04789.json — Identification
  accessed_at: '2026-12-16T17:57:06.460434Z'
  support: context_only
  summary: The reviewed alsS product in strain 168 has locus tag BSU36010, proteome
    UP000001570 and a link to PMID 7685336. Sequence version 3 is listed at transcript
    evidence level.
  snapshot_sha256: 559a544819d4c3a3dbc35a28a0b6baad1211feba90639e6ccfd59fe06bbb91ed
assessments:
- assessment_id: scope
  area: identity
  topic: Meaning of the recorded term
  outcome: supported
  summary: The positive test is an observed phenotype. The manual and independent
    culture comparison support acetoin as the intended analyte. Other compounds can
    contribute to the signal.
  target_ids:
  - METPO:1005017
  evidence_ids:
  - source-1
  - source-5
- assessment_id: enzymes
  area: graph
  topic: Two catalytic steps
  outcome: supported
  summary: The structural gene assignments and the biochemical account support a pyruvate
    to acetolactate step followed by decarboxylation to acetoin. The endpoint cannot
    establish the route on its own.
  target_ids:
  - METPO:1005017
  evidence_ids:
  - source-6
  - source-7
  - source-5
- assessment_id: reference
  area: grounding
  topic: Strain 168 proteins
  outcome: supported
  summary: The live check matched the strain 168 taxon and the versions of both protein
    entries. The synthase has transcript-level evidence in UniProt. The WN comparisons
    establish different facts about cultures.
  target_ids:
  - METPO:1005017
  evidence_ids:
  - source-9
  - source-10
  - source-3
  - source-5
- assessment_id: color
  area: evidence
  topic: Concentration and specificity
  outcome: supported
  summary: The time course shows that acetoin concentration changes. The modified
    quantitative test and the study of nonexclusive chemical responses qualify the
    color reading.
  target_ids:
  - METPO:1005017
  evidence_ids:
  - source-8
  - source-4
  - source-1
- assessment_id: panel
  area: evidence
  topic: Historical panel
  outcome: supported
  summary: The three laboratory columns each give a positive result for the full K.
    oxytoca panel. The retained source is an extract and gives no direct evidence
    for the enzymes in that panel.
  target_ids:
  - METPO:1005017
  evidence_ids:
  - source-2
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: Verified 17 excerpt occurrences. Of these, 1 used retained publisher text
    extracts. The remainder matched source files or indexed abstracts. The manifest
    covers 10 files, with 8 awaiting receipt verification, 2 locally imported with
    publication pending. Each record has its own event history and a linked source
    revision. The check compared generated pages and search entries with the written
    records.
  target_ids:
  - METPO:1005017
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
findings: []
actions: []
links:
- research/voges_proskauer_test_positive-causal-sources-2026-12-16.json
- research/voges_proskauer_test_positive-causal-research-2026-12-16.md
- history/records/voges_proskauer_test_positive/2026-12-16T175949Z-codex-c62560.yaml
limitations:
- The assay does not determine stereochemistry or prove that a particular pair of
  enzymes operated in an isolate.
- The archived extract of Hansen et al. supports the reported panel frequency. Its
  strain-specific metabolic basis remains open.
tags:
- microbiology
- biochemical-tests
- microbial-phenotype
- primary-evidence
```
