# What does a beta hemolysis reading establish?

- Review: 20261227T062607Z-positive-hemolytic-reading
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T06:15:55Z
- Finished UTC: 2026-12-27T06:26:07Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two articles support the classification of a clear halo as a beta reading and the interpretation of that reading as positive. The graph remains nonmechanistic. The positive control is distinct from both study strains. The original example retains its earlier citation.

## Scope And Provenance

Check the definition, positive classification, hierarchy, evidence attribution and boundary between interpretation and cause.

Selection: The positive class lacked a graph, while a related negative class cited a paper that separately described the beta category.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 9b739f2e2d6286f35932277f1142734d52b01742.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1005026 | data/traits/other/hemolytic.yaml | maintained | hemolytic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1005026 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1005026 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1005026 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1005026 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1005026 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1005026 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1005026 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1005026 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1005026 | The UniProt audit reported no findings for 627 uses. |
| ground nodes | passed | True | METPO:1005026 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1005026 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1005026 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1005026 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1005026 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1005026 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1005026 | The index retains the open discussion and links it to the result node. |
| validate history | passed | True | METPO:1005026 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1005026 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1005026 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1005026 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1005026 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1005026 | All 384 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1005026 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1005026 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1005026 | All 966 examples passed structural checks. Live taxon resolution was disabled. No example changed. |
| discussion and provenance tests | passed | True | METPO:1005026 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1005026 | The trial preserved the parent and original evidence. No unsupported graph, anchor or snippet change was introduced. |
| source check | passed | True | METPO:1005026 | The three excerpts matched the archived articles at the stated locations. METPO supplies the definition. OMP distinguishes the two outcomes from the general test. |
| rendered | passed | True | METPO:1005026 | Only this trait changed among 1,130 records in both data exports. The page shows two connected edges and their citations. One of 1,068 discussion rows changed. |
| qc | passed | True | METPO:1005026 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1005026 | All 116 recorded inputs match the local source commit. |

## Scientific And Domain Assessments

### Which class does a positive observation support?

identity: supported. Targets: METPO:1005026.

The literal definition comes from METPO:1005026. The terminal node names this positive trait and retains its existing parent.

### Is the parent a neutral test name?

scope: supported. Targets: METPO:1005026.

The parent describes a capability and cites the presence term. OMP uses a distinct class for the general test. The revision preserves the source hierarchy and makes no equivalence claim.

### How is the observation classified?

graph: supported. Targets: METPO:1005026.

The first edge follows the second pair of terms in the ordered list. The gamma interpretation uses a separate pair. The two observations remain distinct.

### What follows from the beta label?

graph: supported. Targets: METPO:1005026.

A second article calls the category positive. The positive control is consistent with that reading. Both edges define terms. Neither edge explains a cause of lysis or warrants a conclusion about pathogenicity.

### Which observations can be attributed to the strains in Lee et al.?

evidence: supported. Targets: METPO:1005026.

The authors assign both study strains to the gamma category. Neither is added as a positive example. The existing example keeps its original attribution and has a verified taxon label.

### Which claims were checked against the archived articles?

provenance: supported. Targets: METPO:1005026.

