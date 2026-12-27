# How does Atg8 connect the receptor and scaffold in budding yeast mitophagy?

- Review: 20261227T043322Z-mitophagy-atg8-contacts
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T04:25:14Z
- Finished UTC: 2026-12-27T04:33:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Atg8 binds a short Atg32 peptide. In a separate experiment Atg11 recruited a receptor fragment with an impaired Atg8 contact to membranes carrying Atg8. The new graph edges distinguish these routes and the cellular evidence for loss of Atg11 association.

## Scope And Provenance

Review the added Atg8 example and three interaction edges in the existing budding yeast graph.

Selection: The prior graph described Atg8 in prose. Its receptor and scaffold nodes had no interaction edges connecting them to Atg8 or to each other.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 90e2c785f133276b81b13b0459895626cec116d9.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000639 | data/traits/physiology/mitophagy.yaml | maintained | mitophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000639 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000639 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000639 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000639 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000639 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000639 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000639 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000639 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000639 | The maintained UniProt audit checked the merged inventory with 625 uses and no findings. An offline comparison verified the added Atg8 example against its archived response. |
| ground nodes | passed | True | traitmech:000639 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000639 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000639 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000639 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000639 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000639 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000639 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000639 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000639 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000639 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000639 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000639 | All 365 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000639 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000639 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000639 | The structural canonical example audit passed with live resolution disabled. The two yeast examples remain unchanged. |
| discussion and provenance tests | passed | True | traitmech:000639 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000639 | The guarded trial passed strict validation, node and predicate checks, evidence checks and graph connectivity. One protein, three interactions and a scope clarification changed in one graph. |
| source check | passed | True | traitmech:000639 | Matched eight excerpts to one abstract and two full-text articles. Compared the two structural cross-references and the taxon, sequence and entry metadata of Atg8. |
| product comparison | passed | True | traitmech:000639 | The rendered graph reproduces the six nodes and seven edges. The separate fission yeast graph and the discussion index are unchanged. Only the mitophagy row changed in the priority table. |
| qc | passed | True | traitmech:000639 | Full offline QC passed. The source audit retained two earlier licensing warnings. |
| committed inputs | passed | True | traitmech:000639 | The 120 recorded inputs matched their Git blobs. |
| local proteins | passed | True | traitmech:000639 | The maintained resolver read the archived UniProt response for P38182 offline. The report writer added one use and updated the reuse count on two other records. The inventory has no discrepancies. |
| Corpus priority tests | failed | False | traitmech:000639 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000639 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Mitophagy retains a score of 6 and the same recommended action. |

## Scientific And Domain Assessments

### Which mechanism changed?

identity: supported. Targets: traitmech:000639.

Only the budding yeast pathway gained new contacts. The fission yeast Atg43 pathway retains its prior scope. Neither organism supplies a universal requirement.

### Which part of the new node is species specific?

grounding: supported. Targets: traitmech:000639.

The family is taxon independent. The protein example uses P38182 from S288c with its original versions. The species and strain roles are explicit.

### What did the crystal structure cover?

evidence: supported. Targets: traitmech:000639.

The receptor peptide spans six residues. The Atg8 chain ends one residue short of the reference length. The coverage comes from the two entry mappings. The structure cannot explain the effect of Atg32 residue 114 on scaffold recovery.

### Are receptor recognition and scaffold recruitment interchangeable?

graph: supported. Targets: traitmech:000639.

The cellular variant retained a signal for Atg8 while losing most detectable association with Atg11. The scaffold brought a receptor fragment to vesicles when its direct Atg8 contact was impaired. The graph keeps the three interactions separate.

### What did the punctum percentages count?

quantity: supported. Targets: traitmech:000639.

The denominator was cells expressing receptor constructs in a double deletion background. The prose refers to the vacuolar rim around one inconsistent use of vascular. The percentages cannot quantify the fraction of mitochondrial mass degraded.

### What can reconstitution establish?

scope: supported. Targets: traitmech:000639.

The model membrane experiment supports association under its assay conditions. A soluble receptor fragment differs from membrane-anchored Atg32 in a cell. The interaction predicate carries no claim about assembly order, fixed stoichiometry or sufficiency for turnover.

