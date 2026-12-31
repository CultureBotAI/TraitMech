# How far does a coastal isolate establish a marine distribution?

- Review: 20261226T143003Z-habitat-isolate-and-community
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T14:23:50Z
- Finished UTC: 2026-12-26T14:30:03Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The strain came from the Oregon coast. Related populations were compared across marine environments. The graph now separates those observations from variation in the composition of communities. All retained associations have verified excerpts. Two prior studies remain outside the verified evidence.

## Scope And Provenance

Check the boundaries of the ecological classification and the attribution of every association in the revised graph.

Selection: The earlier graph had two components and lacked excerpts on its eight edges. The strain note attributed the location to a broad genome study.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base a3da3cdb54b786f9e56d134d8ef050e57b9047c9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000047 | data/traits/ecology/habitat_association.yaml | maintained | habitat association |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000047 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000047 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000047 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000047 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000047 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000047 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000047 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000047 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000047 | The incremental audit reused the verified inventory. The superseded contextual protein node had no accession or protein example. The set of protein accessions did not change. |
| ground nodes | passed | True | traitmech:000047 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000047 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000047 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000047 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000047 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000047 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000047 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000047 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000047 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000047 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000047 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000047 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000047 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000047 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000047 | The structural canonical example audit passed with live resolution disabled. The strain identifier, scientific name and rank were checked against a local NCBI response. |
| discussion and provenance tests | passed | True | traitmech:000047 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000047 | All 16 evidence occurrences matched text in archived abstracts. The guarded round trip, graph, predicate, example, snippet and discussion checks passed. |
| source check | passed | True | traitmech:000047 | Verified the five article identifiers against PubMed records, checked the cited text and confirmed the strain entry. The genome paper and the population comparison support different levels of attribution. |
| product comparison | passed | True | traitmech:000047 | Checked the rendered graph, examples and evidence, graph coverage, changes in grounding counts and the priority change for this record. The revised graph is connected and retains its identifier. |
| qc | passed | True | traitmech:000047 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000047 | The 96 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which organism was isolated on the Oregon coast?

identity: supported. Targets: traitmech:000047.

The article names HTCC1062 and records where the isolate came from. The archived taxonomy entry agrees with the strain designation and its rank. The older genome abstract makes a broader claim about the clade.

### Does the comparison establish the presence of HTCC1062 in the Sargasso Sea?

scope: supported. Targets: traitmech:000047.

The authors used its genome as a reference for sequences from a different region. They distinguish the coastal isolates from the Sargasso Sea populations. The comparison alone cannot place the reference strain in both locations.

### How can a soil sample contain many taxa while soil ranks lower in phylogenetic diversity?

evidence: supported. Targets: traitmech:000047.

The number of taxa and the evolutionary distances between them describe different aspects of diversity. The soil review discusses local richness. The survey compares the lineages in samples across habitats.

### How far does the salinity result extend?

graph: supported. Targets: traitmech:000047.

The pooled comparison links salinity to the composition of sampled bacterial communities. It does not establish a salinity requirement in the marine isolate. The graph connects both scales of observation to habitat association.

### Why were the directional claims about stress and the protein inventory omitted?

provenance: unknown. Targets: traitmech:000047.

The older graph gave no excerpts for these claims. Its notes describe correlations and gene counts. This review could not confirm their context against the original publications. The source inventory accounts for each superseded edge.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| biogeog | doi:10.1038/nrmicro1341; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16415926&amp;retmode=xml — Indexed review abstract, environmental and geographic variation. | supports | The authors describe spatial structure in microbial diversity and attribute some of the variation to the environment. |
| compact | doi:10.1126/science.1114057; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16109880&amp;retmode=xml — Indexed genome study abstract, first two sentences. | supports | The authors describe the oceanic distribution of the SAR11 clade and identify Pelagibacter ubique as a cultured member. The abstract gives no strain designation or location for its isolation. |
| ocean | doi:10.1186/1745-6150-2-27; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=17988398&amp;retmode=xml — Indexed comparison abstract, reference isolate and sample origin. | supports | The Oregon coast is the origin of isolate HTCC1062. Its genome served as the reference for comparing sequences from the Sargasso Sea. The authors describe differences between the populations. |
| econames | source:ncbi:taxonomy-microbial-habitat-examples-xml; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=335992,294,562,818&amp;retmode=xml — Archived NCBI Taxonomy entry 335992, scientific name, parent and rank. | supports | The entry identifies Candidatus Pelagibacter ubique HTCC1062 as a strain with parent 198252. |
| soilreview | doi:10.1038/nrmicro.2017.87; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=28824177&amp;retmode=xml — Indexed review abstract, richness in a soil sample. | supports | Many microbial taxa can coexist in a small amount of soil. The observation concerns richness within a sample. |
| globalenv | doi:10.1073/pnas.0611525104; https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=17592124&amp;retmode=xml — Indexed survey abstract, analysis of 111 studies. | supports | In the pooled comparison, bacterial community composition varied with salinity. Soil showed high species diversity and below-average phylogenetic diversity. |
| oldclaims | Earlier citations for the groundwater and lake claims; DOI 10.1038/s41564-023-01573-x and DOI 10.1186/s40168-024-01979-7 | unknown | No matching article was verified in the material searched. The earlier references are preserved in the source inventory for future assessment. |

