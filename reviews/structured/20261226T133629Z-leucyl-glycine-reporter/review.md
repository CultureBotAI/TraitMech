# Which yeast measurements apply to the Leu-Gly reporter?

- Review: 20261226T133629Z-leucyl-glycine-reporter
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-26T13:28:57Z
- Finished UTC: 2026-12-26T13:36:29Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The original yeast comparison establishes Leu-Gly turnover relative to Arg-Arg. The methods and product observation concern Arg-Arg. The database row for Leu-Gly cites the same experiment without an accession. The responsible protein and the peptide product remain unresolved.

## Scope And Provenance

Determine which observations can be assigned to the Leu-Gly reporter and whether the protein attribution follows from the individual reaction record.

Selection: An earlier review left the cleavage route unresolved. A related substrate comparison prompted a check of the denominator and the controls in the yeast paper.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 0697fae06c4fd00a18ed64c51e48078284e7cde8.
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
| audit uniprot | passed | True | traitmech:000178 | The incremental audit reused the verified inventory. Protein use did not change. |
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
| gen qc dashboard | passed | True | traitmech:000178 | The dashboard reflects the new curation timestamp and 947 records with graphs. |
| focused tests | passed | True | traitmech:000178 | All 321 focused tests passed, including UniProt grounding, graph connectivity, predicate domains, evidence, protein examples, strict validation and guarded writes. |
| history recheck | passed | True | traitmech:000178 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000178 | The individual record passed strict validation. |
| canonical structure | passed | True | traitmech:000178 | The structural canonical example audit passed with live resolution disabled. The record retains its existing Amygdalobacter example. |
| discussion and provenance tests | passed | True | traitmech:000178 | All 45 additional tests passed for discussion anchors and data, curation events and offline snippet verification. |
| candidate | passed | True | traitmech:000178 | All ten excerpt occurrences matched their recorded representations, including two uses of the same visual transcription and two uses of the same derived excerpt. The guarded round trip, graph, predicate, example, snippet and discussion checks passed. |
| source check | passed | True | traitmech:000178 | Checked twelve archived objects. Compared yeast substrate and product evidence with the individual reaction rows in BRENDA. Verified the registry structure against release 254 of ChEBI. |
| product comparison | passed | True | traitmech:000178 | Checked the existing example, the excerpts, the relative activities and the discussion entries in the rendered page, the unchanged graph coverage, and the retained priority to build the missing graph. |
| qc | passed | True | traitmech:000178 | Full QC passed on the source commit. Two existing warnings concern upstream catalog licensing. |
| committed inputs | passed | True | traitmech:000178 | The 102 recorded inputs matched their Git blobs. |

## Scientific And Domain Assessments

### What distinguishes the dipeptide reporter?

identity: supported. Targets: traitmech:000178.

The ChEBI structure contains a free leucine amino group and a glycine carboxyl joined to the reporter. The substrate in the survey table has an additional leucine and an amino-terminal protecting group. Its last two residues alone are insufficient to identify a match.

### Which results belong to Leu-Gly in the original yeast study?

scope: supported. Targets: traitmech:000178.

Table III reports 30.8% for Leu-Gly and zero for Gly-Gly relative to Arg-Arg at 100%. That comparison keeps glycine next to the reporter. The assay paragraph and the product check specify Arg-Arg. The result for Leu-Gly does not establish that its two residues were released together.

### What can the other organism reports establish?

scope: supported. Targets: traitmech:000178.

The Amygdalobacter row, the Hall report and the Olleya description support named positive reactions. The separate historical panel lists substrate 37 but omits its scores and does not identify their sign. The Suido extraction documents the name with a typography limitation. These records cannot identify the yeast enzyme.

### Does the cited reaction have a protein accession?

graph: supported. Targets: traitmech:000178.

The Leu-Gly row in BRENDA has a dash for UniProt and cites Watanabe. The six rows naming Q08225 concern other substrates. The reference entry is from S288c. The BY4741 comparison reports Arg-Arg kinetics, and the four specificity measurements in the dissertation omit Leu-Gly. None identifies the catalyst of the IFO 1466 signal.

## Findings

### protein-and-cleavage-gap: Exact microbial protein and supported cleavage route remain unresolved

