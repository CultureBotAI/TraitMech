# Do the diatom and yeast reports describe the same fusion partners?

- Review: 20261226T091328Z-paedogamy-cell-partners
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T09:07:08Z
- Finished UTC: 2026-12-26T09:13:28Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The record concerns two gametes produced inside one gametangium. Both yeast papers use pedogamy for conjugation between a mother cell and its bud. The Neidium observation resolves nuclear timing in that study. The cause of diatom gamete fusion remains open.

## Scope And Provenance

Check the cellular partners, distinguish nuclear timing from gamete fusion and assess whether the available sources support a causal path.

Selection: Two yeast articles in the local archive use the spelling listed as a synonym in this graphless record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d6dff800ad90db3422c8b782aebbdb71719fcb77.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000624 | data/traits/physiology/paedogamy.yaml | maintained | paedogamy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000624 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000624 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000624 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000624 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000624 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000624 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000624 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000624 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000624 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000624 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000624 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000624 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000624 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000624 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000624 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000624 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000624 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000624 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000624 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000624 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000624 | All 267 focused tests passed, including paedogamy, automixis, canonical examples and physical evidence checks. |
| history recheck | passed | True | traitmech:000624 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000624 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000624 | The structural canonical example audit passed with ontology lookups disabled. The existing species identifier was retained. |
| candidate | passed | True | traitmech:000624 | All three excerpts matched two retained extracts and the Neidium abstract after whitespace normalization. The yeast usage was checked against both article texts. The example passed the structural check without live taxonomy resolution. |
| product comparison | passed | True | traitmech:000624 | The generated page has the example, all three evidence items and both updated questions. The priority dashboard, citation audit and graph reports were unchanged. Only the target changed in the record index. |
| qc | passed | True | traitmech:000624 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000624 | The 93 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which cells does the diatom definition require?

identity: supported. Targets: traitmech:000624.

Two gametes from the same gametangium fuse with each other. The definition therefore distinguishes cell fusion from fusion of nuclei in an undivided cell. Retaining automixis as parent preserves the distinction between one meiotic origin and this more specific cellular event.

### Can a shared spelling establish the same cellular event?

scope: supported. Targets: traitmech:000624.

Both yeast papers use pedogamy for conjugation of a mother cell with its bud. David-Palma and colleagues distinguish that route from conjugation between independent cells and from basidia arising without conjugation. A basidium alone cannot identify the partners. These passages cannot support transfer of a fungal mating mechanism to the diatom record.

### What can be dated relative to auxospore expansion?

evidence: supported. Targets: traitmech:000624.

The Nitzschia extract identifies fusion of protoplasts. It does not time nuclear fusion. In the Neidium abstract the nuclei fuse after expansion starts. This timing belongs to the organism provisionally identified as Neidium cf. ampliatum. The observation cannot supply the unobserved nuclear sequence for Nitzschia.

### What do the archived annotations identify?

grounding: supported. Targets: traitmech:000624.

The four archived protein records have taxonomy identifier 1302829, consistent with the existing Nitzschia acidoclinata example. The query cannot authenticate clone VCA-7 or establish whether that clone supplied the sequence for any entry. The example retains its original provenance limits.

### What brings about fusion of these gametes?

graph: concern. Targets: traitmech:000624.

The Nitzschia passage reports the outcome. The two annotated protein types concern carbon fixation and respiration. Neither provides functional evidence for a fusion step. The Neidium timing concerns nuclei, and the yeast reports describe different partners. The physical cause of gamete fusion in the single gametangium remains unresolved.

## Findings

### gamete-fusion: The cause of gamete fusion within one gametangium remains open

major / open / confirmed; issue key: paedogamy-fusion-of-gametes.

The available excerpts support gamete fusion and a separate nuclear timing observation. The protein annotations do not link a molecular function to fusion of the two gametes. The yeast papers use the same term for a different pair of cells.

## Recommended Actions And Acceptance Checks

### verify-gamete-fusion

Check evidence that identifies the two gametes and directly explains their fusion in one verified organism.

