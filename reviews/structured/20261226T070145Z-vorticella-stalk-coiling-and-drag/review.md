# Coiling, stalk extension and the effect of opposing drag in Vorticella

- Review: 20261226T070145Z-vorticella-stalk-coiling-and-drag
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T06:54:10Z
- Finished UTC: 2026-12-26T07:01:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Tracking shows how coiling can reduce the distance between the ends of an anchored stalk. In Vorticella convallaria, increased resistance limited retraction. The graph covers the physical stage and leaves the molecular origin of force unresolved.

## Scope And Provenance

Review the stalked ciliate example, endpoint, physical mechanism and discussion of isolate identity. Edge numbers refer to the one-based order in vorticella_stalk_coiling_under_load.

Selection: The graphless stalk contraction record had archived tracking and load studies that could establish a physical explanation independently of the deferred protein hypothesis.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base f7cbffc5c7312713c63b8c57017c8cbb0c771ad3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000730 | data/traits/physiology/stalk_contraction.yaml | maintained | stalk contraction |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000730 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000730 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000730 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000730 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000730 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000730 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000730 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000730 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000730 | The maintained command completed successfully. |
| ground nodes | passed | True | traitmech:000730 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000730 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000730 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000730 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000730 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000730 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000730 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000730 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000730 | The maintained validator passed with explicit local ontology paths. The default adapter locations require uncached resources. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000730 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000730 | The dashboard reflects the new curation timestamp and 939 records with graphs. |
| focused tests | passed | True | traitmech:000730 | All 212 focused tests passed, including the original stalk record writer and physical evidence checks. |
| history recheck | passed | True | traitmech:000730 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000730 | The individual record passed strict validation. |
| candidate | passed | True | traitmech:000730 | The isolated graph passed the connectivity, citation, predicate, grounding, snippet and physical scope checks. All nine selected quotations matched the inspected text. |
| product comparison | passed | True | traitmech:000730 | The record and the generated page agree on the driver, four edges and their evidence. The record remains a physical example with zero attributed proteins. |
| qc | passed | True | traitmech:000730 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000730 | The 96 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What changes during contraction?

identity: supported. Targets: traitmech:000730.

In the living cells, the distance from the base to the cell body decreases during retraction. The measured contour length in the tracking study stayed constant. This change in span distinguishes the endpoint from shrinkage of the cell body or passive bending of a stalk.

### Why does the span decrease?

graph: supported. Targets: traitmech:000730.

Edge 1 connects vorticella_stalk_coiling to stalk_contraction_trait. As an anchored stalk winds around the helical axis, less of its contour lies along that axis. The tracked turns and shortening span support this geometric explanation. Figure 2 of the load study documents the change in projected length in the named species. The detailed sequence of turning points comes from a separate genus-level observation.

### What opposes retraction?

graph: supported. Targets: traitmech:000730.

Edges 2 and 3 distinguish the flow rate from viscosity. Both affect the drag estimate for the cell body. Edge 4 records a smaller displacement under greater resistance. Figures 2 and 3 support the direction of this effect. A force estimated from flow and cell geometry is distinct from the directly tracked motion. Repeated contractions on one cell are repeated measurements.

### How specific is the example?

grounding: supported. Targets: traitmech:000730.

The culture description and load measurements support the species example in canonical_examples[0]. The scientific name matches active taxon 60850. The earlier images of Vorticella sp. do not identify that species. Neither comparison resolves a shared culture.

### Boundary between geometry and the molecular origin of force

scope: supported. Targets: traitmech:000730.

