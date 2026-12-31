# What can external mycelium tell us about branching on a runner?

- Review: 20261228T112548Z-runner-mycelium-and-branch-clusters
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T11:12:08Z
- Finished UTC: 2026-12-28T11:25:48Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

For RiSte11 and RiPbs2, mean expression in external mycelium falls between the averages for colonized roots and arbuscules. Both host and tissue change across this comparison. The external samples reveal neither where nor when a new fork forms.

## Scope And Provenance

Evaluate whether Wang et al. connect the proteins in the arbuscule graph to successive forks in a branched absorbing structure.

Selection: One graphless fungal trait with an expression measurement from the relevant external compartment.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 2e387a3a26dc9a40b1c9ec4a813a6907a96b78e6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000665 | data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml | maintained | fungal branched absorbing structure formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| initial validation | passed | True | traitmech:000665 | LinkML validated the original record. |
| initial strict | passed | True | traitmech:000665 | Strict validation accepted the original record. |
| initial tests | passed | True | traitmech:000665 | All 337 tests in the initial selection passed. |
| tissue comparison | passed | True | traitmech:000665 | Checked 51 printed expression values against the heatmap colors, verified three sequence matches and compared the external means with two groups of root samples on the displayed scale. |
| entry checks | passed | True | traitmech:000665 | Located the new excerpt in both the legend and methods. The private trial rejected a missing citation and an invalid evidence rating. |
| corpus validation | passed | True | traitmech:000665 | Strict validation found zero errors in 1,130 records. |
| exact synonyms | passed | True | traitmech:000665 | Checked exact synonyms against the pinned local ontology. The report is unchanged. |
| pathway links | passed | True | traitmech:000665 | Checked 20 links to pathway context. |
| proposed links | passed | True | traitmech:000665 | The dry run proposed no record changes. |
| graph structure | passed | True | traitmech:000665 | All nine structural warnings were on the existing baseline. |
| protein taxa | passed | True | traitmech:000665 | Of 1,040 audited graphs, 431 passed protein checks, 31 qualified as physical mechanisms, 577 were nonmechanistic and one was protected. There were no new graphs. |
| predicate domains | passed | True | traitmech:000665 | The predicate audit found no domain or range issues. |
| evidence snippets | passed | True | traitmech:000665 | All 611 findings were on the baseline. None was for this record. |
| uniprot | passed | True | traitmech:000665 | The UniProt audit retained the previous report. |
| node grounding | passed | True | traitmech:000665 | The dry run proposed no changes to node grounding. |
| predicate grounding | passed | True | traitmech:000665 | The dry run proposed no changes to predicate grounding. |
| proposals | passed | True | traitmech:000665 | All 616 proposed records passed the citation audit. |
| biolink | passed | True | traitmech:000665 | Biolink coverage was unchanged. |
| pages | passed | True | traitmech:000665 | Checked the updated trait page and verified that only the selected record changed in the export of 1,130 traits. |
| priority | passed | True | traitmech:000665 | The priority rows are unchanged. The recommendation for this trait is still to build a graph. |
| discussions | passed | True | traitmech:000665 | Only the open discussion on cluster formation changed in the export of 1,111 discussions. |
| history | passed | True | traitmech:000665 | The new event and record history passed validation. |
| products | passed | True | traitmech:000665 | The offline mapping check accepted 362 canonical labels, one synonym and one exception. It skipped 122 pairs without an adapter. |
| writers | passed | True | traitmech:000665 | The maintained writer audit completed. The edit used the guarded writer and curation history helper. |
| validation | passed | True | traitmech:000665 | LinkML validated the revised record. |
| dashboard | passed | True | traitmech:000665 | Regenerated the QC dashboard. The latest curation time changed. |
| focused tests | passed | True | traitmech:000665 | All 418 focused tests passed. |
| history recheck | passed | True | traitmech:000665 | History validation passed again after regeneration. |
| strict recheck | passed | True | traitmech:000665 | Strict validation accepted the revised record. |
| canonical | passed | True | traitmech:000665 | The structural check of canonical examples completed. Taxonomic resolution was checked separately. |
| local taxonomy | passed | True | traitmech:000665 | The pinned taxonomy resolved all 1,001 examples. The set of audit findings is unchanged. |
| qc | passed | True | traitmech:000665 | Repository QC passed on the curation commit. The source audit reported two existing warnings about ENIGMA licences. |

## Scientific And Domain Assessments

### Which material was sampled outside the root?

scope: supported. Targets: traitmech:000665.

ERM covers external mycelium. A developing cluster, a runner tip and a mature cluster have no separate readings. The record correctly limits the observation to its sampled compartment.

### How many external values can be read for each row?

provenance: supported. Targets: traitmech:000665.

The figure labels two external columns. Its numbering gives no basis for adding a third observation or inferring why ERM-2 is absent. The legend and methods describe one set of samples.

### Do the figure labels match the proteins in the related graph?

grounding: supported. Targets: traitmech:000665.

The accession and sequence checks agree for RiSte11, RiPbs2 and RiHog1. This identifies the rows without establishing the location or activity of a protein in a branching hypha.

### Does the choice of root tissue affect the comparison?

quantity: supported. Targets: traitmech:000665.

