# What does the Huntiella literature establish about unisexual reproduction?

- Review: 20261226T092935Z-huntiella-unisexual-evidence
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T09:27:55Z
- Finished UTC: 2026-12-26T09:29:35Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The terminology review and a later introduction point back to the same observation in Huntiella moniliformis. The later comparisons add evidence on expression and gene content. The route from those observations to reproduction with a genetic contribution from one mating type remains open. The record is unchanged.

## Scope And Provenance

Assess the proposed example in the saprobe Huntiella moniliformis and trace the primary basis of related terminology.

Selection: The retained Huntiella assessment and two additional archived sources cite the same 2015 species comparison.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0f4eb530056617e6e690dfffbacf02afc079ebb9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000613 | data/traits/physiology/unisexual_reproduction.yaml | maintained | unisexual reproduction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| strict | passed | True | traitmech:000613 | The unchanged trait passed closed-schema validation. |
| tests | passed | True | traitmech:000613 | All 35 tests covering the unisexual reproduction record and the physical mechanism requirements passed. |
| graphs | passed | True | traitmech:000613 | The corpus graph audit reported no new blocking findings. The selected record has no graph to test. |
| coverage | passed | True | traitmech:000613 | The corpus audit checks existing graphs. It cannot detect whether a graphless record has sufficient scientific evidence. |
| snippets | passed | True | traitmech:000613 | The corpus audit reported no new snippet findings. All 759 findings match the existing baseline. |
| Source identity and citation checks | passed | True | traitmech:000613 | The 59 inputs match their Git blobs. Five archived objects agree with their original identifiers and checksums. The terminology review and the 2016 introduction both cite the first Huntiella comparison. The two later Huntiella reports also list the same DOI. |

## Scientific And Domain Assessments

### What does one mating type mean in this record?

identity: supported. Targets: traitmech:000613.

The class concerns the genetic contribution to reproduction. Counting the types found in a set of isolates and recording that a single isolate fruited answer different questions. The narrow use of unisexuality for solo reproduction in this literature does not establish a requirement for a single parent across the class.

### How many observations support the early species comparison?

evidence: supported. Targets: traitmech:000613.

The terminology review points back to Wilson and colleagues through R61. The introduction in David-Palma and colleagues cites the same paper within a group of references. That general comparison cannot establish a second mating type in H. moniliformis. These three mentions trace to one underlying study.

### What evidence do the later papers add?

scope: supported. Targets: traitmech:000613.

The later papers cite the original comparison and add distinct observations about RNA abundance and differences between species. Those observations address possible explanations for reproductive behavior. They do not independently trace the genetic contribution to the offspring.

### Can the appearance of spores establish a causal path to the trait?

graph: concern. Targets: traitmech:000613.

The authors explicitly discuss a second interpretation of spore production. A graph ending at fruiting would therefore leave the defining reproductive event unresolved. The expression results alone also leave the proposed signaling step unverified.

### Does the cited material establish a canonical example?

grounding: concern. Targets: traitmech:000613.

The species names can be distinguished in the abstracts and review. The evidence checked here does not independently verify a natural isolate, its current taxonomic identifier and its contribution to the progeny together.

## Findings

### contribution: Several citations trace to a single report of the mating type found in the cultures

major / open / confirmed; issue key: huntiella-unisexual-evidence.

The papers distinguish the original reproductive interpretation from later observations of expression and gene content. Neither the repeated citation nor spore production by itself resolves how one mating type contributed to a completed reproductive cycle.

## Recommended Actions And Acceptance Checks

### verify-claim

Check direct evidence of genetic contribution and isolate provenance before adding a Huntiella example or graph.

