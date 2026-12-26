# Which organisms have direct evidence of Leu-Gly arylamidase activity?

- Review: 20261226T201040Z-leugly-source-organisms
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T20:02:03Z
- Finished UTC: 2026-12-26T20:10:40Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

A marine type strain and a yeast preparation have positive results. The activity in IFO 1466 cannot be assigned to a reference strain protein. The controls leave the order of cleavage unresolved.

## Scope And Provenance

Assess the two positive sources, resolve the organisms at the supported rank and check the basis for a graph.

Selection: The prior record cited these primary observations without separate examples. Their surviving source pages allow strain and reporter checks.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 1ae9770975dd73d03bf83205396489c09d1b643d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000178 | data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml | maintained | leucyl glycine arylamidase activity |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000178 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000178 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000178 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000178 | The incremental audit reused the checked inventory. The reviewed record introduces no protein or accession. |
| ground nodes | passed | True | traitmech:000178 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000178 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000178 | The maintained command completed successfully. |
| validate history | passed | True | traitmech:000178 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000178 | The maintained validator passed with explicit local ontology paths. It reported 362 canonical matches, one synonym, one exception and 122 entries without an adapter. The correspondence policies, targets and exceptions were unchanged. |
| audit writers | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen qc dashboard | passed | True | traitmech:000178 | The dashboard reflects the new curation timestamp and 963 records with graphs. |
| focused tests | passed | True | traitmech:000178 | All 343 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation, guarded writes, proposal citations and rendered pages. |
| history recheck | passed | True | traitmech:000178 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000178 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000178 | The structural canonical example audit passed with live resolution disabled. The local taxonomy comparison is recorded separately. |
| discussion and provenance tests | passed | True | traitmech:000178 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000178 | The private candidate, validated file round trip and checks for connectivity, grounding, example structure, excerpts and discussion anchors passed. The definition, hierarchy and supporting quotations are unchanged. |
| source check | passed | True | traitmech:000178 | Matched the archive identifiers, reaction row and article references. The scanned yeast table required manual inspection. Checked the individual Olleya positives and the type strain against page 1560. |
| product comparison | passed | True | traitmech:000178 | The new examples and evidence appear on the page. Priority data changed only in the example count for this trait. The graph audit remained unchanged. |
| qc | passed | True | traitmech:000178 | Full QC passed. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000178 | The 117 recorded inputs matched their Git blobs. |
| local taxonomy | passed | True | traitmech:000178 | Both added labels match the NCBI Taxonomy ontology from 12 July 2026. All 947 example IDs resolved. The same 91 label warnings occur on other records before and after this change. |

## Scientific And Domain Assessments

### Which test matches the record?

identity: supported. Targets: traitmech:000178.

A named Leu-Gly arylamide result directly addresses this trait. Leucine and glycine tests in the same list are separate observations.

### Which marine isolate was positive?

grounding: supported. Targets: traitmech:000178.

The type designation and the taxonomic synonym agree on CAM030 and CIP 108537. The collection numbers describe one strain.

### What did the yeast study measure?

evidence: supported. Targets: traitmech:000178.

The species example retains the reported IFO strain designation. The proportion compares activities in a preparation, without measuring a fraction consumed or a rate in intact cells.

### Can a database entry supply the enzyme?

scope: supported. Targets: traitmech:000178.

No isolate-specific protein follows from a genome listing, a page title or a reference strain.

### Did the preparation release intact Leu-Gly?

graph: unknown. Targets: traitmech:000178.

The single-residue control concerns arginine. A two-residue Gly-Gly result cannot settle the fate of Gly attached to the reporter after hypothetical loss of leucine. The protein and the cleavage order remain open.

## Findings

### catalyst: Leu-Gly activity is measured but the responsible enzyme remains unresolved

major / open / confirmed; issue key: leucyl-glycine-arylamidase-activity-causal-graph-source-gap.

The two newly identified sources support organism examples. They supply no verified protein for the exact substrate with evidence that distinguishes intact dipeptide release from successive cleavage.

## Recommended Actions And Acceptance Checks

### check-enzyme

Review direct evidence that assigns Leu-Gly arylamide turnover and its products to an identified microbial enzyme.

