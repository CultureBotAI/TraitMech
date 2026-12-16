# Urease activation, nickel supply and a negative test

- Review: 20261216T231630Z-negative-urease-fission-yeast
- Repository: culturebotai/TraitMech
- Started UTC: 2026-12-16T15:34:35Z
- Finished UTC: 2026-12-16T23:16:30Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The fission yeast comparisons establish two routes to low urease activity. A separate body of evidence describes how insufficient ammonia production can leave a pH indicator without a positive response.

## Scope And Provenance

Complete trait record, all graph nodes and edges, organism examples, protein reference, all excerpts, discussions, history and regenerated pages.

Selection: The review covers the entire record and the limits of the selected experimental system.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1a139dc544de6333b15ed2fe979117b62df4a082.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1007088 | data/traits/other/urease_negative.yaml | maintained | urease negative |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate-strict | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| report-exact-synonyms | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| check-pathway-links | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| apply-pathway-context-links | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| audit-graphs | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| audit-graph-protein-taxa | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| audit-predicate-domains | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| audit-snippets | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| audit-uniprot | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| ground-nodes | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| ground-predicates | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| audit-proposals | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| check-biolink-coverage | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| gen-pages | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| gen-priority-dashboard | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| gen-discussions-data | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| validate-history | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| validate-products | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| audit-writers | passed | True | METPO:1007088 | Repository validation or regeneration completed successfully. |
| qc | passed | True | METPO:1007088 | The full quality check passed at the committed source revision. |
| committed-inputs | passed | True | METPO:1007088 | The inspected public files match the committed contents. |
| derived-products | passed | True | METPO:1007088 | The rendered graphs and their search entries match the traits. Unrelated protein uses, mappings and the ontology lock were preserved. |
| source-integrity | passed | True | METPO:1007088 | The source check verified 9 retained files and 17 excerpt occurrences for this record. |
| candidate-science | passed | True | METPO:1007088 | Checks of graph structure, predicate use, excerpts, grounding, discussion anchors and cross-record identifiers passed. |
| focused-uniprot | passed | True | METPO:1007088 | The live reference check passed for UniProtKB:O00084. |
| live-abstract-attempt-1 | failed | False | METPO:1007088 | 7 unresolved, 6 verified in abstracts, 4 absent from abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-2 | failed | False | METPO:1007088 | 7 unresolved, 6 verified in abstracts, 4 absent from abstracts. The original-source checks are recorded separately. |
| live-abstract-attempt-3 | passed | False | METPO:1007088 | 4 unresolved, 9 verified in abstracts, 4 absent from abstracts. The primary yeast comparisons were read in the indexed abstracts. The color criterion was checked in the Hafezi and Khamar publisher PDF and the ammonia response in the field study’s full text. An abstract check cannot independently test those figures. |

## Scientific And Domain Assessments

### Meaning of an unchanged indicator

identity: supported. Targets: METPO:1007088.

The described medium remains yellow for a negative result. A molecular explanation requires separate evidence about enzyme activity and the sample.

### An accessory requirement

graph: supported. Targets: METPO:1007088.

The ure3 comparison showed complementation with UreF. The ure4 result was different. The abstract supports failed activation as one cause of the negative yeast phenotype.

### Nickel delivery

evidence: supported. Targets: METPO:1007088.

Under the reported conditions a yeast mutant with impaired nickel uptake showed background urease activity and could not catabolize urea. These endpoints are distinct from a direct color measurement.

### From urease activity to the test score

graph: supported. Targets: METPO:1007088.

Hydrolysis yields ammonia. An insufficient rise in pH can prevent the positive phenol red response. The indicator studies support the readout and do not specify how the yeast mutants were tested.

### Matching the enzyme across naming systems

grounding: supported. Targets: METPO:1007088.

The primary enzyme and gene studies agree with the reviewed urease entry. NCBI uses ure2 and lists ure1 as an alias. SPAC1952.11c and the complete 835-residue match link the entries independently of the names.

### Source coverage and record history

provenance: supported. Targets: METPO:1007088.