- Distinguish the mating types identified in the sampled cultures from the genetic contribution to the offspring.
- Verify the organism and natural provenance for the cited observation. Keep the proposed signaling model separate from direct evidence.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| sapfirst | doi:10.1016/j.fgb.2015.04.008; Wilson et al. (2015), Fungal Genetics and Biology, abstract, comparison of two Huntiella species. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=25910452&amp;retmode=xml | supports | The authors report a single mating type in the cultures of H. moniliformis they interpreted as reproducing sexually. The contrasting observation of two mating types concerns H. omanensis. |
| terminology2015cloudxml | doi:10.5598/imafungus.2015.06.01.13; Wilson et al. (2015), IMA Fungus, section on unisexuality and reference R61. https://pmc-oa-opendata.s3.amazonaws.com/PMC4500084.1/PMC4500084.1.xml | context_only | The review names the same species and cites the Fungal Genetics and Biology study. Its statement about the single mating type identified in H. moniliformis summarizes the original observation. |
| david2016xml | doi:10.1371/journal.pgen.1006110; David-Palma et al. (2016), introduction, citation range 29 to 31 and reference 31. https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/PMC4915694.1.xml | context_only | The introduction distinguishes several reproductive systems. The third reference in the group points to the original Huntiella study. This primary paper supplies only citation context here. The authors studied a different fungus. The species name occurs in the reference list. |
| saptext | doi:10.1371/journal.pone.0192517; Wilson et al. (2018), Figure 4 and Figure 5 captions, discussion of haploid fruiting and reference 13. https://pmc-oa-opendata.s3.amazonaws.com/PMC5837088.1/PMC5837088.1.xml | supports | Figure 4 concerns transcript abundance. Figure 5 proposes a mechanism. The authors favor a sexual interpretation while acknowledging that haploid fruiting can also produce spores in a culture with one mating type. |
| saplater | doi:10.1186/s12864-023-09355-9; Wilson et al. (2023), abstract, Results and Conclusions, and the indexed reference to Wilson et al. (2015). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=37179314&amp;retmode=xml | supports | The authors compare gene content across species with different reproductive strategies. They still describe the explanation for unisexual reproduction as a hypothesis. |

## Limits And Additional Notes

- The first species comparison and the 2023 study were available as abstracts with bibliographic metadata. The 2018 text and captions were checked without independent inspection of the images, supplements or raw data.
- No current taxonomy or native protein entry was independently verified. The offline catalog returned no matches for these five identifiers. The evidence comes from the retained local copies.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T092935Z-huntiella-unisexual-evidence
kind: record
repository: CultureBotAI/TraitMech
title: What does the Huntiella literature establish about unisexual reproduction?
started_at: '2026-12-26T09:27:55Z'
finished_at: '2026-12-26T09:29:35Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared archived primary reports with two uses
    of the same citation and the existing scope discussion.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The terminology review and a later introduction point back to the same observation
  in Huntiella moniliformis. The later comparisons add evidence on expression and
  gene content. The route from those observations to reproduction with a genetic contribution
  from one mating type remains open. The record is unchanged.
scope:
  description: Assess the proposed example in the saprobe Huntiella moniliformis and
    trace the primary basis of related terminology.
  selection: The retained Huntiella assessment and two additional archived sources
    cite the same 2015 species comparison.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000613
  exclusions:
  - target: Other fungi and the four existing record excerpts
    reason: The review addresses only the separate Huntiella candidate. The other
      article on primary homothallism is used for citation context alone.
  - target: A universal change to fungal reproductive terminology
    reason: The terminology in this example concerns self-fertility in one lineage.
source:
  git_revision: 0f4eb530056617e6e690dfffbacf02afc079ebb9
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
  - path: data/traits/physiology/homothallism.yaml
    sha256: c9efcbf7fbc470987c5abbd811cf9292e4f5b7d49542f57cc43ce25be8856abb
    role: context
  - path: data/traits/physiology/parasexuality.yaml
    sha256: de21f7f2940efdf2e7f86b362ab96b38d237a679895298a59df13a8ff278919a
    role: context
  - path: data/traits/physiology/primary_homothallism.yaml
    sha256: d300db7a0f308f5cd63b0530126586f0de4bbab4e8ac63b9ca3d4165c0796543
    role: context
  - path: data/traits/physiology/pseudohomothallism.yaml
    sha256: 1aa60107619a223663411c2ef94883791c61ca6ec9296509a766c37b92613147
    role: context
  - path: data/traits/physiology/unisexual_reproduction.yaml
    sha256: c81a642fbc9a5bccfe7fd3bfa2daa8fd4e4d229d4344b2db8958fa0511c7a317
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
  - path: history/records/unisexual_reproduction/2026-10-05T044954Z-codex-86f6d0.yaml
    sha256: 4bc140452bbca6bb486d9cc23dfee66b139c6aa04bcaa1ed654ca16ad2ae0695
    role: context
  - path: history/records/unisexual_reproduction/2026-10-05T050532Z-codex-d05aa9.yaml
    sha256: 702a02d4e88340154125a6d948e8c7e58398ef7ea73376d519db630eacd05e63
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
  - path: pages/traits/physiology/unisexual_reproduction.html
    sha256: 6be746182fa27e1ee61b03f099c6bb71203a9001309d24cd3038465689d07a43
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
  - path: research/primary_homothallism-causal-research-2026-12-16.md
    sha256: 86f966989d1c56e23f9b8543cadb46d36eba13fd0f73b85f72bb515043dd85f9
    role: context
  - path: research/primary_homothallism-causal-sources-2026-12-16.json
    sha256: efd648dec207288eb97d36c12cfa9dcf94f6e75711493138496732ffe198ea7b
    role: context
  - path: research/unisexual_reproduction-mechanism-followup-2026-12-19.json
    sha256: 55b115b7756aa02457d21f0ec28ead92140a174b766d36a1c88e7a078774d692
    role: context
  - path: research/unisexual_reproduction-mechanism-followup-2026-12-19.md
    sha256: 0b0de969d7d2c2645ffb75f2361f74679702cd8a5c1ab112acc1d48c0e15e263
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_unisexual_reproduction_trait.py
    sha256: 706cda98405516993d94c3317ad67c874c997b24e30220ff1b6e30a6d2ee51a1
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
  - path: tests/test_add_unisexual_reproduction_trait.py
    sha256: 4a94983369bea5eb5586cf88ad53dfce8489051be449a19dc54ae8732f509974
    role: context
  - path: tests/test_physical_mechanism.py
    sha256: 322963435ffe54f71d7102028f1fb9ae3cecba0d49c0a6fec1313adee824475e
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/unisexual_reproduction.yaml
  target_id: traitmech:000613
  label: unisexual reproduction
  ownership_note: Distinguish fruiting in a saprobe from direct evidence of a sexual
    cycle and a protein mechanism.
