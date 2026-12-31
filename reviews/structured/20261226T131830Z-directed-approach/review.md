# Can a count of captures establish nematode attraction?

- Review: 20261226T131830Z-directed-approach
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T13:10:50Z
- Finished UTC: 2026-12-26T13:18:30Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The image sequence shows a nematode entering and leaving a ring. The measured percentages describe captures. A later paper cites an existing attraction study. Neither observation explains how a microorganism elicits directed movement.

## Scope And Provenance

Check whether the archived observations distinguish approach from capture and whether the later citation adds independent evidence.

Selection: A local search found a claim of attraction in a paper about fungal rings and a second mention in a later introduction.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0bbf72b4fd054c41e27846e214434a9cce800ece.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000721 | data/traits/physiology/nematode_attracting_activity.yaml | maintained | nematode-attracting activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000721 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000721 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000721 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000721 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000721 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000721 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000721 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000721 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000721 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000721 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000721 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000721 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000721 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000721 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000721 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000721 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000721 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000721 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000721 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000721 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000721 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000721 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000721 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000721 | The structural canonical example audit passed with live resolution disabled. The record has no canonical examples. |
| writer fixtures | passed | True | traitmech:000721 | All 15 tests passed for the original record writer and its isolated fixtures. Current evidence and the rendered record were checked separately. |
| candidate | passed | True | traitmech:000721 | Both discussion excerpts matched the archived article text. The guarded round trip, graph, predicate, snippet and discussion checks passed. The two original excerpts remain unchanged. |
| source check | passed | True | traitmech:000721 | Verified the archived articles, figure and workbook by digest. Checked the panel labels against the data rows, and traced the introductory citation to the original study. |
| product comparison | passed | True | traitmech:000721 | Checked the original excerpts and both discussion entries in the rendered page, the unchanged graph coverage, and the retained priority to build the missing graph. |
| qc | passed | True | traitmech:000721 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000721 | The 91 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What counts as attraction?

identity: supported. Targets: traitmech:000721.

The record concerns a microbial effect on the direction of nematode movement. The Results describe attraction to a ring, but the sequence in panel k documents only one encounter. It shows that a nematode can enter a ring and escape.

### What do the reported percentages measure?

scope: supported. Targets: traitmech:000721.

Panel i reports capture. Rows 80–83 record numbers and percentages of captures at two observations. The zero counts in the group illustrated in panel k cannot be interpreted as an absence of approaches. The images and the source table answer different questions.

### Was capture complete in the other two groups?

scope: supported. Targets: traitmech:000721.

The Results describe all animals as captured at the later observation. Row 83 contains at least one value below 100% in each comparison group. The difference between a visit and a capture holds without assuming complete capture.

### Does the later paper independently confirm the proposed mechanism?

graph: supported. Targets: traitmech:000721.

Lin and colleagues cite Hsueh and colleagues in the introduction. Reference 10 has the DOI already cited by the record. Repetition of the claim supplies neither a second behavioral test nor a causal explanation for the response.

## Findings

### directed-approach: The microbial cause of directed movement remains unresolved

major / open / confirmed; issue key: nematode-attraction-directed-approach-mechanism.

The ring images document passage and escape. The numerical data describe capture. These observations cannot distinguish a preference for the ring from incidental entry. The citation in the later introduction refers back to an existing source and supplies no independent support for a microbial mechanism.

## Recommended Actions And Acceptance Checks

### review-direction-evidence

Reassess the mechanism when independent primary evidence of directed movement and its microbial cause is available.

- Check whether the reported outcome distinguishes directed approach from an encounter, passage or capture.
- Verify the microbial attribution in the original source and keep repeated citations separate from independent observations.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| chen | doi:10.1038/s41467-023-43235-w; https://pmc.ncbi.nlm.nih.gov/articles/PMC10651832/ — Chen et al., PMC10651832. Results, paragraph 13, and caption to Figure 4i–l. | supports | The authors call the approach attraction and describe passage through a ring without capture. The caption identifies the measured outcome in panel i as the percentage captured. |
| figure | source:pmc:41467_2023_43235_Fig4_HTML; https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6945/10651832/383df79de213/41467_2023_43235_Fig4_HTML.jpg — Chen et al., Figure 4, especially panels i and j–l. Original image. | supports | The stills in panel k show approach, entry and escape. Panels j and l end in capture. A representative sequence gives no comparative frequency of approaches. |
| book | source:pmc:41467_2023_43235_MOESM12_ESM; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10651832/supplementaryFiles — Chen et al., source data workbook, Fig. 4 sheet, rows 78–83 for panel i. | supports | The worksheet records counts and percentages of captures. Both comparison groups described in the text as capturing all animals include values below 100% at the later observation. The group illustrated in panel k has zero recorded captures in all five replicates at both observations. Zero captures cannot establish whether an animal approached. |
| lin | doi:10.1371/journal.pbio.3002400; https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400&amp;type=manuscript — Lin et al., Introduction, paragraph citing reference 10, and bibliography. | supports | The attraction claim cites Hsueh et al. The DOI in reference 10 matches the first record excerpt. The cited passage is background for this question. |