For RiSte11 the external mean of 3.20 falls between 2.77 in arbuscules and 4.23 in colonized roots. For RiPbs2 the corresponding means are 6.95, 6.73 and 7.80. RiHog1 is higher in the external columns on average than in either internal group. The signs persist across rounding to the displayed precision.

### Does the arithmetic imply that the fungus regulates RiPbs2 differently in these samples?

evidence: unknown. Targets: traitmech:000665.

The authors describe broadly uniform expression. Ordering arithmetic means of the rounded readings is compatible with that description. It establishes neither statistical significance nor a change in protein activity. Figure 2 concerns a separate comparison.

### Can the expression differences be attributed to tissue alone?

consistency: unknown. Targets: traitmech:000665.

The external and internal samples differ in host plant as well as tissue. The plotted values do not separate the effects of those two factors.

### What initiates the repeated forks on a runner?

graph: unknown. Targets: traitmech:000665.

The measurements do not connect any of the three proteins to the place and time of the first fork or to subsequent divisions there. A role in arbuscule development cannot establish that sequence outside a root. The graph remains open.

## Findings

### forks: What initiates repeated forks within an absorbing structure remains open

major / open / confirmed; issue key: fungal-bas-formation-and-function.

The external measurements do not distinguish the onset of branching. The direction of two expression comparisons depends on the reference tissue. Protein identity and the evidence from arbuscules leave the cause of repeated forks on a runner unresolved.

## Recommended Actions And Acceptance Checks

### check-forks

Review direct observations linking a local event to successive forks within a cluster on one runner.

- Distinguish the runner, the branches arising from it and later forks within a cluster.
- Check whether the proposed driver accounts for local division into progressively finer hyphae in the cited fungus.
- Check the order of events at the junction to distinguish tip division from fusion. Separate a cause of division from uptake that is first visible in a developed branch.
- Check whether locations are measured along one runner or within a single group of branches. Verify the order of events within one isolate.
- Require evidence specific to cluster formation before assigning a role to any of these proteins. Check whether the evidence distinguishes host effects from tissue effects and expression from protein activity.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml; Definition, canonical example and discussion fungal-bas-formation-and-function | supports | The phenotype is a local group of successively finer branches on a runner outside the root. The record keeps the explanation for repeated forks open. |
| figure | DOI:10.1111/pbi.14006; Appendix S1, page 3, Figure S3, column headings, legend and first three rows | supports | The authors show two external samples, ERM-1 and ERM-3. The three Myc columns represent colonized roots. The three Arb columns represent arbuscules. No column identifies an absorbing structure. |
| methods | DOI:10.1111/pbi.14006; Appendix S1, Supporting Methods S1, pages 21–22 | supports | The external mycelium came from carrot root culture. Both groups of internal samples in this comparison came from Medicago truncatula. These methods and the figure report the same study. |
| article | DOI:10.1111/pbi.14006; Wang et al., Results, paragraph describing Figure S3 and the separate measurements in Figure 2 | context_only | The authors describe RiPbs2 expression as uniform across spores, mycorrhizal roots and external mycelium. Their subsequent PCR comparison includes a different host, Astragalus sinicus. |
| refseq | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi; Protein versions XP_025172837.1, XP_025178881.1 and XP_025185210.1, locus tags and ORIGIN sequences | supports | The accessions in the three rows identify reference proteins of 680, 351 and 359 residues. |
| uniprot | https://rest.uniprot.org/uniprotkb/search; Rhizophagus irregularis entries A0ACH0H0F8, A0ACH0HG21 and A0ACH0HJJ9, RefSeq links and sequences | supports | Each complete sequence matches its corresponding reference protein. The entries identify the proteins used in the arbuscule graph. |
| values | research/fungal_branched_absorbing_structure_formation-tissues-sources-2026-12-28.json; comparison, sample_labels and checked_proteins | supports | On the printed scale the external averages are 3.20 for RiSte11, 6.95 for RiPbs2 and 8.15 for RiHog1. The source inventory gives all 51 values for the three rows. |
| arbuscule | data/traits/morphology/fungal_arbuscule_formation.yaml; Graph fungal_arbuscule_formation_hog1 and protein examples | context_only | The neighboring graph links these proteins to arbuscule development or persistence within roots. That structure occupies a different part of the fungus. |
| prior | reviews/structured/20261227T220445Z-gigaspora-branch-sites/review.yaml; Open finding on successive forks | context_only | Earlier observations of branches at distinct sites and a stained branch wall did not establish what initiates successive forks within a cluster. |

## Limits And Additional Notes

- Displayed values are descriptive. The comparison uses rounded values on the plotted scale, without raw count data, an estimate of uncertainty or an assumption of independent replicates.
- A match to reference sequences cannot identify the protein abundance or enzyme activity at a branch site.
- The expression data neither show that any protein causes branching nor rule out a contribution to it.
- This was a self-review of locally archived sources. The article and its supplement are one publication. The protein databases establish sequence identity only. The product check used offline adapters and left 122 pairs unchecked.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T112548Z-runner-mycelium-and-branch-clusters
kind: record
repository: CultureBotAI/TraitMech
title: What can external mycelium tell us about branching on a runner?
started_at: '2026-12-28T11:12:08Z'
finished_at: '2026-12-28T11:25:48Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the figure, methods, protein sequences and
    updated discussion against the archived sources.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: For RiSte11 and RiPbs2, mean expression in external mycelium falls between
  the averages for colonized roots and arbuscules. Both host and tissue change across
  this comparison. The external samples reveal neither where nor when a new fork forms.