## Limits And Additional Notes

- The evidence check used five indexed abstracts and one archived taxonomic response. These sources establish the claims at the level stated. No new full text, figure or sample data were checked.
- The sampling location of related organisms cannot establish the full geographic range of HTCC1062. The community comparison does not establish a requirement or a mechanism in any individual organism.
- Two earlier references on groundwater and lakes were not verified in the local material. The inventory preserves their identifiers and the reasons for removing the corresponding claims. The review does not assess those articles.
- Local catalog lookups for the six archived objects returned no matching entries. Earlier registration receipts were pending. No new acquisition or registration was attempted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T143003Z-habitat-isolate-and-community
kind: record
repository: CultureBotAI/TraitMech
title: How far does a coastal isolate establish a marine distribution?
started_at: '2026-12-26T14:23:50Z'
finished_at: '2026-12-26T14:30:03Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the source of the strain name against the
    two abstracts and archived taxonomy, distinguished the material sampled from the
    reference genome and reviewed each earlier edge.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The strain came from the Oregon coast. Related populations were compared
  across marine environments. The graph now separates those observations from variation
  in the composition of communities. All retained associations have verified excerpts.
  Two prior studies remain outside the verified evidence.
scope:
  description: Check the boundaries of the ecological classification and the attribution
    of every association in the revised graph.
  selection: The earlier graph had two components and lacked excerpts on its eight
    edges. The strain note attributed the location to a broad genome study.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000047
  exclusions:
  - target: Claims specific to groundwater assembly and saline lake gene inventories
    reason: The original reports were not verified. The corresponding claims were
      removed from this graph and the source inventory records the earlier references.
  - target: Molecular mechanisms and physiological requirements
    reason: The target is an ecological classification. A community distribution cannot
      assign a specific molecular mechanism to a strain.