major / open / confirmed; issue key: leucyl-glycine-arylamidase-protein-and-cleavage-gap.

Activity on Leu-Gly differs from the Gly-Gly result in the same preparation. The product check concerns Arg-Arg. The database row for Leu-Gly has no protein accession, and its product list points back to the same paper. The measured activity still lacks a demonstrated cleavage sequence and an assignment to a particular protein.

## Recommended Actions And Acceptance Checks

### resolve-protein-and-cleavage

Review primary evidence linking a defined microbial protein to the observed Leu-Gly products when available.

- Verify the reported substrate, its free amino terminus and the identity of the coproduct in the same experiment.
- Check the sample against a sequence reference. A database page title, the name of a peptidase or turnover of a different substrate cannot establish this link.
- Preserve the distinction between a partially purified preparation, an identified protein and whole-cell reactions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| watanabe | doi:10.1248/cpb.38.246; https://www.jstage.jst.go.jp/article/cpb1958/38/1/38_1_246/_pdf — Pages 246–247, assay description, Tables I and III and text on product identification. | supports | The preparation from IFO 1466 had relative activity of 30.8% for Leu-Gly and 0% for Gly-Gly. The 100% reference, assay description and product check concern Arg-Arg. |
| brenda | source:brenda:ec-3-4-14-4-984-q08225-html; https://www.brenda-enzymes.org/enzyme.php?OrganismID=984&amp;UniProtAcc=Q08225&amp;ecno=3.4.14.4 — Substrates and products, Leu-Gly row citing reference 586911. | supports | The Leu-Gly entry cites Watanabe with a dash in the UniProt column. The six rows assigned to Q08225 cite other references and name other substrates. |
| q08225 | source:uniprot:Q08225-json; https://rest.uniprot.org/uniprotkb/Q08225.json — UniProtKB Q08225, recommended name, ordered locus and strain. | supports | The entry identifies probable dipeptidyl peptidase 3 and YOL057W in S288c. It does not identify a polypeptide from the IFO 1466 preparation. |
| defined | doi:10.5562/cca2107; https://hrcak.srce.hr/file/139005 — PDF pages 2 and 3, source strain and kinetic comparison. | supports | The study identifies BY4741 and YOL057W. The kinetic comparison uses an Arg-Arg reporter. |
| thesis | source:fulir:2157-pdf; https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf — PDF pages 46, 85 and 109. Specificity results on printed page 71. | supports | The thesis describes YOL057W. The specificity comparison reports Arg-Arg, Ala-Ala, Ala-Phe and His-Ser. It does not report Leu-Gly among those four. |
| reporter | source:chebi:CHEBI90741-html; https://www.ebi.ac.uk/chebi/CHEBI:90741 — ChEBI entry title and structure. | supports | The structure shows an unblocked leucine amino group and glycine joined to 2-naphthylamine. |
| tripeptide | source:ohiolink:miami1143229893-pdf; https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=miami1143229893&amp;disposition=inline — PDF page 18, Table 1, selected aminopeptidases. | supports | The substrate Cbz-Leu-Leu-Gly carries an additional leucine and an amino-terminal protecting group. The suffix alone is an inexact match. |
| table | doi:10.1007/BF00429320; https://link.springer.com/content/pdf/10.1007/BF00429320.pdf — Table 2, page 166, row 37, and Table 4, page 168, footnote b. | supports | The substrate column identifies a leucyl-glycyl reporter despite the spelling in the enzyme label. Column 37 is absent from Table 4. The footnote allows either a positive or negative uniform response. |
| suido | source:web:suido1986-oral-arylaminopeptidase-uploaded-primary-text; https://www.academia.edu/61522648/Arylaminopeptidase_Activities_of_Oral_Bacteria — Existing derived text, interleaved substrate list with the literal p glyph. Original typography unchecked. | supports | This secondary representation supports the reporter name in the survey. The source PDF and table images remain unverified. |
| panel | doi:10.1099/ijsem.0.006017; https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML — Table 3, API Rapid 32A, leucyl glycine row. | supports | All five isolates score positive for the named activity. |
| hall | doi:10.1128/jcm.40.9.3427-3431.2002; https://artefacts-discovery.researcher.life/full_text/DA-2/c2/c276cf917f483a058b8678fe5a1b923a/full_text/7a0174aeff8fab7cc2cc70b6f8d9db26.pdf — Page 3428, positive reactions. | supports | The report includes the named activity among the positive reactions. |
| olleya | doi:10.1099/ijs.0.63642-0; https://archimer.ifremer.fr/doc/00000/457/149.pdf — Page 1560, positive results in the species description. | supports | The species description places the assay among the positive results. |

