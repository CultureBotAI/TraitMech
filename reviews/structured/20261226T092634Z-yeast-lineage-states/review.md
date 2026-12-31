# What changes within a yeast lineage before stress?

- Review: 20261226T092634Z-yeast-lineage-states
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T09:24:32Z
- Finished UTC: 2026-12-26T09:26:34Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The yeast observations show descendants changing growth state in both directions. The evidence supports a role for Tsl1 in survival. It leaves open what causes a lineage to switch states before stress. The trait remains unchanged.

## Scope And Provenance

Review evidence[1] and the growth and survival studies of Saccharomyces cerevisiae relevant to the open mechanism question.

Selection: The archive contains the definition source, a lineage movie, two later studies and the corresponding reference entries.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a0a972670edd660825460d09ea70946446d740b6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000708 | data/traits/physiology/diversifying_bet_hedging.yaml | maintained | diversifying bet hedging |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000708 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000708 | All 69 tests covering the original writer, both scope corrections and physical mechanism requirements passed. |
| graphs | passed | True | traitmech:000708 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000708 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000708 | The corpus audit reported no new snippet findings. All 759 findings match the existing baseline. |
| Primary evidence and identity checks | passed | True | traitmech:000708 | All 65 review inputs match their Git blobs. The archived objects match their checksums. The definition source contains the excerpt in evidence[1]. The three reviewed protein entries agree with their taxon, versions, proteome and sequence checksums. |

## Scientific And Domain Assessments

### Which event is at issue?

identity: supported. Targets: traitmech:000708.

The record requires reversible changes among states before an unpredictable environmental shift. The original definition source allows continuous variation and a contribution from cell age. Demonstrating selection for this distribution would be a separate claim.

### What supports changes in both directions?

evidence: supported. Targets: traitmech:000708.

Levy and colleagues show a bright, slowly dividing cell appearing among growing descendants. Video S3 illustrates the reverse direction in another example. These observations support reversibility more directly than the eventual composition of a mixed population. The two examples do not give transition frequencies.

### What does the survival comparison measure?

scope: supported. Targets: traitmech:000708.

The microcolony outcome is whether the colony contains a survivor. A genotype effect after adjustment for growth supports a contribution by Tsl1 to survival. Even a real effect on this outcome leaves the rate at which a lineage enters or leaves the slower state unknown.

### Does initial Tsl1 abundance consistently predict later growth?

evidence: supported. Targets: traitmech:000708.

The median differences changed direction across the four comparisons by Arabaciyan and colleagues. They grouped cells by initial fluorescence and measured subsequent growth. Levy and colleagues followed fluorescence during growth. A discrepancy between these observations cannot settle whether Tsl1 affects survival.

### What do the reference entries establish?

grounding: supported. Targets: traitmech:000708.

P38427, P33748 and P33749 identify Tsl1, Msn2 and Msn4 in the S288c reference proteome. The archival records do not authenticate individual reporter strains or show the full phenotype in a verified natural example.

### Do the comparisons identify the cause of switching?

graph: concern. Targets: traitmech:000708.

The frequency of slow colonies can change if lineages differ in growth, even when their probabilities of switching stay the same. Li and colleagues report different survival and fluorescence results for Msn2 and Msn4. Their comparisons do not link either factor to a particular observed transition. Their discussion also leaves the source of variation in the local environment unresolved.

## Findings

### switch: The yeast evidence leaves the cause of reversible state changes unresolved

major / open / confirmed; issue key: yeast-lineage-state-transition.

The three articles connect proteins to growth distributions, marker expression or survival. None of the comparisons assessed here establishes that the protein changes the probability of a transition within a lineage independently of environmental cues.

## Recommended Actions And Acceptance Checks

### test-interpretation

Evaluate further primary evidence for a change in state within a lineage separately from differential growth or survival.

