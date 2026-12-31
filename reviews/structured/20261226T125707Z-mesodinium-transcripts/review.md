# What does prey RNA reveal about nuclear inheritance in Mesodinium?

- Review: 20261226T125707Z-mesodinium-transcripts
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T12:50:15Z
- Finished UTC: 2026-12-26T12:57:07Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The source studies support retention and transcription. The revised record separates three measures of prey contribution. None establishes the identity of the central prey nucleus in a daughter. The earlier finding remains open.

## Scope And Provenance

Check the interpretation of RNA evidence against observations of retained nuclei and a comparison involving plastids alone.

Selection: The earlier review of nuclear fate left the transcript measures out of the trait record.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base baa0479afe1503a1d41ed0383c406526fb43251d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000630 | data/traits/physiology/karyoklepty.yaml | maintained | karyoklepty |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000630 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000630 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000630 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000630 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000630 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000630 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000630 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000630 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000630 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000630 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000630 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000630 | The structural canonical example audit passed with live resolution disabled. The existing Mesodinium example was unchanged. No new taxon identifier was assigned. |
| writer fixtures | passed | True | traitmech:000630 | All 11 tests passed for the original record writer and its isolated fixtures. Current evidence and the rendered record were checked separately. |
| candidate | passed | True | traitmech:000630 | All six excerpts matched the archived texts after normalization. The record passed the guarded write and round trip, graph, predicate, snippet and discussion checks. The existing canonical example passed structural checks. |
| source check | passed | True | traitmech:000630 | Verified the five archived sources, the host and prey strain identifiers, the reported RNA percentages and the sequence fraction. The 2015 sequence count gives 61.5% after rounding. |
| product comparison | passed | True | traitmech:000630 | Checked the example and source wording in the rendered page, the unchanged graph coverage, and the retained priority to build the missing graph. |
| qc | passed | True | traitmech:000630 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000630 | The 98 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which observations establish use of a prey nucleus?

identity: supported. Targets: traitmech:000630.

The 2007 abstract describes transcription in retained cryptophyte nuclei. The 2017 microscopy study identifies central and additional prey nuclei. Together they support the existing record. A chloroplast that continues to function after the loss of its donor nucleus, as in Rapaza viridis, illustrates why chloroplast function alone is insufficient.

### Did the Danish studies use the same host and prey pair?

scope: supported. Targets: traitmech:000630.

Both studies identify Mesodinium rubrum MBL-DK2009. Kim and colleagues identify the prey as SCCAP K-0434. Altenburger and colleagues used SCCAP K-1837. The microscopy cannot assign a nucleus count to the later transcriptome samples.

### How do the estimates of the prey contribution differ?

scope: supported. Targets: traitmech:000630.

Figure 3c counts distinct transcribed genes. Panel d weights the contribution by transcript abundance. A low-abundance transcript can contribute one gene to panel c and little RNA to panel d. The two extremes in panel d also differ in time of day. In the Antarctic study 61.5% describes putative sequence assignments and depends on the criterion used.

### Which nucleus does a daughter receive?

graph: supported. Targets: traitmech:000630.

The transcription measurements cannot distinguish a persisting central nucleus from one that takes its place. Fixed cells document more than one prey nucleus. The inference about the source of RNA in CCMP 2563 cannot resolve the fate of any one nucleus in MBL-DK2009.

## Findings

### nuclear-fate: The origin of a daughter cell’s centered prey nucleus remains unresolved

major / open / confirmed; issue key: karyoklepty-origin-of-centered-prey-nuclei-in-daughters.

The two transcriptome studies distinguish sequence assignment, the number of expressed genes and RNA abundance. None of these measures traces a particular prey nucleus through division. Fixed cells contain additional prey nuclei that could replace a central nucleus. The evidence leaves the route and its molecular basis unresolved.

## Recommended Actions And Acceptance Checks

### verify-nuclear-fate

Look for evidence linking an identified prey nucleus to its fate in a specified host and donor pair.

