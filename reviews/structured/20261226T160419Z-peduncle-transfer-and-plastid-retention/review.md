# What distinguishes passage through a feeding tube from later plastid retention?

- Review: 20261226T160419Z-peduncle-transfer-and-plastid-retention
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T15:54:54Z
- Finished UTC: 2026-12-26T16:04:19Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The two marine reports describe different timing intervals. A separate whole-cell feeding study shows an enclosed alga and older plastids together. These observations help distinguish routes of entry but leave the driver of transfer unresolved.

## Scope And Provenance

Review the distinction between prey delivery, transfer and organelle retention for one feeding phenotype.

Selection: An existing finding identified transfer after contact as the missing step. The archived whole-cell study provides a direct comparison for interpreting plastids inside a grazer.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f1f0ca4b22c23271f70f871d78ee6082dc46c8a7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000631 | data/traits/physiology/myzocytosis.yaml | maintained | myzocytosis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000631 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000631 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000631 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000631 | The incremental audit reused the verified inventory. Protein use did not change. |
| ground nodes | passed | True | traitmech:000631 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000631 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000631 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000631 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000631 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000631 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000631 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000631 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000631 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000631 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000631 | The dashboard reflects the new curation timestamp and 949 records with graphs. |
| focused tests | passed | True | traitmech:000631 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000631 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000631 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000631 | The structural canonical example audit passed with live resolution disabled. The existing SPMC98 example and its species identifier were not changed. |
| discussion and provenance tests | passed | True | traitmech:000631 | All 45 additional tests passed for discussion anchors and data, curation events and offline snippet verification. |
| candidate | passed | True | traitmech:000631 | Six passages matched the archived XML. The whole-cell comparison was also checked against the printed figure and legend. The record passed the guarded round trip and the checks for graphs, predicates, examples, evidence and discussion anchors. |
| source check | passed | True | traitmech:000631 | Checked both Oxytoxum reports, the provenance of the imaged strain and Figure 1 of the Rapaza study. Older references on Colpodella and Karlodinium were outside this assessment. |
| product comparison | passed | True | traitmech:000631 | Checked the rendered notes, discussion and citations, the original species example and the unchanged graph priority. |
| qc | passed | True | traitmech:000631 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000631 | The 100 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What is the defining event?

identity: supported. Targets: traitmech:000631.

The local record distinguishes transfer of prey contents through a feeding connection from enclosure of the entire prey. A peduncle at the site of feeding and a plastid inside the grazer can each be observed without resolving what crossed that connection.

### Which organism supplied the observations?

scope: supported. Targets: traitmech:000631.

Cooney et al. attribute the images to Oxytoxum lohmannii SPMC98 and the molecular data to SPMC100. Gottschling et al. name K-AC-E10 in the caption of Figure 1. Pooling these isolates would obscure the provenance of any functional assignment.

### Can these two intervals be used to compare rates?

evidence: supported. Targets: traitmech:000631.

One account gives 20–40 seconds for prey shrinkage as cytoplasm passes through the tube. The other gives 25–55 seconds for seven complete feeding observations. Neither a common timing interval nor an amount transferred per unit time is established.

### What can be inferred from complete uptake?

evidence: supported. Targets: traitmech:000631.

The K-AC-E10 report describes an extended tube and no visible remains. Cooney et al. discuss conventional phagocytosis at the peduncle in connection with that report. Absence of visible remnants alone does not establish the integrity of the entering prey.

### Why does a plastid alone leave the route unresolved?

evidence: supported. Targets: traitmech:000631.

In Figure 1M a whole Tetraselmis cell with its plastid and an older kleptoplast are visible together in Rapaza viridis. The fixed sections are observations at separate times. The XML and PDF document the same study. The images illustrate processing after whole-cell uptake, without establishing the route used by Oxytoxum.

### What drives movement after contact?

graph: concern. Targets: traitmech:000631.

The flow brings prey toward the grazer. Deformation occurs during passage. The observations separate two stages without identifying the process that moves cytoplasm inward. A force or protein cannot be inferred from the later fate of cargo in another organism.

## Findings

### inward-transfer: The force behind transfer after attachment remains unresolved