### Did the update preserve the earlier mechanisms?

consistency: supported. Targets: traitmech:000639.

All prior nodes, edges and evidence remain. Each yeast graph is connected on its own. Two record-level components preserve the distinct yeast mechanisms.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/mitophagy.yaml; mitophagy_atg32_atg11, protein mito_atg8 and three new interaction edges | supports | The graph links two binding partners to the mitochondrial receptor. Its scope separates interactions in distinct assays from the formation of a complex in cells. |
| prior | reviews/structured/20261219T233843Z-mitophagy-atg32-atg11/review.yaml; Budding yeast initiation and mitochondrial turnover | supports | The earlier review distinguishes the receptor and scaffold from bulk turnover. The Atg8 contact was present in text but lacked its own node and edges. |
| peptide | DOI:10.1074/jbc.M111.299917; Abstract, X-ray complex and interface perturbation | supports | The authors report binding between an Atg32 peptide and Atg8. Changes at the interface impaired association with free Atg8 and reduced mitophagy. |
| separation | DOI:10.1091/mbc.E11-02-0145; Results, Figures 2D and 3C, Supplemental Figures S3 and S5A | supports | The S114A variant retained mitochondrial localization and an Atg8 two-hybrid signal. It recovered little Atg11 and failed to yield detectable reporter processing. |
| puncta | DOI:10.1091/mbc.E11-02-0145; Results describing Supplemental Figure S4 | supports | With endogenous Atg1 and Atg32 absent, the authors counted rim puncta in 36.6% of cells expressing tagged wild-type Atg32, 4.5% with S114A and 2.0% with the double substitution. |
| scaffold | DOI:10.1371/journal.pbio.3000377; Results describing Figure S4B | supports | In the reconstitution, Atg11 accumulated on membranes bearing Atg8. The comparison membranes lacked Atg8. |
| recruitment | DOI:10.1371/journal.pbio.3000377; Results, Figure 5A and S4A to C captions | supports | Atg11 enabled recruitment of an Atg32 fragment with a disrupted binding motif. The authors tested a second variant bearing a substitution that mimics phosphorylation. The assays in solution failed to confirm direct binding between receptor and scaffold. |
| atg8 | source:uniprot:P38182-json; YBL078C, entry 213, sequence 1, references and 3VXW | supports | The reviewed S288c entry maps chain A to Atg8 residues 1–116. The canonical sequence contains 117 residues. It cites PMID 22308029 for crystallography. |
| atg32 | source:uniprot:P40458-json; P40458, YIL146C, entry 161, chain B of 3VXW | supports | The receptor entry maps residues 85–90 to the structure. The chain cannot locate residue 114 in the assembled complex. |
| atg11 | source:uniprot:Q12527-json; YPR049C, entry 176, sequence 1 | supports | The reviewed scaffold entry identifies Atg11 in S288c and cites the receptor study. |
| family | source:interpro:IPR004241-json; Family designation and name | supports | The Atg8-like family is the generic node identity. The reviewed accession belongs to its yeast example. |
| taxon | source:uniprot:taxonomy-559292-json; Strain name, rank and species parent | supports | The protein reference taxon 559292 is a strain of species 4932, the canonical species example. The exact-taxon counter therefore remains zero. |
| proteome | source:uniprot:UP000002311-json; UP000002311, assembly and organism | supports | The S288c reference proteome uses GCA_000146045.2. The curated identifications do not establish exact sequences in tagged laboratory strains. |
| inventory | research/mitophagy-contacts-sources-2026-12-27.json; Excerpt hashes, archived entries, scope and protein chain ranges | supports | The inventory links eight passages and ten existing source objects to the contact comparison. |

## Limits And Additional Notes