The three new excerpts match their source passages. The earlier citation was retained separately. Neither edge depends on that earlier review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/other/hemolytic.yaml; Definition, class parent, graph and open discussion | supports | The unchanged definition describes a capacity. The graph explains one reported positive result and retains the question about the cause of lysis. |
| metpo | https://w3id.org/metpo/1005026; METPO release of 12 June 2026, classes 1005025 through 1005027 | supports | The wording of the definition matches class 1005026. The source assigns it to 1005025. The definition of that parent cites OMP:0005117. |
| omp | OMP:0000099; OMP release of 25 March 2024, terms 0000099, 0005117 and 0000208 | supports | The ontology distinguishes the test from the presence and absence of hemolysis. Both outcomes have the test as a parent. |
| parent | data/traits/other/hemolysis.yaml; Definition and parent_traits | context_only | The parent also describes the ability to lyse red blood cells. This limits how sharply the two class definitions can be distinguished. |
| order | DOI:10.3390/microorganisms12040776; Lee et al., section 2.9, sentence listing three observations and their interpretations | supports | The word “respectively” links the second observation to the second label. A clear halo receives the beta label. The third observation belongs to the gamma category. |
| control | DOI:10.3390/microorganisms12040776; Lee et al., section 3.5, paragraph on hemolytic activity | supports | The authors describe what the phenotype means. They report the beta reading for the positive control. Both strains under study had gamma readings. |
| positive | DOI:10.2147/IDR.S365254; Algammal et al., Hemolytic Activity and corresponding Results | supports | The article explicitly treats beta hemolysis as a positive result and reports that category in Results. This supports the second definition edge. |
| negative | data/traits/other/non_hemolytic.yaml; Graph non_hemolytic_observation, first edge | context_only | The negative record uses a different pair of terms from the same sentence in Lee et al. Reusing this source contributes no independent replication. |
| taxon | NCBITaxon:1280; NCBI Taxonomy, 12 July 2026, class label and deprecation flag | context_only | The archived entry is active and matches the label of the retained example. The taxonomy check addresses identity only. |
| inventory | research/hemolytic-positive-reading-sources-2026-12-27.json; Source hashes, three excerpt locations and limitations | supports | Two articles supply the three excerpts. The existing example retains its earlier citation and is separate from both graph references. |
| search | Local literature catalog and source archive; Search for the phenotype, red cell lysis and the earlier reference | context_only | The screen returned 333 text units in 49 objects. Review focused on the two articles with explicit classification statements. The earlier review was unavailable for independent reassessment. |

## Limits And Additional Notes

- Two primary papers establish how the category is interpreted. Neither edge assigns a biological cause.
- The scoring sentence also appears in the negative observation record and represents a single source.
- The original example is retained with its earlier review citation. Its taxonomic identifier and label were checked independently. The earlier review was not available for a fresh reading.
- The bounded text search omitted unavailable objects and image-only evidence. No live source checks were made.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T062607Z-positive-hemolytic-reading
kind: record
repository: CultureBotAI/TraitMech
title: What does a beta hemolysis reading establish?
started_at: '2026-12-27T06:15:55Z'
finished_at: '2026-12-27T06:26:07Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The agent who curated the graph checked the archived articles
    and ontology releases, verified the trial write and compared the rendered products
    with the record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The two articles support the classification of a clear halo as a beta reading
  and the interpretation of that reading as positive. The graph remains nonmechanistic.
  The positive control is distinct from both study strains. The original example retains
  its earlier citation.
scope:
  description: Check the definition, positive classification, hierarchy, evidence
    attribution and boundary between interpretation and cause.
  selection: The positive class lacked a graph, while a related negative class cited
    a paper that separately described the beta category.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1005026
  exclusions:
  - target: Fresh assessment of the original example citation
    reason: The earlier review was unavailable locally. Its citation supplies neither
      edge.
  - target: Biological cause and ontology revision
    reason: The two relationships explain the reported classification. The cause remains
      open and the source hierarchy is unchanged.