- For an inheritance claim, distinguish continuity of the parental nucleus from replacement, fusion or division. Preserve the host and prey strain identities.
- For a molecular route, require a functional link to nuclear retention or use and an independently verified protein assignment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| johnson | doi:10.1038/nature05496; https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17251979%20AND%20SRC%3AMED&amp;resultType=core&amp;format=json — Johnson et al., Europe PMC abstract, PMID 17251979. | supports | The abstract reports transcriptionally active cryptophyte nuclei in Myrionecta rubra and describes their recurrent acquisition. The abstract identifies the ciliate as Mesodinium rubrum. |
| lasek | doi:10.1186/s12864-015-2052-9; https://pmc-oa-opendata.s3.amazonaws.com/PMC4609049.1/PMC4609049.1.xml — Lasek-Nesselquist et al., PMC4609049, Background, Methods and first paragraph of Results. | supports | The authors inferred that cryptophyte transcripts came from retained nuclei in Antarctic M. rubrum CCMP 2563. They describe little free prey and acknowledge the lack of biological replicates. The predicted polypeptides assigned to G. cryophila accounted for 7,782 of 12,650 sequences. The proportion fell from 61.5% to 58% under a stricter assignment criterion. |
| kim | doi:10.3389/fmicb.2017.00423; https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml — Kim et al., PMC5359308, Cultures and Results on additional prey nuclei. | supports | Fixed cells of MBL-DK2009 fed T. amphioxeia SCCAP K-0434 contained additional prey nuclei. Counts and positions in different cells leave the fate of a particular nucleus during division unresolved. |
| altenburger | doi:10.1038/s41396-020-00830-9; https://epic.awi.de/59274/1/Limits%20to%20the%20cellular%20control%20of%20sequestered%20cryptophyte%20prey%20in%20the%20marine%20ciliate%20Mesodinium%20rubrum.pdf — Altenburger et al., Cultures, Results on page 1063 and Figure 3c and d on page 1064. | supports | MBL-DK2009 with T. amphioxeia SCCAP K-1837 expressed prey genes that made up as much as 68.4 ± 1.2% of distinct transcribed genes in well-fed samples. Starved samples yielded 50.4 ± 1.3%. Weighting by abundance gave a range from 10.2 ± 0.9% in starved samples at night to 47.5 ± 1.3% in well-fed samples in the morning. The extrema differ in both time and feeding state. |
| karnkowska | doi:10.1073/pnas.2220100120; https://pmc-oa-opendata.s3.amazonaws.com/PMC10041101.1/PMC10041101.1.xml — Karnkowska et al., PMC10041101, Results on prey nucleus elimination and persistence of plastid function. | supports | Rapaza viridis lost the nucleus of Tetraselmis early while plastids remained functional for at least about three weeks. The comparison separates kleptoplasty from karyoklepty. |

## Limits And Additional Notes

- The 2007 source was an abstract. This check used selected article passages from 2015, 2017, 2021 and 2023 and the original Figure 3 in the 2021 PDF. It did not inspect supplements or repeat the earlier microscopy figure review.
- The RNA observations describe samples. They cannot identify a particular nucleus in a daughter cell or assign a causal role to a retention protein. The 2021 estimates come from the Results text. The plot was checked for the distinction between the two measures.
- Five offline identifier lookups returned no matches. Four earlier receipts show pending publication and the earlier comparison source has unverified registration. No new retrieval or registration was attempted.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T125707Z-mesodinium-transcripts
kind: record
repository: CultureBotAI/TraitMech
title: What does prey RNA reveal about nuclear inheritance in Mesodinium?
started_at: '2026-12-26T12:50:15Z'
finished_at: '2026-12-26T12:57:07Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the figure panels with the numerical results,
    checked the sequence counts, matched all excerpts to archived sources and rechecked
    the ciliate and prey strains.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The source studies support retention and transcription. The revised record
  separates three measures of prey contribution. None establishes the identity of
  the central prey nucleus in a daughter. The earlier finding remains open.
scope:
  description: Check the interpretation of RNA evidence against observations of retained
    nuclei and a comparison involving plastids alone.
  selection: The earlier review of nuclear fate left the transcript measures out of
    the trait record.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000630
  exclusions:
  - target: A specific route of inheritance
    reason: The measurements do not follow individual nuclei through division.
  - target: A general minimum period of retention
    reason: The reviewed observations concern specific host and donor pairs.