source:
  git_revision: a3da3cdb54b786f9e56d134d8ef050e57b9047c9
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
    sha256: 186f9d77bc9632ef2d407b5e5756bc62f6acd3d95b18b754af80b47579c003ab
    role: context
  - path: app/dashboard/priority.json
    sha256: 37a6b153bb7820960e56d28e2c95ac0b61e3354c28ded61d6f99934736c9b5c4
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
    sha256: b04ca437673356397e44531b31d327ade366dafa0d921325b26e3317ef980b07
    role: context
  - path: data/traits/ecology/free_living.yaml
    sha256: c6898cc285b9e3c241f100d6c1aa1cbd6f5bb3edcb65a571c6dfb5359ff068fc
    role: context
  - path: data/traits/ecology/habitat_association.yaml
    sha256: 2934857c4f4b9880ccb44ef4d47c0af86c6a2fe663ac8cc63a53f4c769758b07
    role: target
  - path: data/traits/ecology/soil_dwelling.yaml
    sha256: 9560bc7f560f9f97dab1ffe2cb930feda57eac65ed732215425b1c1f0d434515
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
  - path: history/records/habitat_association/2026-12-26T142438Z-codex-880e22.yaml
    sha256: 5783e259edbe0b0a5b3219c78e2614f97f44b9fe0375e77355610d7964d91dd8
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
    sha256: 3368fbdbc957e211c1a344a074de9d930ff56fa04cd33c3fd0e4de5153153fd0
    role: context
  - path: pages/category/ecology.html
    sha256: 2b7938f374948eb7c253295d58a25ad1fbb31616ad5a5efd9ea9a8d3ab225d26
    role: context
  - path: pages/category/environment.html
    sha256: a11bb95f800b2182a695323bce60ca30419594fdcc628a29c649ccc71a23799f
    role: context
  - path: pages/category/genomics.html
    sha256: a0867a9efa427ec0d22fc2f2ccba9352b40827db4b57ab6a3bd9474292e26a32
    role: context
  - path: pages/category/metabolism.html
    sha256: 53fe6945b2d9a70775bb68f23090c6770f8b73bd97d1db902874d8bb0995d20c
    role: context
  - path: pages/category/morphology.html
    sha256: 5be3df76daac204459e706a77a513d4dfcdf4d036e641bd999e140c487133e46
    role: context
  - path: pages/category/observation.html
    sha256: 9c4a4f3f9218405cce47556502b644e6e1f8927e862291e50c6d7fd48ca43db8
    role: context
  - path: pages/category/other.html
    sha256: ed8efefec29b8b6573fb512292684ae97dceb9700fe1d640a3f15bddf92eaf43
    role: context
  - path: pages/category/physiology.html
    sha256: 6553cc3d03651c2725f2c2c4864a906a7368a4d14e3945b5deafb59f36de4533
    role: context
  - path: pages/category/quantitative_property.html
    sha256: a7674c5bbe8542765cd8b26b717731289539680741b695ebf9eef75acb1d3629
    role: context
  - path: pages/category/upper.html
    sha256: 83a2398070eeb90bb19bcaa7cb34969d1aba1be141b856e21be103277125de9f
    role: context
  - path: pages/data/traits.json
    sha256: 6967b4828d9a19002b8b15da1ad5e1b8e7fce2b1fb0da1c0f6ae70a4e25e2051
    role: context
  - path: pages/graph.html
    sha256: 92b96e80f65cf94f9d5b1ed0e9c355613819ba4c623f07e2e3cd8916d9bab7bf
    role: context
  - path: pages/index.html
    sha256: 1f442248b63b21b8e52ed4aaa646bf265f8b075950a07afdd49fbf6e81c3d7ee
    role: context
  - path: pages/map.html
    sha256: 24c46c14c21e051207a5b40ac6e1a309c88e25e9846f23203918ec2fadbfe31a
    role: context
  - path: pages/sequence-map.html
    sha256: 61fa577cca98d7e44ce02acab7fef9afe727fad35c770c25c21da3d897e74cb2
    role: context
  - path: pages/traits/ecology/habitat_association.html
    sha256: b8f9500c33b8a0d398b5d29661268868a1e66f6aab41840a292ac8b2d452eec1
    role: context
  - path: pages/umap.html
    sha256: 2b6583d9cb372afe3d035d7dc4568f6d543ed29787370edafa5d7494dddc8d21
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 51122b287bba66e311886f4182195bd895c5291f78dc472e35fb11b6f9200569
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: face5cbdea957e1a9effd4c72cab252acaeb436fd578b3299424ec1a0312852e
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 3e1d73fc44a5a454317d7b900d3bddb5aaa29ae65fdf5acf9fab35af6d2bc013
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: b16544c5df6597122a10cc590e91c176741d98376ac74c18dfc1f39ddf4a1b95
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 262d38302effa3976a6530a4696e2ecec1bd1fecd471d8039f25b68700574f9b
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/habitat_association-distribution-research-2026-12-26.md
    sha256: 1292c5513a27f53a2b6e5e6f35dd8cce62022de61676b1006e0e8aad57276134
    role: context
  - path: research/habitat_association-distribution-sources-2026-12-26.json
    sha256: 6a61b4c7125e26f37707effaec3c8b72cd92132d20cd7f4ce929d9a9ec292ae9
    role: context
  - path: research/traits/ecology/habitat_association-deep-research-falcon.md
    sha256: bd97f0253fd544c285291b6d381deb9291940a3fa192388f36c831d01abcb078
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_diatom_perizonium_production_trait.py
    sha256: 1b4cc6636b2db9f1d8be823c359765eb23b378c3e2277d9a05a6afd106204cfd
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
  path: data/traits/ecology/habitat_association.yaml
  target_id: traitmech:000047
  label: habitat association
  ownership_note: Distinguish observations of organisms in a habitat from causal explanations
    for their geographic distribution. Check the marine example separately from community
    surveys.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the verified inventory. The superseded contextual
    protein node had no accession or protein example. The set of protein accessions
    did not change.
  target_ids:
  - traitmech:000047
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000047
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
  - traitmech:000047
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
  - traitmech:000047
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
  - traitmech:000047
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
  - traitmech:000047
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
  - traitmech:000047
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000047
  command: just validate-strict data/traits/ecology/habitat_association.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The strain identifier, scientific name and rank were checked against a local NCBI
    response.
  target_ids:
  - traitmech:000047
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
  - traitmech:000047
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All 16 evidence occurrences matched text in archived abstracts. The guarded
    round trip, graph, predicate, example, snippet and discussion checks passed.
  target_ids:
  - traitmech:000047
  command: .venv/bin/python .temp/causal-20261210/habitat-distribution-m5-v1679/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified the five article identifiers against PubMed records, checked the
    cited text and confirmed the strain entry. The genome paper and the population
    comparison support different levels of attribution.
  target_ids:
  - traitmech:000047
  command: .venv/bin/python .temp/causal-20261210/habitat-distribution-m5-v1679/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the rendered graph, examples and evidence, graph coverage, changes
    in grounding counts and the priority change for this record. The revised graph
    is connected and retains its identifier.
  target_ids:
  - traitmech:000047
  command: .venv/bin/python .temp/causal-20261210/habitat-distribution-m5-v1679/verify_products.py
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
  - traitmech:000047
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 96 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000047
  command: .venv/bin/python .temp/causal-20261210/habitat-distribution-m5-v1679/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: biogeog
  kind: prior_review
  reference: doi:10.1038/nrmicro1341
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16415926&retmode=xml
    — Indexed review abstract, environmental and geographic variation.
  accessed_at: '2026-12-26T14:23:50Z'
  support: supports
  summary: The authors describe spatial structure in microbial diversity and attribute
    some of the variation to the environment.
  snapshot_sha256: 68f671400b3ceac0386e395285277e3770a6069ac934970876bd03f24718110a