The graph begins with active coiling. It leaves the mechanism that initiates coiling open. The abstract on the contractile thread gives anatomical context, and the calcium study concerns a treated preparation. Neither identifies an individual force-producing protein in the living cells. All three discussions remain open.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| ryu2012pdf | doi:10.1016/j.bpj.2012.07.038; https://lab.prd.vanderbilt.edu/lang-lab/wp-content/uploads/sites/195/2023/01/MaximalForceCharacteristicsoftheCa2D-PoweredActuatorofVorticellaconvallaria2012.pdf — Pages 860–863. Culture description, Figure 1 caption, Figure 2A–C and Figure 3 with accompanying Results. | supports | Ryu and colleagues identify their laboratory culture as Vorticella convallaria. The images and time series show active retraction under opposing flow. Increasing resistance reduced the displacement and prolonged retraction. Drag depends on the hydrodynamic model. The zero-shortening force is an extrapolation. |
| kamiguri2012xml | doi:10.2142/biophysics.8.1; https://pmc-oa-opendata.s3.amazonaws.com/PMC5070450.1/PMC5070450.1.xml — Results and Discussion, opening paragraphs, tracking of the turning points and captions for Figures 3–5. | supports | Coiling starts near the cell body and advances toward the base. Distances along successive turns account for the length of the stalk while the span decreases. These observations apply to Vorticella sp. and cannot identify the species in the other study. |
| vorttax | source:uniprot:taxonomy-60850-json; https://rest.uniprot.org/taxonomy/60850.json — Active species entry 60850, scientific name, rank and parent genus 60849. | supports | The species name used in the load experiment matches the active taxon. The database provides no evidence that different laboratories used the same isolate. |
| amosabstract | doi:10.1038/229127a0; https://www.nature.com/articles/229127a0 — Publisher abstract, opening two sentences. | context_only | The abstract locates the contractile thread within a sheath. The existing discussion uses this as anatomical context only. The full article was outside this review. |
| asai1978pdf | doi:10.1093/oxfordjournals.jbchem.a131974; https://www.jstage.jst.go.jp/article/biochemistry1922/83/3/83_3_795/_pdf — Pages 795 and 797, abstract and results on the length of treated stalks. | context_only | Stalk length varied with calcium in a treated preparation. The experiment does not identify which protein supplies force in a living cell. |

## Limits And Additional Notes

- The contraction forces depend on assumptions about geometry and flow. Projected lengths and model estimates are distinct quantities.
- The high-speed sequence concerns Vorticella sp. The species example comes from the load experiment only. The provenance of individual isolates remains open.
- No individual protein, universal calcium threshold, general force law or mechanism of stimulation is assigned. The full Amos paper, raw recordings and Ryu supplement were outside this review.
- The review used archived files. Four earlier registration receipts recorded pending publication. The XML registration and current publication status are unverified.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T070145Z-vorticella-stalk-coiling-and-drag
kind: record
repository: CultureBotAI/TraitMech
title: Coiling, stalk extension and the effect of opposing drag in Vorticella
started_at: '2026-12-26T06:54:10Z'
finished_at: '2026-12-26T07:01:45Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the causal claims against archived originals
    and reviewed the updated record and rendered evidence.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Tracking shows how coiling can reduce the distance between the ends of an
  anchored stalk. In Vorticella convallaria, increased resistance limited retraction.
  The graph covers the physical stage and leaves the molecular origin of force unresolved.
scope:
  description: Review the stalked ciliate example, endpoint, physical mechanism and
    discussion of isolate identity. Edge numbers refer to the one-based order in vorticella_stalk_coiling_under_load.
  selection: The graphless stalk contraction record had archived tracking and load
    studies that could establish a physical explanation independently of the deferred
    protein hypothesis.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000730
  exclusions:
  - target: METPO proposal and parent relation
    reason: The graph does not require a new term or a change in parentage. The existing
      questions stay open.
  - target: Protein assignments and correspondence between laboratory isolates
    reason: The selected observations concern whole-stalk motion. Molecular identity
      and clone history cannot be inferred from it.
