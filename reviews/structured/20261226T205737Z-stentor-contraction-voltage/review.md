# What happens when a tap fails to trigger contraction in Stentor?

- Review: 20261226T205737Z-stentor-contraction-voltage
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T20:49:20Z
- Finished UTC: 2026-12-26T20:57:37Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Fewer mechanically evoked action potentials account for the immediate decline in contractions in Stentor coeruleus. The induction of reduced firing and the molecular mechanism remain open. The separate electrical test supports preserved contractility, with a discrepancy in the supplementary figure references.

## Scope And Provenance

Check the physical edge, the species example, all thirteen excerpts and the boundary between expression and acquisition of habituation.

Selection: A prior assessment left the role of the receptor potential open. The action potential provides a separate, immediate explanation for the decline in contractions.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 7a79f6bb23ea2ebe96b0a856b16894e244357047.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000714 | data/traits/physiology/behavioral_habituation.yaml | maintained | behavioral habituation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000714 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000714 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000714 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000714 | The incremental audit reused the checked inventory. The new physical graph introduces no protein or accession. |
| ground nodes | passed | True | traitmech:000714 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000714 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000714 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000714 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000714 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000714 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000714 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000714 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000714 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000714 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000714 | The dashboard reflects the new curation timestamp and 965 records with graphs. |
| focused tests | passed | True | traitmech:000714 | All 364 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000714 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000714 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000714 | The structural canonical example audit passed with live resolution disabled. The local taxonomy comparison is recorded separately. |
| discussion and provenance tests | passed | True | traitmech:000714 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000714 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The trait definition and hierarchy are unchanged. The updated Stentor example cites the paired electrical and behavioral recordings. |
| source check | passed | True | traitmech:000714 | Verified the two Wood abstracts, extracted text and Figure 1 caption, both later Stentor articles, the species identity and the existing behavioral excerpts. Checked the difference between the supplementary references S1D and S2D. |
| product comparison | passed | True | traitmech:000714 | The rendered nodes, driver, edge and evidence match the source. Each graph report contains its expected changes, with one local electrical state label left without a more specific ontology identifier. The discussion index reflects the open question. |
| qc | passed | True | traitmech:000714 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000714 | The 125 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000714 | The retained species label matches the NCBI Taxonomy ontology from 12 July 2026. All 950 example IDs resolved. The same 91 label warnings occur on other records before and after this change. |
| Corpus priority tests | failed | False | traitmech:000714 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000714 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Only the habituation record changed priority, moving from graph construction to further development. |

## Scientific And Domain Assessments

### What counts as behavioral habituation?

identity: supported. Targets: traitmech:000714.

The experience-dependent decline concerns contraction probability. Continued responses to stronger or electrical stimuli argue against general motor fatigue. The parent and proposed identifier remain appropriate for a trait that can involve distinct behaviors.

### What organism supplies the driver evidence?

grounding: supported. Targets: traitmech:000714.

Stentor coeruleus resolves to NCBITaxon:5963. Wood reports the Stella strain in the paired series. Its DOI anchors the canonical example and the first edge. The later culture is separate.

### How does reduced firing affect contraction?

graph: supported. Targets: traitmech:000714.

The state less_frequent_mechanically_evoked_spikes causes the decline in contraction probability represented by behavioral_habituation_trait. Wood identifies the electrical trigger and follows its occurrence with contraction in the same cells. The independent electrical control supports preserved contractility. Together these justify the immediate biolink:causes edge. No molecular cause of the decline in firing is inferred.

### Does this explanation extend to slime moulds?

scope: supported. Targets: traitmech:000714.

The edge applies to the expression of mechanical habituation in Stentor. Slime moulds have separate evidence of altered aversion. The graph makes no claim about those assays.

### What changes the probability of firing?

evidence: unknown. Targets: traitmech:000714.

The reduction in receptor potential is associated with fewer responses. Neither the experiments in chilled cells nor the voltage analysis establishes mediation of the behavioral effect or identifies a unique molecular target.

### Which panel contains the electrical test?

evidence: unknown. Targets: traitmech:000714.