- Verify the protein and strain against the exact reporter in the primary study.
- Base the order of cleavage on product evidence and support each causal link in the same context.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml; Definition, evidence, organism examples and open protein question | supports | The class concerns the Leu-Gly arylamide. Its broad phenotype parent, synonyms and proposed status remain unchanged. |
| prior | reviews/structured/20261226T133629Z-leucyl-glycine-reporter/review.yaml; Assessment of reporter activity and cleavage route | context_only | The earlier comparison identified activity and left the protein open. This review checks the source organisms and the scope of the controls. |
| panel | DOI:10.1099/ijsem.0.006017; Table 3, leucyl glycine arylamidase row | supports | Both A. indicium isolates are positive. That observation supports the original example under its own panel conditions. |
| marine | DOI:10.1099/ijs.0.63642-0; Pages 1558 and 1560, tests and type strain | supports | The CAM030 description lists separate positives for the dipeptide and individual amino acid tests. All three culture designations on page 1560 represent one isolate. |
| names | https://raw.githubusercontent.com/thackmann/MicrobeDecoder/ff90e9aa63ae7c9c54b6e010feba3c0424d35a37/Database/LPSN/data/lpsn_organisms.csv; MicrobeDecoder LPSN extract, row 784542 | context_only | The secondary directory groups CAM030, ACAM 1065 and CIP 108537 in the strain field for Olleya marilimosa. |
| taxonomy | NCBI Taxonomy ontology, 2026-07-12; NCBITaxon:1353276, 272164, 4932, 559292 and 3029272 | supports | CAM030 is a strain of Olleya marilimosa. The yeast name resolves at species rank. The reference S288C has its own strain identifier. The snapshot also confirms the retained A. indicium label. |
| yeast | DOI:10.1248/cpb.38.246; Page 246 and Table III on page 247 | supports | The paper names IFO 1466. In a partially purified preparation Leu-Gly-βNA gave 30.8% of the Arg-Arg reference activity. This is a relative measurement in that preparation. |
| control | DOI:10.1248/cpb.38.246; Page 247, Tables I and III and product paragraph | partial | The final fraction gave zero in the Arg-βNA column. Gly-Gly gave zero on the relative scale. Neither substrate is Gly-βNA. Only the Arg-Arg product was identified. |
| row | https://www.brenda-enzymes.org/enzyme.php?OrganismID=984&amp;UniProtAcc=Q08225&amp;ecno=3.4.14.4; Leu-Gly row in the yeast DPP III entry, reference 586911 | partial | The protein column is blank apart from a dash. The page title cannot identify a protein for this measurement. |
| entry | UniProtKB:Q08225; Organism, gene and recommended protein name | context_only | The record describes a probable enzyme in S288c. The historical preparation came from IFO 1466. |
| genome | DOI:10.1264/jsme2.me25018; Supplement, Table S1, PDF page 24 | context_only | The genome inventory identifies CAM030. The listing does not report the measured enzyme. |
| archive | Local library and worktree source search; Text layers, including ignored sources and collection aliases | unknown | No matching text provided a verified protein assignment for the Leu-Gly result in either organism. |

## Limits And Additional Notes

- The yeast study reports a relative activity for a partially purified preparation. Its intact product analysis concerns the Arg-Arg substrate.
- The species description lists positive tests without identifying a protein or specifying the exact arylamide in each well.
- The local taxonomy snapshot establishes labels and ranks. The IFO designation is from the article and has no strain-level assignment here.
- The strain directory is a secondary extract. The genome table and bibliographic reference add no enzyme measurements. The prior ten excerpts include an extracted text whose original table was unavailable.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T201040Z-leugly-source-organisms
kind: record
repository: CultureBotAI/TraitMech
title: Which organisms have direct evidence of Leu-Gly arylamidase activity?
started_at: '2026-12-26T20:02:03Z'
finished_at: '2026-12-26T20:10:40Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator revisited the original tables, strain designations,
    local taxonomy, archived reaction records and rendered results.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: A marine type strain and a yeast preparation have positive results. The activity
  in IFO 1466 cannot be assigned to a reference strain protein. The controls leave
  the order of cleavage unresolved.