source:
  git_revision: f7cbffc5c7312713c63b8c57017c8cbb0c771ad3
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
    sha256: 0372e4ac5159e42fba95d0b145c64c10fda50530e56b07b1c5b3f1be2dcf2e0c
    role: context
  - path: app/dashboard/priority.html
    sha256: daa07a05dd90f83c4b820586f3af0f57facebab9ff326e1582b7dd65e4f9cf65
    role: context
  - path: app/dashboard/priority.json
    sha256: f384502f879c873c982acadb220aa060a169d6821d088b99606caaaad87b163d
    role: context
  - path: app/discussions/data.js
    sha256: 65073ace5f1698d35ae0d912c4cde6eb013c68ed5a5e969999684a440c29cda9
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
  - path: dashboard/coverage.png
    sha256: 24671fefc425f936cbfbb981e09a5e22107e072a6d03462e22d6086704b47866
    role: context
  - path: dashboard/index.html
    sha256: b827b7297f714eecbdd1dcce8c99ca2131cfa2a6ef8b1721a198ed69348d4347
    role: context
  - path: data/traits/physiology/ballistospore_discharge.yaml
    sha256: 24d49b3e96b1e8a8a15aa244e59e211d0611b97fb76d7e6f102c1da357006e4f
    role: context
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: c1c20a84087a4a2a011a538a0ff5ba870d4a1db2915420a0c83e5fc7a6cbe4b8
    role: context
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: 49abbd030d1b8ed737d44ebddd7adf97ab37a3392b3a5a564edd1277b3656f2e
    role: context
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 83a7e6a81235b86017f9f1325e404fe976d4e85538ddae125d63905e737f9ebb
    role: context
  - path: data/traits/physiology/stalk_contraction.yaml
    sha256: abdb5e4362d1a3b26c0fd27d1afe8bb7547635cf7d985b24f22958f7a74944e2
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
  - path: history/README.md
    sha256: f795a191e17978454a8bb80da91ed6873a9405a240e6e5758837dd9bdc3b5c07
    role: context
  - path: history/records/stalk_contraction/2026-10-15T035509Z-codex-b2e06c.yaml
    sha256: 1dbb706038cb7abc538229c2859dd557d17d3593de7d965e24b0b78f8dca8f26
    role: context
  - path: history/records/stalk_contraction/2026-12-26T065711Z-codex-362d67.yaml
    sha256: 001719ab36230481d12dd584be937a40aa792b8dd714d006206a78bde1c3019b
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
    sha256: 771602f7d808146d03604195445158e44a427a674a6217f438574b1259897c81
    role: context
  - path: pages/category/ecology.html
    sha256: b1c8b1a991757e603e0489ee4c10363344cff1bb2600f123479622ca56d7342a
    role: context
  - path: pages/category/environment.html
    sha256: fb12a72fafc6f70779866a30167dcf417b0a1562069b0a74e037438c1d97e0cf
    role: context
  - path: pages/category/genomics.html
    sha256: e8ea823d8beb89c228df1f5aaefe4e363a4424ea4a9871d46fc731d0e975e284
    role: context
  - path: pages/category/metabolism.html
    sha256: c0b18abc842063c4ab08b18eeb79986a0e1df77339a0a5c0e504ab5f4ae812ad
    role: context
  - path: pages/category/morphology.html
    sha256: f9f3b8c3f978cb95263d1db92e5a04ff046830f2bf65b4cf5e2a80e90a41e629
    role: context
  - path: pages/category/observation.html
    sha256: 82df6f20c1c76457b831494db40fb04f8ea2b8622444601e997aede4bf69b958
    role: context
  - path: pages/category/other.html
    sha256: e07a6126f27138e1b355abc94bec3403bfa65088eadd14efcb20db00429fe53a
    role: context
  - path: pages/category/physiology.html
    sha256: ab438ab1259823b3762ea9f12eb81bbfb0c217e55c3d46d1433a2368472447a1
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 6b9bf180f80b94680d094149726239db76f1a3192f8a242c420991858d19cf3c
    role: context
  - path: pages/category/upper.html
    sha256: ed3e1554d3794610b624d6e4d881cde9e86423498905dfc88878be3e7942226c
    role: context
  - path: pages/data/traits.json
    sha256: 7e922c191a9c00e95740255bcf2145a10b205494dfdd6fd69d890d9d11148b8f
    role: context
  - path: pages/graph.html
    sha256: 75ba5fcf79964140c761bf1e516a37d061148d56ed952a2f38a59b6f1e46010e
    role: context
  - path: pages/index.html
    sha256: f351f70da4ac7db85809f0228c77b6ca6a93aceb1c7747f96bc671024c94d902
    role: context
  - path: pages/map.html
    sha256: ba0e07908ce9aed08dcbf5e1d9de30a4fedf41fb3ae6fbaf749e7511dc80497c
    role: context
  - path: pages/sequence-map.html
    sha256: 10e424463b1cec58a6e985f7e221a36b82706944bd2cbebd744ba6db3c3ae421
    role: context
  - path: pages/traits/physiology/stalk_contraction.html
    sha256: 7ccdc99a586d01706b35588963467a2873263efd7460502bf60326a4192f7cdc
    role: context
  - path: pages/umap.html
    sha256: 4069b8872fa610eef2d6061a5bcd8d1b9c7552063d69dfff12166b6caad2609b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 685318cfa74d7964f5af13e4f47b6e2d182d9e99e3807ef5c4fba75b4a397bce
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f331a778e575d5bb5f50c05e10e9f2aed02effe1b3f022f979024d7e86c32329
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0e702bff9f47e7c261e50345928a4f8bb249f806bde2bbfe3569c7bf09048786
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 8acd7c37007ee35aa701b82cc1c70fc1f5a9009b04616f2dd8b56f113f191c1a
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4f72f19b7e27c0e3409f91d8cd322382ca0aa7b8fbcc64762e291489e1559aec
    role: context
  - path: research/stalk_contraction-causal-research-2026-12-26.md
    sha256: fcaf4057d13a7005605127c16a7bd3bcc71fc1572e260654117f08c2b32d4d97
    role: context
  - path: research/stalk_contraction-causal-sources-2026-12-26.json
    sha256: 2796ae132173372952bd6fc907e92642e471890d5c5dc2500f7b7a775bab83fd
    role: context
  - path: research/stalk_contraction-mechanism-assessment-2026-12-17.json
    sha256: b73d78cf74b14b12b58b92edc0632cfd29ec14b6af656578a4f37365cc13865c
    role: context
  - path: research/stalk_contraction-mechanism-assessment-2026-12-17.md
    sha256: 7ed7dad1f83539b18d2d14295e956441cdee55107c3139349d213f1361f29967
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-18.json
    sha256: 65d9887cd1573fccdfcc469689843038db580cc88808e28b09235a14e568b4de
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-18.md
    sha256: 5656b9fc27d49d52825bd471ec214b500b57dc2e6458172d129201965f8b4579
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-19.json
    sha256: fdce1a41b7f437ade1aa42a3bd1a08d5199ad6da02196ea0859d359e8e1afc9e
    role: context
  - path: research/stalk_contraction-mechanism-followup-2026-12-19.md
    sha256: 3e15e097a728547863c96bf4f0d1c899e093a562efc9416c281c4244daeb3402
    role: context
  - path: research/traits/physiology/stalk_contraction-source-verification.json
    sha256: a45de675886dc7e6d0063785230e3ed367c2224d0421ad13683470d264f0ad73
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_stalk_contraction_trait.py
    sha256: 90bb195961248869a838853d8bc51c561a741b40b002bcc146bdf3e01c5d6298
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
  - path: tests/test_add_stalk_contraction_trait.py
    sha256: 4264807c342d369a093abb058e6b814ab7093ef748e866c093a4925bf75fa64b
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
  path: data/traits/physiology/stalk_contraction.yaml
  target_id: traitmech:000730
  label: stalk contraction
  ownership_note: Authorized microbial graph research; distinguish end-to-end stalk
    extension from contour shortening and body contraction. No protein force contribution
    is presumed.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000730
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The maintained validator passed with explicit local ontology paths. The
    default adapter locations require uncached resources. The correspondence policies,
    targets and exceptions were unchanged.
  target_ids:
  - traitmech:000730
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
  - traitmech:000730
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 939 records with
    graphs.
  target_ids:
  - traitmech:000730
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 212 focused tests passed, including the original stalk record writer
    and physical evidence checks.
  target_ids:
  - traitmech:000730
  command: uv run --offline pytest -q --tb=short tests/test_add_stalk_contraction_trait.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000730
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000730
  command: just validate-strict data/traits/physiology/stalk_contraction.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The isolated graph passed the connectivity, citation, predicate, grounding,
    snippet and physical scope checks. All nine selected quotations matched the inspected
    text.
  target_ids:
  - traitmech:000730
  command: .venv/bin/python .temp/causal-20261210/coil-m5-v1627/coil2.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The record and the generated page agree on the driver, four edges and their
    evidence. The record remains a physical example with zero attributed proteins.
  target_ids:
  - traitmech:000730
  command: .venv/bin/python .temp/causal-20261210/coil-m5-v1627/verify_products.py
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
  - traitmech:000730
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 96 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000730
  command: .venv/bin/python .temp/causal-20261210/coil-m5-v1627/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: ryu2012pdf
  kind: primary_source
  reference: doi:10.1016/j.bpj.2012.07.038
  locator: https://lab.prd.vanderbilt.edu/lang-lab/wp-content/uploads/sites/195/2023/01/MaximalForceCharacteristicsoftheCa2D-PoweredActuatorofVorticellaconvallaria2012.pdf
    — Pages 860–863. Culture description, Figure 1 caption, Figure 2A–C and Figure
    3 with accompanying Results.
  accessed_at: '2026-12-26T07:01:44Z'
  support: supports
  summary: Ryu and colleagues identify their laboratory culture as Vorticella convallaria.
    The images and time series show active retraction under opposing flow. Increasing
    resistance reduced the displacement and prolonged retraction. Drag depends on
    the hydrodynamic model. The zero-shortening force is an extrapolation.
  snapshot_sha256: ffcfac34712cef3a989f9f6f029ca49b73c396405100749e7908be3bc5c16570
