# Where a fungal branch begins when the growing tip is blocked

- Review: 20261228T091536Z-fungal-branch-at-a-dead-end
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T09:02:18Z
- Finished UTC: 2026-12-28T09:15:36Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Richter et al. describe a hypha of Rhizophagus irregularis branching just behind a trapped tip. Their account supports a physical response to a blocked path. The position and extension of that new tip establish lateral branching. The observation leaves the molecular trigger and the formation of a specialized absorbing structure open.

## Scope And Provenance

Review the two examples, eleven nodes and nine edges for branched shape. Check the physical event against the article and the bacterial graph against its earlier evidence and review.

Selection: The same article appears in work on branched absorbing structures. The position and number of branches determine which phenotype the observation supports.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 385efaa3c7408b2b1e82604b63cd2a36855264bd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000687 | data/traits/morphology/branched_shaped.yaml | maintained | branched shaped |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000687 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000687 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000687 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000687 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000687 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000687 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000687 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000687 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000687 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | METPO:1000687 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000687 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000687 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000687 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000687 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000687 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000687 | The discussions were unchanged. |
| validate history | passed | True | METPO:1000687 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000687 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000687 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000687 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000687 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000687 | All 438 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000687 | All 2,067 history links passed. |
| strict recheck | passed | True | METPO:1000687 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000687 | All 1,001 examples passed structural checks. The separate taxonomy check resolved their identifiers. |
| candidate | passed | True | METPO:1000687 | The writer accepted the two graphs. Validation rejected a missing driver, a trait used as the driver, a missing fungal example, a predicate mismatch, incomplete evidence, a protein node and a missing causal edge. |
| source check | passed | True | METPO:1000687 | Five new excerpts matched their individual HTML passages. The older excerpts matched the publication text, ontology label or parent definition after normalization. |
| rendered | passed | True | METPO:1000687 | The three nodes, two edges, driver label and five citations appear in the second graph. The first graph is unchanged. Only this record changed in the export. |
| taxonomy | passed | True | METPO:1000687 | All 1,001 identifiers resolved. Both labels match here. The same 88 label differences elsewhere predate the edit. |
| qc | passed | True | METPO:1000687 | Offline QC passed with two ENIGMA license warnings. |
| committed inputs | passed | True | METPO:1000687 | All 255 inputs matched the local source commit. |
| Two previously failing priority assertions | failed | False | METPO:1000687 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | METPO:1000687 | Only the node, edge and example counts for branched shape changed in the priority table. The recommended action, score and rendered priority page were unchanged. |
| coverage | passed | True | METPO:1000687 | The Streptomyces graph retains one matching protein example. The fungal graph has one connected component and passes the physical mechanism checks. Each example has a citation. |

## Scientific And Domain Assessments

### Which observation establishes a branch?

identity: supported. Targets: METPO:1000687.

The first tip bends and stops. A second tip then extends from the side toward another corner. The second axis meets the definition of branched shape. Bending the original filament alone would leave a single axis.

### What supports the causal edge?

graph: supported. Targets: METPO:1000687.

Hyphal growth brings the tip into contact with the wall. The authors explicitly attribute branching in a new direction to an impassable route. The causal edge is limited to this blocked path. It makes no claim about every encounter with a surface.

### What do the times and counts measure?

quantity: supported. Targets: METPO:1000687.

Time zero in Figure 6 is germination. The interval of hours concerns two later branches outside the obstacle. Figure 7 counts retractions. Neither passage gives a latency or incidence for the first lateral branch.

### Does cytoplasmic withdrawal explain the response?

scope: supported. Targets: METPO:1000687.

The sequence places withdrawal and return before branching. It leaves the trigger unknown. No edge attributes the response to withdrawal or to a fungal protein. The bacterial graph separately retains the DivIVA example UniProtKB:Q9S2X4 and the distinction between a focus and an extending branch.

### Does the encounter establish a branched absorbing structure?

scope: supported. Targets: METPO:1000687.

One lateral outgrowth, two later external branches and a later bifurcation do not demonstrate an organized cluster of repeated, progressively finer forks. The narrower trait remains unresolved.

### How specific are the identifiers?

grounding: supported. Targets: METPO:1000687.

GO:0030448 covers hyphal growth. PATO:0001961 describes contact. The driver description specifies the dead end and arrest of forward growth. NCBITaxon:588596 identifies the species. The note retains MUCL 41833 as the isolate.

### How many independent observations support this event?

provenance: supported. Targets: METPO:1000687.

The Results, caption and Discussion describe one example in one article. The comparison with other fungi clarifies branch position. The archived versions and five passages can be checked individually.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/morphology/branched_shaped.yaml; Definition, canonical examples and the two graph descriptions | supports | A lateral extension defines the phenotype. Streptomyces coelicolor and Rhizophagus irregularis each supply an example in a different biological context. |
| prior | reviews/structured/20261218T134045Z-origin-of-a-lateral-branch/review.yaml; Streptomyces coelicolor and the origin of a lateral branch | supports | The earlier review distinguishes a prospective site marked by DivIVA from a branch that actually extends. |
| bacterium | research/branched_shaped-causal-sources-2026-12-18.json; Source list for the first graph | supports | The archived Streptomyces sources concern polarity and extension from a lateral site. The protein example belongs to the bacterium. |
| species | DOI:10.1039/d3lc00859b; Methods, list of isolates and Figure 6 caption | supports | The experiment identifies R. irregularis MUCL 41833. The time series in the caption follows an individual hypha. |
| position | DOI:10.1039/d3lc00859b; Results, hyphal behaviour at physical obstacles, first paragraph and Figure 6 caption | supports | The tip stops in a corner. After withdrawal and return of cytoplasm, a new branch grows from behind that tip toward the opposite corner. |
| direction | DOI:10.1039/d3lc00859b; Discussion, dynamic hyphal reactions to obstacles | supports | Richter et al. distinguish following an edge from branching when further progress is blocked. They leave the signal for cytoplasmic movement unresolved. |
| denominator | DOI:10.1039/d3lc00859b; Figure 7 caption and Results on retraction | context_only | Two events at obstacles and seven in open space concern reversible withdrawal of cytoplasm. These observations cannot give a branching rate. |
| contrast | DOI:10.3390/biomimetics10050287; Section 3.3.3 on branching in other fungi | context_only | The authors distinguish lateral growth after a collision from splitting of the apex in other fungi. The comparison supplies no replicate for MUCL 41833. |
| shape | data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml; Definition of branched absorbing structures | context_only | Groups of progressively finer, dichotomously branched hyphae are required. A side branch alone is insufficient. |
| locators | research/branched_shaped-obstacle-sources-2026-12-28.json; Article locators, ontology checks and five evidence occurrences | supports | The manifest identifies the saved versions, individual paragraphs and mappings for growth, contact and the fungal taxon. |
| display | pages/traits/morphology/branched_shaped.html; Second graph and evidence for both edges | supports | The page gives the contact driver, its context and the observed branch position. The DivIVA example remains on the first graph. |
| history | history/records/branched_shaped/2026-12-28T090721Z-codex-90956b.yaml; Record change and scope | supports | The new history entry records the target and the addition of fungal branching to the existing record. |

## Limits And Additional Notes