All 17 excerpt occurrences matched the retained sources. The manifest covers 9 files, with 6 awaiting receipt verification, 3 locally imported with publication pending. Each record has its own event history and a linked source revision. The check compared generated pages and search entries with the written records.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| source-1 | doi:10.1139/m96-021; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, enzyme identity | supports | The authors recovered an intracellular urease from Schizosaccharomyces pombe. They measured activity with urea as substrate. |
| source-2 | doi:10.1007/s002940050273; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, gene identification | supports | The study links the gene called ure1+ in this paper to the biochemically identified yeast enzyme. |
| source-3 | doi:10.1007/s00438-002-0769-z; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, functional test | supports | The authors used urease-negative fission yeast mutants to test accessory function. |
| source-4 | source:ncbi:gene-2542563-esummary; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — Gene summary and aliases | context_only | NCBI uses ure2 and lists ure1 as an alias for the nickel-dependent urease at SPOM_SPAC1952.11C. |
| source-5 | source:ncbi:refseq-NP_594813.1-genpept; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — CDS feature | context_only | The record links ure2 to GeneID 2542563, SPAC1952.11c at PomBase and O00084 at UniProt. |
| source-6 | source:uniprot:O00084-json; https://rest.uniprot.org/uniprotkb/O00084.json — Entry 168, sequence version 1 | context_only | The reviewed strain 972 entry assigns urease activity and family IPR008221 to O00084. It cites both the 1997 identification and the 1996 enzyme study. |
| source-7 | doi:10.1074/jbc.m001978200; https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, uptake and activity | supports | The nic1-1 comparison links impaired nickel uptake in the reported ionic environment to background urease activity. |
| source-8 | doi:10.5812/chbs-160199; https://brieflands.com/journals/chbs/articles/160199.pdf — Pages 3 to 5, oxidase | supports | The review describes a cytochrome oxidase test. Its dry paper interpretation distinguishes a prompt positive result, a delayed reaction and a negative score. The two regions in Figure 3 differ in color. The caption does not label their order. |
| source-9 | doi:10.1111/1751-7915.13630; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7533345/fullTextXML — Results and Figure 1B–C caption | supports | The field assay measures an ammonia-dependent pH increase using phenol red. In this format the authors expect a yellow indicator when enzyme is absent or inhibited. A positive signal is red. |

## Limits And Additional Notes

- The yeast abstracts do not report a phenol red endpoint for each mutant. The link from activity to color combines separate studies.
- The field detector and the assay with indicator in the medium use different physical arrangements. They share pH-dependent chemistry.
- The reference protein belongs to strain 972. Neither a shared strain ancestry nor identical genotypes are inferred for the accessory and uptake mutants.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261216T231630Z-negative-urease-fission-yeast
kind: record
repository: culturebotai/TraitMech
title: Urease activation, nickel supply and a negative test
started_at: '2026-12-16T15:34:35Z'
finished_at: '2026-12-16T23:16:30Z'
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
summary: The fission yeast comparisons establish two routes to low urease activity.
  A separate body of evidence describes how insufficient ammonia production can leave
  a pH indicator without a positive response.