scope:
  description: Evaluate whether Wang et al. connect the proteins in the arbuscule
    graph to successive forks in a branched absorbing structure.
  selection: One graphless fungal trait with an expression measurement from the relevant
    external compartment.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000665
  exclusions:
  - target: Arbuscule development inside roots
    reason: The arbuscule graph was checked for the scope and identity of its protein
      examples. Its full mechanism was outside this review.
source:
  git_revision: 2e387a3a26dc9a40b1c9ec4a813a6907a96b78e6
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
    sha256: 4d2a36956af9a06eb25445af5be0044e96fd25c8b8971c75806595adba7650c5
    role: context
  - path: app/dashboard/priority.html
    sha256: 83f15102edcff7662df8fd4a9e2c3f466da2d8c1b29842c78c3e93769ee77011
    role: context
  - path: app/dashboard/priority.json
    sha256: 57835c991cbe74ec4c79833c8c470b3ca54202e35ae1367bb9cb5fb693694225
    role: context
  - path: app/discussions/data.js
    sha256: 8656be6fce1d02c625f64e6b685f0a71bb02f69f4b752b20bec3911855835485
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
    sha256: 2b6d26a69f6e5bd331f22ca1cf5f861aa17409c0ffedf4b3e59d1b78f64d0cff
    role: context
  - path: data/traits/morphology/fungal_arbuscule_formation.yaml
    sha256: 2ca6f34fa89d26765f09149f3a5a5f80d5c56ccab95e52e6dc18ebd41e1acf79
    role: context
  - path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
    sha256: e8b21e8933ef5c09cdad899e2773b9496b73f5619b5e846d0cacc212aebcfc2c
    role: context
  - path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    sha256: 9fbfb2253ae5806081854e9b38995f1b9e9a8f7d02c5cd01cbe62cd49ea106b0
    role: target
  - path: data/traits/physiology/thigmotropism.yaml
    sha256: 1261439153ebe2926becb5fa3da6e7ee1d657d0952fdc8b49409226b69ec661e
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
  - path: history/records/fungal_arbuscule_formation/2026-10-07T132515Z-codex-7af269.yaml
    sha256: d441f81886d2c4ee4df02df07b5fb7bec206dd422e0e7deb93b26cd4085d2757
    role: context
  - path: history/records/fungal_arbuscule_formation/2026-12-14T210911Z-codex-545b34.yaml
    sha256: ba62b55172dd3668df0ca003feeaa80fb16fe0618683ed74924a05e50e00e913
    role: context
  - path: history/records/fungal_arbuscule_formation/2026-12-27T214658Z-codex-8833e9.yaml
    sha256: 2754f76472b72ccf2cf5996b99e8e89698ed65825c70881aad4c8ec886ee65e1
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-10-07T142414Z-codex-636fb7.yaml
    sha256: 75da0e2990ce13f8cb0e4eb14c0aeee6991a807e6eb2ef5a1c8f4caf2cd86866
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-12-14T225646Z-codex-d015a7.yaml
    sha256: a7eadcfa1d89514e2f42736e53c173d5e33f7dc98a80014abdb91885109e085a
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-12-26T144216Z-codex-d0e450.yaml
    sha256: 8360aa7a873172f4043279cc3d5696cd03e41aaff500f161d3c821c487f76b59
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-12-27T002259Z-codex-34b63e.yaml
    sha256: 7fac475d0462c18e3d6a9c1a8ecd4db471e773aa492e243f941abca85f54a7f3
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-12-27T192313Z-codex-c7d806.yaml
    sha256: 87ad568c49c420801e3f5f9ad9d7b98b6e189836f22e15d19855cb24d6b34d9b
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-12-27T215847Z-codex-56647d.yaml
    sha256: b4901c8cdece9fa36aecb8507e494425bf507798a3c3d3b6a0000687c71257b2
    role: context
  - path: history/records/fungal_branched_absorbing_structure_formation/2026-12-28T111924Z-codex-48733c.yaml
    sha256: 7b2f762081124dfc56c03a768f76605fb8ad0b509fbd89685cfd621741e6140f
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
    sha256: d9d07028199f28eb45bbd661a3a97ec65d9c0dd341e752654642fc212d04294f
    role: context
  - path: pages/category/ecology.html
    sha256: a931b67f6170211f923bb5a0d87a08b33dfabaa5b1bacef4e1fe1880cdcb6f7d
    role: context
  - path: pages/category/environment.html
    sha256: 9e453c50dcdba6b6972b139cf14622d3e42b1e77f1e539d03c6f002a8f50255b
    role: context
  - path: pages/category/genomics.html
    sha256: 7d898c249dacbaca07848a8db4a295acb6b12e4f5f0e61b489575ececf06d26a
    role: context
  - path: pages/category/metabolism.html
    sha256: 77e7785478dac8605845c7d951de4d16ed01966435c4ed4140e84437831c6385
    role: context
  - path: pages/category/morphology.html
    sha256: 77514646f073d981738aa7a6fe9339ee48a14b5e9c524fd6986f4e3a828209d8
    role: context
  - path: pages/category/observation.html
    sha256: 990fe2af9948d0e78c6720c00f40d5aa5a6fa87e980b39d8f756497298086835
    role: context
  - path: pages/category/other.html
    sha256: d41552f5a93e0b5cd6858153a66094789b77da206f4d26a9a47fa502ed172d4e
    role: context
  - path: pages/category/physiology.html
    sha256: 6c87031596a051e5ffa7bc303e2bc99175d0d3907863cd546e0f98709660a56b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: d6653eed2815b53e7eb803cc08e4e5adaca0be428a0462872d6ee0cba312b32b
    role: context
  - path: pages/category/upper.html
    sha256: bf9ff4f9b827d33ad058fc0e19af64134da8952c96e43804d1ad370114e555fb
    role: context
  - path: pages/data/traits.json
    sha256: a9754daed2d449889ffb5e58d921b1b278dc3e09c8bc231ad9da40cdf7e0e326
    role: context
  - path: pages/graph.html
    sha256: 69b1a1737361874e0233c24c62af431516d58ae91fc4a066e668e22ec45cee33
    role: context
  - path: pages/index.html
    sha256: 6639baf0400003eddbddda5ab27406e251d3fdbe24c781b3bc6b66b861dda0ea
    role: context
  - path: pages/map.html
    sha256: cabbe371f5ce333842238cb05179f78c2d5f5cddbea30b32bf236414c82140e5
    role: context
  - path: pages/sequence-map.html
    sha256: 915f3cda4bf9586306b1dedfa7f83ae5b8bf4bfc9ea2051d5272bd9313f80ba1
    role: context
  - path: pages/traits/morphology/fungal_branched_absorbing_structure_formation.html
    sha256: cf8370fd6b66addf685c2e2fba9995b61897a2871f83bf8021aae77ad08bf771
    role: context
  - path: pages/umap.html
    sha256: ea3f45703ef2fb13be514fb6a1bbf957dbf83d02f183a3a4cfa2ad6ffefd541b
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 870f0c84faf28e4abbe0af295373dd81f785e7c5723c4cf5ccf5d5ba1a13725f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e56a39bf195d4846fe2fce25a8224bf6ec43a5f6d6d5f9b05d730474bb01f6a2
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 91eb059c7e386306310e263aac934a09ae5ae619b86c99c4c1552140ff7a1a65
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/fungal_arbuscule_formation-causal-research-2026-12-14.md
    sha256: bce6e4ba96286cecc1edf60879b7ed7864b0ef27499574288050092f3d4c3c78
    role: context
  - path: research/fungal_arbuscule_formation-causal-sources-2026-12-14.json
    sha256: ed50cd5c8d89ebe66286015fc36b4f11e96e662bb9014b0bf22c94e6aa015e7b
    role: context
  - path: research/fungal_arbuscule_formation-compartments-research-2026-12-27.md
    sha256: 946c513505d3f3dc20a83195daca930940a2b761560b919fb71ad676014a7983
    role: context
  - path: research/fungal_arbuscule_formation-compartments-sources-2026-12-27.json
    sha256: 53d068ee52ac115b205c3a44594bd5295a16993be977b02cf71410fd232194c6
    role: context
  - path: research/fungal_auxiliary_cell_formation-media-research-2026-12-26.md
    sha256: a35073fb2c35baf3d5de85ee862b47e9cfde457f66e427e65078e5efd98557ae
    role: context
  - path: research/fungal_auxiliary_cell_formation-media-sources-2026-12-26.json
    sha256: 49229cc143d659002289c062c9f78ebdc786de37f1390de2083e807574100e96
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-branching-research-2026-12-26.md
    sha256: a4ff4fa068c037982d64e0652d3dd5957b5171581cf5b3eb13fe4eefcacc8ff9
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-branching-sources-2026-12-26.json
    sha256: fe6f7236078e2b89a04aa1682017d377400a3689ad527823cce91e4fc53177dd
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-causal-research-2026-12-14.md
    sha256: 945857273a448c13d0f3bf9ec66a1dc9ca7001756c9294df15a1394c704c754c
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-causal-sources-2026-12-14.json
    sha256: 0f8f90aa14dfa2812c57fe775e4d6047e758f0885dbd0fc4f32e6a1b66bbab3a
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-comparisons-research-2026-12-27.md
    sha256: 7cdba71254f167f8e067a9324f6b9226bbc16c5af4a6ceb05875a831e35b00a3
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-comparisons-sources-2026-12-27.json
    sha256: fd3d358cbb759bce9f2eb7f1b413cf900a7177f74b3fa54313b016400795e076
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-measurements-research-2026-12-27.md
    sha256: 769c6fb0aba65e93e0abecab5b4cce58808ef9e08e2315f0be4ac306f32e1c9a
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-measurements-sources-2026-12-27.json
    sha256: ed217330e54e6a96fcc898094d96b9ea00880bcacc90ef84326df76d573e79cc
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-mechanism-followup-2026-12-18.json
    sha256: df21366a0b3eb16759c50b094c71b1dbe485ebc8625025c39314a64095386124
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-mechanism-followup-2026-12-18.md
    sha256: 5966f6164f0fe8f9a0b287af214b4fabeabc51751001e5171f279181dc93bec7
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-sites-research-2026-12-27.md
    sha256: 109705488f3bbe3cbdf0ceb047af3ef5de3289529bc2f8ff15e2788ea1083626
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-sites-sources-2026-12-27.json
    sha256: 988966d3eb57efe129856b7a2a3cd6689683941ebab427c64a86a96deaa9c81b
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-tissues-research-2026-12-28.md
    sha256: 6d6f174320cc8a89a1636eb191aa8912b183f13f04920203c5df9d753d5d7b2a
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-tissues-sources-2026-12-28.json
    sha256: 2a3b2d9e37c404f3c14500c9d6f0ccc70ea94bafce2c297ec770c4a5e927fd8b
    role: context
  - path: research/positive_autotropism-causal-sources-2026-12-15.json
    sha256: 03b3f8348c56da9d7e80bc5d9f08403a7f332f44c20d527ca22ccb9be542009b
    role: context
  - path: reviews/structured/20261214T231759Z-bas-formation-context-and-protein-gap/review.md
    sha256: 57d41fcf22dc23b85aae62524fd443402d86b610c4441158a6f0eff234489e49
    role: context
  - path: reviews/structured/20261214T231759Z-bas-formation-context-and-protein-gap/review.yaml
    sha256: aa249757076e62052d92092092309751c1f40a1bcf73017ca35a22ef80881342
    role: context
  - path: reviews/structured/20261226T144732Z-branch-clusters-on-runner-hyphae/review.md
    sha256: 502a4e58f8179c6713a1a7247a490e82508213b163a35bc96830880659e13ad6
    role: context
  - path: reviews/structured/20261226T144732Z-branch-clusters-on-runner-hyphae/review.yaml
    sha256: eab4a4354c85ac0198040bc096d9c1a98205fc72cf0e10143106758601bbd0ab
    role: context
  - path: reviews/structured/20261227T002829Z-runner-forks-and-root-markers/review.md
    sha256: 3ca026386dce36bbe3df08f224c108a86625ac674a1b20048511baf704d34118
    role: context
  - path: reviews/structured/20261227T002829Z-runner-forks-and-root-markers/review.yaml
    sha256: 2b27b43e67c65681ceafb76259829d5b39dcb4c7b86f776cd5f9ce346fb5b4aa
    role: context
  - path: reviews/structured/20261227T192920Z-absorbing-branches-and-fusion/review.md
    sha256: 6c4491e162429f0b54c32bacae8588402aa5a6ee9d0be8baf68a65037ff2fbef
    role: context
  - path: reviews/structured/20261227T192920Z-absorbing-branches-and-fusion/review.yaml
    sha256: e7c3936fb89f1f2dd3a0aa48b7619cad7ac99ce53eef3d20137063df22d95c20
    role: context
  - path: reviews/structured/20261227T220445Z-gigaspora-branch-sites/review.md
    sha256: c7e348e4a20f8ec7fed1cc04b5e8f6e22a6bb3c3fa55f35b5323e21cd3dfd6ad
    role: context
  - path: reviews/structured/20261227T220445Z-gigaspora-branch-sites/review.yaml
    sha256: b4ffd10fbc80b2a8a12d7465aa6c3091cb563b59df6d9fa259f5fbd17b999821
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_fungal_branched_absorbing_structure_formation_trait.py
    sha256: 886d85e096bd9a24a3ac145a27c87c30f6c964691b8a42eb4096f8ebf77c59cd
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
  - path: scripts/new_history_record.py
    sha256: 9de876ee7355618cfb3be6204c77cb435d2d09defd7b2c05645b41182230a641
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
  - path: scripts/validate_history_links.py
    sha256: 901ec90b22532aa1e5c8d7fefed544b492382377823ac113841eb8d83a818def
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
    role: context
  - path: scripts/validate_strict.py
    sha256: 0c72c0bd402e1aaf3ca5421c4b4f3fa02cfcb991f6af9da9a52f370b5373adf8
    role: context
  - path: scripts/verify_snippets.py
    sha256: 721c1c5f5ef975c0f12c156fe2826dca5c2da109d6813175bb013b0512f94c1a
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
  - path: tests/test_add_fungal_branched_absorbing_structure_formation_trait.py
    sha256: ed7f97a1cf738d0bda4900c431ff7bb55052302e3cfc841ae0680091b420fdb4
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
  - path: tests/test_new_history_record.py
    sha256: 16787978d841ab9f0090082a1c80f3c519da283bcf7d20500fa695b37121dd96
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
  - path: tests/test_validate_history_links.py
    sha256: 3292b187a91232f4d79cf96226cbb4851d481e79821270576583950323fd7d63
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
  target_id: traitmech:000665
  path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  label: fungal branched absorbing structure formation
  ownership_note: Check the source and tissue identity of the supplementary measurements
    in Rhizophagus and determine whether they connect a triggering event to successive
    forks on a runner.
