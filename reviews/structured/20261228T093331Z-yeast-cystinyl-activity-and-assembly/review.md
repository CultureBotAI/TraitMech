# Can the size of the active yeast enzyme identify it as Ape1?

- Review: 20261228T093331Z-yeast-cystinyl-activity-and-assembly
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T09:18:47Z
- Finished UTC: 2026-12-28T09:33:31Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors estimate 52 kDa for the active yscXVI preparation. Mature Ape1 is annotated as an assembly of twelve chains, each about 50 kDa. The mass of a single chain cannot identify the activity peak. The yeast mechanism remains a proposal with five edges and no verified protein example.

## Scope And Provenance

Examine enzyme identity, apparent mass, reporter hydrolysis and metal dependence in the yeast example. Check the bacterial accession separately.

Selection: A reported mass near the mass of a single Ape1 chain makes it important to separate the subunit from the active complex.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 49fa77224c833515b3d23947262cb12791b41d58.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000147 | data/traits/physiology/cystine_arylamidase_activity.yaml | maintained | cystine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000147 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000147 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000147 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000147 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000147 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000147 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000147 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000147 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000147 | Only the cystine mechanism discussion changed among 1,111 rows. |
| validate history | passed | True | traitmech:000147 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000147 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000147 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000147 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000147 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000147 | All 418 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000147 | All 2,068 history links passed. |
| strict recheck | passed | True | traitmech:000147 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000147 | All 1,001 examples passed structural checks. The separate taxonomy check resolved their identifiers. |
| candidate | passed | True | traitmech:000147 | The writer accepted the updated record. Deleting a subject, citation, or node label and using an invalid graph scope each failed validation on a trial copy. |
| source check | passed | True | traitmech:000147 | All 20 record excerpts matched after normalization. The three edited items and the five proposed edges also matched their source fields verbatim. |
| rendered | passed | True | traitmech:000147 | Only the target record changed in the trait export. The open discussion gained two citations. No proposed graph appeared in the rendered page. |
| taxonomy | passed | True | traitmech:000147 | All 1,001 identifiers resolved. The same 88 label differences occurred on other records in both versions. |
| qc | passed | True | traitmech:000147 | Offline QC passed with two ENIGMA license warnings. |
| committed inputs | passed | True | traitmech:000147 | All 150 inputs matched the local source commit. |
| Two previously failing priority assertions | failed | False | traitmech:000147 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | traitmech:000147 | The priority scores, rows and dashboard were unchanged. The record still needs a graph. |
| trial | passed | True | traitmech:000147 | The populated trial required its own discussion anchor. Structure, anchor, evidence and predicate checks passed after that adjustment. The coverage audit detected the expected gap NO_PROTEIN_EXAMPLE. The record retains its original empty-section anchor. |
| comparison | passed | True | traitmech:000147 | At three image thresholds the horizontal locations of the absorbance and activity maxima agree to within one pixel in the same rendering. The authors give the apparent mass in section 3.1. |
| identity | passed | True | traitmech:000147 | The local scan of 609 native JSON objects found 1,595 distinct protein accessions. Its matches were the known P14904 and Q75V72 entries. Neither cites PMID 8482390. |

## Scientific And Domain Assessments

### Which mass describes the active preparation?

quantity: supported. Targets: traitmech:000147.

The estimate of 52 kDa comes from gel filtration. The 45 kDa protein band was measured separately. The two maxima in Figure 3 lie just to the left of the 45 kDa calibration arrow. The text and figure differ by 1 kDa for the larger standard. The peak lies within the same interval in both readings.

### Does the mass support an Ape1 assignment?

identity: supported. Targets: traitmech:000147.

The size of one mature Ape1 chain is close to the gel filtration estimate. The database describes the mature enzyme as a twelve-chain complex. Comparing a subunit with an active preparation cannot establish identity. The apparent mass alone cannot rule out every form of Ape1 either.

### Which step is supported by the metal comparison?

evidence: supported. Targets: traitmech:000147.

Chelation strongly suppresses activity and the signal recovers after dialysis and metal addition. The measurements support a role for metal ions. They cannot specify which ion is native. Table III and Table IV use different references for 100.

### Which edges can be retained for future review?

graph: supported. Targets: traitmech:000147.

The preparation has the activity, metal contributes to it, the reporter supplies the substrate and 4-nitroaniline is released. Production of the active enzyme supports the phenotype in yeast. The five edges remain a proposal pending a verified protein.

### What do the protein entries identify?

grounding: supported. Targets: traitmech:000147.

The yscII comparison does not test yscI. P14904 names yscI in its gene citation. Q75V72 concerns the bacterial enzyme. Neither entry can fill the yeast protein role on this evidence.

### What remains unresolved?

completeness: supported. Targets: traitmech:000147.

The article and its abstract are two representations of one experiment. They give no direct sequence assignment. The graph remains outside the maintained record. The two enzyme proposals have different evidence gaps.

## Findings