scope:
  description: Assess the two positive sources, resolve the organisms at the supported
    rank and check the basis for a graph.
  selection: The prior record cited these primary observations without separate examples.
    Their surviving source pages allow strain and reporter checks.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000178
  exclusions:
  - target: Unrelated panel organisms
    reason: The two new examples and retained example define the organism scope.
  - target: New laboratory and remote data
    reason: Only local evidence was reviewed. No experiments or new acquisitions were
      undertaken.
source:
  git_revision: 1ae9770975dd73d03bf83205396489c09d1b643d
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
    sha256: a4dad101f9b2e05ac01c573fb291dae8e6dd4a90f8c780b08a958bb6256186e4
    role: context
  - path: app/dashboard/priority.json
    sha256: 675dbb5d8f2e679c0aaf5e88aaaa3395ed29b1e60e68c118e3f90e239581a72f
    role: context
  - path: app/discussions/data.js
    sha256: a717f2eea6f0a0bfc239b84595d14b2acb5b2910fd3d2e56c89231c8f0f06a83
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
    sha256: 17061c53669119633392b7403c4813124c9c23fbc734a850a3a46e758bf0dc3d
    role: context
  - path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    sha256: 522002134daabe069d573762bd740c4594e626137234e782c3422fa59b0584c7
    role: context
  - path: data/traits/physiology/glycine_arylamidase_activity.yaml
    sha256: 2cf6a8bd5dae86e6683e2811435dad94cdb4f35a5cec50a9652142930a9e480c
    role: context
  - path: data/traits/physiology/leucine_arylamidase_activity.yaml
    sha256: 4a82f3184d4f7d0ba7963216a0b5dbec7753a9c827686d56f2dac535600ff1f8
    role: context
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: cd5da41d6340f9c5c562d938fbe3dcd34c6bf9f2899f645c9a0cead5a1e29c12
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
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-09-14T005330Z-codex-18466b.yaml
    sha256: c2ec6c433016b711e1d4534d7c28b2f242a42a14c1568ec3cb33a9442ae6d221
    role: context
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-13T150055Z-codex-66c5a7.yaml
    sha256: 8ca7db375f35ca79ed7a763730eb120c825b86269e3d80958ff3fbd20d297e38
    role: context
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-26T133047Z-codex-94feba.yaml
    sha256: df7a224af4898dea0dfad7efd2328d12b0c3204ba7345f23648191bf6333c9b2
    role: context
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-26T200500Z-codex-5eed11.yaml
    sha256: da73f139039ec323acd1c7a5959d72cea905bcc4aa0439b736cf7ebd4bb677f7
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
    sha256: d4d596ac39777e8c50bb2cffac08f7a85eb4819c396f44dd6fc4d334016d26e5
    role: context
  - path: pages/category/ecology.html
    sha256: e6e7cbb418a8745c439cb729884021515a16c8a5e0e2a2f28cde1b71c7e0b815
    role: context
  - path: pages/category/environment.html
    sha256: d3e1e84be874b6d3d2af48360c5b65ea9640381bd007525b1285cebe5c4cd542
    role: context
  - path: pages/category/genomics.html
    sha256: 3e4b7575107138453c5d7b418da0d5534ea226aac0b26743667a8b00986a1322
    role: context
  - path: pages/category/metabolism.html
    sha256: be19496159107ef6fb4d994b3c9537b6921dc77f1f784dc3d546651570784f31
    role: context
  - path: pages/category/morphology.html
    sha256: 315a19dc12c0508cee9386528565087322e5cfd745efde1961493864dd819c35
    role: context
  - path: pages/category/observation.html
    sha256: 6ec8e88c8af97852ba87207eb7ea54954f582d54c55282fd978485b3aa2dae3c
    role: context
  - path: pages/category/other.html
    sha256: cb87152a32721c3772991282fdc8402e5172ceb4355e9f74cf0416025b4bc8ab
    role: context
  - path: pages/category/physiology.html
    sha256: aa6626c02cb6323357d327b3491159c342f7bc0942e568bad83aca4863126186
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 23a1df95dd6708943f5d7582d63051aefd9454189019e6e0216d7fe79bd4f176
    role: context
  - path: pages/category/upper.html
    sha256: c8f4a81fbb7e37fb5fe43e84577468fd811a9e2354ba3f1327c8e635e2b8aa8d
    role: context
  - path: pages/data/traits.json
    sha256: b6279e71859a538840aa971a307e2cad323d8cd4201fc396f63ff845264e5739
    role: context
  - path: pages/graph.html
    sha256: bfd682b72046faee661f55084e57810ac46a97a1a3ff6272e4754d77c5ef7014
    role: context
  - path: pages/index.html
    sha256: 01e133dd62b7098c8801b7cd8035f8cb63bb1449835bc0128fd192cbf277d626
    role: context
  - path: pages/map.html
    sha256: 208daa8d4b946691d050ecf660d9b0f716990187f560a9c9b6cfae71261bf55a
    role: context
  - path: pages/sequence-map.html
    sha256: 6f0187b8a2549ccf405b7f2cfd5874fbb2cf4ff5f39f2138436736c88399f100
    role: context
  - path: pages/traits/physiology/leucyl_glycine_arylamidase_activity.html
    sha256: d445421078044312e0e814a177a3c4f5be8327a8bd88dc5970a5a08789daf147
    role: context
  - path: pages/umap.html
    sha256: cefa67d243014991fe6421a68337ce6f33fb318b8fe348623768bff343c3be76
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 03e11e35a37433f317a245daf577195322e4039fff766c5ca39c222d68088028
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 1a6de13f57a214c362ace0b4343fd634aaf369cad5e1480a24ced3c96c0d156a
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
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
  - path: research/alanine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 8553671f8e06ac3f89b40adcaa23c579bd49a2d866a8c4b4495470e8a9a1d3fb
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-linkage-research-2026-12-26.md
    sha256: 081ac47006373c8e4f9693b2e5731f5bc400749ea9aa6fe818a254817e125cb8
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-linkage-sources-2026-12-26.json
    sha256: 88d7a1a0ab46a538cc731c86e78fcda375705a171e934ccd2de58451bad10f74
    role: context
  - path: research/glutamyl_glutamic_acid_arylamidase_activity-mechanism-followup-2026-12-19.json
    sha256: 970b802c11df55b886d9373379566d18e9992f4505cd8c7c5ee2a452cc8aebab
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-causal-research-2026-12-13.md
    sha256: ccc1dfbc8ef30e3ef2ae4cb52538a7c3925a5dc5899ce1630b4f1255de686527
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: e5beb3716f47ea66e31adcb3ab21323d42f03725bb443bb874acdb636624d726
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-mechanism-followup-2026-12-19.json
    sha256: 93c536501178748a5b2b9d88979bef279eb605cf0bf527b4bfb1f1f809c11000
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-mechanism-followup-2026-12-19.md
    sha256: ab1523c0fcc02fd0d1c569782452403c1efe9f5c5cd72a4853fb514f38648dd5
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-organisms-research-2026-12-26.md
    sha256: 7e35cfa1c88c1bb6b4936325880d3ca2b47c88a58e70d6391f332c0a13e77155
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-organisms-sources-2026-12-26.json
    sha256: 1b20b84bf38b95222bce55646509ac6b45d5f0650e59d2924319d3f0a435df00
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-reporter-research-2026-12-26.md
    sha256: 8a705a6c75e12c020aeaba5ca66d1b03ff7dbc95f63f440c0ac5aa05373af0ed
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-reporter-sources-2026-12-26.json
    sha256: 1d83f6565d72104f4c43bad49c9810198635d65a42ebf907ea3f98af1a9041c6
    role: context
  - path: reviews/structured/20261213T151921Z-leucyl-glycine-arylamidase-protein-gap/review.md
    sha256: db4803e0d7ada51bedd39f01fff4a5f4bafa7a678b7496917480a276d4a544eb
    role: context
  - path: reviews/structured/20261213T151921Z-leucyl-glycine-arylamidase-protein-gap/review.yaml
    sha256: 96db0492cb00b7e8cd5d9d472c0868bdfc11e9e7855394bdaba6db06aa6e5ffa
    role: context
  - path: reviews/structured/20261226T133629Z-leucyl-glycine-reporter/review.md
    sha256: a561cbba1645b90967497474d7bdb55dbd176146d1e48d437ff991d98e931a92
    role: context
  - path: reviews/structured/20261226T133629Z-leucyl-glycine-reporter/review.yaml
    sha256: a3d1cd48e3c2b76b7997d4beaec5df343324cba8ebd1b45ca79d61388eb15e62
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_leucyl_glycine_arylamidase_activity_trait.py
    sha256: e39f1e705c7398bd00f9c4aa2a5e4c7e7b51be89cec0b494a6e129f02e2a964e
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
  path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  target_id: traitmech:000178
  label: leucyl glycine arylamidase activity
  ownership_note: Trace positive Leu-Gly arylamidase measurements to the source organisms.
    Resolve strain scope and test whether the measurements identify a causal peptidase.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just report-exact-synonyms .temp/causal-20261210/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The incremental audit reused the checked inventory. The reviewed record
    introduces no protein or accession.
  target_ids:
  - traitmech:000178
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000178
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
  - traitmech:000178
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
  - traitmech:000178
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard reflects the new curation timestamp and 963 records with
    graphs.
  target_ids:
  - traitmech:000178
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 343 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation, guarded writes,
    proposal citations and rendered pages.
  target_ids:
  - traitmech:000178
  command: uv run --offline pytest -q --tb=short tests/test_audit_uniprot_grounding.py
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
  - traitmech:000178
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: The individual record passed strict validation.
  target_ids:
  - traitmech:000178
  command: just validate-strict data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: The structural canonical example audit passed with live resolution disabled.
    The local taxonomy comparison is recorded separately.
  target_ids:
  - traitmech:000178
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
  - traitmech:000178
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The private candidate, validated file round trip and checks for connectivity,
    grounding, example structure, excerpts and discussion anchors passed. The definition,
    hierarchy and supporting quotations are unchanged.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python .temp/causal-20261210/leugly-taxa-m5-v1711/curate.py test
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Matched the archive identifiers, reaction row and article references. The
    scanned yeast table required manual inspection. Checked the individual Olleya
    positives and the type strain against page 1560.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python .temp/causal-20261210/leugly-taxa-m5-v1711/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: The new examples and evidence appear on the page. Priority data changed
    only in the example count for this trait. The graph audit remained unchanged.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python .temp/causal-20261210/leugly-taxa-m5-v1711/verify_products.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full QC passed. Two existing warnings concern upstream catalog licensing.
  target_ids:
  - traitmech:000178
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 117 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python .temp/causal-20261210/leugly-taxa-m5-v1711/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: local-taxonomy
  name: local taxonomy
  status: passed
  required: true
  summary: Both added labels match the NCBI Taxonomy ontology from 12 July 2026. All
    947 example IDs resolved. The same 91 label warnings occur on other records before
    and after this change.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python .temp/causal-20261210/leugly-taxa-m5-v1711/resolve.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  locator: Definition, evidence, organism examples and open protein question
  accessed_at: '2026-12-26T20:10:40Z'
  support: supports
  summary: The class concerns the Leu-Gly arylamide. Its broad phenotype parent, synonyms
    and proposed status remain unchanged.
  snapshot_sha256: cd5da41d6340f9c5c562d938fbe3dcd34c6bf9f2899f645c9a0cead5a1e29c12