- This is a self-review. The archived HTML includes text and captions. Figure images and movies were unavailable for independent visual checks.
- One encounter supports the physical response. The signalling pathway and the frequency of branching remain unknown.
- Two optional priority assertions also fail on the parent corpus. Both expect zero grouping recommendations. The separate taxonomy comparison found 88 pre-existing label differences elsewhere.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T091536Z-fungal-branch-at-a-dead-end
kind: record
repository: CultureBotAI/TraitMech
title: Where a fungal branch begins when the growing tip is blocked
started_at: '2026-12-28T09:02:18Z'
finished_at: '2026-12-28T09:15:36Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the archived passages with both graphs
    and checked the record, reports and rendered evidence against the local commit.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Richter et al. describe a hypha of Rhizophagus irregularis branching just
  behind a trapped tip. Their account supports a physical response to a blocked path.
  The position and extension of that new tip establish lateral branching. The observation
  leaves the molecular trigger and the formation of a specialized absorbing structure
  open.
scope:
  description: Review the two examples, eleven nodes and nine edges for branched shape.
    Check the physical event against the article and the bacterial graph against its
    earlier evidence and review.
  selection: The same article appears in work on branched absorbing structures. The
    position and number of branches determine which phenotype the observation supports.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000687
  exclusions:
  - target: traitmech:000665
    reason: The narrower class supplies a definition for comparison. This review concerns
      METPO:1000687 alone.