### protein-and-reporter-gap: The active yeast preparation lacks a verified protein assignment

major / open / confirmed; issue key: cystine-arylamidase-exact-protein-and-reporter-gap.

The yeast proposal has an observed activity and a chemical readout. There is no verified sequence for the measured preparation. A mass near that of an Ape1 subunit cannot establish an assignment to the active complex. The separate SSAP proposal remains ineligible as well.

## Recommended Actions And Acceptance Checks

### resolve-protein-and-reporter

Require direct evidence linking the assayed yeast enzyme to an eligible sequence before using a protein example. Keep the separate bacterial proposal pending its own evidence.

- Verify an exact assayed protein with an active reviewed reference, a live-verifiable proteome, or the current linked experimental-structure route. Do not substitute an ortholog or predicted model.
- Inspect primary construct and substrate details, distinguish cystine from reduced cysteine, and retain WT versus mutant and assay-pH boundaries.
- Model only supported reporter cleavage and products. Do not infer full bis-amide cleavage, exact API equivalence, diagnostic isolate gene identity or native growth effects without evidence.
- Use the guarded writer, per-record and repository history, maintained product generation and full QC, followed by a new linked scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/cystine_arylamidase_activity.yaml; Evidence item 5, the yeast example and the mechanism discussion | supports | The yeast enzyme hydrolyzes a cystinyl nitroanilide. Sequence assignment is explicitly unresolved. |
| paper | DOI:10.1016/0014-5793(93)81566-i; Pages 191 and 192, sections 2.1, 2.2 and 2.7 | supports | The preparation is from FABYSD-17C. The authors follow release of 4-nitroaniline. The largest calibration protein is listed at 67 kDa. |
| activity | DOI:10.1016/0014-5793(93)81566-i; Section 3.1 and Figure 3 on pages 192 and 193 | supports | The authors report a single 45 kDa band under denaturing conditions. They give an apparent mass of 52 kDa for the gel filtration peak with activity. The larger calibration arrow reads 68 kDa. |
| tables | DOI:10.1016/0014-5793(93)81566-i; Page 194, Tables III and IV and sections 3.3 to 3.6 | supports | The chelation reading is 4 with untreated activity at 100. Three different cations allow recovery. In the substrate comparison the cystinyl reporter sets the scale. Activity persists in the strain lacking yscII. |
| abstract | PMID:8482390; Abstract text for the same article | supports | The abstract identifies yscXVI, the species, the cystinyl reporter and the effect of chelation. The detailed readings and residual signal come from the paper. |
| assembly | UniProtKB:P14904; Entry 219, sequence 2, subunit and processing annotations | supports | The entry describes a mature chain of about 50 kDa in an assembly of twelve chains. The assigned strain is S288C. The gene citation names yscI. |
| accessions | UniProtKB:Q75V72; Entry 46, sequence 1, references and protein existence | context_only | The TH-2 strain comment belongs to the sequence paper. The unreviewed entry lacks both a proteome and an experimental structure link. It is a different enzyme source. |
| prior | reviews/structured/20261227T223219Z-cystinyl-first-cleavage/review.yaml; SSAP and the first cleavage of the reporter | supports | The earlier proposal had a sequence candidate but lacked an eligible reference. Its reagent balance cannot supply a yeast protein identity. |
| proposal | research/cystine_arylamidase_activity-yeast-assembly-sources-2026-12-28.json; Research proposal, five edges and isolated graph coverage row | supports | The proposal describes the substrate, activity, metal contribution, amine release and phenotype. Only the protein example is missing from coverage. |
| comparison | research/cystine_arylamidase_activity-yeast-assembly-research-2026-12-28.md; Activity peak and assembly comparison | supports | The 45 kDa marker in the chromatogram and the 45 kDa band reported for the denaturing gel are separate observations. |

## Limits And Additional Notes

- The enzyme lacks a verified sequence assignment. Assembly and apparent size alone cannot settle its identity.
- A metal requirement in the purified preparation leaves the native metal open. The substrate is distinct from the diagnostic naphthylamide.
- The archived Figure 2 is too dark to independently verify the band. The Figure 3 readings use one published panel. The assignment of twelve subunits comes from the archived UniProt annotation. Its cited primary assembly studies were outside this review.
- The local screen covered existing sources and searchable archive members. Some catalog objects were unavailable locally. The JSON comparison covers uncompressed native entries only. A negative search cannot establish absence from current databases.
- Two optional priority assertions failed on both versions. The local product check skipped 122 entries without adapters. This is a self-review.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T093331Z-yeast-cystinyl-activity-and-assembly
kind: record
repository: CultureBotAI/TraitMech
title: Can the size of the active yeast enzyme identify it as Ape1?
started_at: '2026-12-28T09:18:47Z'
finished_at: '2026-12-28T09:33:31Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator inspected the original paper, checked the activity
    peak in its figure, read the protein annotations and tested the proposal separately
    from the record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The authors estimate 52 kDa for the active yscXVI preparation. Mature Ape1
  is annotated as an assembly of twelve chains, each about 50 kDa. The mass of a single
  chain cannot identify the activity peak. The yeast mechanism remains a proposal
  with five edges and no verified protein example.
