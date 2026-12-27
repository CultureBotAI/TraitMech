# How does yeast Rpl12 bind Atg8 and Atg11?

- Review: 20261227T044708Z-ribophagy-rpl12-contacts
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T04:38:41Z
- Finished UTC: 2026-12-27T04:47:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Purified protein assays support separate Rpl12 contacts with Atg8 and Atg11. The archived protein lists also contain Rpl12 peptides in the control and variant samples. The record now explains why the screen alone cannot establish specificity.

## Scope And Provenance

Review the Rpl12 contacts and the interpretation of the three protein lists.

Selection: The existing adaptor graph named the partners in prose. The prior strain review left the protein sheets unassessed.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6df72128a20a3c71a47d11d2e649d30697338505.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000641 | data/traits/physiology/ribophagy.yaml | maintained | ribophagy |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000641 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000641 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000641 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000641 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000641 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000641 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000641 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000641 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000641 | The maintained UniProt audit checked the merged inventory with 627 uses and no findings. An offline comparison verified the added Atg8 and Atg11 examples against their archived responses. |
| ground nodes | passed | True | traitmech:000641 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000641 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000641 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000641 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000641 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000641 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000641 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000641 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000641 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000641 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000641 | The dashboard reflects the new curation timestamp and 969 records with graphs. |
| focused tests | passed | True | traitmech:000641 | All 365 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000641 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000641 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000641 | The structural canonical example audit passed with live resolution disabled. The BY4741 reporter example remains unchanged. |
| discussion and provenance tests | passed | True | traitmech:000641 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000641 | The guarded trial passed strict validation, node and predicate checks, evidence checks and graph connectivity. Two protein examples and two contacts extend one graph. A source note now accounts for Rpl12 detection in the control. |
| source check | passed | True | traitmech:000641 | Verified six excerpts and both interaction partners. Mapped all Rpl12 peptides in the three protein lists to the reference and reproduced the reported coverage. |
| product comparison | passed | True | traitmech:000641 | The rendered graph reproduces the six nodes and five edges. The separate 60S ubiquitin graph and the discussion index are unchanged. Only the ribophagy row changed in the priority table. |
| qc | passed | True | traitmech:000641 | Full offline QC passed. The source audit retained two earlier licensing warnings. |
| committed inputs | passed | True | traitmech:000641 | The 121 recorded inputs matched their Git blobs. |
| local proteins | passed | True | traitmech:000641 | The maintained resolver read the archived responses for P38182 and Q12527 offline. The report writer added both uses and adjusted their reuse counts. The inventory has no discrepancies. |
| Corpus priority tests | failed | False | traitmech:000641 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000641 | Rebuilt the prior and edited queues and dashboards. Both reproduce the same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows are flagged in each. Ribophagy retains a score of 6 and the same recommended action. |

## Scientific And Domain Assessments

### What changed in the phenotype?

identity: supported. Targets: traitmech:000641.

The definition and reporter example are unchanged. The added contacts concern the Rpl12 receptor mechanism alone.

### Which entries represent the partners?

grounding: supported. Targets: traitmech:000641.

Both family identifiers describe whole proteins. The reviewed Atg8 and Atg11 entries supply taxon-specific examples with separate evidence for their roles.

### Do the peptide counts reproduce the displayed coverage?

quantity: supported. Targets: traitmech:000641.

The peptide unions cover 24, 97 and 55 of 165 positions. Rounding gives 15%, 59% and 33%. Only Table 2 matches the Rpl12 row in Extended Data Figure 1a. The presence of peptides in the other samples rules out a simple presence or absence test.

### Which results support Atg8 binding?

evidence: supported. Targets: traitmech:000641.

The purified protein comparisons support contact independently of the strain list. The cross-linked peptides span residues 17–40 of Rpl12a and 36–47 of Atg8. The latter ends before Y49 and L50. Neither span distinguishes the two Rpl12 gene products.

### Can both contacts be assigned the same regulatory requirement?

graph: supported. Targets: traitmech:000641.

