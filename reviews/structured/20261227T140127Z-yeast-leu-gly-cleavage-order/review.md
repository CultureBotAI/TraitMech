# Can the yeast arylamidase measurement identify the first bond cleaved?

- Review: 20261227T140127Z-yeast-leu-gly-cleavage-order
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T13:50:49Z
- Finished UTC: 2026-12-27T14:01:27Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors distinguished two routes on the Arg-Arg reporter in a yeast extract. For Leu-Gly the measured activity and the possible final products leave the first cleavage unresolved. The available protein assignment concerns a different strain and substrate.

## Scope And Provenance

Test whether hydrolysis of a Leu-Gly arylamide can be assigned to one reaction path in the yeast study.

Selection: The earlier comparison raised two possible cleavage orders. The reference chemical structures allow an independent check of which products distinguish them.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 4c8f0ebe9952d1a0540ef0a2b7ddb41be4b61f48.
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
| audit uniprot | passed | True | traitmech:000178 | The UniProt audit reported no findings for 634 uses. |
| ground nodes | passed | True | traitmech:000178 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000178 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000178 | The ontology question has three pieces of evidence and the protein question has nine. All 1,072 other discussions are unchanged. |
| validate history | passed | True | traitmech:000178 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000178 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000178 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000178 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000178 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000178 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000178 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000178 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000178 | All 970 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000178 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000178 | The validator rejected a missing reference and an invalid support code on the new discussion evidence. The candidate passed the writer and the checks for snippets, anchors and graph integrity. |
| source check | passed | True | traitmech:000178 | Four additional excerpts and two existing occurrences match their source pages or definitions. Independent sums give the same products after full hydrolysis through either route. |
| rendered | passed | True | traitmech:000178 | Both questions, their rationales and twelve discussion excerpts appear on the page. The exported data match the revised record. The priority table is unchanged. |
| taxonomy | passed | True | traitmech:000178 | All 970 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000178 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000178 | All 129 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000178 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000178 | Both versions give the same 20 recommendations for pH and salinity traits. All scores and recommendations are unchanged. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### What evidence supports two routes in the original extract?

evidence: supported. Targets: traitmech:000178.

The reporters differed in sensitivity to bestatin and the profiles separated. The authors proposed two routes for Arg-Arg. That comparison gives no fraction for either route on Leu-Gly.

### Do the percentages describe the same measurement?

consistency: supported. Targets: traitmech:000178.

The soluble fraction comparison uses each untreated activity as its own denominator. The 18.7% yield concerns recovery of Arg-Arg activity. The 30.8% result compares Leu-Gly with Arg-Arg in Table III.

### Which products would distinguish the mechanisms?

graph: concern. Targets: traitmech:000178.

An early intact Leu-Gly coproduct and a glycine arylamide intermediate would support different first cuts. Further hydrolysis could lead to the same final products. The measured reporter signal alone cannot resolve the order.

### Can the ontology identify the first bond cleaved?

grounding: supported. Targets: traitmech:000178.

MicrO assigns a single-residue parent to the molecular function. Its product class includes both substrates. An assay name or a broad GO annotation cannot resolve the reaction sequence.

### Does the sequence-based study identify the IFO 1466 protein?

identity: concern. Targets: traitmech:000178.

The locus and strain are specific to the sequence records. Neither the annotation nor a comparison with Arg-Arg links the activity on Leu-Gly to this protein in IFO 1466.

### How far does the review extend?

provenance: supported. Targets: traitmech:000178.

The original 1990 pages were checked visually against reproductions from the same PDF. The later article check used text, and the balances use neutral formulas from the stated ontology release. The screen is incomplete for uncached and image-only material.

## Findings

### protein-and-cleavage-gap: The yeast measurement leaves the first products and protein unresolved

major / open / confirmed; issue key: leucyl-glycine-arylamidase-protein-and-cleavage-gap.

The first products distinguish the two proposed routes. Full hydrolysis could give the same end products. The sequence-defined experiment concerns Arg-Arg, whereas the Leu-Gly result comes from a partially purified preparation with no established sequence identity.