checks:
- check_id: initial-validation
  name: initial validation
  status: passed
  required: true
  summary: LinkML validated the original record.
  target_ids:
  - traitmech:000665
  command: just validate data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-strict
  name: initial strict
  status: passed
  required: true
  summary: Strict validation accepted the original record.
  target_ids:
  - traitmech:000665
  command: just validate-strict data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: initial-tests
  name: initial tests
  status: passed
  required: true
  summary: All 337 tests in the initial selection passed.
  target_ids:
  - traitmech:000665
  command: uv run --offline pytest -q --tb=short tests/test_validate_strict.py tests/test_audit_uniprot_grounding.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_predicate_domains.py
    tests/test_audit_discussion_anchors.py tests/test_audit_evidence_snippets.py tests/test_verify_snippets.py
    tests/test_audit_causal_graphs.py tests/test_physical_mechanism.py tests/test_audit_graph_protein_taxa.py
    tests/test_audit_canonical_examples.py tests/test_write_validated_round_trip.py
    tests/test_curation_event.py
  exit_code: 0
  expected_exit_code: 0
- check_id: tissue-comparison
  name: tissue comparison
  status: passed
  required: true
  summary: Checked 51 printed expression values against the heatmap colors, verified
    three sequence matches and compared the external means with two groups of root
    samples on the displayed scale.
  target_ids:
  - traitmech:000665
  command: python "$REVIEW_WORK/quantify.py" --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: entry-checks
  name: entry checks
  status: passed
  required: true
  summary: Located the new excerpt in both the legend and methods. The private trial
    rejected a missing citation and an invalid evidence rating.
  target_ids:
  - traitmech:000665
  command: python "$REVIEW_WORK/curate.py" test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: corpus-validation
  name: corpus validation
  status: passed
  required: true
  summary: Strict validation found zero errors in 1,130 records.
  target_ids:
  - traitmech:000665
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: exact-synonyms
  name: exact synonyms
  status: passed
  required: true
  summary: Checked exact synonyms against the pinned local ontology. The report is
    unchanged.
  target_ids:
  - traitmech:000665
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: pathway-links
  name: pathway links
  status: passed
  required: true
  summary: Checked 20 links to pathway context.
  target_ids:
  - traitmech:000665
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: proposed-links
  name: proposed links
  status: passed
  required: true
  summary: The dry run proposed no record changes.
  target_ids:
  - traitmech:000665
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: graph-structure
  name: graph structure
  status: passed
  required: true
  summary: All nine structural warnings were on the existing baseline.
  target_ids:
  - traitmech:000665
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: protein-taxa
  name: protein taxa
  status: passed
  required: true
  summary: Of 1,040 audited graphs, 431 passed protein checks, 31 qualified as physical
    mechanisms, 577 were nonmechanistic and one was protected. There were no new graphs.
  target_ids:
  - traitmech:000665
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: predicate-domains
  name: predicate domains
  status: passed
  required: true
  summary: The predicate audit found no domain or range issues.
  target_ids:
  - traitmech:000665
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: evidence-snippets
  name: evidence snippets
  status: passed
  required: true
  summary: All 611 findings were on the baseline. None was for this record.
  target_ids:
  - traitmech:000665
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: uniprot
  name: uniprot
  status: passed
  required: true
  summary: The UniProt audit retained the previous report.
  target_ids:
  - traitmech:000665
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: node-grounding
  name: node grounding
  status: passed
  required: true
  summary: The dry run proposed no changes to node grounding.
  target_ids:
  - traitmech:000665
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: predicate-grounding
  name: predicate grounding
  status: passed
  required: true
  summary: The dry run proposed no changes to predicate grounding.
  target_ids:
  - traitmech:000665
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: proposals
  name: proposals
  status: passed
  required: true
  summary: All 616 proposed records passed the citation audit.
  target_ids:
  - traitmech:000665
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: biolink
  name: biolink
  status: passed
  required: true
  summary: Biolink coverage was unchanged.
  target_ids:
  - traitmech:000665
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: pages
  name: pages
  status: passed
  required: true
  summary: Checked the updated trait page and verified that only the selected record
    changed in the export of 1,130 traits.
  target_ids:
  - traitmech:000665
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: priority
  name: priority
  status: passed
  required: true
  summary: The priority rows are unchanged. The recommendation for this trait is still
    to build a graph.
  target_ids:
  - traitmech:000665
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: discussions
  name: discussions
  status: passed
  required: true
  summary: Only the open discussion on cluster formation changed in the export of
    1,111 discussions.
  target_ids:
  - traitmech:000665
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: history
  name: history
  status: passed
  required: true
  summary: The new event and record history passed validation.
  target_ids:
  - traitmech:000665
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: products
  name: products
  status: passed
  required: true
  summary: The offline mapping check accepted 362 canonical labels, one synonym and
    one exception. It skipped 122 pairs without an adapter.
  target_ids:
  - traitmech:000665
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: writers
  name: writers
  status: passed
  required: true
  summary: The maintained writer audit completed. The edit used the guarded writer
    and curation history helper.
  target_ids:
  - traitmech:000665
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: validation
  name: validation
  status: passed
  required: true
  summary: LinkML validated the revised record.
  target_ids:
  - traitmech:000665
  command: just validate data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: dashboard
  name: dashboard
  status: passed
  required: true
  summary: Regenerated the QC dashboard. The latest curation time changed.
  target_ids:
  - traitmech:000665
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 418 focused tests passed.
  target_ids:
  - traitmech:000665
  command: uv run --offline pytest -q --tb=short tests/test_curation_event.py tests/test_new_history_record.py
    tests/test_validate_history_links.py tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py
    tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py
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
  summary: History validation passed again after regeneration.
  target_ids:
  - traitmech:000665
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Strict validation accepted the revised record.
  target_ids:
  - traitmech:000665
  command: just validate-strict data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical
  name: canonical
  status: passed
  required: true
  summary: The structural check of canonical examples completed. Taxonomic resolution
    was checked separately.
  target_ids:
  - traitmech:000665
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: The pinned taxonomy resolved all 1,001 examples. The set of audit findings
    is unchanged.
  target_ids:
  - traitmech:000665
  command: python "$REVIEW_WORK/taxonomy.py" --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Repository QC passed on the curation commit. The source audit reported
    two existing warnings about ENIGMA licences.
  target_ids:
  - traitmech:000665
  command: just qc
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  locator: Definition, canonical example and discussion fungal-bas-formation-and-function
  accessed_at: '2026-12-28T11:25:48Z'
  support: supports
  summary: The phenotype is a local group of successively finer branches on a runner
    outside the root. The record keeps the explanation for repeated forks open.
  snapshot_sha256: 9fbfb2253ae5806081854e9b38995f1b9e9a8f7d02c5cd01cbe62cd49ea106b0
