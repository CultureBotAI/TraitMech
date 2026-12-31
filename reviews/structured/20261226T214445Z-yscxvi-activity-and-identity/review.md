# Which yeast aminopeptidase did the strain comparison exclude?

- Review: 20261226T214445Z-yscxvi-activity-and-identity
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T21:35:39Z
- Finished UTC: 2026-12-26T21:44:45Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The measured preparation from FABYSD-17C releases 4-nitroaniline and depends on metal ions. YHH26 retained activity without yscII. The gene study cited for P14904 concerns yscI. Neither identifies the sequence of yscXVI.

## Scope And Provenance

Check the activity attributed to the yeast preparation, the strain comparison, the metal dependence and the proposed protein assignment.

Selection: The earlier report left open which protein accounted for yeast reporter turnover. The different Roman numerals and strain names require comparison with the printed paper.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6051912e4c737ce444d52252e805fa5d87a48010.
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
| audit uniprot | passed | True | traitmech:000147 | The incremental audit reused the checked inventory. The revised observations introduce no protein or accession. |
| ground nodes | passed | True | traitmech:000147 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000147 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000147 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000147 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000147 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000147 | The dashboard reflects the new curation timestamp and 968 records with graphs. |
| focused tests | passed | True | traitmech:000147 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000147 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000147 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000147 | The structural canonical example audit passed with live resolution disabled. The local taxonomy comparison is recorded separately. |
| discussion and provenance tests | passed | True | traitmech:000147 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000147 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. The two example IDs are unchanged. The updated notes identify the yeast strain from the paper and distinguish it from the comparison strain. |
| source check | passed | True | traitmech:000147 | Compared the original figures, Tables III and IV and the two strain names with the indexed abstract and the archived P14904 entry. Checked the original Roman numerals against the noisy PDF text layer. |
| product comparison | passed | True | traitmech:000147 | The rendered page and discussion index match the source record. Graph reports, protein examples, recommendation rows and the priority dashboard stayed unchanged. |
| qc | passed | True | traitmech:000147 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000147 | The 115 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000147 | NCBI Taxonomy from 12 July 2026 places S288C within the yeast species. The strain names from the paper remain in the note. All 951 example IDs resolved. The same 91 label warnings occur on other records before and after this change. |
| Corpus priority tests | failed | False | traitmech:000147 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000147 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. All priority rows stayed unchanged. The record still needs a causal graph. |

## Scientific And Domain Assessments

### What did the activity measurement detect?

identity: supported. Targets: traitmech:000147.

The assay follows release of 4-nitroaniline. The reference for Table IV is the rate on cystinyl-4-nitroanilide. It cannot establish the number of bonds cleaved per molecule or activity on the commercial naphthylamide.

### Which strain supplied the enzyme?

grounding: supported. Targets: traitmech:000147.

Only FABYSD-17C supplied the purified preparation. The control YHH26 and the S288C reference entry serve different purposes. Retain the organism at species rank.

### What explains recovery of activity?

evidence: supported. Targets: traitmech:000147.

The chelator and metal comparisons support the dependence of the preparation on metal ions. The authors did not establish the physiological metal. The small residual signal in Table III is important when reading the abstract.

### Which candidate did the strain comparison exclude?

scope: supported. Targets: traitmech:000147.

The authors exclude yscII on the basis of activity in YHH26. The comparison leaves yscI unresolved. The fractionation observation and the P14904 annotation are not a direct comparison of purified protein sequences.

### Can the yeast reaction be assigned to a protein sequence?

graph: unknown. Targets: traitmech:000147.

The biochemical evidence supports reporter cleavage. A specific sequence remains unresolved. No causal edge, proxy sequence or protein example was added.

## Findings

### protein: Positive turnover still lacks an eligible sequence assignment

major / open / confirmed; issue key: cystine-arylamidase-protein-and-reporter-gap.

The yscXVI preparation releases 4-nitroaniline and responds to metal chelation. The strain comparison excludes yscII. None of this identifies a protein sequence responsible for the yeast measurement.

## Recommended Actions And Acceptance Checks

### verify-positive

Review direct evidence linking the exact protein to a positive measurement with an identified cystinyl reporter.