## Recommended Actions And Acceptance Checks

### resolve-protein-and-cleavage

Look for a measurement that identifies the first products of the Leu-Gly reporter in a preparation linked to an exact protein sequence. Preserve strain and substrate identity.

- Verify the reported substrate, its free amino terminus and the identity of the coproduct in the same experiment.
- Check the sample against a sequence reference. A database page title, the name of a peptidase or turnover of a different substrate cannot establish this link.
- Preserve the distinction between a partially purified preparation, an identified protein and whole-cell reactions.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml; Evidence for IFO 1466 and the two open discussions | supports | The record retains four canonical examples and distinguishes the cellular phenotype from an assay and the activity of a particular enzyme. |
| extract | DOI:10.1248/cpb.38.246; Pages 246–247, soluble fraction comparison and Figure 1 | supports | The strain was Saccharomyces cerevisiae IFO 1466. In the soluble fraction the reported specific activities with bestatin were about 0.62% of the untreated value for Arg and 52.58% for Arg-Arg. Figure 1 compares the two reporters under different inhibitor conditions. |
| purification | DOI:10.1248/cpb.38.246; Page 247, Table I and paragraph below it | supports | The final preparation retained 0.28 out of 1.50 µmol/min of Arg-Arg activity. The table prints 0.000 for Arg in that fraction. The authors report detecting the intact Arg-Arg coproduct. The chromatogram is absent. |
| substrates | DOI:10.1248/cpb.38.246; Page 247, Table III and footnote, and conclusion on page 248 | supports | Leu-Gly has 30.8% relative activity with Arg-Arg as reference. Gly-Gly has zero. A single glycine reporter is absent from this comparison. The authors leave the molecular identity of the enzyme open. |
| reference | UniProtKB:Q08225; Entry 190, sequence 1, strain, gene and database annotations | supports | S288c has the YOL057W locus. The record cites a direct assay for dipeptidyl-peptidase activity, GO:0008239, and links the entry to structure 3CSK. The GO cross-reference does not specify Leu-Gly turnover. |
| other-strain | DOI:10.5562/cca2107; PDF text on the second and third pages | partial | This study identifies YOL057W in BY4741 and reports a comparison with the Arg-Arg reporter. Its kinetics cannot be assigned to IFO 1466 or to Leu-Gly. |
| assays | https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl; MICRO:0000330 and assay restrictions on MICRO:0000808 and MICRO:0000812 | supports | MicrO specifies different substrates for the two assays but links both to the product class CHEBI:88330. Its parent for the Leu-Gly molecular function is GO:0004177. |
| structures | ChEBI release 254; CHEBI:90741, 74534, 90347, 27878, 90733, 90476, 88330, 15603, 15428 and 15377 | supports | The starting material and the possible glycine intermediate both belong to the N-(2-naphthyl)carboxamide class. The nitrogen of free 2-naphthylamine no longer has that amide linkage. Free Leu-Gly and the glycine arylamide are distinct possible early products. |
| functions | GO release 2026-07-26; GO:0004177, GO:0008239 and GO:0016805 | supports | The terms distinguish removal of one or two N-terminal residues from a polypeptide and hydrolysis of a dipeptide. None identifies a particular yeast preparation or defines a cellular phenotype. |
| inventory | research/leucyl_glycine_arylamidase_activity-routes-sources-2026-12-27.json; Original page hashes, reported values, ChEBI forms and five balances | supports | The neutral formulas balance for both initial reactions and their possible subsequent hydrolyses. Eliminating the intermediate on either route leaves an identical net reaction. This is a comparison of hypotheses. |
| substrate-row | https://www.brenda-enzymes.org/enzyme.php?OrganismID=984&amp;UniProtAcc=Q08225&amp;ecno=3.4.14.4; Archived BRENDA EC 3.4.14.4, reaction rows tab37r9sr0 and tab37r0sr0, reference 586911 | partial | The Leu-Gly row lists the intact dipeptide among its products. Its UniProt field contains a dash and its reference is the 1990 yeast study. The Ala-Ala row names Q08225 and cites 707596. The page does not supply a second Leu-Gly product measurement. |
| search | Local catalog and archived text; Leu-Gly and glycine reporters, yeast peptidases, IFO 1466 and Q08225 | context_only | The text screen supplied leads for the reporter panel and yeast enzyme. The original 1990 article had only a watermark in its text layer. Its numerical results required inspection of the rendered pages. Two additional worksheet string lists include DPP3 without a match for Q08225, YOL057W or Leu-Gly. |