- evidence_id: figure
  kind: primary_source
  reference: DOI:10.1111/pbi.14006
  locator: Appendix S1, page 3, Figure S3, column headings, legend and first three
    rows
  accessed_at: '2026-12-28T11:25:48Z'
  support: supports
  summary: The authors show two external samples, ERM-1 and ERM-3. The three Myc columns
    represent colonized roots. The three Arb columns represent arbuscules. No column
    identifies an absorbing structure.
  snapshot_sha256: e027952ee5cb5c17f2e5249ffcb4cd8c9d98c641640dc902028fe9c55ff5d51d
- evidence_id: methods
  kind: primary_source
  reference: DOI:10.1111/pbi.14006
  locator: Appendix S1, Supporting Methods S1, pages 21–22
  accessed_at: '2026-12-28T11:25:48Z'
  support: supports
  summary: The external mycelium came from carrot root culture. Both groups of internal
    samples in this comparison came from Medicago truncatula. These methods and the
    figure report the same study.
  snapshot_sha256: e027952ee5cb5c17f2e5249ffcb4cd8c9d98c641640dc902028fe9c55ff5d51d
- evidence_id: article
  kind: primary_source
  reference: DOI:10.1111/pbi.14006
  locator: Wang et al., Results, paragraph describing Figure S3 and the separate measurements
    in Figure 2
  accessed_at: '2026-12-28T11:25:48Z'
  support: context_only
  summary: The authors describe RiPbs2 expression as uniform across spores, mycorrhizal
    roots and external mycelium. Their subsequent PCR comparison includes a different
    host, Astragalus sinicus.
  snapshot_sha256: 94042ffe4eaec84839caaeb16fd282b9deb6b566aa52800667170f40db977fa4