- evidence_id: kamiguri2012xml
  kind: primary_source
  reference: doi:10.2142/biophysics.8.1
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5070450.1/PMC5070450.1.xml
    — Results and Discussion, opening paragraphs, tracking of the turning points and
    captions for Figures 3–5.
  accessed_at: '2026-12-26T07:01:44Z'
  support: supports
  summary: Coiling starts near the cell body and advances toward the base. Distances
    along successive turns account for the length of the stalk while the span decreases.
    These observations apply to Vorticella sp. and cannot identify the species in
    the other study.
  snapshot_sha256: 2fd5843d29548be99f19402d5390dd59a1095d4b72f24fd38af22962e9036758
- evidence_id: vorttax
  kind: database
  reference: source:uniprot:taxonomy-60850-json
  locator: https://rest.uniprot.org/taxonomy/60850.json — Active species entry 60850,
    scientific name, rank and parent genus 60849.
  accessed_at: '2026-12-26T07:01:44Z'
  support: supports
  summary: The species name used in the load experiment matches the active taxon.
    The database provides no evidence that different laboratories used the same isolate.
  snapshot_sha256: 241c6f62181cddc3a5e68f36f2fb30d923a8b65ea7ba822407a7534a9f6f4cac
- evidence_id: amosabstract
  kind: primary_source
  reference: doi:10.1038/229127a0
  locator: https://www.nature.com/articles/229127a0 — Publisher abstract, opening
    two sentences.
  accessed_at: '2026-12-26T07:01:44Z'
  support: context_only
  summary: The abstract locates the contractile thread within a sheath. The existing
    discussion uses this as anatomical context only. The full article was outside
    this review.
  snapshot_sha256: 7a4ddbe8954f31ee4dcfd20ba2602be567e35fa16952433e586a72fd0e85ae03