source:
  git_revision: 385efaa3c7408b2b1e82604b63cd2a36855264bd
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
  - path: app/dashboard/priority.html
    sha256: 83f15102edcff7662df8fd4a9e2c3f466da2d8c1b29842c78c3e93769ee77011
    role: context
  - path: app/dashboard/priority.json
    sha256: 57835c991cbe74ec4c79833c8c470b3ca54202e35ae1367bb9cb5fb693694225
    role: context
  - path: app/discussions/data.js
    sha256: c036be13110cac10ac34255610c2a7a0b97af3615e4a9bea499d7d9d7136e301
    role: context
  - path: conf/evidence_snippet_baseline.tsv
    sha256: be3cec885419103ebd08e607c51edb7d32401bd46b35160f7285df615e482862
    role: context
  - path: conf/qc_config.yaml
    sha256: 8f2f493ffbe785a39077840a84180cea63ebafd4f0873226ae710f68ab142e43
    role: context
  - path: dashboard/index.html
    sha256: 6091986fc5b3c9d484fff20364bfd9fdb5bacef0ac32564d2185b081266137dc
    role: context
  - path: data/raw/metpo.owl
    sha256: 8b6f8fe0510a698579e532658c8ace05da2550093365df9ca83feb0741778415
    role: context
  - path: data/traits/morphology/bacillus_shaped.yaml
    sha256: d7df1bcb6ed0d0e7003b9f7281b590001f2df73dea53230abf6476c5a68e0868
    role: context
  - path: data/traits/morphology/branched_shaped.yaml
    sha256: 287e77c821bfa5d3f6266a3a25bed306eef9b4e58e19d79b78545cb9797c64f0
    role: target
  - path: data/traits/morphology/cell_shape.yaml
    sha256: 114d69bcf7fae118acbf3693c1c7111bf775c0d5108f9edb78d16ae06d241b22
    role: context
  - path: data/traits/morphology/cell_width.yaml
    sha256: 30bb84e32d1125e6e797c80d661c5b4cd559443ace64af3838bd60b9c50e83d2
    role: context
  - path: data/traits/morphology/crescent_shaped.yaml
    sha256: 35e0fe4fbed38e7711ded3c3d7aed5fefbdbfe369824777f70a684c08b82d084
    role: context
  - path: data/traits/morphology/curved_shaped.yaml
    sha256: cc61e57190259f4d7211ed13ee4dd8feae178af3d474c7c3e108b433f5703c0e
    role: context
  - path: data/traits/morphology/filament_shaped.yaml
    sha256: 16c398203b83135f7d7857960290e5688f9b53d753c69d7f2e0638d77468925c
    role: context
  - path: data/traits/morphology/fungal_auxiliary_cell_formation.yaml
    sha256: e8b21e8933ef5c09cdad899e2773b9496b73f5619b5e846d0cacc212aebcfc2c
    role: context
  - path: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
    sha256: 52bb3397383fcf5a99b8944b147f6e46bc74ee2b69954349e465bac7388adcd0
    role: context
  - path: data/traits/morphology/mycelial_growth.yaml
    sha256: 541aa739f6c217ec385d8b5689e4d6431aebec21f555859c2a11b24994f1e797
    role: context
  - path: data/traits/morphology/rod_shaped.yaml
    sha256: 4980dd983ae38e9630caef91da4d5cea72143c76bd3c50579ca825b4607ab261
    role: context
  - path: data/traits/morphology/vibrio_shaped.yaml
    sha256: 639c0e2485b81957cb2cba8ff5f3a5b975b6a77ccf777c2209dedb0b33dd96e1
    role: context
  - path: data/traits/physiology/negative_autotropism.yaml
    sha256: 9dff0b3df22b542099448b0fdb2678c4e7a9f63239b308bf40f396ba3fea1240
    role: context
  - path: data/traits/physiology/rapid_axopodial_contraction.yaml
    sha256: 14d3c98515af0e9a2d30468db06ca669269b6d21aa2fe8f1ca4d8f1faeb6f57e
    role: context
  - path: data/traits/physiology/thigmotropism.yaml
    sha256: 1261439153ebe2926becb5fa3da6e7ee1d657d0952fdc8b49409226b69ec661e
    role: context
  - path: docs/CURATION_PLAYBOOK.md
    sha256: 735e9b810471da9f7d8364e35ffe1e741edb3421480dac01727db6ea5aa65da9
    role: context
  - path: docs/GROUNDING_POLICY.md
    sha256: bda710341ef52a3c3c9a6f43233cd4b34d05a746aad1807696396e519f7dd225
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
  - path: history/infrastructure/backfill_canonical_examples_444/2026-12-17T152248Z-codex-e9681c.yaml
    sha256: 3daa007b02022839b79d04a6e38ed78bda839e6c6d71b4ac2756c723b602bf6b
    role: context
  - path: history/records/branched_shaped/2026-12-18T125419Z-codex-409c42.yaml
    sha256: ed7d5fde70c490aee9177224e7f04198ff0b081c0f9e44ddec264f69147b6667
    role: context
  - path: history/records/branched_shaped/2026-12-28T090721Z-codex-90956b.yaml
    sha256: 1eaa48a3a1439f7016864f5b662f3c3de1c82cd945fa789bd3b7b52b91e16403
    role: context
  - path: history/records/filament_shaped/2026-09-15T062301Z-codex-0958c4.yaml
    sha256: 8aef423c3ca72f6214ee025f1c80273dc77b092eef5b070c502157113e770683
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
    sha256: e1444943a90de6ce6f928aa5e760025fc23297758ea27c5a0761d4fb365384c6
    role: context
  - path: pages/category/ecology.html
    sha256: c3f5f24d20c4ea9ba0da0470e3de93de52a005ce7ed27678142df0a4ef91f593
    role: context
  - path: pages/category/environment.html
    sha256: 8a8bc7c6d921c1dccd8a9335dc5017e6653a6508caaacf031bed22ed61a7eb1c
    role: context
  - path: pages/category/genomics.html
    sha256: c201c9c538c72f421ff88ac99eedf2bf0bd4e802a1e6a660d8c112cfc93c2ef6
    role: context
  - path: pages/category/metabolism.html
    sha256: 73506f7aa1b33d6643d1dc205c61155942f3f117a5f9229a1bdb2d1537583912
    role: context
  - path: pages/category/morphology.html
    sha256: ebebe65d6aa3f99ac17087cab5d2652415c0f48da345e6e20063109b43b39190
    role: context
  - path: pages/category/observation.html
    sha256: 419a2d58202022cd7eb374537e8e583d69b52497a69cfe63361104e91aa9adfc
    role: context
  - path: pages/category/other.html
    sha256: 2782af19bfa6f2dc652e5bf36f4ed6e7c9d59b103d2481291747bfacb001a6ea
    role: context
  - path: pages/category/physiology.html
    sha256: deb1d994d6ea5d2734c296081d9e1346cb426416c201ef2d1543868f5b2ab1d2
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 44f0005b704c147e1a3bb5396285ffc2d45d40e7d8f97869b48f228cc50bf8d3
    role: context
  - path: pages/category/upper.html
    sha256: 71e207381ee1a9087011a9168eb37ddf899f087153512d9f08f1d6a25814af1b
    role: context
  - path: pages/data/traits.json
    sha256: 71895f2684ef82fbb41642227db02750eed3631ecef5076ad342df42c23ecafe
    role: context
  - path: pages/graph.html
    sha256: a7ee1ec0c9148aa1b63de5bc873c4403e65fcc4e46eb913b8b3b73ab7a9c1cb5
    role: context
  - path: pages/index.html
    sha256: 398de12f2973f6394595ee1c5d5f2fea3fa9d7b53d6e420ca3b642e7a16b8f31
    role: context
  - path: pages/map.html
    sha256: 5b4ace0d5b75f796682fc262622ebee6a9b3b46095c7c1df7fb0c3b06847fc6f
    role: context
  - path: pages/sequence-map.html
    sha256: 3519bb2b6038d89e177cf42381cee624569f4e4f8797e488dc0e2dc416757af2
    role: context
  - path: pages/traits/morphology/branched_shaped.html
    sha256: 622c00d9429ffb4007775c572a3b8aad6ba4a68ffcfcae2e01fbfff02b8ae448
    role: context
  - path: pages/umap.html
    sha256: ff830d018caf6f38bc84281f4df873836108dcdd17ebd1eff76f008f02c4b721
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: c7226030256ea03b916e772260cbbc9bf11e937b2bbe9b504799d0f7380e7d4f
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
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 91eb059c7e386306310e263aac934a09ae5ae619b86c99c4c1552140ff7a1a65
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 846cb385e30985b15aabf677479ea42df3857973a03d11ae6a64ab07b73aba59
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 59ba8e288ada26ad52e48331f1568c1dc2cfd9a0f13a983570141c3805d7841f
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 06b01efdfdf4cca17b5e2ee832da1ad5d68495caa9cdaaed9c2f4d76a9ce081b
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/acetoclastic-causal-sources-2026-12-11.json
    sha256: 8220ef045331be213be8033f30bd9971715136694a6f9be3758130a0f86a5a5a
    role: context
  - path: research/bacterial-polar-flagellar-ejection-causal-sources-2026-12-15.json
    sha256: 6a04d693baebbf84d22085f4959638860006075aba0087c358225a6678f26fc8
    role: context
  - path: research/branched_shaped-causal-research-2026-12-18.md
    sha256: 9e60daa72100a303db8b619cfa6c9333355774380e53a4a496e34b7d062e6026
    role: context
  - path: research/branched_shaped-causal-sources-2026-12-18.json
    sha256: e8bf6c3f2fe9b3101bf84f38242d6cf72b84144abbcd6c4836eb12724d823ac6
    role: context
  - path: research/branched_shaped-obstacle-research-2026-12-28.md
    sha256: 7258ec7e7286da28b6b2b8268b607cc2abfb383fa56bcf84d9baa6268e242cd6
    role: context
  - path: research/branched_shaped-obstacle-sources-2026-12-28.json
    sha256: ecc21ef3a556b9f03ac585970a67a6b8dbd9e6ca210ab560ffdf903e0bef07d4
    role: context
  - path: research/cell_width-causal-research-2026-12-17.md
    sha256: 47f3c4c6456de5f0847b66d239ab90deb78c4491962df01292e824fa182b54c9
    role: context
  - path: research/cell_width-causal-sources-2026-12-17.json
    sha256: f12f9cd796107307e40a4924fffba54670bc6d07a3b9df50edaeab0d3e097614
    role: context
  - path: research/crescent_shaped-causal-research-2026-12-17.md
    sha256: 3b682f01e45a7fbfe9703f9792e5af476d8cca829d4f10f77b0704d4c3a19029
    role: context
  - path: research/crescent_shaped-causal-sources-2026-12-17.json
    sha256: 6a456c12e71d3f631726a3b5e3fb2d35d54311b9f9899eb929e6b7b96e47edca
    role: context
  - path: research/egg-parasitism-causal-research-2026-12-11.md
    sha256: 36f6cf5b0b2e914e518e1a11103ffea78949dba9fb5ffd2e00ec5b709834d50d
    role: context
  - path: research/fungal_auxiliary_cell_formation-evidence-research-2026-12-26.md
    sha256: 56f055702693316ffb28911f2f27c1873e78898f17248571b814181965f356b1
    role: context
  - path: research/fungal_auxiliary_cell_formation-evidence-sources-2026-12-26.json
    sha256: 5cfcb30c473c0870819f7ca2a55dd9bb24e14195186620957eaeb96fceae5882
    role: context
  - path: research/fungal_auxiliary_cell_formation-mechanism-assessment-2026-12-17.json
    sha256: 01d19af9ecc6a8e41e3bc3c4a4b1087a37e7d71b751aaea8bc5ad653b96baf96
    role: context
  - path: research/fungal_auxiliary_cell_formation-mechanism-assessment-2026-12-17.md
    sha256: 36ee3bae7c728666ff69fc1c2726be5d915d1f854272636f31ef333934aa1c6e
    role: context
  - path: research/fungal_auxiliary_cell_formation-media-research-2026-12-26.md
    sha256: a35073fb2c35baf3d5de85ee862b47e9cfde457f66e427e65078e5efd98557ae
    role: context
  - path: research/fungal_auxiliary_cell_formation-media-sources-2026-12-26.json
    sha256: 49229cc143d659002289c062c9f78ebdc786de37f1390de2083e807574100e96
    role: context
  - path: research/fungal_auxiliary_cell_formation-swelling-research-2026-12-27.md
    sha256: 77b61dbf2677edf73b918058050ca08ce1922c97d912a7796ab97302c2e26c1d
    role: context
  - path: research/fungal_auxiliary_cell_formation-swelling-sources-2026-12-27.json
    sha256: d5d0b253e5a79fa2af8a5d4bade3d0a11d2a2933bb06a22ea9acc095ceef031e
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-branching-research-2026-12-26.md
    sha256: a4ff4fa068c037982d64e0652d3dd5957b5171581cf5b3eb13fe4eefcacc8ff9
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-branching-sources-2026-12-26.json
    sha256: fe6f7236078e2b89a04aa1682017d377400a3689ad527823cce91e4fc53177dd
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-causal-research-2026-12-14.md
    sha256: 945857273a448c13d0f3bf9ec66a1dc9ca7001756c9294df15a1394c704c754c
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-causal-sources-2026-12-14.json
    sha256: 0f8f90aa14dfa2812c57fe775e4d6047e758f0885dbd0fc4f32e6a1b66bbab3a
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-comparisons-research-2026-12-27.md
    sha256: 7cdba71254f167f8e067a9324f6b9226bbc16c5af4a6ceb05875a831e35b00a3
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-comparisons-sources-2026-12-27.json
    sha256: fd3d358cbb759bce9f2eb7f1b413cf900a7177f74b3fa54313b016400795e076
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-measurements-research-2026-12-27.md
    sha256: 769c6fb0aba65e93e0abecab5b4cce58808ef9e08e2315f0be4ac306f32e1c9a
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-measurements-sources-2026-12-27.json
    sha256: ed217330e54e6a96fcc898094d96b9ea00880bcacc90ef84326df76d573e79cc
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-mechanism-followup-2026-12-18.json
    sha256: df21366a0b3eb16759c50b094c71b1dbe485ebc8625025c39314a64095386124
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-mechanism-followup-2026-12-18.md
    sha256: 5966f6164f0fe8f9a0b287af214b4fabeabc51751001e5171f279181dc93bec7
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-sites-research-2026-12-27.md
    sha256: 109705488f3bbe3cbdf0ceb047af3ef5de3289529bc2f8ff15e2788ea1083626
    role: context
  - path: research/fungal_branched_absorbing_structure_formation-sites-sources-2026-12-27.json
    sha256: 988966d3eb57efe129856b7a2a3cd6689683941ebab427c64a86a96deaa9c81b
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.json
    sha256: a11f4cc03078d3a76302844e22e9943c8bbbac0f60d2c83efa61a19483af6703
    role: context
  - path: research/fungal_mycelial_cord_formation-mechanism-assessment-2026-12-17.md
    sha256: c1919bdc99c87c8d5a4a5bfa2a5270cc328568164a4fba543157d4a377716dc5
    role: context
  - path: research/fungal_nematode_endoparasitism-causal-research-2026-12-13.md
    sha256: 871e66d90add767b2eb1ae7d476f636700c9c8ba8c0f671e9e0541319c5ca410
    role: context
  - path: research/fungal_nematode_endoparasitism-causal-sources-2026-12-13.json
    sha256: 450e9d6e4b7c4fbfeb514f13715213f4bbb9ed688da23baee46abaa3b564917b
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.json
    sha256: f1335b59ed7981f34a7d40595d10a4e0721513a04ead09f99e906553ab0405f3
    role: context
  - path: research/fungal_rhizomorph_formation-mechanism-assessment-2026-12-17.md
    sha256: a9d4c60f99914fe7bac88c845c456b9c56d339ec87dc9bff8c4a292a2641c672
    role: context
  - path: research/fungal_sclerotium_formation-causal-sources-2026-12-14.json
    sha256: aaee6e7b85b0fad970730e845726ccf9bfa9c1c708f336cabdd112cdd6d06c1a
    role: context
  - path: research/negative_autotropism-causal-research-2026-12-15.md
    sha256: e424f380fa5bb1f43901da94a82ceee6a31ff67fddbed8242ef1b5c3078c8d12
    role: context
  - path: research/negative_autotropism-causal-sources-2026-12-15.json
    sha256: 32cd1aa02eac15ca9953081433efdca7f2804aa174eecb6445dfeb7c7e0263ea
    role: context
  - path: research/ph_tropism-causal-sources-2026-12-15.json
    sha256: 4af9655c7f4794c2ec528d1c7dbb8fb8fcd4de75512a54b316c69c3d8509a1bc
    role: context
  - path: research/prosthecate-causal-curation-2026-12-10.md
    sha256: b1a18404590058570493a674d0efbb62858ea1dcd030ca7d9ea15caed2203f71
    role: context
  - path: research/prosthecate-causal-sources-2026-12-10.json
    sha256: 6f29692da11fb686d95415c01bdef1304639fc63a739ecd7d8081d0af273c22c
    role: context
  - path: research/tailed_shaped-causal-sources-2026-12-17.json
    sha256: f267deedd5940d58bda942b1836a8b96888a047d738dd1f267b70ad264023092
    role: context
  - path: research/traits/morphology/bacillus_shaped-deep-research-falcon.md
    sha256: e7a4371ceabec3eeb2babadac5bcabef9337fc9425ac0ac21f296130817c9877
    role: context
  - path: research/traits/morphology/branched_shaped-deep-research-falcon.md
    sha256: 54a36024522e01f7e19e671aff69ac3494e3d4ec0c50ebcb1e7fd9e84cd6f29d
    role: context
  - path: research/traits/morphology/cell_shape-deep-research-falcon.md
    sha256: 7b1b93b220aedd371b2347116e59819d7d724ebb0fc399cec56aa82c6e404549
    role: context
  - path: research/traits/morphology/cell_width-deep-research-falcon.md
    sha256: c04c229516a4b98745dc9b84466958a82bdc985d48a7fe98f51067d72dba58d6
    role: context
  - path: research/traits/morphology/cell_width_medium-deep-research-falcon.md
    sha256: e448b3c7b036d10353825d73e59478db816bac9d4cefd6850dc022419003f06c
    role: context
  - path: research/traits/morphology/cell_width_small-deep-research-falcon.md
    sha256: 42b0011b954ec79a7f08453ad97cd1cf8754c96a682eb1902b1ef97bd2cbcace
    role: context
  - path: research/traits/morphology/cell_width_very_small-deep-research-falcon.md
    sha256: f8d777a991a417eee7ecf0cb9cc514138281460602c342beb6cc41d8fc34216e
    role: context
  - path: research/traits/morphology/coccobacillus_shaped-deep-research-falcon.md
    sha256: dc3785ad5f126d2e3dc9839ce566eaf44d5e8421fc346bf4516d0dbe62118d09
    role: context
  - path: research/traits/morphology/coccus_shaped-deep-research-falcon.md
    sha256: 18ac0279664657d2de5bc13ca5771390a273c9d87dfdfbf2bcbe092ee2fbed74
    role: context
  - path: research/traits/morphology/crescent_shaped-deep-research-falcon.md
    sha256: 7be7b459661d321727d8000fa47f87dcba284695b3dff2a2c3a7fd757f884f1d
    role: context
  - path: research/traits/morphology/curved_shaped-deep-research-falcon.md
    sha256: f536ca9a5f284ddd173788dedbaae2a0afa6a2f25285797badf54dc617ccd26c
    role: context
  - path: research/traits/morphology/diplococcus_shaped-deep-research-falcon.md
    sha256: 3a779e39e0c81d6b7ff9c4dfcdfbc28efa829aa0e955450ed3e2db99a3eae8f0
    role: context
  - path: research/traits/morphology/disc_shaped-deep-research-falcon.md
    sha256: aed74fd4a52bab7789766ffa58dca7754674b43e56f84317eea5d32f284a7b8b
    role: context
  - path: research/traits/morphology/dumbbell_shaped-deep-research-falcon.md
    sha256: de1eec9c1cd53665aec1fae24a0f2adbfe4c7bdbf064fb23ce16adfb81284ac6
    role: context
  - path: research/traits/morphology/ellipsoidal-deep-research-falcon.md
    sha256: c55d78d38448e3ceab0ad92c6899f2d6625f95e9d4441755e975d6b5e19f0320
    role: context
  - path: research/traits/morphology/filament_shaped-deep-research-falcon.md
    sha256: 95ad9008d00d46aab05e9f127b69091ff0f40936df21a7035654a2ccc98d49ed
    role: context
  - path: research/traits/morphology/flask_shaped-deep-research-falcon.md
    sha256: 954ba246d7da0691d8075694c7aab389b9a91b5826d4869ddd8c68eec946d877
    role: context
  - path: research/traits/morphology/fusiform_shaped-deep-research-falcon.md
    sha256: ef686102fe217eb0026a1e6092efef90db76c856e59e9c84c50ead302a0df751
    role: context
  - path: research/traits/morphology/gram_negative-deep-research-falcon.md
    sha256: 9fb19e9d1299538218d2de9f3bc92c5469c20a84216b7798370d21336396227b
    role: context
  - path: research/traits/morphology/helical_shaped-deep-research-falcon.md
    sha256: 3f688e0def506cf3a98799f366800b0e41b6f8f3d9f5a6e50f05d8140f7896d8
    role: context
  - path: research/traits/morphology/irregular_shaped-deep-research-falcon.md
    sha256: c99ac2087059ed986d970e48322e0ad70a0e33cf2aa6c073530dc5f945714c9c
    role: context
  - path: research/traits/morphology/mycelial_growth-deep-research-falcon.md
    sha256: 01c32a0215146cd24ec8a90f4591957d62c9a9f29a2c2d41aaa9e7d29042c932
    role: context
  - path: research/traits/morphology/oval_shaped-deep-research-falcon.md
    sha256: ffb972217026f5365998de9f5482507c304bbb185d372a53637872a01f516014
    role: context
  - path: research/traits/morphology/ovoid_shaped-deep-research-falcon.md
    sha256: 9fb1748635b8afc51fbffd26e3df09431de71a7784fdd84fafbf62e44213df5b
    role: context
  - path: research/traits/morphology/pleomorphic_shaped-deep-research-falcon.md
    sha256: 0ce99da8052fde4befbd70752455ebb91b0276917fcbc98849e97267f26ae0ec
    role: context
  - path: research/traits/morphology/prosthecate-deep-research-falcon.md
    sha256: 12f3651078171d1217b3a5625f496de092b59df480b84e44f743fa482941480f
    role: context
  - path: research/traits/morphology/ring_shaped-deep-research-falcon.md
    sha256: d6992ba0cb7c6f64b00590861f14e80e64871d09f99b8e868041f47744589055
    role: context
  - path: research/traits/morphology/rod_shaped-deep-research-falcon.md
    sha256: 446d4610556aaf1bea541f9d57d243666514e2b493ac4a5a5964101fed3c3790
    role: context
  - path: research/traits/morphology/sarcina_arrangement-deep-research-falcon.md
    sha256: 256871716702086ff57deeb8bd891de0190dc30e1a096e8136a9522fe925b7dd
    role: context
  - path: research/traits/morphology/sphere_shaped-deep-research-falcon.md
    sha256: eecbf85c308c10fa6b7a6126f1e7bbce11b26599cf95a447f6075430a6c009dc
    role: context
  - path: research/traits/morphology/spindle_shaped-deep-research-falcon.md
    sha256: fa6c14fd2fbc14bfbc763c6f5255d0cde588f54930c9b39cab06235f4fa0bdb8
    role: context
  - path: research/traits/morphology/spiral_shaped-deep-research-falcon.md
    sha256: d11c01b60d18f4b4776ff7e6a35eebc775277b9da6c407ef289a031050a66122
    role: context
  - path: research/traits/morphology/spirochete_shaped-deep-research-falcon.md
    sha256: 77b2be9e88631d4d0a0dfa857b2aa0bbfebd92e21db45408813ee3d1a2a49176
    role: context
  - path: research/traits/morphology/spore_shaped-deep-research-falcon.md
    sha256: 86eb00d4c6011bc30d54e9ced9d75013d2d27fdb049bdea8b5ae621bab696f36
    role: context
  - path: research/traits/morphology/square_shaped-deep-research-falcon.md
    sha256: bcc9e3dc33c7d0a7ebdfed9d5ad44f1f5170bbe0734dc04a29467f93a0f9beef
    role: context
  - path: research/traits/morphology/staphylococcus_arrangement-deep-research-falcon.md
    sha256: 83d2d64b73f406681ef309cc7f24f0c5e8de474d000eb598efd77df90c4e3731
    role: context
  - path: research/traits/morphology/star_shaped-deep-research-falcon.md
    sha256: 2528c8f3c613688de5e6c1dd0770067d6dd6fd31f2e88652115b76593817ea5b
    role: context
  - path: research/traits/morphology/streptococcus_arrangement-deep-research-falcon.md
    sha256: 0be8f40f51ee6c200b28c5998634afd46b4d0003826aba9982f621ea2edea5c2
    role: context
  - path: research/traits/morphology/tailed_shaped-deep-research-falcon.md
    sha256: 68f1a3f1b914adc5ff21404818ffe2ac40fb07c08b65fd1167911196af983818
    role: context
  - path: research/traits/morphology/tetrad_arrangement-deep-research-falcon.md
    sha256: d323c5c3b809407b58058e887119a8a47f4231f3ad0a7899effbab8032810004
    role: context
  - path: research/traits/morphology/triangular_shaped-deep-research-falcon.md
    sha256: dd9e0ef761ae22fb562e5fcfbd58f3e386c6d722ef98be4a40eaf0939f8787a6
    role: context
  - path: research/traits/morphology/vibrio_shaped-deep-research-falcon.md
    sha256: 0c3e0c0cb3a894dbfb60309623affde2f0742736ddc4e52190f0addf71b24d59
    role: context
  - path: research/traits/physiology/cell_body_contraction-source-verification.json
    sha256: 082310462b4c7f78253ffbda324961f0a84c7ee344eeea05c7ba4c412dd6e8e4
    role: context
  - path: research/traits/physiology/cellular_contraction-source-verification.json
    sha256: ea5fadc6f21f4cca523da77ff44fa31e8d9d1867f8c68b2e649c6762d5a46e32
    role: context
  - path: reviews/structured/20261022T033000Z-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 254081d1c7726c4f2808b6a4ea79e7112883df3569c333958ba4a2994d52aae5
    role: context
  - path: reviews/structured/20261023T140800Z-cycle2-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0c962524454ffdb843da049562315a40a98583159335b775eccd8045616d7c47
    role: context
  - path: reviews/structured/20261023T235000Z-cycle3-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: b482bfe96444d86fba78d7c6a3fc56b50741a0ad5530084c81b9f1c97614db3c
    role: context
  - path: reviews/structured/20261025T111000Z-cycle4-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 60af7ae02bedcfd3c03619781b662ea7ed172be00b41bb1bac67dde07ec168d5
    role: context
  - path: reviews/structured/20261025T130000Z-cycle4-stage5-remediated-records-review/review.yaml
    sha256: 0087f8dc82f87dd7b35ff332ba23bee3dfd476dd3ff6bad11a533ed359339612
    role: context
  - path: reviews/structured/20261025T200500Z-cycle5-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 0078557515e4c7a3dfd57aed8047e5285cb30f86c6d56b4a7548a6e3a785eda9
    role: context
  - path: reviews/structured/20261026T053500Z-cycle6-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 44eadc100057bde6d7040c83952d00c7a80d68de682bfa8a65132130c7445a23
    role: context
  - path: reviews/structured/20261030T112000Z-cycle7-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5b97ed3407f706dfaea68893d8fccec0f5fc86ed14fd7e66baf74635c8a56ec0
    role: context
  - path: reviews/structured/20261031T091200Z-cycle8-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 5a4c26e81182ee4d9211b6697583565207a1c1a9201cf2f53a2285ea45a8a279
    role: context
  - path: reviews/structured/20261104T084500Z-cycle9-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 93b534d8ffac7e5660f8cab2ba2df79b15d8e8a9c5c316dbd7b7eb7d9afa1182
    role: context
  - path: reviews/structured/20261104T211500Z-cycle10-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 51ac757cda8db526ed222560f762783e2c72472689ae285b6cb2f96e633e6bb9
    role: context
  - path: reviews/structured/20261104T232500Z-cycle10-stage5-remediated-records-review/review.yaml
    sha256: 2d6e1d9765a881cb78681230f83e9c59de0e669ccf7d700224f028201409795b
    role: context
  - path: reviews/structured/20261105T102500Z-cycle11-stage4-corpus-record-and-cohort-review/review.yaml
    sha256: 49062de9bd3998348e20ccdefbdeadb1ef749359d2d8340b02f48740f960a840
    role: context
  - path: reviews/structured/20261218T134045Z-origin-of-a-lateral-branch/review.md
    sha256: fbd2f6ef87e58a994b8d05240237f9ffa2a47561da8b516d17e88d224cf68067
    role: context
  - path: reviews/structured/20261218T134045Z-origin-of-a-lateral-branch/review.yaml
    sha256: dbb0ff51fe4af4ab633578ec6ffedf73db712987e2980972bac1c133c471904a
    role: context
  - path: reviews/structured/20261227T220445Z-gigaspora-branch-sites/review.md
    sha256: c7e348e4a20f8ec7fed1cc04b5e8f6e22a6bb3c3fa55f35b5323e21cd3dfd6ad
    role: context
  - path: reviews/structured/20261227T220445Z-gigaspora-branch-sites/review.yaml
    sha256: b4ffd10fbc80b2a8a12d7465aa6c3091cb563b59df6d9fa259f5fbd17b999821
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
    role: context
  - path: scripts/add_adhesive_column_trait.py
    sha256: c80ea2ef0d9c43c6e6d8c0466cd874c20f9beb2d4afa235fd69b4f6e1e547729
    role: context
  - path: scripts/add_adhesive_knob_trait.py
    sha256: c3db7e4c15b388943ee52ba5e532551a163013165a1e8c1b7cdf095cd8edc859
    role: context
  - path: scripts/add_adhesive_net_trait.py
    sha256: ad6bd9ab13449fb7adb74db66650278bbaf74c1110d69e6c066a2c88e279c63d
    role: context
  - path: scripts/add_coenobium_formation_trait.py
    sha256: f5a158fcc7be20ee0dca037427c5f34562715d789cbaaa9f3c276b95c2659f38
    role: context
  - path: scripts/add_false_branching_trait.py
    sha256: 12dd727917e410e92e21006506926a6b51560e9ef0711623e905626ac851b3e5
    role: context
  - path: scripts/add_fungal_branched_absorbing_structure_formation_trait.py
    sha256: 886d85e096bd9a24a3ac145a27c87c30f6c964691b8a42eb4096f8ebf77c59cd
    role: context
  - path: scripts/add_fungal_conidiation_trait.py
    sha256: ff77e2db95478e2119db2b5f2602e981ed72d5fc7d5f6753102be0c2c34fc972
    role: context
  - path: scripts/add_fungal_hartig_net_formation_trait.py
    sha256: 836d708804e9bf18f8e91d6aede36c5b1f4d9b673b0f3e00092ca688e49214a9
    role: context
  - path: scripts/add_fungal_mycelial_cord_formation_trait.py
    sha256: 6081f877ff92c501a82ea29eb5098ae38608af7b4211e28696e7db0ab5fd8d6e
    role: context
  - path: scripts/add_fungal_nematode_trap_formation_trait.py
    sha256: df8b984d5368094578dade6774595a8cf7c62583b2820dc9054fd91b5b4e0892
    role: context
  - path: scripts/add_fungal_peloton_formation_trait.py
    sha256: 0f63bcf824119de99ebea43f9445dc3e92ebf755d6a9deb3ff7c5112602fce7a
    role: context
  - path: scripts/add_fungal_rhizomorph_formation_trait.py
    sha256: c3cb9a12507133e3cc2c43eec9bc3830f6ce6964a9a0dbf48b2f579522e969b9
    role: context
  - path: scripts/add_fungal_sclerotium_formation_trait.py
    sha256: 26d84dbf01ff3ea10c835aa6831441a6742097a1c8ea877d6e49b7e0dbeac7a9
    role: context
  - path: scripts/add_holdfast_trait.py
    sha256: 662a17a23260c18f77649d09a45582a433fb357795b906ca1ae205f9ac551de6
    role: context
  - path: scripts/add_hormogonium_formation_trait.py
    sha256: eb4081d388127fe1e048b60742f73b7d5ef495d335c849356d80af8e4c063956
    role: context
  - path: scripts/add_multiseriate_growth_trait.py
    sha256: 8a6eeb8718034328fb5ee2b6a7fca9029de783038e3974edd28ba69d4cc4d606
    role: context
  - path: scripts/add_nonconstricting_ring_trait.py
    sha256: 9f454df79778bbbcdcb75355a9e324d6ebb8b55b2eeb3e8163596a137e367dc3
    role: context
  - path: scripts/add_palmelloid_formation_trait.py
    sha256: 451f36e0648aa1f7d0a82010cba249b17479c370ad51d0f64f3da8d60b54b6bf
    role: context
  - path: scripts/add_pseudohyphal_growth_trait.py
    sha256: 17bc335a28e9a47687b096d29443b1d272717b0c3a9a51a5a641dee6934df26e
    role: context
  - path: scripts/add_rosette_cell_arrangement_trait.py
    sha256: a673c90b5f150afa1a0cbcd63a0b3a408a2863f2e8f57e8923d314736d777abf
    role: context
  - path: scripts/add_sos_response_trait.py
    sha256: 75b01e4ad8065f723c9210652d85755145e45cb05f6f62bea449b5ecc0f5bbe2
    role: context
  - path: scripts/add_synnema_formation_trait.py
    sha256: b5dedf14bb98bdada69570de4608c5fe68729bfff4c2fef39469aeac7b03bad5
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
  - path: scripts/backfill_canonical_examples_444.py
    sha256: f8ac4caba75febe635095e80ad0ff2583eb28512b768e6dffa2e929014d167f4
    role: context
  - path: scripts/build_embedding_index.py
    sha256: d5ebf6612a04a67d74b2a245014a3624253d25f8d2b810e0b0ce528b7c851cd7
    role: context
  - path: scripts/curate_stage2_causal_graphs.py
    sha256: b4a0bfeda646be4e3a98ce4219665b80228910140e3b03450eaeae6ab28aa46e
    role: context
  - path: scripts/curate_stage3_protein_examples.py
    sha256: 772720c5fb9a2f1add3ddd9c524895226fbe047f3836c2e5d3fca6affbce2689
    role: context
  - path: scripts/curate_stage5_review_findings.py
    sha256: 85aa96a9cbd0c24defbd510228800def4303c1556cc5e9005d68633755a3e8de
    role: context
  - path: scripts/ground_causal_nodes.py
    sha256: 204ce4162544154b1752b65da2136538847ea25ced26a52f5708eadff08f5d42
    role: context
  - path: scripts/migrate_enables_range_edges.py
    sha256: 3d0d1bddcaa76baef5833973e2e979e4fee1f834c67d1abcc69a8d866ecb8f32
    role: context
  - path: scripts/migrate_uniprot_instance_groundings.py
    sha256: 07d2a5405cff5857239757e0a3791f411b1d25709a5760c1e49553eed066993d
    role: context
  - path: scripts/record_review.py
    sha256: 95a4ec41e38ec47ba3578e76838c46a0adbf47e49ad3636524735d08cfcb1c4d
    role: context
  - path: scripts/render_trait_pages.py
    sha256: a53a8ea8a9e7f01e657ac2cf5f47379648bf30f507c08529c1064b782ce2e40f
    role: context
  - path: scripts/repair_pr664_adversarial_review.py
    sha256: 5717a89bee383aa0e12aec9bf30434ccff74efcbe64684d13ef9b290b1accf96
    role: context
  - path: scripts/review_ring_shaped_graph_183.py
    sha256: b2bc333efa2af3d0292f6a13bbe69980f9b1990e43fcb32a3d52ff8708008da2
    role: context
  - path: scripts/seed_from_metpo.py
    sha256: 0fb9c9f7ea6a8f137eecd5c319775b511c398dba6158c81b1fbfb94210f7d851
    role: context
  - path: scripts/trait_priority.py
    sha256: 96909390f0f55a76fe7161420813f072774a483797c29f96589be379c07892fb
    role: context
  - path: scripts/validate_id_label_correspondence.py
    sha256: b5ff41bb52d24f5d7819fb12769e216440f75ec3fb3df3e3cb2c5082fffb40e0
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
  - path: src/traitmech/validation/physical_mechanism.py
    sha256: 9f9ebbf8f90df70e20abde7de21148cd7be1d677e52b9822fb12d4973b6af256
    role: context
  - path: src/traitmech/validation/write_validated.py
    sha256: 927df58486173f877434582284670eaf4b9ba2e26efda39cb060bf147c1cae7b
    role: context
  - path: tests/test_add_fungal_branched_absorbing_structure_formation_trait.py
    sha256: ed7f97a1cf738d0bda4900c431ff7bb55052302e3cfc841ae0680091b420fdb4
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
  - path: tests/test_backfill_canonical_examples_444.py
    sha256: ea54832420148f6a6d7eea903e6149676dde30f99991138841b6568adf42d25d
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
  target_id: METPO:1000687
  path: data/traits/morphology/branched_shaped.yaml
  label: branched shaped
  ownership_note: Which observations of a blocked fungal tip establish lateral outgrowth
    from the side of a filament? Separate these observations from apical splitting,
    simple bending, swelling and formation of a repeatedly forked absorbing structure.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - METPO:1000687
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussions were unchanged.
  target_ids:
  - METPO:1000687
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000687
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
  - METPO:1000687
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
  - METPO:1000687
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000687
  command: just validate data/traits/morphology/branched_shaped.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000687
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 438 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - METPO:1000687
  command: uv run --offline pytest -q --tb=short tests/test_add_fungal_branched_absorbing_structure_formation_trait.py
    tests/test_curation_event.py tests/test_new_history_record.py tests/test_validate_history_links.py
    tests/test_discussions_deep_links.py tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py
    tests/test_verify_snippets.py tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py
    tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
    tests/test_physical_mechanism.py tests/test_pathway_context_links.py tests/test_audit_evidence_snippets.py
    tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py tests/test_validate_strict.py
    tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: All 2,067 history links passed.
  target_ids:
  - METPO:1000687
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000687
  command: just validate-strict data/traits/morphology/branched_shaped.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 1,001 examples passed structural checks. The separate taxonomy check
    resolved their identifiers.
  target_ids:
  - METPO:1000687
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The writer accepted the two graphs. Validation rejected a missing driver,
    a trait used as the driver, a missing fungal example, a predicate mismatch, incomplete
    evidence, a protein node and a missing causal edge.
  target_ids:
  - METPO:1000687
  command: Check the candidate and seven invalid copies
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Five new excerpts matched their individual HTML passages. The older excerpts
    matched the publication text, ontology label or parent definition after normalization.
  target_ids:
  - METPO:1000687
  command: Check the nineteen evidence passages
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The three nodes, two edges, driver label and five citations appear in the
    second graph. The first graph is unchanged. Only this record changed in the export.
  target_ids:
  - METPO:1000687
  command: Compare the rendered record, evidence rows and corpus export with the YAML
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 1,001 identifiers resolved. Both labels match here. The same 88 label
    differences elsewhere predate the edit.
  target_ids:
  - METPO:1000687
  command: Compare both sets of examples with the July 2026 taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Offline QC passed with two ENIGMA license warnings.
  target_ids:
  - METPO:1000687
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 255 inputs matched the local source commit.
  target_ids:
  - METPO:1000687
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
  - METPO:1000687
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the node, edge and example counts for branched shape changed in the
    priority table. The recommended action, score and rendered priority page were
    unchanged.
  target_ids:
  - METPO:1000687
  command: Compare priority rows and both HTML views with the source data
  exit_code: 0
  expected_exit_code: 0
