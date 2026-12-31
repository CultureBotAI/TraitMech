# Which organism supplied SSAP for the cystinyl reporter assay?

- Review: 20261227T183405Z-ssap-source-taxon
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T18:25:36Z
- Finished UTC: 2026-12-27T18:34:05Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The 2004 report identifies TH-2 as a natural source of the aminopeptidase. In 2006 the authors measured activity of purified recombinant SSAP on a cystinyl reporter. The species qualifies as a biochemical example. The archived protein entry still fails the graph requirement.

## Scope And Provenance

Verify the SSAP source, the distinction between native secretion and recombinant activity, and the effect of the new example on protein eligibility.

Selection: The earlier review established wild-type turnover but left the source species outside the canonical examples. The two studies allow a qualified attribution.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ebd7eaffb9390c2107c24ad222062552792f28ab.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000147 | data/traits/physiology/cystine_arylamidase_activity.yaml | maintained | cystine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000147 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000147 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000147 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000147 | The UniProt audit reported no findings for 638 uses. |
| ground nodes | passed | True | traitmech:000147 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000147 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000147 | The open discussion distinguishes the species producing the enzyme from the protein reference required for the graph. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000147 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000147 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000147 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000147 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000147 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000147 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000147 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000147 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000147 | All 977 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000147 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000147 | The trial passed. The validator rejected a missing source reference and an invalid support value. |
| source check | passed | True | traitmech:000147 | The four checked excerpts match their cited representations. The activity evidence concerns wild-type recombinant SSAP. Taxon matching increased from zero to one in the isolated candidate check, which still reported a missing proteome. |
| rendered | passed | True | traitmech:000147 | All three examples and the limits of the TH-2 assignment appear on the trait page. The other 1,129 records are unchanged. |
| taxonomy | passed | True | traitmech:000147 | All 977 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000147 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000147 | All 135 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000147 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000147 | Both versions give the same 20 recommendations for pH and salinity traits. Only the example count on the cystine arylamidase row changed. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### What does the new example establish?

identity: supported. Targets: traitmech:000147.

TH-2 supplies an enzyme that can hydrolyze a cystine arylamide. The biochemical example stays within that reaction. The definition also covers other arylamides.

### Which material was assayed?

evidence: supported. Targets: traitmech:000147.

The native secretion report supports the source assignment. The 2006 wild-type result comes from purified recombinant enzyme. The expression host and TH-2 are distinct organisms. The study supplies no whole-cell diagnostic result for either.

### How specific is the attribution?

grounding: supported. Targets: traitmech:000147.

The article and protein reference agree on TH-2. The ontology verifies the species. The example leaves the strain name in the note and makes no claim about every member of the species.

### How many studies support this interpretation?

provenance: supported. Targets: traitmech:000147.

The 2004 report identifies the source of the enzyme. The 2006 abstract and derived text are two representations of the same study. Only the derived text here gives the wild-type table results.

### Does the taxon match resolve the protein issue?

graph: concern. Targets: traitmech:000147.

The same candidate now matches a cited species. The audit still rejects an unreviewed entry without proteome membership or a qualifying experimental structure. The predicted chain boundary cannot identify the assayed protein ends.

### Can the biochemical measurement identify the diagnostic enzyme?

completeness: supported. Targets: traitmech:000147.

A nitroanilide measurement leaves open which protein hydrolyzes the diagnostic naphthylamide in an intact isolate. Product release also leaves the number of cleaved arms open.

## Findings

### protein-and-reporter-gap: The species match leaves the SSAP protein requirement open

major / open / confirmed; issue key: cystine-arylamidase-exact-protein-and-reporter-gap.

The enzyme and the new biochemical example agree on the source taxon. The archived Q75V72 entry lacks both a proteome and an eligible experimental structure link. The record also leaves the enzyme behind the diagnostic result unresolved.

## Recommended Actions And Acceptance Checks

### resolve-protein-and-reporter

Verify a qualifying reference for the exact assayed enzyme and limit the graph to the demonstrated reporter reaction. Evaluate diagnostic equivalence separately.