Atg11 association changes in yeast while the Rpl12 serine variant retains binding to isolated CC4. The graph represents the contact and leaves the molecular basis of regulation open.

### Do the assays demonstrate simultaneous binding?

scope: supported. Targets: traitmech:000641.

Each interaction has separate experimental support. Neither the screen nor the pairwise tests establish a ternary complex or its assembly order in yeast.

### How does this change affect the other mechanism?

consistency: supported. Targets: traitmech:000641.

The original nodes and edges remain. The separate 60S graph is unchanged. Neither interaction adds a causal link between the two mechanisms.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/ribophagy.yaml; Rpl12 receptor graph and Chen et al. evidence note | supports | Atg8 and Atg11 now have separate protein examples and interaction edges. The evidence note distinguishes the protein screen from binding tests. |
| prior | reviews/structured/20261227T021554Z-ribophagy-large-subunit/review.yaml; Regulation of the 60S subunit | supports | The separate ubiquitin graph remains intact. Its subunit turnover assays do not establish an order of events relative to Rpl12 binding. |
| earlier | reviews/structured/20261214T052754Z-ribophagy-rpl12-adaptor/review.yaml; Rpl12 adaptor and reporter processing | supports | The first review covered the yeast receptor, depletion and rescue evidence. Its assessment of supplemental yeast strains preceded the present check of the protein lists. |
| screen | DOI:10.1038/s41556-024-01598-2; Supplementary Tables 1–3, rows 596, 1343 and 823 respectively | supports | All three sheets contain P0CX53. The protein rows report 2, 8 and 4 peptides and 3, 40 and 8 peptide-spectrum matches, respectively. |
| baits | DOI:10.1038/s41556-024-01598-2; Publisher description of Supplementary Tables 1–3 and 5 | supports | The publisher identifies GST, GST–Atg8 and the Y49A/L50A fusion in that order. Table 5 identifies yeast strains. |
| stocks | DOI:10.1038/s41556-024-01598-2; Table 5, YT2–YT10 and YT25 | supports | YT2 and YT3 lack a written atg8 deletion in the stock list. YT5 lists an atg11 deletion alongside the variant Rpl12 construct. YT6–YT10 list full-length or truncated Atg11. YT25 carries the Rpl10 reporter. |
| direct | DOI:10.1038/s41556-024-01598-2; Figure 1c–k, Results and legend on PDF pages 2–3 | supports | Two-hybrid and co-precipitation assays support association. Purified protein comparisons, including untagged Atg8, resolve a contact sensitive to changes at Rpl12 positions 3 and 21. |
| spans | DOI:10.1038/s41556-024-01598-2; Extended Data Figure 1a and n, PDF pages 23–24 | supports | The Rpl12 row displays eight peptides and 59 percent coverage. Panel n gives a cross-linked peptide pair. The sequence match locates two segments without specifying a pair of reacting side chains. |
| scaffold | DOI:10.1038/s41556-024-01598-2; Extended Data Figure 1c–e and Results for Figure 3p and Extended Data Figure 4k | supports | The authors describe contact with isolated CC4. They report weaker association of the two-serine variant with Atg11 in cells despite retained binding to CC4 in vitro. |
| rpl12 | source:uniprot:P0CX53-json; YEL054C, entry 110, sequence 1 | supports | The sequence has 165 residues. All listed Rpl12 peptides match it, including peptides with overlapping spans. |
| atg8 | source:uniprot:P38182-json; YBL078C, entry 213, sequence 1 | supports | The 117-residue Atg8 reference contains the reported peptide at residues 36–47. |
| atg11 | source:uniprot:Q12527-json; YPR049C, entry 176, sequence 1 | supports | The scaffold reference has 1178 residues. The study compared tagged constructs and isolated fragments. |
| family8 | source:interpro:IPR004241-json; Family name and accession | supports | The Atg8 family covers the protein. Its membership alone cannot establish binding to Rpl12. |
| family11 | source:interpro:IPR040040-json; Family name and accession | supports | The Atg11 family identifies a scaffold, with the interaction evidence supplied by the paper. |
| taxon | source:uniprot:taxonomy-559292-json; S288c and parent species | supports | The reference belongs to Saccharomyces cerevisiae. The BY4741 stock label remains at species scope. |
| proteome | source:uniprot:UP000002311-json; UP000002311 and the yeast assembly | supports | Both new examples use the S288c reference proteome. |
| inventory | research/ribophagy-contacts-sources-2026-12-27.json; Sequence matches, master rows, evidence hashes and references | supports | The inventory records all six excerpt checks and the protein rows used to recompute sequence coverage. |