- evidence_id: compact
  kind: primary_source
  reference: doi:10.1126/science.1114057
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16109880&retmode=xml
    — Indexed genome study abstract, first two sentences.
  accessed_at: '2026-12-26T14:23:50Z'
  support: supports
  summary: The authors describe the oceanic distribution of the SAR11 clade and identify
    Pelagibacter ubique as a cultured member. The abstract gives no strain designation
    or location for its isolation.
  snapshot_sha256: a907cf1a6b73e14a14f0040bde1abfd24013b2ae6fdd7c4a4b440ef3cdea9c98
- evidence_id: ocean
  kind: primary_source
  reference: doi:10.1186/1745-6150-2-27
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17988398&retmode=xml
    — Indexed comparison abstract, reference isolate and sample origin.
  accessed_at: '2026-12-26T14:23:50Z'
  support: supports
  summary: The Oregon coast is the origin of isolate HTCC1062. Its genome served as
    the reference for comparing sequences from the Sargasso Sea. The authors describe
    differences between the populations.
  snapshot_sha256: 1e274707923eb478fa1017004ade6ae4493e188c56df4345500f0a84d69496ac
- evidence_id: econames
  kind: database
  reference: source:ncbi:taxonomy-microbial-habitat-examples-xml
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=335992,294,562,818&retmode=xml
    — Archived NCBI Taxonomy entry 335992, scientific name, parent and rank.
  accessed_at: '2026-12-26T14:23:50Z'
  support: supports
  summary: The entry identifies Candidatus Pelagibacter ubique HTCC1062 as a strain
    with parent 198252.
  snapshot_sha256: a53f92e89145a893f0db46f15241c5a977b9fe33d50ead120163d20b07928b1d
- evidence_id: soilreview
  kind: prior_review
  reference: doi:10.1038/nrmicro.2017.87
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=28824177&retmode=xml
    — Indexed review abstract, richness in a soil sample.
  accessed_at: '2026-12-26T14:23:50Z'
  support: supports
  summary: Many microbial taxa can coexist in a small amount of soil. The observation
    concerns richness within a sample.
  snapshot_sha256: e8ae7e9a2ceef7f541ca20ab88d6fb84a854fdefbe57b7b7df7aea289bc755bd