## Limits And Additional Notes

- The original two record excerpts, references and source hashes match the earlier verification file and review. The original objects could not be matched by hash in the local worktree. This follow-up does not independently verify either excerpt against its original.
- The figure check used the original image and the source worksheet for panel i. The films were outside this review. Representative images do not quantify preference or identify a microbial signal.
- The later paper was checked for the provenance of the cited claim. Its introduction is not an independent test of attraction.
- The local catalog returned no matches for the identifiers checked. Earlier receipts for the four archived objects record publication as pending. No retrieval or registration was attempted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T131830Z-directed-approach
kind: record
repository: CultureBotAI/TraitMech
title: Can a count of captures establish nematode attraction?
started_at: '2026-12-26T13:10:50Z'
finished_at: '2026-12-26T13:18:30Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original Figure 4 panels, the source
    worksheet, the article text and the identity of the study cited in the later introduction.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The image sequence shows a nematode entering and leaving a ring. The measured
  percentages describe captures. A later paper cites an existing attraction study.
  Neither observation explains how a microorganism elicits directed movement.
scope:
  description: Check whether the archived observations distinguish approach from capture
    and whether the later citation adds independent evidence.
  selection: A local search found a claim of attraction in a paper about fungal rings
    and a second mention in a later introduction.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000721
  exclusions:
  - target: Independent verification of the original two excerpts
    reason: The existing verification file records both excerpts, but the original
      objects could not be matched locally by hash.
  - target: Frequency of directed approaches
    reason: The source worksheet reports captures and the images illustrate individual
      encounters.
