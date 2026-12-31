# Which yeast reporter assays support the Q08225 assignment?

- Review: 20261227T175052Z-yeast-dipeptidyl-peptidase-assays
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-27T17:39:27Z
- Finished UTC: 2026-12-27T17:50:52Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The direct assay annotation and four Q08225 reaction rows cite the same study. The Leu-Gly row cites Watanabe and gives no protein accession. The database also omits one low positive reading from the original paper, so an omitted reporter cannot be treated as a negative result.

## Scope And Provenance

Assess yeast protein identity and substrate specificity for leucyl glycine arylamidase activity.

Selection: The earlier review left a direct assay annotation to check against the specific substrate and organism.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 601ed04d59eab4afc072859072791d811ec17dfe.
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
| audit uniprot | passed | True | traitmech:000178 | The UniProt audit reported no findings for 637 uses. |
| ground nodes | passed | True | traitmech:000178 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000178 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000178 | The open discussion distinguishes a broad function from activity on the reporter. All 1,073 other discussions are unchanged. |
| validate history | passed | True | traitmech:000178 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000178 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000178 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000178 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000178 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000178 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000178 | History validation found zero invalid links. |
| strict recheck | passed | True | traitmech:000178 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000178 | All 975 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | traitmech:000178 | All 45 additional tests passed for discussion anchors and data, curation events, and offline snippet verification. |
| candidate | passed | True | traitmech:000178 | The trial passed. The validator rejected a missing source reference and an invalid support value. |
| source check | passed | True | traitmech:000178 | Five cited excerpts were checked against the originals. The PubMed identifier on the activity annotation matches BRENDA reference 707596. |
| rendered | passed | True | traitmech:000178 | The direct observation, comparison, citation and discussion appear on the trait page. The four examples and the other 1,129 records are unchanged. |
| taxonomy | passed | True | traitmech:000178 | All 975 examples resolve. All 88 label differences on other records are identical before and after the change. |
| qc | passed | True | traitmech:000178 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | traitmech:000178 | All 135 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | traitmech:000178 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | traitmech:000178 | Both versions give the same 20 recommendations for pH and salinity traits. All priority rows were identical. Leucyl glycine arylamidase activity still lacks a causal graph. The two assertions failed on the same lines for both revisions. |

## Scientific And Domain Assessments

### How many independent sources do the four rows and direct assay annotation identify?

provenance: supported. Targets: traitmech:000178.

They identify one paper by its PubMed identifier. A second set of Q08225 rows concerns only Ala-Ala and Arg-Arg.

### What does a missing reaction row mean?

evidence: supported. Targets: traitmech:000178.

BRENDA indexes five of the ten entries in the earlier table. The omissions include zero readings and the small positive reading for Ser-Tyr. Absence from this view leaves activity unknown.

### Does the reagent list expand the measured panel?

consistency: supported. Targets: traitmech:000178.

Gly-Phe occurs among the listed materials. The specificity paragraph gives four other readings. Inferring a fifth value would conflate availability with observation.

### Do the tagged control values disagree?

evidence: supported. Targets: traitmech:000178.

Converting both the estimate and its uncertainty from minutes to seconds gives the same pair of numbers. The agreement does not demonstrate independent replication. Both controls concern Arg-Arg.

### Can the reference sequence explain the historical Leu-Gly reading?

grounding: concern. Targets: traitmech:000178.

Neither the S288c accession nor the BY4741 comparison identifies the enzyme in the IFO 1466 fraction. Ranking Arg-Arg above Ala-Ala is insufficient to identify a protein.

### Which causal link remains missing?

graph: unknown. Targets: traitmech:000178.

There is no verified pairing of the exact reporter with an identified protein in this comparison. The identity of the first products also remains open.

## Findings

### protein-and-cleavage-gap: The yeast measurement leaves the first products and protein unresolved

major / open / confirmed; issue key: leucyl-glycine-arylamidase-protein-and-cleavage-gap.

The assay annotation and the four substrate rows share one citation. The Leu-Gly measurement cites a separate preparation whose enzyme identity and first products are unresolved. A missing reaction row supplies no negative measurement.

## Recommended Actions And Acceptance Checks

### resolve-protein-and-cleavage

Look for a measurement that identifies the first products of the Leu-Gly reporter in a preparation linked to an exact protein sequence. Preserve strain and substrate identity.