- Verify the measured protein sequence and source taxon against a qualifying accession and the positive primary observation.
- Limit the reaction to demonstrated cleavage. Require independent evidence before assigning the commercial substrate structure or explaining activity in diagnostic isolates.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/cystine_arylamidase_activity.yaml; evidence[4], canonical_examples[1], discussions[1] | supports | The species example identifies a preparation that cleaves cystinyl-4-nitroanilide. The two strains named in the note had different roles. |
| previous | reviews/structured/20261226T180509Z-cystine-reagent-evidence/review.yaml; Open finding on positive reporter turnover | context_only | The earlier review confirmed the commercial reagent name. It left the identity of the yeast enzyme open. |
| source | DOI:10.1016/0014-5793(93)81566-i; Pages 191–192, sections 2.1, 2.2 and 2.4 | supports | The authors prepared the enzyme and the vacuole fraction from FABYSD-17C. The activity measurement follows the release of 4-nitroaniline. They also examined a separate strain, YHH26. |
| separation | DOI:10.1016/0014-5793(93)81566-i; Section 3.1, Figures 1–3 and Table I, pages 192–193 | supports | The initial separation yielded two activity peaks. Table I follows the earlier one. The authors report similar behavior after further separation and leave the origin of the two peaks unclear. Figure 2 is dark in this copy. The mass estimate relies on the accompanying text. |
| metal | DOI:10.1016/0014-5793(93)81566-i; Section 3.3, Table III and Table IV on page 194, discussion on page 195 | supports | Table III compares activity to the untreated preparation. The chelated preparation retains a reading of 4 against 100. Three metal additions after dialysis give readings of 114, 79 and 118. Table IV uses the cystinyl substrate as its reference for different substrate rates. |
| abstract | DOI:10.1016/0014-5793(93)81566-i; PMID 8482390, indexed scientific abstract | supports | The abstract describes chelation as abolishing activity. Table III gives the residual reading. Two representations of a single experiment provide the wording and the numbers. |
| names | DOI:10.1016/0014-5793(93)81566-i; Page 191, Introduction. Page 194, section 3.6. Page 195, left column. | supports | The authors propose yscI for LAP IV and yscII for LAP I. They detect activity in yeast that lacks yscII. The Roman numerals in the printed article differ from the digit substitutions in the text extraction. The authors cannot assign yscXVI to a known enzyme. |
| location | DOI:10.1016/0014-5793(93)81566-i; Section 3.6, final paragraph, page 194 | supports | The vacuoles contained less than 2% of the activity in the lysate. The authors infer that yscXVI acts outside the vacuole. This ratio compares enzyme activity in fractions, without tracing a particular sequence. |
| protein | UniProtKB:P14904; Archived entry version 219, sequence 2, genes and citation for PMID 2689224 | context_only | The S288C entry associates APE1 with the aliases LAP4 and YSC1 and with transport to the vacuole. The title of the cited gene study names yscI. The entry supplies no assignment of yscXVI to APE1. |
| namesearch | https://rest.uniprot.org/uniprotkb/search?query=%28lit_pubmed%3A8482390%29%20OR%20%28protein_name%3A%22yscXVI%22%29&amp;format=json&amp;size=500; Archived results and suggestions | context_only | The archived response contains no records for that query. A suggestion with a different numeral cannot establish an alias. |
| taxon | NCBI Taxonomy 2026-07-12; NCBITaxon:4932 and NCBITaxon:559292 | supports | The reference strain S288C belongs to the yeast species. Searching 967 values from 316 direct child taxa found neither yeast strain name from the 1993 paper. The species is the retained taxonomic anchor. |
| search | Local evidence inventory and catalog; Historical names, gene aliases, accession, citation identifiers and OCR variants | context_only | The archived yscXVI paper, indexed abstract and protein searches were recovered. The extra library match was a bibliography entry about mitochondrial translocation. No checked match supplied a sequence identification for the active preparation. |

## Limits And Additional Notes

