# Does a yeast penetration peg establish haustorium formation?

- Review: 20261226T191145Z-haustorium-and-peg
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T19:01:50Z
- Finished UTC: 2026-12-26T19:11:45Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A comparison with haustoria and an observation of a yeast peg answer different questions. Neither establishes the defining interface in the yeast. The record preserves its original example and keeps the formation mechanism open.

## Scope And Provenance

Review the evidence distinguishing a haustorial interface from a yeast peg.

Selection: The record had no graph. The archive contained a comparison with haustoria and a separate primary description of the yeast structure.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 830e15a90f5c1b5ad07de53c4eaedd535e8c565b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000663 | data/traits/morphology/microbial_haustorium_formation.yaml | maintained | microbial haustorium formation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000663 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000663 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000663 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000663 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000663 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000663 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000663 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000663 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000663 | The incremental audit reused the checked inventory. The new discussion introduces no protein or accession. |
| ground nodes | passed | True | traitmech:000663 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000663 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000663 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000663 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000663 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000663 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000663 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000663 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000663 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000663 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000663 | The dashboard reflects the new curation timestamp and 963 records with graphs. |
| focused tests | passed | True | traitmech:000663 | All 363 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations, rendered pages and the haustorium writer. |
| history recheck | passed | True | traitmech:000663 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000663 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000663 | The structural canonical example audit passed with live resolution disabled. The original example remains unchanged. |
| discussion and provenance tests | passed | True | traitmech:000663 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000663 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The candidate adds only a discussion. |
| source check | passed | True | traitmech:000663 | Checked the paper identifiers, the introduction and citation, the XML and PDF caption, and four terms in the archived Gene Ontology. |
| product comparison | passed | True | traitmech:000663 | The page and discussion index agree with the YAML. The priority data and graph audit remain unchanged. |
| qc | passed | True | traitmech:000663 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000663 | The 107 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What does this phenotype require?

identity: supported. Targets: traitmech:000663.

The defining observation is formation of a specialized outgrowth at an intimate interface with a living host cell. The field example illustrates one interface. Its micropore need not occur in every case.

### Does the description in 2019 identify a haustorium in S. schoenii?

evidence: supported. Targets: traitmech:000663.

The introduction uses an analogy and cites a paper whose title names a different species. The discussion preserves that limitation.

### What does the 2024 figure establish?

scope: supported. Targets: traitmech:000663.

Its caption identifies a peg. The XML and PDF agree, so the observations count once. The record keeps the comparison in a discussion and preserves the field example.

### Does an ontology term settle the classification?

scope: supported. Targets: traitmech:000663.

One process term describes a particular anatomical setting and the other specifies a purpose. The component hierarchy leaves the organismal phenotype hierarchy open.

### Is the separate report about branches a new direct observation?

evidence: supported. Targets: traitmech:000663.

The introduction attributes the observation to a prior paper. A reference alone is insufficient for a new organism example.

### Can a formation mechanism be assigned?

graph: unknown. Targets: traitmech:000663.

The reviewed morphology and cited accounts do not identify a causal chain explaining formation of the interface. The existing example remains the sole example and the mechanism remains open.

## Findings

### formation: Formation of the defining interface remains unexplained

major / open / confirmed; issue key: microbial-haustorium-interface-formation-gap.

The field observation describes a connection. The later yeast observations concern a peg and the other cited description is secondary. These sources leave the cause of haustorium formation unresolved.

## Recommended Actions And Acceptance Checks

### review-interface-evidence

Review direct observations of the defining structure and their causal interpretation in the same identified organism.