## Limits And Additional Notes

- Only the Arg-Arg comparison identifies the released dipeptide. The first products for Leu-Gly were not identified in the yeast paper.
- The two proposed orders of cleavage conserve the same atoms. This calculation does not demonstrate either route.
- The archived protein entry and the BY4741 study do not identify the protein in the IFO 1466 preparation.
- Two optional priority assertions failed on the original and revised corpus.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T140127Z-yeast-leu-gly-cleavage-order
kind: record
repository: CultureBotAI/TraitMech
title: Can the yeast arylamidase measurement identify the first bond cleaved?
started_at: '2026-12-27T13:50:49Z'
finished_at: '2026-12-27T14:01:27Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the original article pages, the archived
    protein entry and the reaction balances with the revised record.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The authors distinguished two routes on the Arg-Arg reporter in a yeast extract.
  For Leu-Gly the measured activity and the possible final products leave the first
  cleavage unresolved. The available protein assignment concerns a different strain
  and substrate.
scope:
  description: Test whether hydrolysis of a Leu-Gly arylamide can be assigned to one
    reaction path in the yeast study.
  selection: The earlier comparison raised two possible cleavage orders. The reference
    chemical structures allow an independent check of which products distinguish them.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000178
  exclusions:
  - target: Sequence assignments in diagnostic bacterial isolates
    reason: The selected experiments concern yeast preparations.
  - target: Commercial reagent identity and kinetic reanalysis
    reason: The formal comparison uses defined reference structures and published
      values.