- check_id: coverage
  name: coverage
  status: passed
  required: true
  summary: The Streptomyces graph retains one matching protein example. The fungal
    graph has one connected component and passes the physical mechanism checks. Each
    example has a citation.
  target_ids:
  - METPO:1000687
  command: Inspect the coverage report and connectivity for both graphs
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/morphology/branched_shaped.yaml
  locator: Definition, canonical examples and the two graph descriptions
  accessed_at: '2026-12-28T09:15:36Z'
  support: supports
  summary: A lateral extension defines the phenotype. Streptomyces coelicolor and
    Rhizophagus irregularis each supply an example in a different biological context.
  snapshot_sha256: 287e77c821bfa5d3f6266a3a25bed306eef9b4e58e19d79b78545cb9797c64f0
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261218T134045Z-origin-of-a-lateral-branch/review.yaml
  locator: Streptomyces coelicolor and the origin of a lateral branch
  accessed_at: '2026-12-28T09:15:36Z'
  support: supports
  summary: The earlier review distinguishes a prospective site marked by DivIVA from
    a branch that actually extends.
  snapshot_sha256: dbb0ff51fe4af4ab633578ec6ffedf73db712987e2980972bac1c133c471904a
- evidence_id: bacterium
  kind: record_content
  reference: research/branched_shaped-causal-sources-2026-12-18.json
  locator: Source list for the first graph
  accessed_at: '2026-12-28T09:15:36Z'
  support: supports
  summary: The archived Streptomyces sources concern polarity and extension from a
    lateral site. The protein example belongs to the bacterium.
  snapshot_sha256: e8bf6c3f2fe9b3101bf84f38242d6cf72b84144abbcd6c4836eb12724d823ac6
