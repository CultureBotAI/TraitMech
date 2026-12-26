# How do the two partners fare in a commensal association?

- Review: 20261226T150347Z-commensalism-and-partner-fitness
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T14:56:57Z
- Finished UTC: 2026-12-26T15:03:47Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The revised classification distinguishes a benefit to the microorganism from little net effect on its partner. The bacterial study illustrates why growth rate and final abundance can give different impressions. The earlier example remains unverified.

## Scope And Provenance

Check the definition source, graph, measurements and scope of the earlier species claim.

Selection: The previous graph linked colonization to commensalism and treated absence of visible harm as a fitness criterion. Its ten relationships lacked source excerpts.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 61d92c7fc63553f16e7906cb21557809e9e4d4ac.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000042 | data/traits/ecology/commensalism.yaml | maintained | commensalism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000042 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000042 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000042 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000042 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000042 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000042 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000042 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000042 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000042 | The incremental audit reused the verified inventory. The two superseded protein nodes had no accessions or protein examples. The set of protein accessions did not change. |
| ground nodes | passed | True | traitmech:000042 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000042 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000042 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000042 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000042 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000042 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000042 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000042 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000042 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000042 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000042 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000042 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000042 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000042 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000042 | The structural canonical example audit passed with live resolution disabled. The prior species citation is recorded in the inventory pending verification of both partner outcomes. |
| discussion and provenance tests | passed | True | traitmech:000042 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000042 | All ten excerpts matched archived sources. The record passed the guarded round trip and the checks for graphs, predicates, species examples, excerpts and discussion anchors. |
| source check | passed | True | traitmech:000042 | Checked identifiers, the review definition, the growth comparison, the version of the algal preprint, the earlier animal association abstract and the PATO growth rate label. |
| product comparison | passed | True | traitmech:000042 | Checked the rendered graph and discussion anchor. The graph retains its identifier and has one component. The example remains open on the dashboard and its earlier citation remains in the source inventory. |
| qc | passed | True | traitmech:000042 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000042 | The 95 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What distinguishes commensalism from other symbioses?

identity: supported. Targets: traitmech:000042.

One species benefits while the net effect on the other is negligible. The ecological review directly defines the combination. The broader review puts that outcome in the context of symbiosis.

### How can two measures give different impressions of the same partner?

evidence: supported. Targets: traitmech:000042.

The authors report an 18% decrease in the specific growth rate of Halomonas HL-48. The estimates of its abundance at 46 hours were very similar. The authors used the latter comparison to classify the association. A similar endpoint leaves the earlier difference intact.

### Does an unchanged transcriptome establish a neutral effect on algal fitness?

scope: supported. Targets: traitmech:000042.

The preprint describes little difference between algal expression profiles. That comparison leaves open whether algal survival or reproduction was affected.

### What is the disposition of the earlier species example?

nomenclature: supported. Targets: traitmech:000042.

The old note identifies a common skin inhabitant. Its citation could not be verified. The original name, taxon identifier, citation and note remain in the inventory. The record has an open slot for an example with evidence for both outcomes.

### Does a route to host colonization determine the sign of the interaction?

graph: supported. Targets: traitmech:000042.