## Limits And Additional Notes

- The original yeast paper is scanned. The two values and their denominator were read directly from the image. No uncertainty, replicate count or substrate-specific conditions were inferred for Leu-Gly.
- The Suido excerpt matches an archived extraction only. Its columns are interleaved and the original glyph remains unresolved. No quantitative comparison relies on this representation.
- The later yeast measurements do not assign the IFO 1466 result to a sequence. The BRENDA reaction equation cannot independently establish the product released in that experiment.
- Inspection was confined to archived material. Local catalog records for Watanabe and Q08225 matched the earlier receipts. Ten other objects have historical receipts with publication pending. No registration or retrieval was attempted.
- The local supplementary search covered 1,908 text layers and archive members without matching the search terms. Four PDF text layers remained unresolved. No OCR was performed.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261226T133629Z-leucyl-glycine-reporter
kind: record
repository: CultureBotAI/TraitMech
title: Which yeast measurements apply to the Leu-Gly reporter?
started_at: '2026-12-26T13:28:57Z'
finished_at: '2026-12-26T13:36:29Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the scanned tables with the assay text
    and the reaction-specific protein field. The review also checked the later study,
    the thesis and the chemical structure.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The original yeast comparison establishes Leu-Gly turnover relative to Arg-Arg.
  The methods and product observation concern Arg-Arg. The database row for Leu-Gly
  cites the same experiment without an accession. The responsible protein and the
  peptide product remain unresolved.
scope:
  description: Determine which observations can be assigned to the Leu-Gly reporter
    and whether the protein attribution follows from the individual reaction record.
  selection: An earlier review left the cleavage route unresolved. A related substrate
    comparison prompted a check of the denominator and the controls in the yeast paper.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000178
  exclusions:
  - target: A sequence assignment for the historical preparation
    reason: The cited reaction does not link the preparation to a sequence.
  - target: Rates for individual isolates from the Suido table
    reason: Only an interleaved text extraction was available for that table.