- evidence_id: prior
  kind: prior_review
  reference: reviews/structured/20261226T133629Z-leucyl-glycine-reporter/review.yaml
  locator: Assessment of reporter activity and cleavage route
  accessed_at: '2026-12-26T20:10:40Z'
  support: context_only
  summary: The earlier comparison identified activity and left the protein open. This
    review checks the source organisms and the scope of the controls.
  snapshot_sha256: a3d1cd48e3c2b76b7997d4beaec5df343324cba8ebd1b45ca79d61388eb15e62
- evidence_id: panel
  kind: primary_source
  reference: DOI:10.1099/ijsem.0.006017
  locator: Table 3, leucyl glycine arylamidase row
  accessed_at: '2026-12-26T20:10:40Z'
  support: supports
  summary: Both A. indicium isolates are positive. That observation supports the original
    example under its own panel conditions.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: marine
  kind: primary_source
  reference: DOI:10.1099/ijs.0.63642-0
  locator: Pages 1558 and 1560, tests and type strain
  accessed_at: '2026-12-26T20:10:40Z'
  support: supports
  summary: The CAM030 description lists separate positives for the dipeptide and individual
    amino acid tests. All three culture designations on page 1560 represent one isolate.
  snapshot_sha256: b23ca3d4a4215d60cbe389c92dc7b9127c60dd92dee911547109133b5f5b0e17