source:
  git_revision: 4c8f0ebe9952d1a0540ef0a2b7ddb41be4b61f48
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
    sha256: da6646949d0992d9dee5fa24d950ebe6f980ffd7766c6d8d7f6bfca7c16eee32
    role: context
  - path: app/dashboard/priority.html
    sha256: 84923933651526cd5986bbc74108c2d41bedf71db7059d11b48257fafdb38431
    role: context
  - path: app/dashboard/priority.json
    sha256: 0b399da73fe93bab3e0cf0993084bc758e04a6380e578fe4d49b099cbc4c6c44
    role: context
  - path: app/discussions/data.js
    sha256: 652799db315e6acef1dc61386376a77c68fe6bd0101671cb7770a6943c20d90e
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
    sha256: 9289316a687393cbe4b6552802c7ba6747de44f859eba47fa1d4c174b6680049
    role: context
  - path: data/traits/physiology/glycine_arylamidase_activity.yaml
    sha256: 2cf6a8bd5dae86e6683e2811435dad94cdb4f35a5cec50a9652142930a9e480c
    role: context
  - path: data/traits/physiology/leucine_arylamidase_activity.yaml
    sha256: 4a82f3184d4f7d0ba7963216a0b5dbec7753a9c827686d56f2dac535600ff1f8
    role: context
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: f36f7f8877c73f446a51a5cc8b4ba6c786cdc044a25913012f32e8f12cca165b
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
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-27T024733Z-codex-75599f.yaml
    sha256: 7b1a3f9b3d36e4cbecd26c0019db73aa6bf818292cc785b5b24aee34a35b13fb
    role: context
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-27T135456Z-codex-18a404.yaml
    sha256: 49a495e356e026e72d8531772ed72aeb1bfbf5e85233e2f8f57a6b322b9bde26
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
    sha256: 2ba27bd3bfd06681edfc7008111db86fa1df92f92c8c201f7e0289f999bb3f07
    role: context
  - path: pages/category/ecology.html
    sha256: 5c395e4c739261b9d8eb43489418c8dd752385bf4d04441f68b0eede4b5a55c1
    role: context
  - path: pages/category/environment.html
    sha256: 57f89d56d50099ffd096f3bc81ef3bd246372c09c4963e97535ac394dee37aa8
    role: context
  - path: pages/category/genomics.html
    sha256: 160de02dfee3dc9244f9ca08377d48b8c42109f927d6796088100ede7335773a
    role: context
  - path: pages/category/metabolism.html
    sha256: f899ada261a26586ecc2095604fdc9a4e3da95ab897253d99f6534602f28e62b
    role: context
  - path: pages/category/morphology.html
    sha256: d13ba65adeb92a22ccc6fa60aa0f18274312d20f2cd931cd6c76dea58cc2781e
    role: context
  - path: pages/category/observation.html
    sha256: d2200c430cb96d3d2c4111ee0ea6b2de081d3b0e2136827da06d55c0a711ddf2
    role: context
  - path: pages/category/other.html
    sha256: dcf160a85c8eed948694075fb166652f96f222851323bc8c22e8a4f0c4972aab
    role: context
  - path: pages/category/physiology.html
    sha256: cb161fd1ae6dc506414b9dc26bc95a55c87b3dd9c408ba3f65eeff7583f2f700
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 3f5f99402a1cd42fdeb086fe9338ae8f5503a3c8fe264d903f4205436b079830
    role: context
  - path: pages/category/upper.html
    sha256: 366478ea08fdd307cdc49a6fc9dbe9075827e82e9c710d4e26b8b12635997d9f
    role: context
  - path: pages/data/traits.json
    sha256: 1fd14cfe9c6af4c5097179b88c5f96912d4a83c0f2e1eca6c5eb7cb3fa1d2338
    role: context
  - path: pages/graph.html
    sha256: 8644a69fc77c3f37f6800e6fa1f4e1c445c00acaff292ffda008e06dd2c98a00
    role: context
  - path: pages/index.html
    sha256: b0faffe0eebc419773c1a82c31133ac2816fc1b1189c04f15edd4007578f7b19
    role: context
  - path: pages/map.html
    sha256: 99206a87aef70aa922e32b7fa6bd801671379fbe043192579757e872df1ed537
    role: context
  - path: pages/sequence-map.html
    sha256: 0818d5016856a0087b2c03b789f6fb6aff7fcfb5422e33422d88a3ea3e13ed68
    role: context
  - path: pages/traits/physiology/leucyl_glycine_arylamidase_activity.html
    sha256: 6ad5d5a23d5410667b9778c2b5ccfaac681b778105f1f14631fc8f8073cb9d2f
    role: context
  - path: pages/umap.html
    sha256: b4d98f9ed05fae6f573f785b1eb53e6a3ca988d39fb3d6646011927ec334164b
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: d1e6d3da06de78232060154b1122c9b9afea2154e49944b7c3e137261f0a80a5
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 3e860df69c14493379f3da74099bb2af3a34cbeb2b3abef4e3655f68f2067f49
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: c26ec1a07b71356945fcb85a7f8a1dbbbad8929cb93e2a722528ffc48e2671fc
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 67f6722a7cb629175efa88d81a072f862b9d9eccfd1ceeff9e53619a42edf873
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: cdbdac89d25ed7ed92c5c5c4122a60437895d34ef63b0ee56752e8f08d140e0a
    role: context
  - path: research/cystine_arylamidase_activity-ssap-research-2026-12-27.md
    sha256: 71f454cfe5a1efc745ff5f69039f91e1d55abe7abb1830d92bbb4bea7f85e4f8
    role: context
  - path: research/cystine_arylamidase_activity-ssap-sources-2026-12-27.json
    sha256: f6311be955d9675a3185bc0192f786d03d2c7658934fd2e63e873cbb6f3112c4
    role: context
  - path: research/glycine_arylamidase_activity-causal-sources-2026-12-13.json
    sha256: 8a088ae0f92264067619988dd8d1d98eaaaa06d18589e51a21df1795ffb807e6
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
  - path: research/leucyl_glycine_arylamidase_activity-routes-research-2026-12-27.md
    sha256: cdcd3904689f01252e7f938493a53c581d5d09e9a2e098ccdc9f58853c223115
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-routes-sources-2026-12-27.json
    sha256: 8570525ba5195b8cc7929d05cf27750dcfa63d6ac7025bf80c8e69f54742623a
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-single-residue-research-2026-12-27.md
    sha256: 6a67ade9128f650869b343ea803116a5ed157b3aa1f89488fee998d18442a5df
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-single-residue-sources-2026-12-27.json
    sha256: e85124623b623a9e84637b61fe3460a18deec9eada11a0683bbf09d1bfcf3d50
    role: context
  - path: reviews/structured/20261226T133629Z-leucyl-glycine-reporter/review.yaml
    sha256: a3d1cd48e3c2b76b7997d4beaec5df343324cba8ebd1b45ca79d61388eb15e62
    role: context
  - path: reviews/structured/20261226T201040Z-leugly-source-organisms/review.yaml
    sha256: 9e91df0c13161b862a7d5441ae5805425a743120c662c17ce0bc71d38f3b1613
    role: context
  - path: reviews/structured/20261227T025448Z-leu-gly-single-residue-tests/review.md
    sha256: b3e0446a4b4a5cf0e111e98a6f5d5c81ebdc8f3b98b5b2398b082dc7b0d72b98
    role: context
  - path: reviews/structured/20261227T025448Z-leu-gly-single-residue-tests/review.yaml
    sha256: e7c5fb56818b0cf1e02d32bf1d098cbdbededf1894c4fc330e31d87a1c7d3fad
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
  target_id: traitmech:000178
  path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  label: leucyl glycine arylamidase activity
  ownership_note: Check whether the yeast measurements distinguish release of intact
    Leu-Gly from sequential cleavage. Verify protein identity, the MicrO assay, ChEBI
    structures and the scope of the proposed molecular functions.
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
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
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
  summary: The UniProt audit reported no findings for 634 uses.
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
  summary: The ontology question has three pieces of evidence and the protein question
    has nine. All 1,072 other discussions are unchanged.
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
  summary: The local validator matched 362 canonical labels, one synonym and one exception.
    It skipped 122 entries without adapters.
  target_ids:
  - traitmech:000178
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
  - traitmech:000178
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000178
  command: just validate data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000178
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 387 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000178
  command: uv run --offline pytest -q --tb=short tests/test_discussions_deep_links.py
    tests/test_audit_discussions_data.py tests/test_audit_discussion_anchors.py tests/test_verify_snippets.py
    tests/test_audit_uniprot_grounding.py tests/test_audit_predicate_domains.py tests/test_ground_causal_nodes.py
    tests/test_ground_causal_predicates.py tests/test_audit_canonical_examples.py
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
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000178
  command: just validate-strict data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 970 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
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
  summary: The validator rejected a missing reference and an invalid support code
    on the new discussion evidence. The candidate passed the writer and the checks
    for snippets, anchors and graph integrity.
  target_ids:
  - traitmech:000178
  command: Guarded candidate write and focused audits
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Four additional excerpts and two existing occurrences match their source
    pages or definitions. Independent sums give the same products after full hydrolysis
    through either route.
  target_ids:
  - traitmech:000178
  command: Check the yeast papers, assay restrictions and the two possible reaction
    orders
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Both questions, their rationales and twelve discussion excerpts appear
    on the page. The exported data match the revised record. The priority table is
    unchanged.
  target_ids:
  - traitmech:000178
  command: Compare the HTML and the exported record with the guarded write
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 970 examples resolve. All 88 label differences on other records are
    identical before and after the change.
  target_ids:
  - traitmech:000178
  command: Compare all canonical examples with the July 2026 NCBI taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - traitmech:000178
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 129 recorded inputs match the local source commit.
  target_ids:
  - traitmech:000178
  command: Native review inspection and local Git blob comparison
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
  - traitmech:000178
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Both versions give the same 20 recommendations for pH and salinity traits.
    All scores and recommendations are unchanged. The two assertions failed on the
    same lines for both revisions.
  target_ids:
  - traitmech:000178
  command: Compare both queues with their source records and repeat the two failing
    tests on each
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  locator: Evidence for IFO 1466 and the two open discussions
  accessed_at: '2026-12-27T14:01:27Z'
  support: supports
  summary: The record retains four canonical examples and distinguishes the cellular
    phenotype from an assay and the activity of a particular enzyme.
  snapshot_sha256: f36f7f8877c73f446a51a5cc8b4ba6c786cdc044a25913012f32e8f12cca165b