- Establish the common gametangium and distinguish cell fusion from the timing of nuclear fusion or auxospore expansion.
- For a physical driver, verify a causal transition in the same study as the canonical example. For a molecular claim, verify protein identity and direct functional evidence in the relevant organism.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| termsweb | DOI:10.1080/0269249X.2013.791344; https://www.researchgate.net/publication/259079699_Proposals_for_a_terminology_for_diatom_sexual_reproduction_auxospores_and_resting_stages — Kaczmarska et al. (2013), section 5.2.1, retained lines from the indexed author copy. | supports | The quoted definition places the two gametes in a single gametangium. The retained lines verify the phrase only. |
| legacyweb | DOI:10.3390/d14121133; https://www.mdpi.com/1424-2818/14/12/1133 — Bagmet et al. (2022), Results 3.3, retained publisher excerpt. | supports | The excerpt reports fusion of protoplasts to produce a zygote. It does not give a time for nuclear fusion. |
| neidiummed | doi:10.1007/s12223-008-0018-x; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18500631%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Poulickova (2008), Europe PMC abstract, PMID 18500631. | supports | The author reports a single auxospore from an unpaired cell of Neidium cf. ampliatum and places nuclear fusion after the start of expansion. The identification remains tentative. |
| nitzkb | source:uniprot:nitzschia-acidoclinata-all-query-json; https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A1302829&amp;format=json&amp;size=500 — Archived UniProtKB query for Nitzschia acidoclinata, taxonomy 1302829, all four returned annotations. | context_only | Two records concern the RuBisCO large chain and two concern cytochrome c oxidase subunit 1. These annotations cannot establish causation in gamete fusion. |
| bellora2016xml | doi:10.1186/s12864-016-3244-7; https://pmc-oa-opendata.s3.amazonaws.com/PMC5103461.1/PMC5103461.1.xml — Bellora et al. (2016), Background, paragraph on homothallism in Phaffia rhodozyma. | context_only | The authors use pedogamy for conjugation between a mother cell and its bud. The passage summarizes earlier work. |
| david2016xml | doi:10.1371/journal.pgen.1006110; https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/PMC4915694.1.xml — David-Palma et al. (2016), Introduction on the three origins of basidia, Results on mating and the S1 Figure caption. | context_only | The authors use pedogamy for mother and bud conjugation. They also describe independent cells as partners and basidia arising from single cells. Counting basidia cannot on its own identify the contributing cell types. |

## Limits And Additional Notes

- Two existing excerpts were verified only against retained lines. The complete terminology paper, Nitzschia images and isolate table were not inspected here. Neidium evidence came from the abstract.
- The yeast passages clarify a different use of the same term. They provide no direct mechanistic evidence for fusion of two gametes formed in one gametangium. The S1 caption was read without rechecking the image.
- The archived query is a limited set of annotations. It cannot show absence of fusion machinery. No new taxonomy resolution or protein assignment was made.
- An earlier receipt for the protein query recorded pending publication. Registration of the other five objects remains unverified. All checks used local material.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T091328Z-paedogamy-cell-partners
kind: record
repository: CultureBotAI/TraitMech
title: Do the diatom and yeast reports describe the same fusion partners?
started_at: '2026-12-26T09:07:08Z'
finished_at: '2026-12-26T09:13:28Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the archived diatom excerpts, abstract,
    protein annotations and the two yeast articles with the revised discussions.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The record concerns two gametes produced inside one gametangium. Both yeast
  papers use pedogamy for conjugation between a mother cell and its bud. The Neidium
  observation resolves nuclear timing in that study. The cause of diatom gamete fusion
  remains open.
scope:
  description: Check the cellular partners, distinguish nuclear timing from gamete
    fusion and assess whether the available sources support a causal path.
  selection: Two yeast articles in the local archive use the spelling listed as a
    synonym in this graphless record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000624
  exclusions:
  - target: Original diatom figures and culture records
    reason: The local diatom comparison used two extracts, one abstract and the archived
      protein query.
  - target: General fungal mating mechanisms
    reason: The yeast texts were checked for which cells conjugate and whether basidium
      formation identifies that route.