- evidence_id: refseq
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi
  locator: Protein versions XP_025172837.1, XP_025178881.1 and XP_025185210.1, locus
    tags and ORIGIN sequences
  accessed_at: '2026-12-28T11:25:48Z'
  support: supports
  summary: The accessions in the three rows identify reference proteins of 680, 351
    and 359 residues.
  snapshot_sha256: 78b6050c0ba9b414bc5f7e6050a27eed7b766cbdc275523ca70e14250334fe31
- evidence_id: uniprot
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/search
  locator: Rhizophagus irregularis entries A0ACH0H0F8, A0ACH0HG21 and A0ACH0HJJ9,
    RefSeq links and sequences
  accessed_at: '2026-12-28T11:25:48Z'
  support: supports
  summary: Each complete sequence matches its corresponding reference protein. The
    entries identify the proteins used in the arbuscule graph.
  snapshot_sha256: 34eecec87534801c62a751f2e3e2d7e43a87aadb04f5d878a2477b78d5c73a8c
- evidence_id: values
  kind: record_content
  reference: research/fungal_branched_absorbing_structure_formation-tissues-sources-2026-12-28.json
  locator: comparison, sample_labels and checked_proteins
  accessed_at: '2026-12-28T11:25:48Z'
  support: supports
  summary: On the printed scale the external averages are 3.20 for RiSte11, 6.95 for
    RiPbs2 and 8.15 for RiHog1. The source inventory gives all 51 values for the three
    rows.
  snapshot_sha256: 2a3b2d9e37c404f3c14500c9d6f0ccc70ea94bafce2c297ec770c4a5e927fd8b