Symbioses can have different effects on a host. Presence on a host does not identify the fitness effect. The revised graph links each criterion to the relevant evidence and preserves the open question about neutrality.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| netreview | doi:10.1146/annurev-ecolsys-011720-040844; https://api.crossref.org/works/10.1146/annurev-ecolsys-011720-040844 — Review abstract in Crossref, opening definition. | supports | The definition refers to the net effect of the association on both species. |
| continuum | doi:10.1038/s41579-021-00550-7; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=33875863&amp;retmode=xml — PubMed abstract, range of symbiotic effects. | supports | The review includes neutral, harmful and beneficial outcomes for a host. |
| tworates | doi:10.1038/s41598-017-18630-1; https://pmc-oa-opendata.s3.amazonaws.com/PMC5762899.1/PMC5762899.1.xml — PMC article, Results concerning Figure 1C and the Methods describing the growth curves. | supports | The authors report a lower growth rate for one partner but almost identical estimates of final abundance. They use the latter observation to interpret the relationship. The estimates combine optical density and a measure of the relative abundance of each partner. |
| algarecord | doi:10.64898/2026.02.09.704904; https://api.biorxiv.org/details/biorxiv/10.64898/2026.02.09.704904/na/json — Archived preprint abstract, version 1, comparison of algal transcriptomes. | supports | The authors infer a bacterial benefit and report little difference between algal transcriptomes. The latter is an indirect measure of the effect on the algae. |
| hostscope | doi:10.1073/pnas.1218525110; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=23391737&amp;retmode=xml — PubMed abstract of the earlier citation for colonization. | supports | The abstract concerns relationships between animals and bacteria in general. It does not establish both outcomes for the earlier skin example. |
| oldclaims | Earlier molecular citations and the skin example; DOI 10.1126/science.adi3338, DOI 10.3389/fcimb.2024.1357631 and PMID 33180890 | unknown | The cited publications could not be verified in the inspected materials. The original identifiers and the species attribution are preserved in the source inventory. |

## Limits And Additional Notes

- The net effect on a partner depends on context and the interval of observation. Similar final abundance in one study does not establish equivalent reproductive fitness over longer periods.
- The paired growth comparison was checked in the article text. We did not remeasure Figure 1. The other sources were available as abstracts. The algal account comes from version 1 of a preprint.
- Two prior molecular references and the earlier skin example citation were outside the verified sources. Their identifiers remain in this inventory. The example slot is open.
- Local catalog queries by the eight identifiers returned no entries. Earlier registration receipts for the five archived objects were pending. No acquisition or registration was attempted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T150347Z-commensalism-and-partner-fitness
kind: record
repository: CultureBotAI/TraitMech
title: How do the two partners fare in a commensal association?
started_at: '2026-12-26T14:56:57Z'
finished_at: '2026-12-26T15:03:47Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the definition and the two growth measures
    against the archived sources, then checked every edge and the previous example
    separately.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The revised classification distinguishes a benefit to the microorganism from
  little net effect on its partner. The bacterial study illustrates why growth rate
  and final abundance can give different impressions. The earlier example remains
  unverified.
scope:
  description: Check the definition source, graph, measurements and scope of the earlier
    species claim.
  selection: The previous graph linked colonization to commensalism and treated absence
    of visible harm as a fitness criterion. Its ten relationships lacked source excerpts.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000042
  exclusions:
  - target: Verification of a new canonical example
    reason: The microbial comparisons illustrate the choice of measurements. They
      leave the earlier example and long-term reproductive effects unresolved.
  - target: Molecular contributors to occupancy of a host
    reason: These do not determine the fitness outcome that distinguishes commensalism.
      Two earlier citations remain unverified.