The two supplementary figure references disagree. The interpretation uses the qualitative outcome in the text. No quantitative effect is inferred from a figure that was unavailable for inspection.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/behavioral_habituation.yaml; Definition, examples and behavioral_habituation_stentor_spiking | supports | The physiological trait requires an experience-dependent decline in a behavioral response. The graph explains a decline in mechanically elicited contractions in a ciliate. The independent slime mould example remains separate. |
| prior | reviews/structured/20261226T100550Z-stentor-habituation-recovery/review.yaml; Prior discussion of the role of receptor potentials | context_only | The earlier Stentor review asked whether receptor potentials mediate behavioral decline. This assessment concerns the immediate electrical trigger, leaving that upstream question open. |
| terms | DOI:10.1016/j.nlm.2008.09.012; Rankin et al., section 2 | context_only | The definition distinguishes a behavioral change from simple fatigue. It does not identify the mechanism in a unicellular organism. |
| trigger | DOI:10.1523/JNEUROSCI.08-07-02248.1988; Wood 1988a, PMID 3249222, abstract, opening sentences. Edge 0, evidence 0. | supports | Wood describes action potentials as the trigger for contraction in Stentor coeruleus. The amplitude of those that still occurred remained stable in the initial series. |
| series | DOI:10.1523/JNEUROSCI.08-07-02248.1988; Wood 1988a, Methods, intravacuolar recordings and Figure 1 caption. Edge 0, evidence 1. | supports | Wood recorded electrical activity and behavior in the same five cells. Mechanical stimuli elicited action potentials and contractions progressively less often. The cells responded to an average of four of the last ten stimuli. The author reports a correlation of 0.99 between response probability and receptor potential amplitude. |
| induction | DOI:10.1523/JNEUROSCI.08-07-02248.1988; Wood 1988a, intracellular recordings, Figures 2 and 3 | context_only | Electrical excitation altered later receptor responses in separate recordings. These experiments measure changes in receptor potential or current. A direct test of mediation of the behavioral decrement would need a behavioral outcome. |
| voltage | DOI:10.1523/JNEUROSCI.08-07-02254.1988; Wood 1988b, PMID 3249223, abstract and interpretation | context_only | The dependence of receptor current on voltage provides a proposed explanation of the smaller receptor potential. This companion study does not establish how often contractions are missed as a result. |
| bypass | DOI:10.1016/j.cub.2026.03.080; Rajan et al., Results, Methods on four groups and discussion of contractility. Edge 0, evidence 2. | supports | The electrical test still elicited contraction after mechanical training in drug-treated cells. That result argues against an exhausted contraction apparatus. The Results cite S1D, the discussion S2D. The supplementary panel could not be checked. This was a separate experiment from the paired recordings. |
| strength | DOI:10.1016/j.cub.2025.05.071; Rajan and Marshall, Figure 4F, Figure 4I and Methods | context_only | The response to stronger taps persisted while weaker ones became less effective. The separate recovery comparison follows the group. The model of receptor availability does not measure the number of receptors. |
| slime | DOI:10.1098/rspb.2016.0446; Boisseau et al., pp. 4–5 | context_only | The prior example concerns a slime mould and aversion to repellents. Neither the contraction trigger nor the proposed receptor changes are extended to these observations. |
| taxa | NCBI Taxonomy ontology 2026-07-12; NCBITaxon:5963 and NCBITaxon:5791 | supports | The ciliate resolves to Stentor coeruleus. The cited strain designation comes from Wood. The second example resolves to Badhamia polycephala, with Physarum polycephalum as a related name. |
| archive | Retained worktree sources and local literature catalog; Stentor, electrical recordings, habituation and article identifiers | context_only | The local screening retrieved the previously extracted Wood abstracts and later studies. The electrical control is in the main text of the later article. The screen did not recover a readable copy of the relevant supplementary figure. |

## Limits And Additional Notes

- The electrical trigger accounts for the expression of the decline in contraction probability. The experiments do not establish how the reduced probability of firing is acquired or maintained.
- Wood’s recording series used five cells. The archived PDF text includes captions and extraction artifacts. Original plots and trial records were unavailable.
- The later electrical control concerns a separate culture. The Results cite Figure S1D and the later account cites S2D. This review could verify the textual result only.
- The slime mould assays concern different behaviors and organisms. The text check of those excerpts adds no new evidence for their mechanism.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T205737Z-stentor-contraction-voltage
kind: record
repository: CultureBotAI/TraitMech
title: What happens when a tap fails to trigger contraction in Stentor?
started_at: '2026-12-26T20:49:20Z'
finished_at: '2026-12-26T20:57:37Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator rechecked the paired recordings, statements about
    the trigger and the independent electrical comparison. No independent human sign-off.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Fewer mechanically evoked action potentials account for the immediate decline
  in contractions in Stentor coeruleus. The induction of reduced firing and the molecular
  mechanism remain open. The separate electrical test supports preserved contractility,
  with a discrepancy in the supplementary figure references.