- The measured product is 4-nitroaniline. The signal gives no count of bonds cleaved per molecule and no measurement on the commercial naphthylamide.
- The original article does not establish which ion is bound in the cell, which sequence produced the activity, or whether the two early activity peaks represent distinct proteins.
- The strain comparison addresses yscII. The paper did not exclude yscI by testing a strain deficient in it. The taxonomic lookup covered the direct children of the yeast species in one snapshot.
- The yeast entry and name searches are archived responses. They do not rule out later assignments. The other taxon and assay evidence on this record was outside this review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T214445Z-yscxvi-activity-and-identity
kind: record
repository: CultureBotAI/TraitMech
title: Which yeast aminopeptidase did the strain comparison exclude?
started_at: '2026-12-26T21:35:39Z'
finished_at: '2026-12-26T21:44:45Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the indexed abstract with the original
    printed pages, checked the locations of the two strain names and inspected the
    historical gene associations in the archived protein entry. No independent human
    review.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The measured preparation from FABYSD-17C releases 4-nitroaniline and depends
  on metal ions. YHH26 retained activity without yscII. The gene study cited for P14904
  concerns yscI. Neither identifies the sequence of yscXVI.
scope:
  description: Check the activity attributed to the yeast preparation, the strain
    comparison, the metal dependence and the proposed protein assignment.
  selection: The earlier report left open which protein accounted for yeast reporter
    turnover. The different Roman numerals and strain names require comparison with
    the printed paper.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000147
  exclusions:
  - target: Other organisms and the diagnostic assay
    reason: The yeast preparation does not identify a protein in a diagnostic isolate.
      The commercial reagent and previous bacterial assignments were outside the new
      source checks.
  - target: Fresh registry and sequence assignment
    reason: Archived query responses and local taxonomy only. No new sequencing, protein
      search service or remote lookup.