source:
  git_revision: 1a139dc544de6333b15ed2fe979117b62df4a082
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
    sha256: 2b46d0daf923f2362bad8ba42c0c49d5a6168a05c8d2b3ab8a0a5c1a064b9210
    role: context
  - path: app/dashboard/priority.json
    sha256: f5cb6d1f99523a0daa2a71b29a55afeb28e651e2050df0a1103ad940c01f8128
    role: context
  - path: app/discussions/data.js
    sha256: d9b72bf668fca1056fd357015054c285bd6225fb8254aba2be5973cf3e3a403b
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: data/traits/other/catalase_negative.yaml
    sha256: f212950be7fc8d46fc446211685ebeea68d2c08033fc8d3c36cd0f48f814f08f
    role: context
  - path: data/traits/other/catalase_test.yaml
    sha256: 02e962b7d2cf855b704f97a47650032980411de72f1669fb3a450c1e192e42b6
    role: context
  - path: data/traits/other/indole_test.yaml
    sha256: 6e56546ef0ce7545e497ab2511d2d7213f0269a75fd68467e778ab25cb36a411
    role: context
  - path: data/traits/other/indole_test_negative.yaml
    sha256: 486a8710e4c20c4bbd38ae5ef90a5680dd7abc8041daed7df1265eb9519f7c8c
    role: context
  - path: data/traits/other/indole_test_positive.yaml
    sha256: 70f181fad72562223f9222c3a3f5a1aa53dbab572a3a77140ded94d16c378c53
    role: context
  - path: data/traits/other/oxidase_negative.yaml
    sha256: e912c9b40f7a026ee05d48a9bf5af4dcbb8d06438607356f427c9eed8a873e5a
    role: context
  - path: data/traits/other/oxidase_test.yaml
    sha256: aa5fa3be2e3d48577228b2b687058200201dc2ac6933c98e2dc6b59cd0a82904
    role: context
  - path: data/traits/other/urease_negative.yaml
    sha256: a234038d5a22c596d0c800c3c89dded9bf2f709592175b8fd15ddae1d61aa19e
    role: target
  - path: data/traits/other/urease_test.yaml
    sha256: 806a40571ddc9ee101f66c686a6e068e88890f7d39d13b3cf2296b412cf68013
    role: context
  - path: data/traits/physiology/catalase_activity.yaml
    sha256: 45f025725b208d1d205b01c8f208fd68ad70a78a2f0063a7d07eae4c31dd5e26
    role: context
  - path: data/traits/physiology/oxidase_activity.yaml
    sha256: 9598fe35daf6c8c78e5415d06328608ae249e41cde3342c83e3d3ef94165558e
    role: context
  - path: data/traits/physiology/urease_activity.yaml
    sha256: c786fd148b1973fd46ecc5ceaee4daa4e1de5ad9c3f5b90b9294b89f227d90a1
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
  - path: history/records/catalase_negative/2026-09-11T101404Z-codex-accab4.yaml
    sha256: c17d1991108d639b9e47036c014955a2a7b04b24112e600ccef28198d219809a
    role: context
  - path: history/records/catalase_negative/2026-09-11T140321Z-codex-ab44d4.yaml
    sha256: 0f24b6c5fcaa59df1a22102921d7f72a0e9ff8020fe015e7cd9859f1e95e87be
    role: context
  - path: history/records/catalase_test/2026-09-11T140320Z-codex-2fc598.yaml
    sha256: 6b1c1ce6d7665cfd70707ed2ef4fe65575efe71c7dd00f892df6613665a6fd7b
    role: context
  - path: history/records/indole_test/2026-09-12T213759Z-codex-ab5873.yaml
    sha256: 969a39928d0903898e5b79af085d6572e19da70901ff64931aae86da16bac322
    role: context
  - path: history/records/indole_test/2026-09-12T215037Z-codex-4ebf21.yaml
    sha256: 9eeccb2612d5bec1def70e0487972316534ceb410dd85433f633f5631374d39b
    role: context
  - path: history/records/indole_test_negative/2026-09-12T174050Z-codex-482d2a.yaml
    sha256: df36b432ee563cc7078f9bec48196fdbe35d303a3e69ba926201230c13cd83bf
    role: context
  - path: history/records/indole_test_negative/2026-09-12T175210Z-codex-9ed938.yaml
    sha256: 21044fcb147abbd1da2f856575bb6724e1e1cf5ffcb8b114285f074f923ae7aa
    role: context
  - path: history/records/indole_test_negative/2026-09-12T180145Z-codex-3269cb.yaml
    sha256: 9bb5d1d0b0fa6dbd3b3b3be7a85daf14e39a6d313bb5917c1fca4c9fa6886029
    role: context
  - path: history/records/indole_test_negative/2026-09-12T180940Z-codex-16cf5e.yaml
    sha256: ee1b456693813b4653cceda149722184240e55bd5a1edce7ea4a58dcf76ec6e2
    role: context
  - path: history/records/indole_test_negative/2026-09-12T181906Z-codex-718a83.yaml
    sha256: bf7570cde22a2b5e3cbbb8701ce0f5656b84aee2c04792193046f5164f26a97b
    role: context
  - path: history/records/indole_test_negative/2026-09-12T213759Z-codex-601289.yaml
    sha256: d378ddb65e8a2f18239022c9b13c9e8794bb242b777fcc69330cf57380b05fe7
    role: context
  - path: history/records/oxidase_negative/2026-09-11T151706Z-codex-1e66ac.yaml
    sha256: 2ba6f5553c7a444f7eca5788cd92519027cef66f1cf866b03283c79a066b1d80
    role: context
  - path: history/records/oxidase_test/2026-09-11T143323Z-codex-8dd6be.yaml
    sha256: 3dca9aabcf72f84651fc6b5366f1827dd1568dc4011b0a2f9179b7abc708af85
    role: context
  - path: history/records/urease_negative/2026-09-11T154141Z-codex-250ecc.yaml
    sha256: a45a4123acf7fe3a74fe1f29faf83c7664d5e01b2bcf15c9546b5c2da6113e9f
    role: context
  - path: history/records/urease_negative/2026-12-16T214720Z-codex-68d032.yaml
    sha256: 5fb698baea37107b1c5e240567532208b9baa35c1731c2a97cdf5375ecbcc8e6
    role: context
  - path: history/records/urease_test/2026-09-11T145420Z-codex-40b6b8.yaml
    sha256: 8199d2517c1048bff9564e2c719bd502de021f1fc2b25a5acad741fba1f0fa7e
    role: context
  - path: mappings/node_grounding.tsv
    sha256: e2b48caefa7849adf146283f3978c557eb8d1c3a42c2b05688f6a1ab219f3baf
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: 991dd08757f6fe2820075acec1733e4d260716709b0050372d96d08a3d5afe4e
    role: context
  - path: pages/category/physiology.html
    sha256: d64555c4d18bfbe0b045de1679f56e00c7558400a27175e583cd65c0bc3ad754
    role: context
  - path: pages/data/traits.json
    sha256: a83d69200ff35148b8397be1b882861be19e72d80229ba2ff98ea8381c137a9d
    role: context
  - path: pages/traits/other/urease_negative.html
    sha256: 9ac4e362c9beff4631dfa0c33052e96f869a8ed26e82e2625ef223b9b028565d
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 08c94cde6f1b17d43d8775791f56a1a37cdb05a42fb28feaddf9e286db639ecc
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 1943dcca4d683aca3262a7d10fdfc8b662f9dad381741786a4b5cadae94e4969
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 54702871dee8db6d7bbefb885136028f06eac34b3098f1a765029b2ae5c2afb8
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 052195589e6ee948ca4b99dfb83ecc891bd04c3aabf9351f650e6f9fdc90c387
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 5b68230bb53fc8a221446220f9b8070a0c816ba5aaf69f97bcd274748b18a76f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 6f4dec928f80d18c256f02c365f832eda38a38642c69258321820fdb102a6529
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
    sha256: 05d1873a0eece97a307170df691dcf54d1adc276f0ffdfed508e11ed20878c4e
    role: context
  - path: research/indole_test_positive-causal-research-2026-12-13.md
    sha256: d89a52f48949611dcca125fb61af663f1d2de6985d548b8cbd8d68bd3152f009
    role: context
  - path: research/indole_test_positive-causal-sources-2026-12-13.json
    sha256: 6e0eb3fdb4847e26daee70480e8989d5607ecdbbf083906d08996b556127b35b
    role: context
  - path: research/traits/physiology/catalase_activity-deep-research-falcon.md
    sha256: fa1f4637a3058972cadc7d6450a6721fef0f9afe184e99f5694feac96516f3ed
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: research/traits/physiology/oxidase_activity-deep-research-falcon.md
    sha256: abde5ccb0056197c952d77c72069d4aaea4bc9aae1aa1f9e6b219be8e9fc103b
    role: context
  - path: research/traits/physiology/urease_activity-deep-research-falcon.md
    sha256: b8086c28e2142144e4caf87dedf036396f470ddf8555ec8bb32d0c8ab53c3c93
    role: context
  - path: research/urease_negative-causal-research-2026-12-16.md
    sha256: cb3ea61595ad9e4d7241d9969984a6e17c3b185fef726a7989054fe517dd3f7d
    role: context
  - path: research/urease_negative-causal-sources-2026-12-16.json
    sha256: 1117790d77f18a4c0601010ab5ad71fe9156ee6e8530e513b856ea105f5a3267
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
  - path: scripts/add_indole_test_negative_trait.py
    sha256: ab66ebb8f28e4728267e44318fc583287b18bbaefb8631aaa5fe86ae6c7253a5
    role: context
  - path: scripts/add_indole_test_trait.py
    sha256: 3c94e3d1c0b7d08481518c2abddcf419b6fdc3b44bb9d34956da6b64c20deb7b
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
  - path: scripts/enrich_catalase_negative_trait.py
    sha256: 0d37b8473dbc95bd942697e403ae67491850765b2a92987ca46ea42eb1941929
    role: context
  - path: scripts/enrich_catalase_test_trait.py
    sha256: 3f419b1688b1f22b4de29fc2001cd5070e9dcf44e5a59955b4aaff9709d44acf
    role: context
  - path: scripts/enrich_oxidase_negative_trait.py
    sha256: f90bee7c4090c2efa0f1e5f3773a308e289784fd5ad7626b26cec41d314629e0
    role: context
  - path: scripts/enrich_oxidase_test_trait.py
    sha256: 99f759e7c6a7a6c1f07c646c8e68a984a32f7c0c94ab9ed8a8510cf4a4836496
    role: context
  - path: scripts/enrich_urease_negative_trait.py
    sha256: d9d9f6434a778b602b3db7a3f11031aeb87a2a1bd3569877070e939813edb108
    role: context
  - path: scripts/enrich_urease_test_trait.py
    sha256: d9b8692879bf01914e178e01868ff39c7ac7d48293a11010f10cd2cea7372db2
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
  path: data/traits/other/urease_negative.yaml
  target_id: METPO:1007088
  label: urease negative
  ownership_note: Assess the evidence for a negative urease readout. Distinguish weak
    signal and classification from absence of an enzyme, and bound any mechanism to
    the organism studied.