- evidence_id: globalenv
  kind: primary_source
  reference: doi:10.1073/pnas.0611525104
  locator: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17592124&retmode=xml
    — Indexed survey abstract, analysis of 111 studies.
  accessed_at: '2026-12-26T14:23:50Z'
  support: supports
  summary: In the pooled comparison, bacterial community composition varied with salinity.
    Soil showed high species diversity and below-average phylogenetic diversity.
  snapshot_sha256: bb25aa98bda1758dd11dbdd0d55ab1cb4dbb274172306068140e7f77be11a914
- evidence_id: oldclaims
  kind: search
  reference: Earlier citations for the groundwater and lake claims
  locator: DOI 10.1038/s41564-023-01573-x and DOI 10.1186/s40168-024-01979-7
  accessed_at: '2026-12-26T14:24:28Z'
  support: unknown
  summary: No matching article was verified in the material searched. The earlier
    references are preserved in the source inventory for future assessment.
  snapshot_sha256: 7652e81da303352fe1f63ab363b26a63ede285a102d8bd42ef61f86dc2b1de5a
  search_scope: Checked 1,983 entries in the local catalog for DOI fragments and groundwater
    or saline lake descriptions. Searched worktree text including hidden and ignored
    paths for both DOI suffixes. The 149 matching files were records, reports, configuration,
    generated pages or working copies and queues. Binary formats and other identifiers
    were outside this check.
assessments:
- assessment_id: unit
  area: identity
  topic: Which organism was isolated on the Oregon coast?
  outcome: supported
  summary: The article names HTCC1062 and records where the isolate came from. The
    archived taxonomy entry agrees with the strain designation and its rank. The older
    genome abstract makes a broader claim about the clade.
  target_ids:
  - traitmech:000047
  evidence_ids:
  - ocean
  - econames
  - compact
- assessment_id: range
  area: scope
  topic: Does the comparison establish the presence of HTCC1062 in the Sargasso Sea?
  outcome: supported
  summary: The authors used its genome as a reference for sequences from a different
    region. They distinguish the coastal isolates from the Sargasso Sea populations.
    The comparison alone cannot place the reference strain in both locations.
  target_ids:
  - traitmech:000047
  evidence_ids:
  - ocean
  - compact
- assessment_id: diversity
  area: evidence
  topic: How can a soil sample contain many taxa while soil ranks lower in phylogenetic
    diversity?
  outcome: supported
  summary: The number of taxa and the evolutionary distances between them describe
    different aspects of diversity. The soil review discusses local richness. The
    survey compares the lineages in samples across habitats.
  target_ids:
  - traitmech:000047
  evidence_ids:
  - soilreview
  - globalenv
- assessment_id: survey
  area: graph
  topic: How far does the salinity result extend?
  outcome: supported
  summary: The pooled comparison links salinity to the composition of sampled bacterial
    communities. It does not establish a salinity requirement in the marine isolate.
    The graph connects both scales of observation to habitat association.
  target_ids:
  - traitmech:000047
  evidence_ids:
  - globalenv
  - biogeog
  - ocean
- assessment_id: retired
  area: provenance
  topic: Why were the directional claims about stress and the protein inventory omitted?
  outcome: unknown
  summary: The older graph gave no excerpts for these claims. Its notes describe correlations
    and gene counts. This review could not confirm their context against the original
    publications. The source inventory accounts for each superseded edge.
  target_ids:
  - traitmech:000047
  evidence_ids:
  - oldclaims
findings: []
actions: []
links:
- research/habitat_association-distribution-sources-2026-12-26.json
- research/habitat_association-distribution-research-2026-12-26.md
- history/records/habitat_association/2026-12-26T142438Z-codex-880e22.yaml
limitations:
- The evidence check used five indexed abstracts and one archived taxonomic response.
  These sources establish the claims at the level stated. No new full text, figure
  or sample data were checked.
- The sampling location of related organisms cannot establish the full geographic
  range of HTCC1062. The community comparison does not establish a requirement or
  a mechanism in any individual organism.
- Two earlier references on groundwater and lakes were not verified in the local material.
  The inventory preserves their identifiers and the reasons for removing the corresponding
  claims. The review does not assess those articles.
- Local catalog lookups for the six archived objects returned no matching entries.
  Earlier registration receipts were pending. No new acquisition or registration was
  attempted.
tags:
- microbiology
- ecology
- biogeography
```