- evidence_id: species
  kind: primary_source
  reference: DOI:10.1039/d3lc00859b
  locator: Methods, list of isolates and Figure 6 caption
  accessed_at: '2026-12-28T09:15:36Z'
  support: supports
  summary: The experiment identifies R. irregularis MUCL 41833. The time series in
    the caption follows an individual hypha.
  snapshot_sha256: 279ca15bb8ca735e9fb757194ab0da7db888212bdd5df76adbfcc2956ed2e137
- evidence_id: position
  kind: primary_source
  reference: DOI:10.1039/d3lc00859b
  locator: Results, hyphal behaviour at physical obstacles, first paragraph and Figure
    6 caption
  accessed_at: '2026-12-28T09:15:36Z'
  support: supports
  summary: The tip stops in a corner. After withdrawal and return of cytoplasm, a
    new branch grows from behind that tip toward the opposite corner.
  snapshot_sha256: 279ca15bb8ca735e9fb757194ab0da7db888212bdd5df76adbfcc2956ed2e137
- evidence_id: direction
  kind: primary_source
  reference: DOI:10.1039/d3lc00859b
  locator: Discussion, dynamic hyphal reactions to obstacles
  accessed_at: '2026-12-28T09:15:36Z'
  support: supports
  summary: Richter et al. distinguish following an edge from branching when further
    progress is blocked. They leave the signal for cytoplasmic movement unresolved.
  snapshot_sha256: 279ca15bb8ca735e9fb757194ab0da7db888212bdd5df76adbfcc2956ed2e137