scope:
  description: Check the physical edge, the species example, all thirteen excerpts
    and the boundary between expression and acquisition of habituation.
  selection: A prior assessment left the role of the receptor potential open. The
    action potential provides a separate, immediate explanation for the decline in
    contractions.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000714
  exclusions:
  - target: Molecular cause of reduced firing
    reason: The electrical observations do not isolate a particular molecule.
  - target: Generalization to slime moulds
    reason: The assays measure other behaviors in a different organism.
source:
  git_revision: 7a79f6bb23ea2ebe96b0a856b16894e244357047
  state: git_commit
  inputs:
  - path: .claude/skills/add-trait/SKILL.md
    sha256: a9cb4e5e6180e0cd7c62943174af5eb70d558eaa76901b004ac29ca9389f0d90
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
    sha256: 2dc8eb8ae95d6ddce229a422a4bf9123abbf0c3d82e47abe2324591b186c07b8
    role: context
  - path: app/dashboard/priority.html
    sha256: fc7637d9d8ee062796ddfbb448a1a69caf15cd0815d3db07518e4d4d9cda095f
    role: context
  - path: app/dashboard/priority.json
    sha256: 70db0296951dc5ebc35f244f3bf9532f8d0b5d5395ea583e56c8d6b0ecb6d634
    role: context
  - path: app/discussions/data.js
    sha256: ed2c2c699d7ff0c0a068f2916fdfb1180a0c281165d30888150d12387646c241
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
    sha256: 3c9d276681fc1738534188ab509711ecc80a4e07658093751f99f0afc58bca15
    role: context
  - path: data/traits/physiology/behavioral_habituation.yaml
    sha256: ed54eb800651555f0cfbb52b3b1db188fa6a6fb10cb4f7224e86ec206d0f8b45
    role: target
  - path: data/traits/physiology/cell_body_contraction.yaml
    sha256: c1c20a84087a4a2a011a538a0ff5ba870d4a1db2915420a0c83e5fc7a6cbe4b8
    role: context
  - path: data/traits/physiology/cellular_contraction.yaml
    sha256: f05e6d39f7a8e7cf0922d0065a9ab82c642ad36f6a8f5bd6608a52da103ad289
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
  - path: history/records/behavioral_habituation/2026-10-13T044851Z-codex-a7c22a.yaml
    sha256: 9fbc5acc85558262c7ffa9aaaf68ea8aba4f2f0808682be080dc8fab1c5cc386
    role: context
  - path: history/records/behavioral_habituation/2026-12-16T005411Z-codex-6c22a0.yaml
    sha256: 4c67b13f585117b427bcc4e5f2223826304e40f80242edb68796badde45f09b4
    role: context
  - path: history/records/behavioral_habituation/2026-12-26T100003Z-codex-b49716.yaml
    sha256: 508d28c9534af27aa2a7e8d0ac37c6c59638e274c974bef3c7f64994d299850a
    role: context
  - path: history/records/behavioral_habituation/2026-12-26T183203Z-codex-d4d2c6.yaml
    sha256: 38774d3c805609cc4f56fae8f9a23f6f7334e71855d004f6cf44a35978f87ccc
    role: context
  - path: history/records/behavioral_habituation/2026-12-26T205201Z-codex-f65dae.yaml
    sha256: 9d317c891a521fc76c3f040f79ed26ab5fd02296af9a25c761e81d3d57230230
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
    sha256: 2284670ff9136de294bc6c6a9c6947e56dd057afb98f9b64e3e0104007935bfa
    role: context
  - path: pages/category/ecology.html
    sha256: 2bffc5234044f62990e7d5480a896a7619fbfbf6da4fc21bcfca7677efcd44ae
    role: context
  - path: pages/category/environment.html
    sha256: ccf32a6ceb9657555a961d593ae569456a5c8042f57be895402990b5126a69c8
    role: context
  - path: pages/category/genomics.html
    sha256: 328c10c82d5e1e07a712b9841f9a68cbe466fc14b8b8bb63004562edba0ebdb2
    role: context
  - path: pages/category/metabolism.html
    sha256: 46afa0f9532cf27d216e4cb59d04171001f56866c29b255c7a9fc3430a9aab45
    role: context
  - path: pages/category/morphology.html
    sha256: 24e58423550f2019c8b2d7588b794dfb6eb2dbbfa999d99a1cb3d0292789d6ad
    role: context
  - path: pages/category/observation.html
    sha256: 1c71ca302db29bafde59f412e8ad02deb05415c10cea152d0bdf9d745f441cbf
    role: context
  - path: pages/category/other.html
    sha256: 9ac9aa89af305e6778c18d4b99c33f86e6154a3260d418bf03619a24cb17489f
    role: context
  - path: pages/category/physiology.html
    sha256: e48e334917dcde1a38533e2f6614f0786b478a50fcb4882bf06ca90abd00a292
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 93e52795f67f6982efbc83f2105d0ca8b5858700f96df56dbbc0cb8bd64e292c
    role: context
  - path: pages/category/upper.html
    sha256: b9f5590077e70ff7e437118eeb488051c83ee797dc58b397730eb5c6840947d9
    role: context
  - path: pages/data/traits.json
    sha256: dbadf88555e69f4cd9855f948cd3df1f1f9438bea4fcb25c21435e81c69e1480
    role: context
  - path: pages/graph.html
    sha256: 6403cb77ee506893df8cf41f3f094895ace9b9aa6d98fec8e7b18d29c4898b81
    role: context
  - path: pages/index.html
    sha256: 9cfc441265c0f7fe50f1c3844de01d4f37217daaed00ba783d2f60eec36cc042
    role: context
  - path: pages/map.html
    sha256: 18eff7eb2b54b2d4bf795c827eafc716001e1530e742ce2c05441a9a5d66b9e6
    role: context
  - path: pages/sequence-map.html
    sha256: c6f6090e5dffac406063f75e1923a27e4b017e644728aa3aeb15eb2b5ef79c7f
    role: context
  - path: pages/traits/physiology/behavioral_habituation.html
    sha256: 0df580daf0691f42f060e82e806e6704407729bcdcc79a7116ce0196728b1571
    role: context
  - path: pages/umap.html
    sha256: ca170e321db0187e671a316e8a587cb4ecfe5d0554dfadabea41ec0928ac4e06
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6aaa4935c6db749e20709fe4f50b0b0178d18312bd20906d6e921277c29aa197
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 8bfdf51a1cbf4a74735c1b406beab94aba6dc639ac9b7ccfbb01e33b570b29c9
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e0cfce9659f64a2a0eb3e3c77b55f9d442c9fde2bf778d089134c96408c3733f
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 9bd2ebfc7042dcd0a8db1f038fb1b6d046775861f8a093804c96713b4aff5d45
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: ec26c3c3c32a3b004a52235547066e8815e2d5748645458ad6920e579b0ec672
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: f6e9ef97e15bc02ee789abe0e5ccfd4397a684a400382bb769211d940725e23d
    role: context
  - path: research/behavioral_habituation-causal-research-2026-12-15.md
    sha256: c01ee2fe0c677bb80969e6f8a6dd8db2645937fc5a921e4ab1b2bf3e40bf0e44
    role: context
  - path: research/behavioral_habituation-causal-sources-2026-12-15.json
    sha256: 6ec51a08ed772f2cac1bf478359099091b5eded6123519c1476fbe9eadedb6bf
    role: context
  - path: research/behavioral_habituation-example-research-2026-12-26.md
    sha256: c3719ba8c9d630c1fbfb4cbc91c78dcb2491168e7a02a13b72e5508de0867837
    role: context
  - path: research/behavioral_habituation-example-sources-2026-12-26.json
    sha256: 2d0461b3bfcfe8c65a3bc271d9feda9a69fecafad420bd0de0c5e14e8deedb14
    role: context
  - path: research/behavioral_habituation-mechanism-followup-2026-12-18.json
    sha256: 14b7707fd767c5b265adffbfd1a72f5c262281729b075e92b9882ee298b66e0f
    role: context
  - path: research/behavioral_habituation-mechanism-followup-2026-12-18.md
    sha256: cbb933982e8ea30f3a46d087c5177c23b7f87f82611b4aeedb6c65fae9c5f615
    role: context
  - path: research/behavioral_habituation-mechanism-followup-2026-12-19.json
    sha256: 10092448a50178e9be5f809b41ca86110a6fbc75af268d89eb2f49af3cd0d42d
    role: context
  - path: research/behavioral_habituation-mechanism-followup-2026-12-19.md
    sha256: 24230ba25a4bfbf9426ccfc5ab7baa8417726b28fc5e4d1b7aee6a10b0a50c40
    role: context
  - path: research/behavioral_habituation-slime-research-2026-12-26.md
    sha256: 52c86429becfafedf8f40fa6a9b00e4586df2fa2f25eefadf9531888a109c630
    role: context
  - path: research/behavioral_habituation-slime-sources-2026-12-26.json
    sha256: a7059b0d9ba51438e147aea61f348525265af08da610dc84f16969b56cd6f9e7
    role: context
  - path: research/behavioral_habituation-voltage-research-2026-12-26.md
    sha256: 9d81a02f8d70fd5d69ce7210e50c788b54ecc02894715cb9fc0bc640829e61b5
    role: context
  - path: research/behavioral_habituation-voltage-sources-2026-12-26.json
    sha256: 3f93fc3582b59344bb174a4e9a962cd8c3b6d0ab8454103edf50e205e02928b1
    role: context
  - path: research/cell_body_contraction-causal-sources-2026-12-15.json
    sha256: e375577b7437ab965b53228b590e56a8ab5459accac7d5ec2aa3c4c639bf0581
    role: context
  - path: research/cellular_contraction-causal-research-2026-12-26.md
    sha256: 5b09b8ae16455b3629b5f9f865d4f00eece1d1815d2155e1f4f5a215e08b1875
    role: context
  - path: research/traits/physiology/behavioral_habituation-source-verification.json
    sha256: 5749d4d2e44321b842d568bcfcba14a560881a840e8d88f5fbd2f263d2b438f0
    role: context
  - path: reviews/structured/20261216T014646Z-behavioral-habituation-physiology-and-molecular-gap/review.md
    sha256: a8074b3b707ceac8443e9405c22d248ee98e07440b5ff847f53a20d0cda2f3a5
    role: context
  - path: reviews/structured/20261216T014646Z-behavioral-habituation-physiology-and-molecular-gap/review.yaml
    sha256: 7c827c99e4778b44c6e84ba40a46b620e0584da965fc6ce3000961ed2234718c
    role: context
  - path: reviews/structured/20261226T100550Z-stentor-habituation-recovery/review.md
    sha256: a169d6fd65bc4e025ffed6844e945784fd8fb4aa51ab64218937433fb711db0d
    role: context
  - path: reviews/structured/20261226T100550Z-stentor-habituation-recovery/review.yaml
    sha256: 708431e063d448ad9b40a051756e85e72647aeef32b5dca17c0edf864917fccd
    role: context
  - path: reviews/structured/20261226T183731Z-slime-mould-habituation/review.md
    sha256: 0a17b69db86c7df930c8c3a2b261bc41e3acd2995962c52bdb21b0f81e3af298
    role: context
  - path: reviews/structured/20261226T183731Z-slime-mould-habituation/review.yaml
    sha256: 4bf85a4337706db507467c78eda12086bbcc358f16ecf8b1f5aef407af350281
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_behavioral_habituation_trait.py
    sha256: d10694ecc93aa91cf26c8e082573e67b28d0d8cb111b0deae762684da8d4b43a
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
  - path: scripts/audit_proposals.py
    sha256: a10d982d50e8989dd25d09706a90d4fb39bcdcff772a83e364b2698de7ca2b70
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
  - path: tests/test_add_behavioral_habituation_trait.py
    sha256: 96a88e1b7625fb9de122755692f7990d4d06664d78e8953fab320da3d0259f89
    role: context
  - path: tests/test_audit_canonical_examples.py
    sha256: d703003e9ef34510c8bffeff477c0748008b5251011bafd0277bfcd259763a03
    role: context
  - path: tests/test_audit_causal_graphs.py
    sha256: 47e2bedf143938c8643ca97d20ce435c1f1dcf6bc522903ed5241fabfad6019e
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
  - path: tests/test_trait_priority.py
    sha256: e4012f337e86d8338aadc16b5bad10fb4bea5f7ffe5ee5acd81f7c4747e9e096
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
  path: data/traits/physiology/behavioral_habituation.yaml
  target_id: traitmech:000714
  label: behavioral habituation
  ownership_note: Evaluate the physical link between electrical excitation and the
    decline in mechanically elicited contractions in Stentor coeruleus. Distinguish
    induction from expression and test the limits of the electrical bypass evidence.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The new physical graph
    introduces no protein or accession.
  target_ids:
  - traitmech:000714
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000714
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
  - traitmech:000714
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
  - traitmech:000714
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 965 records with
    graphs.
  target_ids:
  - traitmech:000714
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 364 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000714
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_behavioral_habituation_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000714
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000714
  command: just validate-strict data/traits/physiology/behavioral_habituation.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The local taxonomy comparison is recorded separately.
  target_ids:
  - traitmech:000714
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
  - traitmech:000714
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The trait
    definition and hierarchy are unchanged. The updated Stentor example cites the
    paired electrical and behavioral recordings.
  target_ids:
  - traitmech:000714
  command: .venv/bin/python .temp/causal-20261210/habituation-voltage-m5-v1715/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified the two Wood abstracts, extracted text and Figure 1 caption, both
    later Stentor articles, the species identity and the existing behavioral excerpts.
    Checked the difference between the supplementary references S1D and S2D.
  target_ids:
  - traitmech:000714
  command: .venv/bin/python .temp/causal-20261210/habituation-voltage-m5-v1715/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered nodes, driver, edge and evidence match the source. Each graph
    report contains its expected changes, with one local electrical state label left
    without a more specific ontology identifier. The discussion index reflects the
    open question.
  target_ids:
  - traitmech:000714
  command: .venv/bin/python .temp/causal-20261210/habituation-voltage-m5-v1715/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000714
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 125 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000714
  command: .venv/bin/python .temp/causal-20261210/habituation-voltage-m5-v1715/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: The retained species label matches the NCBI Taxonomy ontology from 12 July
    2026. All 950 example IDs resolved. The same 91 label warnings occur on other
    records before and after this change.
  target_ids:
  - traitmech:000714
  command: .venv/bin/python .temp/causal-20261210/habituation-voltage-m5-v1715/resolve.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: priority-suite
  name: Corpus priority tests
  status: failed
  required: false
  summary: 39 tests passed. The two failed assertions expect zero recommendations
    to combine records and a message to that effect. Both fail on the preceding revision
    as well.
  target_ids:
  - traitmech:000714
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Only the habituation record changed priority, moving from
    graph construction to further development.
  target_ids:
  - traitmech:000714
  command: .venv/bin/python .temp/causal-20261210/habituation-voltage-m5-v1715/priority_comparison.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/behavioral_habituation.yaml
  locator: Definition, examples and behavioral_habituation_stentor_spiking
  accessed_at: '2026-12-26T20:57:37Z'
  support: supports
  summary: The physiological trait requires an experience-dependent decline in a behavioral
    response. The graph explains a decline in mechanically elicited contractions in
    a ciliate. The independent slime mould example remains separate.
  snapshot_sha256: ed54eb800651555f0cfbb52b3b1db188fa6a6fb10cb4f7224e86ec206d0f8b45
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T100550Z-stentor-habituation-recovery/review.yaml
  locator: Prior discussion of the role of receptor potentials
  accessed_at: '2026-12-26T20:57:37Z'
  support: context_only
  summary: The earlier Stentor review asked whether receptor potentials mediate behavioral
    decline. This assessment concerns the immediate electrical trigger, leaving that
    upstream question open.
  snapshot_sha256: 708431e063d448ad9b40a051756e85e72647aeef32b5dca17c0edf864917fccd