scope:
  description: Examine enzyme identity, apparent mass, reporter hydrolysis and metal
    dependence in the yeast example. Check the bacterial accession separately.
  selection: A reported mass near the mass of a single Ape1 chain makes it important
    to separate the subunit from the active complex.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000147
  exclusions:
  - target: Enzyme identity in diagnostic isolates
    reason: The yeast study tests a purified enzyme on a nitroanilide reporter. It
      cannot establish the catalyst in an isolate assayed with a naphthylamide.
source:
  git_revision: 49fa77224c833515b3d23947262cb12791b41d58
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
    role: context
  - path: .claude/skills/add-uniprot-protein-examples/SKILL.md
    sha256: 3a7065276d9573b516a12de9885a3dec1a0af126f3e61bcaf97b86afe17a8bcd
    role: context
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
    sha256: 4d2a36956af9a06eb25445af5be0044e96fd25c8b8971c75806595adba7650c5
    role: context
  - path: app/dashboard/priority.html
    sha256: 83f15102edcff7662df8fd4a9e2c3f466da2d8c1b29842c78c3e93769ee77011
    role: context
  - path: app/dashboard/priority.json
    sha256: 57835c991cbe74ec4c79833c8c470b3ca54202e35ae1367bb9cb5fb693694225
    role: context
  - path: app/discussions/data.js
    sha256: 2b2896d91ca51470956ae15e3363f820f661a742567322410e790b3cbd37474b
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
    sha256: 173472277baf38b8c53da4096eaf6f3b7d3fb664271708d027ae672a19187a96
    role: context
  - path: data/traits/physiology/alanine_arylamidase_activity.yaml
    sha256: ec8cbc50c765f3e6c3cca346040c515b4d614f468b13aef6a128e52a2cf25308
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 230218bb09e717b46085533db5ba892651ba11a6d9975efe0a96b984d8df1ec1
    role: target
  - path: data/traits/physiology/glycine_arylamidase_activity.yaml
    sha256: f258078eeb1470d28e747193748067afe383ae767d0228efb02b36914dc3c9fd
    role: context
  - path: data/traits/physiology/leucine_arylamidase_activity.yaml
    sha256: 4a82f3184d4f7d0ba7963216a0b5dbec7753a9c827686d56f2dac535600ff1f8
    role: context
  - path: data/traits/physiology/pyrrolidonyl_arylamidase_activity.yaml
    sha256: 38e8b96fe5202e27966e7dbc4ace8f710cd1ed06cf7dbab27f064a2f20733f34
    role: context
  - path: data/traits/physiology/valine_arylamidase_activity.yaml
    sha256: 285a67a225912d9e5856a459e1717fad69b104bce2f43e4a6e1c674c43305506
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
  - path: history/records/cystine_arylamidase_activity/2026-09-11T192027Z-codex-d3c55e.yaml
    sha256: 01001bd758dbef51c6afb1c6bfe81c3ca239a1e60c5018251b285c591daa6aba
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-13T095452Z-codex-08e924.yaml
    sha256: dd64b864f85bc94ba76df1415be1c758a28f5748ba1b5c2b029ff09a804f342d
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-26T114146Z-codex-f0c68d.yaml
    sha256: bc26aee15bcdcba8330b76f5b91b2c9d621582c4dcc1f0a936d9b7046b185438
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-26T175944Z-codex-cf76aa.yaml
    sha256: 2792ba80a1f9506058d74df3c8c83bd9ad0e2e3c3189e58a4015d275ddda886f
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-26T213922Z-codex-6bd626.yaml
    sha256: 1b9c3dd81b95b2b9cdbff38a719c4e9d22aad517db0a3aacc71325e0ba95c2bd
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-27T134044Z-codex-ae2917.yaml
    sha256: eb2d89f33aa156a0296c87177f84b844131fc42bb896fb26317f686304a32180
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-27T182744Z-codex-264799.yaml
    sha256: 71331d753cf93e4f494643f387c78b7fdd2453f94725e0dc129143b52d5d544e
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-27T222542Z-codex-bbdba3.yaml
    sha256: dc003e02e73ebca73f6e236061e83abf0365b5bfed77404ea4b9983972dd9515
    role: context
  - path: history/records/cystine_arylamidase_activity/2026-12-28T092623Z-codex-af6d29.yaml
    sha256: fa19de3d164ea4b3ad9c9f98c12fec60acd9512031a89593e903dfbe43f389f3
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
    sha256: f1423cbd8d3ada14ef9a1e32103c8d43a2826fbf2abc2a8b0b3996a1ce87d23a
    role: context
  - path: pages/category/ecology.html
    sha256: a45a462989437af44e051b2c9a1b075c3f2bcf8c175be7ca509b5388bb6c6d33
    role: context
  - path: pages/category/environment.html
    sha256: 5ef48a62317486c0ba343d39586ca5e858e8ebcd1c9f91c164c7f0fb398f1795
    role: context
  - path: pages/category/genomics.html
    sha256: 526f8981164c71ff81364e717cd48f13d484e2d55da12cf4a3dc775d4b20e275
    role: context
  - path: pages/category/metabolism.html
    sha256: a59ec32599b960523fbec362281cb5e56c7149f2e3c3fb4fb9b88b1ef367732f
    role: context
  - path: pages/category/morphology.html
    sha256: 526ca8cfac639847cc47e9602a67ede7130ee3352dbf319700dccb232f32c23e
    role: context
  - path: pages/category/observation.html
    sha256: e0a9220e509aed94090e8d2c28ab2e5572010308e3addca2b0f5c70131449505
    role: context
  - path: pages/category/other.html
    sha256: 47480dc2ff209653e0fec0716eaaf6c9d70e8088b1c6af962bd74de50e02326e
    role: context
  - path: pages/category/physiology.html
    sha256: 41bfdd4b7a504ddc2ca34161b5e5cd07adcbc7d96ba5189215a195e4289e7e5b
    role: context
  - path: pages/category/quantitative_property.html
    sha256: ee2bd3244dc5e1c51af386dd387f3aef6c7c18efbb206ccd376df93ea03d2689
    role: context
  - path: pages/category/upper.html
    sha256: 016ee941ddb69ee9746d90fb7a472de5b7f4a6e899b1aced96a7a2614afe6fff
    role: context
  - path: pages/data/traits.json
    sha256: 3baad3a74105a78aa141afeb61517665418cc7db890491b6bbc651ceb419c990
    role: context
  - path: pages/graph.html
    sha256: e97f85e825118a090963b271941502eafd83bd374e65034cc2fc5faaf7db3077
    role: context
  - path: pages/index.html
    sha256: a4810a585ec12fa9361dc92f332c8a9b58c65069c355258a9eecb226224d9ecd
    role: context
  - path: pages/map.html
    sha256: b1327b01d7266013d52b1b320b0c69600f3719d482e3e258933484682e0afa73
    role: context
  - path: pages/sequence-map.html
    sha256: 7fbdec5c287dd08ed57cdfe5e835954ba39ba921004ba60257e63c1e8db94b9b
    role: context
  - path: pages/traits/physiology/cystine_arylamidase_activity.html
    sha256: b0a6e300905008a4a0683dfc5475890973d0c611078fc97d5ab1e0a072fc37d9
    role: context
  - path: pages/umap.html
    sha256: 986fb26c97d928144c0b7065aa8d4620ef9b1a53c5da5a0901c5aedc5b4fdb89
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 870f0c84faf28e4abbe0af295373dd81f785e7c5723c4cf5ccf5d5ba1a13725f
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: e56a39bf195d4846fe2fce25a8224bf6ec43a5f6d6d5f9b05d730474bb01f6a2
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 91eb059c7e386306310e263aac934a09ae5ae619b86c99c4c1552140ff7a1a65
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 06b01efdfdf4cca17b5e2ee832da1ad5d68495caa9cdaaed9c2f4d76a9ce081b
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/cystine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: 23dab9efe1824181db129651b2d8b39f931326a0eda71e29d78e3120da0909b8
    role: context
  - path: research/cystine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 6773df48b394b28245f93721674ac12f854353ce2d54485aea33b1b3116f707f
    role: context
  - path: research/cystine_arylamidase_activity-first-cleavage-research-2026-12-27.md
    sha256: 294fb47b35a9339f05fc16bd087721bdb06606c8c292ed84cba721fc820a5506
    role: context
  - path: research/cystine_arylamidase_activity-first-cleavage-sources-2026-12-27.json
    sha256: 8a3a9fed4de15173c2180086d3aa40d3cc6a8c1b6124b1d614ef08954d5a8be2
    role: context
  - path: research/cystine_arylamidase_activity-mechanism-followup-2026-12-19.json
    sha256: 157dc3b1464d16acde478ef211cc8fd4e4dd88e18232106e0433d9e150a7cfee
    role: context
  - path: research/cystine_arylamidase_activity-mechanism-followup-2026-12-19.md
    sha256: c6ed05527c0ee355fbcfd6bcd0cc5d575c8c934f55a7806a093c494db735685f
    role: context
  - path: research/cystine_arylamidase_activity-reagent-research-2026-12-26.md
    sha256: 82103102b767d9d380a594d170f54a0ab439c105ba96fe49789e1c8a9efa4663
    role: context
  - path: research/cystine_arylamidase_activity-reagent-sources-2026-12-26.json
    sha256: 826a21391956b82c5b720e657c914dcfd8cbe718db138899e166613c6c3eb20d
    role: context
  - path: research/cystine_arylamidase_activity-reporter-research-2026-12-26.md
    sha256: 3741845c6cbc8157662c08908eee487edfc88970435e29e5ff6760155ea6f111
    role: context
  - path: research/cystine_arylamidase_activity-reporter-sources-2026-12-26.json
    sha256: 3e2d3c65cfae3f9464de13e07dd037fee1d716cc928d39021cee795f2418fce6
    role: context
  - path: research/cystine_arylamidase_activity-source-research-2026-12-27.md
    sha256: 859826ffc757628afb9b74ee5e18e25b1b6f1ca9e5ac083cc9696d49eb4f6579
    role: context
  - path: research/cystine_arylamidase_activity-source-sources-2026-12-27.json
    sha256: 2e4626bccdc3b9c00e8f4bd8069fa0cf44963b85f0f8bacb3947ceb384b0d506
    role: context
  - path: research/cystine_arylamidase_activity-ssap-research-2026-12-27.md
    sha256: 71f454cfe5a1efc745ff5f69039f91e1d55abe7abb1830d92bbb4bea7f85e4f8
    role: context
  - path: research/cystine_arylamidase_activity-ssap-sources-2026-12-27.json
    sha256: f6311be955d9675a3185bc0192f786d03d2c7658934fd2e63e873cbb6f3112c4
    role: context
  - path: research/cystine_arylamidase_activity-yeast-assembly-research-2026-12-28.md
    sha256: eefe5a732e7c8ac97a9544a49c9218346e1d9ad712034fdff6c58d2291d32789
    role: context
  - path: research/cystine_arylamidase_activity-yeast-assembly-sources-2026-12-28.json
    sha256: 5ff59e7ff86307f24863e3c404ab5ecfb8bdb92cd831155f78f24f6402872cfa
    role: context
  - path: research/cystine_arylamidase_activity-yscxvi-research-2026-12-26.md
    sha256: c945b5ac33a2c4c35ce105f33d14671b5c6ae3136c9f19d5385d280a389bc590
    role: context
  - path: research/cystine_arylamidase_activity-yscxvi-sources-2026-12-26.json
    sha256: d33048eafdf46e5980f29f81a399a5c5077b36b6cc62e0f03e7a58ab5f73a754
    role: context
  - path: reviews/structured/20261213T101711Z-cystine-arylamidase-protein-and-reporter-gap/review.yaml
    sha256: e93f41f6bbdc7e0effabded259804dd01ed350f10432c63bd8bc0aa681c3d4fb
    role: context
  - path: reviews/structured/20261226T180509Z-cystine-reagent-evidence/review.yaml
    sha256: ec9dede91909ce1af9a2c4b4b3740ce47a1630c395d9facc930230f3caacd7e8
    role: context
  - path: reviews/structured/20261226T214445Z-yscxvi-activity-and-identity/review.md
    sha256: 8e33b19594c1c02ad9f56d89c0a09ecf3c7503a3bcb88345a0e06e90122b1c56
    role: context
  - path: reviews/structured/20261226T214445Z-yscxvi-activity-and-identity/review.yaml
    sha256: 8a5780249d13cd08e78a028560da22fc714508dd0bac26b0f761308b72a38a5e
    role: context
  - path: reviews/structured/20261227T134725Z-ssap-cystinyl-reporter/review.md
    sha256: bdebb6583b6aa01c6815e862c627f87344103079680167fd1a92c36bdce7e479
    role: context
  - path: reviews/structured/20261227T134725Z-ssap-cystinyl-reporter/review.yaml
    sha256: 612d86009618ca051bc8dac4e99e98f97b28a5425ccf49ed6f5d960632d62157
    role: context
  - path: reviews/structured/20261227T183405Z-ssap-source-taxon/review.md
    sha256: e3cc73617eeb7b5cbc5eab91fb4b00ff980671d65d3ffee26f918849f6e6bd3c
    role: context
  - path: reviews/structured/20261227T183405Z-ssap-source-taxon/review.yaml
    sha256: 43a537edef3c8dbe22b67a397ff558c8cd3d20a7140e0f96e7adce87f10edd6e
    role: context
  - path: reviews/structured/20261227T223219Z-cystinyl-first-cleavage/review.md
    sha256: cc620ac99bae30a6fdc6c82f853f3287e1ff490b4cf3a606ecd5e13efd94e620
    role: context
  - path: reviews/structured/20261227T223219Z-cystinyl-first-cleavage/review.yaml
    sha256: ba17e6d29324430c52585596b733a59bd432de10e53c2adef7cf722acc113d5d
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_cystine_arylamidase_activity_trait.py
    sha256: e14b298a0e556211b04811b1e3b5483c91f10b69ea87e72edbf8882ae9795a39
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
  - path: src/traitmech/validation/protein_example.py
    sha256: 1bd4b37a4148013d4eefb3b6f8534c8b60afae3a7186ed4d987a8e874462751d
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
  - path: tests/test_discussions_deep_links.py
    sha256: 1c472d6f50561f0095d431e2910f92c80711e82c4b1b41c410d3a0b48dba29a6
    role: context
  - path: tests/test_ground_causal_nodes.py
    sha256: ffabd715356cac3873189ab2382678404bcbcb44152b63ad61117c27c4c5d1fd
    role: context
  - path: tests/test_ground_causal_predicates.py
    sha256: 2263b2ac30e309f775341ec0e7c527a4fb61dede0bdf96592aaafdc07f40bb16
    role: context
  - path: tests/test_new_history_record.py
    sha256: 16787978d841ab9f0090082a1c80f3c519da283bcf7d20500fa695b37121dd96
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
  - path: tests/test_trait_priority.py
    sha256: e4012f337e86d8338aadc16b5bad10fb4bea5f7ffe5ee5acd81f7c4747e9e096
    role: context
  - path: tests/test_validate_history_links.py
    sha256: 3292b187a91232f4d79cf96226cbb4851d481e79821270576583950323fd7d63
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
  target_id: traitmech:000147
  path: data/traits/physiology/cystine_arylamidase_activity.yaml
  label: cystine arylamidase activity
  ownership_note: Check the native protein accessions, exact substrate evidence and
    primary cross-references for the two published cystinyl arylamide activities.
    Assess any new support for a graph.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - traitmech:000147
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: Only the cystine mechanism discussion changed among 1,111 rows.
  target_ids:
  - traitmech:000147
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000147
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
  - traitmech:000147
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
  - traitmech:000147
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000147
  command: just validate data/traits/physiology/cystine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000147
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 418 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000147
  command: uv run --offline pytest -q --tb=short tests/test_curation_event.py tests/test_new_history_record.py
    tests/test_validate_history_links.py tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py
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
  summary: All 2,068 history links passed.
  target_ids:
  - traitmech:000147
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000147
  command: just validate-strict data/traits/physiology/cystine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 1,001 examples passed structural checks. The separate taxonomy check
    resolved their identifiers.
  target_ids:
  - traitmech:000147
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The writer accepted the updated record. Deleting a subject, citation, or
    node label and using an invalid graph scope each failed validation on a trial
    copy.
  target_ids:
  - traitmech:000147
  command: Test record and draft separately
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 20 record excerpts matched after normalization. The three edited items
    and the five proposed edges also matched their source fields verbatim.
  target_ids:
  - traitmech:000147
  command: Compare the record and proposal to the archived sources
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only the target record changed in the trait export. The open discussion
    gained two citations. No proposed graph appeared in the rendered page.
  target_ids:
  - traitmech:000147
  command: Check the rendered trait, discussion and corpus export
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 1,001 identifiers resolved. The same 88 label differences occurred
    on other records in both versions.
  target_ids:
  - traitmech:000147
  command: Resolve the examples with the local July 2026 taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Offline QC passed with two ENIGMA license warnings.
  target_ids:
  - traitmech:000147
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 150 inputs matched the local source commit.
  target_ids:
  - traitmech:000147
  command: Compare review inputs with Git objects
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-assertions
  name: Two previously failing priority assertions
  status: failed
  required: false
  summary: Both tests expect zero recommendations to combine records. They fail on
    the source parent and on this revision, with the same 20 recommendations concerning
    salt and pH.
  target_ids:
  - traitmech:000147
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: The priority scores, rows and dashboard were unchanged. The record still
    needs a graph.
  target_ids:
  - traitmech:000147
  command: Compare priority rows and both HTML views with the source data
  exit_code: 0
  expected_exit_code: 0