source:
  git_revision: 0bbf72b4fd054c41e27846e214434a9cce800ece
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
  - path: app/discussions/data.js
    sha256: b8c34c73c3ca3a99073daa7f9ab3f89a959adb2c5f9a324a10fdda87fccd149b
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
    sha256: 64b10f9d386246c2100585a2a277bdf115e74ffacc531c8fcb7f57c10ee07083
    role: context
  - path: data/traits/physiology/nematode_attracting_activity.yaml
    sha256: 137684617d0e7f4d41fc77ba461f13f2213899a57a8ce2975282bf1b832fc746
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
  - path: history/records/nematode_attracting_activity/2026-10-13T230410Z-codex-4535c3.yaml
    sha256: 7a541594eb59d40bc3bb57c70cd4069034a6c5de7d88fa49431fb9ececfff0ec
    role: context
  - path: history/records/nematode_attracting_activity/2026-12-26T131133Z-codex-976a34.yaml
    sha256: 67cbd8bc184ae5cb506f899bc97eb985dda5e4352dfb0cd3b37bceab3dae0285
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
    sha256: 4cde88ff2dff17016fda420f483e0271ac56efab2a07f4586fec643131c1f4e8
    role: context
  - path: pages/category/ecology.html
    sha256: c63c1aa062727b7bf6e16acbeae8e5c9806c1f58fc0030d043843ed23e0d1b95
    role: context
  - path: pages/category/environment.html
    sha256: d2dc4b55dd6d62561d012a3546d4ff0304a62b4f07eb5de2a367788a6c573ef3
    role: context
  - path: pages/category/genomics.html
    sha256: 7026c570736c1c8c3f96b37e9faa80dc3b37143fbc30070186e6328ef4ff3a0b
    role: context
  - path: pages/category/metabolism.html
    sha256: 6e261798163428c1694140c74c9a2dd74028e72deecc3458f7d2b37fcb6575ee
    role: context
  - path: pages/category/morphology.html
    sha256: c2702a793fa5c05689b2ddd8b6f89f7e0e6444f3fa525879ba7fd8332d3e8016
    role: context
  - path: pages/category/observation.html
    sha256: 0c77f5215ccd7d0cb692d4d48c10d4c76dd5a06e7478c611ef01fd4d98ce77d8
    role: context
  - path: pages/category/other.html
    sha256: 45ceb5daa1df42e60416ed46c5b2b36a4c21fb740817f33b4fb80a9a88e5326d
    role: context
  - path: pages/category/physiology.html
    sha256: a7bded6b2f5a3b6d2620b1d70a3ca1564c6375554d2559887b06693d477e5c48
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 2d535771cf2b30f1a1a8e2e95b290335c14afa843784990691c708c39fae6eea
    role: context
  - path: pages/category/upper.html
    sha256: 9d7103de9fc3a5883046fac6ccbbcce3c27a2e762842cfb5769786a64fe97e4a
    role: context
  - path: pages/data/traits.json
    sha256: 17f33fea097bd89fbd75b88803e99525b74d08a3d8cecdd3f59f1a5e5aa983ab
    role: context
  - path: pages/graph.html
    sha256: f7ae466fedb0ec8bb5b898d18cbbaebf951e189babd70816def5a6cd3983528e
    role: context
  - path: pages/index.html
    sha256: d5e7b4cd2a7d6076909d52a73358280fff86c41b3d8eaacaa040115218c956cb
    role: context
  - path: pages/map.html
    sha256: 295ea21f7df2ee0ea18909b3b039b80324dbe720bcdcb6f3abbc11a4ab80d5ff
    role: context
  - path: pages/sequence-map.html
    sha256: 2de166469928cdd18022aabc30f7bc1f12f988ef5bd714b7bbb1e22342e2e011
    role: context
  - path: pages/traits/physiology/nematode_attracting_activity.html
    sha256: 0ecaacbc19742a9589c7996ceaaaef30f04baa59c11832913cec6544ac88f553
    role: context
  - path: pages/umap.html
    sha256: cbcf7baa60833100bba86576279b3cffa5cc6e39be42f4d0c0706a58e852e25c
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 766ab0337f29a43ef5a9d4a43b9d7d56e4b267eef071848fea280ceff2f8d217
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e827959b57901229e1ecc4da0b25f25fb9daa109074b22d5d044214c821668a5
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
  - path: research/constricting-ring-causal-sources-2026-12-10.json
    sha256: 5d796d24b62cb50b2e0a4d4707dd4ea8ef416c7123aa8183f91d718607273adb
    role: context
  - path: research/fungal_nematophagy-causal-sources-2026-12-14.json
    sha256: 41203757f41e478caed2821f4d10ec5ea29aa91311fe1502b936ab56cae51e7f
    role: context
  - path: research/nematode_attracting_activity-movement-research-2026-12-26.md
    sha256: ea5dcb04de28b828020fae1116ba09b63175d316dc9365bc28e2d1bd23c801b7
    role: context
  - path: research/nematode_attracting_activity-movement-sources-2026-12-26.json
    sha256: de988df82e82105dab507fa83fdf93fbceda2f2e805af2576c483968fb1c4d7f
    role: context
  - path: research/traits/physiology/nematode_attracting_activity-source-verification.json
    sha256: e8066e22c88fef112236a4dbd503ccc84678b95a32a0ccb0d2d8a050bbaa9b38
    role: context
  - path: reviews/structured/20261013T233841Z-nematode-attracting-activity/review.md
    sha256: f9f36ce46f31c3866725de021ebe9c8fbac5f90b499a9f9a65ab29c8c6c584ed
    role: context
  - path: reviews/structured/20261013T233841Z-nematode-attracting-activity/review.yaml
    sha256: ff7ab949f2a473669d5084d75613bcf4aa96e3ddf47ce0767f94be991d185d7f
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_nematode_attracting_activity_trait.py
    sha256: ee11e45b440a273feba30876a0bfde9b6917cdae99d4edf39cf30b906b5d5dc6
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
  - path: tests/test_add_nematode_attracting_activity_trait.py
    sha256: 59b571f0ea1f25da72b06c913fdb43b40cde1ca6e66420394faa9aa1f5638ca5
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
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
  - path: tests/test_audit_uniprot_grounding.py
    sha256: 5e332dc078d47e3b23d103c66e098066a9638c9a4fcb50db3016d77f71dff1ba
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
  - path: tests/test_validate_strict.py
    sha256: afdac0c638129b831a2f73de9232ff8322d9c495b74fb4b5bf66a9ba2871518b
    role: context
  - path: tests/test_write_validated_round_trip.py
    sha256: 271ede8e174326f7c40e51f49a136562b6a0152c67a8dcf9a17b61aad6ebff07
    role: context