source:
  git_revision: d6dff800ad90db3422c8b782aebbdb71719fcb77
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
    sha256: fdbe8e8f3b50341249189ed8c02941bdf81bc7f9490afcbf7ffff14293b283f5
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
    sha256: af9f7ab9834f77df730137dfb9c11b83d53155d02774a60bb2dfe6a98bdc4d12
    role: context
  - path: data/traits/physiology/autogamy.yaml
    sha256: df86937dc8bf18f8f107ff1faaac17e227ce672583c72773baedf61fd41a1208
    role: context
  - path: data/traits/physiology/automixis.yaml
    sha256: d8addd2cb1293c1d00761b9b5e6b7f38e4d5ed2c106e28f4e945e678a58f3079
    role: context
  - path: data/traits/physiology/cytogamy.yaml
    sha256: 7c33aa1d1275b70865370ae3e79d30b182e8477eacbd4bb16ea540510d2a6514
    role: context
  - path: data/traits/physiology/homothallism.yaml
    sha256: c9efcbf7fbc470987c5abbd811cf9292e4f5b7d49542f57cc43ce25be8856abb
    role: context
  - path: data/traits/physiology/paedogamy.yaml
    sha256: 59431e4e7170b5837060b893ab594cd8fca4d9ce031c01d13d9f13da073a71d5
    role: target
  - path: data/traits/physiology/primary_homothallism.yaml
    sha256: d300db7a0f308f5cd63b0530126586f0de4bbab4e8ac63b9ca3d4165c0796543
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
  - path: history/records/paedogamy/2026-10-05T171614Z-codex-1ec85b.yaml
    sha256: 1f80e8f055ee3c7dc4744bbc2c0f3598a8900c58d8dba53cf8bab92e5a939730
    role: context
  - path: history/records/paedogamy/2026-10-05T182235Z-codex-1c816d.yaml
    sha256: 097010e63c9bd970a4a20de9bc822d66ba3d117ede30b4c81a78001a35aa364e
    role: context
  - path: history/records/paedogamy/2026-12-26T090805Z-codex-4e9f64.yaml
    sha256: d7a6335d7d94e6289fb3e3b3d88a479df3508362cb4cbacfce55a40fd2ebf70a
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
    sha256: ac5ac7863e30ca2016098d1187e932df80381d1b5c88cc2eba2ac0e460a7da13
    role: context
  - path: pages/category/ecology.html
    sha256: 84172936b0e870022cda315ff6937807cc7cea68a35fec4932b5a24451c5e573
    role: context
  - path: pages/category/environment.html
    sha256: 3d8d8216d65a5869ce01fc2bee05dda96ff1e82abbedc91d0aa5137d74f4d804
    role: context
  - path: pages/category/genomics.html
    sha256: 297eb2079805cc3a3ace6ee00df87e8de2c9ddd5bfbdf0c0d33faf321a42f7b7
    role: context
  - path: pages/category/metabolism.html
    sha256: 280c631a2ab5b85024d9ba815801a1e6bbc6b42f2e3ef6f51b7ec26adc295606
    role: context
  - path: pages/category/morphology.html
    sha256: 2cb7cf7e7b67c9914b31df68050696eda5b7a0de20eb9e8e5df3dfbae7e2ccde
    role: context
  - path: pages/category/observation.html
    sha256: dee9046156e3c4df33a5c2a346d0b1a411f3528c0f71f9190399b34d443f815b
    role: context
  - path: pages/category/other.html
    sha256: 4c467eaae4b930d24121e560cf45837bd73a2adbc2b89a255e0d28262b535a0d
    role: context
  - path: pages/category/physiology.html
    sha256: 077068419a5f383ee4d267e7aab3b610bc1592b85b6b0605917f602b48455342
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 6eec96a905bcf076d6c9afc3ac362f76ec28f9fefb4a4b45c33feb7e4fa2ceb7
    role: context
  - path: pages/category/upper.html
    sha256: ab836fb31285cc5782efbf79473726d1dec64fc8e6cf38b1aa90debd5a9e68b3
    role: context
  - path: pages/data/traits.json
    sha256: 0ce0bfb30b3fd3acb0f7f9e766433c7c51245999c96f57bf413e051b513270ed
    role: context
  - path: pages/graph.html
    sha256: 7c699c53c8432882ce2e04015069d084af3bfa3c7f98113741bedfd7d9fcd049
    role: context
  - path: pages/index.html
    sha256: 555816d89616ed67324babb0fd46ea939f1a8cc6d15f8a945fada9559b07307e
    role: context
  - path: pages/map.html
    sha256: 9b08b570cce65a2a83de8ff4ad078778df396cd300e3fa3c5885b3e9f9145aee
    role: context
  - path: pages/sequence-map.html
    sha256: b38b6cf532060db077e610b3fcc6e8f9c8b3124e253b82fdd044383f964d5ae7
    role: context
  - path: pages/traits/physiology/paedogamy.html
    sha256: 2702fa9e7836174fda024f80ab4a792cd3bf9aecac9a803c87cc7c302783af58
    role: context
  - path: pages/umap.html
    sha256: bbf210f95270c2397ad80632ce586ccee10203720b5a1d8e18977490e207d1dd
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
  - path: research/paedogamy-evidence-research-2026-12-26.md
    sha256: 0e18678ae856b4b84baf54c19c4bc0ee6f91ff372c18b948a0fb8d28b9c25c7f
    role: context
  - path: research/paedogamy-evidence-sources-2026-12-26.json
    sha256: f4589d5bd48c646fc172244ade713a156156a628dd168fa3112a9f25c6eb22e9
    role: context
  - path: research/paedogamy-mechanism-assessment-2026-12-17.json
    sha256: 62878707a2ddfb78fbc53af1a2145508c3d1fe57ccac621618b10d015a01dbf3
    role: context
  - path: research/paedogamy-mechanism-assessment-2026-12-17.md
    sha256: 982865635f5c4ec39121bf4731dec1f51ab9dee3413efff1801fa7fee7ca9e23
    role: context
  - path: research/primary_homothallism-causal-research-2026-12-16.md
    sha256: 86f966989d1c56e23f9b8543cadb46d36eba13fd0f73b85f72bb515043dd85f9
    role: context
  - path: research/primary_homothallism-causal-sources-2026-12-16.json
    sha256: efd648dec207288eb97d36c12cfa9dcf94f6e75711493138496732ffe198ea7b
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_paedogamy_trait.py
    sha256: e5f3fdedf8413d4de1de61cb7abfd2a2827175b1fe91f3db0aea8b776cbad9b1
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
  - path: tests/test_add_automixis_trait.py
    sha256: 0eb4790bba7b7554b201ce21f88aaa78e5ffe600c839d3048235e1b6bb623a9a
    role: context
  - path: tests/test_add_paedogamy_trait.py
    sha256: c6cb1fde17028ba6e9d3eca3ce1198e8bae090811487a89495718dc12d34e10d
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
  path: data/traits/physiology/paedogamy.yaml
  target_id: traitmech:000624
  label: paedogamy
  ownership_note: Distinguish fusion of two gametes made in one gametangium from nuclear
    fusion, auxospore development and other forms of selfing.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000624
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. It
    reported 362 canonical matches, one synonym, one exception and 122 entries without
    an adapter. The default adapter locations require uncached resources. The correspondence
    policies, targets and exceptions were unchanged.
  target_ids:
  - traitmech:000624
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
  - traitmech:000624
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
  - traitmech:000624
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 267 focused tests passed, including paedogamy, automixis, canonical
    examples and physical evidence checks.
  target_ids:
  - traitmech:000624
  command: uv run --offline pytest -q --tb=short tests/test_add_paedogamy_trait.py
    tests/test_add_automixis_trait.py tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py
    tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py
    tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py tests/test_write_validated_round_trip.py
    tests/test_qc_dashboard_artifacts.py tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000624
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000624
  command: just validate-strict data/traits/physiology/paedogamy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with ontology lookups disabled.
    The existing species identifier was retained.
  target_ids:
  - traitmech:000624
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All three excerpts matched two retained extracts and the Neidium abstract
    after whitespace normalization. The yeast usage was checked against both article
    texts. The example passed the structural check without live taxonomy resolution.
  target_ids:
  - traitmech:000624
  command: .venv/bin/python .temp/causal-20261210/paedogamy-m5-v1648/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The generated page has the example, all three evidence items and both updated
    questions. The priority dashboard, citation audit and graph reports were unchanged.
    Only the target changed in the record index.
  target_ids:
  - traitmech:000624
  command: .venv/bin/python .temp/causal-20261210/paedogamy-m5-v1648/verify_products.py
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
  - traitmech:000624
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 93 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000624
  command: .venv/bin/python .temp/causal-20261210/paedogamy-m5-v1648/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: termsweb
  kind: prior_review
  reference: DOI:10.1080/0269249X.2013.791344
  locator: https://www.researchgate.net/publication/259079699_Proposals_for_a_terminology_for_diatom_sexual_reproduction_auxospores_and_resting_stages
    — Kaczmarska et al. (2013), section 5.2.1, retained lines from the indexed author
    copy.
  accessed_at: '2026-12-26T09:08:26Z'
  support: supports
  summary: The quoted definition places the two gametes in a single gametangium. The
    retained lines verify the phrase only.
  snapshot_sha256: a0bf4346a120c71c4bdefbb8bd8fcbee13c1f7efd2b94da615681b66cd5ef319