- check_id: trial
  name: trial
  status: passed
  required: true
  summary: The populated trial required its own discussion anchor. Structure, anchor,
    evidence and predicate checks passed after that adjustment. The coverage audit
    detected the expected gap NO_PROTEIN_EXAMPLE. The record retains its original
    empty-section anchor.
  target_ids:
  - traitmech:000147
  command: Test the research proposal on an isolated copy
  exit_code: 0
  expected_exit_code: 0
- check_id: comparison
  name: comparison
  status: passed
  required: true
  summary: At three image thresholds the horizontal locations of the absorbance and
    activity maxima agree to within one pixel in the same rendering. The authors give
    the apparent mass in section 3.1.
  target_ids:
  - traitmech:000147
  command: Compare Figure 3 with its calibration markers and the text
  exit_code: 0
  expected_exit_code: 0
- check_id: identity
  name: identity
  status: passed
  required: true
  summary: The local scan of 609 native JSON objects found 1,595 distinct protein
    accessions. Its matches were the known P14904 and Q75V72 entries. Neither cites
    PMID 8482390.
  target_ids:
  - traitmech:000147
  command: Compare the archived protein records by accession, citation and sequence
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/cystine_arylamidase_activity.yaml
  locator: Evidence item 5, the yeast example and the mechanism discussion
  accessed_at: '2026-12-28T09:33:31Z'
  support: supports
  summary: The yeast enzyme hydrolyzes a cystinyl nitroanilide. Sequence assignment
    is explicitly unresolved.
  snapshot_sha256: 230218bb09e717b46085533db5ba892651ba11a6d9975efe0a96b984d8df1ec1