- The Kondo-Okamoto source was an abstract. The two UniProt entries gave chain ranges. The structure coordinates and original diffraction data were outside this check.
- The comparison uses published Results and captions. Original panels, supplemental images, raw fluorescence measurements and laboratory stock sequences were not rechecked.
- Binding to a receptor peptide and recruitment to artificial membranes cannot establish the order or stoichiometry of contacts in living cells. A signal in a two-hybrid assay need not mean equal affinity.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T043322Z-mitophagy-atg8-contacts
kind: record
repository: CultureBotAI/TraitMech
title: How does Atg8 connect the receptor and scaffold in budding yeast mitophagy?
started_at: '2026-12-27T04:25:14Z'
finished_at: '2026-12-27T04:33:22Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the source passages, protein records, graph,
    scope and rendered output in the same worktree.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Atg8 binds a short Atg32 peptide. In a separate experiment Atg11 recruited
  a receptor fragment with an impaired Atg8 contact to membranes carrying Atg8. The
  new graph edges distinguish these routes and the cellular evidence for loss of Atg11
  association.
scope:
  description: Review the added Atg8 example and three interaction edges in the existing
    budding yeast graph.
  selection: The prior graph described Atg8 in prose. Its receptor and scaffold nodes
    had no interaction edges connecting them to Atg8 or to each other.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000639
  exclusions:
  - target: Fission yeast Atg43 mechanism
    reason: Unchanged and covered by an earlier review.
  - target: Native complex structure and timing
    reason: The new evidence addresses separate interactions and cannot resolve the
      intact complex.