- evidence_id: asai1978pdf
  kind: primary_source
  reference: doi:10.1093/oxfordjournals.jbchem.a131974
  locator: https://www.jstage.jst.go.jp/article/biochemistry1922/83/3/83_3_795/_pdf
    — Pages 795 and 797, abstract and results on the length of treated stalks.
  accessed_at: '2026-12-26T07:01:44Z'
  support: context_only
  summary: Stalk length varied with calcium in a treated preparation. The experiment
    does not identify which protein supplies force in a living cell.
  snapshot_sha256: b9d79ec93cab5a3eade12a30557ec763e2cac30fcb1bc6dffb18791419bc24db
assessments:
- assessment_id: endpoint
  area: identity
  topic: What changes during contraction?
  outcome: supported
  summary: In the living cells, the distance from the base to the cell body decreases
    during retraction. The measured contour length in the tracking study stayed constant.
    This change in span distinguishes the endpoint from shrinkage of the cell body
    or passive bending of a stalk.
  target_ids:
  - traitmech:000730
  evidence_ids:
  - kamiguri2012xml
  - ryu2012pdf
- assessment_id: geometry
  area: graph
  topic: Why does the span decrease?
  outcome: supported
  summary: Edge 1 connects vorticella_stalk_coiling to stalk_contraction_trait. As
    an anchored stalk winds around the helical axis, less of its contour lies along
    that axis. The tracked turns and shortening span support this geometric explanation.
    Figure 2 of the load study documents the change in projected length in the named
    species. The detailed sequence of turning points comes from a separate genus-level
    observation.
  target_ids:
  - traitmech:000730
  evidence_ids:
  - ryu2012pdf
  - kamiguri2012xml