source:
  git_revision: 6051912e4c737ce444d52252e805fa5d87a48010
  state: git_commit
  inputs:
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
    sha256: 4b1febb9f499af183bacf02efa269207aa83b76db678bf24e0dac5eba8866313
    role: context
  - path: app/discussions/data.js
    sha256: 4a5b636c030f0db5f27af5852d54568dd8882236a0294b1452f33f7ea97d38b1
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
    sha256: d345b28c00461602dd4124f6ba4a0f626b1bfed9cfee1ce97192a10ea789c5fd
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 55db09c605042e3ea8ac6aee4beac99f4a6f3d34960068bdcba53d9b94858056
    role: target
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
    sha256: 972152421881da2d4fc09bd7b54afab202d8f59fce52b52a135467fd2ea12489
    role: context
  - path: pages/category/ecology.html
    sha256: 77b6888a3a4565ad54a60174b2e6afe58aecd0eefd13ce8a2b9af04dcf8167a1
    role: context
  - path: pages/category/environment.html
    sha256: 7460f9e6471b390756a0bcfa7521ed1edfa28f5b0f475f6b429c6c2ea46ed784
    role: context
  - path: pages/category/genomics.html
    sha256: f302ac6c713404567c3f7f985f4741d6f6b1e2aa24f4d9a5f4a88eebc45f8d72
    role: context
  - path: pages/category/metabolism.html
    sha256: 07cd4a9692fa51bd5d9c6513b1405e3115c8e99fc0c6b09e02720cbba7c86c4e
    role: context
  - path: pages/category/morphology.html
    sha256: a1c67e5a352a7f8de2f7cd3c54c61db33384c78d785878093befaef3e015a6ae
    role: context
  - path: pages/category/observation.html
    sha256: edf74b9beb99a94728bd6e2705c3ee9422dc778546797c653e06a8e35e3636a7
    role: context
  - path: pages/category/other.html
    sha256: eaa2c592ea1becfdd6fbd54573863a3963e5bbae217fd3f5650eab2bb6c951a5
    role: context
  - path: pages/category/physiology.html
    sha256: 3574fee6407103abced4c9a316af1c31a4048c9fe35325946fe4dcb290342390
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 41fef33d46cb0e60c2a4268654399f684649af05aa67cb483c8e6faaf41fceb5
    role: context
  - path: pages/category/upper.html
    sha256: 4be60c7fe66ee2584c416b1e416bf808f91ee097376e7fa1f1bf93907ea44a6f
    role: context
  - path: pages/data/traits.json
    sha256: 8e5342779778319dca8515a58e7a87110562d9c9dee321574892f50ab743dd48
    role: context
  - path: pages/graph.html
    sha256: b883509ce5bfc014cf2e7d311c8978420f640b24e8f2e652d63c0e1257595ec7
    role: context
  - path: pages/index.html
    sha256: 3e1e603c4783bc2f01f186586cb31b826a7983aa5d4236a0aa3e9e6f754acf92
    role: context
  - path: pages/map.html
    sha256: ccca35b51bc3c389bc7ae6993de74a7dcded8ac804224411b7a78aedaa01e9da
    role: context
  - path: pages/sequence-map.html
    sha256: a2c0712229c1e5e694e7f403aa52c28e9707ffbd1b206de5067b0090932079da
    role: context
  - path: pages/traits/physiology/cystine_arylamidase_activity.html
    sha256: a4f787bfce0907b2133b853d06f379c5ea977bd63b936de8f752d42a3fb5daac
    role: context
  - path: pages/umap.html
    sha256: 241f0f765269dc7a63ce2e1a1d6f8f987fa744ca27a7d386b635adce4424c91d
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: dc5e82fdb2ad3d8325489d7e5939438b3d37fc4a38d5d2afc11f1e1819372160
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: a63b40f7d462ac6da68ce5fe37725739c2b1db1e058e94c45b4dca7b3bd8c26e
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 512d26d6aa3af9dcf675df81d8b30ab10d3d29614dbd894fde2df990aa52d610
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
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
  - path: research/cystine_arylamidase_activity-yscxvi-research-2026-12-26.md
    sha256: c945b5ac33a2c4c35ce105f33d14671b5c6ae3136c9f19d5385d280a389bc590
    role: context
  - path: research/cystine_arylamidase_activity-yscxvi-sources-2026-12-26.json
    sha256: d33048eafdf46e5980f29f81a399a5c5077b36b6cc62e0f03e7a58ab5f73a754
    role: context
  - path: reviews/structured/20261213T101711Z-cystine-arylamidase-protein-and-reporter-gap/review.md
    sha256: 1caae1426243d708e90e68b03faca05e2e58b89587d37ca3ac09e38d19ba88be
    role: context
  - path: reviews/structured/20261213T101711Z-cystine-arylamidase-protein-and-reporter-gap/review.yaml
    sha256: e93f41f6bbdc7e0effabded259804dd01ed350f10432c63bd8bc0aa681c3d4fb
    role: context
  - path: reviews/structured/20261226T114659Z-yeast-cystinyl-reporter/review.md
    sha256: 658a8f7eb4a9a8e19dc6fa043f0a71c33d68d2eff26eb596702c423c2620c40d
    role: context
  - path: reviews/structured/20261226T114659Z-yeast-cystinyl-reporter/review.yaml
    sha256: 47ed481647f96c633fc8dbee1cf85e347ea53c455306969cfca6df18a218629f
    role: context
  - path: reviews/structured/20261226T180509Z-cystine-reagent-evidence/review.md
    sha256: 0344f7d8abd004703bb29f1da9b394d8ee5383e8682efe46210fa111c1471659
    role: context
  - path: reviews/structured/20261226T180509Z-cystine-reagent-evidence/review.yaml
    sha256: ec9dede91909ce1af9a2c4b4b3740ce47a1630c395d9facc930230f3caacd7e8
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
  - path: scripts/audit_evidence_snippets.py
    sha256: 2f579a099446386104ef3b85dcb64106a208679f7d09a0d8cfce0103be85c800
    role: context
  - path: scripts/audit_graph_protein_taxa.py
    sha256: 0381afd13a029d689efe7bd62dea059ec92de405a520b59afb9107bdd3acf41d
    role: context
  - path: scripts/audit_predicate_domains.py
    sha256: 35be8589638b8b21379f2dfd7fa7fb7d4eb422ccf71063e1e21a6bc19b767bcf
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
  path: data/traits/physiology/cystine_arylamidase_activity.yaml
  target_id: traitmech:000147
  label: cystine arylamidase activity
  ownership_note: Check whether historical aliases or direct biochemical comparisons
    identify a sequence for the yeast cystinyl reporter activity. Keep the diagnostic
    substrate, yeast and bacterial preparations distinct.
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
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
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
  summary: The incremental audit reused the checked inventory. The revised observations
    introduce no protein or accession.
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
  summary: The maintained command completed successfully.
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
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The correspondence policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000147
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    .temp/causal-20261210/scope-m5-v1622/explicit-products.yaml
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
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 968 records with
    graphs.
  target_ids:
  - traitmech:000147
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 343 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000147
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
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
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000147
  command: just validate-strict data/traits/physiology/cystine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The local taxonomy comparison is recorded separately.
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
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The trait
    definition and hierarchy are unchanged. The two example IDs are unchanged. The
    updated notes identify the yeast strain from the paper and distinguish it from
    the comparison strain.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-identity-m5-v1719/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Compared the original figures, Tables III and IV and the two strain names
    with the indexed abstract and the archived P14904 entry. Checked the original
    Roman numerals against the noisy PDF text layer.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-identity-m5-v1719/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered page and discussion index match the source record. Graph reports,
    protein examples, recommendation rows and the priority dashboard stayed unchanged.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-identity-m5-v1719/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000147
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 115 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-identity-m5-v1719/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: NCBI Taxonomy from 12 July 2026 places S288C within the yeast species.
    The strain names from the paper remain in the note. All 951 example IDs resolved.
    The same 91 label warnings occur on other records before and after this change.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-identity-m5-v1719/resolve.py
    --apply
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
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. All priority rows stayed unchanged. The record still needs
    a causal graph.
  target_ids:
  - traitmech:000147
  command: .venv/bin/python .temp/causal-20261210/cystinyl-identity-m5-v1719/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/cystine_arylamidase_activity.yaml
  locator: evidence[4], canonical_examples[1], discussions[1]
  accessed_at: '2026-12-26T21:44:45Z'
  support: supports
  summary: The species example identifies a preparation that cleaves cystinyl-4-nitroanilide.
    The two strains named in the note had different roles.
  snapshot_sha256: 55db09c605042e3ea8ac6aee4beac99f4a6f3d34960068bdcba53d9b94858056
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261226T180509Z-cystine-reagent-evidence/review.yaml
  locator: Open finding on positive reporter turnover
  accessed_at: '2026-12-26T21:44:45Z'
  support: context_only
  summary: The earlier review confirmed the commercial reagent name. It left the identity
    of the yeast enzyme open.
  snapshot_sha256: ec9dede91909ce1af9a2c4b4b3740ce47a1630c395d9facc930230f3caacd7e8