- Verify the organism, citation and observation of an interface separately from a resemblance or a feeding claim.
- Require direct support for the causal links and the applicable grounding checks before adding a graph.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/microbial_haustorium_formation.yaml; Definition, field example and new discussion | supports | The record describes an interface with a living cell. The field example records a micropore, while the new discussion asks what the yeast observations establish. |
| prior | history/records/microbial_haustorium_formation/2026-10-07T105906Z-codex-95ae40.yaml; Creation record | supports | The Tremella example predates this review. Its original article has not been rechecked here. |
| related | data/traits/morphology/fungal_arbuscule_formation.yaml; Definition and parent | supports | The arbuscule record describes a distinct phenotype and supplies no direct parent link to this record. |
| manifest | research/nutritional_fungal_mycoparasitism-causal-sources-2026-12-13.json; Three article objects from 2019 and 2024 | supports | The two XML files and the PDF match the checksums in the earlier inventory. |
| scope | data/traits/ecology/nutritional_fungal_mycoparasitism.yaml; Definition and evidence | supports | The nutrition record concerns obtaining nutrients. Its evidence cannot establish the identity of an interface by itself. |
| analogy | DOI:10.1371/journal.ppat.1007692; Introduction, paragraph 2 and reference 16 | supports | Junker and colleagues compare yeast pegs with haustoria. The cited title names S. fodiens. The comparison alone does not identify the interface in S. schoenii. |
| caption | DOI:10.1371/journal.ppat.1012503; Figure 1, caption title | supports | Rij and colleagues use the term penetration peg for the structure and describe its wall label. |
| page | DOI:10.1371/journal.ppat.1012503; Page 4, Figure 1 caption | supports | The PDF agrees with the XML. The two representations describe the same observation. |
| lead | DOI:10.7554/elife.79114; Introduction and bibliography entry bib45 | context_only | Passer and colleagues cite Ginns and Malloch for haustorial branches in another fungus. This is a secondary attribution for the observation in question. |
| ontology | https://release.geneontology.org/2026-08-05/ontology/go-basic.obo; GO release releases/2026-07-26 at GO:0075053, GO:0052094, GO:0085035 and GO:0085041 | supports | The two process terms refer to distinct anatomical and functional contexts. The arbuscule and haustorium entries describe components. |
| search | Local morphology evidence search; Worktree source archive and local literature catalog | unknown | The article and ontology matches distinguish a comparison from an observation of a specialized interface. The search did not identify a supported causal path for this record. |

## Limits And Additional Notes

- The 2019 introduction makes a comparison. Reference 16 was checked as a bibliographic entry only. The underlying paper was not reviewed.
- The 2024 publisher XML and PDF are two representations of one observation. The caption supports the structure name. This review does not infer a haustorial interface from its shape or wall label.
- The prior Tremella example is retained from the original record. Its field observations were not independently rechecked against the 1994 figures.
- The archived ontology is version specific. An annotation term cannot establish the identity or function of a structure in a particular organism.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T191145Z-haustorium-and-peg
kind: record
repository: CultureBotAI/TraitMech
title: Does a yeast penetration peg establish haustorium formation?
started_at: '2026-12-26T19:01:50Z'
finished_at: '2026-12-26T19:11:45Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the publisher XML, compared the caption
    with the PDF, traced the cited titles and checked the archived ontology and rendered
    discussion.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A comparison with haustoria and an observation of a yeast peg answer different
  questions. Neither establishes the defining interface in the yeast. The record preserves
  its original example and keeps the formation mechanism open.
scope:
  description: Review the evidence distinguishing a haustorial interface from a yeast
    peg.
  selection: The record had no graph. The archive contained a comparison with haustoria
    and a separate primary description of the yeast structure.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000663
  exclusions:
  - target: New review of the original field figures and papers cited in the introductions
    reason: The review used the existing example, two preserved articles and a separate
      citation lead. It did not obtain the cited papers.
  - target: Changes to related records and generalization across hosts
    reason: The reviewed material is insufficient to transfer observations across
      organisms.