source:
  git_revision: baa0479afe1503a1d41ed0383c406526fb43251d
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
    sha256: 90b3af934240b9a6e9447078a769cdcf933b411eb8c8b30d9ea5df6b5a2ed5fd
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
    sha256: 6fad9c778471d139879a973cd61415f30f7428154e81f46cddce7dffef7dc6b6
    role: context
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: dad74325e45a5eec5c1339f921597ed762cc3185778ff15a673395cedddcfc4d
    role: target
  - path: data/traits/physiology/kleptoplasty.yaml
    sha256: 6a4656b459e606af5accc36d52cc9f21f1d8f361a3b5319b9293eb57886c1cd0
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: d6fda5fe85ff75d02ee50c61ab473ca9c299b186d5894908a0e5f98ea7cf6430
    role: context
  - path: data/traits/physiology/phototrophic.yaml
    sha256: d3d1e0753b809ac806d81a163e38a059a90ca0c05a1cf6ddae1941ed6a36c91a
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
  - path: history/records/karyoklepty/2026-10-05T233908Z-codex-9a2668.yaml
    sha256: 63c028649ebe95731e0885518e8937547717bc69c3effd83f276ca3035282e90
    role: context
  - path: history/records/karyoklepty/2026-12-26T125111Z-codex-6bdf39.yaml
    sha256: 4b28df46aa5cc5ba698442087589daa15c8c229f29cc19455ce871e0a2d9822a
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
    sha256: abfc3dc11dd92863c57edcebf0863ec18a592d8a9b4b9587cf723240964fb8d1
    role: context
  - path: pages/category/ecology.html
    sha256: bf4b4f11db2e0e09cca9149416d1b65e0bfa949470006a47ffae223842496261
    role: context
  - path: pages/category/environment.html
    sha256: 4135ff886703ab065c9109acf543b9816d7c293b69af7832a35e38d602ade2ab
    role: context
  - path: pages/category/genomics.html
    sha256: 097dc89a98b66880827e62e17fad4f8b34a21969ef94be421ffa28fb032b8b94
    role: context
  - path: pages/category/metabolism.html
    sha256: 5ef926d5ae330e46dbcff114355a261660ccad2ed419fc307f9031625741c078
    role: context
  - path: pages/category/morphology.html
    sha256: 649e6340722fde1356b65529c5f4a4ef05e58f160382d4d078d24660cc84dffa
    role: context
  - path: pages/category/observation.html
    sha256: ce0ef156f81101fdd500e952164ffb0d81ab682a3cad6e689b063e0ce0238f60
    role: context
  - path: pages/category/other.html
    sha256: f2796d7d091b80e35b45e1a51aaf515d22ddc1308c15432bff538f110883e6b7
    role: context
  - path: pages/category/physiology.html
    sha256: 7cbb0f80173d2c4d2cd96d884ea59584ce0199b47410d06895daf8355dd1e943
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 1e28617b95b4feee9f91c0377463c2f15456512cbcb36617bcabe129d797ab47
    role: context
  - path: pages/category/upper.html
    sha256: 1cb0ac82db114cb1feff90b1ab204398a2d49f33909f4c06ea568ed0cbab9f76
    role: context
  - path: pages/data/traits.json
    sha256: 19adb1709f7eb213e3a56bd8d8dfb56610135bda7eff46c8b7a82283667fcf9d
    role: context
  - path: pages/graph.html
    sha256: 8186f606e547f4978a0ff6c0a1c1dae2f239b7690997fa2b20aa5c6e432933c0
    role: context
  - path: pages/index.html
    sha256: adb9e80d2eb507cdb92a10e4119dcd917800d312f7abea291bbb3fa1ef5adab5
    role: context
  - path: pages/map.html
    sha256: 44463824767d60549db5a6bb86520a53397b67e24dcb6f1e8f564d6f29c8902b
    role: context
  - path: pages/sequence-map.html
    sha256: c3e6a99b6f265d864d38d908b5da0699d5f9dd8817492756b69e4eda00f979c3
    role: context
  - path: pages/traits/physiology/karyoklepty.html
    sha256: 37bff9346ff3ae6db6d68ad0c553798c77f5bf8fc7fc42ca10fd44b6acc22ae7
    role: context
  - path: pages/umap.html
    sha256: 0a317b98f24092689c4caacffbcdfcf979a9b081d35d4ea683adc7afdb353700
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 7222959c6e554e80bf690011e77c2fef1951d13df6d19628eb1005f1e7e254a4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f3da77304655cc4cf2e9cd2433f248a76d8670795827cf5673ab1338e3dcada2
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
  - path: reports/proposal_citation_audit.tsv
    sha256: 4de61c4407d7fcf421a7d7706c78ef68159d84b9bbf1741c59dfca10ccc12a90
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 2de1000da8999c4bab6463809cd722d36b25c00ccca86bf8ce7b148a6f2f85c7
    role: context
  - path: research/karyoklepty-mechanism-assessment-2026-12-17.json
    sha256: 708761069f6109a45f025e151154f60963d5c5d3c4fcbc43ac1cc2d3530e8b88
    role: context
  - path: research/karyoklepty-mechanism-assessment-2026-12-17.md
    sha256: 5c5fd8187424c0504355fc50db544cd423e7abed57795097b5d80e4752b575d4
    role: context
  - path: research/karyoklepty-mechanism-followup-2026-12-19.json
    sha256: f6c01ad58ef00a151da1f6e4c8b49083c07f7582dcf42885302139461214b1c0
    role: context
  - path: research/karyoklepty-mechanism-followup-2026-12-19.md
    sha256: 5350cc0dcc82d73170a5a61d06a9b469b150d8cbd9b210ef17cafe4e3bad5497
    role: context
  - path: research/karyoklepty-transcription-research-2026-12-26.md
    sha256: a0a02b700be1b554e73547e76694e1228598272f0dd931241143ca6261499fe7
    role: context
  - path: research/karyoklepty-transcription-sources-2026-12-26.json
    sha256: 8320ff8514425742d424ff7bfbd09bd1462d854e2e9bb917c282cf549e24f30a
    role: context
  - path: research/kleptoplasty-causal-research-2026-12-26.md
    sha256: 155623dd3b8dc8b66f6e7361626e83d2ff0a7747328f134c65e63bea7281e864
    role: context
  - path: research/kleptoplasty-causal-sources-2026-12-26.json
    sha256: 573e1c0a299a6f7866f4bcb8cff4645b0b132d686977017bac32cc644e4dba9c
    role: context
  - path: reviews/structured/20261226T075637Z-mesodinium-prey-nuclear-fate/review.md
    sha256: 007c754886fada3175ff64b0d4b808aa8a17f9e8fba439b4e431ed2d2ec98a1f
    role: context
  - path: reviews/structured/20261226T075637Z-mesodinium-prey-nuclear-fate/review.yaml
    sha256: b808a7220ff89c29ee2f2946d2c8d583be6fb1a17329a8b2dcac09311fa4c85a
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_karyoklepty_trait.py
    sha256: 38bcef080d117b28ef30078d1296504ac83331442c2baee82c1e63d03b261c52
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
  - path: tests/test_add_karyoklepty_trait.py
    sha256: deacce0ec5d527abbb5ee9dd7599aaa9dd486fbce917c13cb74c8cc6554b7b21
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
  path: data/traits/physiology/karyoklepty.yaml
  target_id: traitmech:000630
  label: karyoklepty
  ownership_note: Check which observations support retention and function of a prey
    nucleus. Distinguish serial acquisition from nuclear fusion and transmission through
    division.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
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
  - traitmech:000630
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000630
  command: just validate-strict data/traits/physiology/karyoklepty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing Mesodinium example was unchanged. No new taxon identifier was assigned.
  target_ids:
  - traitmech:000630
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: writer-fixtures
  name: writer fixtures
  status: passed
  required: true
  summary: All 11 tests passed for the original record writer and its isolated fixtures.
    Current evidence and the rendered record were checked separately.
  target_ids:
  - traitmech:000630
  command: uv run --offline pytest -q --tb=short tests/test_add_karyoklepty_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: All six excerpts matched the archived texts after normalization. The record
    passed the guarded write and round trip, graph, predicate, snippet and discussion
    checks. The existing canonical example passed structural checks.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/prey-transcripts-m5-v1670/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified the five archived sources, the host and prey strain identifiers,
    the reported RNA percentages and the sequence fraction. The 2015 sequence count
    gives 61.5% after rounding.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/prey-transcripts-m5-v1670/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the example and source wording in the rendered page, the unchanged
    graph coverage, and the retained priority to build the missing graph.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/prey-transcripts-m5-v1670/verify_products.py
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
  - traitmech:000630
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 98 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000630
  command: .venv/bin/python .temp/causal-20261210/prey-transcripts-m5-v1670/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: johnson
  kind: primary_source
  reference: doi:10.1038/nature05496
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A17251979%20AND%20SRC%3AMED&resultType=core&format=json
    — Johnson et al., Europe PMC abstract, PMID 17251979.
  accessed_at: '2026-12-26T12:50:15Z'
  support: supports
  summary: The abstract reports transcriptionally active cryptophyte nuclei in Myrionecta
    rubra and describes their recurrent acquisition. The abstract identifies the ciliate
    as Mesodinium rubrum.
  snapshot_sha256: 9340baaf8737bb6c0a2546e56dcbbec51d24b35263950942f9ccedaba46510ea