- evidence_id: names
  kind: database
  reference: https://raw.githubusercontent.com/thackmann/MicrobeDecoder/ff90e9aa63ae7c9c54b6e010feba3c0424d35a37/Database/LPSN/data/lpsn_organisms.csv
  locator: MicrobeDecoder LPSN extract, row 784542
  accessed_at: '2026-12-26T20:10:40Z'
  support: context_only
  summary: The secondary directory groups CAM030, ACAM 1065 and CIP 108537 in the
    strain field for Olleya marilimosa.
  snapshot_sha256: 647f629834ed3f7397434d41f9b57ce66320153d52fcbbd6ada61e1de54a6097
- evidence_id: taxonomy
  kind: authority
  reference: NCBI Taxonomy ontology, 2026-07-12
  locator: NCBITaxon:1353276, 272164, 4932, 559292 and 3029272
  accessed_at: '2026-12-26T20:10:40Z'
  support: supports
  summary: CAM030 is a strain of Olleya marilimosa. The yeast name resolves at species
    rank. The reference S288C has its own strain identifier. The snapshot also confirms
    the retained A. indicium label.
  snapshot_sha256: 89998447813e3151d1116222a3ec4b74959ccfb492114db134acee753f63548d
- evidence_id: yeast
  kind: primary_source
  reference: DOI:10.1248/cpb.38.246
  locator: Page 246 and Table III on page 247
  accessed_at: '2026-12-26T20:10:40Z'
  support: supports
  summary: The paper names IFO 1466. In a partially purified preparation Leu-Gly-βNA
    gave 30.8% of the Arg-Arg reference activity. This is a relative measurement in
    that preparation.
  snapshot_sha256: 209d38957276cfabef614a881efc2fe738a870ccb3924efe4ec115c63f1e71cb