source:
  git_revision: 0697fae06c4fd00a18ed64c51e48078284e7cde8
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
    sha256: 79dafd0107651898e038b7438bdf7c440935bb150ee56e9293a0074182f44575
    role: context
  - path: app/discussions/data.js
    sha256: afdaf36d79fc4be28be956dba07851303531b7b6c21ebfd5796c7dde2e893656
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
    sha256: ff0bcf0f7b6462e3b80ad2cb2b24c2ccf3b264543728f1be956ff538ebf7d124
    role: context
  - path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    sha256: 522002134daabe069d573762bd740c4594e626137234e782c3422fa59b0584c7
    role: context
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: f4fb3ec8a8f30ce69c36458b37b3e06da71e5602dbc06eedbc217eb3eca580b5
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
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-09-14T005330Z-codex-18466b.yaml
    sha256: c2ec6c433016b711e1d4534d7c28b2f242a42a14c1568ec3cb33a9442ae6d221
    role: context
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-13T150055Z-codex-66c5a7.yaml
    sha256: 8ca7db375f35ca79ed7a763730eb120c825b86269e3d80958ff3fbd20d297e38
    role: context
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-26T133047Z-codex-94feba.yaml
    sha256: df7a224af4898dea0dfad7efd2328d12b0c3204ba7345f23648191bf6333c9b2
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
    sha256: bb7ab939c12ad464a0b69a4e15d1b5cadc43cef0d2179fbd43d16c21cb835765
    role: context
  - path: pages/category/ecology.html
    sha256: 623c250f080acd89c970f54b17e96be2813e874887dca7cd99c8f78670f46501
    role: context
  - path: pages/category/environment.html
    sha256: e942414f6e15e08c6a77afab9d1f59b3d8dee5e8e96a6098f9d13826160047f0
    role: context
  - path: pages/category/genomics.html
    sha256: 617af516b8303cb140b225242101dd925cc35bb3d524cf07cc48d6f98db344db
    role: context
  - path: pages/category/metabolism.html
    sha256: 83c92eef3d7da47d6c9501cbae6ee15007844f139ba718a99b500840c932d0a1
    role: context
  - path: pages/category/morphology.html
    sha256: dd47c0119ae9fe47f178c68454adb815c249ace6b5f935278c2b9cc352e6b2c6
    role: context
  - path: pages/category/observation.html
    sha256: 89d968b05bbb312b2ad03d9bed830692784767feebc1bb198839d275553e11ec
    role: context
  - path: pages/category/other.html
    sha256: d5af3dc9fb2f0ae2b38eb4e4aac2b957a8365d0b2433b43c6f91b07f5cfb346a
    role: context
  - path: pages/category/physiology.html
    sha256: c36e0f5db1a2274d33f9c06946a30240f063423311ef3379feec7710245c1d8c
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b1cecae6b6699cb93f63685373ad6cc4f63ec5b21f7999842ca2ca9dacc56c6f
    role: context
  - path: pages/category/upper.html
    sha256: e06de49e11e7ea7e2bc93774d841120909b1c99f843522f9787f8695ee5d5033
    role: context
  - path: pages/data/traits.json
    sha256: 9c1d991a6248330b99acbb3124e2ab39a6c0964e5d1696986b65111a1f12cf54
    role: context
  - path: pages/graph.html
    sha256: c9f35efed64cb22947b28df2c7e84966ef3822191468e07765cc6e76fe2386bf
    role: context
  - path: pages/index.html
    sha256: 7964c5e4b00142127062edbfc232b68e2e50ea02ef568694e934da867e80e8a2
    role: context
  - path: pages/map.html
    sha256: cad83436921b3579de955fcb1550d7e51e735435fe3bd26532d5bcfea06fb066
    role: context
  - path: pages/sequence-map.html
    sha256: ab564e3dd6308d5379007927e6d6f20f548e0faa92d84b8d259a3108c72e0f61
    role: context
  - path: pages/traits/physiology/leucyl_glycine_arylamidase_activity.html
    sha256: 25955480414de9ebf3d999fc1fe870c92f2c5ad77c42b07abbeebc4962232ae8
    role: context
  - path: pages/umap.html
    sha256: 9314df468028a1e29097c35091db655e81abebbb490dae0b8c00c53a6a4e89fe
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: caddbc5301b84fc7251897803fce96f43b3588894102a6ea2a6c1841af36244a
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 766ab0337f29a43ef5a9d4a43b9d7d56e4b267eef071848fea280ceff2f8d217
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e827959b57901229e1ecc4da0b25f25fb9daa109074b22d5d044214c821668a5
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
- target_id: traitmech:000178
  path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  label: leucyl glycine arylamidase activity
  kind: maintained
  ownership_note: Direct microbial reporter evidence with an unresolved protein and
    cleavage-route assignment.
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
  summary: The incremental audit reused the verified inventory. Protein use did not
    change.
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
  summary: The dashboard reflects the new curation timestamp and 947 records with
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
  summary: All 321 focused tests passed, including UniProt grounding, graph connectivity,
    predicate domains, evidence, protein examples, strict validation and guarded writes.
  target_ids:
  - traitmech:000178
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
    The record retains its existing Amygdalobacter example.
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
    events and offline snippet verification.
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
  summary: All ten excerpt occurrences matched their recorded representations, including
    two uses of the same visual transcription and two uses of the same derived excerpt.
    The guarded round trip, graph, predicate, example, snippet and discussion checks
    passed.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python .temp/causal-20261210/leugly-reporter-m5-v1674/curate.py
    test --apply
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Checked twelve archived objects. Compared yeast substrate and product evidence
    with the individual reaction rows in BRENDA. Verified the registry structure against
    release 254 of ChEBI.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python .temp/causal-20261210/leugly-reporter-m5-v1674/primary.py
  exit_code: 0
  expected_exit_code: 0