- evidence_id: source
  kind: primary_source
  reference: DOI:10.1016/0014-5793(93)81566-i
  locator: Pages 191–192, sections 2.1, 2.2 and 2.4
  accessed_at: '2026-12-26T21:44:45Z'
  support: supports
  summary: The authors prepared the enzyme and the vacuole fraction from FABYSD-17C.
    The activity measurement follows the release of 4-nitroaniline. They also examined
    a separate strain, YHH26.
  snapshot_sha256: 630339306fd7c88f5871cd6f3fc45f85e06c62e78200ae9e49227999e4f19b6a
- evidence_id: separation
  kind: primary_source
  reference: DOI:10.1016/0014-5793(93)81566-i
  locator: Section 3.1, Figures 1–3 and Table I, pages 192–193
  accessed_at: '2026-12-26T21:44:45Z'
  support: supports
  summary: The initial separation yielded two activity peaks. Table I follows the
    earlier one. The authors report similar behavior after further separation and
    leave the origin of the two peaks unclear. Figure 2 is dark in this copy. The
    mass estimate relies on the accompanying text.
  snapshot_sha256: 630339306fd7c88f5871cd6f3fc45f85e06c62e78200ae9e49227999e4f19b6a
- evidence_id: metal
  kind: primary_source
  reference: DOI:10.1016/0014-5793(93)81566-i
  locator: Section 3.3, Table III and Table IV on page 194, discussion on page 195
  accessed_at: '2026-12-26T21:44:45Z'
  support: supports
  summary: Table III compares activity to the untreated preparation. The chelated
    preparation retains a reading of 4 against 100. Three metal additions after dialysis
    give readings of 114, 79 and 118. Table IV uses the cystinyl substrate as its
    reference for different substrate rates.
  snapshot_sha256: 630339306fd7c88f5871cd6f3fc45f85e06c62e78200ae9e49227999e4f19b6a