- Identify the observed lineage and its provenance. Verify a cited trait example independently of any reference protein.
- Require evidence distinguishing spontaneous transitions from responses to a cue and from a change in population composition.
- Assign a protein only to the specific causal step established in that organism.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| levy2012xml | doi:10.1371/journal.pbio.1001325; Levy, Ziv and Siegal (2012), abstract, Box 1 and Results for Figures 2 and 3. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3348152/fullTextXML | supports | The authors describe changes in growth state in a clonal population before a stress. The association of slower growth with survival persists in their comparison of TSL1 genotypes. Functional Tsl1 also improves survival after adjustment for growth rate. |
| levy2012pdf | doi:10.1371/journal.pbio.1001325; Levy et al., page 6, Figure 2B and adjacent text. https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1001325&amp;type=printable | supports | The arrows identify bright cells that divide slowly within expanding microcolonies. The third example stays small and bright. The figure distinguishes variation within a lineage from differences between founders. |
| levys3movie | source:plos:10.1371-journal.pbio.1001325-s016-mov; Levy et al., Video S3, caption and decoded frames 0, 5 and 11. https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1001325.s016&amp;type=supplementary | supports | The initially brighter group on the right expands and includes many dim descendants. The caption describes faster growth among the dim progeny. The playback clock cannot establish the rate of change. |
| li2018xml | doi:10.1371/journal.pgen.1007744; Li et al. (2018), Results for Figures 6, 8 and 9 and Discussion. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6241136/fullTextXML | supports | The two transcription factors differ in their effects on Tsl1 expression and stress tolerance. Both affect the fraction of slower colonies. The authors allow local environmental variation as a source of the differences between cells. |
| li2018pdf | doi:10.1371/journal.pgen.1007744; Li et al., pages 24 and 25, Figures 9 and 10. https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1007744&amp;type=printable | supports | In Figure 9B the fitted survival curve still falls with growth rate in the absence of Msn2. In 9C the corresponding curve covers a narrower range of fluorescence. Figure 10 marks a possible indirect effect on growth with a dashed line. |
| lis5figure | source:plos:10.1371-journal.pgen.1007744-s005-tif; Li et al., supplementary Figure S5, caption and archived figure assessment. https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1007744.s005&amp;type=supplementary | context_only | The distribution of colony growth rates differs among the kinase mutants. The direction depends on the mutant. This comparison contains no count of state changes within a lineage. |
| arabaciyan2021xml | doi:10.3389/fcell.2021.607628; Arabaciyan et al. (2021), Figure 3 results and Discussion. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7876269/fullTextXML | supports | The authors report a lower median growth rate for the brighter group in the first two comparisons, no significant difference in the third and the reverse direction in the fourth. Expression varied after the initial measurement. |
| arabaciyan2021pdf | doi:10.3389/fcell.2021.607628; Arabaciyan et al., page 9, Figure 3. https://www.frontiersin.org/journals/cell-and-developmental-biology/articles/10.3389/fcell.2021.607628/pdf | supports | In the right panel, the blue diamond is below the red diamond in replicates 1 and 2 and above it in 3 and 4. The text on page 8 distinguishes numerical order from statistical significance. |
| tsl1entry | source:uniprot:p38427-json; UniProtKB P38427, entry version 211, sequence version 1, organism and proteome fields. https://rest.uniprot.org/uniprotkb/P38427.json | context_only | The reviewed Tsl1 entry is a reference for Saccharomyces cerevisiae S288c in UP000002311. The entry alone cannot establish a role in switching or identify a particular experimental construct. |
| msn2entry | source:uniprot:p33748-json; UniProtKB P33748, entry version 216, sequence version 1, organism and proteome fields. https://rest.uniprot.org/uniprotkb/P33748.json | context_only | The reviewed Msn2 entry is a reference for Saccharomyces cerevisiae S288c in UP000002311. The entry alone cannot establish a role in switching or identify a particular experimental construct. |
| msn4entry | source:uniprot:p33749-json; UniProtKB P33749, entry version 213, sequence version 1, organism and proteome fields. https://rest.uniprot.org/uniprotkb/P33749.json | context_only | The reviewed Msn4 entry is a reference for Saccharomyces cerevisiae S288c in UP000002311. The entry alone cannot establish a role in switching or identify a particular experimental construct. |
| taxonomy559292 | source:uniprot:taxonomy-559292-json; UniProt Taxonomy 559292, active status and parent. https://rest.uniprot.org/taxonomy/559292 | context_only | The reference strain S288c belongs to Saccharomyces cerevisiae, taxon 4932. This resolves the source of the protein sequences. It supplies no observation of the trait in a natural isolate. |