source:
  git_revision: 830e15a90f5c1b5ad07de53c4eaedd535e8c565b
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
    sha256: a4dad101f9b2e05ac01c573fb291dae8e6dd4a90f8c780b08a958bb6256186e4
    role: context
  - path: app/discussions/data.js
    sha256: a7a882addc1d8938d7e8082e348b489e34a5d08175cd82d0dbd46931c48a7123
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
    sha256: 0e64a7613de0bb774ac5c7900e0756c9aed36fda8ab4f8445af4f8b3f37837cb
    role: context
  - path: data/traits/ecology/nutritional_fungal_mycoparasitism.yaml
    sha256: ca6f4d36efb10af5d883b0da844bae3ecee4c79d848acc61b4de6a3d6aa13b0c
    role: context
  - path: data/traits/morphology/fungal_arbuscule_formation.yaml
    sha256: 4057ca5a930476ebe1cfa3761294dba69072a603b77f3443d83bdba612b77c6c
    role: context
  - path: data/traits/morphology/microbial_haustorium_formation.yaml
    sha256: 1af55c832a55caf5dc29fa390dbecc9cd63ebdf92dabf556b2ed29f7f55821aa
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
  - path: history/records/fungal_arbuscule_formation/2026-10-07T132515Z-codex-7af269.yaml
    sha256: d441f81886d2c4ee4df02df07b5fb7bec206dd422e0e7deb93b26cd4085d2757
    role: context
  - path: history/records/fungal_arbuscule_formation/2026-12-14T210911Z-codex-545b34.yaml
    sha256: ba62b55172dd3668df0ca003feeaa80fb16fe0618683ed74924a05e50e00e913
    role: context
  - path: history/records/microbial_haustorium_formation/2026-10-07T105906Z-codex-95ae40.yaml
    sha256: 368643ed4b096f1942fc9b96b22f8ed2bc312fc44a6cf37886e82b21b578f620
    role: context
  - path: history/records/microbial_haustorium_formation/2026-10-07T132517Z-codex-b76f8d.yaml
    sha256: 1677f6d837905f2223ce51d3f3675eff16dd6408d58eeee96279709257a410ce
    role: context
  - path: history/records/microbial_haustorium_formation/2026-12-26T190439Z-codex-536dd6.yaml
    sha256: 0763d66a8ae2ddc4005b73b4e4ba593b0e3c2451868621af98f68bf62b728a1c
    role: context
  - path: history/records/nutritional_fungal_mycoparasitism/2026-10-13T112641Z-codex-9367c7.yaml
    sha256: 499cf1cc4adec86ff2dc0fd4254d76e35698bbc4a70f563f9e5a7a2dbe87be6a
    role: context
  - path: history/records/nutritional_fungal_mycoparasitism/2026-12-13T222935Z-codex-684556.yaml
    sha256: 683fb4d8c8f8d3039087c55a1c53feb5bcc0dfe4c788360e2a65d38932e561fa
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
    sha256: 9bcaffe86b12ed076fe4cb7f40929b8cc47e0e7bcdebc0f5736402f2c4349d5e
    role: context
  - path: pages/category/ecology.html
    sha256: 955f5433ecea6a9092e5c6a5c63aba1f887817ab3ea3032d9373b150d3447808
    role: context
  - path: pages/category/environment.html
    sha256: 6df10c9ab5df43216925bc0412e39a18a23a62840da29c3ad8e8e6bea89dafe6
    role: context
  - path: pages/category/genomics.html
    sha256: feff348992d9e68022f58ced66ca61f36e871917867a815f96148728a5ead26f
    role: context
  - path: pages/category/metabolism.html
    sha256: 96f1cd565eeb356a85ec245d00a1db4ab58ce1e54161dda85f5376f450d1bbd5
    role: context
  - path: pages/category/morphology.html
    sha256: 47bfa5dee03dfaf72672f223df8fdeef257438cff35319f8966f3ab391b9e888
    role: context
  - path: pages/category/observation.html
    sha256: 999df2a5360fe3a349ebb7bf5357231996fd997b955bb7eeabfcd801949be473
    role: context
  - path: pages/category/other.html
    sha256: 7f6bd5c7abe832ad4f05b988b5b47499be68cffd000065cdca72920960d0fd79
    role: context
  - path: pages/category/physiology.html
    sha256: 9540d1d5736877929bbdea0ba96470beb523e1e0bbe8472cecdb1c2dfa268866
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 59bf2d4d1cab624734b81b56256c1971c6a58de79b8d7ccc78dae2569d575dbc
    role: context
  - path: pages/category/upper.html
    sha256: edbc03726a07d48e3956a36f2e37848b64cf0c0a890bce4c43f3c464657c1cd3
    role: context
  - path: pages/data/traits.json
    sha256: e34ee0cd68edd76c2f6bd51332876dd88e3332f67ab6539d3728da2d9aaaf135
    role: context
  - path: pages/graph.html
    sha256: 59eb7099178908b96c01ed1ea5146302e77ebcea92a1c7aa1d45bc44679e9a73
    role: context
  - path: pages/index.html
    sha256: 875d16fc930da074cadd4d4aaddf377e4bf423babe282e7992e4eeb77f141bc4
    role: context
  - path: pages/map.html
    sha256: bd6d2f377106c846565db7438dbdecd2f49a231985052a8e2c549917f891be56
    role: context
  - path: pages/sequence-map.html
    sha256: fa41ca51adaa21db376d73afd4ea925284d26b9ec7673770e3bc75d07440bea4
    role: context
  - path: pages/traits/morphology/microbial_haustorium_formation.html
    sha256: 6888def8a41db6a00dfd6f5c26e5d10725f95cc02d0be75dc36929f640c9e0fb
    role: context
  - path: pages/umap.html
    sha256: 350d728722ebab25b298a312dc308746a440a273702cab0e2db54fd6b87057ca
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 03e11e35a37433f317a245daf577195322e4039fff766c5ca39c222d68088028
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 1a6de13f57a214c362ace0b4343fd634aaf369cad5e1480a24ced3c96c0d156a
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
  - path: research/fungal_arbuscule_formation-causal-research-2026-12-14.md
    sha256: bce6e4ba96286cecc1edf60879b7ed7864b0ef27499574288050092f3d4c3c78
    role: context
  - path: research/gram_stain-causal-sources-2026-12-26.json
    sha256: d00e5fd94bcc3076f3f7aab27603c9235e9375b07df1f33525ac02bffee29532
    role: context
  - path: research/homothallism-causal-sources-2026-12-16.json
    sha256: bbede190354eac2ea263fd4acb823bc7ea52127032a4d4ea15218eb4eb0583fc
    role: context
  - path: research/microbial_haustorium_formation-interface-research-2026-12-26.md
    sha256: 21314734c37db4455f940e12450df6d0e1d3d04a18dcc6b958fc1d4cf6cf9f6c
    role: context
  - path: research/microbial_haustorium_formation-interface-sources-2026-12-26.json
    sha256: 704e6e851536f08406cfb5111cc129b58ac6e0835e9bcd4d330c99934327cb5a
    role: context
  - path: research/nutritional_fungal_mycoparasitism-causal-research-2026-12-13.md
    sha256: 5ced6a550e7b0dfa18f68e257307edf2441b3ea4d54a8e538f0ca4ba6fda0117
    role: context
  - path: research/nutritional_fungal_mycoparasitism-causal-sources-2026-12-13.json
    sha256: d10045f5a51731444085f30fae9a85c4fe795d908ca447ebe914cb9d6df1c2e4
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_microbial_haustorium_formation_trait.py
    sha256: fd505889d281c8c2f227984aa7360a56ce8d77fcffa652fbfba36505f72d770a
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
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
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
  - path: tests/test_add_microbial_haustorium_formation_trait.py
    sha256: 7a9061775d26ee8e128d2f909f4f854d1ace65dafe75be8604d268370b2d816c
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
  path: data/traits/morphology/microbial_haustorium_formation.yaml
  target_id: traitmech:000663
  label: microbial haustorium formation
  ownership_note: Distinguish a direct observation of a haustorial interface from
    an anatomical analogy or cited description. Check whether the local evidence explains
    formation.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The new discussion
    introduces no protein or accession.
  target_ids:
  - traitmech:000663
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000663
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
  - traitmech:000663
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
  - traitmech:000663
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 963 records with
    graphs.
  target_ids:
  - traitmech:000663
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 363 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations, rendered pages and the haustorium writer.
  target_ids:
  - traitmech:000663
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_microbial_haustorium_formation_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000663
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000663
  command: just validate-strict data/traits/morphology/microbial_haustorium_formation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The original example remains unchanged.
  target_ids:
  - traitmech:000663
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
  - traitmech:000663
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The candidate
    adds only a discussion.
  target_ids:
  - traitmech:000663
  command: .venv/bin/python .temp/causal-20261210/haustorium-boundary-m5-v1706/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the paper identifiers, the introduction and citation, the XML and
    PDF caption, and four terms in the archived Gene Ontology.
  target_ids:
  - traitmech:000663
  command: .venv/bin/python .temp/causal-20261210/haustorium-boundary-m5-v1706/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The page and discussion index agree with the YAML. The priority data and
    graph audit remain unchanged.
  target_ids:
  - traitmech:000663
  command: .venv/bin/python .temp/causal-20261210/haustorium-boundary-m5-v1706/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000663
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 107 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000663
  command: .venv/bin/python .temp/causal-20261210/haustorium-boundary-m5-v1706/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/microbial_haustorium_formation.yaml
  locator: Definition, field example and new discussion
  accessed_at: '2026-12-26T19:11:45Z'
  support: supports
  summary: The record describes an interface with a living cell. The field example
    records a micropore, while the new discussion asks what the yeast observations
    establish.
  snapshot_sha256: 1af55c832a55caf5dc29fa390dbecc9cd63ebdf92dabf556b2ed29f7f55821aa