- evidence_id: paper
  kind: primary_source
  reference: DOI:10.1016/0014-5793(93)81566-i
  locator: Pages 191 and 192, sections 2.1, 2.2 and 2.7
  accessed_at: '2026-12-28T09:33:31Z'
  support: supports
  summary: The preparation is from FABYSD-17C. The authors follow release of 4-nitroaniline.
    The largest calibration protein is listed at 67 kDa.
  snapshot_sha256: 630339306fd7c88f5871cd6f3fc45f85e06c62e78200ae9e49227999e4f19b6a
- evidence_id: activity
  kind: primary_source
  reference: DOI:10.1016/0014-5793(93)81566-i
  locator: Section 3.1 and Figure 3 on pages 192 and 193
  accessed_at: '2026-12-28T09:33:31Z'
  support: supports
  summary: The authors report a single 45 kDa band under denaturing conditions. They
    give an apparent mass of 52 kDa for the gel filtration peak with activity. The
    larger calibration arrow reads 68 kDa.
  snapshot_sha256: 630339306fd7c88f5871cd6f3fc45f85e06c62e78200ae9e49227999e4f19b6a
- evidence_id: tables
  kind: primary_source
  reference: DOI:10.1016/0014-5793(93)81566-i
  locator: Page 194, Tables III and IV and sections 3.3 to 3.6
  accessed_at: '2026-12-28T09:33:31Z'
  support: supports
  summary: The chelation reading is 4 with untreated activity at 100. Three different
    cations allow recovery. In the substrate comparison the cystinyl reporter sets
    the scale. Activity persists in the strain lacking yscII.
  snapshot_sha256: 630339306fd7c88f5871cd6f3fc45f85e06c62e78200ae9e49227999e4f19b6a