- Verify an exact assayed protein with an active reviewed reference, a live-verifiable proteome, or the current linked experimental-structure route. Do not substitute an ortholog or predicted model.
- Inspect primary construct and substrate details, distinguish cystine from reduced cysteine, and retain WT versus mutant and assay-pH boundaries.
- Model only supported reporter cleavage and products. Do not infer full bis-amide cleavage, exact API equivalence, diagnostic isolate gene identity or native growth effects without evidence.
- Use the guarded writer, per-record and repository history, maintained product generation and full QC, followed by a new linked scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/cystine_arylamidase_activity.yaml; Third example, evidence and open graph discussion | supports | The new example names the source species and states which material the activity measurement used. The graph remains open. |
| secretion | DOI:10.1016/j.bbrc.2004.03.082; 2004 indexed abstract, opening sentence and comparison with S. griseus | supports | TH-2 secreted SSAP. The authors distinguish a related aminopeptidase in a different species. This abstract supplies no cystinyl reporter measurement. |
| strain | DOI:10.1128/AEM.01460-06; 2006 indexed abstract, first sentence and variant comparison | supports | The authors attribute SSAP to TH-2. Their abstract highlights variants. It does not quantify the wild-type rate. |
| preparation | DOI:10.1128/AEM.01460-06; Publisher-derived text, introduction, preparation paragraph and reference 1 | supports | The authors connect SSAP with the earlier study and describe purification of the recombinant wild-type enzyme produced in E. coli. |
| activity | DOI:10.1128/AEM.01460-06; Publisher-derived text, substrate comparison and wild-type entries in Tables 2 and 3 | supports | The enzyme hydrolyzed cystinyl-pNA. The activity belongs to a purified preparation. The table has a separate entry for the variant. |
| reference | https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3A%22Streptomyces%20septatus%22%29%20AND%20%28protein_name%3Aaminopeptidase%29&amp;format=json&amp;size=25; Q75V72, version 46, sequence 1, reference comments and feature evidence | supports | The strain comment belongs to the nucleotide sequence citation. SignalP supplies the signal and chain features. The unreviewed entry has no PDB or Proteomes link. |
| taxonomy | obo:ncbitaxon/2026-07-12/ncbitaxon.owl; NCBITaxon:156648 and NCBITaxon:1883 | supports | The archived NCBI ontology places Streptomyces septatus at species rank in Streptomyces. The strain designation comes from the articles. |
| inventory | research/cystine_arylamidase_activity-source-sources-2026-12-27.json; Four archived objects, taxon verification and two checks on the same candidate | supports | The additional species matches the candidate taxon. The protein coverage audit still reports the missing proteome in the isolated example. |
| prior | reviews/structured/20261227T134725Z-ssap-cystinyl-reporter/review.yaml; Earlier open issue on protein and reporter identity | supports | The earlier assessment distinguishes the reaction of the purified enzyme from an API ZYM reading. The requirement for an eligible protein example remains open. |

## Limits And Additional Notes

- The 2004 and 2006 abstracts were checked in indexed form. The 2006 tables were checked as publisher-derived text. The original table images and raw measurements were outside the inspection.
- The local protein response represents entry version 46. The current online status was not checked. Predicted processing and an archive identifier do not authenticate the ends of the assayed enzyme.
- The source species is a biochemical example. The activity of intact TH-2 cells in the diagnostic test remains open.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T183405Z-ssap-source-taxon
kind: record
repository: CultureBotAI/TraitMech
title: Which organism supplied SSAP for the cystinyl reporter assay?
started_at: '2026-12-27T18:25:36Z'
finished_at: '2026-12-27T18:34:05Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the source attribution, wild-type observation,
    entry evidence and paired coverage results against the committed record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The 2004 report identifies TH-2 as a natural source of the aminopeptidase.
  In 2006 the authors measured activity of purified recombinant SSAP on a cystinyl
  reporter. The species qualifies as a biochemical example. The archived protein entry
  still fails the graph requirement.
scope:
  description: Verify the SSAP source, the distinction between native secretion and
    recombinant activity, and the effect of the new example on protein eligibility.
  selection: The earlier review established wild-type turnover but left the source
    species outside the canonical examples. The two studies allow a qualified attribution.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000147
  exclusions:
  - target: Other arylamidase records
    reason: Their example notes provide curation context. This review changes only
      the cystine record.