- evidence_id: denominator
  kind: primary_source
  reference: DOI:10.1039/d3lc00859b
  locator: Figure 7 caption and Results on retraction
  accessed_at: '2026-12-28T09:15:36Z'
  support: context_only
  summary: Two events at obstacles and seven in open space concern reversible withdrawal
    of cytoplasm. These observations cannot give a branching rate.
  snapshot_sha256: 279ca15bb8ca735e9fb757194ab0da7db888212bdd5df76adbfcc2956ed2e137
- evidence_id: contrast
  kind: primary_source
  reference: DOI:10.3390/biomimetics10050287
  locator: Section 3.3.3 on branching in other fungi
  accessed_at: '2026-12-28T09:15:36Z'
  support: context_only
  summary: The authors distinguish lateral growth after a collision from splitting
    of the apex in other fungi. The comparison supplies no replicate for MUCL 41833.
  snapshot_sha256: a767c1cd156a908523924e75e5d2a619492f92d3bb9a90adff392866698f4c49
- evidence_id: shape
  kind: record_content
  reference: data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
  locator: Definition of branched absorbing structures
  accessed_at: '2026-12-28T09:15:36Z'
  support: context_only
  summary: Groups of progressively finer, dichotomously branched hyphae are required.
    A side branch alone is insufficient.
  snapshot_sha256: 52bb3397383fcf5a99b8944b147f6e46bc74ee2b69954349e465bac7388adcd0