- evidence_id: terms
  kind: authority
  reference: DOI:10.1016/j.nlm.2008.09.012
  locator: Rankin et al., section 2
  accessed_at: '2026-12-26T20:57:37Z'
  support: context_only
  summary: The definition distinguishes a behavioral change from simple fatigue. It
    does not identify the mechanism in a unicellular organism.
  snapshot_sha256: f71d50f0ab7b6129d875be73b69fc7e6dce881e9a41f00e799f4a576f66f0224
- evidence_id: trigger
  kind: primary_source
  reference: DOI:10.1523/JNEUROSCI.08-07-02248.1988
  locator: Wood 1988a, PMID 3249222, abstract, opening sentences. Edge 0, evidence
    0.
  accessed_at: '2026-12-26T20:57:37Z'
  support: supports
  summary: Wood describes action potentials as the trigger for contraction in Stentor
    coeruleus. The amplitude of those that still occurred remained stable in the initial
    series.
  snapshot_sha256: db0894d64f0bd8d3c90bd696190124fc1ae6bd524a0eb94883d6c7c8ad8cdeb9
- evidence_id: series
  kind: primary_source
  reference: DOI:10.1523/JNEUROSCI.08-07-02248.1988
  locator: Wood 1988a, Methods, intravacuolar recordings and Figure 1 caption. Edge
    0, evidence 1.
  accessed_at: '2026-12-26T20:57:37Z'
  support: supports
  summary: Wood recorded electrical activity and behavior in the same five cells.
    Mechanical stimuli elicited action potentials and contractions progressively less
    often. The cells responded to an average of four of the last ten stimuli. The
    author reports a correlation of 0.99 between response probability and receptor
    potential amplitude.
  snapshot_sha256: e3d2bc51051e57a6b9843c10e9a4027105cec56e08a82a826ead2f40837bc111