source:
  git_revision: 61d92c7fc63553f16e7906cb21557809e9e4d4ac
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
  - path: app/dashboard/priority.html
    sha256: 2cd1761f0e71eafc51867e5bea449ef20a9b5b519bd5698d2fdacf3a09d38105
    role: context
  - path: app/dashboard/priority.json
    sha256: 61d25c8f26d4477a49b665ff9a19627e14eef35e441bbb94bce0bfde9b395756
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
    sha256: de16186bf8765c76a93197b69d08721bf1f607eb8ffbf18925ffc6ab39d27e39
    role: context
  - path: data/traits/ecology/commensalism.yaml
    sha256: d86918c386e8649b01ce931c5c40aa17194201dd372ed607d3efdb179eb7c92d
    role: target
  - path: data/traits/ecology/symbiosis.yaml
    sha256: 375d7b205ec2274a07df6df59dcd5ea5874d69e87f6ad77e04cc9391475c6bc3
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
  - path: history/records/commensalism/2026-12-26T145823Z-codex-702e45.yaml
    sha256: 3d46694d5ec597168177b07bf607f6dae5cdd1fc10a8c0182556c3e59595aaf1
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
    sha256: cef665d4f1929348e0f079c915c99603d6299857ed9346b8293e4e8796a0790f
    role: context
  - path: pages/category/ecology.html
    sha256: 35b4a1d8fabb9c023f97e188f7a73850f9815b2b4b32664227c1c45344de048b
    role: context
  - path: pages/category/environment.html
    sha256: d01c2bdc97ec723d8eb88374416ee114ec75c85683d419a043eb9eb41a9f4c67
    role: context
  - path: pages/category/genomics.html
    sha256: 3526edcb0b3d6b1c4b7597f9e137ce1b2e7313e33d04eb833052b23d234187fc
    role: context
  - path: pages/category/metabolism.html
    sha256: b8fa0ad5b3e090ba2445da805ac9e5c5f036b160f29dd2a06f125b33d8b07c8e
    role: context
  - path: pages/category/morphology.html
    sha256: 9c2c55958054bd7258fed87c27fa5f4fe93dfcfc6f87df7c820cb8959e81362c
    role: context
  - path: pages/category/observation.html
    sha256: c3e73054b7c57f90bda5a2a08da2f34d5c37f0594e7cd8d62b5c1fd1c1098c5e
    role: context
  - path: pages/category/other.html
    sha256: 07b583b3125bd3a1330ffadea0ca326fbe899c96a4661c5db0614f222cdc08d5
    role: context
  - path: pages/category/physiology.html
    sha256: e2e3c72e8f45aceaa16e9e5979b2e730df183861cc340ba23e1a967b000bb1af
    role: context
  - path: pages/category/quantitative_property.html
    sha256: e8511b28c903ece50c58f434aecf6f3a585ac7cc78c145620323661adce09717
    role: context
  - path: pages/category/upper.html
    sha256: 3efa32d1dbd6939623a8327d3040a80f1430d725035aee0c92669987187e1889
    role: context
  - path: pages/data/traits.json
    sha256: a26df68968eb0e08a1bffc7ddd8cd9f6392fd9512686c849d4ca32a7caef82a8
    role: context
  - path: pages/graph.html
    sha256: c83f679efc29ddac5fb0a852361b752ec728e06b699a9396a6d7c621795157d8
    role: context
  - path: pages/index.html
    sha256: 16f7fe3e1f55534114633a18a7ba9527c46faf3f6d8faf82bd345cfb47839fe7
    role: context
  - path: pages/map.html
    sha256: f5e55f35514f3081af89b68f3d8a6a324792471d693502a13d2de90e9b2ea423
    role: context
  - path: pages/sequence-map.html
    sha256: 32c2d3db77e3a302b4c7c5d3bed46b16659d2b1e6b66380774e1f14e4418035c
    role: context
  - path: pages/traits/ecology/commensalism.html
    sha256: f49c3bfc8ef532439e355d69fe415eac1368674e817c3c2cf34a31d81e94f068
    role: context
  - path: pages/umap.html
    sha256: 020eefb60d6bc03053b2aae4baaa0e09daf11bde1309b0fdbed398500e5a9a9b
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 062f511d660dd20472a72cc2c8e912b262550faefddb444038a740252e382f9f
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: cfe8556d76d8771d66a745da98426959b7ff7e54c82d89dfe273af39d1be61b2
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 2add3aefda703058d01eb48413abc023373126e4281c249c5a64ed5c79c5f1b2
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 989b974f20bfc8c1c77aa593393029fc8f245cb64162958d332b82ca15589ba6
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/commensalism-fitness-research-2026-12-26.md
    sha256: a1b7042f9f0d681b6db6c2bf7abe9bc0b328e46e2c75c093d01c57bdeb54917a
    role: context
  - path: research/commensalism-fitness-sources-2026-12-26.json
    sha256: 7ed7ea38f9018868c2f2ee4899e92538e971c2c05a3356a77172b235ffe612dc
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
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
  path: data/traits/ecology/commensalism.yaml
  target_id: traitmech:000042
  label: commensalism
  ownership_note: Check how the authors measured effects on each partner. Distinguish
    a small or undetectable change in host fitness from permanent neutrality.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the verified inventory. The two superseded
    protein nodes had no accessions or protein examples. The set of protein accessions
    did not change.
  target_ids:
  - traitmech:000042
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000042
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
  - traitmech:000042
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
  - traitmech:000042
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
  - traitmech:000042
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
  - traitmech:000042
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
  - traitmech:000042
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000042
  command: just validate-strict data/traits/ecology/commensalism.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The prior species citation is recorded in the inventory pending verification of
    both partner outcomes.
  target_ids:
  - traitmech:000042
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
  - traitmech:000042
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All ten excerpts matched archived sources. The record passed the guarded
    round trip and the checks for graphs, predicates, species examples, excerpts and
    discussion anchors.
  target_ids:
  - traitmech:000042
  command: .venv/bin/python .temp/causal-20261210/partner-fitness-m5-v1683/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked identifiers, the review definition, the growth comparison, the
    version of the algal preprint, the earlier animal association abstract and the
    PATO growth rate label.
  target_ids:
  - traitmech:000042
  command: .venv/bin/python .temp/causal-20261210/partner-fitness-m5-v1683/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the rendered graph and discussion anchor. The graph retains its
    identifier and has one component. The example remains open on the dashboard and
    its earlier citation remains in the source inventory.
  target_ids:
  - traitmech:000042
  command: .venv/bin/python .temp/causal-20261210/partner-fitness-m5-v1683/verify_products.py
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
  - traitmech:000042
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 95 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000042
  command: .venv/bin/python .temp/causal-20261210/partner-fitness-m5-v1683/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: netreview
  kind: prior_review
  reference: doi:10.1146/annurev-ecolsys-011720-040844
  locator: https://api.crossref.org/works/10.1146/annurev-ecolsys-011720-040844 —
    Review abstract in Crossref, opening definition.
  accessed_at: '2026-12-26T14:56:57Z'
  support: supports
  summary: The definition refers to the net effect of the association on both species.
  snapshot_sha256: c8a4671e00b56e67bcf14d34f6e8467db1d8822efc422cad54eb21bca1a28eb2