- check_id: product-comparison
  name: product comparison
  status: passed
  required: true
  summary: Checked the existing example, the excerpts, the relative activities and
    the discussion entries in the rendered page, the unchanged graph coverage, and
    the retained priority to build the missing graph.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python .temp/causal-20261210/leugly-reporter-m5-v1674/verify_products.py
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
  - traitmech:000178
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: The 102 recorded inputs matched their Git blobs.
  target_ids:
  - traitmech:000178
  command: .venv/bin/python .temp/causal-20261210/leugly-reporter-m5-v1674/inspect_final.py
    --apply
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: watanabe
  kind: primary_source
  reference: doi:10.1248/cpb.38.246
  locator: https://www.jstage.jst.go.jp/article/cpb1958/38/1/38_1_246/_pdf — Pages
    246–247, assay description, Tables I and III and text on product identification.
  accessed_at: '2026-12-26T13:28:57Z'
  support: supports
  summary: The preparation from IFO 1466 had relative activity of 30.8% for Leu-Gly
    and 0% for Gly-Gly. The 100% reference, assay description and product check concern
    Arg-Arg.
  snapshot_sha256: 209d38957276cfabef614a881efc2fe738a870ccb3924efe4ec115c63f1e71cb
- evidence_id: brenda
  kind: database
  reference: source:brenda:ec-3-4-14-4-984-q08225-html
  locator: https://www.brenda-enzymes.org/enzyme.php?OrganismID=984&UniProtAcc=Q08225&ecno=3.4.14.4
    — Substrates and products, Leu-Gly row citing reference 586911.
  accessed_at: '2026-12-26T13:28:57Z'
  support: supports
  summary: The Leu-Gly entry cites Watanabe with a dash in the UniProt column. The
    six rows assigned to Q08225 cite other references and name other substrates.
  snapshot_sha256: ea2d9ccb48f59d936cbaa90ca1f9ffcf4e36e24a8d2f4f8cc53af008f090dfd3
- evidence_id: q08225
  kind: database
  reference: source:uniprot:Q08225-json
  locator: https://rest.uniprot.org/uniprotkb/Q08225.json — UniProtKB Q08225, recommended
    name, ordered locus and strain.
  accessed_at: '2026-12-26T13:28:57Z'
  support: supports
  summary: The entry identifies probable dipeptidyl peptidase 3 and YOL057W in S288c.
    It does not identify a polypeptide from the IFO 1466 preparation.
  snapshot_sha256: ec4fa096a8d38b37d45a64f3184ad32ae015b13fb31218b56333067cf397b3f9
- evidence_id: defined
  kind: primary_source
  reference: doi:10.5562/cca2107
  locator: https://hrcak.srce.hr/file/139005 — PDF pages 2 and 3, source strain and
    kinetic comparison.
  accessed_at: '2026-12-26T13:28:57Z'
  support: supports
  summary: The study identifies BY4741 and YOL057W. The kinetic comparison uses an
    Arg-Arg reporter.
  snapshot_sha256: b1e8e58e17054b9f0f86a90ae4ffc0dbd3d8f4ac91ee95b913d17d83dcafb122
- evidence_id: thesis
  kind: primary_source
  reference: source:fulir:2157-pdf
  locator: https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf —
    PDF pages 46, 85 and 109. Specificity results on printed page 71.
  accessed_at: '2026-12-26T13:28:57Z'
  support: supports
  summary: The thesis describes YOL057W. The specificity comparison reports Arg-Arg,
    Ala-Ala, Ala-Phe and His-Ser. It does not report Leu-Gly among those four.
  snapshot_sha256: 9377e02b79bea29ea8fa1a20eae7395059c07b9ffc7f1f6f4cae0b9dac6c0284
- evidence_id: reporter
  kind: database
  reference: source:chebi:CHEBI90741-html
  locator: https://www.ebi.ac.uk/chebi/CHEBI:90741 — ChEBI entry title and structure.
  accessed_at: '2026-12-26T13:28:57Z'
  support: supports
  summary: The structure shows an unblocked leucine amino group and glycine joined
    to 2-naphthylamine.
  snapshot_sha256: a8d048b5c6b753f002e828778d526006ea1fdfe7cbd91aee5a3431e8bc259d80