- evidence_id: locators
  kind: record_content
  reference: research/branched_shaped-obstacle-sources-2026-12-28.json
  locator: Article locators, ontology checks and five evidence occurrences
  accessed_at: '2026-12-28T09:15:36Z'
  support: supports
  summary: The manifest identifies the saved versions, individual paragraphs and mappings
    for growth, contact and the fungal taxon.
  snapshot_sha256: ecc21ef3a556b9f03ac585970a67a6b8dbd9e6ca210ab560ffdf903e0bef07d4
- evidence_id: display
  kind: record_content
  reference: pages/traits/morphology/branched_shaped.html
  locator: Second graph and evidence for both edges
  accessed_at: '2026-12-28T09:15:36Z'
  support: supports
  summary: The page gives the contact driver, its context and the observed branch
    position. The DivIVA example remains on the first graph.
  snapshot_sha256: 622c00d9429ffb4007775c572a3b8aad6ba4a68ffcfcae2e01fbfff02b8ae448
- evidence_id: history
  kind: record_content
  reference: history/records/branched_shaped/2026-12-28T090721Z-codex-90956b.yaml
  locator: Record change and scope
  accessed_at: '2026-12-28T09:15:36Z'
  support: supports
  summary: The new history entry records the target and the addition of fungal branching
    to the existing record.
  snapshot_sha256: 1eaa48a3a1439f7016864f5b662f3c3de1c82cd945fa789bd3b7b52b91e16403