- evidence_id: continuum
  kind: prior_review
  reference: doi:10.1038/s41579-021-00550-7
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=33875863&retmode=xml
    — PubMed abstract, range of symbiotic effects.
  accessed_at: '2026-12-26T14:56:57Z'
  support: supports
  summary: The review includes neutral, harmful and beneficial outcomes for a host.
  snapshot_sha256: b22faa87ed268e89752f34b9396d1068b764d20d834a2082f18e33388c85cec4
- evidence_id: tworates
  kind: primary_source
  reference: doi:10.1038/s41598-017-18630-1
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5762899.1/PMC5762899.1.xml
    — PMC article, Results concerning Figure 1C and the Methods describing the growth
    curves.
  accessed_at: '2026-12-26T14:56:57Z'
  support: supports
  summary: The authors report a lower growth rate for one partner but almost identical
    estimates of final abundance. They use the latter observation to interpret the
    relationship. The estimates combine optical density and a measure of the relative
    abundance of each partner.
  snapshot_sha256: 018c7fc4df9923876553561bf1b53b5ec1af4dda3f189d424a55feb286cc77ac
- evidence_id: algarecord
  kind: primary_source
  reference: doi:10.64898/2026.02.09.704904
  locator: https://api.biorxiv.org/details/biorxiv/10.64898/2026.02.09.704904/na/json
    — Archived preprint abstract, version 1, comparison of algal transcriptomes.
  accessed_at: '2026-12-26T14:56:57Z'
  support: supports
  summary: The authors infer a bacterial benefit and report little difference between
    algal transcriptomes. The latter is an indirect measure of the effect on the algae.
  snapshot_sha256: a9b4bdc0f92d199d37fd1cf752ff76df21ed43e1640554fa2545ec198728ed28