- evidence_id: induction
  kind: primary_source
  reference: DOI:10.1523/JNEUROSCI.08-07-02248.1988
  locator: Wood 1988a, intracellular recordings, Figures 2 and 3
  accessed_at: '2026-12-26T20:57:37Z'
  support: context_only
  summary: Electrical excitation altered later receptor responses in separate recordings.
    These experiments measure changes in receptor potential or current. A direct test
    of mediation of the behavioral decrement would need a behavioral outcome.
  snapshot_sha256: e3d2bc51051e57a6b9843c10e9a4027105cec56e08a82a826ead2f40837bc111
- evidence_id: voltage
  kind: primary_source
  reference: DOI:10.1523/JNEUROSCI.08-07-02254.1988
  locator: Wood 1988b, PMID 3249223, abstract and interpretation
  accessed_at: '2026-12-26T20:57:37Z'
  support: context_only
  summary: The dependence of receptor current on voltage provides a proposed explanation
    of the smaller receptor potential. This companion study does not establish how
    often contractions are missed as a result.
  snapshot_sha256: 396de14a2586ff78b989272f64440c43eec2fb70ef52093232ad50746b66aea4
- evidence_id: bypass
  kind: primary_source
  reference: DOI:10.1016/j.cub.2026.03.080
  locator: Rajan et al., Results, Methods on four groups and discussion of contractility.
    Edge 0, evidence 2.
  accessed_at: '2026-12-26T20:57:37Z'
  support: supports
  summary: The electrical test still elicited contraction after mechanical training
    in drug-treated cells. That result argues against an exhausted contraction apparatus.
    The Results cite S1D, the discussion S2D. The supplementary panel could not be
    checked. This was a separate experiment from the paired recordings.
  snapshot_sha256: 6c4ed35344664a0ce7891db16fc33792a16ea79c2c002336321fe11c6a7a4c60
