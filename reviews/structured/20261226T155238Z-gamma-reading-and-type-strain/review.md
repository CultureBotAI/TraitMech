# What does gamma hemolysis mean in the type strain report?

- Review: 20261226T155238Z-gamma-reading-and-type-strain
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T15:42:59Z
- Finished UTC: 2026-12-26T15:52:38Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The graph explains why the gamma category indicates no observed lysis. WiKim39 is supported by the species description and the archived taxon entry. The biological cause, safety implications and parent discrepancy remain outside the classification.

## Scope And Provenance

Check both relationships, the strain attribution and the limits of the negative result.

Selection: The class had no graph or species example. Its discussion asked about a genetic explanation while the existing evidence described a reported observation.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4a39a60fc24ecd5d94dee1f0b9a1aff63979a22c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1005027 | data/traits/other/non_hemolytic.yaml | maintained | non-hemolytic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1005027 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1005027 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1005027 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1005027 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1005027 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1005027 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1005027 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1005027 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1005027 | The incremental audit reused the checked inventory. The classification introduces no new protein or accession. |
| ground nodes | passed | True | METPO:1005027 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1005027 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1005027 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1005027 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1005027 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1005027 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1005027 | The maintained command completed successfully. |
| validate history | passed | True | METPO:1005027 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1005027 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | METPO:1005027 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | METPO:1005027 | The dashboard reflects the new curation timestamp and 949 records with graphs. |
| focused tests | passed | True | METPO:1005027 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | METPO:1005027 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1005027 | The individual record passed strict validation. |
| canonical structure | passed | True | METPO:1005027 | The structural canonical example audit passed with live resolution disabled. The new species example was separately checked against the archived registry and type description. |
| discussion and provenance tests | passed | True | METPO:1005027 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | METPO:1005027 | The two record excerpts and both edge excerpts matched the archived article texts. The record passed the guarded round trip and the checks for graphs, predicates, species examples, excerpts and discussion anchors. |
| source check | passed | True | METPO:1005027 | Checked the label, definition and parent against METPO. Verified both article identities, the paired terms in XML and print, and the strain aliases in the taxonomy entry. |
| product comparison | passed | True | METPO:1005027 | Checked the rendered graph and discussion anchor. The classification is connected. The page contains all three nodes, both relationships and the cited example. |
| qc | passed | True | METPO:1005027 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | METPO:1005027 | The 109 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### Which definition and parent apply?

identity: supported. Targets: METPO:1005027.

The label and definition match METPO:1005027. The direct parent in METPO describes the ability to lyse red cells. TraitMech uses phenotype as a broader parent while a neutral grouping remains under review. Neither hierarchy determines the result for an individual strain.

### What supports the first relationship?

evidence: supported. Targets: METPO:1005027.

Section 2.9 of Lee et al. maps the absence of a visible halo to the gamma category. Section 3.5 reports that category for NK41 and NK46. The caption identifies panel 4a as the relevant comparison.

### What does gamma mean here?

evidence: supported. Targets: METPO:1005027.

The species description pairs non-haemolysis and gamma haemolysis. The PDF text layer contains a Latin g. The printed page and XML both have the Greek gamma. The two copies count as a single study.

### Does the strain match the species example?

scope: supported. Targets: METPO:1005027.

WiKim39 is the type strain described as Lactobacillus allii. Both KCTC 21077 and JCM 31938 appear in the description and in the archived registry under Companilactobacillus allii. The observation is restricted to the named strain.

### Which relationships are evidenced?

graph: supported. Targets: METPO:1005027.

The first edge records a scoring rule. The second gives the interpretation of the category. The graph is explicitly nonmechanistic. The two studies do not establish a common biological cause for the negative findings. The open discussion links to the observation.

### Does the result support a general safety conclusion?

scope: unknown. Targets: METPO:1005027.