major / open / confirmed; issue key: myzocytosis-driving-process-after-attachment.

Prey delivery and organelle deformation provide evidence of approach and passage. Neither identifies what drives uptake through the tube. A retained plastid can also follow engulfment of a whole cell.

## Recommended Actions And Acceptance Checks

### review-transfer-driver

Review direct evidence for movement of prey contents after contact in an identified feeding lineage.

- Distinguish the encounter current and later food processing from transfer across the connection. Document which prey material crosses it.
- For a physical explanation, verify a causal link between the driver and passage in the observed system. For a molecular explanation, verify identity and function in the same lineage.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| oxy | doi:10.1111/jeu.13050; https://pmc-oa-opendata.s3.amazonaws.com/PMC11603288.1/PMC11603288.1.xml — Culture provenance, captions of Figures 1 and 2, peduncle structure, food vacuole, feeding observations and discussion of different prey. | supports | Cooney et al. distinguish flow to the front of the cell from passage of contents through the peduncle. The prey shrank over 20–40 seconds. The authors report plastid deformation during passage and discuss nearly intact cells of other prey in vacuoles. Imaging used SPMC98 and molecular data came from SPMC100. |
| epi | doi:10.1038/s41598-024-56848-y; https://pmc-oa-opendata.s3.amazonaws.com/PMC10954643.1/PMC10954643.1.xml — Results on feeding, Figure 1Y and Z captions and discussion of the peduncle. | supports | Gottschling et al. give 25–55 seconds for the entire feeding process in seven observations. The caption identifies K-AC-E10 and Rhodomonas salina. The observation that no remnants were visible outside the grazer cannot by itself resolve whether a whole cell crossed the connection. |
| rap | doi:10.1073/pnas.2220100120; https://pmc-oa-opendata.s3.amazonaws.com/PMC10041101.1/PMC10041101.1.xml — Results on the origin of the retained plastid and legend of Figure 1, panels A–F and M–O. | supports | Karnkowska et al. report engulfment of Tetraselmis by Rapaza viridis before plastid segregation. The caption distinguishes a newly engulfed cell from plastids retained before the observation. |
| figure | doi:10.1073/pnas.2220100120; https://pmc-oa-opendata.s3.amazonaws.com/PMC10041101.1/PMC10041101.1.pdf — Page 3, Figure 1 and its legend, especially panels A–F and M–O. | supports | Panel M labels the plastid of the enclosed alga as TP and an older retained plastid as kP. The fixed sections were taken at different times. They cannot follow a single plastid across panels. This PDF and the article XML are the same study. |

## Limits And Additional Notes

- The marine feeding accounts were checked in archived article XML, including the indicated captions. No supplementary videos or images were re-examined. The earlier assessment of Figure S6 retains its original scope. The canonical taxon lookup was not repeated.
- The separate Rapaza study supplies a comparison with whole-cell engulfment. Its images cannot establish a force driving transfer in Oxytoxum. The two time intervals refer to different observations and cannot establish relative rates.
- The earlier Colpodella and Karlodinium citations were preserved without a new primary source check. This assessment concerns free-living grazers. No new acquisition or registration was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T160419Z-peduncle-transfer-and-plastid-retention
kind: record
repository: CultureBotAI/TraitMech
title: What distinguishes passage through a feeding tube from later plastid retention?
started_at: '2026-12-26T15:54:54Z'
finished_at: '2026-12-26T16:04:19Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the time intervals and isolate attributions
    in the original reports and checked the whole-cell comparison against the printed
    figure.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The two marine reports describe different timing intervals. A separate whole-cell
  feeding study shows an enclosed alga and older plastids together. These observations
  help distinguish routes of entry but leave the driver of transfer unresolved.
scope:
  description: Review the distinction between prey delivery, transfer and organelle
    retention for one feeding phenotype.
  selection: An existing finding identified transfer after contact as the missing
    step. The archived whole-cell study provides a direct comparison for interpreting
    plastids inside a grazer.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000631
  exclusions:
  - target: Other taxa and previous nomenclature checks
    reason: The earlier Colpodella and Karlodinium evidence and the species lookup
      were retained without a new primary check.
  - target: Supplementary movies, images and raw molecular measurements
    reason: The marine comparison used article text and captions. The Rapaza comparison
      included the original Figure 1. No supplementary material was used to measure
      timing or assign molecular function.