- evidence_id: extract
  kind: primary_source
  reference: DOI:10.1248/cpb.38.246
  locator: Pages 246–247, soluble fraction comparison and Figure 1
  accessed_at: '2026-12-27T14:01:27Z'
  support: supports
  summary: The strain was Saccharomyces cerevisiae IFO 1466. In the soluble fraction
    the reported specific activities with bestatin were about 0.62% of the untreated
    value for Arg and 52.58% for Arg-Arg. Figure 1 compares the two reporters under
    different inhibitor conditions.
  snapshot_sha256: 209d38957276cfabef614a881efc2fe738a870ccb3924efe4ec115c63f1e71cb
- evidence_id: purification
  kind: primary_source
  reference: DOI:10.1248/cpb.38.246
  locator: Page 247, Table I and paragraph below it
  accessed_at: '2026-12-27T14:01:27Z'
  support: supports
  summary: The final preparation retained 0.28 out of 1.50 µmol/min of Arg-Arg activity.
    The table prints 0.000 for Arg in that fraction. The authors report detecting
    the intact Arg-Arg coproduct. The chromatogram is absent.
  snapshot_sha256: 209d38957276cfabef614a881efc2fe738a870ccb3924efe4ec115c63f1e71cb
- evidence_id: substrates
  kind: primary_source
  reference: DOI:10.1248/cpb.38.246
  locator: Page 247, Table III and footnote, and conclusion on page 248
  accessed_at: '2026-12-27T14:01:27Z'
  support: supports
  summary: Leu-Gly has 30.8% relative activity with Arg-Arg as reference. Gly-Gly
    has zero. A single glycine reporter is absent from this comparison. The authors
    leave the molecular identity of the enzyme open.
  snapshot_sha256: 209d38957276cfabef614a881efc2fe738a870ccb3924efe4ec115c63f1e71cb