## Limits And Additional Notes

- The exact production stage of the archived PDF remains uncertain. The publisher supplied the table descriptions and workbook.
- The screen reports identifications. Coverage was recomputed from listed peptides. No independent spectra search, raw gel quantification, enrichment statistics or affinity estimate was attempted.
- Reference sequences cannot authenticate the plasmids or strains. Table 5 leaves the reported atg8 deletion in Figure 1e unresolved.
- Separate contacts do not establish a ternary complex. The experiments on phosphorylation leave the molecular basis of the cellular effect open.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T044708Z-ribophagy-rpl12-contacts
kind: record
repository: CultureBotAI/TraitMech
title: How does yeast Rpl12 bind Atg8 and Atg11?
started_at: '2026-12-27T04:38:41Z'
finished_at: '2026-12-27T04:47:08Z'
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
summary: Purified protein assays support separate Rpl12 contacts with Atg8 and Atg11.
  The archived protein lists also contain Rpl12 peptides in the control and variant
  samples. The record now explains why the screen alone cannot establish specificity.
scope:
  description: Review the Rpl12 contacts and the interpretation of the three protein
    lists.
  selection: The existing adaptor graph named the partners in prose. The prior strain
    review left the protein sheets unassessed.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000641
  exclusions:
  - target: Separate 60S ubiquitin pathway
    reason: Unchanged and covered in the preceding review.
  - target: Raw mass spectra and native complex structure
    reason: The inspected evidence provides peptide identifications and separate binding
      tests.