- evidence_id: control
  kind: primary_source
  reference: DOI:10.1248/cpb.38.246
  locator: Page 247, Tables I and III and product paragraph
  accessed_at: '2026-12-26T20:10:40Z'
  support: partial
  summary: The final fraction gave zero in the Arg-βNA column. Gly-Gly gave zero on
    the relative scale. Neither substrate is Gly-βNA. Only the Arg-Arg product was
    identified.
  snapshot_sha256: 209d38957276cfabef614a881efc2fe738a870ccb3924efe4ec115c63f1e71cb
- evidence_id: row
  kind: database
  reference: https://www.brenda-enzymes.org/enzyme.php?OrganismID=984&UniProtAcc=Q08225&ecno=3.4.14.4
  locator: Leu-Gly row in the yeast DPP III entry, reference 586911
  accessed_at: '2026-12-26T20:10:40Z'
  support: partial
  summary: The protein column is blank apart from a dash. The page title cannot identify
    a protein for this measurement.
  snapshot_sha256: ea2d9ccb48f59d936cbaa90ca1f9ffcf4e36e24a8d2f4f8cc53af008f090dfd3
- evidence_id: entry
  kind: database
  reference: UniProtKB:Q08225
  locator: Organism, gene and recommended protein name
  accessed_at: '2026-12-26T20:10:40Z'
  support: context_only
  summary: The record describes a probable enzyme in S288c. The historical preparation
    came from IFO 1466.
  snapshot_sha256: ec4fa096a8d38b37d45a64f3184ad32ae015b13fb31218b56333067cf397b3f9
- evidence_id: genome
  kind: primary_source
  reference: DOI:10.1264/jsme2.me25018
  locator: Supplement, Table S1, PDF page 24
  accessed_at: '2026-12-26T20:10:40Z'
  support: context_only
  summary: The genome inventory identifies CAM030. The listing does not report the
    measured enzyme.
  snapshot_sha256: a2fec1d58b666937d7388a6209fe07a6646a61a07f6fc80b5343462f870efc3f