- Verify the reported substrate, its free amino terminus and the identity of the coproduct in the same experiment.
- Check the sample against a sequence reference. A database page title, the name of a peptidase or turnover of a different substrate cannot establish this link.
- Preserve the distinction between a partially purified preparation, an identified protein and whole-cell reactions.
- Check substrate-specific claims against original measurements. Deduplicate database citations by publication and distinguish an omitted row from a measured zero.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml; Open discussion on the protein and order of cleavage | supports | The yeast result remains attributed to an IFO 1466 preparation. The discussion now traces the direct activity annotation and distinguishes a missing reaction row from a measured zero. |
| assay | DOI:10.1248/cpb.38.246; Table III, page 247, all ten rows and footnote | supports | Leu-Gly gave 30.8 and Ser-Tyr gave 0.02 relative to 100 for Arg-Arg. Four other reporters gave zero. The table measures relative activity in a partially purified yeast preparation. |
| protein | https://rest.uniprot.org/uniprotkb/Q08225.json; Q08225 entry 190, organism, locus and GO:0008239 cross-reference | supports | The S288c sequence is YOL057W. The IDA:SGD evidence attached to the function identifies PMID 19825391. The function alone gives no substrate sequence. |
| rows | https://www.brenda-enzymes.org/enzyme.php?OrganismID=984&amp;UniProtAcc=Q08225&amp;ecno=3.4.14.4; Substrates and products, tab37r0sr0 through tab37r10sr0 | supports | The four Q08225 rows under 707596 concern Ala-Ala, Ala-Phe, Arg-Arg and His-Ser. Reference 732012 repeats two of these with explicit stereochemistry. The Leu-Gly row has no accession. |
| references | https://www.brenda-enzymes.org/enzyme.php?OrganismID=984&amp;UniProtAcc=Q08225&amp;ecno=3.4.14.4; References 586911, 707596 and 732012 | supports | The 1990 paper is PMID 2186875. The 2010 paper is PMID 19825391. The 2014 paper is PMID 24136327. This is a reference lookup within the same snapshot. |
| specimens | https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf; Printed pages 24, 26, 33, 44 and 54 | supports | The dissertation identifies BY4741 and YOL057W. Q08225 appears in a list of sequences for comparison. The materials include Gly-Phe. A list of purchased reporters cannot establish turnover. |
| panel | https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf; Printed pages 71 and 94 | supports | The four relative activities for the tagged protein concern the four reporters indexed under 707596. The discussion compares the Arg-Arg and Ala-Ala rankings with Watanabe and notes possible contributions of substrate inhibition and incomplete purification to the activity difference. |
| control | https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf; Tables 4.2 and 4.5 and designation of the tagged wild type on page 73 | supports | The tagged wild type in Table 4.5 has an Arg-Arg turnover number of 0.2486 ± 0.056 per second and a Michaelis constant of 15.18 ± 3.03 micromolar. |
| article | DOI:10.5562/cca2107; Pages 536–537, Table 2 and reference 11 on page 540 | supports | The BY4741 study reports 14.916 ± 3.36 per minute for the wild type on Arg-Arg. Reference 11 matches the 2010 Biochimie citation. |
| archive | research/leucyl_glycine_arylamidase_activity-yeast-sources-2026-12-27.json; Reaction table and comparison of controls | supports | The inventory ties five excerpts to five archived objects. It gives the ten readings, the five omissions and the control values in their reported units. |
| prior | reviews/structured/20261227T140127Z-yeast-leu-gly-cleavage-order/review.yaml; Previous finding on protein identity and first products | context_only | The prior review distinguishes cleavage orders that can give the same final products. Its open finding remains applicable. |

## Limits And Additional Notes

- The indexed 2010 and 2014 studies were checked through database entries and available citations. Their full texts were unavailable in this comparison.
- The searchable local material included ignored files, multibyte text and selected ZIP members. Image-only material and uninspected archive members limit conclusions about absence.
- The local product check skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261227T175052Z-yeast-dipeptidyl-peptidase-assays
kind: record
repository: CultureBotAI/TraitMech
title: Which yeast reporter assays support the Q08225 assignment?
started_at: '2026-12-27T17:39:27Z'
finished_at: '2026-12-27T17:50:52Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the original table image, traced the nested
    evidence identifier, matched the substrate rows and converted the control values
    to common units.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The direct assay annotation and four Q08225 reaction rows cite the same study.
  The Leu-Gly row cites Watanabe and gives no protein accession. The database also
  omits one low positive reading from the original paper, so an omitted reporter cannot
  be treated as a negative result.