source:
  git_revision: 90e2c785f133276b81b13b0459895626cec116d9
  state: git_commit
  inputs:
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
    sha256: 44dcc1f12120a418c015a92ce03e4e41921454c2671a8e570767cb805f76aff6
    role: context
  - path: app/dashboard/priority.json
    sha256: b4de2a8cd5d63b22233eaa5b7596f2e66be63c22f0eb4dbef7a52fa0d0489b18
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
    sha256: 46ee12458901e85534e8ada1d349f8be62bab2c0c3b667234752f05803e7182e
    role: context
  - path: data/traits/physiology/aggrephagy.yaml
    sha256: 53bc2a3798884c8bc18a0ceb7a3e72c529f65248c51321de64e7b9490bd74848
    role: context
  - path: data/traits/physiology/autophagy.yaml
    sha256: 8f25b824fc48309ec42542922a02ee2db2400038f1a32ba79a61c84ca977d756
    role: context
  - path: data/traits/physiology/mitophagy.yaml
    sha256: 326119172d0fcb22ce7d5d534ff125e8d154cf61fc03fca3e5c6b9a1e526dcd2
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
  - path: history/records/mitophagy/2026-10-06T100928Z-codex-578308.yaml
    sha256: 3593320f3ea8612826daa1ed069105853688f9f2f296e4d3b881d21d89078111
    role: context
  - path: history/records/mitophagy/2026-12-14T035630Z-codex-3615d7.yaml
    sha256: 0d9ddd9c0fcaf335ed17649ad6007a580a642add25af7ad41efd2950a7ead978
    role: context
  - path: history/records/mitophagy/2026-12-19T223350Z-codex-96967b.yaml
    sha256: 05e6c2573f6cef5bed17ee37ca907bc5fe716789e5c827e3650b260d6ab18c4e
    role: context
  - path: history/records/mitophagy/2026-12-27T042639Z-codex-d5721d.yaml
    sha256: b7844f6c99fbe9902c3bbe7bd767e287d5ce217a26fc4e2f23465ff14a452392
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
    sha256: b34465a86439829f37a010b247bb59ad12fd0b13a413174b2d4a935b03a5c91a
    role: context
  - path: pages/category/ecology.html
    sha256: 21905a22574c51a4caee83ef1362a12525536c159f4fbd344c9c712c2a82615c
    role: context
  - path: pages/category/environment.html
    sha256: a2614da789247e5ad5b50130a5e3acc382b64f810f59f34400dd0c23c3e8ad63
    role: context
  - path: pages/category/genomics.html
    sha256: a6ed6262b79f532f0d4d4272f1affa4e07894728b07e24de24b2536dec67f323
    role: context
  - path: pages/category/metabolism.html
    sha256: 04f65ddb9b32dd84f3a12c9dc6249c395434c92c8a17af4af72651420b18a453
    role: context
  - path: pages/category/morphology.html
    sha256: 81fdabb98f849a9f8e4dffcf710a99409ac4061a8d1071f7abb114d4ae759aaa
    role: context
  - path: pages/category/observation.html
    sha256: 9233cde04aa28188156e6adf21ec0644c31a459cc271063b6d293b1039313d29
    role: context
  - path: pages/category/other.html
    sha256: abf01605edef0dc4e9ebc6be5390b4a5530805b0e6f4d567b31d4c8fedf89922
    role: context
  - path: pages/category/physiology.html
    sha256: b28e4584fb5c2dc888ba9b35370d11d2fbc250cd261a392c2eb912c9502c9f70
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 3aa52afe2e2b6caeaaaeeca68f5189cc1c0865efd905c5e000175ef0ed2d2be9
    role: context
  - path: pages/category/upper.html
    sha256: 92eed4ee8cf17b40b5cb99a1d833accd80165d3379f43e173720c1cb5e449299
    role: context
  - path: pages/data/traits.json
    sha256: dbe25eb76654e1f6a6e275df134716b1dc37ccebb32fc094070f51f0165724fd
    role: context
  - path: pages/graph.html
    sha256: e666676739a314d94764e9720378d567ec3dea48ee1bc82ce36814f4376bfefd
    role: context
  - path: pages/index.html
    sha256: 044ca7921bc67ce7cc3917e5eae1bd669f90cbcd0b452a700730953754d9b08d
    role: context
  - path: pages/map.html
    sha256: bc91afb64549bf5b0251e86f17694483f16b00091cf758bf681b5ac64a26e438
    role: context
  - path: pages/sequence-map.html
    sha256: d6ca63af57f16b3612e256219979fabd6b5eb315ddef86251fd300fd632d660c
    role: context
  - path: pages/traits/physiology/mitophagy.html
    sha256: 6c948fe970813f7b2bb3018956bd582b2a617d7cec23d4932464740cf6330998
    role: context
  - path: pages/umap.html
    sha256: 214ca428a7acddd77d1587e11fb4810d68cdd2831b3a0baf5661780405b0b26b
    role: context
  - path: proposals/metpo_traitmech_v8/metpo_proposal_properties_robot.tsv
    sha256: 5445e86e845e0a2638292cff4586bf3858b1341d37fecf2e86cefcdbc9a046cd
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: f448cdc084f158574eba8021ecd6a785dacc62b1801d7ba4a06872a4933a353e
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 484b4cf2bb127e6db2e5f3a7f03481db28005d4b8e6ef9d4c618638579e8bc6b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 7ad189466140da3e81b530c27f975591d8c41dc6e808609a69e70db6cac13b06
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: fe34e92ba3074bb0cf80811492b60d04ff77f468c439a294cd02974758eccd07
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 0aba7ba828025fbc87c9f2d174493faa086271d357f42eb5dfb75d6608d12223
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 4ddbc2f84d2841274bd5dae11d1f82a28a5f99dfc4f213106f3e9b480d9bf7af
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: a8684d1c27a8df3f0bc2ab24153486efe6a9e2120a76de525491e1a15612c7e8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 5bfd3ae27413e91e2ea74a85b76dde1eebb2f47df1efbab979f324ac7f5361ad
    role: context
  - path: research/aggrephagy-causal-sources-2026-12-13.json
    sha256: 063eae43e7cf7650b4dfaa1d6c941f22caf08e8d666fbd84ee118010814412be
    role: context
  - path: research/mitophagy-causal-research-2026-12-14.md
    sha256: d5bfc2ca5388c843c4e2c0224bf844230ddc6cd5a8e2647cc2ddb42539b43d9b
    role: context
  - path: research/mitophagy-causal-research-2026-12-19.md
    sha256: 257390cec6e30d835632f02eb311a102f7822aaf98e5a044b14fcd982779d96d
    role: context
  - path: research/mitophagy-causal-sources-2026-12-14.json
    sha256: 78dc3162124bd2dc35e2f25157beabc00f28a56c561754bbc7009f70a87444a9
    role: context
  - path: research/mitophagy-causal-sources-2026-12-19.json
    sha256: a3a04764ccbcb1725f3817b42eea4e222f0e50c46903666bc714d7f946f10f2c
    role: context
  - path: research/mitophagy-contacts-research-2026-12-27.md
    sha256: df1f93233e585269170b9a142efeb487343725fcc758e2e3fb47a76ad6c61d25
    role: context
  - path: research/mitophagy-contacts-sources-2026-12-27.json
    sha256: f965098e31ff8cc0510fbaa75bd19b2bdeaf51548e7ad255eafe957a7db8298d
    role: context
  - path: reviews/structured/20261214T042233Z-mitophagy-atg43-adaptor/review.yaml
    sha256: 23355739e64a804ff1aa824be5d08a5d3945e4c6ba2d778d6de435f3261af39c
    role: context
  - path: reviews/structured/20261219T233843Z-mitophagy-atg32-atg11/review.md
    sha256: b1f6c950b89809416afe8e058e20819f9f6bf15e75743f868b7acf99b4f082b4
    role: context
  - path: reviews/structured/20261219T233843Z-mitophagy-atg32-atg11/review.yaml
    sha256: 7da9a2a79763ca94ae87aa19c0be9f4f81895c98fe08046ee9c89436ff173cbb
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_mitophagy_trait.py
    sha256: 553c9fd3db7adf5884be8a1cce1c2946fee699b25c49238c9b5e383a2bd1384b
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
  - path: tests/test_add_mitophagy_trait.py
    sha256: 75773001eb53a942649324e771cfb62312aec36ec65a0bc29e51a28bb9b3d42f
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
  path: data/traits/physiology/mitophagy.yaml
  target_id: traitmech:000639
  label: mitophagy
  ownership_note: Check whether Atg8 connects the mitochondrial receptor to Atg11
    and which contacts the assays actually measure.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained UniProt audit checked the merged inventory with 625 uses
    and no findings. An offline comparison verified the added Atg8 example against
    its archived response.
  target_ids:
  - traitmech:000639
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000639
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
  - traitmech:000639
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
  - traitmech:000639
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 969 records with
    graphs.
  target_ids:
  - traitmech:000639
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 365 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000639
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_mitophagy_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000639
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000639
  command: just validate-strict data/traits/physiology/mitophagy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The two yeast examples remain unchanged.
  target_ids:
  - traitmech:000639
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
  - traitmech:000639
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The guarded trial passed strict validation, node and predicate checks,
    evidence checks and graph connectivity. One protein, three interactions and a
    scope clarification changed in one graph.
  target_ids:
  - traitmech:000639
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Matched eight excerpts to one abstract and two full-text articles. Compared
    the two structural cross-references and the taxon, sequence and entry metadata
    of Atg8.
  target_ids:
  - traitmech:000639
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered graph reproduces the six nodes and seven edges. The separate
    fission yeast graph and the discussion index are unchanged. Only the mitophagy
    row changed in the priority table.
  target_ids:
  - traitmech:000639
  command: .venv/bin/python $REVIEW_WORK/verify_products.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed. The source audit retained two earlier licensing
    warnings.
  target_ids:
  - traitmech:000639
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 120 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000639
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-proteins
  name: local proteins
  status: passed
  required: true
  summary: The maintained resolver read the archived UniProt response for P38182 offline.
    The report writer added one use and updated the reuse count on two other records.
    The inventory has no discrepancies.
  target_ids:
  - traitmech:000639
  command: .venv/bin/python $REVIEW_WORK/local_protein.py --apply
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
  - traitmech:000639
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Mitophagy retains a score of 6 and the same recommended action.
  target_ids:
  - traitmech:000639
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/mitophagy.yaml
  locator: mitophagy_atg32_atg11, protein mito_atg8 and three new interaction edges
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: The graph links two binding partners to the mitochondrial receptor. Its
    scope separates interactions in distinct assays from the formation of a complex
    in cells.
  snapshot_sha256: 326119172d0fcb22ce7d5d534ff125e8d154cf61fc03fca3e5c6b9a1e526dcd2
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261219T233843Z-mitophagy-atg32-atg11/review.yaml
  locator: Budding yeast initiation and mitochondrial turnover
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: The earlier review distinguishes the receptor and scaffold from bulk turnover.
    The Atg8 contact was present in text but lacked its own node and edges.
  snapshot_sha256: 7da9a2a79763ca94ae87aa19c0be9f4f81895c98fe08046ee9c89436ff173cbb