- evidence_id: abstract
  kind: primary_source
  reference: DOI:10.1016/0014-5793(93)81566-i
  locator: PMID 8482390, indexed scientific abstract
  accessed_at: '2026-12-26T21:44:45Z'
  support: supports
  summary: The abstract describes chelation as abolishing activity. Table III gives
    the residual reading. Two representations of a single experiment provide the wording
    and the numbers.
  snapshot_sha256: 3398c50a3a4d8ba573a0516d1380044f0ec9cafcf77d19916b27e95c4a0a0214
- evidence_id: names
  kind: primary_source
  reference: DOI:10.1016/0014-5793(93)81566-i
  locator: Page 191, Introduction. Page 194, section 3.6. Page 195, left column.
  accessed_at: '2026-12-26T21:44:45Z'
  support: supports
  summary: The authors propose yscI for LAP IV and yscII for LAP I. They detect activity
    in yeast that lacks yscII. The Roman numerals in the printed article differ from
    the digit substitutions in the text extraction. The authors cannot assign yscXVI
    to a known enzyme.
  snapshot_sha256: 630339306fd7c88f5871cd6f3fc45f85e06c62e78200ae9e49227999e4f19b6a
- evidence_id: location
  kind: primary_source
  reference: DOI:10.1016/0014-5793(93)81566-i
  locator: Section 3.6, final paragraph, page 194
  accessed_at: '2026-12-26T21:44:45Z'
  support: supports
  summary: The vacuoles contained less than 2% of the activity in the lysate. The
    authors infer that yscXVI acts outside the vacuole. This ratio compares enzyme
    activity in fractions, without tracing a particular sequence.
  snapshot_sha256: 630339306fd7c88f5871cd6f3fc45f85e06c62e78200ae9e49227999e4f19b6a
- evidence_id: protein
  kind: authority
  reference: UniProtKB:P14904
  locator: Archived entry version 219, sequence 2, genes and citation for PMID 2689224
  accessed_at: '2026-12-26T21:44:45Z'
  support: context_only
  summary: The S288C entry associates APE1 with the aliases LAP4 and YSC1 and with
    transport to the vacuole. The title of the cited gene study names yscI. The entry
    supplies no assignment of yscXVI to APE1.
  snapshot_sha256: 0e77b8b47e9089614096bba4e959c57828aed6ab7fca3c0821d8679aa67efe90
- evidence_id: namesearch
  kind: search
  reference: https://rest.uniprot.org/uniprotkb/search?query=%28lit_pubmed%3A8482390%29%20OR%20%28protein_name%3A%22yscXVI%22%29&format=json&size=500
  locator: Archived results and suggestions
  accessed_at: '2026-12-26T21:44:45Z'
  support: context_only
  summary: The archived response contains no records for that query. A suggestion
    with a different numeral cannot establish an alias.
  snapshot_sha256: c06b4f58409ec1ba5a9872b6fea6ff4dca176d5ccdba992d433e6075123d8999
  search_scope: Stored UniProtKB search for PMID 8482390 or the exact protein name
    yscXVI. No live lookup.
- evidence_id: taxon
  kind: authority
  reference: NCBI Taxonomy 2026-07-12
  locator: NCBITaxon:4932 and NCBITaxon:559292
  accessed_at: '2026-12-26T21:44:45Z'
  support: supports
  summary: The reference strain S288C belongs to the yeast species. Searching 967
    values from 316 direct child taxa found neither yeast strain name from the 1993
    paper. The species is the retained taxonomic anchor.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: search
  kind: search
  reference: Local evidence inventory and catalog
  locator: Historical names, gene aliases, accession, citation identifiers and OCR
    variants
  accessed_at: '2026-12-26T21:44:45Z'
  support: context_only
  summary: The archived yscXVI paper, indexed abstract and protein searches were recovered.
    The extra library match was a bibliography entry about mitochondrial translocation.
    No checked match supplied a sequence identification for the active preparation.
  snapshot_sha256: 5497ee5da8e265a31ebd5bcc8e9a2eb27c7e72efc99c4a2da00b95eeddfaaf31
  search_scope: Searched text layers of 4,966 retained worktree documents, including
    ignored material, and 1,487 additional cached catalog objects. No fresh OCR, uncached
    objects, unsupported formats or outside retrieval.