- evidence_id: archive
  kind: search
  reference: Local library and worktree source search
  locator: Text layers, including ignored sources and collection aliases
  accessed_at: '2026-12-26T20:10:40Z'
  support: unknown
  summary: No matching text provided a verified protein assignment for the Leu-Gly
    result in either organism.
  snapshot_sha256: e813994d8583c24fe54518f93a495724fec6252fa7e3c1fc9834f11f5a2509e4
  search_scope: Checked 4,966 local worktree files and 1,486 additional catalog objects
    for the reporter, candidate names and strain identifiers. The library had 164
    uncached objects and 243 outside the supported formats. Worktree and catalog searches
    used the available text layers. The original yeast table and the marine positive
    list were read visually. Search coverage is incomplete for scans, variant names
    and short extractions.
assessments:
- assessment_id: scope
  area: identity
  topic: Which test matches the record?
  outcome: supported
  summary: A named Leu-Gly arylamide result directly addresses this trait. Leucine
    and glycine tests in the same list are separate observations.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - record
  - panel
  - marine
- assessment_id: strain
  area: grounding
  topic: Which marine isolate was positive?
  outcome: supported
  summary: The type designation and the taxonomic synonym agree on CAM030 and CIP
    108537. The collection numbers describe one strain.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - marine
  - taxonomy
  - names
- assessment_id: yeast-source
  area: evidence
  topic: What did the yeast study measure?
  outcome: supported
  summary: The species example retains the reported IFO strain designation. The proportion
    compares activities in a preparation, without measuring a fraction consumed or
    a rate in intact cells.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - yeast
  - taxonomy
  - entry
- assessment_id: sequence
  area: scope
  topic: Can a database entry supply the enzyme?
  outcome: supported
  summary: No isolate-specific protein follows from a genome listing, a page title
    or a reference strain.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - row
  - entry
  - genome
  - prior
- assessment_id: mechanism
  area: graph
  topic: Did the preparation release intact Leu-Gly?
  outcome: unknown
  summary: The single-residue control concerns arginine. A two-residue Gly-Gly result
    cannot settle the fate of Gly attached to the reporter after hypothetical loss
    of leucine. The protein and the cleavage order remain open.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - control
  - yeast
  - row
  - archive
findings:
- finding_id: catalyst
  issue_key: leucyl-glycine-arylamidase-activity-causal-graph-source-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Leu-Gly activity is measured but the responsible enzyme remains unresolved
  description: The two newly identified sources support organism examples. They supply
    no verified protein for the exact substrate with evidence that distinguishes intact
    dipeptide release from successive cleavage.
  target_ids:
  - traitmech:000178
  field_paths:
  - causal_graphs
  - discussions#leucyl-glycine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - yeast
  - marine
  - control
  - row
  - entry
  - archive
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: check-enzyme
  description: Review direct evidence that assigns Leu-Gly arylamide turnover and
    its products to an identified microbial enzyme.
  finding_ids:
  - catalyst
  target_ids:
  - traitmech:000178
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the protein and strain against the exact reporter in the primary study.
  - Base the order of cleavage on product evidence and support each causal link in
    the same context.
links:
- research/leucyl_glycine_arylamidase_activity-organisms-sources-2026-12-26.json
- research/leucyl_glycine_arylamidase_activity-organisms-research-2026-12-26.md
- history/records/leucyl_glycine_arylamidase_activity/2026-12-26T200500Z-codex-5eed11.yaml
- research/leucyl_glycine_arylamidase_activity-causal-sources-2026-12-13.json
- research/leucyl_glycine_arylamidase_activity-reporter-sources-2026-12-26.json
- reviews/structured/20261226T133629Z-leucyl-glycine-reporter/review.yaml
limitations:
- The yeast study reports a relative activity for a partially purified preparation.
  Its intact product analysis concerns the Arg-Arg substrate.
- The species description lists positive tests without identifying a protein or specifying
  the exact arylamide in each well.
- The local taxonomy snapshot establishes labels and ranks. The IFO designation is
  from the article and has no strain-level assignment here.
- The strain directory is a secondary extract. The genome table and bibliographic
  reference add no enzyme measurements. The prior ten excerpts include an extracted
  text whose original table was unavailable.
tags:
- microbiology
- yeast
- arylamidase
- taxonomy
```