- evidence_id: peptide
  kind: primary_source
  reference: DOI:10.1074/jbc.M111.299917
  locator: Abstract, X-ray complex and interface perturbation
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: The authors report binding between an Atg32 peptide and Atg8. Changes at
    the interface impaired association with free Atg8 and reduced mitophagy.
  snapshot_sha256: a2756df6a7bade8beb77055ba4819cc011fc0f85688762d7bee000087b81f127
- evidence_id: separation
  kind: primary_source
  reference: DOI:10.1091/mbc.E11-02-0145
  locator: Results, Figures 2D and 3C, Supplemental Figures S3 and S5A
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: The S114A variant retained mitochondrial localization and an Atg8 two-hybrid
    signal. It recovered little Atg11 and failed to yield detectable reporter processing.
  snapshot_sha256: 003215e94b411d9edf9f34aaf1307e169cc4d5f931e534664a7ec524f92936a0
- evidence_id: puncta
  kind: primary_source
  reference: DOI:10.1091/mbc.E11-02-0145
  locator: Results describing Supplemental Figure S4
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: With endogenous Atg1 and Atg32 absent, the authors counted rim puncta in
    36.6% of cells expressing tagged wild-type Atg32, 4.5% with S114A and 2.0% with
    the double substitution.
  snapshot_sha256: 003215e94b411d9edf9f34aaf1307e169cc4d5f931e534664a7ec524f92936a0