- evidence_id: lasek
  kind: primary_source
  reference: doi:10.1186/s12864-015-2052-9
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC4609049.1/PMC4609049.1.xml
    — Lasek-Nesselquist et al., PMC4609049, Background, Methods and first paragraph
    of Results.
  accessed_at: '2026-12-26T12:50:15Z'
  support: supports
  summary: The authors inferred that cryptophyte transcripts came from retained nuclei
    in Antarctic M. rubrum CCMP 2563. They describe little free prey and acknowledge
    the lack of biological replicates. The predicted polypeptides assigned to G. cryophila
    accounted for 7,782 of 12,650 sequences. The proportion fell from 61.5% to 58%
    under a stricter assignment criterion.
  snapshot_sha256: 3db64d3a1a130a3db0c1756436b0801cf28a3e024b5f581a76e2324ff1ac8dbc
- evidence_id: kim
  kind: primary_source
  reference: doi:10.3389/fmicb.2017.00423
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml
    — Kim et al., PMC5359308, Cultures and Results on additional prey nuclei.
  accessed_at: '2026-12-26T12:50:15Z'
  support: supports
  summary: Fixed cells of MBL-DK2009 fed T. amphioxeia SCCAP K-0434 contained additional
    prey nuclei. Counts and positions in different cells leave the fate of a particular
    nucleus during division unresolved.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: altenburger
  kind: primary_source
  reference: doi:10.1038/s41396-020-00830-9
  locator: https://epic.awi.de/59274/1/Limits%20to%20the%20cellular%20control%20of%20sequestered%20cryptophyte%20prey%20in%20the%20marine%20ciliate%20Mesodinium%20rubrum.pdf
    — Altenburger et al., Cultures, Results on page 1063 and Figure 3c and d on page
    1064.
  accessed_at: '2026-12-26T12:50:15Z'
  support: supports
  summary: MBL-DK2009 with T. amphioxeia SCCAP K-1837 expressed prey genes that made
    up as much as 68.4 ± 1.2% of distinct transcribed genes in well-fed samples. Starved
    samples yielded 50.4 ± 1.3%. Weighting by abundance gave a range from 10.2 ± 0.9%
    in starved samples at night to 47.5 ± 1.3% in well-fed samples in the morning.
    The extrema differ in both time and feeding state.
  snapshot_sha256: 7eaa02fb693eb89f5090a24d0d1d34dc482271372ee3ecbf71163ca09847d196