source:
  git_revision: 9b739f2e2d6286f35932277f1142734d52b01742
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
    sha256: 86607dcb6306735055c125cf1a44348f8b17c34fef8f01858a4925d7cf141684
    role: context
  - path: app/dashboard/priority.html
    sha256: 378eb755307383fe31b16fe4864d611048f9b17f862fc245d77e31d45ed3f682
    role: context
  - path: app/dashboard/priority.json
    sha256: cc72df19c20dc6855c9606405e090294c28058a2236e7803e3d5d110d271f374
    role: context
  - path: app/discussions/data.js
    sha256: 589377f3eda10512683ca4b6afcf7b2987cfe5b623117e1b116f394677a59f3a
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
    sha256: e8c5493cdd5d6cffb87b58ad8415ab789b784063545cee2fd5b5e80a7aab1538
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/other/hemolysis.yaml
    sha256: bcadb12b33caa60f7d47ff549a2efd3f466dab6095c91fcbe2c230020bd01787
    role: context
  - path: data/traits/other/hemolytic.yaml
    sha256: 36744ccff8403f20e27b0edc28d4b3183faf50af700bf580f1a7b5e464227f2e
    role: target
  - path: data/traits/other/non_hemolytic.yaml
    sha256: 7e431730f312289c9139b4768bf430aacdff359ad23a07eb1804d54f27638fcb
    role: context
  - path: data/traits/upper/phenotype.yaml
    sha256: 502760fa1b7179bf4e25ab56ecb91d0b25d5f50ed5cfe44133c63a9b821cc4a4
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
  - path: history/records/hemolytic/2026-09-11T090200Z-codex-2f1783.yaml
    sha256: c38bbbc76838e950b15c3c4c5d30e504b9ba1348eedc13c5ecc2881e9319d582
    role: context
  - path: history/records/hemolytic/2026-12-27T062000Z-codex-5caf57.yaml
    sha256: 08c07475053763a09853725c0793f56caa07e5b14a79b17cedc2fe7cd618ed2a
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
    sha256: 60a108e09f871ca5c0e21a55d7357cbf92fd753def4f9a3f27a9bf4aecd72e72
    role: context
  - path: pages/category/ecology.html
    sha256: 33848e452ccaba36dec76efc3d1cf4a768c2ed7b9ad813ddf8379a144eb7dcaa
    role: context
  - path: pages/category/environment.html
    sha256: f0196644fea4571f382077713c70f0a32593d9bc022ee67361a11ffba16f9257
    role: context
  - path: pages/category/genomics.html
    sha256: 093c30feb42dbf42c32dbd7c94598aedad8976e3e06a90932928f2ed56364003
    role: context
  - path: pages/category/metabolism.html
    sha256: d27b46f241658cad51d44814840523d8370cb469cc4042fc8b4f1972668ae8c4
    role: context
  - path: pages/category/morphology.html
    sha256: 4d53e56febc2346574382cb352b02d681c308c5769522a8a99c28771d124567e
    role: context
  - path: pages/category/observation.html
    sha256: 1c4c7fac022f395664948badad09960833398913a9b125b05d292c6a51fe0972
    role: context
  - path: pages/category/other.html
    sha256: 718bfa5468f0ff1ca4ef684be9ae3fdcb0e0a5c03a7823981c99ade724385938
    role: context
  - path: pages/category/physiology.html
    sha256: f841a659fa2ed6950a174523003768737aee63c0c2585586b396fc27fbfb1032
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 35fa6497d21127eaf3fc937021c24d09b2a2a6327ae2ca9a80f9bde4c5cb00e0
    role: context
  - path: pages/category/upper.html
    sha256: 49952745d90f8f0f485ee920576b52e470f786f375cf749cee5b46097aaf4e2f
    role: context
  - path: pages/data/traits.json
    sha256: 744cf7426659bb0bedd59e8481b1d1edf73db6459035558994e7cfcba01186fe
    role: context
  - path: pages/graph.html
    sha256: 0fbd54a6a516c3e5da406c4a7d3a5215ae63f654cec5076732a9d7ce7c99b4ff
    role: context
  - path: pages/index.html
    sha256: 149e5b217b2956e4d3416c9b1680e6fb451057df20947695b041a9bbc1766ba5
    role: context
  - path: pages/map.html
    sha256: 6f009079531c8a381d9cd9d90a2629da705159a83e3f9bc0e7d980e0ecb4abcf
    role: context
  - path: pages/sequence-map.html
    sha256: 8927f2e640741c0dfe31724d4553029b35df17c270be322674d5f93d5e4077aa
    role: context
  - path: pages/traits/other/hemolytic.html
    sha256: a8f606e682b7f70c0bd6e9065317ae427c5f1230a361d3e069a58fd1a2865693
    role: context
  - path: pages/umap.html
    sha256: f93fa686ec45925c1adb78337d63278403a6be1fa5c72a21e183955e21e5ec9e
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 94b89806cc16b8e368e7b009b9abbf36f72bb1c7d0cd69136cd0e4bd0cd0dbe9
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: b799f629912a1131d7d0f1b07563aa7e28202a7de2c51f5132b6673c95c0b159
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: a5cf849a11532d8646bb8ef0b452f4a70e37ae506c1ef0ba92319a1040e028fa
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 26aa0db2461e5c6998c570d879cac581636c3dfd78694c512601a1a14465646b
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 4e4460d2106712a4ab9d78eeda8059cb5794413b230cddda91ca5f3183388859
    role: context
  - path: research/filamentous_colony-causal-sources-2026-12-13.json
    sha256: d14f599e796748ade4ec01f7a042f75af153e81223ecfac95bc40e7ef8588e1e
    role: context
  - path: research/hemolytic-positive-reading-research-2026-12-27.md
    sha256: dfcb15f1641cfd2e947b0f4b8b105246c93887f3d857f0712a173843267bd789
    role: context
  - path: research/hemolytic-positive-reading-sources-2026-12-27.json
    sha256: b7137d061298eb2f94b0a750ca36f046dd0ae690e46bccca1c6e09183de2c6e0
    role: context
  - path: research/lecithinase_activity-causal-sources-2026-12-13.json
    sha256: bcffbf8b416c9271faba517f54341e083cc51fcf1844d8f99fbd761dcbed368e
    role: context
  - path: research/non_hemolytic-observation-research-2026-12-26.md
    sha256: 7a8ba7d2394871809b028d8f863b2ce65076fb340f74eab7396df6bc80389be8
    role: context
  - path: research/non_hemolytic-observation-sources-2026-12-26.json
    sha256: 237dbadba0a70b0d70306297db072803ef88a83d799ad24620adccaf4a2fb2a4
    role: context
  - path: reviews/structured/20261226T155238Z-gamma-reading-and-type-strain/review.md
    sha256: 6e125955a37912c3a46c75ba1662cdd7e7b962ce85ce9b06791eb794edd053a5
    role: context
  - path: reviews/structured/20261226T155238Z-gamma-reading-and-type-strain/review.yaml
    sha256: ab5b374921c9345e47a3e67ee741e4ac4495573ada42916f7213b8b7110a7515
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
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
    role: context
  - path: scripts/audit_uniprot_grounding.py
    sha256: 576e5ae4a326c4863b00781e20ccc8dc6715227a25487743ff491a3076823172
    role: context
  - path: scripts/enrich_hemolysis_trait.py
    sha256: a5e8d7f6a5279e9e3004c5a51ff8057c8058ef3a5c71dcee88b65c51980f6ce1
    role: context
  - path: scripts/enrich_hemolytic_trait.py
    sha256: 2844959e1586812f04e56bf487baca1e68e5668093752122d5bb4ad1ab91f87b
    role: context
  - path: scripts/enrich_non_hemolytic_trait.py
    sha256: 6e6905ec7a3f478f05b596e088ae0ac68cc8199fa30cc18f28dfba7b0eff0c63
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/ground_causal_predicates.py
    sha256: 5a788eeaabf3a56b0d82c469a3e3fe28f1d51707d9382313b9a94289be7d1381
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
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  target_id: METPO:1005026
  path: data/traits/other/hemolytic.yaml
  label: hemolytic
  ownership_note: Review the meaning of a positive observation for the METPO child
    class. Distinguish the capability, reported classification and negative category.
    Do not transfer a cause from the label.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 627 uses.
  target_ids:
  - METPO:1005026
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The index retains the open discussion and links it to the result node.
  target_ids:
  - METPO:1005026
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: local-ontology-products
  name: local ontology products
  status: passed
  required: true
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - METPO:1005026
  command: uv run --offline python scripts/validate_id_label_correspondence.py -c
    $LOCAL_RESEARCH/scope-m5-v1622/explicit-products.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-writers
  name: audit writers
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005026
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1005026
  command: just validate data/traits/other/hemolytic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1005026
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 384 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - METPO:1005026
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussions_data.py
    tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - METPO:1005026
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1005026
  command: just validate-strict data/traits/other/hemolytic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 966 examples passed structural checks. Live taxon resolution was disabled.
    No example changed.
  target_ids:
  - METPO:1005026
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
  - METPO:1005026
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The trial preserved the parent and original evidence. No unsupported graph,
    anchor or snippet change was introduced.
  target_ids:
  - METPO:1005026
  command: Guarded trial write and evidence audit
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The three excerpts matched the archived articles at the stated locations.
    METPO supplies the definition. OMP distinguishes the two outcomes from the general
    test.
  target_ids:
  - METPO:1005026
  command: Compare three excerpts to archived XML and check both ontology releases
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only this trait changed among 1,130 records in both data exports. The page
    shows two connected edges and their citations. One of 1,068 discussion rows changed.
  target_ids:
  - METPO:1005026
  command: Compare the generated page, discussion index, trait data and priority outputs
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1005026
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 116 recorded inputs match the local source commit.
  target_ids:
  - METPO:1005026
  command: Native review inspection and local Git blob comparison
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/other/hemolytic.yaml
  locator: Definition, class parent, graph and open discussion
  accessed_at: '2026-12-27T06:26:07Z'
  support: supports
  summary: The unchanged definition describes a capacity. The graph explains one reported
    positive result and retains the question about the cause of lysis.
  snapshot_sha256: 36744ccff8403f20e27b0edc28d4b3183faf50af700bf580f1a7b5e464227f2e