source:
  git_revision: f1f0ca4b22c23271f70f871d78ee6082dc46c8a7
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
    sha256: 3547a9f4be4bc830ce79e1f6abb65490e174b1a6b6ad30216029b72384305e91
    role: context
  - path: app/discussions/data.js
    sha256: 1a5bb85663917d9881db1be5f71e91f7b3fabdf149203bc464f2652b9f85035d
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
    sha256: 4e6f91db2763d1c486961f1f0a650ae8dd871e9c6c0f8ceff40f16263b9d4e9e
    role: context
  - path: data/traits/physiology/kleptoplasty.yaml
    sha256: 6a4656b459e606af5accc36d52cc9f21f1d8f361a3b5319b9293eb57886c1cd0
    role: context
  - path: data/traits/physiology/myzocytosis.yaml
    sha256: ad5fe4e96be11b72cfdeb39c43ed959c7f05ae9bf21daf2b29bafd855c15d7f7
    role: target
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: d6fda5fe85ff75d02ee50c61ab473ca9c299b186d5894908a0e5f98ea7cf6430
    role: context
  - path: data/traits/physiology/phagotrophy.yaml
    sha256: 18e485fd9bbadfd4331ae729ca7506b4e87f5bbbce1ca1e3376605616a54831a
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
  - path: history/records/myzocytosis/2026-10-06T005010Z-codex-1b70ed.yaml
    sha256: 0b5034b34755472339248b0e4e5439be324c655c7103b8fe645d1a68b80b1422
    role: context
  - path: history/records/myzocytosis/2026-12-26T155810Z-codex-867b1e.yaml
    sha256: b49adda68c75c7123179890bebfc90d976f9c498e57993405f963dc148c1dcf7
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
    sha256: 054537cb92e2118b0096596ac90317551b5282de904d0875ee8cb34a4c250a80
    role: context
  - path: pages/category/ecology.html
    sha256: 3ddc520c785c632d28130287795f9ef0cefa029b220a4bb5d59dc919d48355ed
    role: context
  - path: pages/category/environment.html
    sha256: 0d3a715beded3015abd108664bef270134363d470555a2ed4150f0cce9636f1d
    role: context
  - path: pages/category/genomics.html
    sha256: 1cc5591e15d9daac15ade24b82cbf4c6ff5dd2d80bb8668f711236ae66de0d35
    role: context
  - path: pages/category/metabolism.html
    sha256: e3b4173b28895041e3c1747ac3d711faf405e9e5063c6982ab03f0107fa36221
    role: context
  - path: pages/category/morphology.html
    sha256: 09a0cad30e60d76781ee4beaacdd89e7c18d4c2ef51777d1a623fa600d90a625
    role: context
  - path: pages/category/observation.html
    sha256: f515bfa57ed1aa6d69498e6f2157fb6dd722ef0d12192cc9f4d3bf301b613dd4
    role: context
  - path: pages/category/other.html
    sha256: e514b71c97bb539e78f49f4df63dd7dd5db7e8bf785947d60338181df55ac1f4
    role: context
  - path: pages/category/physiology.html
    sha256: 391d333d308b11029a929ef42e4d6b5f9576ae3af8ed86dda3273c1ba16570f3
    role: context
  - path: pages/category/quantitative_property.html
    sha256: f79de1b1340353560ac436fd3f717471c6f99eadfe3bc143853e041d80af710d
    role: context
  - path: pages/category/upper.html
    sha256: 4bab7e153f3aef4f658ab84f8344431417fa1cf5a45d18eaee39538dc27c8e69
    role: context
  - path: pages/data/traits.json
    sha256: 34afeb0ea9e8bb45aa5fcf28b3f42551acb1b4239b8f9298448872c11438e2dc
    role: context
  - path: pages/graph.html
    sha256: f669fab3a9f0353c2af8a567a8251fa1caf4bf48c4f12571e9523c8d05f43dff
    role: context
  - path: pages/index.html
    sha256: b400c94d4d19c1b53c42167312996b3c55e23d4e0a0b85528bcc043234a1a2ec
    role: context
  - path: pages/map.html
    sha256: befd891b76ffcebe0fd4b865993d5151f8914b3768d41c179b1ce8768be9896a
    role: context
  - path: pages/sequence-map.html
    sha256: 9711fd53a9dc613926f0d4bc39e107c0c9635c75453432edc0d0adb0c10aca9e
    role: context
  - path: pages/traits/physiology/myzocytosis.html
    sha256: f8a3bbd4daa5e17af68dd896f08cbdb79d21bbc67d3354813af068d40bb5f13c
    role: context
  - path: pages/umap.html
    sha256: 5b408a465f011bba8df66fb23e311f3415dc618ed4e09418d88cf6220d9e4715
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 905ea55802f2217dd7734673529323e57c6e727c8c2cfab25bc8069853f9fc3f
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 028cb67a7e6533b3061c75e471c8c1274236b8a047c8077a334a1e66768b071e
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
  - path: research/kleptoplasty-causal-sources-2026-12-26.json
    sha256: 573e1c0a299a6f7866f4bcb8cff4645b0b132d686977017bac32cc644e4dba9c
    role: context
  - path: research/kleptoplasty-mechanism-assessment-2026-12-17.json
    sha256: 91187f5a6a1a80d654b71777d7a06d92849de4eda7183b430a42310a468c465e
    role: context
  - path: research/myzocytosis-mechanism-assessment-2026-12-17.json
    sha256: b4c671d3b252d8616271d2e623fc93192821fb61bec112adec6dabec4f60d9d4
    role: context
  - path: research/myzocytosis-mechanism-assessment-2026-12-17.md
    sha256: 4ff7b2641c1b0630a6bda84be1c6321134767fade88d1b6072dee6d797a91a65
    role: context
  - path: research/myzocytosis-passage-research-2026-12-26.md
    sha256: 130c53771654a5d5d6690295ec01d92e7d40831cf33884bc59358ef17bbc1946
    role: context
  - path: research/myzocytosis-passage-sources-2026-12-26.json
    sha256: 332c20b45ca9e390d54d1cd1a62454e2712ba35a80d4b1e300bb3e1039b57a9b
    role: context
  - path: reviews/structured/20261226T080804Z-oxytoxum-feeding-tube/review.md
    sha256: ce2c3fb886b801395cbda900c2c05fc5308fcaa73fcdaf53808de552ca3fe438
    role: context
  - path: reviews/structured/20261226T080804Z-oxytoxum-feeding-tube/review.yaml
    sha256: 7284295eff5e7a15e72bce508733e6b829ce901ce8f2de302317e00726a6d6d8
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_myzocytosis_trait.py
    sha256: 764fedf8cb1123c5db31a849169b462efe7117495666912f77800d6309f28f59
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
  path: data/traits/physiology/myzocytosis.yaml
  target_id: traitmech:000631
  label: myzocytosis
  ownership_note: Compare uptake through a feeding tube with engulfment. Check direct
    evidence from a free-living marine dinoflagellate and distinguish the tube from
    the force moving the prey contents.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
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
  - traitmech:000631
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000631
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
  - traitmech:000631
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
  - traitmech:000631
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 949 records with
    graphs.
  target_ids:
  - traitmech:000631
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
  - traitmech:000631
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
  - traitmech:000631
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000631
  command: just validate-strict data/traits/physiology/myzocytosis.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The existing SPMC98 example and its species identifier were not changed.
  target_ids:
  - traitmech:000631
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: All 45 additional tests passed for discussion anchors and data, curation
    events and offline snippet verification.
  target_ids:
  - traitmech:000631
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: Six passages matched the archived XML. The whole-cell comparison was also
    checked against the printed figure and legend. The record passed the guarded round
    trip and the checks for graphs, predicates, examples, evidence and discussion
    anchors.
  target_ids:
  - traitmech:000631
  command: .venv/bin/python .temp/causal-20261210/peduncle-passage-m5-v1688/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked both Oxytoxum reports, the provenance of the imaged strain and
    Figure 1 of the Rapaza study. Older references on Colpodella and Karlodinium were
    outside this assessment.
  target_ids:
  - traitmech:000631
  command: .venv/bin/python .temp/causal-20261210/peduncle-passage-m5-v1688/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the rendered notes, discussion and citations, the original species
    example and the unchanged graph priority.
  target_ids:
  - traitmech:000631
  command: .venv/bin/python .temp/causal-20261210/peduncle-passage-m5-v1688/verify_products.py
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
  - traitmech:000631
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 100 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000631
  command: .venv/bin/python .temp/causal-20261210/peduncle-passage-m5-v1688/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: oxy
  kind: primary_source
  reference: doi:10.1111/jeu.13050
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC11603288.1/PMC11603288.1.xml
    — Culture provenance, captions of Figures 1 and 2, peduncle structure, food vacuole,
    feeding observations and discussion of different prey.
  accessed_at: '2026-12-26T15:58:08Z'
  support: supports
  summary: Cooney et al. distinguish flow to the front of the cell from passage of
    contents through the peduncle. The prey shrank over 20–40 seconds. The authors
    report plastid deformation during passage and discuss nearly intact cells of other
    prey in vacuoles. Imaging used SPMC98 and molecular data came from SPMC100.
  snapshot_sha256: 452bd2e74f96c24cf3b79ae82281681dd624cf6d5e18d999d16a3f32e1f40e97