scope:
  description: Assess yeast protein identity and substrate specificity for leucyl
    glycine arylamidase activity.
  selection: The earlier review left a direct assay annotation to check against the
    specific substrate and organism.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000178
  exclusions:
  - target: Attribution of the diagnostic isolate reactions
    reason: The yeast studies do not identify the proteins in the bacterial isolates.
source:
  git_revision: 601ed04d59eab4afc072859072791d811ec17dfe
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
    sha256: 837a12164f7d4f8294855cdd390e8360e40a7a86af35d3b05b28051ba9687ca6
    role: context
  - path: app/dashboard/priority.json
    sha256: e335795e50fe18e0bc858d8ecf77d1ca341ed40d6ec505e50b3c36f5df0c2216
    role: context
  - path: app/discussions/data.js
    sha256: 5a69d95ea0a70afc325f27ad0b07e5dc128cb7026bc32da38299ceb9c361feb2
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
    sha256: 58503b5e413229228eb4c3e602750d105a0fda12dfee3387835a1a6c2dc51357
    role: context
  - path: data/traits/physiology/glycine_arylamidase_activity.yaml
    sha256: 2cf6a8bd5dae86e6683e2811435dad94cdb4f35a5cec50a9652142930a9e480c
    role: context
  - path: data/traits/physiology/leucine_arylamidase_activity.yaml
    sha256: 4a82f3184d4f7d0ba7963216a0b5dbec7753a9c827686d56f2dac535600ff1f8
    role: context
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: 55f1e4bdffce91fe772f92ed2be1acc5a984d5454077719df1341c935646db44
    role: target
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
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-27T174435Z-codex-61e46c.yaml
    sha256: a5b91665498c0df5def91e255235cbe350ffcd5f337c1136d1238662459f04b5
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
    sha256: dd1370743403dd7581e8b4b8cda9a477248f14aa26c71924bbf59fd16fe50f3f
    role: context
  - path: pages/category/ecology.html
    sha256: 3101a25112055f7597f36464902a85c4265689aec21a4730053b3df6257a4023
    role: context
  - path: pages/category/environment.html
    sha256: e61297f48f3930273a2ac1789e76acdb4ee773aff870acf8f6d4350609858ba7
    role: context
  - path: pages/category/genomics.html
    sha256: f10bdc4f34a6bd2ae05335725ccd4b9869d591985b1f139232ef30533c908617
    role: context
  - path: pages/category/metabolism.html
    sha256: c6a95e315fbebb37be67b8a0df709a3fc00965f09b8b14a073ab6baf236ea7f4
    role: context
  - path: pages/category/morphology.html
    sha256: 78e73540cbc1006b862fb7860a8448e34954f61be251c5a89069164b31704c09
    role: context
  - path: pages/category/observation.html
    sha256: a0392bd07ba027479c6ab5bcd0b1e9c86273801aef1ceb85f073a51f4b5e8354
    role: context
  - path: pages/category/other.html
    sha256: 3d6e12f22350edd50ef4ec3cc0dc98226602d9463b82035f519ef2ff38272cfe
    role: context
  - path: pages/category/physiology.html
    sha256: 04ded5331e175db5551ca525492f4d80ff2008d08653cbc90a4c0a244898bf12
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 1273d0ce5f046d77d9c72c9a5b01f833d0c95176e4758e163731a48f42112e3e
    role: context
  - path: pages/category/upper.html
    sha256: a7281df9588453bbee40fadc5dc89e635edf0e6054c4652eba59eb1519e23c4b
    role: context
  - path: pages/data/traits.json
    sha256: 5f3a5488d1f1d6622a421b1178c4672665b1dd69abbf5555316fb3cfd60ef49b
    role: context
  - path: pages/graph.html
    sha256: d72cc65e074a2d10950df7d82a968d6e3fc6266b987f9b7f0a85590da0eeef7a
    role: context
  - path: pages/index.html
    sha256: 9120597ab054bd27981a8d24c69fb2feb51ad1c7ad8c45adffe01d8e39ff6bd6
    role: context
  - path: pages/map.html
    sha256: 8c15818a427e0241ad2d1fc4c52e778fa6eeba9e05f1f50dc1b4c2a7ee673fb3
    role: context
  - path: pages/sequence-map.html
    sha256: 4150662ca5e2aadb4203ae5c3ca59611ccf7929bb90155e93c3b621cef1771db
    role: context
  - path: pages/traits/physiology/leucyl_glycine_arylamidase_activity.html
    sha256: 08b0564ac29c5f1c3e81bbe68e512815c5fe6b429f7b94491d2e8536688525fc
    role: context
  - path: pages/umap.html
    sha256: 8e451ee2664e308f53bd31b9b9824e79c8886ef1c68f101b4b882dbe28768d90
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 2d16aff7eacdb91d44716456d193fa065e6850c3146bfa572cd549efe4f93402
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 46e23791f60b1c9f935caab56fd538206074598c4bc2693ca750769fe5c996a3
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 391a69992c912d19d9f3fc872a512b1966c7bcfea1783bf2c171e22676224e16
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: 47622eafef82f5ba47e10d78172993a31cec66135965acba0de2aedb8616a7b8
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 446fe9482673515406b2e0aaf45f874caa092da2b8671aadd452dfce2b556b81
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
  - path: research/leucyl_glycine_arylamidase_activity-yeast-research-2026-12-27.md
    sha256: 2718ed93771b393b7388a023123dc25ba194d49073828214fd2892a41d56fb81
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-yeast-sources-2026-12-27.json
    sha256: 35aca633282fc0ae1d25d4eee2dc883d1e5ebb8cfd6bd4879209cc645e8a2a81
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
  - path: reviews/structured/20261227T140127Z-yeast-leu-gly-cleavage-order/review.md
    sha256: 0f9160bf7c2c256c1539da1bed04df13897b72fd8715f30d7455e791bc8989b7
    role: context
  - path: reviews/structured/20261227T140127Z-yeast-leu-gly-cleavage-order/review.yaml
    sha256: 81914d59c02e2493cc06af6b2730cb9a6458c060490482c714927ae58097ed83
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
  ownership_note: Test whether the yeast substrate panels or the direct assay annotation
    for Q08225 identify the catalyst of Leu-Gly turnover. Compare the original preparation
    with the yeast studies tied to a gene and accession.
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
  summary: The UniProt audit reported no findings for 637 uses.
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
  summary: The open discussion distinguishes a broad function from activity on the
    reporter. All 1,073 other discussions are unchanged.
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
  summary: All 975 examples passed structural checks. Taxon resolution was checked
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
  summary: The trial passed. The validator rejected a missing source reference and
    an invalid support value.
  target_ids:
  - traitmech:000178
  command: Validate a trial record and check two invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Five cited excerpts were checked against the originals. The PubMed identifier
    on the activity annotation matches BRENDA reference 707596.
  target_ids:
  - traitmech:000178
  command: Compare the primary tables, substrate names and database evidence references
    with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The direct observation, comparison, citation and discussion appear on the
    trait page. The four examples and the other 1,129 records are unchanged.
  target_ids:
  - traitmech:000178
  command: Compare the rendered evidence and discussion with the source
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 975 examples resolve. All 88 label differences on other records are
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
  summary: All 135 recorded inputs match the local source commit.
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
    All priority rows were identical. Leucyl glycine arylamidase activity still lacks
    a causal graph. The two assertions failed on the same lines for both revisions.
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
  locator: Open discussion on the protein and order of cleavage
  accessed_at: '2026-12-27T17:50:52Z'
  support: supports
  summary: The yeast result remains attributed to an IFO 1466 preparation. The discussion
    now traces the direct activity annotation and distinguishes a missing reaction
    row from a measured zero.
  snapshot_sha256: 55f1e4bdffce91fe772f92ed2be1acc5a984d5454077719df1341c935646db44