source:
  git_revision: 6df72128a20a3c71a47d11d2e649d30697338505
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
    sha256: c681188e56501530ec7c99f5d88f560d421de4be792b7cb30b124176b9d8db67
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
    sha256: f43a6faeac9d6d6a4037d29fd3153146afc12fcc5840bf58ef47c7a57c540da7
    role: context
  - path: data/traits/physiology/aggrephagy.yaml
    sha256: 53bc2a3798884c8bc18a0ceb7a3e72c529f65248c51321de64e7b9490bd74848
    role: context
  - path: data/traits/physiology/autophagy.yaml
    sha256: 8f25b824fc48309ec42542922a02ee2db2400038f1a32ba79a61c84ca977d756
    role: context
  - path: data/traits/physiology/ribophagy.yaml
    sha256: 3e409640350fb70e6d3be05039ccd8201ddea100dfe4397cfc1142471fab9b97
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
  - path: history/records/ribophagy/2026-10-06T120038Z-codex-26fef7.yaml
    sha256: 1343612a230626e468299080c5b35f8b09dbeb5ec1ea80b00832ebc7913625bd
    role: context
  - path: history/records/ribophagy/2026-12-14T050646Z-codex-b84349.yaml
    sha256: bb5a0cc61765908f0d5f6911067426c6523e38cb49b1df307ba3a9802d9da955
    role: context
  - path: history/records/ribophagy/2026-12-27T020926Z-codex-4b048b.yaml
    sha256: 6dd2994a1bf3294c5c1a7213a93e09876d59d5d8979761e799631f72fb9eef04
    role: context
  - path: history/records/ribophagy/2026-12-27T044031Z-codex-30bebe.yaml
    sha256: 6088a8237ec6131359ff0edd89f31385e27a02e0c971393b502e727ae837be02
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
    sha256: 512f6ed387a528abe940dfa53af9aaac0d6b8d78f7f0e96acbb463666d1ed2e4
    role: context
  - path: pages/category/ecology.html
    sha256: 526b37219c2a1d82391a90ea407169cac49ebda255d6746c206ed5fc91a5f3dd
    role: context
  - path: pages/category/environment.html
    sha256: 446be598c716fc49bf1e61f191055eea6914fdc5e4457071cef24eada77c9e90
    role: context
  - path: pages/category/genomics.html
    sha256: d2bec99371e1c89cac36dcde90c64761059f9c9b989ec188df4458d5571ac62a
    role: context
  - path: pages/category/metabolism.html
    sha256: a85df62c8327f750e3642a52355ef49f8cd0c7fce18c32415d6ee7245fc4dd76
    role: context
  - path: pages/category/morphology.html
    sha256: 929e59599b765b99beb044e462859d16e64ea8623cb54c9b8528caa339e2c20f
    role: context
  - path: pages/category/observation.html
    sha256: 0bba1fe968c68e5d332cfa0177e03ef57c958c07bfecd9e3eedd9f8666be6297
    role: context
  - path: pages/category/other.html
    sha256: ef9693dbec25206a59b9c341cb99693d7634a3d9ad8820ce9487e08ec653639a
    role: context
  - path: pages/category/physiology.html
    sha256: 1d0926390730ae4c1c2932fbee5f5ec2de83b0dfdf415eaf24729a924bf4b8ca
    role: context
  - path: pages/category/quantitative_property.html
    sha256: a3a8bcb78e9cf95a26299980a6925b69476d9c1d8e3d1672fafa4d8c205f0b14
    role: context
  - path: pages/category/upper.html
    sha256: 6f806dd470f5ce6fb21e92db8f407463f0dff65b77b303846da2156a670ffea2
    role: context
  - path: pages/data/traits.json
    sha256: c34c421967f572e56e33a823fd7ebbd900a33d702dd2d09aa46130819e289c66
    role: context
  - path: pages/graph.html
    sha256: 05b3e9519546ad407e6aaf37f111d4221fd05d11b707c11101015d4d8463fe40
    role: context
  - path: pages/index.html
    sha256: 0fe4ef1cecbc07297702187a628da59251cd264ed37d14a00604f636f83ebad7
    role: context
  - path: pages/map.html
    sha256: e28c02aab0317678a5d9638625019c2ece82d2d92f07adc3bc463ac4bb9e7f28
    role: context
  - path: pages/sequence-map.html
    sha256: c6c7562f142d7143f59116e25fd59cb6952a4274463e55c7f3aa95f2050134db
    role: context
  - path: pages/traits/physiology/ribophagy.html
    sha256: e59578fbe07725da9976da97d5aeb1750236e287064777e548b5ca7954b1e1ae
    role: context
  - path: pages/umap.html
    sha256: 78b7e54520fc94fbc63795dacae1a5bf5509f4f2d4ad8db38bde8f97fe464357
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
    sha256: 7bff1857e6b4420efe6f4d3dc27099a2dbfb2a4fbb040a8ff70acbc75a3359b4
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: f29da91e5485eacba98dd5c1f4cf8ee804c4c5a049b62c31f6d702b800bdb79f
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c3e51d72ed2b177340a18a43a1362e63998d2f7b3abe795e4dee53b191604d5e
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
    sha256: 4e4460d2106712a4ab9d78eeda8059cb5794413b230cddda91ca5f3183388859
    role: context
  - path: research/aggrephagy-causal-sources-2026-12-13.json
    sha256: 063eae43e7cf7650b4dfaa1d6c941f22caf08e8d666fbd84ee118010814412be
    role: context
  - path: research/mitophagy-causal-sources-2026-12-19.json
    sha256: a3a04764ccbcb1725f3817b42eea4e222f0e50c46903666bc714d7f946f10f2c
    role: context
  - path: research/ribophagy-causal-research-2026-12-14.md
    sha256: 3be0190523b727cd68384dc3b135d1933c2bb9b669a287123aaa82b1a3099dbf
    role: context
  - path: research/ribophagy-causal-sources-2026-12-14.json
    sha256: 4609bb19a687edf6a207ac2c485ec97c0a3a36b46e3a02c8cab8c6d1fa2b7bf8
    role: context
  - path: research/ribophagy-contacts-research-2026-12-27.md
    sha256: 8650064a152b59b00c6158be9458849fbdf36e4a2a2ead886b052a5f6f42fd04
    role: context
  - path: research/ribophagy-contacts-sources-2026-12-27.json
    sha256: ead958f083cbe04188a55cfd1bafffedb70e93f121d249f4f1d5d65e5a3c2d31
    role: context
  - path: research/ribophagy-ubiquitin-research-2026-12-27.md
    sha256: c67d3c6d94fd3fda50d60de50fb8182d73dedfcd363ac3d1610ef8d4de5d6cb8
    role: context
  - path: research/ribophagy-ubiquitin-sources-2026-12-27.json
    sha256: bbb736ee69759e4f6cbdc84852ada108f3c884e3f77d5482acca0c2eda1ae9bb
    role: context
  - path: reviews/structured/20261214T052754Z-ribophagy-rpl12-adaptor/review.yaml
    sha256: 01d96eb3de41c75de116087b7adbfddaab3eb0f7e4e55c7392a031d704e33336
    role: context
  - path: reviews/structured/20261227T021554Z-ribophagy-large-subunit/review.md
    sha256: c97e77093972664d8a72b1c6b2ce07d74bc1e1b33df5fa0161c3cccb7d0c3a8d
    role: context
  - path: reviews/structured/20261227T021554Z-ribophagy-large-subunit/review.yaml
    sha256: bedc20e2708bd5ba60862ebd863c059e458f40640defa9257da651f7d8824e91
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_ribophagy_trait.py
    sha256: f69f39f6387ba7ff4aae412a40d809eacfbdcf68d90c9b90fef1083295151eb7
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
  - path: tests/test_add_ribophagy_trait.py
    sha256: 2eb9c3677a642c3527a96ed0f4118c604c2e24b5adb66c503ebe8b3af44279fb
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
  path: data/traits/physiology/ribophagy.yaml
  target_id: traitmech:000641
  label: ribophagy
  ownership_note: Check which autophagy proteins bind yeast Rpl12 and which experiments
    address ribosome turnover.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The maintained UniProt audit checked the merged inventory with 627 uses
    and no findings. An offline comparison verified the added Atg8 and Atg11 examples
    against their archived responses.
  target_ids:
  - traitmech:000641
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000641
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
  - traitmech:000641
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
  - traitmech:000641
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
  - traitmech:000641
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
  - traitmech:000641
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
    tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py tests/test_ground_causal_predicates.py
    tests/test_audit_canonical_examples.py tests/test_physical_mechanism.py tests/test_pathway_context_links.py
    tests/test_audit_evidence_snippets.py tests/test_audit_causal_graphs.py tests/test_audit_graph_protein_taxa.py
    tests/test_validate_strict.py tests/test_write_validated_round_trip.py tests/test_qc_dashboard_artifacts.py
    tests/test_readme_artifacts.py tests/test_audit_proposals.py tests/test_render_trait_pages.py
    tests/test_add_ribophagy_trait.py
  exit_code: 0
  expected_exit_code: 0