scope:
  description: Complete trait record, all graph nodes and edges, organism examples,
    protein reference, all excerpts, discussions, history and regenerated pages.
  selection: The review covers the entire record and the limits of the selected experimental
    system.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1007088
  exclusions:
  - target: data/traits/physiology/spore_germination.yaml
    reason: Protected record outside this review.
  - target: Additional experiments and broader claims
    reason: The studies do not establish universal assay thresholds, the molecular
      cause of every negative test or a correspondence between all historical yeast
      mutant numbers and current gene names.
checks:
- check_id: validate-strict
  name: validate-strict
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report-exact-synonyms
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check-pathway-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply-pathway-context-links
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit-graphs
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit-graph-protein-taxa
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit-predicate-domains
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit-snippets
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit-uniprot
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground-nodes
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground-predicates
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit-proposals
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check-biolink-coverage
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen-pages
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen-priority-dashboard
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen-discussions-data
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate-history
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-products
  name: validate-products
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just validate-products
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit-writers
  status: passed
  required: true
  summary: Repository validation or regeneration completed successfully.
  target_ids:
  - METPO:1007088
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: The full quality check passed at the committed source revision.
  target_ids:
  - METPO:1007088
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed-inputs
  status: passed
  required: true
  summary: The inspected public files match the committed contents.
  target_ids:
  - METPO:1007088
  command: uv run --offline python .temp/causal-20261210/inspect_biochemistry_final_v1.py
    biochemistry v2 inspect --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: derived-products
  name: derived-products
  status: passed
  required: true
  summary: The rendered graphs and their search entries match the traits. Unrelated
    protein uses, mappings and the ontology lock were preserved.
  target_ids:
  - METPO:1007088
  command: uv run --offline python .temp/causal-20261210/verify_biochemistry_products_v1.py
    biochemistry v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-integrity
  name: source-integrity
  status: passed
  required: true
  summary: The source check verified 9 retained files and 17 excerpt occurrences for
    this record.
  target_ids:
  - METPO:1007088
  command: uv run --offline python .temp/causal-20261210/verify_biochemistry_cofactors_sources_v1.py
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
  - METPO:1007088
  command: uv run --offline python .temp/causal-20261210/check_biochemistry_candidates_v1.py
    biochemistry check v2 --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-uniprot
  name: focused-uniprot
  status: passed
  required: true
  summary: The live reference check passed for UniProtKB:O00084.
  target_ids:
  - METPO:1007088
  command: uv run --offline python scripts/audit_uniprot_grounding.py --traits-dir
    .temp/causal-20261210/urneg-canary --out .temp/causal-20261210/urneg-canary-uniprot.tsv
    --accession O00084
  exit_code: 0
  expected_exit_code: 0