- evidence_id: assay
  kind: primary_source
  reference: DOI:10.1248/cpb.38.246
  locator: Table III, page 247, all ten rows and footnote
  accessed_at: '2026-12-27T17:50:52Z'
  support: supports
  summary: Leu-Gly gave 30.8 and Ser-Tyr gave 0.02 relative to 100 for Arg-Arg. Four
    other reporters gave zero. The table measures relative activity in a partially
    purified yeast preparation.
  snapshot_sha256: 209d38957276cfabef614a881efc2fe738a870ccb3924efe4ec115c63f1e71cb
- evidence_id: protein
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q08225.json
  locator: Q08225 entry 190, organism, locus and GO:0008239 cross-reference
  accessed_at: '2026-12-27T17:50:52Z'
  support: supports
  summary: The S288c sequence is YOL057W. The IDA:SGD evidence attached to the function
    identifies PMID 19825391. The function alone gives no substrate sequence.
  snapshot_sha256: ec4fa096a8d38b37d45a64f3184ad32ae015b13fb31218b56333067cf397b3f9
- evidence_id: rows
  kind: database
  reference: https://www.brenda-enzymes.org/enzyme.php?OrganismID=984&UniProtAcc=Q08225&ecno=3.4.14.4
  locator: Substrates and products, tab37r0sr0 through tab37r10sr0
  accessed_at: '2026-12-27T17:50:52Z'
  support: supports
  summary: The four Q08225 rows under 707596 concern Ala-Ala, Ala-Phe, Arg-Arg and
    His-Ser. Reference 732012 repeats two of these with explicit stereochemistry.
    The Leu-Gly row has no accession.
  snapshot_sha256: ea2d9ccb48f59d936cbaa90ca1f9ffcf4e36e24a8d2f4f8cc53af008f090dfd3