- evidence_id: prior
  kind: record_content
  reference: history/records/microbial_haustorium_formation/2026-10-07T105906Z-codex-95ae40.yaml
  locator: Creation record
  accessed_at: '2026-12-26T19:11:45Z'
  support: supports
  summary: The Tremella example predates this review. Its original article has not
    been rechecked here.
  snapshot_sha256: 368643ed4b096f1942fc9b96b22f8ed2bc312fc44a6cf37886e82b21b578f620
- evidence_id: related
  kind: record_content
  reference: data/traits/morphology/fungal_arbuscule_formation.yaml
  locator: Definition and parent
  accessed_at: '2026-12-26T19:11:45Z'
  support: supports
  summary: The arbuscule record describes a distinct phenotype and supplies no direct
    parent link to this record.
  snapshot_sha256: 4057ca5a930476ebe1cfa3761294dba69072a603b77f3443d83bdba612b77c6c
- evidence_id: manifest
  kind: record_content
  reference: research/nutritional_fungal_mycoparasitism-causal-sources-2026-12-13.json
  locator: Three article objects from 2019 and 2024
  accessed_at: '2026-12-26T19:11:45Z'
  support: supports
  summary: The two XML files and the PDF match the checksums in the earlier inventory.
  snapshot_sha256: d10045f5a51731444085f30fae9a85c4fe795d908ca447ebe914cb9d6df1c2e4