## Limits And Additional Notes

- PDF and XML copies are different views of the same three studies. The movie and supplementary figure belong to those studies.
- Image checks covered Levy Figure 2, selected Video S3 frames, Li Figures 9 and 10 and Arabaciyan Figure 3. The S5 comparison uses the caption and earlier visual assessment with a matching checksum. No raw data were reanalyzed.
- The reference identities come from archived entries. The offline catalog returned no matching records for these identifiers. No live database or publication check was made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T092634Z-yeast-lineage-states
kind: record
repository: CultureBotAI/TraitMech
title: What changes within a yeast lineage before stress?
started_at: '2026-12-26T09:24:32Z'
finished_at: '2026-12-26T09:26:34Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the definition source, selected figure
    images, archived text and reference entries against the previous assessments.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The yeast observations show descendants changing growth state in both directions.
  The evidence supports a role for Tsl1 in survival. It leaves open what causes a
  lineage to switch states before stress. The trait remains unchanged.
scope:
  description: Review evidence[1] and the growth and survival studies of Saccharomyces
    cerevisiae relevant to the open mechanism question.
  selection: The archive contains the definition source, a lineage movie, two later
    studies and the corresponding reference entries.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000708
  exclusions:
  - target: Bacterial and algal evidence
    reason: The question concerns yeast. A separate review addresses the algal citation.
  - target: Carbon source switching
    reason: A prior assessment treats the separate pedigree studies of carbon use.