The conclusion about pathogenicity in the earlier excerpt exceeds what a single negative observation establishes. Independent evidence would be needed to assess it. The earlier source text was outside this check.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| metpo | METPO:1005027; https://w3id.org/metpo/1005027 — METPO release of 12 June 2026, classes 1005027, 1005025 and 1000059. | supports | The record definition matches METPO. The ontology places the absence phenotype under a class defined by the ability to lyse red cells. The local record retains the broader phenotype parent and an open question about that hierarchy. |
| lee | doi:10.3390/microorganisms12040776; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11052174/fullTextXML — Sections 2.9 and 3.5 and the caption of Figure 4a. | supports | Lee and colleagues map three visible readings to three categories. They report the gamma category for NK41 and NK46 and interpret it as no hemolytic activity in the comparison. |
| jung | doi:10.1099/ijsem.0.002327; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5845750/fullTextXML — Abstract, cellular phenotype including the sentence beginning WiKim39T showed, and formal species description. | supports | Jung and colleagues explicitly pair non-haemolysis with gamma haemolysis. The authors give the type strain as WiKim39 with the two culture collection identifiers KCTC 21077 and JCM 31938. |
| page | doi:10.1099/ijsem.0.002327; https://pmc-oa-opendata.s3.amazonaws.com/PMC5845750.1/PMC5845750.1.pdf — Page 2 of Jung et al., printed sentence beginning WiKim39 with superscript T. | supports | The printed character is a Greek gamma. The extracted PDF text renders it as a Latin g. The quotation uses the article XML, which agrees with the printed symbol. This is a second format of the same study. |
| taxon | source:uniprot-taxonomy:1847728-json; https://rest.uniprot.org/taxonomy/1847728.json — UniProt taxonomy entry 1847728, scientific name, species rank, status and other names. | supports | The species is Companilactobacillus allii. The entry includes Lactobacillus allii, strain WiKim39 and both collection identifiers. The example is limited to the observed type strain. |
| earlier | DOI:10.14202/vetworld.2025.3622-3630; Local catalog and archived source text | unknown | No copy of the Petjul article was identified in the checked material. The earlier quotation was preserved with a qualification about the limits of the attribution. Neither edge relies on this quotation. |

## Limits And Additional Notes

- This graph classifies an observation. No inference about gene content, biological cause, pathogenicity, other strains or behaviour under other conditions follows from it.
- The Lee comparison was checked in the article XML including the figure caption. The figure itself was outside this check. The Jung report does not establish that the two groups used identical methods.
- The previous Petjul excerpt remains historical evidence. Its source could not be rechecked in the available local material. Neither edge relies on it. The taxon check used an archived registry entry. The ontology hierarchy question remains open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T155238Z-gamma-reading-and-type-strain
kind: record
repository: CultureBotAI/TraitMech
title: What does gamma hemolysis mean in the type strain report?
started_at: '2026-12-26T15:42:59Z'
finished_at: '2026-12-26T15:52:38Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the two original reports, compared the printed
    symbol with its XML representation, verified strain aliases and inspected the
    rendered classification.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The graph explains why the gamma category indicates no observed lysis. WiKim39
  is supported by the species description and the archived taxon entry. The biological
  cause, safety implications and parent discrepancy remain outside the classification.
scope:
  description: Check both relationships, the strain attribution and the limits of
    the negative result.
  selection: The class had no graph or species example. Its discussion asked about
    a genetic explanation while the existing evidence described a reported observation.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - METPO:1005027
  exclusions:
  - target: Historical Petjul citation
    reason: The original text could not be checked locally. It supplies neither relationship.
  - target: General safety, mechanistic inference and upstream hierarchy repair
    reason: The reviewed relationships interpret the observed category. They do not
      settle biological cause or change the source ontology.