- evidence_id: strength
  kind: primary_source
  reference: DOI:10.1016/j.cub.2025.05.071
  locator: Rajan and Marshall, Figure 4F, Figure 4I and Methods
  accessed_at: '2026-12-26T20:57:37Z'
  support: context_only
  summary: The response to stronger taps persisted while weaker ones became less effective.
    The separate recovery comparison follows the group. The model of receptor availability
    does not measure the number of receptors.
  snapshot_sha256: 46e22b6de6f2d04cd4ec4fd9078b1de7a9e45157b5a15ae13c8820519b3cb11b
- evidence_id: slime
  kind: primary_source
  reference: DOI:10.1098/rspb.2016.0446
  locator: Boisseau et al., pp. 4–5
  accessed_at: '2026-12-26T20:57:37Z'
  support: context_only
  summary: The prior example concerns a slime mould and aversion to repellents. Neither
    the contraction trigger nor the proposed receptor changes are extended to these
    observations.
  snapshot_sha256: f55fba2887435eaf344a06cf5e26f57ae96f23884f955fef73590b7fd311eadb
- evidence_id: taxa
  kind: authority
  reference: NCBI Taxonomy ontology 2026-07-12
  locator: NCBITaxon:5963 and NCBITaxon:5791
  accessed_at: '2026-12-26T20:57:37Z'
  support: supports
  summary: The ciliate resolves to Stentor coeruleus. The cited strain designation
    comes from Wood. The second example resolves to Badhamia polycephala, with Physarum
    polycephalum as a related name.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: archive
  kind: search
  reference: Retained worktree sources and local literature catalog
  locator: Stentor, electrical recordings, habituation and article identifiers
  accessed_at: '2026-12-26T20:57:37Z'
  support: context_only
  summary: The local screening retrieved the previously extracted Wood abstracts and
    later studies. The electrical control is in the main text of the later article.
    The screen did not recover a readable copy of the relevant supplementary figure.
  snapshot_sha256: 87927d5f3f9e9c01b8a6074219225ed578d6c4fad66e8de71c6f4b1d8758b97d
  search_scope: Screened 4,966 worktree text extractions including ignored files and
    1,486 additional local library objects. Text layers only. Excludes uncached and
    unsupported objects. Separate retained primary text includes Wood captions without
    images.