- evidence_id: metpo
  kind: authority
  reference: https://w3id.org/metpo/1005026
  locator: METPO release of 12 June 2026, classes 1005025 through 1005027
  accessed_at: '2026-12-27T06:26:07Z'
  support: supports
  summary: The wording of the definition matches class 1005026. The source assigns
    it to 1005025. The definition of that parent cites OMP:0005117.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: omp
  kind: authority
  reference: OMP:0000099
  locator: OMP release of 25 March 2024, terms 0000099, 0005117 and 0000208
  accessed_at: '2026-12-27T06:26:07Z'
  support: supports
  summary: The ontology distinguishes the test from the presence and absence of hemolysis.
    Both outcomes have the test as a parent.
  snapshot_sha256: d31f1a993c392ef038278b1f3ed98689d32e0c7b67db8591a238e7a927997061
- evidence_id: parent
  kind: record_content
  reference: data/traits/other/hemolysis.yaml
  locator: Definition and parent_traits
  accessed_at: '2026-12-27T06:26:07Z'
  support: context_only
  summary: The parent also describes the ability to lyse red blood cells. This limits
    how sharply the two class definitions can be distinguished.
  snapshot_sha256: bcadb12b33caa60f7d47ff549a2efd3f466dab6095c91fcbe2c230020bd01787