- check_id: live-abstract-attempt-1
  name: live-abstract-attempt-1
  status: failed
  required: false
  summary: 7 unresolved, 6 verified in abstracts, 4 absent from abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - METPO:1007088
  command: just verify-snippets --record .temp/causal-20261210/urneg-record-draft.yaml
    --out .temp/causal-20261210/urneg-live-snippets.tsv --delay 70
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-2
  name: live-abstract-attempt-2
  status: failed
  required: false
  summary: 7 unresolved, 6 verified in abstracts, 4 absent from abstracts. The original-source
    checks are recorded separately.
  target_ids:
  - METPO:1007088
  command: just verify-snippets --record .temp/causal-20261210/urneg-record-draft.yaml
    --out .temp/causal-20261210/urneg-live-snippets-v2.tsv --delay 110
  exit_code: 2
  expected_exit_code: 0
- check_id: live-abstract-attempt-3
  name: live-abstract-attempt-3
  status: passed
  required: false
  summary: 4 unresolved, 9 verified in abstracts, 4 absent from abstracts. The primary
    yeast comparisons were read in the indexed abstracts. The color criterion was
    checked in the Hafezi and Khamar publisher PDF and the ammonia response in the
    field study’s full text. An abstract check cannot independently test those figures.
  target_ids:
  - METPO:1007088
  command: just verify-snippets --record .temp/causal-20261210/urneg-record-draft.yaml
    --out .temp/causal-20261210/urneg-live-snippets-v3.tsv --delay 145
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: source-1
  kind: primary_source
  reference: doi:10.1139/m96-021
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, enzyme
    identity
  accessed_at: '2026-12-16T21:41:33.294001Z'
  support: supports
  summary: The authors recovered an intracellular urease from Schizosaccharomyces
    pombe. They measured activity with urea as substrate.
  snapshot_sha256: c37153d2ddc9eac6523fcc797d58bedfb0de02557607eaa289297d819f833ffe