- evidence_id: tripeptide
  kind: primary_source
  reference: source:ohiolink:miami1143229893-pdf
  locator: https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=miami1143229893&disposition=inline
    — PDF page 18, Table 1, selected aminopeptidases.
  accessed_at: '2026-12-26T13:28:57Z'
  support: supports
  summary: The substrate Cbz-Leu-Leu-Gly carries an additional leucine and an amino-terminal
    protecting group. The suffix alone is an inexact match.
  snapshot_sha256: fb2c15902416ad910694a6481c1cd5ddacf9086605f54a504e9b7ac1f4ac3a2f
- evidence_id: table
  kind: primary_source
  reference: doi:10.1007/BF00429320
  locator: https://link.springer.com/content/pdf/10.1007/BF00429320.pdf — Table 2,
    page 166, row 37, and Table 4, page 168, footnote b.
  accessed_at: '2026-12-26T13:28:57Z'
  support: supports
  summary: The substrate column identifies a leucyl-glycyl reporter despite the spelling
    in the enzyme label. Column 37 is absent from Table 4. The footnote allows either
    a positive or negative uniform response.
  snapshot_sha256: 086cc515ceea16795621aa685e8d90b42720ad180cb0e97d1ed7d1f9f925caa7
- evidence_id: suido
  kind: search
  reference: source:web:suido1986-oral-arylaminopeptidase-uploaded-primary-text
  locator: https://www.academia.edu/61522648/Arylaminopeptidase_Activities_of_Oral_Bacteria
    — Existing derived text, interleaved substrate list with the literal p glyph.
    Original typography unchecked.
  accessed_at: '2026-12-26T13:28:57Z'
  support: supports
  summary: This secondary representation supports the reporter name in the survey.
    The source PDF and table images remain unverified.
  snapshot_sha256: fdc6555c1f501f50e51c026ef945ad06ec40f27886e739bcdfa469bc95fae2f0
  search_scope: Looked for the literal Leu-Gly substrate name in one previously archived
    search capture of the Suido text, including the ignored local source file. The
    extract interleaves columns. The original PDF and table pixels were unavailable.
    No fresh lookup was made.
- evidence_id: panel
  kind: primary_source
  reference: doi:10.1099/ijsem.0.006017
  locator: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11318147/fullTextXML
    — Table 3, API Rapid 32A, leucyl glycine row.
  accessed_at: '2026-12-26T13:28:57Z'
  support: supports
  summary: All five isolates score positive for the named activity.
  snapshot_sha256: 75e0c5e43578511e8219e3b369e5e9a17084e47b7e28a5d8b5485c3b422924bc
- evidence_id: hall
  kind: primary_source
  reference: doi:10.1128/jcm.40.9.3427-3431.2002
  locator: https://artefacts-discovery.researcher.life/full_text/DA-2/c2/c276cf917f483a058b8678fe5a1b923a/full_text/7a0174aeff8fab7cc2cc70b6f8d9db26.pdf
    — Page 3428, positive reactions.
  accessed_at: '2026-12-26T13:28:57Z'
  support: supports
  summary: The report includes the named activity among the positive reactions.
  snapshot_sha256: d36954c65c0f8f12729d10a87be9517848bffc7df4bbade9d37394724f55b0ec
- evidence_id: olleya
  kind: primary_source
  reference: doi:10.1099/ijs.0.63642-0
  locator: https://archimer.ifremer.fr/doc/00000/457/149.pdf — Page 1560, positive
    results in the species description.
  accessed_at: '2026-12-26T13:28:57Z'
  support: supports
  summary: The species description places the assay among the positive results.
  snapshot_sha256: b23ca3d4a4215d60cbe389c92dc7b9127c60dd92dee911547109133b5f5b0e17
assessments:
- assessment_id: reporter
  area: identity
  topic: What distinguishes the dipeptide reporter?
  outcome: supported
  summary: The ChEBI structure contains a free leucine amino group and a glycine carboxyl
    joined to the reporter. The substrate in the survey table has an additional leucine
    and an amino-terminal protecting group. Its last two residues alone are insufficient
    to identify a match.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - reporter
  - tripeptide