- evidence_id: references
  kind: database
  reference: https://www.brenda-enzymes.org/enzyme.php?OrganismID=984&UniProtAcc=Q08225&ecno=3.4.14.4
  locator: References 586911, 707596 and 732012
  accessed_at: '2026-12-27T17:50:52Z'
  support: supports
  summary: The 1990 paper is PMID 2186875. The 2010 paper is PMID 19825391. The 2014
    paper is PMID 24136327. This is a reference lookup within the same snapshot.
  snapshot_sha256: ea2d9ccb48f59d936cbaa90ca1f9ffcf4e36e24a8d2f4f8cc53af008f090dfd3
- evidence_id: specimens
  kind: primary_source
  reference: https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf
  locator: Printed pages 24, 26, 33, 44 and 54
  accessed_at: '2026-12-27T17:50:52Z'
  support: supports
  summary: The dissertation identifies BY4741 and YOL057W. Q08225 appears in a list
    of sequences for comparison. The materials include Gly-Phe. A list of purchased
    reporters cannot establish turnover.
  snapshot_sha256: 9377e02b79bea29ea8fa1a20eae7395059c07b9ffc7f1f6f4cae0b9dac6c0284
- evidence_id: panel
  kind: primary_source
  reference: https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf
  locator: Printed pages 71 and 94
  accessed_at: '2026-12-27T17:50:52Z'
  support: supports
  summary: The four relative activities for the tagged protein concern the four reporters
    indexed under 707596. The discussion compares the Arg-Arg and Ala-Ala rankings
    with Watanabe and notes possible contributions of substrate inhibition and incomplete
    purification to the activity difference.
  snapshot_sha256: 9377e02b79bea29ea8fa1a20eae7395059c07b9ffc7f1f6f4cae0b9dac6c0284
- evidence_id: control
  kind: primary_source
  reference: https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf
  locator: Tables 4.2 and 4.5 and designation of the tagged wild type on page 73
  accessed_at: '2026-12-27T17:50:52Z'
  support: supports
  summary: The tagged wild type in Table 4.5 has an Arg-Arg turnover number of 0.2486
    ± 0.056 per second and a Michaelis constant of 15.18 ± 3.03 micromolar.
  snapshot_sha256: 9377e02b79bea29ea8fa1a20eae7395059c07b9ffc7f1f6f4cae0b9dac6c0284
- evidence_id: article
  kind: primary_source
  reference: DOI:10.5562/cca2107
  locator: Pages 536–537, Table 2 and reference 11 on page 540
  accessed_at: '2026-12-27T17:50:52Z'
  support: supports
  summary: The BY4741 study reports 14.916 ± 3.36 per minute for the wild type on
    Arg-Arg. Reference 11 matches the 2010 Biochimie citation.
  snapshot_sha256: b1e8e58e17054b9f0f86a90ae4ffc0dbd3d8f4ac91ee95b913d17d83dcafb122
- evidence_id: archive
  kind: record_content
  reference: research/leucyl_glycine_arylamidase_activity-yeast-sources-2026-12-27.json
  locator: Reaction table and comparison of controls
  accessed_at: '2026-12-27T17:50:52Z'
  support: supports
  summary: The inventory ties five excerpts to five archived objects. It gives the
    ten readings, the five omissions and the control values in their reported units.
  snapshot_sha256: 35aca633282fc0ae1d25d4eee2dc883d1e5ebb8cfd6bd4879209cc645e8a2a81
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261227T140127Z-yeast-leu-gly-cleavage-order/review.yaml
  locator: Previous finding on protein identity and first products
  accessed_at: '2026-12-27T17:50:52Z'
  support: context_only
  summary: The prior review distinguishes cleavage orders that can give the same final
    products. Its open finding remains applicable.
  snapshot_sha256: 81914d59c02e2493cc06af6b2730cb9a6458c060490482c714927ae58097ed83