- evidence_id: arbuscule
  kind: record_content
  reference: data/traits/morphology/fungal_arbuscule_formation.yaml
  locator: Graph fungal_arbuscule_formation_hog1 and protein examples
  accessed_at: '2026-12-28T11:25:48Z'
  support: context_only
  summary: The neighboring graph links these proteins to arbuscule development or
    persistence within roots. That structure occupies a different part of the fungus.
  snapshot_sha256: 2ca6f34fa89d26765f09149f3a5a5f80d5c56ccab95e52e6dc18ebd41e1acf79
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T220445Z-gigaspora-branch-sites/review.yaml
  locator: Open finding on successive forks
  accessed_at: '2026-12-28T11:25:48Z'
  support: context_only
  summary: Earlier observations of branches at distinct sites and a stained branch
    wall did not establish what initiates successive forks within a cluster.
  snapshot_sha256: b4ffd10fbc80b2a8a12d7465aa6c3091cb563b59df6d9fa259f5fbd17b999821
assessments:
- assessment_id: material
  area: scope
  topic: Which material was sampled outside the root?
  outcome: supported
  summary: ERM covers external mycelium. A developing cluster, a runner tip and a
    mature cluster have no separate readings. The record correctly limits the observation
    to its sampled compartment.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - record
  - figure
  - methods