checks:
- check_id: strict
  name: strict
  status: passed
  required: true
  summary: The unchanged trait passed closed-schema validation.
  target_ids:
  - traitmech:000613
  command: just validate-strict data/traits/physiology/unisexual_reproduction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: tests
  name: tests
  status: passed
  required: true
  summary: All 35 tests covering the unisexual reproduction record and the physical
    mechanism requirements passed.
  target_ids:
  - traitmech:000613
  command: uv run --offline pytest -q --tb=short tests/test_add_unisexual_reproduction_trait.py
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
  - traitmech:000613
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
  - traitmech:000613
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
  - traitmech:000613
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: source
  name: Source identity and citation checks
  status: passed
  required: true
  summary: The 59 inputs match their Git blobs. Five archived objects agree with their
    original identifiers and checksums. The terminology review and the 2016 introduction
    both cite the first Huntiella comparison. The two later Huntiella reports also
    list the same DOI.
  target_ids:
  - traitmech:000613
  command: .venv/bin/python .temp/causal-20261210/huntiella-m5-v1651/review_record.py
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: sapfirst
  kind: primary_source
  reference: doi:10.1016/j.fgb.2015.04.008
  locator: Wilson et al. (2015), Fungal Genetics and Biology, abstract, comparison
    of two Huntiella species. https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=25910452&retmode=xml
  accessed_at: '2026-12-26T09:28:01Z'
  support: supports
  summary: The authors report a single mating type in the cultures of H. moniliformis
    they interpreted as reproducing sexually. The contrasting observation of two mating
    types concerns H. omanensis.
  snapshot_sha256: 3d3a988620f48de5d5b631da52630aba41dbd584503f2ed24fc72d47bb34e39b
- evidence_id: terminology2015cloudxml
  kind: authority
  reference: doi:10.5598/imafungus.2015.06.01.13
  locator: Wilson et al. (2015), IMA Fungus, section on unisexuality and reference
    R61. https://pmc-oa-opendata.s3.amazonaws.com/PMC4500084.1/PMC4500084.1.xml
  accessed_at: '2026-12-26T09:28:05Z'
  support: context_only
  summary: The review names the same species and cites the Fungal Genetics and Biology
    study. Its statement about the single mating type identified in H. moniliformis
    summarizes the original observation.
  snapshot_sha256: d5fe6f50195584a1f15ab1c7344f58bcd149eaf5ce7aabb5c88118fdf6d13f8f
- evidence_id: david2016xml
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1006110
  locator: David-Palma et al. (2016), introduction, citation range 29 to 31 and reference
    31. https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/PMC4915694.1.xml
  accessed_at: '2026-12-26T09:28:06Z'
  support: context_only
  summary: The introduction distinguishes several reproductive systems. The third
    reference in the group points to the original Huntiella study. This primary paper
    supplies only citation context here. The authors studied a different fungus. The
    species name occurs in the reference list.
  snapshot_sha256: b60434518b69f9a3c5b89f27c69c449adedeb8ee18f65df69efc957dbbf035ae
- evidence_id: saptext
  kind: primary_source
  reference: doi:10.1371/journal.pone.0192517
  locator: Wilson et al. (2018), Figure 4 and Figure 5 captions, discussion of haploid
    fruiting and reference 13. https://pmc-oa-opendata.s3.amazonaws.com/PMC5837088.1/PMC5837088.1.xml
  accessed_at: '2026-12-26T09:28:02Z'
  support: supports
  summary: Figure 4 concerns transcript abundance. Figure 5 proposes a mechanism.
    The authors favor a sexual interpretation while acknowledging that haploid fruiting
    can also produce spores in a culture with one mating type.
  snapshot_sha256: 687d0e64315dc53ecf4d82167bffcb1c9188caca7842ba9739dce55430505d99