- evidence_id: reference
  kind: database
  reference: UniProtKB:Q08225
  locator: Entry 190, sequence 1, strain, gene and database annotations
  accessed_at: '2026-12-27T14:01:27Z'
  support: supports
  summary: S288c has the YOL057W locus. The record cites a direct assay for dipeptidyl-peptidase
    activity, GO:0008239, and links the entry to structure 3CSK. The GO cross-reference
    does not specify Leu-Gly turnover.
  snapshot_sha256: ec4fa096a8d38b37d45a64f3184ad32ae015b13fb31218b56333067cf397b3f9
- evidence_id: other-strain
  kind: primary_source
  reference: DOI:10.5562/cca2107
  locator: PDF text on the second and third pages
  accessed_at: '2026-12-27T14:01:27Z'
  support: partial
  summary: This study identifies YOL057W in BY4741 and reports a comparison with the
    Arg-Arg reporter. Its kinetics cannot be assigned to IFO 1466 or to Leu-Gly.
  snapshot_sha256: b1e8e58e17054b9f0f86a90ae4ffc0dbd3d8f4ac91ee95b913d17d83dcafb122
- evidence_id: assays
  kind: authority
  reference: https://raw.githubusercontent.com/carrineblank/MicrO/73963269d9a681157d710f272f8e65e4f7e8897e/MicrOandImportModules/MicrO.owl
  locator: MICRO:0000330 and assay restrictions on MICRO:0000808 and MICRO:0000812
  accessed_at: '2026-12-27T14:01:27Z'
  support: supports
  summary: MicrO specifies different substrates for the two assays but links both
    to the product class CHEBI:88330. Its parent for the Leu-Gly molecular function
    is GO:0004177.
  snapshot_sha256: ef21dbfab755143a9c390ad274d4e1405f344f6a8dbfbd749de09af0b4b54910