source:
  git_revision: a0a972670edd660825460d09ea70946446d740b6
  state: git_commit
  inputs:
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
    sha256: 79dafd0107651898e038b7438bdf7c440935bb150ee56e9293a0074182f44575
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
  - path: data/traits/physiology/diversifying_bet_hedging.yaml
    sha256: 4f0a0c64729b1060791f6d33b148a10f2ea89197a4d4a73a15e990ca301e159a
    role: target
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
  - path: history/records/diversifying_bet_hedging/2026-10-12T064244Z-codex-3115b4.yaml
    sha256: 9e01e88045a03cca375e9b289b6ec41683ba3c69eb60f8148e7610658ef610c3
    role: context
  - path: history/records/diversifying_bet_hedging/2026-10-12T070727Z-codex-919cc1.yaml
    sha256: 34a227177e9b78a6bf2ec6d4f5b8976f3e32679f7902caec47fb9b58be2ae16b
    role: context
  - path: history/records/diversifying_bet_hedging/2026-10-12T081113Z-codex-d6790f.yaml
    sha256: a9f70a34a8b280a8b3f435fc7614bffc6043e11e735c3bbcfdebdee4909972fd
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
  - path: pages/traits/physiology/diversifying_bet_hedging.html
    sha256: a16d16d1b6eddc3884ce81c8614c33101a09bbbdca52d4fedaa82cb42c6c8d42
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 970c527f3bc3b98d4e1425f093a3e1a54da05cba9ebdf60bbb0df3ea4b30d990
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: cdfaa62211da33eccc87eef0fdea4d35785014f4cd01bff6e748be09c7e04794
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c3d7c9a454d06ae52c8663a37acfa04e16c463737bc21c23f8ca8aa10bb2de12
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-16.json
    sha256: 8301e262fb50ae56314cfc5dfa2bdd7590e29003a89e2c416168c38ad431e628
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-16.md
    sha256: 294fc9d73a74e00eb3ab376d8132f09cffd47ebd04fa93ded2917ca3fff67bc6
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-19.json
    sha256: fb5b6a103f556c48d3f241a78a2bcea75daaa5f33398e8db78830ee9c9c62f6b
    role: context
  - path: research/diversifying_bet_hedging-mechanism-followup-2026-12-19.md
    sha256: b71a529f6c8ff2ce82eac88aaf4fc66210bee1d78e4b67ab2c1132d9cfc85b8c
    role: context
  - path: research/diversifying_bet_hedging-source-assessment-2026-12-15.json
    sha256: 4b46c9d823dc3238b6d0c7fb0fe5039675f8533e471db102729a9d1a66b4678b
    role: context
  - path: research/diversifying_bet_hedging-source-assessment-2026-12-15.md
    sha256: b61228e63f19e739e58b2c784185335933682a9207e5de09dac909ebd9c88d64
    role: context
  - path: reviews/structured/20261226T073005Z-haematococcus-bet-hedging/review.yaml
    sha256: d33582408fb3e7ee184a2e0299d942df3d080889f1e116546e98697b4268069b
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_diversifying_bet_hedging_trait.py
    sha256: 0ae53bbd87b82b91329a9e3aa7c8905b7fd0ff33f38bce9967022317aa09e38b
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
  - path: scripts/correct_bet_hedging_independence.py
    sha256: ab85551b9b8862e16dec0be4664ab2459a93e3592ce446787b925eb2679c7daf
    role: context
  - path: scripts/qualify_bet_hedging_scope.py
    sha256: 7ea82b791934c2a950eafc0782750bbf298a16364c034229d24c75cc768c06d0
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
  - path: tests/test_add_diversifying_bet_hedging_trait.py
    sha256: c29195b998c24d993b54fc995242089f24444bb450208f6657e4945f97df5f2d
    role: context
  - path: tests/test_correct_bet_hedging_independence.py
    sha256: 801242fe70c0782cde99c5164a68715d055ceb95d9a0e99c56747396fe123835
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
  - path: tests/test_qualify_bet_hedging_scope.py
    sha256: 39296fb637bc4b3f51e1c4df9777a9cc9f29cf9af088aa3127de04fac9b659ae
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/diversifying_bet_hedging.yaml
  target_id: traitmech:000708
  label: diversifying bet hedging
  ownership_note: Authorized microbial graph research. Require reversible pre-existing
    state interconversion and performance trade-offs; distinguish capsule switching,
    artificial selection and modeled fitness.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000708
  command: just validate-strict data/traits/physiology/diversifying_bet_hedging.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 69 tests covering the original writer, both scope corrections and physical
    mechanism requirements passed.
  target_ids:
  - traitmech:000708
  command: uv run --offline pytest -q --tb=short tests/test_add_diversifying_bet_hedging_trait.py
    tests/test_correct_bet_hedging_independence.py tests/test_qualify_bet_hedging_scope.py
    tests/test_physical_mechanism.py
  exit_code: 0
  expected_exit_code: 0
- check_id: graphs
  name: graphs
  status: passed
  required: true
  summary: The corpus graph audit reported no new blocking findings. The selected
    record has no graph to test.
  target_ids:
  - traitmech:000708
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: coverage
  name: coverage
  status: passed
  required: true
  summary: The corpus audit checks existing graphs. It cannot detect whether a graphless
    record has sufficient scientific evidence.
  target_ids:
  - traitmech:000708
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: snippets
  name: snippets
  status: passed
  required: true
  summary: The corpus audit reported no new snippet findings. All 759 findings match
    the existing baseline.
  target_ids:
  - traitmech:000708
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: source
  name: Primary evidence and identity checks
  status: passed
  required: true
  summary: All 65 review inputs match their Git blobs. The archived objects match
    their checksums. The definition source contains the excerpt in evidence[1]. The
    three reviewed protein entries agree with their taxon, versions, proteome and
    sequence checksums.
  target_ids:
  - traitmech:000708
  command: .venv/bin/python .temp/causal-20261210/yeast-states-m5-v1650/primary.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: levy2012xml
  kind: primary_source
  reference: doi:10.1371/journal.pbio.1001325
  locator: Levy, Ziv and Siegal (2012), abstract, Box 1 and Results for Figures 2
    and 3. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3348152/fullTextXML
  accessed_at: '2026-12-26T09:24:48Z'
  support: supports
  summary: The authors describe changes in growth state in a clonal population before
    a stress. The association of slower growth with survival persists in their comparison
    of TSL1 genotypes. Functional Tsl1 also improves survival after adjustment for
    growth rate.
  snapshot_sha256: e26ebff8d5acf8fb8990aed8becce6c95b7487b62e2cc85a8e8095b9e7e792af