- evidence_id: order
  kind: primary_source
  reference: DOI:10.3390/microorganisms12040776
  locator: Lee et al., section 2.9, sentence listing three observations and their
    interpretations
  accessed_at: '2026-12-27T06:26:07Z'
  support: supports
  summary: The word “respectively” links the second observation to the second label.
    A clear halo receives the beta label. The third observation belongs to the gamma
    category.
  snapshot_sha256: 46145a4e25fd4e17192d63d5e22740a6bc140964f5856ef7b21976676fe62716
- evidence_id: control
  kind: primary_source
  reference: DOI:10.3390/microorganisms12040776
  locator: Lee et al., section 3.5, paragraph on hemolytic activity
  accessed_at: '2026-12-27T06:26:07Z'
  support: supports
  summary: The authors describe what the phenotype means. They report the beta reading
    for the positive control. Both strains under study had gamma readings.
  snapshot_sha256: 46145a4e25fd4e17192d63d5e22740a6bc140964f5856ef7b21976676fe62716
- evidence_id: positive
  kind: primary_source
  reference: DOI:10.2147/IDR.S365254
  locator: Algammal et al., Hemolytic Activity and corresponding Results
  accessed_at: '2026-12-27T06:26:07Z'
  support: supports
  summary: The article explicitly treats beta hemolysis as a positive result and reports
    that category in Results. This supports the second definition edge.
  snapshot_sha256: 08bc819da4df26671031b11fd5b6c5faba9393c7d5fcdd637a5c2a2ab82275d5
- evidence_id: negative
  kind: record_content
  reference: data/traits/other/non_hemolytic.yaml
  locator: Graph non_hemolytic_observation, first edge
  accessed_at: '2026-12-27T06:26:07Z'
  support: context_only
  summary: The negative record uses a different pair of terms from the same sentence
    in Lee et al. Reusing this source contributes no independent replication.
  snapshot_sha256: 7e431730f312289c9139b4768bf430aacdff359ad23a07eb1804d54f27638fcb