- evidence_id: scope
  kind: record_content
  reference: data/traits/ecology/nutritional_fungal_mycoparasitism.yaml
  locator: Definition and evidence
  accessed_at: '2026-12-26T19:11:45Z'
  support: supports
  summary: The nutrition record concerns obtaining nutrients. Its evidence cannot
    establish the identity of an interface by itself.
  snapshot_sha256: ca6f4d36efb10af5d883b0da844bae3ecee4c79d848acc61b4de6a3d6aa13b0c
- evidence_id: analogy
  kind: primary_source
  reference: DOI:10.1371/journal.ppat.1007692
  locator: Introduction, paragraph 2 and reference 16
  accessed_at: '2026-12-26T19:11:45Z'
  support: supports
  summary: Junker and colleagues compare yeast pegs with haustoria. The cited title
    names S. fodiens. The comparison alone does not identify the interface in S. schoenii.
  snapshot_sha256: 0c11b64f953e00e4223dc650617c3c7c00af7ff65c18ebe789bebc0ce45befa5
- evidence_id: caption
  kind: primary_source
  reference: DOI:10.1371/journal.ppat.1012503
  locator: Figure 1, caption title
  accessed_at: '2026-12-26T19:11:45Z'
  support: supports
  summary: Rij and colleagues use the term penetration peg for the structure and describe
    its wall label.
  snapshot_sha256: d2263b25d5b081079fb2562a59923ae56da06838cd4a3dcc6d6b1f512aababa4
- evidence_id: page
  kind: primary_source
  reference: DOI:10.1371/journal.ppat.1012503
  locator: Page 4, Figure 1 caption
  accessed_at: '2026-12-26T19:11:45Z'
  support: supports
  summary: The PDF agrees with the XML. The two representations describe the same
    observation.
  snapshot_sha256: 8e78619beac5a9820d260daec3febb9fcaca5c1b3548ed9fed1dbd345d5a9127
- evidence_id: lead
  kind: primary_source
  reference: DOI:10.7554/elife.79114
  locator: Introduction and bibliography entry bib45
  accessed_at: '2026-12-26T19:11:45Z'
  support: context_only
  summary: Passer and colleagues cite Ginns and Malloch for haustorial branches in
    another fungus. This is a secondary attribution for the observation in question.
  snapshot_sha256: 90bc23357be7a103c3e5f9eaa34a4bf4839e5a7e64e146aa73b9c4191773149b
- evidence_id: ontology
  kind: database
  reference: https://release.geneontology.org/2026-08-05/ontology/go-basic.obo
  locator: GO release releases/2026-07-26 at GO:0075053, GO:0052094, GO:0085035 and
    GO:0085041
  accessed_at: '2026-12-26T19:11:45Z'
  support: supports
  summary: The two process terms refer to distinct anatomical and functional contexts.
    The arbuscule and haustorium entries describe components.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: search
  kind: search
  reference: Local morphology evidence search
  locator: Worktree source archive and local literature catalog
  accessed_at: '2026-12-26T19:02:57Z'
  support: unknown
  summary: The article and ontology matches distinguish a comparison from an observation
    of a specialized interface. The search did not identify a supported causal path
    for this record.
  snapshot_sha256: b09eb032944fe37ef48bfb7ab6cdb8cc7f03d60b0288237c02726730c4da319a
  search_scope: Searched 4,966 archived files including ignored paths and 1,486 additional
    local library objects for the structure name, field taxa and source identifiers.
    Also checked catalog metadata, one large PDF and 68 files without extractable
    PDF text. No OCR. Uncached and unsupported objects and incomplete text layers
    limit coverage.