- evidence_id: epi
  kind: primary_source
  reference: doi:10.1038/s41598-024-56848-y
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10954643.1/PMC10954643.1.xml
    — Results on feeding, Figure 1Y and Z captions and discussion of the peduncle.
  accessed_at: '2026-12-26T15:58:08Z'
  support: supports
  summary: Gottschling et al. give 25–55 seconds for the entire feeding process in
    seven observations. The caption identifies K-AC-E10 and Rhodomonas salina. The
    observation that no remnants were visible outside the grazer cannot by itself
    resolve whether a whole cell crossed the connection.
  snapshot_sha256: 6290ce61e2c2e61bb1d31e5c3e71a445551c6a1cc0d7db49622e30206614559b
- evidence_id: rap
  kind: primary_source
  reference: doi:10.1073/pnas.2220100120
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10041101.1/PMC10041101.1.xml
    — Results on the origin of the retained plastid and legend of Figure 1, panels
    A–F and M–O.
  accessed_at: '2026-12-26T15:58:08Z'
  support: supports
  summary: Karnkowska et al. report engulfment of Tetraselmis by Rapaza viridis before
    plastid segregation. The caption distinguishes a newly engulfed cell from plastids
    retained before the observation.
  snapshot_sha256: cd368f04c3b5bc6f76db173b8a5fdba65f945222a09dc223a8cdb8050642da0e