source:
  git_revision: 4a39a60fc24ecd5d94dee1f0b9a1aff63979a22c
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
  - path: app/dashboard/priority.html
    sha256: e3633380bded0a141762606a12fa0d70e10ce9e607039c2feecd5517457a152f
    role: context
  - path: app/dashboard/priority.json
    sha256: 76907df48441919b4a084421339c95029e639e61d7d609810f6eafe4d1dca29f
    role: context
  - path: app/discussions/data.js
    sha256: f295df57108e923e2425939bb2957a2213aa75340ee37c4029f0c6dc67b56da2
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
    sha256: 75a5825fce28e6222ab9b34d3c8679688180e2f8b24049ca2677a4b2e6cccebc
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/other/coagulase_negative.yaml
    sha256: 16f27f062fce06dbc14f302a93b58077c585a71ead2940991ec2c347601e7b7c
    role: context
  - path: data/traits/other/hemolysis.yaml
    sha256: bcadb12b33caa60f7d47ff549a2efd3f466dab6095c91fcbe2c230020bd01787
    role: context
  - path: data/traits/other/hemolytic.yaml
    sha256: 593887c3088b836b4442fc6649e88efed2df1457c576c0392ba3fb731d1e9c2d
    role: context
  - path: data/traits/other/non_hemolytic.yaml
    sha256: 7e431730f312289c9139b4768bf430aacdff359ad23a07eb1804d54f27638fcb
    role: target
  - path: data/traits/physiology/beta_glucosidase_activity.yaml
    sha256: 94dccd0a107702a227aba8ad3d2c41da109879ff8bfe3f68bb718d3bd2ce7534
    role: context
  - path: data/traits/physiology/leucine_arylamidase_activity.yaml
    sha256: 4a82f3184d4f7d0ba7963216a0b5dbec7753a9c827686d56f2dac535600ff1f8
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
  - path: history/records/non_hemolytic/2026-09-11T103520Z-codex-1582d5.yaml
    sha256: 1bd70001ef9de4e705fd233cde96d3290b1874664942b24f5d400dc469df0ba2
    role: context
  - path: history/records/non_hemolytic/2026-12-26T154717Z-codex-44b6f2.yaml
    sha256: d369b11325b4ef8965749d41c7e1566a1c2c472fcd125ed2c9ae867e288b26f7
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
    sha256: 89abc38ac7ffbec7db8f6d5ec224ab4ede1bba02e4950683b42cfd67a5a14a27
    role: context
  - path: pages/category/ecology.html
    sha256: cb018f6c41315784f8f5e92804c759bdd2c77a6f6489f4d89075dca19c178aa2
    role: context
  - path: pages/category/environment.html
    sha256: c780cefa467c46c91bd90229c53ccd1fed9ef09c6b532c98e30a2e2443505277
    role: context
  - path: pages/category/genomics.html
    sha256: 059872232ad551937ed4afdb6c61619e5aff09cd16ada57fb653c07ed33c4696
    role: context
  - path: pages/category/metabolism.html
    sha256: f3ef1fabeaa19b6995535f30e28bb2669728d1966830ffe6b02c5e0d589ef774
    role: context
  - path: pages/category/morphology.html
    sha256: 6b6dcae574ed419e4d6056bc890100d79dd877aec539b765e00875fa73c34ba5
    role: context
  - path: pages/category/observation.html
    sha256: 53191d71c7d0bc908bf27f4c3ca4477f34d450d9c9b33d1b8fb383a84911978c
    role: context
  - path: pages/category/other.html
    sha256: 062ec2aeb0ad0fcd5023c1a1d6694deaa9e932b6906c84cf781d17b187d512c0
    role: context
  - path: pages/category/physiology.html
    sha256: 8257b08ae9ea4ca4252b68b074cd3ca0acba2631f4a3713b45ed07ac90a9e31b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b9a32861fe3b4bad8fe3139f1cbd88938098e5af398d884307ce895a86abf1df
    role: context
  - path: pages/category/upper.html
    sha256: 67042262f15fbb6c25eeebe1dcb4dd6463a648f172523c5b3699ba7b835236d1
    role: context
  - path: pages/data/traits.json
    sha256: 6810fa24e631f10a02002ac89d8794afa4b291e45dd126c14a83edd75c46c3c6
    role: context
  - path: pages/graph.html
    sha256: 890ec4219032c8129613f80bbc4197c00106246afc9ec96d9b8aa36569ff3737
    role: context
  - path: pages/index.html
    sha256: 6e33597281b8f373433cdc1141299d20328f06cc79da20d1da02b3ee12882052
    role: context
  - path: pages/map.html
    sha256: 67c0cb10b039a72ec737885f735ca7be608ec0659c94c8dcedeaa7b74320853b
    role: context
  - path: pages/sequence-map.html
    sha256: 7a8110365b1665bae3c3fb4626b0b0f400c65c48663e1b0bda2632c511d1a1fd
    role: context
  - path: pages/traits/other/non_hemolytic.html
    sha256: 49ecfc801c1e8c111dad0ce0949492f65b67bf093ac724dd6904d09716eac6c7
    role: context
  - path: pages/umap.html
    sha256: 1a56d4913348c275eadfd5ab0367b4f2d9eb026dc1fb7746bd952fa554fc26d5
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
  - path: reports/node_grounding_residual.tsv
    sha256: 569dbe082e32f1d0675c895acb0478098d32f503fc97cc076a0fcf4fd87a65d4
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/beta_glucosidase_activity-causal-sources-2026-12-13.json
    sha256: d81e94283f19b56bdb88adfdc512289e96ce26402095d50a1ce815a5c15216eb
    role: context
  - path: research/leucine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: b309afe0524a1245304b2ccb27a69d08e29c27415d97bd9842e9133186c1c84a
    role: context
  - path: research/non_hemolytic-observation-research-2026-12-26.md
    sha256: 7a8ba7d2394871809b028d8f863b2ce65076fb340f74eab7396df6bc80389be8
    role: context
  - path: research/non_hemolytic-observation-sources-2026-12-26.json
    sha256: 237dbadba0a70b0d70306297db072803ef88a83d799ad24620adccaf4a2fb2a4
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
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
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
  path: data/traits/other/non_hemolytic.yaml
  target_id: METPO:1005027
  label: non-hemolytic
  ownership_note: Review how a report of no observed red cell lysis relates to the
    phenotype. Keep classification, mechanism and safety claims distinct.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The classification
    introduces no new protein or accession.
  target_ids:
  - METPO:1005027
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1005027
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
  - METPO:1005027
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
  - METPO:1005027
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
  - METPO:1005027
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
  - METPO:1005027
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
  - METPO:1005027
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - METPO:1005027
  command: just validate-strict data/traits/other/non_hemolytic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The new species example was separately checked against the archived registry and
    type description.
  target_ids:
  - METPO:1005027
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
  - METPO:1005027
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The two record excerpts and both edge excerpts matched the archived article
    texts. The record passed the guarded round trip and the checks for graphs, predicates,
    species examples, excerpts and discussion anchors.
  target_ids:
  - METPO:1005027
  command: .venv/bin/python .temp/causal-20261210/negative-lysis-observation-m5-v1687/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked the label, definition and parent against METPO. Verified both article
    identities, the paired terms in XML and print, and the strain aliases in the taxonomy
    entry.
  target_ids:
  - METPO:1005027
  command: .venv/bin/python .temp/causal-20261210/negative-lysis-observation-m5-v1687/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the rendered graph and discussion anchor. The classification is
    connected. The page contains all three nodes, both relationships and the cited
    example.
  target_ids:
  - METPO:1005027
  command: .venv/bin/python .temp/causal-20261210/negative-lysis-observation-m5-v1687/verify_products.py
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
  - METPO:1005027
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 109 recorded inputs matched their Git blobs.
  target_ids:
  - METPO:1005027
  command: .venv/bin/python .temp/causal-20261210/negative-lysis-observation-m5-v1687/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: metpo
  kind: authority
  reference: METPO:1005027
  locator: https://w3id.org/metpo/1005027 — METPO release of 12 June 2026, classes
    1005027, 1005025 and 1000059.
  accessed_at: '2026-12-26T15:47:16Z'
  support: supports
  summary: The record definition matches METPO. The ontology places the absence phenotype
    under a class defined by the ability to lyse red cells. The local record retains
    the broader phenotype parent and an open question about that hierarchy.
  snapshot_sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