source:
  git_revision: ebd7eaffb9390c2107c24ad222062552792f28ab
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
  - path: .claude/skills/curate-yaml-record/SKILL.md
    sha256: 27f535d3f057d321c8b87c6506f2f35dd2d37fd005bcd5040b3e17269285075b
    role: context
  - path: .claude/skills/curate-yaml-record/references/review-checklist.md
    sha256: da8896328a0fd6cc92f1adf0d8be8980d0ddd41f3172c7936f2c7f119b293ac1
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
  - path: README.md
    sha256: da6646949d0992d9dee5fa24d950ebe6f980ffd7766c6d8d7f6bfca7c16eee32
    role: context
  - path: app/dashboard/priority.html
    sha256: 837a12164f7d4f8294855cdd390e8360e40a7a86af35d3b05b28051ba9687ca6
    role: context
  - path: app/dashboard/priority.json
    sha256: 22244ca9e8200ce7ce88b4b3fe914e8a6a17e91814c99036049369084da9dae9
    role: context
  - path: app/discussions/data.js
    sha256: eacdbbb31265eaa84e32a6e2248ca82f704f2b2428b16a4b017dd31f42cc502f
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/id_label_targets.yaml
    sha256: 57cef8b4d2d56d13abe6d3328d7e45096ab699c53662f48280f297f335f5dd79
    role: context
  - path: conf/pathway_context_links.yaml
    sha256: a2e6c31765f8fffb5a0992d5878de99b4550e76046e01d8e1011f46762145393
    role: context
  - path: conf/pathwaymech_index.json
    sha256: 83e698f179caa0ca058989326d58eda780ea70269990ae5fc91fd2c285cef5b6
    role: context
  - path: conf/pathwaymech_pin.yaml
    sha256: 5a8f6487d9b8e23d881d112cbe58b3c548133f9ca7c9fc80761793860204eb9c
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: conf/record_review.yaml
    sha256: 5adc6244761fb2baf8a059d81f23b0c9b32a33f9426ab84094234c3ec417269d
    role: context
  - path: dashboard/index.html
    sha256: ecb69610c92eecfb3943dc4d1b10b689759761cedc70c4adc143f6a98fb1494d
    role: context
  - path: data/traits/physiology/alanine_arylamidase_activity.yaml
    sha256: ec8cbc50c765f3e6c3cca346040c515b4d614f468b13aef6a128e52a2cf25308
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 84e7a2ddb65be05defc929a99db27b307c7abf8b9312ee7a0fd75d391dfd821a
    role: target
  - path: data/traits/physiology/leucine_arylamidase_activity.yaml
    sha256: 4a82f3184d4f7d0ba7963216a0b5dbec7753a9c827686d56f2dac535600ff1f8
    role: context
  - path: data/traits/physiology/pyrrolidonyl_arylamidase_activity.yaml
    sha256: 38e8b96fe5202e27966e7dbc4ace8f710cd1ed06cf7dbab27f064a2f20733f34
    role: context
  - path: data/traits/physiology/valine_arylamidase_activity.yaml
    sha256: 285a67a225912d9e5856a459e1717fad69b104bce2f43e4a6e1c674c43305506
    role: context
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
    role: context
  - path: docs/PATHWAY_LINKS.md
    sha256: d9c04a9a7b0de990d6cc71fae65206a19758968082201246bcd5dbf6c388383e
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
  - path: history/records/cystine_arylamidase_activity/2026-09-11T192027Z-codex-d3c55e.yaml
    sha256: 01001bd758dbef51c6afb1c6bfe81c3ca239a1e60c5018251b285c591daa6aba
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-13T095452Z-codex-08e924.yaml
    sha256: dd64b864f85bc94ba76df1415be1c758a28f5748ba1b5c2b029ff09a804f342d
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-26T114146Z-codex-f0c68d.yaml
    sha256: bc26aee15bcdcba8330b76f5b91b2c9d621582c4dcc1f0a936d9b7046b185438
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-26T175944Z-codex-cf76aa.yaml
    sha256: 2792ba80a1f9506058d74df3c8c83bd9ad0e2e3c3189e58a4015d275ddda886f
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-26T213922Z-codex-6bd626.yaml
    sha256: 1b9c3dd81b95b2b9cdbff38a719c4e9d22aad517db0a3aacc71325e0ba95c2bd
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-27T134044Z-codex-ae2917.yaml
    sha256: eb2d89f33aa156a0296c87177f84b844131fc42bb896fb26317f686304a32180
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-27T182744Z-codex-264799.yaml
    sha256: 71331d753cf93e4f494643f387c78b7fdd2453f94725e0dc129143b52d5d544e
    role: context
  - path: justfile
    sha256: 99a10e70a4bba1df23f82ac691d91db69cb5ff6d72c256d777745a14952fa4b2
    role: context
  - path: mappings/node_grounding.tsv
    sha256: 33dc62692b2680d6efc37c806e191dcf9af27fbcb421a51aa8dc76ae4c46e347
    role: context
  - path: mappings/predicate_grounding.tsv
    sha256: 8e28c19e93aca3dc164a3befbe2612b289241de457c59f499e65936c03b7ce52
    role: context
  - path: pages/browse.html
    sha256: cd24c67d87163b90ca09b56d38d98cae8431a99743420e0d195fca621a0e87f0
    role: context
  - path: pages/category/ecology.html
    sha256: a08e25c56dc2b6610f79188230cb19e8522ab8c579f1f340813a5ae3811de826
    role: context
  - path: pages/category/environment.html
    sha256: c7f255517fbaa6e9f57c5bfe07a87d195e995c1247f0c6888c8fc587037fb5f3
    role: context
  - path: pages/category/genomics.html
    sha256: 41da65162139b975ad382204a84344e2ae25b38bdfde70dd0c1c29b94877127a
    role: context
  - path: pages/category/metabolism.html
    sha256: a217575c54f3da26b5a4d45fb5afdd2278b53e4a22c9edbb04c967bc6752addf
    role: context
  - path: pages/category/morphology.html
    sha256: ef308bb3f29fdaf51be3d6c0ca34e2a06876d4466a2cb231dd6630dfd342bca7
    role: context
  - path: pages/category/observation.html
    sha256: bbc0c6e7ac5bf2ad9e49cca9b53e26284464dcab6a153964dbdbe8f4b7bfd558
    role: context
  - path: pages/category/other.html
    sha256: 8659353efd63f390092857f31af4c9b557c90ff19250dceec1534045eac611ff
    role: context
  - path: pages/category/physiology.html
    sha256: 163e9d7b28b83c60b31dfd1917ff1e7f6593e62d3a1e12c90e4e07bcba9c29b0
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 39fb72c31e605c098dcb9501559855cc43fb0183af53b3e748f707573644a4c3
    role: context
  - path: pages/category/upper.html
    sha256: 5ee4f5c244d6e69e252cb461da1c3a20abf0179a2d47bc7317cc804cf7451c61
    role: context
  - path: pages/data/traits.json
    sha256: f14f2758a9f021f586e18d7d20e0fcc8753490ed8947d58871837d5798e95088
    role: context
  - path: pages/graph.html
    sha256: 83d59e9749136a450e04024d29d65c5f7f3f0a023d2e44022d092dd10cdd373d
    role: context
  - path: pages/index.html
    sha256: 2ca27adbe50537fbc0603a25db37a09a9798198d400fa267843f96f7b3a5043a
    role: context
  - path: pages/map.html
    sha256: 5025ec369a395d4c7012612748f887dc1c0546353fd1e3323c154232acd89844
    role: context
  - path: pages/sequence-map.html
    sha256: 5f7d2b0aa3486bd660fe00bc3d0e459a7cfa892880900ec6a563d86f14e045e7
    role: context
  - path: pages/traits/physiology/cystine_arylamidase_activity.html
    sha256: 737204c2a84697566f8e991e6005d8cc4274876afddbed6f18675f9b6e7ab19c
    role: context
  - path: pages/umap.html
    sha256: 7cb30ef632b5e33c9b7419bf28b1f9c68cf0b862e33b2362cfa1eac0713ada11
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d7428d90623bb2ed016a9277a3934ac57a432afa852c465ea7410567fd5cc4e4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 1a2e4051c753ca60f75acb9212d77738cccbe72ee5506c438be682b7a092a785
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ae667a5d81a4eb1b6ff80d42dd26dd8b0535706fa07cfc2d390a4e60033249d9
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 4ea6f815793bd26496bddce1d6b5e4b2be96d5e6267c7768e5b85eb63780862f
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 7bbcc8ebc470b70a2e207df27bde1a152e300055cc49766f01041f5293e2d36d
    role: context
  - path: research/cystine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 23dab9efe1824181db129651b2d8b39f931326a0eda71e29d78e3120da0909b8
    role: context
  - path: research/cystine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 6773df48b394b28245f93721674ac12f854353ce2d54485aea33b1b3116f707f
    role: context
  - path: research/cystine_arylamidase_activity-mechanism-followup-2026-12-19.json
    sha256: 157dc3b1464d16acde478ef211cc8fd4e4dd88e18232106e0433d9e150a7cfee
    role: context
  - path: research/cystine_arylamidase_activity-mechanism-followup-2026-12-19.md
    sha256: c6ed05527c0ee355fbcfd6bcd0cc5d575c8c934f55a7806a093c494db735685f
    role: context
  - path: research/cystine_arylamidase_activity-reagent-research-2026-12-26.md
    sha256: 82103102b767d9d380a594d170f54a0ab439c105ba96fe49789e1c8a9efa4663
    role: context
  - path: research/cystine_arylamidase_activity-reagent-sources-2026-12-26.json
    sha256: 826a21391956b82c5b720e657c914dcfd8cbe718db138899e166613c6c3eb20d
    role: context
  - path: research/cystine_arylamidase_activity-reporter-research-2026-12-26.md
    sha256: 3741845c6cbc8157662c08908eee487edfc88970435e29e5ff6760155ea6f111
    role: context
  - path: research/cystine_arylamidase_activity-reporter-sources-2026-12-26.json
    sha256: 3e2d3c65cfae3f9464de13e07dd037fee1d716cc928d39021cee795f2418fce6
    role: context
  - path: research/cystine_arylamidase_activity-source-research-2026-12-27.md
    sha256: 859826ffc757628afb9b74ee5e18e25b1b6f1ca9e5ac083cc9696d49eb4f6579
    role: context
  - path: research/cystine_arylamidase_activity-source-sources-2026-12-27.json
    sha256: 2e4626bccdc3b9c00e8f4bd8069fa0cf44963b85f0f8bacb3947ceb384b0d506
    role: context
  - path: research/cystine_arylamidase_activity-ssap-research-2026-12-27.md
    sha256: 71f454cfe5a1efc745ff5f69039f91e1d55abe7abb1830d92bbb4bea7f85e4f8
    role: context
  - path: research/cystine_arylamidase_activity-ssap-sources-2026-12-27.json
    sha256: f6311be955d9675a3185bc0192f786d03d2c7658934fd2e63e873cbb6f3112c4
    role: context
  - path: research/cystine_arylamidase_activity-yscxvi-research-2026-12-26.md
    sha256: c945b5ac33a2c4c35ce105f33d14671b5c6ae3136c9f19d5385d280a389bc590
    role: context
  - path: research/cystine_arylamidase_activity-yscxvi-sources-2026-12-26.json
    sha256: d33048eafdf46e5980f29f81a399a5c5077b36b6cc62e0f03e7a58ab5f73a754
    role: context
  - path: reviews/structured/20261213T101711Z-cystine-arylamidase-protein-and-reporter-gap/review.yaml
    sha256: e93f41f6bbdc7e0effabded259804dd01ed350f10432c63bd8bc0aa681c3d4fb
    role: context
  - path: reviews/structured/20261226T180509Z-cystine-reagent-evidence/review.yaml
    sha256: ec9dede91909ce1af9a2c4b4b3740ce47a1630c395d9facc930230f3caacd7e8
    role: context
  - path: reviews/structured/20261226T214445Z-yscxvi-activity-and-identity/review.md
    sha256: 8e33b19594c1c02ad9f56d89c0a09ecf3c7503a3bcb88345a0e06e90122b1c56
    role: context
  - path: reviews/structured/20261226T214445Z-yscxvi-activity-and-identity/review.yaml
    sha256: 8a5780249d13cd08e78a028560da22fc714508dd0bac26b0f761308b72a38a5e
    role: context
  - path: reviews/structured/20261227T134725Z-ssap-cystinyl-reporter/review.md
    sha256: bdebb6583b6aa01c6815e862c627f87344103079680167fd1a92c36bdce7e479
    role: context
  - path: reviews/structured/20261227T134725Z-ssap-cystinyl-reporter/review.yaml
    sha256: 612d86009618ca051bc8dac4e99e98f97b28a5425ccf49ed6f5d960632d62157
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_cystine_arylamidase_activity_trait.py
    sha256: e14b298a0e556211b04811b1e3b5483c91f10b69ea87e72edbf8882ae9795a39
    role: context
  - path: scripts/audit_canonical_examples.py
    sha256: 3b334e4ec3a5ee2b1c8af589354d400a8ae7c3fbc0d66f574b74345546147701
    role: context
  - path: scripts/audit_causal_graphs.py
    sha256: 27b0b104076bd53e1b7f8a20500c8d6e104aeb69af790068fb8b106a9d513ef8
    role: context
  - path: scripts/audit_discussion_anchors.py
    sha256: bf8e1756e1da9b68127738e963a7138fcc0407fb104b779a30fff3adcb829c86
    role: context
  - path: scripts/audit_discussions_data.py
    sha256: 92eeb432fa95c7a2983a1e317da24db395735b256165e6a40515602b8985628c
    role: context
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
    role: context
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/trait_causal_graph.py
    sha256: e4c97b66f6905907ec757fe187a0055cada72c4488b44835ab61740a4a05f4b6
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
    role: context
  - path: src/traitmech/curate/curation_event.py
    sha256: d9b3e70539bbf13f9130544e18ed7664ff2c3b7c60bcc2cae5185663fe25badd
    role: context
  - path: src/traitmech/schema/mech_shared.yaml
    sha256: c2e7054fd32635e380c698282bd886a9105861009b9f0474f02bb1b80865e895
    role: context
  - path: src/traitmech/schema/traitmech.yaml
    sha256: 3edb22561072ab9ff56ca349ed8b0d3f7a7a65f6f76b232d7ef8d86545249a08
    role: context
  - path: src/traitmech/templates/trait.html
    sha256: 49e519b93780a671f24d1bbe8b0bb5074bbb1a584fd832717d2e703ea0f927d1
    role: context
  - path: src/traitmech/validation/pathway_links.py
    sha256: 0e0c97a353437fa9214347a75dc8596d0f56c4e984c6d208a326d8f3246bd470
    role: context
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
    role: context
  - path: tests/test_audit_discussion_anchors.py
    sha256: 26a618102ca451ad7cdb3bbe0c52defdecb47e8b184d79f5916361d676bec5c7
    role: context
  - path: tests/test_audit_discussions_data.py
    sha256: e359ae8691dfc6284cc04d2320d6e76df03a35795e085e5914b7fa616dac26d3
    role: context
  - path: tests/test_audit_evidence_snippets.py
    sha256: f93beaab8374aac8ece584ff58e156ea2d8571d29b04dff7e7e3ea141337e31b
    role: context
  - path: tests/test_audit_graph_protein_taxa.py
    sha256: e200263ac0545695fdef56ce3dfae7e76c59cdc054290b1be7bae5e3294fa091
    role: context
  - path: tests/test_audit_predicate_domains.py
    sha256: b0caff744a3f15038264a208dc795c2f91696ccd53dc83c80b2ad54dbfcc4ab2
    role: context
  - path: tests/test_audit_proposals.py
    sha256: fc7fb118a67292f0efd707ec9cdc7bdcf9451789f96fb7caea0be0ac6634e462
    role: context
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
    role: context
  - path: tests/test_curation_event.py
    sha256: 8cc01fdd5b6854da6d553f3da12cf5ee47cd8f7926da4154e2835901fa577714
    role: context
  - path: tests/test_discussions_deep_links.py
    sha256: 1c472d6f50561f0095d431e2910f92c80711e82c4b1b41c410d3a0b48dba29a6
    role: context
  - path: tests/test_ground_causal_nodes.py
    sha256: ffabd715356cac3873189ab2382678404bcbcb44152b63ad61117c27c4c5d1fd
    role: context
  - path: tests/test_ground_causal_predicates.py
    sha256: 2263b2ac30e309f775341ec0e7c527a4fb61dede0bdf96592aaafdc07f40bb16
    role: context
  - path: tests/test_pathway_context_links.py
    sha256: 31b54cd0dd1b484229938b8c6e96639850765c9cdadb4ac1b0dfc6ea1a7fbc4d
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
  - path: tests/test_qc_dashboard_artifacts.py
    sha256: 7fab998c66a53bf22f7ca5c1f8aef76cbc17be6a203f6d9ec7f26f06c842bf3d
    role: context
  - path: tests/test_readme_artifacts.py
    sha256: b9596dafa9cd2734e4c7436751f82817e5ec05ef93070f781b19995c33ee5b52
    role: context
  - path: tests/test_render_trait_pages.py
    sha256: e785b78484951c64f54b00021f200169ca1280b034e18dd687e3f1cac118807a
    role: context
  - path: tests/test_trait_priority.py
    sha256: e4012f337e86d8338aadc16b5bad10fb4bea5f7ffe5ee5acd81f7c4747e9e096
    role: context
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_verify_snippets.py
    sha256: b63833cef2b056d8d482edb2d918d37cb2149882205f7e799bf704ae326a88c5
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  target_id: traitmech:000147
  path: data/traits/physiology/cystine_arylamidase_activity.yaml
  label: cystine arylamidase activity
  ownership_note: Check the attribution of cystinyl reporter hydrolysis to the source
    of a naturally secreted aminopeptidase. Distinguish the source organism, the protein
    preparation and the status of its sequence reference.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 638 uses.
  target_ids:
  - traitmech:000147
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The open discussion distinguishes the species producing the enzyme from
    the protein reference required for the graph. All 1,073 other discussions are
    unchanged.
  target_ids:
  - traitmech:000147
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - traitmech:000147
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000147
  command: just validate data/traits/physiology/cystine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000147
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 387 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000147
  command: uv run --offline pytest -q --tb=short tests/test_discussions_deep_links.py
    tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py
    tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000147
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000147
  command: just validate-strict data/traits/physiology/cystine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 977 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - traitmech:000147
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events, and offline snippet verification.
  target_ids:
  - traitmech:000147
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial passed. The validator rejected a missing source reference and
    an invalid support value.
  target_ids:
  - traitmech:000147
  command: Validate a trial record and check two invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The four checked excerpts match their cited representations. The activity
    evidence concerns wild-type recombinant SSAP. Taxon matching increased from zero
    to one in the isolated candidate check, which still reported a missing proteome.
  target_ids:
  - traitmech:000147
  command: Compare the two indexed abstracts, publisher-derived text, protein record
    and species name
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: All three examples and the limits of the TH-2 assignment appear on the
    trait page. The other 1,129 records are unchanged.
  target_ids:
  - traitmech:000147
  command: Compare the rendered evidence, examples, discussion and priority row with
    the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 977 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000147
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000147
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 135 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000147
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. The two failed assertions expect zero recommendations
    to combine records and a message to that effect. Both fail on the preceding revision
    as well.
  target_ids:
  - traitmech:000147
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    Only the example count on the cystine arylamidase row changed. The two assertions
    failed on the same lines for both revisions.
  target_ids:
  - traitmech:000147
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/cystine_arylamidase_activity.yaml
  locator: Third example, evidence and open graph discussion
  accessed_at: '2026-12-27T18:34:05Z'
  support: supports
  summary: The new example names the source species and states which material the
    activity measurement used. The graph remains open.
  snapshot_sha256: 84e7a2ddb65be05defc929a99db27b307c7abf8b9312ee7a0fd75d391dfd821a