- evidence_id: legacyweb
  kind: primary_source
  reference: DOI:10.3390/d14121133
  locator: https://www.mdpi.com/1424-2818/14/12/1133 — Bagmet et al. (2022), Results
    3.3, retained publisher excerpt.
  accessed_at: '2026-12-26T09:08:26Z'
  support: supports
  summary: The excerpt reports fusion of protoplasts to produce a zygote. It does
    not give a time for nuclear fusion.
  snapshot_sha256: 4e2ab5f14df0099012965711debc40f9a8f814c166f3058c4388905d31978aa4
- evidence_id: neidiummed
  kind: primary_source
  reference: doi:10.1007/s12223-008-0018-x
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A18500631%20AND%20SRC%3AMED&resultType=core&format=json
    — Poulickova (2008), Europe PMC abstract, PMID 18500631.
  accessed_at: '2026-12-26T09:08:26Z'
  support: supports
  summary: The author reports a single auxospore from an unpaired cell of Neidium
    cf. ampliatum and places nuclear fusion after the start of expansion. The identification
    remains tentative.
  snapshot_sha256: 17cf900ad17d7ba43643482c8d187a74cfcf887f015a63633599e4a6ec12acd5
- evidence_id: nitzkb
  kind: database
  reference: source:uniprot:nitzschia-acidoclinata-all-query-json
  locator: https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A1302829&format=json&size=500
    — Archived UniProtKB query for Nitzschia acidoclinata, taxonomy 1302829, all four
    returned annotations.
  accessed_at: '2026-12-26T09:08:26Z'
  support: context_only
  summary: Two records concern the RuBisCO large chain and two concern cytochrome
    c oxidase subunit 1. These annotations cannot establish causation in gamete fusion.
  snapshot_sha256: a4ad55ee889e1c912988e77f4369fc0f0d3fba8f7a719e3777511d62ddbc03f7