- evidence_id: hostscope
  kind: prior_review
  reference: doi:10.1073/pnas.1218525110
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=23391737&retmode=xml
    — PubMed abstract of the earlier citation for colonization.
  accessed_at: '2026-12-26T14:56:57Z'
  support: supports
  summary: The abstract concerns relationships between animals and bacteria in general.
    It does not establish both outcomes for the earlier skin example.
  snapshot_sha256: c96d4498d05e20fbdbf9bea9c8e0e50d15859daa8d3cbc39fc93aaddfc4e62f4
- evidence_id: oldclaims
  kind: search
  reference: Earlier molecular citations and the skin example
  locator: DOI 10.1126/science.adi3338, DOI 10.3389/fcimb.2024.1357631 and PMID 33180890
  accessed_at: '2026-12-26T14:57:24Z'
  support: unknown
  summary: The cited publications could not be verified in the inspected materials.
    The original identifiers and the species attribution are preserved in the source
    inventory.
  snapshot_sha256: a4f07a4776f0c4c75b6a9f301987fa4cdf60e80e65b94911f23bcc82632677c3
  search_scope: Local library lookup and worktree text search by these three identifiers,
    including hidden and ignored paths. The 182 matches include working copies, queue
    metadata, records, scripts and research summaries. No matching path under the
    source archive. This was not an alias or binary search.
assessments:
- assessment_id: balance
  area: identity
  topic: What distinguishes commensalism from other symbioses?
  outcome: supported
  summary: One species benefits while the net effect on the other is negligible. The
    ecological review directly defines the combination. The broader review puts that
    outcome in the context of symbiosis.
  target_ids:
  - traitmech:000042
  evidence_ids:
  - netreview
  - continuum
- assessment_id: measurement
  area: evidence
  topic: How can two measures give different impressions of the same partner?
  outcome: supported
  summary: The authors report an 18% decrease in the specific growth rate of Halomonas
    HL-48. The estimates of its abundance at 46 hours were very similar. The authors
    used the latter comparison to classify the association. A similar endpoint leaves
    the earlier difference intact.
  target_ids:
  - traitmech:000042
  evidence_ids:
  - tworates
- assessment_id: host
  area: scope
  topic: Does an unchanged transcriptome establish a neutral effect on algal fitness?
  outcome: supported
  summary: The preprint describes little difference between algal expression profiles.
    That comparison leaves open whether algal survival or reproduction was affected.
  target_ids:
  - traitmech:000042
  evidence_ids:
  - algarecord
- assessment_id: example
  area: nomenclature
  topic: What is the disposition of the earlier species example?
  outcome: supported
  summary: The old note identifies a common skin inhabitant. Its citation could not
    be verified. The original name, taxon identifier, citation and note remain in
    the inventory. The record has an open slot for an example with evidence for both
    outcomes.
  target_ids:
  - traitmech:000042
  evidence_ids:
  - hostscope
  - oldclaims
- assessment_id: graph
  area: graph
  topic: Does a route to host colonization determine the sign of the interaction?
  outcome: supported
  summary: Symbioses can have different effects on a host. Presence on a host does
    not identify the fitness effect. The revised graph links each criterion to the
    relevant evidence and preserves the open question about neutrality.
  target_ids:
  - traitmech:000042
  evidence_ids:
  - hostscope
  - continuum
  - netreview
  - oldclaims
findings: []
actions: []
links:
- research/commensalism-fitness-sources-2026-12-26.json
- research/commensalism-fitness-research-2026-12-26.md
- history/records/commensalism/2026-12-26T145823Z-codex-702e45.yaml
limitations:
- The net effect on a partner depends on context and the interval of observation.
  Similar final abundance in one study does not establish equivalent reproductive
  fitness over longer periods.
- The paired growth comparison was checked in the article text. We did not remeasure
  Figure 1. The other sources were available as abstracts. The algal account comes
  from version 1 of a preprint.
- Two prior molecular references and the earlier skin example citation were outside
  the verified sources. Their identifiers remain in this inventory. The example slot
  is open.
- Local catalog queries by the eight identifiers returned no entries. Earlier registration
  receipts for the five archived objects were pending. No acquisition or registration
  was attempted.
tags:
- microbiology
- ecology
- commensalism
```