- evidence_id: abstract
  kind: database
  reference: PMID:8482390
  locator: Abstract text for the same article
  accessed_at: '2026-12-28T09:33:31Z'
  support: supports
  summary: The abstract identifies yscXVI, the species, the cystinyl reporter and
    the effect of chelation. The detailed readings and residual signal come from the
    paper.
  snapshot_sha256: 3398c50a3a4d8ba573a0516d1380044f0ec9cafcf77d19916b27e95c4a0a0214
- evidence_id: assembly
  kind: database
  reference: UniProtKB:P14904
  locator: Entry 219, sequence 2, subunit and processing annotations
  accessed_at: '2026-12-28T09:33:31Z'
  support: supports
  summary: The entry describes a mature chain of about 50 kDa in an assembly of twelve
    chains. The assigned strain is S288C. The gene citation names yscI.
  snapshot_sha256: 0e77b8b47e9089614096bba4e959c57828aed6ab7fca3c0821d8679aa67efe90
- evidence_id: accessions
  kind: database
  reference: UniProtKB:Q75V72
  locator: Entry 46, sequence 1, references and protein existence
  accessed_at: '2026-12-28T09:33:31Z'
  support: context_only
  summary: The TH-2 strain comment belongs to the sequence paper. The unreviewed entry
    lacks both a proteome and an experimental structure link. It is a different enzyme
    source.
  snapshot_sha256: d10182920200ab09800f7ccc80f7dff6056e8eef198ff508d5e729d7fa46bc6b
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T223219Z-cystinyl-first-cleavage/review.yaml
  locator: SSAP and the first cleavage of the reporter
  accessed_at: '2026-12-28T09:33:31Z'
  support: supports
  summary: The earlier proposal had a sequence candidate but lacked an eligible reference.
    Its reagent balance cannot supply a yeast protein identity.
  snapshot_sha256: ba17e6d29324430c52585596b733a59bd432de10e53c2adef7cf722acc113d5d