- evidence_id: levy2012pdf
  kind: primary_source
  reference: doi:10.1371/journal.pbio.1001325
  locator: Levy et al., page 6, Figure 2B and adjacent text. https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1001325&type=printable
  accessed_at: '2026-12-26T09:24:48Z'
  support: supports
  summary: The arrows identify bright cells that divide slowly within expanding microcolonies.
    The third example stays small and bright. The figure distinguishes variation within
    a lineage from differences between founders.
  snapshot_sha256: a5d05d7f5485713bbaf2bf1e3e69ed4d8c108d3f2c18616eaeeeb72b968c16c5
- evidence_id: levys3movie
  kind: primary_source
  reference: source:plos:10.1371-journal.pbio.1001325-s016-mov
  locator: Levy et al., Video S3, caption and decoded frames 0, 5 and 11. https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.1001325.s016&type=supplementary
  accessed_at: '2026-12-26T09:24:49Z'
  support: supports
  summary: The initially brighter group on the right expands and includes many dim
    descendants. The caption describes faster growth among the dim progeny. The playback
    clock cannot establish the rate of change.
  snapshot_sha256: bf9c0b3eab4a984ec28458aac591c8f890524adb82ad6569f9d1f3fc884ba4bc
- evidence_id: li2018xml
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1007744
  locator: Li et al. (2018), Results for Figures 6, 8 and 9 and Discussion. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6241136/fullTextXML
  accessed_at: '2026-12-26T09:24:52Z'
  support: supports
  summary: The two transcription factors differ in their effects on Tsl1 expression
    and stress tolerance. Both affect the fraction of slower colonies. The authors
    allow local environmental variation as a source of the differences between cells.
  snapshot_sha256: baa4dc67d46607addb19c577fd6b32c4f679644855c70df222edb78755503ba5
- evidence_id: li2018pdf
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1007744
  locator: Li et al., pages 24 and 25, Figures 9 and 10. https://journals.plos.org/plosgenetics/article/file?id=10.1371/journal.pgen.1007744&type=printable
  accessed_at: '2026-12-26T09:24:52Z'
  support: supports
  summary: In Figure 9B the fitted survival curve still falls with growth rate in
    the absence of Msn2. In 9C the corresponding curve covers a narrower range of
    fluorescence. Figure 10 marks a possible indirect effect on growth with a dashed
    line.
  snapshot_sha256: 9be51fd0d0acd7fbf2e596188a3514a17f14b5ab355779565bf99eec491a255e
- evidence_id: lis5figure
  kind: primary_source
  reference: source:plos:10.1371-journal.pgen.1007744-s005-tif
  locator: Li et al., supplementary Figure S5, caption and archived figure assessment.
    https://journals.plos.org/plosgenetics/article/file?id=10.1371%2Fjournal.pgen.1007744.s005&type=supplementary
  accessed_at: '2026-12-26T09:24:53Z'
  support: context_only
  summary: The distribution of colony growth rates differs among the kinase mutants.
    The direction depends on the mutant. This comparison contains no count of state
    changes within a lineage.
  snapshot_sha256: 3d74334b14c94276970c6a356559615985a813072b48c4455fc843327adb49e9
- evidence_id: arabaciyan2021xml
  kind: primary_source
  reference: doi:10.3389/fcell.2021.607628
  locator: Arabaciyan et al. (2021), Figure 3 results and Discussion. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7876269/fullTextXML
  accessed_at: '2026-12-26T09:24:57Z'
  support: supports
  summary: The authors report a lower median growth rate for the brighter group in
    the first two comparisons, no significant difference in the third and the reverse
    direction in the fourth. Expression varied after the initial measurement.
  snapshot_sha256: 487a1d286d0076866ff9adc83162c919d578bd2231b7777e9840c5d1052581b6