assessments:
- assessment_id: identity
  area: identity
  topic: What counts as behavioral habituation?
  outcome: supported
  summary: The experience-dependent decline concerns contraction probability. Continued
    responses to stronger or electrical stimuli argue against general motor fatigue.
    The parent and proposed identifier remain appropriate for a trait that can involve
    distinct behaviors.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - record
  - terms
  - strength
  - bypass
- assessment_id: grounding
  area: grounding
  topic: What organism supplies the driver evidence?
  outcome: supported
  summary: Stentor coeruleus resolves to NCBITaxon:5963. Wood reports the Stella strain
    in the paired series. Its DOI anchors the canonical example and the first edge.
    The later culture is separate.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - taxa
  - series
  - strength
- assessment_id: driver
  area: graph
  topic: How does reduced firing affect contraction?
  outcome: supported
  summary: The state less_frequent_mechanically_evoked_spikes causes the decline in
    contraction probability represented by behavioral_habituation_trait. Wood identifies
    the electrical trigger and follows its occurrence with contraction in the same
    cells. The independent electrical control supports preserved contractility. Together
    these justify the immediate biolink:causes edge. No molecular cause of the decline
    in firing is inferred.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - record
  - trigger
  - series
  - bypass
- assessment_id: scope
  area: scope
  topic: Does this explanation extend to slime moulds?
  outcome: supported
  summary: The edge applies to the expression of mechanical habituation in Stentor.
    Slime moulds have separate evidence of altered aversion. The graph makes no claim
    about those assays.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - record
  - slime