- evidence_id: source-2
  kind: primary_source
  reference: doi:10.1007/s002940050273
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, gene
    identification
  accessed_at: '2026-12-16T21:41:33.294001Z'
  support: supports
  summary: The study links the gene called ure1+ in this paper to the biochemically
    identified yeast enzyme.
  snapshot_sha256: d485b32290d2c882a1adc832b247cb5db72be7a4ec38806b4de1f48ceacda8d1
- evidence_id: source-3
  kind: primary_source
  reference: doi:10.1007/s00438-002-0769-z
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, functional
    test
  accessed_at: '2026-12-16T21:41:33.294001Z'
  support: supports
  summary: The authors used urease-negative fission yeast mutants to test accessory
    function.
  snapshot_sha256: 97a1375a74e997a18a538a50b1a6e5e8b16bf79b54ded1e02ca65d98550ad98f
- evidence_id: source-4
  kind: database
  reference: source:ncbi:gene-2542563-esummary
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi — Gene summary
    and aliases
  accessed_at: '2026-12-16T21:41:33.294001Z'
  support: context_only
  summary: NCBI uses ure2 and lists ure1 as an alias for the nickel-dependent urease
    at SPOM_SPAC1952.11C.
  snapshot_sha256: b05b3a395307e01c8fa63ddbcc3d49fe03cc5d754cb673e816fd5a04b8ac132d
- evidence_id: source-5
  kind: database
  reference: source:ncbi:refseq-NP_594813.1-genpept
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi — CDS feature
  accessed_at: '2026-12-16T21:41:33.294001Z'
  support: context_only
  summary: The record links ure2 to GeneID 2542563, SPAC1952.11c at PomBase and O00084
    at UniProt.
  snapshot_sha256: 41bb7a0db59e0bc999d4b58b6bb5e4e5830aa1c4f24afb5f8891f807b0b24f4e
- evidence_id: source-6
  kind: database
  reference: source:uniprot:O00084-json
  locator: https://rest.uniprot.org/uniprotkb/O00084.json — Entry 168, sequence version
    1
  accessed_at: '2026-12-16T21:41:33.294001Z'
  support: context_only
  summary: The reviewed strain 972 entry assigns urease activity and family IPR008221
    to O00084. It cites both the 1997 identification and the 1996 enzyme study.
  snapshot_sha256: aa8d826f1c9ae1ccdcdcea3ee2f34c141885f06f0e2f996d5fa180120a088812
- evidence_id: source-7
  kind: primary_source
  reference: doi:10.1074/jbc.m001978200
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search — Abstract, uptake
    and activity
  accessed_at: '2026-12-16T21:41:33.294001Z'
  support: supports
  summary: The nic1-1 comparison links impaired nickel uptake in the reported ionic
    environment to background urease activity.
  snapshot_sha256: 0e0f78b1c2eda45f6ced6dba507fadfed207b0f94ace602ef3178ce109280baa