- evidence_id: arabaciyan2021pdf
  kind: primary_source
  reference: doi:10.3389/fcell.2021.607628
  locator: Arabaciyan et al., page 9, Figure 3. https://www.frontiersin.org/journals/cell-and-developmental-biology/articles/10.3389/fcell.2021.607628/pdf
  accessed_at: '2026-12-26T09:24:57Z'
  support: supports
  summary: In the right panel, the blue diamond is below the red diamond in replicates
    1 and 2 and above it in 3 and 4. The text on page 8 distinguishes numerical order
    from statistical significance.
  snapshot_sha256: 35e48cf5fcb337b50eac2fe78a9fb2e043f924b30f213c4516b2c469164a347e
- evidence_id: tsl1entry
  kind: database
  reference: source:uniprot:p38427-json
  locator: UniProtKB P38427, entry version 211, sequence version 1, organism and proteome
    fields. https://rest.uniprot.org/uniprotkb/P38427.json
  accessed_at: '2026-12-26T09:24:50Z'
  support: context_only
  summary: The reviewed Tsl1 entry is a reference for Saccharomyces cerevisiae S288c
    in UP000002311. The entry alone cannot establish a role in switching or identify
    a particular experimental construct.
  snapshot_sha256: 779a10c03cf192804c1090625c1c6e133773c57f548e1793238f27f76a671996
- evidence_id: msn2entry
  kind: database
  reference: source:uniprot:p33748-json
  locator: UniProtKB P33748, entry version 216, sequence version 1, organism and proteome
    fields. https://rest.uniprot.org/uniprotkb/P33748.json
  accessed_at: '2026-12-26T09:24:55Z'
  support: context_only
  summary: The reviewed Msn2 entry is a reference for Saccharomyces cerevisiae S288c
    in UP000002311. The entry alone cannot establish a role in switching or identify
    a particular experimental construct.
  snapshot_sha256: c4bc9189eb5410e21cf751fa77e57038fcdb377f14d6a9aaeed6acb8c74890a0
- evidence_id: msn4entry
  kind: database
  reference: source:uniprot:p33749-json
  locator: UniProtKB P33749, entry version 213, sequence version 1, organism and proteome
    fields. https://rest.uniprot.org/uniprotkb/P33749.json
  accessed_at: '2026-12-26T09:24:56Z'
  support: context_only
  summary: The reviewed Msn4 entry is a reference for Saccharomyces cerevisiae S288c
    in UP000002311. The entry alone cannot establish a role in switching or identify
    a particular experimental construct.
  snapshot_sha256: 85837b27560487e3a82878d1324ea59410e0ae2bc64dd8e5fef1f78022a39182
- evidence_id: taxonomy559292
  kind: database
  reference: source:uniprot:taxonomy-559292-json
  locator: UniProt Taxonomy 559292, active status and parent. https://rest.uniprot.org/taxonomy/559292
  accessed_at: '2026-12-26T09:24:59Z'
  support: context_only
  summary: The reference strain S288c belongs to Saccharomyces cerevisiae, taxon 4932.
    This resolves the source of the protein sequences. It supplies no observation
    of the trait in a natural isolate.
  snapshot_sha256: 9ebcfe8a317cc0c25c329a3a6a7cc9eaa863bb2dfebe5eaff9a34628c6684810
assessments:
- assessment_id: definition
  area: identity
  topic: Which event is at issue?
  outcome: supported
  summary: The record requires reversible changes among states before an unpredictable
    environmental shift. The original definition source allows continuous variation
    and a contribution from cell age. Demonstrating selection for this distribution
    would be a separate claim.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - levy2012xml
- assessment_id: lineage
  area: evidence
  topic: What supports changes in both directions?
  outcome: supported
  summary: Levy and colleagues show a bright, slowly dividing cell appearing among
    growing descendants. Video S3 illustrates the reverse direction in another example.
    These observations support reversibility more directly than the eventual composition
    of a mixed population. The two examples do not give transition frequencies.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - levy2012xml
  - levy2012pdf
  - levys3movie
- assessment_id: survival
  area: scope
  topic: What does the survival comparison measure?
  outcome: supported
  summary: The microcolony outcome is whether the colony contains a survivor. A genotype
    effect after adjustment for growth supports a contribution by Tsl1 to survival.
    Even a real effect on this outcome leaves the rate at which a lineage enters or
    leaves the slower state unknown.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - levy2012xml
  - li2018pdf