- evidence_id: secretion
  kind: primary_source
  reference: DOI:10.1016/j.bbrc.2004.03.082
  locator: 2004 indexed abstract, opening sentence and comparison with S. griseus
  accessed_at: '2026-12-27T18:34:05Z'
  support: supports
  summary: TH-2 secreted SSAP. The authors distinguish a related aminopeptidase in
    a different species. This abstract supplies no cystinyl reporter measurement.
  snapshot_sha256: 949718ec4974d2807b9bb8e6b9d7a523a642e200984c71348878f233b32895f1
- evidence_id: strain
  kind: primary_source
  reference: DOI:10.1128/AEM.01460-06
  locator: 2006 indexed abstract, first sentence and variant comparison
  accessed_at: '2026-12-27T18:34:05Z'
  support: supports
  summary: The authors attribute SSAP to TH-2. Their abstract highlights variants.
    It does not quantify the wild-type rate.
  snapshot_sha256: 000c296d3e3ada43380c80a151746ced2f39b816c1085b6dab1916246ab084a3
- evidence_id: preparation
  kind: primary_source
  reference: DOI:10.1128/AEM.01460-06
  locator: Publisher-derived text, introduction, preparation paragraph and reference
    1
  accessed_at: '2026-12-27T18:34:05Z'
  support: supports
  summary: The authors connect SSAP with the earlier study and describe purification
    of the recombinant wild-type enzyme produced in E. coli.
  snapshot_sha256: a606e3282d359e34f30745c00c9a92e62f8f581b30536250a1fff88109de6921