- assessment_id: load
  area: graph
  topic: What opposes retraction?
  outcome: supported
  summary: Edges 2 and 3 distinguish the flow rate from viscosity. Both affect the
    drag estimate for the cell body. Edge 4 records a smaller displacement under greater
    resistance. Figures 2 and 3 support the direction of this effect. A force estimated
    from flow and cell geometry is distinct from the directly tracked motion. Repeated
    contractions on one cell are repeated measurements.
  target_ids:
  - traitmech:000730
  evidence_ids:
  - ryu2012pdf
- assessment_id: taxon
  area: grounding
  topic: How specific is the example?
  outcome: supported
  summary: The culture description and load measurements support the species example
    in canonical_examples[0]. The scientific name matches active taxon 60850. The
    earlier images of Vorticella sp. do not identify that species. Neither comparison
    resolves a shared culture.
  target_ids:
  - traitmech:000730
  evidence_ids:
  - ryu2012pdf
  - vorttax
  - kamiguri2012xml
- assessment_id: scope
  area: scope
  topic: Boundary between geometry and the molecular origin of force
  outcome: supported
  summary: The graph begins with active coiling. It leaves the mechanism that initiates
    coiling open. The abstract on the contractile thread gives anatomical context,
    and the calcium study concerns a treated preparation. Neither identifies an individual
    force-producing protein in the living cells. All three discussions remain open.
  target_ids:
  - traitmech:000730
  evidence_ids:
  - amosabstract
  - asai1978pdf
  - ryu2012pdf
  - kamiguri2012xml
findings: []
actions: []
links:
- research/stalk_contraction-causal-sources-2026-12-26.json
- research/stalk_contraction-causal-research-2026-12-26.md
- history/records/stalk_contraction/2026-12-26T065711Z-codex-362d67.yaml
- research/stalk_contraction-mechanism-assessment-2026-12-17.json
- research/stalk_contraction-mechanism-followup-2026-12-19.md
limitations:
- The contraction forces depend on assumptions about geometry and flow. Projected
  lengths and model estimates are distinct quantities.
- The high-speed sequence concerns Vorticella sp. The species example comes from the
  load experiment only. The provenance of individual isolates remains open.
- No individual protein, universal calcium threshold, general force law or mechanism
  of stimulation is assigned. The full Amos paper, raw recordings and Ryu supplement
  were outside this review.
- The review used archived files. Four earlier registration receipts recorded pending
  publication. The XML registration and current publication status are unverified.
tags:
- microbiology
- ciliates
- physical-mechanism
```