- evidence_id: source-8
  kind: authority
  reference: doi:10.5812/chbs-160199
  locator: https://brieflands.com/journals/chbs/articles/160199.pdf — Pages 3 to 5,
    oxidase
  accessed_at: '2026-12-16T21:41:33.294001Z'
  support: supports
  summary: The review describes a cytochrome oxidase test. Its dry paper interpretation
    distinguishes a prompt positive result, a delayed reaction and a negative score.
    The two regions in Figure 3 differ in color. The caption does not label their
    order.
  snapshot_sha256: 317a1815f5ab54edbdaecc71ca92b991feea92d7276a70175f91fc9d33f1361c
- evidence_id: source-9
  kind: primary_source
  reference: doi:10.1111/1751-7915.13630
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7533345/fullTextXML
    — Results and Figure 1B–C caption
  accessed_at: '2026-12-16T21:41:33.294001Z'
  support: supports
  summary: The field assay measures an ammonia-dependent pH increase using phenol
    red. In this format the authors expect a yellow indicator when enzyme is absent
    or inhibited. A positive signal is red.
  snapshot_sha256: dfe9a8484e64ec65834128894b0089ab8c669d92106765f3a3d5406811271627
assessments:
- assessment_id: definition
  area: identity
  topic: Meaning of an unchanged indicator
  outcome: supported
  summary: The described medium remains yellow for a negative result. A molecular
    explanation requires separate evidence about enzyme activity and the sample.
  target_ids:
  - METPO:1007088
  evidence_ids:
  - source-8
  - source-9
- assessment_id: activation
  area: graph
  topic: An accessory requirement
  outcome: supported
  summary: The ure3 comparison showed complementation with UreF. The ure4 result was
    different. The abstract supports failed activation as one cause of the negative
    yeast phenotype.
  target_ids:
  - METPO:1007088
  evidence_ids:
  - source-3
- assessment_id: supply
  area: evidence
  topic: Nickel delivery
  outcome: supported
  summary: Under the reported conditions a yeast mutant with impaired nickel uptake
    showed background urease activity and could not catabolize urea. These endpoints
    are distinct from a direct color measurement.
  target_ids:
  - METPO:1007088
  evidence_ids:
  - source-7
- assessment_id: indicator
  area: graph
  topic: From urease activity to the test score
  outcome: supported
  summary: Hydrolysis yields ammonia. An insufficient rise in pH can prevent the positive
    phenol red response. The indicator studies support the readout and do not specify
    how the yeast mutants were tested.
  target_ids:
  - METPO:1007088
  evidence_ids:
  - source-9
  - source-8
- assessment_id: reference
  area: grounding
  topic: Matching the enzyme across naming systems
  outcome: supported
  summary: The primary enzyme and gene studies agree with the reviewed urease entry.
    NCBI uses ure2 and lists ure1 as an alias. SPAC1952.11c and the complete 835-residue
    match link the entries independently of the names.
  target_ids:
  - METPO:1007088
  evidence_ids:
  - source-1
  - source-2
  - source-4
  - source-5
  - source-6
- assessment_id: provenance
  area: provenance
  topic: Source coverage and record history
  outcome: supported
  summary: All 17 excerpt occurrences matched the retained sources. The manifest covers
    9 files, with 6 awaiting receipt verification, 3 locally imported with publication
    pending. Each record has its own event history and a linked source revision. The
    check compared generated pages and search entries with the written records.
  target_ids:
  - METPO:1007088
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
findings: []
actions: []
links:
- research/urease_negative-causal-sources-2026-12-16.json
- research/urease_negative-causal-research-2026-12-16.md
- history/records/urease_negative/2026-12-16T214720Z-codex-68d032.yaml
limitations:
- The yeast abstracts do not report a phenol red endpoint for each mutant. The link
  from activity to color combines separate studies.
- The field detector and the assay with indicator in the medium use different physical
  arrangements. They share pH-dependent chemistry.
- The reference protein belongs to strain 972. Neither a shared strain ancestry nor
  identical genotypes are inferred for the accessory and uptake mutants.
tags:
- microbiology
- microbial-assays
- urease_negative
- primary-evidence
```