- evidence_id: proposal
  kind: record_content
  reference: research/cystine_arylamidase_activity-yeast-assembly-sources-2026-12-28.json
  locator: Research proposal, five edges and isolated graph coverage row
  accessed_at: '2026-12-28T09:33:31Z'
  support: supports
  summary: The proposal describes the substrate, activity, metal contribution, amine
    release and phenotype. Only the protein example is missing from coverage.
  snapshot_sha256: 5ff59e7ff86307f24863e3c404ab5ecfb8bdb92cd831155f78f24f6402872cfa
- evidence_id: comparison
  kind: record_content
  reference: research/cystine_arylamidase_activity-yeast-assembly-research-2026-12-28.md
  locator: Activity peak and assembly comparison
  accessed_at: '2026-12-28T09:33:31Z'
  support: supports
  summary: The 45 kDa marker in the chromatogram and the 45 kDa band reported for
    the denaturing gel are separate observations.
  snapshot_sha256: eefe5a732e7c8ac97a9544a49c9218346e1d9ad712034fdff6c58d2291d32789
assessments:
- assessment_id: size
  area: quantity
  topic: Which mass describes the active preparation?
  outcome: supported
  summary: The estimate of 52 kDa comes from gel filtration. The 45 kDa protein band
    was measured separately. The two maxima in Figure 3 lie just to the left of the
    45 kDa calibration arrow. The text and figure differ by 1 kDa for the larger standard.
    The peak lies within the same interval in both readings.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - paper
  - activity
  - comparison