- assessment_id: native
  area: scope
  topic: Which results belong to Leu-Gly in the original yeast study?
  outcome: supported
  summary: Table III reports 30.8% for Leu-Gly and zero for Gly-Gly relative to Arg-Arg
    at 100%. That comparison keeps glycine next to the reporter. The assay paragraph
    and the product check specify Arg-Arg. The result for Leu-Gly does not establish
    that its two residues were released together.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - watanabe
- assessment_id: panel
  area: scope
  topic: What can the other organism reports establish?
  outcome: supported
  summary: The Amygdalobacter row, the Hall report and the Olleya description support
    named positive reactions. The separate historical panel lists substrate 37 but
    omits its scores and does not identify their sign. The Suido extraction documents
    the name with a typography limitation. These records cannot identify the yeast
    enzyme.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - panel
  - hall
  - olleya
  - table
  - suido
- assessment_id: accession
  area: graph
  topic: Does the cited reaction have a protein accession?
  outcome: supported
  summary: The Leu-Gly row in BRENDA has a dash for UniProt and cites Watanabe. The
    six rows naming Q08225 concern other substrates. The reference entry is from S288c.
    The BY4741 comparison reports Arg-Arg kinetics, and the four specificity measurements
    in the dissertation omit Leu-Gly. None identifies the catalyst of the IFO 1466
    signal.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - watanabe
  - brenda
  - q08225
  - defined
  - thesis
findings:
- finding_id: protein-and-cleavage-gap
  issue_key: leucyl-glycine-arylamidase-protein-and-cleavage-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Exact microbial protein and supported cleavage route remain unresolved
  description: Activity on Leu-Gly differs from the Gly-Gly result in the same preparation.
    The product check concerns Arg-Arg. The database row for Leu-Gly has no protein
    accession, and its product list points back to the same paper. The measured activity
    still lacks a demonstrated cleavage sequence and an assignment to a particular
    protein.
  target_ids:
  - traitmech:000178
  field_paths:
  - causal_graphs
  - discussions#leucyl-glycine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - watanabe
  - brenda
  - q08225
  - defined
  - thesis
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: resolve-protein-and-cleavage
  description: Review primary evidence linking a defined microbial protein to the
    observed Leu-Gly products when available.
  finding_ids:
  - protein-and-cleavage-gap
  target_ids:
  - traitmech:000178
  owner_paths:
  - repository: culturebotai/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the reported substrate, its free amino terminus and the identity of the
    coproduct in the same experiment.
  - Check the sample against a sequence reference. A database page title, the name
    of a peptidase or turnover of a different substrate cannot establish this link.
  - Preserve the distinction between a partially purified preparation, an identified
    protein and whole-cell reactions.
links:
- research/leucyl_glycine_arylamidase_activity-reporter-sources-2026-12-26.json
- research/leucyl_glycine_arylamidase_activity-reporter-research-2026-12-26.md
- history/records/leucyl_glycine_arylamidase_activity/2026-12-26T133047Z-codex-94feba.yaml
- reviews/structured/20261213T151921Z-leucyl-glycine-arylamidase-protein-gap/review.yaml
- research/leucyl_glycine_arylamidase_activity-causal-sources-2026-12-13.json
- research/leucyl_glycine_arylamidase_activity-mechanism-followup-2026-12-19.json
- research/glutamyl_glutamic_acid_arylamidase_activity-mechanism-followup-2026-12-19.json
- research/alanine_arylamidase_activity-causal-sources-2026-12-13.json
limitations:
- The original yeast paper is scanned. The two values and their denominator were read
  directly from the image. No uncertainty, replicate count or substrate-specific conditions
  were inferred for Leu-Gly.
- The Suido excerpt matches an archived extraction only. Its columns are interleaved
  and the original glyph remains unresolved. No quantitative comparison relies on
  this representation.
- The later yeast measurements do not assign the IFO 1466 result to a sequence. The
  BRENDA reaction equation cannot independently establish the product released in
  that experiment.
- Inspection was confined to archived material. Local catalog records for Watanabe
  and Q08225 matched the earlier receipts. Ten other objects have historical receipts
  with publication pending. No registration or retrieval was attempted.
- The local supplementary search covered 1,908 text layers and archive members without
  matching the search terms. Four PDF text layers remained unresolved. No OCR was
  performed.
tags:
- microbiology
- physiology
- arylamidase
```