- check_id: history-recheck
  name: history recheck
  status: passed
  required: true
  summary: History validation found zero invalid links.
  target_ids:
  - traitmech:000641
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000641
  command: just validate-strict data/traits/physiology/ribophagy.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The BY4741 reporter example remains unchanged.
  target_ids:
  - traitmech:000641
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
  - traitmech:000641
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The guarded trial passed strict validation, node and predicate checks,
    evidence checks and graph connectivity. Two protein examples and two contacts
    extend one graph. A source note now accounts for Rpl12 detection in the control.
  target_ids:
  - traitmech:000641
  command: .venv/bin/python $REVIEW_WORK/curate.py test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Verified six excerpts and both interaction partners. Mapped all Rpl12 peptides
    in the three protein lists to the reference and reproduced the reported coverage.
  target_ids:
  - traitmech:000641
  command: .venv/bin/python $REVIEW_WORK/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The rendered graph reproduces the six nodes and five edges. The separate
    60S ubiquitin graph and the discussion index are unchanged. Only the ribophagy
    row changed in the priority table.
  target_ids:
  - traitmech:000641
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
  - traitmech:000641
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 121 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000641
  command: .venv/bin/python $REVIEW_WORK/inspect_final.py --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-proteins
  name: local proteins
  status: passed
  required: true
  summary: The maintained resolver read the archived responses for P38182 and Q12527
    offline. The report writer added both uses and adjusted their reuse counts. The
    inventory has no discrepancies.
  target_ids:
  - traitmech:000641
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
  - traitmech:000641
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Rebuilt the prior and edited queues and dashboards. Both reproduce the
    same two failed assertions at lines 96 and 148. The same 20 pH and salinity rows
    are flagged in each. Ribophagy retains a score of 6 and the same recommended action.
  target_ids:
  - traitmech:000641
  command: .venv/bin/python $REVIEW_WORK/priority_comparison.py --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/ribophagy.yaml
  locator: Rpl12 receptor graph and Chen et al. evidence note
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: Atg8 and Atg11 now have separate protein examples and interaction edges.
    The evidence note distinguishes the protein screen from binding tests.
  snapshot_sha256: 3e409640350fb70e6d3be05039ccd8201ddea100dfe4397cfc1142471fab9b97
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261227T021554Z-ribophagy-large-subunit/review.yaml
  locator: Regulation of the 60S subunit
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: The separate ubiquitin graph remains intact. Its subunit turnover assays
    do not establish an order of events relative to Rpl12 binding.
  snapshot_sha256: bedc20e2708bd5ba60862ebd863c059e458f40640defa9257da651f7d8824e91