- evidence_id: karnkowska
  kind: primary_source
  reference: doi:10.1073/pnas.2220100120
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10041101.1/PMC10041101.1.xml
    — Karnkowska et al., PMC10041101, Results on prey nucleus elimination and persistence
    of plastid function.
  accessed_at: '2026-12-26T12:50:15Z'
  support: supports
  summary: Rapaza viridis lost the nucleus of Tetraselmis early while plastids remained
    functional for at least about three weeks. The comparison separates kleptoplasty
    from karyoklepty.
  snapshot_sha256: cd368f04c3b5bc6f76db173b8a5fdba65f945222a09dc223a8cdb8050642da0e
assessments:
- assessment_id: nuclei
  area: identity
  topic: Which observations establish use of a prey nucleus?
  outcome: supported
  summary: The 2007 abstract describes transcription in retained cryptophyte nuclei.
    The 2017 microscopy study identifies central and additional prey nuclei. Together
    they support the existing record. A chloroplast that continues to function after
    the loss of its donor nucleus, as in Rapaza viridis, illustrates why chloroplast
    function alone is insufficient.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - johnson
  - kim
  - karnkowska
- assessment_id: prey
  area: scope
  topic: Did the Danish studies use the same host and prey pair?
  outcome: supported
  summary: Both studies identify Mesodinium rubrum MBL-DK2009. Kim and colleagues
    identify the prey as SCCAP K-0434. Altenburger and colleagues used SCCAP K-1837.
    The microscopy cannot assign a nucleus count to the later transcriptome samples.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - kim
  - altenburger