- assessment_id: replicates
  area: evidence
  topic: Does initial Tsl1 abundance consistently predict later growth?
  outcome: supported
  summary: The median differences changed direction across the four comparisons by
    Arabaciyan and colleagues. They grouped cells by initial fluorescence and measured
    subsequent growth. Levy and colleagues followed fluorescence during growth. A
    discrepancy between these observations cannot settle whether Tsl1 affects survival.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - arabaciyan2021xml
  - arabaciyan2021pdf
  - levy2012pdf
- assessment_id: identity
  area: grounding
  topic: What do the reference entries establish?
  outcome: supported
  summary: P38427, P33748 and P33749 identify Tsl1, Msn2 and Msn4 in the S288c reference
    proteome. The archival records do not authenticate individual reporter strains
    or show the full phenotype in a verified natural example.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - tsl1entry
  - msn2entry
  - msn4entry
  - taxonomy559292
- assessment_id: switch
  area: graph
  topic: Do the comparisons identify the cause of switching?
  outcome: concern
  summary: The frequency of slow colonies can change if lineages differ in growth,
    even when their probabilities of switching stay the same. Li and colleagues report
    different survival and fluorescence results for Msn2 and Msn4. Their comparisons
    do not link either factor to a particular observed transition. Their discussion
    also leaves the source of variation in the local environment unresolved.
  target_ids:
  - traitmech:000708
  evidence_ids:
  - li2018xml
  - li2018pdf
  - lis5figure
  - levy2012pdf
  - levys3movie
findings:
- finding_id: switch
  issue_key: yeast-lineage-state-transition
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The yeast evidence leaves the cause of reversible state changes unresolved
  description: The three articles connect proteins to growth distributions, marker
    expression or survival. None of the comparisons assessed here establishes that
    the protein changes the probability of a transition within a lineage independently
    of environmental cues.
  target_ids:
  - traitmech:000708
  field_paths:
  - causal_graphs
  - canonical_examples
  - discussions#bet-hedging-evidence-and-mechanism-limits
  evidence_ids:
  - levy2012xml
  - levy2012pdf
  - levys3movie
  - li2018xml
  - li2018pdf
  - lis5figure
  - arabaciyan2021xml
  - arabaciyan2021pdf
  - tsl1entry
  - msn2entry
  - msn4entry
  - taxonomy559292
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diversifying_bet_hedging.yaml
    role: authoritative trait record
actions:
- action_id: test-interpretation
  description: Evaluate further primary evidence for a change in state within a lineage
    separately from differential growth or survival.
  finding_ids:
  - switch
  target_ids:
  - traitmech:000708
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/diversifying_bet_hedging.yaml
    role: authoritative trait record
  acceptance_checks:
  - Identify the observed lineage and its provenance. Verify a cited trait example
    independently of any reference protein.
  - Require evidence distinguishing spontaneous transitions from responses to a cue
    and from a change in population composition.
  - Assign a protein only to the specific causal step established in that organism.
links:
- research/diversifying_bet_hedging-mechanism-followup-2026-12-16.json
- research/diversifying_bet_hedging-mechanism-followup-2026-12-16.md
- research/diversifying_bet_hedging-mechanism-followup-2026-12-19.json
- research/diversifying_bet_hedging-mechanism-followup-2026-12-19.md
- research/diversifying_bet_hedging-source-assessment-2026-12-15.json
- research/diversifying_bet_hedging-source-assessment-2026-12-15.md
- reviews/structured/20261226T073005Z-haematococcus-bet-hedging/review.yaml
limitations:
- PDF and XML copies are different views of the same three studies. The movie and
  supplementary figure belong to those studies.
- Image checks covered Levy Figure 2, selected Video S3 frames, Li Figures 9 and 10
  and Arabaciyan Figure 3. The S5 comparison uses the caption and earlier visual assessment
  with a matching checksum. No raw data were reanalyzed.
- The reference identities come from archived entries. The offline catalog returned
  no matching records for these identifiers. No live database or publication check
  was made.
tags:
- microbiology
- yeast
- bet-hedging
```