- evidence_id: earlier
  kind: prior_review
  reference: reviews/structured/20261214T052754Z-ribophagy-rpl12-adaptor/review.yaml
  locator: Rpl12 adaptor and reporter processing
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: The first review covered the yeast receptor, depletion and rescue evidence.
    Its assessment of supplemental yeast strains preceded the present check of the
    protein lists.
  snapshot_sha256: 01d96eb3de41c75de116087b7adbfddaab3eb0f7e4e55c7392a031d704e33336
- evidence_id: screen
  kind: primary_source
  reference: DOI:10.1038/s41556-024-01598-2
  locator: Supplementary Tables 1–3, rows 596, 1343 and 823 respectively
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: All three sheets contain P0CX53. The protein rows report 2, 8 and 4 peptides
    and 3, 40 and 8 peptide-spectrum matches, respectively.
  snapshot_sha256: 0111fab10ba89f13a4e4f0055618ebb0fb8a940b972aae75d78174d1036fc935
- evidence_id: baits
  kind: primary_source
  reference: DOI:10.1038/s41556-024-01598-2
  locator: Publisher description of Supplementary Tables 1–3 and 5
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: The publisher identifies GST, GST–Atg8 and the Y49A/L50A fusion in that
    order. Table 5 identifies yeast strains.
  snapshot_sha256: 85138537291d84a411d83accfb91e8ba35d96d8d2cc5f56034ee2f820808ae62
- evidence_id: stocks
  kind: primary_source
  reference: DOI:10.1038/s41556-024-01598-2
  locator: Table 5, YT2–YT10 and YT25
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: YT2 and YT3 lack a written atg8 deletion in the stock list. YT5 lists an
    atg11 deletion alongside the variant Rpl12 construct. YT6–YT10 list full-length
    or truncated Atg11. YT25 carries the Rpl10 reporter.
  snapshot_sha256: 0111fab10ba89f13a4e4f0055618ebb0fb8a940b972aae75d78174d1036fc935