- evidence_id: lee
  kind: primary_source
  reference: doi:10.3390/microorganisms12040776
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11052174/fullTextXML
    — Sections 2.9 and 3.5 and the caption of Figure 4a.
  accessed_at: '2026-12-26T15:47:16Z'
  support: supports
  summary: Lee and colleagues map three visible readings to three categories. They
    report the gamma category for NK41 and NK46 and interpret it as no hemolytic activity
    in the comparison.
  snapshot_sha256: 46145a4e25fd4e17192d63d5e22740a6bc140964f5856ef7b21976676fe62716
- evidence_id: jung
  kind: primary_source
  reference: doi:10.1099/ijsem.0.002327
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5845750/fullTextXML
    — Abstract, cellular phenotype including the sentence beginning WiKim39T showed,
    and formal species description.
  accessed_at: '2026-12-26T15:47:16Z'
  support: supports
  summary: Jung and colleagues explicitly pair non-haemolysis with gamma haemolysis.
    The authors give the type strain as WiKim39 with the two culture collection identifiers
    KCTC 21077 and JCM 31938.
  snapshot_sha256: 16cfa7c4d72bef29896f627f73f5d2026aae0d58b7c9d6bbaeee39cd49b5ea86
- evidence_id: page
  kind: primary_source
  reference: doi:10.1099/ijsem.0.002327
  locator: https://pmc-oa-opendata.s3.amazonaws.com/PMC5845750.1/PMC5845750.1.pdf
    — Page 2 of Jung et al., printed sentence beginning WiKim39 with superscript T.
  accessed_at: '2026-12-26T15:47:16Z'
  support: supports
  summary: The printed character is a Greek gamma. The extracted PDF text renders
    it as a Latin g. The quotation uses the article XML, which agrees with the printed
    symbol. This is a second format of the same study.
  snapshot_sha256: 26c64b13f6c23e3f22b3afcab2b338b01ea31d9ac1833d2744fed1e34008392d