- evidence_id: figure
  kind: primary_source
  reference: doi:10.1073/pnas.2220100120
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC10041101.1/PMC10041101.1.pdf
    — Page 3, Figure 1 and its legend, especially panels A–F and M–O.
  accessed_at: '2026-12-26T15:58:08Z'
  support: supports
  summary: Panel M labels the plastid of the enclosed alga as TP and an older retained
    plastid as kP. The fixed sections were taken at different times. They cannot follow
    a single plastid across panels. This PDF and the article XML are the same study.
  snapshot_sha256: cfaf01d72619fc17188ed87e28153c03af9a7cb4f638de4b51242efcf7dd1fbb
assessments:
- assessment_id: route
  area: identity
  topic: What is the defining event?
  outcome: supported
  summary: The local record distinguishes transfer of prey contents through a feeding
    connection from enclosure of the entire prey. A peduncle at the site of feeding
    and a plastid inside the grazer can each be observed without resolving what crossed
    that connection.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - oxy
  - epi
  - rap
- assessment_id: strain
  area: scope
  topic: Which organism supplied the observations?
  outcome: supported
  summary: Cooney et al. attribute the images to Oxytoxum lohmannii SPMC98 and the
    molecular data to SPMC100. Gottschling et al. name K-AC-E10 in the caption of
    Figure 1. Pooling these isolates would obscure the provenance of any functional
    assignment.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - oxy
  - epi