- assessment_id: feedback
  area: evidence
  topic: What changes the probability of firing?
  outcome: unknown
  summary: The reduction in receptor potential is associated with fewer responses.
    Neither the experiments in chilled cells nor the voltage analysis establishes
    mediation of the behavioral effect or identifies a unique molecular target.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - prior
  - induction
  - voltage
  - series
- assessment_id: supplement
  area: evidence
  topic: Which panel contains the electrical test?
  outcome: unknown
  summary: The two supplementary figure references disagree. The interpretation uses
    the qualitative outcome in the text. No quantitative effect is inferred from a
    figure that was unavailable for inspection.
  target_ids:
  - traitmech:000714
  evidence_ids:
  - bypass
  - archive
findings: []
actions: []
links:
- research/behavioral_habituation-voltage-sources-2026-12-26.json
- research/behavioral_habituation-voltage-research-2026-12-26.md
- history/records/behavioral_habituation/2026-12-26T205201Z-codex-f65dae.yaml
- reviews/structured/20261226T100550Z-stentor-habituation-recovery/review.yaml
- research/behavioral_habituation-slime-sources-2026-12-26.json
- reviews/structured/20261226T183731Z-slime-mould-habituation/review.yaml
limitations:
- The electrical trigger accounts for the expression of the decline in contraction
  probability. The experiments do not establish how the reduced probability of firing
  is acquired or maintained.
- Wood’s recording series used five cells. The archived PDF text includes captions
  and extraction artifacts. Original plots and trial records were unavailable.
- The later electrical control concerns a separate culture. The Results cite Figure
  S1D and the later account cites S2D. This review could verify the textual result
  only.
- The slime mould assays concern different behaviors and organisms. The text check
  of those excerpts adds no new evidence for their mechanism.
tags:
- microbiology
- ciliates
- physical-mechanism
- behavioral-habituation
```