- evidence_id: taxon
  kind: authority
  reference: NCBITaxon:1280
  locator: NCBI Taxonomy, 12 July 2026, class label and deprecation flag
  accessed_at: '2026-12-27T06:26:07Z'
  support: context_only
  summary: The archived entry is active and matches the label of the retained example.
    The taxonomy check addresses identity only.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: inventory
  kind: record_content
  reference: research/hemolytic-positive-reading-sources-2026-12-27.json
  locator: Source hashes, three excerpt locations and limitations
  accessed_at: '2026-12-27T06:26:07Z'
  support: supports
  summary: Two articles supply the three excerpts. The existing example retains its
    earlier citation and is separate from both graph references.
  snapshot_sha256: b7137d061298eb2f94b0a750ca36f046dd0ae690e46bccca1c6e09183de2c6e0
- evidence_id: search
  kind: search
  reference: Local literature catalog and source archive
  locator: Search for the phenotype, red cell lysis and the earlier reference
  accessed_at: '2026-12-27T06:26:07Z'
  support: context_only
  summary: The screen returned 333 text units in 49 objects. Review focused on the
    two articles with explicit classification statements. The earlier review was unavailable
    for independent reassessment.
  snapshot_sha256: eae1331424b6f5f09e7861a1b4cae5ab36bcceaa49cbb47fb1082d7ddcb3eadb
  search_scope: Checked 2,060 catalog rows and 8,855 text units from 6,268 objects,
    including hidden and ignored source paths. Excluded 216 unavailable objects, files
    over 48 MiB and archive members over 16 MiB. Read text layers and selected ZIP
    members without optical character recognition.
assessments:
- assessment_id: identity
  area: identity
  topic: Which class does a positive observation support?
  outcome: supported
  summary: The literal definition comes from METPO:1005026. The terminal node names
    this positive trait and retains its existing parent.
  target_ids:
  - METPO:1005026
  evidence_ids:
  - record
  - metpo
- assessment_id: scope
  area: scope
  topic: Is the parent a neutral test name?
  outcome: supported
  summary: The parent describes a capability and cites the presence term. OMP uses
    a distinct class for the general test. The revision preserves the source hierarchy
    and makes no equivalence claim.
  target_ids:
  - METPO:1005026
  evidence_ids:
  - metpo
  - omp
  - parent
- assessment_id: first
  area: graph
  topic: How is the observation classified?
  outcome: supported
  summary: The first edge follows the second pair of terms in the ordered list. The
    gamma interpretation uses a separate pair. The two observations remain distinct.
  target_ids:
  - METPO:1005026
  evidence_ids:
  - record
  - order
  - negative
- assessment_id: second
  area: graph
  topic: What follows from the beta label?
  outcome: supported
  summary: A second article calls the category positive. The positive control is consistent
    with that reading. Both edges define terms. Neither edge explains a cause of lysis
    or warrants a conclusion about pathogenicity.
  target_ids:
  - METPO:1005026
  evidence_ids:
  - record
  - positive
  - control
- assessment_id: example
  area: evidence
  topic: Which observations can be attributed to the strains in Lee et al.?
  outcome: supported
  summary: The authors assign both study strains to the gamma category. Neither is
    added as a positive example. The existing example keeps its original attribution
    and has a verified taxon label.
  target_ids:
  - METPO:1005026
  evidence_ids:
  - control
  - taxon
  - record
- assessment_id: sources
  area: provenance
  topic: Which claims were checked against the archived articles?
  outcome: supported
  summary: The three new excerpts match their source passages. The earlier citation
    was retained separately. Neither edge depends on that earlier review.
  target_ids:
  - METPO:1005026
  evidence_ids:
  - order
  - control
  - positive
  - inventory
  - search
findings: []
actions: []
links:
- research/hemolytic-positive-reading-sources-2026-12-27.json
- research/hemolytic-positive-reading-research-2026-12-27.md
- history/records/hemolytic/2026-12-27T062000Z-codex-5caf57.yaml
- research/non_hemolytic-observation-sources-2026-12-26.json
- research/lecithinase_activity-causal-sources-2026-12-13.json
- research/filamentous_colony-causal-sources-2026-12-13.json
limitations:
- Two primary papers establish how the category is interpreted. Neither edge assigns
  a biological cause.
- The scoring sentence also appears in the negative observation record and represents
  a single source.
- The original example is retained with its earlier review citation. Its taxonomic
  identifier and label were checked independently. The earlier review was not available
  for a fresh reading.
- The bounded text search omitted unavailable objects and image-only evidence. No
  live source checks were made.
tags:
- microbiology
- classification
- phenotype
```