- evidence_id: activity
  kind: primary_source
  reference: DOI:10.1128/AEM.01460-06
  locator: Publisher-derived text, substrate comparison and wild-type entries in Tables
    2 and 3
  accessed_at: '2026-12-27T18:34:05Z'
  support: supports
  summary: The enzyme hydrolyzed cystinyl-pNA. The activity belongs to a purified
    preparation. The table has a separate entry for the variant.
  snapshot_sha256: a606e3282d359e34f30745c00c9a92e62f8f581b30536250a1fff88109de6921
- evidence_id: reference
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/search?query=%28organism_name%3A%22Streptomyces%20septatus%22%29%20AND%20%28protein_name%3Aaminopeptidase%29&format=json&size=25
  locator: Q75V72, version 46, sequence 1, reference comments and feature evidence
  accessed_at: '2026-12-27T18:34:05Z'
  support: supports
  summary: The strain comment belongs to the nucleotide sequence citation. SignalP
    supplies the signal and chain features. The unreviewed entry has no PDB or Proteomes
    link.
  snapshot_sha256: d10182920200ab09800f7ccc80f7dff6056e8eef198ff508d5e729d7fa46bc6b
- evidence_id: taxonomy
  kind: database
  reference: obo:ncbitaxon/2026-07-12/ncbitaxon.owl
  locator: NCBITaxon:156648 and NCBITaxon:1883
  accessed_at: '2026-12-27T18:34:05Z'
  support: supports
  summary: The archived NCBI ontology places Streptomyces septatus at species rank
    in Streptomyces. The strain designation comes from the articles.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: inventory
  kind: record_content
  reference: research/cystine_arylamidase_activity-source-sources-2026-12-27.json
  locator: Four archived objects, taxon verification and two checks on the same candidate
  accessed_at: '2026-12-27T18:34:05Z'
  support: supports
  summary: The additional species matches the candidate taxon. The protein coverage
    audit still reports the missing proteome in the isolated example.
  snapshot_sha256: 2e4626bccdc3b9c00e8f4bd8069fa0cf44963b85f0f8bacb3947ceb384b0d506
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261227T134725Z-ssap-cystinyl-reporter/review.yaml
  locator: Earlier open issue on protein and reporter identity
  accessed_at: '2026-12-27T18:34:05Z'
  support: supports
  summary: The earlier assessment distinguishes the reaction of the purified enzyme
    from an API ZYM reading. The requirement for an eligible protein example remains
    open.
  snapshot_sha256: 612d86009618ca051bc8dac4e99e98f97b28a5425ccf49ed6f5d960632d62157