- evidence_id: structures
  kind: authority
  reference: ChEBI release 254
  locator: CHEBI:90741, 74534, 90347, 27878, 90733, 90476, 88330, 15603, 15428 and
    15377
  accessed_at: '2026-12-27T14:01:27Z'
  support: supports
  summary: The starting material and the possible glycine intermediate both belong
    to the N-(2-naphthyl)carboxamide class. The nitrogen of free 2-naphthylamine no
    longer has that amide linkage. Free Leu-Gly and the glycine arylamide are distinct
    possible early products.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: functions
  kind: authority
  reference: GO release 2026-07-26
  locator: GO:0004177, GO:0008239 and GO:0016805
  accessed_at: '2026-12-27T14:01:27Z'
  support: supports
  summary: The terms distinguish removal of one or two N-terminal residues from a
    polypeptide and hydrolysis of a dipeptide. None identifies a particular yeast
    preparation or defines a cellular phenotype.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: inventory
  kind: record_content
  reference: research/leucyl_glycine_arylamidase_activity-routes-sources-2026-12-27.json
  locator: Original page hashes, reported values, ChEBI forms and five balances
  accessed_at: '2026-12-27T14:01:27Z'
  support: supports
  summary: The neutral formulas balance for both initial reactions and their possible
    subsequent hydrolyses. Eliminating the intermediate on either route leaves an
    identical net reaction. This is a comparison of hypotheses.
  snapshot_sha256: 8570525ba5195b8cc7929d05cf27750dcfa63d6ac7025bf80c8e69f54742623a
- evidence_id: substrate-row
  kind: database
  reference: https://www.brenda-enzymes.org/enzyme.php?OrganismID=984&UniProtAcc=Q08225&ecno=3.4.14.4
  locator: Archived BRENDA EC 3.4.14.4, reaction rows tab37r9sr0 and tab37r0sr0, reference
    586911
  accessed_at: '2026-12-27T14:01:27Z'
  support: partial
  summary: The Leu-Gly row lists the intact dipeptide among its products. Its UniProt
    field contains a dash and its reference is the 1990 yeast study. The Ala-Ala row
    names Q08225 and cites 707596. The page does not supply a second Leu-Gly product
    measurement.
  snapshot_sha256: ea2d9ccb48f59d936cbaa90ca1f9ffcf4e36e24a8d2f4f8cc53af008f090dfd3
- evidence_id: search
  kind: search
  reference: Local catalog and archived text
  locator: Leu-Gly and glycine reporters, yeast peptidases, IFO 1466 and Q08225
  accessed_at: '2026-12-27T14:01:27Z'
  support: context_only
  summary: The text screen supplied leads for the reporter panel and yeast enzyme.
    The original 1990 article had only a watermark in its text layer. Its numerical
    results required inspection of the rendered pages. Two additional worksheet string
    lists include DPP3 without a match for Q08225, YOL057W or Leu-Gly.
  snapshot_sha256: a3ebb3ae11228ffaef090718a47f6db18a38e89ceea5276dcd2944af9d87441d
  search_scope: Searched 2,307 catalog entries and checked 7,399 local objects by
    hash, including ignored source files. Screened PDF text and selected ZIP and Office
    members. Uncached objects, size limits and image-only text limit discovery. No
    new acquisition or optical character recognition.
assessments:
- assessment_id: separation
  area: evidence
  topic: What evidence supports two routes in the original extract?
  outcome: supported
  summary: The reporters differed in sensitivity to bestatin and the profiles separated.
    The authors proposed two routes for Arg-Arg. That comparison gives no fraction
    for either route on Leu-Gly.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - extract
  - purification
- assessment_id: denominator
  area: consistency
  topic: Do the percentages describe the same measurement?
  outcome: supported
  summary: The soluble fraction comparison uses each untreated activity as its own
    denominator. The 18.7% yield concerns recovery of Arg-Arg activity. The 30.8%
    result compares Leu-Gly with Arg-Arg in Table III.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - extract
  - purification
  - substrates
  - inventory