assessments:
- assessment_id: geometry
  area: identity
  topic: Which observation establishes a branch?
  outcome: supported
  summary: The first tip bends and stops. A second tip then extends from the side
    toward another corner. The second axis meets the definition of branched shape.
    Bending the original filament alone would leave a single axis.
  target_ids:
  - METPO:1000687
  evidence_ids:
  - record
  - position
  - contrast
- assessment_id: driver
  area: graph
  topic: What supports the causal edge?
  outcome: supported
  summary: Hyphal growth brings the tip into contact with the wall. The authors explicitly
    attribute branching in a new direction to an impassable route. The causal edge
    is limited to this blocked path. It makes no claim about every encounter with
    a surface.
  target_ids:
  - METPO:1000687
  evidence_ids:
  - position
  - direction
  - record
- assessment_id: timing
  area: quantity
  topic: What do the times and counts measure?
  outcome: supported
  summary: Time zero in Figure 6 is germination. The interval of hours concerns two
    later branches outside the obstacle. Figure 7 counts retractions. Neither passage
    gives a latency or incidence for the first lateral branch.
  target_ids:
  - METPO:1000687
  evidence_ids:
  - species
  - position
  - denominator
- assessment_id: molecular
  area: scope
  topic: Does cytoplasmic withdrawal explain the response?
  outcome: supported
  summary: The sequence places withdrawal and return before branching. It leaves the
    trigger unknown. No edge attributes the response to withdrawal or to a fungal
    protein. The bacterial graph separately retains the DivIVA example UniProtKB:Q9S2X4
    and the distinction between a focus and an extending branch.
  target_ids:
  - METPO:1000687
  evidence_ids:
  - prior
  - bacterium
  - position
  - direction
  - display
- assessment_id: absorbing
  area: scope
  topic: Does the encounter establish a branched absorbing structure?
  outcome: supported
  summary: One lateral outgrowth, two later external branches and a later bifurcation
    do not demonstrate an organized cluster of repeated, progressively finer forks.
    The narrower trait remains unresolved.
  target_ids:
  - METPO:1000687
  evidence_ids:
  - shape
  - position
  - record
- assessment_id: terms
  area: grounding
  topic: How specific are the identifiers?
  outcome: supported
  summary: GO:0030448 covers hyphal growth. PATO:0001961 describes contact. The driver
    description specifies the dead end and arrest of forward growth. NCBITaxon:588596
    identifies the species. The note retains MUCL 41833 as the isolate.
  target_ids:
  - METPO:1000687
  evidence_ids:
  - locators
  - species
  - record
- assessment_id: links
  area: provenance
  topic: How many independent observations support this event?
  outcome: supported
  summary: The Results, caption and Discussion describe one example in one article.
    The comparison with other fungi clarifies branch position. The archived versions
    and five passages can be checked individually.
  target_ids:
  - METPO:1000687
  evidence_ids:
  - locators
  - species
  - position
  - direction
  - contrast
  - history
findings: []
actions: []
links:
- research/branched_shaped-obstacle-sources-2026-12-28.json
- research/branched_shaped-obstacle-research-2026-12-28.md
- history/records/branched_shaped/2026-12-28T090721Z-codex-90956b.yaml
- research/branched_shaped-causal-sources-2026-12-18.json
- research/fungal_branched_absorbing_structure_formation-sites-sources-2026-12-27.json
- data/traits/morphology/fungal_branched_absorbing_structure_formation.yaml
- reviews/structured/20261218T134045Z-origin-of-a-lateral-branch/review.yaml
- research/negative_autotropism-causal-sources-2026-12-15.json
limitations:
- This is a self-review. The archived HTML includes text and captions. Figure images
  and movies were unavailable for independent visual checks.
- One encounter supports the physical response. The signalling pathway and the frequency
  of branching remain unknown.
- Two optional priority assertions also fail on the parent corpus. Both expect zero
  grouping recommendations. The separate taxonomy comparison found 88 pre-existing
  label differences elsewhere.
tags:
- microbiology
- fungi
- morphology
- branching
```