targets:
- kind: maintained
  path: data/traits/physiology/nematode_attracting_activity.yaml
  target_id: traitmech:000721
  label: nematode-attracting activity
  ownership_note: Assess whether the cited observations establish movement toward
    a microbial source. Check what the stills and source data measure and whether
    later citations provide independent behavioral evidence.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the verified inventory. Protein use did not
    change.
  target_ids:
  - traitmech:000721
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000721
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
  - traitmech:000721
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
  - traitmech:000721
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 947 records with
    graphs.
  target_ids:
  - traitmech:000721
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 321 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation and guarded writes.
  target_ids:
  - traitmech:000721
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000721
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000721
  command: just validate-strict data/traits/physiology/nematode_attracting_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The record has no canonical examples.
  target_ids:
  - traitmech:000721
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: writer-fixtures
  name: writer fixtures
  status: passed
  required: true
  summary: All 15 tests passed for the original record writer and its isolated fixtures.
    Current evidence and the rendered record were checked separately.
  target_ids:
  - traitmech:000721
  command: uv run --offline pytest -q --tb=short tests/test_add_nematode_attracting_activity_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: Both discussion excerpts matched the archived article text. The guarded
    round trip, graph, predicate, snippet and discussion checks passed. The two original
    excerpts remain unchanged.
  target_ids:
  - traitmech:000721
  command: .venv/bin/python .temp/causal-20261210/directed-movement-m5-v1672/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified the archived articles, figure and workbook by digest. Checked
    the panel labels against the data rows, and traced the introductory citation to
    the original study.
  target_ids:
  - traitmech:000721
  command: .venv/bin/python .temp/causal-20261210/directed-movement-m5-v1672/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the original excerpts and both discussion entries in the rendered
    page, the unchanged graph coverage, and the retained priority to build the missing
    graph.
  target_ids:
  - traitmech:000721
  command: .venv/bin/python .temp/causal-20261210/directed-movement-m5-v1672/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed on the source commit. Two existing warnings concern upstream
    catalog licensing.
  target_ids:
  - traitmech:000721
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 91 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000721
  command: .venv/bin/python .temp/causal-20261210/directed-movement-m5-v1672/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: chen
  kind: primary_source
  reference: doi:10.1038/s41467-023-43235-w
  locator: https://pmc.ncbi.nlm.nih.gov/articles/PMC10651832/ — Chen et al., PMC10651832.
    Results, paragraph 13, and caption to Figure 4i–l.
  accessed_at: '2026-12-26T13:10:50Z'
  support: supports
  summary: The authors call the approach attraction and describe passage through a
    ring without capture. The caption identifies the measured outcome in panel i as
    the percentage captured.
  snapshot_sha256: 1ce0e0542810db786f54a407da9b8bdfee1ebaae2d16e01d67e33a5edc7780e2
- evidence_id: figure
  kind: primary_source
  reference: source:pmc:41467_2023_43235_Fig4_HTML
  locator: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6945/10651832/383df79de213/41467_2023_43235_Fig4_HTML.jpg
    — Chen et al., Figure 4, especially panels i and j–l. Original image.
  accessed_at: '2026-12-26T13:10:50Z'
  support: supports
  summary: The stills in panel k show approach, entry and escape. Panels j and l end
    in capture. A representative sequence gives no comparative frequency of approaches.
  snapshot_sha256: 35952a969a2e58669f47342a7954d8b0fd409f52e7e402e118eae20c575c94f8
- evidence_id: book
  kind: primary_source
  reference: source:pmc:41467_2023_43235_MOESM12_ESM
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10651832/supplementaryFiles
    — Chen et al., source data workbook, Fig. 4 sheet, rows 78–83 for panel i.
  accessed_at: '2026-12-26T13:10:50Z'
  support: supports
  summary: The worksheet records counts and percentages of captures. Both comparison
    groups described in the text as capturing all animals include values below 100%
    at the later observation. The group illustrated in panel k has zero recorded captures
    in all five replicates at both observations. Zero captures cannot establish whether
    an animal approached.
  snapshot_sha256: ad1bac1286b0319b1c3b2950dacc28bf10f2986c8674afab9494542d744ca17b