- assessment_id: counts
  area: scope
  topic: How do the estimates of the prey contribution differ?
  outcome: supported
  summary: Figure 3c counts distinct transcribed genes. Panel d weights the contribution
    by transcript abundance. A low-abundance transcript can contribute one gene to
    panel c and little RNA to panel d. The two extremes in panel d also differ in
    time of day. In the Antarctic study 61.5% describes putative sequence assignments
    and depends on the criterion used.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - altenburger
  - lasek
- assessment_id: fate
  area: graph
  topic: Which nucleus does a daughter receive?
  outcome: supported
  summary: The transcription measurements cannot distinguish a persisting central
    nucleus from one that takes its place. Fixed cells document more than one prey
    nucleus. The inference about the source of RNA in CCMP 2563 cannot resolve the
    fate of any one nucleus in MBL-DK2009.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - kim
  - lasek
  - altenburger
findings:
- finding_id: nuclear-fate
  issue_key: karyoklepty-origin-of-centered-prey-nuclei-in-daughters
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The origin of a daughter cell’s centered prey nucleus remains unresolved
  description: The two transcriptome studies distinguish sequence assignment, the
    number of expressed genes and RNA abundance. None of these measures traces a particular
    prey nucleus through division. Fixed cells contain additional prey nuclei that
    could replace a central nucleus. The evidence leaves the route and its molecular
    basis unresolved.
  target_ids:
  - traitmech:000630
  field_paths:
  - causal_graphs
  - discussions#karyoklepty-control-and-inheritance-mechanism
  evidence_ids:
  - kim
  - lasek
  - altenburger
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
actions:
- action_id: verify-nuclear-fate
  description: Look for evidence linking an identified prey nucleus to its fate in
    a specified host and donor pair.
  finding_ids:
  - nuclear-fate
  target_ids:
  - traitmech:000630
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
  acceptance_checks:
  - For an inheritance claim, distinguish continuity of the parental nucleus from
    replacement, fusion or division. Preserve the host and prey strain identities.
  - For a molecular route, require a functional link to nuclear retention or use and
    an independently verified protein assignment.
links:
- research/karyoklepty-transcription-sources-2026-12-26.json
- research/karyoklepty-transcription-research-2026-12-26.md
- history/records/karyoklepty/2026-12-26T125111Z-codex-6bdf39.yaml
- research/karyoklepty-mechanism-assessment-2026-12-17.json
- research/karyoklepty-mechanism-assessment-2026-12-17.md
- research/karyoklepty-mechanism-followup-2026-12-19.json
- research/karyoklepty-mechanism-followup-2026-12-19.md
- research/kleptoplasty-causal-sources-2026-12-26.json
- reviews/structured/20261226T075637Z-mesodinium-prey-nuclear-fate/review.yaml
limitations:
- The 2007 source was an abstract. This check used selected article passages from
  2015, 2017, 2021 and 2023 and the original Figure 3 in the 2021 PDF. It did not
  inspect supplements or repeat the earlier microscopy figure review.
- The RNA observations describe samples. They cannot identify a particular nucleus
  in a daughter cell or assign a causal role to a retention protein. The 2021 estimates
  come from the Results text. The plot was checked for the distinction between the
  two measures.
- Five offline identifier lookups returned no matches. Four earlier receipts show
  pending publication and the earlier comparison source has unverified registration.
  No new retrieval or registration was attempted.
tags:
- microbiology
- physiology
- karyoklepty
```