- evidence_id: scaffold
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3000377
  locator: Results describing Figure S4B
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: In the reconstitution, Atg11 accumulated on membranes bearing Atg8. The
    comparison membranes lacked Atg8.
  snapshot_sha256: 32ddc7ce049e040943ff99acffe86cfb43510d5e0dba71944a994b87e30fd16b
- evidence_id: recruitment
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3000377
  locator: Results, Figure 5A and S4A to C captions
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: Atg11 enabled recruitment of an Atg32 fragment with a disrupted binding
    motif. The authors tested a second variant bearing a substitution that mimics
    phosphorylation. The assays in solution failed to confirm direct binding between
    receptor and scaffold.
  snapshot_sha256: 32ddc7ce049e040943ff99acffe86cfb43510d5e0dba71944a994b87e30fd16b
- evidence_id: atg8
  kind: database
  reference: source:uniprot:P38182-json
  locator: YBL078C, entry 213, sequence 1, references and 3VXW
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: The reviewed S288c entry maps chain A to Atg8 residues 1–116. The canonical
    sequence contains 117 residues. It cites PMID 22308029 for crystallography.
  snapshot_sha256: 28b258b5e4564bd1e58b6ab3fa3b967cc33ea10a8c80722bcf1718033228b4ae
- evidence_id: atg32
  kind: database
  reference: source:uniprot:P40458-json
  locator: P40458, YIL146C, entry 161, chain B of 3VXW
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: The receptor entry maps residues 85–90 to the structure. The chain cannot
    locate residue 114 in the assembled complex.
  snapshot_sha256: a3cfb611ba55b6b43f389356739eb694441b9bc0520f207f0d8d303a69820949
- evidence_id: atg11
  kind: database
  reference: source:uniprot:Q12527-json
  locator: YPR049C, entry 176, sequence 1
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: The reviewed scaffold entry identifies Atg11 in S288c and cites the receptor
    study.
  snapshot_sha256: 4d46308a4cf3f92b058240629640e559e8ebb5f80f9bd133d62c8ec10c0a48d7
- evidence_id: family
  kind: database
  reference: source:interpro:IPR004241-json
  locator: Family designation and name
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: The Atg8-like family is the generic node identity. The reviewed accession
    belongs to its yeast example.
  snapshot_sha256: c5149473f15a7afe7f11dc92da92c65e93c2b93f79bca667d9d830760ef954e5
- evidence_id: taxon
  kind: database
  reference: source:uniprot:taxonomy-559292-json
  locator: Strain name, rank and species parent
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: The protein reference taxon 559292 is a strain of species 4932, the canonical
    species example. The exact-taxon counter therefore remains zero.
  snapshot_sha256: 9ebcfe8a317cc0c25c329a3a6a7cc9eaa863bb2dfebe5eaff9a34628c6684810