assessments:
- assessment_id: identity
  area: identity
  topic: What does the new example establish?
  outcome: supported
  summary: TH-2 supplies an enzyme that can hydrolyze a cystine arylamide. The biochemical
    example stays within that reaction. The definition also covers other arylamides.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - record
  - secretion
  - activity
- assessment_id: preparation-scope
  area: evidence
  topic: Which material was assayed?
  outcome: supported
  summary: The native secretion report supports the source assignment. The 2006 wild-type
    result comes from purified recombinant enzyme. The expression host and TH-2 are
    distinct organisms. The study supplies no whole-cell diagnostic result for either.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - secretion
  - strain
  - preparation
  - activity
- assessment_id: taxon
  area: grounding
  topic: How specific is the attribution?
  outcome: supported
  summary: The article and protein reference agree on TH-2. The ontology verifies
    the species. The example leaves the strain name in the note and makes no claim
    about every member of the species.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - reference
  - taxonomy
  - record
- assessment_id: source-scope
  area: provenance
  topic: How many studies support this interpretation?
  outcome: supported
  summary: The 2004 report identifies the source of the enzyme. The 2006 abstract
    and derived text are two representations of the same study. Only the derived text
    here gives the wild-type table results.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - secretion
  - strain
  - preparation
  - activity
  - inventory