assessments:
- assessment_id: identity
  area: identity
  topic: What does this phenotype require?
  outcome: supported
  summary: The defining observation is formation of a specialized outgrowth at an
    intimate interface with a living host cell. The field example illustrates one
    interface. Its micropore need not occur in every case.
  target_ids:
  - traitmech:000663
  evidence_ids:
  - record
  - prior
- assessment_id: source
  area: evidence
  topic: Does the description in 2019 identify a haustorium in S. schoenii?
  outcome: supported
  summary: The introduction uses an analogy and cites a paper whose title names a
    different species. The discussion preserves that limitation.
  target_ids:
  - traitmech:000663
  evidence_ids:
  - analogy
  - caption
  - manifest
- assessment_id: scope
  area: scope
  topic: What does the 2024 figure establish?
  outcome: supported
  summary: Its caption identifies a peg. The XML and PDF agree, so the observations
    count once. The record keeps the comparison in a discussion and preserves the
    field example.
  target_ids:
  - traitmech:000663
  evidence_ids:
  - record
  - caption
  - page
- assessment_id: terms
  area: scope
  topic: Does an ontology term settle the classification?
  outcome: supported
  summary: One process term describes a particular anatomical setting and the other
    specifies a purpose. The component hierarchy leaves the organismal phenotype hierarchy
    open.
  target_ids:
  - traitmech:000663
  evidence_ids:
  - ontology
  - related
  - scope
- assessment_id: example
  area: evidence
  topic: Is the separate report about branches a new direct observation?
  outcome: supported
  summary: The introduction attributes the observation to a prior paper. A reference
    alone is insufficient for a new organism example.
  target_ids:
  - traitmech:000663
  evidence_ids:
  - lead
  - search
- assessment_id: mechanism
  area: graph
  topic: Can a formation mechanism be assigned?
  outcome: unknown
  summary: The reviewed morphology and cited accounts do not identify a causal chain
    explaining formation of the interface. The existing example remains the sole example
    and the mechanism remains open.
  target_ids:
  - traitmech:000663
  evidence_ids:
  - record
  - analogy
  - caption
  - page
  - lead
  - search
findings:
- finding_id: formation
  issue_key: microbial-haustorium-interface-formation-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Formation of the defining interface remains unexplained
  description: The field observation describes a connection. The later yeast observations
    concern a peg and the other cited description is secondary. These sources leave
    the cause of haustorium formation unresolved.
  target_ids:
  - traitmech:000663
  field_paths:
  - causal_graphs
  - discussions#microbial-haustorium-yeast-peg-evidence
  evidence_ids:
  - record
  - analogy
  - caption
  - page
  - lead
  - search
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/microbial_haustorium_formation.yaml
    role: authoritative trait record
actions:
- action_id: review-interface-evidence
  description: Review direct observations of the defining structure and their causal
    interpretation in the same identified organism.
  finding_ids:
  - formation
  target_ids:
  - traitmech:000663
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/morphology/microbial_haustorium_formation.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the organism, citation and observation of an interface separately from
    a resemblance or a feeding claim.
  - Require direct support for the causal links and the applicable grounding checks
    before adding a graph.
links:
- research/microbial_haustorium_formation-interface-sources-2026-12-26.json
- research/microbial_haustorium_formation-interface-research-2026-12-26.md
- history/records/microbial_haustorium_formation/2026-12-26T190439Z-codex-536dd6.yaml
- research/nutritional_fungal_mycoparasitism-causal-sources-2026-12-13.json
- research/homothallism-causal-sources-2026-12-16.json
- research/gram_stain-causal-sources-2026-12-26.json
- history/records/microbial_haustorium_formation/2026-10-07T105906Z-codex-95ae40.yaml
- history/records/microbial_haustorium_formation/2026-10-07T132517Z-codex-b76f8d.yaml
limitations:
- The 2019 introduction makes a comparison. Reference 16 was checked as a bibliographic
  entry only. The underlying paper was not reviewed.
- The 2024 publisher XML and PDF are two representations of one observation. The caption
  supports the structure name. This review does not infer a haustorial interface from
  its shape or wall label.
- The prior Tremella example is retained from the original record. Its field observations
  were not independently rechecked against the 1994 figures.
- The archived ontology is version specific. An annotation term cannot establish the
  identity or function of a structure in a particular organism.
tags:
- microbiology
- morphology
- haustorium
```