- evidence_id: direct
  kind: primary_source
  reference: DOI:10.1038/s41556-024-01598-2
  locator: Figure 1c–k, Results and legend on PDF pages 2–3
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: Two-hybrid and co-precipitation assays support association. Purified protein
    comparisons, including untagged Atg8, resolve a contact sensitive to changes at
    Rpl12 positions 3 and 21.
  snapshot_sha256: aed981ef9b663a1af14807954b7c4bafa1a1610113a6412c448e51bf968ce7bf
- evidence_id: spans
  kind: primary_source
  reference: DOI:10.1038/s41556-024-01598-2
  locator: Extended Data Figure 1a and n, PDF pages 23–24
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: The Rpl12 row displays eight peptides and 59 percent coverage. Panel n
    gives a cross-linked peptide pair. The sequence match locates two segments without
    specifying a pair of reacting side chains.
  snapshot_sha256: aed981ef9b663a1af14807954b7c4bafa1a1610113a6412c448e51bf968ce7bf
- evidence_id: scaffold
  kind: primary_source
  reference: DOI:10.1038/s41556-024-01598-2
  locator: Extended Data Figure 1c–e and Results for Figure 3p and Extended Data Figure
    4k
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: The authors describe contact with isolated CC4. They report weaker association
    of the two-serine variant with Atg11 in cells despite retained binding to CC4
    in vitro.
  snapshot_sha256: aed981ef9b663a1af14807954b7c4bafa1a1610113a6412c448e51bf968ce7bf
- evidence_id: rpl12
  kind: database
  reference: source:uniprot:P0CX53-json
  locator: YEL054C, entry 110, sequence 1
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: The sequence has 165 residues. All listed Rpl12 peptides match it, including
    peptides with overlapping spans.
  snapshot_sha256: e2327e588f85d5b67ceebb228e7dc9bf94d9f8407234539ebb289e557c76db9f
- evidence_id: atg8
  kind: database
  reference: source:uniprot:P38182-json
  locator: YBL078C, entry 213, sequence 1
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: The 117-residue Atg8 reference contains the reported peptide at residues
    36–47.
  snapshot_sha256: 28b258b5e4564bd1e58b6ab3fa3b967cc33ea10a8c80722bcf1718033228b4ae
- evidence_id: atg11
  kind: database
  reference: source:uniprot:Q12527-json
  locator: YPR049C, entry 176, sequence 1
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: The scaffold reference has 1178 residues. The study compared tagged constructs
    and isolated fragments.
  snapshot_sha256: 4d46308a4cf3f92b058240629640e559e8ebb5f80f9bd133d62c8ec10c0a48d7
- evidence_id: family8
  kind: database
  reference: source:interpro:IPR004241-json
  locator: Family name and accession
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: The Atg8 family covers the protein. Its membership alone cannot establish
    binding to Rpl12.
  snapshot_sha256: c5149473f15a7afe7f11dc92da92c65e93c2b93f79bca667d9d830760ef954e5
- evidence_id: family11
  kind: database
  reference: source:interpro:IPR040040-json
  locator: Family name and accession
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: The Atg11 family identifies a scaffold, with the interaction evidence supplied
    by the paper.
  snapshot_sha256: b42504315ac4ada43608ff13b6cab99587d03219f1ae9314449949a502546d63
- evidence_id: taxon
  kind: database
  reference: source:uniprot:taxonomy-559292-json
  locator: S288c and parent species
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: The reference belongs to Saccharomyces cerevisiae. The BY4741 stock label
    remains at species scope.
  snapshot_sha256: 9ebcfe8a317cc0c25c329a3a6a7cc9eaa863bb2dfebe5eaff9a34628c6684810
- evidence_id: proteome
  kind: database
  reference: source:uniprot:UP000002311-json
  locator: UP000002311 and the yeast assembly
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: Both new examples use the S288c reference proteome.
  snapshot_sha256: 8c920c3b3be88de74cd850e140e4f5dc6a5fbffd9630d719d6b319b2b2707d04