- evidence_id: lin
  kind: primary_source
  reference: doi:10.1371/journal.pbio.3002400
  locator: https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002400&type=manuscript
    — Lin et al., Introduction, paragraph citing reference 10, and bibliography.
  accessed_at: '2026-12-26T13:10:50Z'
  support: supports
  summary: The attraction claim cites Hsueh et al. The DOI in reference 10 matches
    the first record excerpt. The cited passage is background for this question.
  snapshot_sha256: b3248b3dd4be8c3aa405882d0d530c28964bccee3156a2c48862be34fa5e1eee
assessments:
- assessment_id: approach
  area: identity
  topic: What counts as attraction?
  outcome: supported
  summary: The record concerns a microbial effect on the direction of nematode movement.
    The Results describe attraction to a ring, but the sequence in panel k documents
    only one encounter. It shows that a nematode can enter a ring and escape.
  target_ids:
  - traitmech:000721
  evidence_ids:
  - chen
  - figure
- assessment_id: counts
  area: scope
  topic: What do the reported percentages measure?
  outcome: supported
  summary: Panel i reports capture. Rows 80–83 record numbers and percentages of captures
    at two observations. The zero counts in the group illustrated in panel k cannot
    be interpreted as an absence of approaches. The images and the source table answer
    different questions.
  target_ids:
  - traitmech:000721
  evidence_ids:
  - chen
  - figure
  - book
- assessment_id: variation
  area: scope
  topic: Was capture complete in the other two groups?
  outcome: supported
  summary: The Results describe all animals as captured at the later observation.
    Row 83 contains at least one value below 100% in each comparison group. The difference
    between a visit and a capture holds without assuming complete capture.
  target_ids:
  - traitmech:000721
  evidence_ids:
  - chen
  - book
- assessment_id: citation
  area: graph
  topic: Does the later paper independently confirm the proposed mechanism?
  outcome: supported
  summary: Lin and colleagues cite Hsueh and colleagues in the introduction. Reference
    10 has the DOI already cited by the record. Repetition of the claim supplies neither
    a second behavioral test nor a causal explanation for the response.
  target_ids:
  - traitmech:000721
  evidence_ids:
  - lin
findings:
- finding_id: directed-approach
  issue_key: nematode-attraction-directed-approach-mechanism
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The microbial cause of directed movement remains unresolved
  description: The ring images document passage and escape. The numerical data describe
    capture. These observations cannot distinguish a preference for the ring from
    incidental entry. The citation in the later introduction refers back to an existing
    source and supplies no independent support for a microbial mechanism.
  target_ids:
  - traitmech:000721
  field_paths:
  - causal_graphs
  - discussions#nematode-attraction-source-and-mechanism-limits
  evidence_ids:
  - chen
  - figure
  - book
  - lin
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/nematode_attracting_activity.yaml
    role: authoritative trait record
actions:
- action_id: review-direction-evidence
  description: Reassess the mechanism when independent primary evidence of directed
    movement and its microbial cause is available.
  finding_ids:
  - directed-approach
  target_ids:
  - traitmech:000721
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/nematode_attracting_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Check whether the reported outcome distinguishes directed approach from an encounter,
    passage or capture.
  - Verify the microbial attribution in the original source and keep repeated citations
    separate from independent observations.
links:
- research/nematode_attracting_activity-movement-sources-2026-12-26.json
- research/nematode_attracting_activity-movement-research-2026-12-26.md
- history/records/nematode_attracting_activity/2026-12-26T131133Z-codex-976a34.yaml
- research/traits/physiology/nematode_attracting_activity-source-verification.json
- reviews/structured/20261013T233841Z-nematode-attracting-activity/review.yaml
- research/constricting-ring-causal-sources-2026-12-10.json
- research/fungal_nematophagy-causal-sources-2026-12-14.json
limitations:
- The original two record excerpts, references and source hashes match the earlier
  verification file and review. The original objects could not be matched by hash
  in the local worktree. This follow-up does not independently verify either excerpt
  against its original.
- The figure check used the original image and the source worksheet for panel i. The
  films were outside this review. Representative images do not quantify preference
  or identify a microbial signal.
- The later paper was checked for the provenance of the cited claim. Its introduction
  is not an independent test of attraction.
- The local catalog returned no matches for the identifiers checked. Earlier receipts
  for the four archived objects record publication as pending. No retrieval or registration
  was attempted.
tags:
- microbiology
- physiology
- attraction
```