assessments:
- assessment_id: citation
  area: provenance
  topic: How many independent sources do the four rows and direct assay annotation
    identify?
  outcome: supported
  summary: They identify one paper by its PubMed identifier. A second set of Q08225
    rows concerns only Ala-Ala and Arg-Arg.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - protein
  - references
  - rows
- assessment_id: negative
  area: evidence
  topic: What does a missing reaction row mean?
  outcome: supported
  summary: BRENDA indexes five of the ten entries in the earlier table. The omissions
    include zero readings and the small positive reading for Ser-Tyr. Absence from
    this view leaves activity unknown.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - assay
  - rows
  - archive
- assessment_id: materials
  area: consistency
  topic: Does the reagent list expand the measured panel?
  outcome: supported
  summary: Gly-Phe occurs among the listed materials. The specificity paragraph gives
    four other readings. Inferring a fifth value would conflate availability with
    observation.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - specimens
  - panel
- assessment_id: rates
  area: evidence
  topic: Do the tagged control values disagree?
  outcome: supported
  summary: Converting both the estimate and its uncertainty from minutes to seconds
    gives the same pair of numbers. The agreement does not demonstrate independent
    replication. Both controls concern Arg-Arg.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - article
  - control
  - archive
- assessment_id: assignment
  area: grounding
  topic: Can the reference sequence explain the historical Leu-Gly reading?
  outcome: concern
  summary: Neither the S288c accession nor the BY4741 comparison identifies the enzyme
    in the IFO 1466 fraction. Ranking Arg-Arg above Ala-Ala is insufficient to identify
    a protein.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - protein
  - specimens
  - panel
  - assay
- assessment_id: graph
  area: graph
  topic: Which causal link remains missing?
  outcome: unknown
  summary: There is no verified pairing of the exact reporter with an identified protein
    in this comparison. The identity of the first products also remains open.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - record
  - prior
  - rows
  - assay
findings:
- finding_id: protein-and-cleavage-gap
  issue_key: leucyl-glycine-arylamidase-protein-and-cleavage-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The yeast measurement leaves the first products and protein unresolved
  description: The assay annotation and the four substrate rows share one citation.
    The Leu-Gly measurement cites a separate preparation whose enzyme identity and
    first products are unresolved. A missing reaction row supplies no negative measurement.
  target_ids:
  - traitmech:000178
  field_paths:
  - causal_graphs
  - discussions#leucyl-glycine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - protein
  - rows
  - references
  - assay
  - panel
  - prior
  - archive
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
  - Check substrate-specific claims against original measurements. Deduplicate database
    citations by publication and distinguish an omitted row from a measured zero.
links:
- research/leucyl_glycine_arylamidase_activity-yeast-sources-2026-12-27.json
- research/leucyl_glycine_arylamidase_activity-yeast-research-2026-12-27.md
- history/records/leucyl_glycine_arylamidase_activity/2026-12-27T174435Z-codex-61e46c.yaml
- research/leucyl_glycine_arylamidase_activity-routes-sources-2026-12-27.json
- research/leucyl_glycine_arylamidase_activity-routes-research-2026-12-27.md
- research/leucyl_glycine_arylamidase_activity-mechanism-followup-2026-12-19.json
- research/leucyl_glycine_arylamidase_activity-reporter-sources-2026-12-26.json
- data/traits/upper/phenotype.yaml
- reviews/structured/20261227T140127Z-yeast-leu-gly-cleavage-order/review.yaml
- reviews/structured/20261227T025448Z-leu-gly-single-residue-tests/review.yaml
- reviews/structured/20261226T201040Z-leugly-source-organisms/review.yaml
limitations:
- The indexed 2010 and 2014 studies were checked through database entries and available
  citations. Their full texts were unavailable in this comparison.
- The searchable local material included ignored files, multibyte text and selected
  ZIP members. Image-only material and uninspected archive members limit conclusions
  about absence.
- The local product check skipped 122 entries without adapters. Two optional priority
  assertions failed on both revisions.
tags:
- microbiology
- yeast
- peptidases
```