assessments:
- assessment_id: reporter
  area: identity
  topic: What did the activity measurement detect?
  outcome: supported
  summary: The assay follows release of 4-nitroaniline. The reference for Table IV
    is the rate on cystinyl-4-nitroanilide. It cannot establish the number of bonds
    cleaved per molecule or activity on the commercial naphthylamide.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - record
  - source
  - metal
- assessment_id: taxa
  area: grounding
  topic: Which strain supplied the enzyme?
  outcome: supported
  summary: Only FABYSD-17C supplied the purified preparation. The control YHH26 and
    the S288C reference entry serve different purposes. Retain the organism at species
    rank.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - record
  - source
  - names
  - taxon
  - protein
- assessment_id: response
  area: evidence
  topic: What explains recovery of activity?
  outcome: supported
  summary: The chelator and metal comparisons support the dependence of the preparation
    on metal ions. The authors did not establish the physiological metal. The small
    residual signal in Table III is important when reading the abstract.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - source
  - metal
  - abstract
- assessment_id: alternatives
  area: scope
  topic: Which candidate did the strain comparison exclude?
  outcome: supported
  summary: The authors exclude yscII on the basis of activity in YHH26. The comparison
    leaves yscI unresolved. The fractionation observation and the P14904 annotation
    are not a direct comparison of purified protein sequences.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - names
  - location
  - protein
  - separation
- assessment_id: cause
  area: graph
  topic: Can the yeast reaction be assigned to a protein sequence?
  outcome: unknown
  summary: The biochemical evidence supports reporter cleavage. A specific sequence
    remains unresolved. No causal edge, proxy sequence or protein example was added.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - previous
  - record
  - separation
  - metal
  - namesearch
  - search
  - protein
findings:
- finding_id: protein
  issue_key: cystine-arylamidase-protein-and-reporter-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Positive turnover still lacks an eligible sequence assignment
  description: The yscXVI preparation releases 4-nitroaniline and responds to metal
    chelation. The strain comparison excludes yscII. None of this identifies a protein
    sequence responsible for the yeast measurement.
  target_ids:
  - traitmech:000147
  field_paths:
  - causal_graphs
  - discussions#cystine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - previous
  - source
  - names
  - metal
  - protein
  - namesearch
  - search
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: verify-positive
  description: Review direct evidence linking the exact protein to a positive measurement
    with an identified cystinyl reporter.
  finding_ids:
  - protein
  target_ids:
  - traitmech:000147
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the measured protein sequence and source taxon against a qualifying accession
    and the positive primary observation.
  - Limit the reaction to demonstrated cleavage. Require independent evidence before
    assigning the commercial substrate structure or explaining activity in diagnostic
    isolates.
links:
- research/cystine_arylamidase_activity-yscxvi-sources-2026-12-26.json
- research/cystine_arylamidase_activity-yscxvi-research-2026-12-26.md
- history/records/cystine_arylamidase_activity/2026-12-26T213922Z-codex-6bd626.yaml
- research/cystine_arylamidase_activity-reporter-sources-2026-12-26.json
- research/cystine_arylamidase_activity-reagent-research-2026-12-26.md
- reviews/structured/20261226T180509Z-cystine-reagent-evidence/review.yaml
- history/records/cystine_arylamidase_activity/2026-12-26T175944Z-codex-cf76aa.yaml
limitations:
- The measured product is 4-nitroaniline. The signal gives no count of bonds cleaved
  per molecule and no measurement on the commercial naphthylamide.
- The original article does not establish which ion is bound in the cell, which sequence
  produced the activity, or whether the two early activity peaks represent distinct
  proteins.
- The strain comparison addresses yscII. The paper did not exclude yscI by testing
  a strain deficient in it. The taxonomic lookup covered the direct children of the
  yeast species in one snapshot.
- The yeast entry and name searches are archived responses. They do not rule out later
  assignments. The other taxon and assay evidence on this record was outside this
  review.
tags:
- microbiology
- enzyme-activity
- reporter
- physiology
```