- assessment_id: intermediate
  area: graph
  topic: Which products would distinguish the mechanisms?
  outcome: concern
  summary: An early intact Leu-Gly coproduct and a glycine arylamide intermediate
    would support different first cuts. Further hydrolysis could lead to the same
    final products. The measured reporter signal alone cannot resolve the order.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - substrates
  - structures
  - inventory
- assessment_id: annotation
  area: grounding
  topic: Can the ontology identify the first bond cleaved?
  outcome: supported
  summary: MicrO assigns a single-residue parent to the molecular function. Its product
    class includes both substrates. An assay name or a broad GO annotation cannot
    resolve the reaction sequence.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - assays
  - structures
  - functions
  - record
- assessment_id: protein
  area: identity
  topic: Does the sequence-based study identify the IFO 1466 protein?
  outcome: concern
  summary: The locus and strain are specific to the sequence records. Neither the
    annotation nor a comparison with Arg-Arg links the activity on Leu-Gly to this
    protein in IFO 1466.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - reference
  - other-strain
  - substrates
  - substrate-row
- assessment_id: scope
  area: provenance
  topic: How far does the review extend?
  outcome: supported
  summary: The original 1990 pages were checked visually against reproductions from
    the same PDF. The later article check used text, and the balances use neutral
    formulas from the stated ontology release. The screen is incomplete for uncached
    and image-only material.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - search
  - inventory
  - extract
  - other-strain
findings:
- finding_id: protein-and-cleavage-gap
  issue_key: leucyl-glycine-arylamidase-protein-and-cleavage-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The yeast measurement leaves the first products and protein unresolved
  description: The first products distinguish the two proposed routes. Full hydrolysis
    could give the same end products. The sequence-defined experiment concerns Arg-Arg,
    whereas the Leu-Gly result comes from a partially purified preparation with no
    established sequence identity.
  target_ids:
  - traitmech:000178
  field_paths:
  - causal_graphs
  - discussions#leucyl-glycine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - extract
  - purification
  - substrates
  - reference
  - other-strain
  - structures
  - substrate-row
  - inventory
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: resolve-protein-and-cleavage
  description: Look for a measurement that identifies the first products of the Leu-Gly
    reporter in a preparation linked to an exact protein sequence. Preserve strain
    and substrate identity.
  finding_ids:
  - protein-and-cleavage-gap
  target_ids:
  - traitmech:000178
  owner_paths:
  - repository: CultureBotAI/TraitMech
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
- research/leucyl_glycine_arylamidase_activity-routes-sources-2026-12-27.json
- research/leucyl_glycine_arylamidase_activity-routes-research-2026-12-27.md
- history/records/leucyl_glycine_arylamidase_activity/2026-12-27T135456Z-codex-18a404.yaml
- research/leucyl_glycine_arylamidase_activity-causal-sources-2026-12-13.json
- research/leucyl_glycine_arylamidase_activity-causal-research-2026-12-13.md
- data/traits/physiology/glycine_arylamidase_activity.yaml
- data/traits/physiology/leucine_arylamidase_activity.yaml
- reviews/structured/20261227T025448Z-leu-gly-single-residue-tests/review.yaml
- reviews/structured/20261226T133629Z-leucyl-glycine-reporter/review.yaml
- research/leucyl_glycine_arylamidase_activity-mechanism-followup-2026-12-19.json
- research/leucyl_glycine_arylamidase_activity-reporter-sources-2026-12-26.json
limitations:
- Only the Arg-Arg comparison identifies the released dipeptide. The first products
  for Leu-Gly were not identified in the yeast paper.
- The two proposed orders of cleavage conserve the same atoms. This calculation does
  not demonstrate either route.
- The archived protein entry and the BY4741 study do not identify the protein in the
  IFO 1466 preparation.
- Two optional priority assertions failed on the original and revised corpus.
tags:
- microbiology
- yeast
- arylamidase
```