- assessment_id: panel
  area: provenance
  topic: How many external values can be read for each row?
  outcome: supported
  summary: The figure labels two external columns. Its numbering gives no basis for
    adding a third observation or inferring why ERM-2 is absent. The legend and methods
    describe one set of samples.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - methods
  - figure
  - values
- assessment_id: identity
  area: grounding
  topic: Do the figure labels match the proteins in the related graph?
  outcome: supported
  summary: The accession and sequence checks agree for RiSte11, RiPbs2 and RiHog1.
    This identifies the rows without establishing the location or activity of a protein
    in a branching hypha.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - refseq
  - uniprot
  - figure
  - arbuscule
- assessment_id: reference
  area: quantity
  topic: Does the choice of root tissue affect the comparison?
  outcome: supported
  summary: For RiSte11 the external mean of 3.20 falls between 2.77 in arbuscules
    and 4.23 in colonized roots. For RiPbs2 the corresponding means are 6.95, 6.73
    and 7.80. RiHog1 is higher in the external columns on average than in either internal
    group. The signs persist across rounding to the displayed precision.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - figure
  - values
- assessment_id: meaning
  area: evidence
  topic: Does the arithmetic imply that the fungus regulates RiPbs2 differently in
    these samples?
  outcome: unknown
  summary: The authors describe broadly uniform expression. Ordering arithmetic means
    of the rounded readings is compatible with that description. It establishes neither
    statistical significance nor a change in protein activity. Figure 2 concerns a
    separate comparison.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - article
  - figure
  - values
- assessment_id: host
  area: consistency
  topic: Can the expression differences be attributed to tissue alone?
  outcome: unknown
  summary: The external and internal samples differ in host plant as well as tissue.
    The plotted values do not separate the effects of those two factors.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - figure
  - methods
  - values
- assessment_id: cause
  area: graph
  topic: What initiates the repeated forks on a runner?
  outcome: unknown
  summary: The measurements do not connect any of the three proteins to the place
    and time of the first fork or to subsequent divisions there. A role in arbuscule
    development cannot establish that sequence outside a root. The graph remains open.
  target_ids:
  - traitmech:000665
  evidence_ids:
  - record
  - prior
  - article
  - arbuscule
  - figure
  - methods
findings:
- finding_id: forks
  issue_key: fungal-bas-formation-and-function
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: What initiates repeated forks within an absorbing structure remains open
  description: The external measurements do not distinguish the onset of branching.
    The direction of two expression comparisons depends on the reference tissue. Protein
    identity and the evidence from arbuscules leave the cause of repeated forks on
    a runner unresolved.
  target_ids:
  - traitmech:000665
  field_paths:
  - causal_graphs
  - discussions#fungal-bas-formation-and-function
  evidence_ids:
  - record
  - figure
  - methods
  - values
  - article
  - refseq
  - uniprot
  - arbuscule
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    role: authoritative trait record
actions:
- action_id: check-forks
  description: Review direct observations linking a local event to successive forks
    within a cluster on one runner.
  finding_ids:
  - forks
  target_ids:
  - traitmech:000665
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish the runner, the branches arising from it and later forks within a
    cluster.
  - Check whether the proposed driver accounts for local division into progressively
    finer hyphae in the cited fungus.
  - Check the order of events at the junction to distinguish tip division from fusion.
    Separate a cause of division from uptake that is first visible in a developed
    branch.
  - Check whether locations are measured along one runner or within a single group
    of branches. Verify the order of events within one isolate.
  - Require evidence specific to cluster formation before assigning a role to any
    of these proteins. Check whether the evidence distinguishes host effects from
    tissue effects and expression from protein activity.
links:
- research/fungal_branched_absorbing_structure_formation-tissues-sources-2026-12-28.json
- research/fungal_branched_absorbing_structure_formation-tissues-research-2026-12-28.md
- research/fungal_arbuscule_formation-causal-sources-2026-12-14.json
- data/traits/morphology/fungal_arbuscule_formation.yaml
- reviews/structured/20261227T220445Z-gigaspora-branch-sites/review.yaml
limitations:
- Displayed values are descriptive. The comparison uses rounded values on the plotted
  scale, without raw count data, an estimate of uncertainty or an assumption of independent
  replicates.
- A match to reference sequences cannot identify the protein abundance or enzyme activity
  at a branch site.
- The expression data neither show that any protein causes branching nor rule out
  a contribution to it.
- This was a self-review of locally archived sources. The article and its supplement
  are one publication. The protein databases establish sequence identity only. The
  product check used offline adapters and left 122 pairs unchecked.
tags:
- microbiology
- mycorrhiza
- fungal-branching
```