- evidence_id: bellora2016xml
  kind: primary_source
  reference: doi:10.1186/s12864-016-3244-7
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5103461.1/PMC5103461.1.xml
    — Bellora et al. (2016), Background, paragraph on homothallism in Phaffia rhodozyma.
  accessed_at: '2026-12-26T09:08:26Z'
  support: context_only
  summary: The authors use pedogamy for conjugation between a mother cell and its
    bud. The passage summarizes earlier work.
  snapshot_sha256: 4c33af4f530f1f51fb558d97a65fafcb730047adef66a1623d0290e6bf91b4ad
- evidence_id: david2016xml
  kind: primary_source
  reference: doi:10.1371/journal.pgen.1006110
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4915694.1/PMC4915694.1.xml
    — David-Palma et al. (2016), Introduction on the three origins of basidia, Results
    on mating and the S1 Figure caption.
  accessed_at: '2026-12-26T09:08:26Z'
  support: context_only
  summary: The authors use pedogamy for mother and bud conjugation. They also describe
    independent cells as partners and basidia arising from single cells. Counting
    basidia cannot on its own identify the contributing cell types.
  snapshot_sha256: b60434518b69f9a3c5b89f27c69c449adedeb8ee18f65df69efc957dbbf035ae
assessments:
- assessment_id: identity
  area: identity
  topic: Which cells does the diatom definition require?
  outcome: supported
  summary: Two gametes from the same gametangium fuse with each other. The definition
    therefore distinguishes cell fusion from fusion of nuclei in an undivided cell.
    Retaining automixis as parent preserves the distinction between one meiotic origin
    and this more specific cellular event.
  target_ids:
  - traitmech:000624
  evidence_ids:
  - termsweb
  - legacyweb