- assessment_id: sequence
  area: identity
  topic: Does the mass support an Ape1 assignment?
  outcome: supported
  summary: The size of one mature Ape1 chain is close to the gel filtration estimate.
    The database describes the mature enzyme as a twelve-chain complex. Comparing
    a subunit with an active preparation cannot establish identity. The apparent mass
    alone cannot rule out every form of Ape1 either.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - assembly
  - activity
  - record
- assessment_id: metal
  area: evidence
  topic: Which step is supported by the metal comparison?
  outcome: supported
  summary: Chelation strongly suppresses activity and the signal recovers after dialysis
    and metal addition. The measurements support a role for metal ions. They cannot
    specify which ion is native. Table III and Table IV use different references for
    100.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - tables
  - abstract
- assessment_id: anchors
  area: graph
  topic: Which edges can be retained for future review?
  outcome: supported
  summary: The preparation has the activity, metal contributes to it, the reporter
    supplies the substrate and 4-nitroaniline is released. Production of the active
    enzyme supports the phenotype in yeast. The five edges remain a proposal pending
    a verified protein.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - proposal
  - paper
  - tables
  - record
- assessment_id: assignment
  area: grounding
  topic: What do the protein entries identify?
  outcome: supported
  summary: The yscII comparison does not test yscI. P14904 names yscI in its gene
    citation. Q75V72 concerns the bacterial enzyme. Neither entry can fill the yeast
    protein role on this evidence.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - tables
  - assembly
  - accessions
  - prior
- assessment_id: coverage
  area: completeness
  topic: What remains unresolved?
  outcome: supported
  summary: The article and its abstract are two representations of one experiment.
    They give no direct sequence assignment. The graph remains outside the maintained
    record. The two enzyme proposals have different evidence gaps.
  target_ids:
  - traitmech:000147
  evidence_ids:
  - paper
  - abstract
  - proposal
  - prior
findings:
- finding_id: protein-and-reporter-gap
  issue_key: cystine-arylamidase-exact-protein-and-reporter-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The active yeast preparation lacks a verified protein assignment
  description: The yeast proposal has an observed activity and a chemical readout.
    There is no verified sequence for the measured preparation. A mass near that of
    an Ape1 subunit cannot establish an assignment to the active complex. The separate
    SSAP proposal remains ineligible as well.
  target_ids:
  - traitmech:000147
  field_paths:
  - causal_graphs
  - discussions#cystine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - paper
  - activity
  - assembly
  - proposal
  - accessions
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: resolve-protein-and-reporter
  description: Require direct evidence linking the assayed yeast enzyme to an eligible
    sequence before using a protein example. Keep the separate bacterial proposal
    pending its own evidence.
  finding_ids:
  - protein-and-reporter-gap
  target_ids:
  - traitmech:000147
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/cystine_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify an exact assayed protein with an active reviewed reference, a live-verifiable
    proteome, or the current linked experimental-structure route. Do not substitute
    an ortholog or predicted model.
  - Inspect primary construct and substrate details, distinguish cystine from reduced
    cysteine, and retain WT versus mutant and assay-pH boundaries.
  - Model only supported reporter cleavage and products. Do not infer full bis-amide
    cleavage, exact API equivalence, diagnostic isolate gene identity or native growth
    effects without evidence.
  - Use the guarded writer, per-record and repository history, maintained product
    generation and full QC, followed by a new linked scientific review.
links:
- research/cystine_arylamidase_activity-yeast-assembly-sources-2026-12-28.json
- research/cystine_arylamidase_activity-yeast-assembly-research-2026-12-28.md
- history/records/cystine_arylamidase_activity/2026-12-28T092623Z-codex-af6d29.yaml
- research/cystine_arylamidase_activity-yscxvi-sources-2026-12-26.json
- research/cystine_arylamidase_activity-ssap-sources-2026-12-27.json
- reviews/structured/20261227T223219Z-cystinyl-first-cleavage/review.yaml
limitations:
- The enzyme lacks a verified sequence assignment. Assembly and apparent size alone
  cannot settle its identity.
- A metal requirement in the purified preparation leaves the native metal open. The
  substrate is distinct from the diagnostic naphthylamide.
- The archived Figure 2 is too dark to independently verify the band. The Figure 3
  readings use one published panel. The assignment of twelve subunits comes from the
  archived UniProt annotation. Its cited primary assembly studies were outside this
  review.
- The local screen covered existing sources and searchable archive members. Some catalog
  objects were unavailable locally. The JSON comparison covers uncompressed native
  entries only. A negative search cannot establish absence from current databases.
- Two optional priority assertions failed on both versions. The local product check
  skipped 122 entries without adapters. This is a self-review.
tags:
- microbiology
- arylamidase
- yeast
```