- evidence_id: inventory
  kind: record_content
  reference: research/ribophagy-contacts-sources-2026-12-27.json
  locator: Sequence matches, master rows, evidence hashes and references
  accessed_at: '2026-12-27T04:47:08Z'
  support: supports
  summary: The inventory records all six excerpt checks and the protein rows used
    to recompute sequence coverage.
  snapshot_sha256: ead958f083cbe04188a55cfd1bafffedb70e93f121d249f4f1d5d65e5a3c2d31
assessments:
- assessment_id: identity
  area: identity
  topic: What changed in the phenotype?
  outcome: supported
  summary: The definition and reporter example are unchanged. The added contacts concern
    the Rpl12 receptor mechanism alone.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - record
  - prior
  - earlier
- assessment_id: anchor
  area: grounding
  topic: Which entries represent the partners?
  outcome: supported
  summary: Both family identifiers describe whole proteins. The reviewed Atg8 and
    Atg11 entries supply taxon-specific examples with separate evidence for their
    roles.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - atg8
  - atg11
  - family8
  - family11
  - taxon
  - proteome
- assessment_id: screen-counts
  area: quantity
  topic: Do the peptide counts reproduce the displayed coverage?
  outcome: supported
  summary: The peptide unions cover 24, 97 and 55 of 165 positions. Rounding gives
    15%, 59% and 33%. Only Table 2 matches the Rpl12 row in Extended Data Figure 1a.
    The presence of peptides in the other samples rules out a simple presence or absence
    test.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - screen
  - baits
  - spans
  - rpl12
  - inventory
- assessment_id: contact
  area: evidence
  topic: Which results support Atg8 binding?
  outcome: supported
  summary: The purified protein comparisons support contact independently of the strain
    list. The cross-linked peptides span residues 17–40 of Rpl12a and 36–47 of Atg8.
    The latter ends before Y49 and L50. Neither span distinguishes the two Rpl12 gene
    products.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - direct
  - spans
  - stocks
  - rpl12
  - atg8
- assessment_id: separable
  area: graph
  topic: Can both contacts be assigned the same regulatory requirement?
  outcome: supported
  summary: Atg11 association changes in yeast while the Rpl12 serine variant retains
    binding to isolated CC4. The graph represents the contact and leaves the molecular
    basis of regulation open.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - scaffold
  - direct
  - record
- assessment_id: limits
  area: scope
  topic: Do the assays demonstrate simultaneous binding?
  outcome: supported
  summary: Each interaction has separate experimental support. Neither the screen
    nor the pairwise tests establish a ternary complex or its assembly order in yeast.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - scaffold
  - direct
  - screen
  - stocks
- assessment_id: coverage
  area: consistency
  topic: How does this change affect the other mechanism?
  outcome: supported
  summary: The original nodes and edges remain. The separate 60S graph is unchanged.
    Neither interaction adds a causal link between the two mechanisms.
  target_ids:
  - traitmech:000641
  evidence_ids:
  - record
  - prior
  - inventory
findings: []
actions: []
links:
- research/ribophagy-contacts-sources-2026-12-27.json
- research/ribophagy-contacts-research-2026-12-27.md
- history/records/ribophagy/2026-12-27T044031Z-codex-30bebe.yaml
- reviews/structured/20261227T021554Z-ribophagy-large-subunit/review.yaml
limitations:
- The exact production stage of the archived PDF remains uncertain. The publisher
  supplied the table descriptions and workbook.
- The screen reports identifications. Coverage was recomputed from listed peptides.
  No independent spectra search, raw gel quantification, enrichment statistics or
  affinity estimate was attempted.
- Reference sequences cannot authenticate the plasmids or strains. Table 5 leaves
  the reported atg8 deletion in Figure 1e unresolved.
- Separate contacts do not establish a ternary complex. The experiments on phosphorylation
  leave the molecular basis of the cellular effect open.
tags:
- microbiology
- ribophagy
- yeast
```