- assessment_id: intervals
  area: evidence
  topic: Can these two intervals be used to compare rates?
  outcome: supported
  summary: One account gives 20–40 seconds for prey shrinkage as cytoplasm passes
    through the tube. The other gives 25–55 seconds for seven complete feeding observations.
    Neither a common timing interval nor an amount transferred per unit time is established.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - oxy
  - epi
- assessment_id: remnants
  area: evidence
  topic: What can be inferred from complete uptake?
  outcome: supported
  summary: The K-AC-E10 report describes an extended tube and no visible remains.
    Cooney et al. discuss conventional phagocytosis at the peduncle in connection
    with that report. Absence of visible remnants alone does not establish the integrity
    of the entering prey.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - epi
  - oxy
- assessment_id: contrast
  area: evidence
  topic: Why does a plastid alone leave the route unresolved?
  outcome: supported
  summary: In Figure 1M a whole Tetraselmis cell with its plastid and an older kleptoplast
    are visible together in Rapaza viridis. The fixed sections are observations at
    separate times. The XML and PDF document the same study. The images illustrate
    processing after whole-cell uptake, without establishing the route used by Oxytoxum.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - rap
  - figure
- assessment_id: driver
  area: graph
  topic: What drives movement after contact?
  outcome: concern
  summary: The flow brings prey toward the grazer. Deformation occurs during passage.
    The observations separate two stages without identifying the process that moves
    cytoplasm inward. A force or protein cannot be inferred from the later fate of
    cargo in another organism.
  target_ids:
  - traitmech:000631
  evidence_ids:
  - oxy
  - epi
  - rap
  - figure
findings:
- finding_id: inward-transfer
  issue_key: myzocytosis-driving-process-after-attachment
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The force behind transfer after attachment remains unresolved
  description: Prey delivery and organelle deformation provide evidence of approach
    and passage. Neither identifies what drives uptake through the tube. A retained
    plastid can also follow engulfment of a whole cell.
  target_ids:
  - traitmech:000631
  field_paths:
  - causal_graphs
  - discussions#myzocytosis-native-feeding-mechanism
  evidence_ids:
  - oxy
  - epi
  - rap
  - figure
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/myzocytosis.yaml
    role: authoritative trait record
actions:
- action_id: review-transfer-driver
  description: Review direct evidence for movement of prey contents after contact
    in an identified feeding lineage.
  finding_ids:
  - inward-transfer
  target_ids:
  - traitmech:000631
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/myzocytosis.yaml
    role: authoritative trait record
  acceptance_checks:
  - Distinguish the encounter current and later food processing from transfer across
    the connection. Document which prey material crosses it.
  - For a physical explanation, verify a causal link between the driver and passage
    in the observed system. For a molecular explanation, verify identity and function
    in the same lineage.
links:
- research/myzocytosis-passage-sources-2026-12-26.json
- research/myzocytosis-passage-research-2026-12-26.md
- history/records/myzocytosis/2026-12-26T155810Z-codex-867b1e.yaml
- reviews/structured/20261226T080804Z-oxytoxum-feeding-tube/review.yaml
- research/myzocytosis-mechanism-assessment-2026-12-17.json
- research/kleptoplasty-mechanism-assessment-2026-12-17.json
- research/kleptoplasty-causal-sources-2026-12-26.json
limitations:
- The marine feeding accounts were checked in archived article XML, including the
  indicated captions. No supplementary videos or images were re-examined. The earlier
  assessment of Figure S6 retains its original scope. The canonical taxon lookup was
  not repeated.
- The separate Rapaza study supplies a comparison with whole-cell engulfment. Its
  images cannot establish a force driving transfer in Oxytoxum. The two time intervals
  refer to different observations and cannot establish relative rates.
- The earlier Colpodella and Karlodinium citations were preserved without a new primary
  source check. This assessment concerns free-living grazers. No new acquisition or
  registration was performed.
tags:
- microbiology
- physiology
- protists
```