- assessment_id: yeast
  area: scope
  topic: Can a shared spelling establish the same cellular event?
  outcome: supported
  summary: Both yeast papers use pedogamy for conjugation of a mother cell with its
    bud. David-Palma and colleagues distinguish that route from conjugation between
    independent cells and from basidia arising without conjugation. A basidium alone
    cannot identify the partners. These passages cannot support transfer of a fungal
    mating mechanism to the diatom record.
  target_ids:
  - traitmech:000624
  evidence_ids:
  - bellora2016xml
  - david2016xml
  - termsweb
- assessment_id: timing
  area: evidence
  topic: What can be dated relative to auxospore expansion?
  outcome: supported
  summary: The Nitzschia extract identifies fusion of protoplasts. It does not time
    nuclear fusion. In the Neidium abstract the nuclei fuse after expansion starts.
    This timing belongs to the organism provisionally identified as Neidium cf. ampliatum.
    The observation cannot supply the unobserved nuclear sequence for Nitzschia.
  target_ids:
  - traitmech:000624
  evidence_ids:
  - legacyweb
  - neidiummed
- assessment_id: taxon
  area: grounding
  topic: What do the archived annotations identify?
  outcome: supported
  summary: The four archived protein records have taxonomy identifier 1302829, consistent
    with the existing Nitzschia acidoclinata example. The query cannot authenticate
    clone VCA-7 or establish whether that clone supplied the sequence for any entry.
    The example retains its original provenance limits.
  target_ids:
  - traitmech:000624
  evidence_ids:
  - nitzkb
  - legacyweb
- assessment_id: driver
  area: graph
  topic: What brings about fusion of these gametes?
  outcome: concern
  summary: The Nitzschia passage reports the outcome. The two annotated protein types
    concern carbon fixation and respiration. Neither provides functional evidence
    for a fusion step. The Neidium timing concerns nuclei, and the yeast reports describe
    different partners. The physical cause of gamete fusion in the single gametangium
    remains unresolved.
  target_ids:
  - traitmech:000624
  evidence_ids:
  - legacyweb
  - nitzkb
  - neidiummed
  - david2016xml
findings:
- finding_id: gamete-fusion
  issue_key: paedogamy-fusion-of-gametes
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The cause of gamete fusion within one gametangium remains open
  description: The available excerpts support gamete fusion and a separate nuclear
    timing observation. The protein annotations do not link a molecular function to
    fusion of the two gametes. The yeast papers use the same term for a different
    pair of cells.
  target_ids:
  - traitmech:000624
  field_paths:
  - causal_graphs
  - discussions#paedogamy-mechanism-and-coverage
  evidence_ids:
  - termsweb
  - legacyweb
  - neidiummed
  - nitzkb
  - bellora2016xml
  - david2016xml
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/paedogamy.yaml
    role: authoritative trait record
actions:
- action_id: verify-gamete-fusion
  description: Check evidence that identifies the two gametes and directly explains
    their fusion in one verified organism.
  finding_ids:
  - gamete-fusion
  target_ids:
  - traitmech:000624
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/paedogamy.yaml
    role: authoritative trait record
  acceptance_checks:
  - Establish the common gametangium and distinguish cell fusion from the timing of
    nuclear fusion or auxospore expansion.
  - For a physical driver, verify a causal transition in the same study as the canonical
    example. For a molecular claim, verify protein identity and direct functional
    evidence in the relevant organism.
links:
- research/paedogamy-evidence-sources-2026-12-26.json
- research/paedogamy-evidence-research-2026-12-26.md
- history/records/paedogamy/2026-12-26T090805Z-codex-4e9f64.yaml
- research/paedogamy-mechanism-assessment-2026-12-17.json
- research/primary_homothallism-causal-sources-2026-12-16.json
- research/paedogamy-mechanism-assessment-2026-12-17.md
- research/primary_homothallism-causal-research-2026-12-16.md
limitations:
- Two existing excerpts were verified only against retained lines. The complete terminology
  paper, Nitzschia images and isolate table were not inspected here. Neidium evidence
  came from the abstract.
- The yeast passages clarify a different use of the same term. They provide no direct
  mechanistic evidence for fusion of two gametes formed in one gametangium. The S1
  caption was read without rechecking the image.
- The archived query is a limited set of annotations. It cannot show absence of fusion
  machinery. No new taxonomy resolution or protein assignment was made.
- An earlier receipt for the protein query recorded pending publication. Registration
  of the other five objects remains unverified. All checks used local material.
tags:
- microbiology
- diatoms
- paedogamy
```