- assessment_id: eligibility
  area: graph
  topic: Does the taxon match resolve the protein issue?
  outcome: concern
  summary: The same candidate now matches a cited species. The audit still rejects
    an unreviewed entry without proteome membership or a qualifying experimental structure.
    The predicted chain boundary cannot identify the assayed protein ends.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - record
  - reference
  - inventory
  - prior
- assessment_id: reaction
  area: completeness
  topic: Can the biochemical measurement identify the diagnostic enzyme?
  outcome: supported
  summary: A nitroanilide measurement leaves open which protein hydrolyzes the diagnostic
    naphthylamide in an intact isolate. Product release also leaves the number of
    cleaved arms open.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - activity
  - prior
  - record
findings:
- finding_id: protein-and-reporter-gap
  issue_key: cystine-arylamidase-exact-protein-and-reporter-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The species match leaves the SSAP protein requirement open
  description: The enzyme and the new biochemical example agree on the source taxon.
    The archived Q75V72 entry lacks both a proteome and an eligible experimental structure
    link. The record also leaves the enzyme behind the diagnostic result unresolved.
  target_ids:
  - traitmech:000147
  field_paths:
  - causal_graphs
  - discussions#cystine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - secretion
  - preparation
  - activity
  - reference
  - taxonomy
  - inventory
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: resolve-protein-and-reporter
  description: Verify a qualifying reference for the exact assayed enzyme and limit
    the graph to the demonstrated reporter reaction. Evaluate diagnostic equivalence
    separately.
  finding_ids:
  - protein-and-reporter-gap
  target_ids:
  - traitmech:000147
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify an exact assayed protein with an active reviewed reference, a live-verifiable
    proteome, or the current linked experimental-structure route. Do not substitute
    an ortholog or predicted model.
  - Inspect primary construct and substrate details, distinguish cystine from reduced
    cysteine, and retain WT versus mutant and assay-pH boundaries.
  - Model only supported reporter cleavage and products. Do not infer full bis-amide
    cleavage, exact API equivalence, diagnostic isolate gene identity or native growth
    effects without evidence.
  - Use the guarded writer, per-record and repository history, maintained product
    generation and full QC, followed by a new linked scientific review.