- evidence_id: saplater
  kind: primary_source
  reference: doi:10.1186/s12864-023-09355-9
  locator: Wilson et al. (2023), abstract, Results and Conclusions, and the indexed
    reference to Wilson et al. (2015). https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=37179314&retmode=xml
  accessed_at: '2026-12-26T09:28:04Z'
  support: supports
  summary: The authors compare gene content across species with different reproductive
    strategies. They still describe the explanation for unisexual reproduction as
    a hypothesis.
  snapshot_sha256: f4050124ef15d499e14a9fd3d920146f59d982d2a960df14eb28a8287d6ec586
assessments:
- assessment_id: meaning
  area: identity
  topic: What does one mating type mean in this record?
  outcome: supported
  summary: The class concerns the genetic contribution to reproduction. Counting the
    types found in a set of isolates and recording that a single isolate fruited answer
    different questions. The narrow use of unisexuality for solo reproduction in this
    literature does not establish a requirement for a single parent across the class.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - sapfirst
  - terminology2015cloudxml
- assessment_id: citation
  area: evidence
  topic: How many observations support the early species comparison?
  outcome: supported
  summary: The terminology review points back to Wilson and colleagues through R61.
    The introduction in David-Palma and colleagues cites the same paper within a group
    of references. That general comparison cannot establish a second mating type in
    H. moniliformis. These three mentions trace to one underlying study.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - sapfirst
  - terminology2015cloudxml
  - david2016xml
- assessment_id: independence
  area: scope
  topic: What evidence do the later papers add?
  outcome: supported
  summary: The later papers cite the original comparison and add distinct observations
    about RNA abundance and differences between species. Those observations address
    possible explanations for reproductive behavior. They do not independently trace
    the genetic contribution to the offspring.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - sapfirst
  - saptext
  - saplater
- assessment_id: fruiting
  area: graph
  topic: Can the appearance of spores establish a causal path to the trait?
  outcome: concern
  summary: The authors explicitly discuss a second interpretation of spore production.
    A graph ending at fruiting would therefore leave the defining reproductive event
    unresolved. The expression results alone also leave the proposed signaling step
    unverified.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - saptext
  - saplater
- assessment_id: anchor
  area: grounding
  topic: Does the cited material establish a canonical example?
  outcome: concern
  summary: The species names can be distinguished in the abstracts and review. The
    evidence checked here does not independently verify a natural isolate, its current
    taxonomic identifier and its contribution to the progeny together.
  target_ids:
  - traitmech:000613
  evidence_ids:
  - sapfirst
  - terminology2015cloudxml
  - saptext
findings:
- finding_id: contribution
  issue_key: huntiella-unisexual-evidence
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Several citations trace to a single report of the mating type found in the
    cultures
  description: The papers distinguish the original reproductive interpretation from
    later observations of expression and gene content. Neither the repeated citation
    nor spore production by itself resolves how one mating type contributed to a completed
    reproductive cycle.
  target_ids:
  - traitmech:000613
  field_paths:
  - causal_graphs
  - canonical_examples
  - discussions#unisexual-reproduction-mechanism-and-examples
  evidence_ids:
  - sapfirst
  - saptext
  - saplater
  - terminology2015cloudxml
  - david2016xml
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/unisexual_reproduction.yaml
    role: authoritative trait record
actions:
- action_id: verify-claim
  description: Check direct evidence of genetic contribution and isolate provenance
    before adding a Huntiella example or graph.
  finding_ids:
  - contribution
  target_ids:
  - traitmech:000613
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/unisexual_reproduction.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish the mating types identified in the sampled cultures from the genetic
    contribution to the offspring.
  - Verify the organism and natural provenance for the cited observation. Keep the
    proposed signaling model separate from direct evidence.
links:
- research/unisexual_reproduction-mechanism-followup-2026-12-19.json
- research/unisexual_reproduction-mechanism-followup-2026-12-19.md
- research/primary_homothallism-causal-sources-2026-12-16.json
- research/primary_homothallism-causal-research-2026-12-16.md
limitations:
- The first species comparison and the 2023 study were available as abstracts with
  bibliographic metadata. The 2018 text and captions were checked without independent
  inspection of the images, supplements or raw data.
- No current taxonomy or native protein entry was independently verified. The offline
  catalog returned no matches for these five identifiers. The evidence comes from
  the retained local copies.
tags:
- microbiology
- fungi
- reproduction
```