- evidence_id: taxon
  kind: database
  reference: source:uniprot-taxonomy:1847728-json
  locator: https://rest.uniprot.org/taxonomy/1847728.json — UniProt taxonomy entry
    1847728, scientific name, species rank, status and other names.
  accessed_at: '2026-12-26T15:47:16Z'
  support: supports
  summary: The species is Companilactobacillus allii. The entry includes Lactobacillus
    allii, strain WiKim39 and both collection identifiers. The example is limited
    to the observed type strain.
  snapshot_sha256: 2421c22f7c997a29ed76719708d13d2c3865dbda26bcac8fc2263644c994b792
- evidence_id: earlier
  kind: search
  reference: DOI:10.14202/vetworld.2025.3622-3630
  locator: Local catalog and archived source text
  accessed_at: '2026-12-26T15:45:25Z'
  support: unknown
  summary: No copy of the Petjul article was identified in the checked material. The
    earlier quotation was preserved with a qualification about the limits of the attribution.
    Neither edge relies on this quotation.
  snapshot_sha256: 5bc9a52d28490706334a0424b22b7b12304f5ba4ba71e550e8c88d84cd358214
  search_scope: Checked the exact DOI in the local catalog. Searched text including
    ignored files by publication identifier, author and terms for the phenotype in
    4,966 local source files and 1,464 additional catalog objects. The search excluded
    unavailable or unsupported objects. Short text layers and images can omit information.
    No OCR or remote resolution.
assessments:
- assessment_id: class
  area: identity
  topic: Which definition and parent apply?
  outcome: supported
  summary: The label and definition match METPO:1005027. The direct parent in METPO
    describes the ability to lyse red cells. TraitMech uses phenotype as a broader
    parent while a neutral grouping remains under review. Neither hierarchy determines
    the result for an individual strain.
  target_ids:
  - METPO:1005027
  evidence_ids:
  - metpo
- assessment_id: reading
  area: evidence
  topic: What supports the first relationship?
  outcome: supported
  summary: Section 2.9 of Lee et al. maps the absence of a visible halo to the gamma
    category. Section 3.5 reports that category for NK41 and NK46. The caption identifies
    panel 4a as the relevant comparison.
  target_ids:
  - METPO:1005027
  evidence_ids:
  - lee
- assessment_id: meaning
  area: evidence
  topic: What does gamma mean here?
  outcome: supported
  summary: The species description pairs non-haemolysis and gamma haemolysis. The
    PDF text layer contains a Latin g. The printed page and XML both have the Greek
    gamma. The two copies count as a single study.
  target_ids:
  - METPO:1005027
  evidence_ids:
  - jung
  - page
- assessment_id: identity
  area: scope
  topic: Does the strain match the species example?
  outcome: supported
  summary: WiKim39 is the type strain described as Lactobacillus allii. Both KCTC
    21077 and JCM 31938 appear in the description and in the archived registry under
    Companilactobacillus allii. The observation is restricted to the named strain.
  target_ids:
  - METPO:1005027
  evidence_ids:
  - jung
  - taxon
- assessment_id: classification
  area: graph
  topic: Which relationships are evidenced?
  outcome: supported
  summary: The first edge records a scoring rule. The second gives the interpretation
    of the category. The graph is explicitly nonmechanistic. The two studies do not
    establish a common biological cause for the negative findings. The open discussion
    links to the observation.
  target_ids:
  - METPO:1005027
  evidence_ids:
  - lee
  - jung
  - metpo
- assessment_id: limits
  area: scope
  topic: Does the result support a general safety conclusion?
  outcome: unknown
  summary: The conclusion about pathogenicity in the earlier excerpt exceeds what
    a single negative observation establishes. Independent evidence would be needed
    to assess it. The earlier source text was outside this check.
  target_ids:
  - METPO:1005027
  evidence_ids:
  - earlier
  - lee
findings: []
actions: []
links:
- research/non_hemolytic-observation-sources-2026-12-26.json
- research/non_hemolytic-observation-research-2026-12-26.md
- history/records/non_hemolytic/2026-12-26T154717Z-codex-44b6f2.yaml
- research/beta_glucosidase_activity-causal-sources-2026-12-13.json
- research/leucine_arylamidase_activity-causal-sources-2026-12-13.json
limitations:
- This graph classifies an observation. No inference about gene content, biological
  cause, pathogenicity, other strains or behaviour under other conditions follows
  from it.
- The Lee comparison was checked in the article XML including the figure caption.
  The figure itself was outside this check. The Jung report does not establish that
  the two groups used identical methods.
- The previous Petjul excerpt remains historical evidence. Its source could not be
  rechecked in the available local material. Neither edge relies on it. The taxon
  check used an archived registry entry. The ontology hierarchy question remains open.
tags:
- microbiology
- classification
- phenotype
```