links:
- research/cystine_arylamidase_activity-source-sources-2026-12-27.json
- research/cystine_arylamidase_activity-source-research-2026-12-27.md
- history/records/cystine_arylamidase_activity/2026-12-27T182744Z-codex-264799.yaml
- research/cystine_arylamidase_activity-causal-sources-2026-12-13.json
- research/cystine_arylamidase_activity-causal-research-2026-12-13.md
- research/cystine_arylamidase_activity-ssap-sources-2026-12-27.json
- research/cystine_arylamidase_activity-yscxvi-sources-2026-12-26.json
- data/traits/upper/phenotype.yaml
- data/traits/physiology/pyrrolidonyl_arylamidase_activity.yaml
- data/traits/physiology/valine_arylamidase_activity.yaml
- data/traits/physiology/alanine_arylamidase_activity.yaml
- reviews/structured/20261227T134725Z-ssap-cystinyl-reporter/review.yaml
limitations:
- The 2004 and 2006 abstracts were checked in indexed form. The 2006 tables were checked
  as publisher-derived text. The original table images and raw measurements were outside
  the inspection.
- The local protein response represents entry version 46. The current online status
  was not checked. Predicted processing and an archive identifier do not authenticate
  the ends of the assayed enzyme.
- The source species is a biochemical example. The activity of intact TH-2 cells in
  the diagnostic test remains open.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- aminopeptidases
- cystine
```