- evidence_id: proteome
  kind: database
  reference: source:uniprot:UP000002311-json
  locator: UP000002311, assembly and organism
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: The S288c reference proteome uses GCA_000146045.2. The curated identifications
    do not establish exact sequences in tagged laboratory strains.
  snapshot_sha256: 8c920c3b3be88de74cd850e140e4f5dc6a5fbffd9630d719d6b319b2b2707d04
- evidence_id: inventory
  kind: record_content
  reference: research/mitophagy-contacts-sources-2026-12-27.json
  locator: Excerpt hashes, archived entries, scope and protein chain ranges
  accessed_at: '2026-12-27T04:33:22Z'
  support: supports
  summary: The inventory links eight passages and ten existing source objects to the
    contact comparison.
  snapshot_sha256: f965098e31ff8cc0510fbaa75bd19b2bdeaf51548e7ad255eafe957a7db8298d
assessments:
- assessment_id: identity
  area: identity
  topic: Which mechanism changed?
  outcome: supported
  summary: Only the budding yeast pathway gained new contacts. The fission yeast Atg43
    pathway retains its prior scope. Neither organism supplies a universal requirement.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - record
  - prior
- assessment_id: anchor
  area: grounding
  topic: Which part of the new node is species specific?
  outcome: supported
  summary: The family is taxon independent. The protein example uses P38182 from S288c
    with its original versions. The species and strain roles are explicit.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - atg8
  - family
  - taxon
  - proteome
- assessment_id: structure
  area: evidence
  topic: What did the crystal structure cover?
  outcome: supported
  summary: The receptor peptide spans six residues. The Atg8 chain ends one residue
    short of the reference length. The coverage comes from the two entry mappings.
    The structure cannot explain the effect of Atg32 residue 114 on scaffold recovery.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - peptide
  - atg8
  - atg32
- assessment_id: separable
  area: graph
  topic: Are receptor recognition and scaffold recruitment interchangeable?
  outcome: supported
  summary: The cellular variant retained a signal for Atg8 while losing most detectable
    association with Atg11. The scaffold brought a receptor fragment to vesicles when
    its direct Atg8 contact was impaired. The graph keeps the three interactions separate.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - separation
  - peptide
  - scaffold
  - recruitment
  - atg11
- assessment_id: measurement
  area: quantity
  topic: What did the punctum percentages count?
  outcome: supported
  summary: The denominator was cells expressing receptor constructs in a double deletion
    background. The prose refers to the vacuolar rim around one inconsistent use of
    vascular. The percentages cannot quantify the fraction of mitochondrial mass degraded.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - puncta
  - separation
- assessment_id: limits
  area: scope
  topic: What can reconstitution establish?
  outcome: supported
  summary: The model membrane experiment supports association under its assay conditions.
    A soluble receptor fragment differs from membrane-anchored Atg32 in a cell. The
    interaction predicate carries no claim about assembly order, fixed stoichiometry
    or sufficiency for turnover.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - scaffold
  - recruitment
  - record
  - prior
- assessment_id: coverage
  area: consistency
  topic: Did the update preserve the earlier mechanisms?
  outcome: supported
  summary: All prior nodes, edges and evidence remain. Each yeast graph is connected
    on its own. Two record-level components preserve the distinct yeast mechanisms.
  target_ids:
  - traitmech:000639
  evidence_ids:
  - record
  - prior
  - inventory
findings: []
actions: []
links:
- research/mitophagy-contacts-sources-2026-12-27.json
- research/mitophagy-contacts-research-2026-12-27.md
- history/records/mitophagy/2026-12-27T042639Z-codex-d5721d.yaml
- reviews/structured/20261219T233843Z-mitophagy-atg32-atg11/review.yaml
limitations:
- The Kondo-Okamoto source was an abstract. The two UniProt entries gave chain ranges.
  The structure coordinates and original diffraction data were outside this check.
- The comparison uses published Results and captions. Original panels, supplemental
  images, raw fluorescence measurements and laboratory stock sequences were not rechecked.
- Binding to a receptor peptide and recruitment to artificial membranes cannot establish
  the order or stoichiometry of contacts in living cells. A signal in a two-hybrid
  assay need not mean equal affinity.
tags:
- microbiology
- mitophagy
- yeast
```
