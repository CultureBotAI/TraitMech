# Do the two yeast peptidase studies use IAA for the same compound?

- Review: 20261228T100916Z-yeast-peptidase-iaa-comparison
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T09:58:10Z
- Finished UTC: 2026-12-28T10:09:16Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

Watanabe et al. use IAA for iodoacetic acid. Jajčanin Jozić uses it for iodoacetamide. The native inhibition data concern Arg-Arg. The later substrate panel gives no Leu-Gly reading. The first products and protein responsible for Leu-Gly turnover remain unresolved.

## Scope And Provenance

Check whether the comparison of two yeast preparations supports a protein assignment or cleavage order for the Leu-Gly reporter.

Selection: One class without a graph for which the native enzyme report and a later comparison are both available locally.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 60bac08e852aae3dbeaf455044bf4bfee3c1ad9c.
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
| audit uniprot | passed | True | traitmech:000178 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000178 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000178 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000178 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000178 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000178 | Only the Leu-Gly mechanism discussion changed among 1,111 rows. |
| validate history | passed | True | traitmech:000178 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000178 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000178 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000178 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000178 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000178 | All 418 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000178 | All 2,070 history links passed. |
| strict recheck | passed | True | traitmech:000178 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000178 | All 1,001 examples passed structural checks. The separate taxonomy check resolved their identifiers. |
| candidate | passed | True | traitmech:000178 | The writer accepted the updated record. Removing a citation and using an invalid support value each failed validation on a trial copy. |
| source check | passed | True | traitmech:000178 | All three new excerpts and five earlier ones matched the selected pages and database entry. The paper required visual transcription of a line break and two Greek letters. The other 16 excerpts were outside this check. |
| rendered | passed | True | traitmech:000178 | Only the target record changed in the trait export. The mechanism discussion gained three excerpts. The page preserves all four examples and the open mechanism question. |
| taxonomy | passed | True | traitmech:000178 | All 1,001 identifiers resolved. The same 88 label differences occurred on other records in both versions. |
| qc | passed | True | traitmech:000178 | Offline QC passed with two ENIGMA license warnings. |
| committed inputs | passed | True | traitmech:000178 | All 145 inputs matched the local source commit. |
| Two previously failing priority assertions | failed | False | traitmech:000178 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | traitmech:000178 | The priority scores, rows and dashboard were unchanged. The record still needs a graph. |
| reagents | passed | True | traitmech:000178 | The IAA entry leads to footnote c. The name splits over two lines. The page image resolves an OCR error in the first letter. Four passages in the dissertation identify the other reagent. Reference 5 points to Watanabe et al. |
| archive | passed | True | traitmech:000178 | All three pages of the scanned article and 14 low-text pages in the dissertation received OCR. Page images and the extracted Croatian text were used to check the readings. The four-reporter comparison gives no Leu-Gly value. |

## Scientific And Domain Assessments

### What does the trait establish?

identity: supported. Targets: traitmech:000178.

An arylamide readout establishes activity on the named reporter. The signal alone leaves the order of cleavage open.

### What is the denominator of the reported 30.8%?

quantity: supported. Targets: traitmech:000178.

Table III uses the Arg-Arg substrate as its reference. The percentage compares turnover of two reporters. It gives no measure of inhibition on Leu-Gly.

### Can the IAA responses be compared as responses to one inhibitor?

consistency: supported. Targets: traitmech:000178.

The split word in the original table spells iodoacetic acid. Four passages in the dissertation name iodoacetamide. A change of compound prevents the proposed comparison.

### Which native study is being discussed?

provenance: supported. Targets: traitmech:000178.

Reference 5 in the dissertation matches the authors, journal, year and pages of Watanabe et al. The later discussion cites the earlier observation.

### Does DTNB explain the difference between preparations?

evidence: unknown. Targets: traitmech:000178.

The reports share a reagent and give different responses. Differences in the preparations and assay conditions leave the cause unresolved. Neither result establishes a response for Leu-Gly turnover.

### Does the reported gene justify a Q08225 example?

grounding: supported. Targets: traitmech:000178.

YOL057W identifies a locus in the tagged-protein study. Its reported substrate panel omits Leu-Gly. The S288c reference does not identify the protein responsible in IFO 1466.

### Which cleavage route is supported for Leu-Gly?

graph: unknown. Targets: traitmech:000178.

Neither study connects the first products of the specified reporter with a verified protein. A shared enzyme name or a response on Arg-Arg cannot establish that link.

## Findings

### protein-and-cleavage-gap: The yeast inhibitor comparison leaves the Leu-Gly mechanism open

major / open / confirmed; issue key: leucyl-glycine-arylamidase-protein-and-cleavage-gap.

The IAA abbreviation hides a change of compound. DTNB results differ under different conditions. Neither result identifies the enzyme that acted on Leu-Gly in the native sample or the products of its first cut.

## Recommended Actions And Acceptance Checks

### resolve-protein-and-cleavage

Seek a published assignment of the first Leu-Gly products and the responsible protein in the same preparation. Keep the two IAA observations separate.

- Verify the reporter and its first products against the original source. Distinguish direct release of Leu-Gly from a sequence of two cleavages.
- Require evidence linking the activity to a sequence in the reported strain. A broad enzyme annotation cannot supply that link.
- Check chemical names, substrates and sample identity before comparing inhibitor responses. Treat missing values as unreported.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml; Definition, canonical examples and open mechanism discussion | supports | The record covers activity on a Leu-Gly arylamide. It distinguishes release of a dipeptide from sequential cleavage. Both routes could give the same final color signal. |
| native | DOI:10.1248/cpb.38.246; Pages 246–247, assay description, Table II and footnote c | supports | The study of a partially purified IFO 1466 preparation uses IAA to mean iodoacetic acid. Both IAA and DTNB inhibited hydrolysis of the Arg-Arg reporter. |
| substrate | DOI:10.1248/cpb.38.246; Page 247, Table III and discussion extending onto page 248 | supports | Leu-Gly activity was 30.8% of the Arg-Arg reading. Table III compares substrates. It supplies neither inhibitor responses on Leu-Gly nor the identity of the first products. |
| amide | https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf; Printed pages 24, 51, 72 and 127 | supports | The materials, methods, results and glossary agree that IAA means jodoacetamid, the Croatian term for iodoacetamide. The results report no decrease in activity of the tagged enzyme with this compound. |
| comparison | https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf; Printed pages 71 and 96, reference 5 on PDF page 132 | supports | The dissertation reports no effect of DTNB on the tagged enzyme. It discusses both DTNB and IAA in comparison with a native preparation and cites the report by Watanabe et al. |
| panel | https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf; PDF page 69 and printed page 71, substrate specificity | supports | The dissertation identifies YOL057W. The substrate comparison for tagged DPP III lists Arg-Arg, Ala-Ala, Ala-Phe and His-Ser. |
| acid | CHEBI:74571; ChEBI release 254, preferred name and formula | supports | The entry identifies iodoacetic acid. Its formula is C2H3IO2. The name and composition distinguish it from the amide. |
| protein | UniProtKB:Q08225; Organism, ordered locus and GO cross-references | context_only | The entry connects YOL057W to S288c and carries a dipeptidyl-peptidase activity annotation. It provides no sequence identification for the IFO 1466 sample. |
| inventory | research/leucyl_glycine_arylamidase_activity-inhibitor-sources-2026-12-28.json; Source hashes, evidence occurrences and comparison | supports | The three new excerpts link to two primary documents. The inventory separates the source of the Leu-Gly reading from the two inhibitor observations. |
| prior | reviews/structured/20261227T175052Z-yeast-dipeptidyl-peptidase-assays/review.yaml; Open finding on protein and cleavage order | context_only | The prior assessment traced the database activity rows and the Leu-Gly result to different studies. |

## Limits And Additional Notes

- The two IAA entries refer to different compounds. This comparison cannot establish a difference in sensitivity to the same reagent.
- The DTNB results concern different preparations and conditions. They do not identify the cause of the difference.
- The sequence responsible for Leu-Gly turnover in IFO 1466 and the identity of the first products remain unresolved. The dissertation reports no Leu-Gly value in its four-substrate comparison.
- The review rechecked eight of the 24 excerpts in the record and its discussions. OCR helped locate material on scanned pages. The printed table was decisive for the acid name.
- Two optional priority assertions failed on both versions. The local product validator skipped 122 identifiers without adapters. This is a self-review using archived sources.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T100916Z-yeast-peptidase-iaa-comparison
kind: record
repository: CultureBotAI/TraitMech
title: Do the two yeast peptidase studies use IAA for the same compound?
started_at: '2026-12-28T09:58:10Z'
finished_at: '2026-12-28T10:09:16Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the original table with the dissertation,
    checked both database entries and verified the excerpts in the revised discussion.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: Watanabe et al. use IAA for iodoacetic acid. Jajčanin Jozić uses it for iodoacetamide.
  The native inhibition data concern Arg-Arg. The later substrate panel gives no Leu-Gly
  reading. The first products and protein responsible for Leu-Gly turnover remain
  unresolved.
scope:
  description: Check whether the comparison of two yeast preparations supports a protein
    assignment or cleavage order for the Leu-Gly reporter.
  selection: One class without a graph for which the native enzyme report and a later
    comparison are both available locally.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000178
  exclusions:
  - target: Other diagnostic panel and whole-cell results
    reason: These observations do not identify either yeast preparation. The review
      focused on the inhibitor comparison.
source:
  git_revision: 60bac08e852aae3dbeaf455044bf4bfee3c1ad9c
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
    sha256: 3e8f3b5684fad1c10b4fdcf640569d503f6f13626ff4f35f6c655ca1a92de55f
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
    sha256: 3abfaf28ca994043bf21c234d1c440dcb1f87523627783e8ff49ad8c1000bd40
    role: context
  - path: data/traits/physiology/cystine_arylamidase_activity.yaml
    sha256: 230218bb09e717b46085533db5ba892651ba11a6d9975efe0a96b984d8df1ec1
    role: context
  - path: data/traits/physiology/glutamyl_glutamic_acid_arylamidase_activity.yaml
    sha256: 9533cf923cf7ef532054d9371a1c9a0090eed3cdeaa7b2ecad7ec61f8a03c89a
    role: context
  - path: data/traits/physiology/glycine_arylamidase_activity.yaml
    sha256: f258078eeb1470d28e747193748067afe383ae767d0228efb02b36914dc3c9fd
    role: context
  - path: data/traits/physiology/leucine_arylamidase_activity.yaml
    sha256: 4a82f3184d4f7d0ba7963216a0b5dbec7753a9c827686d56f2dac535600ff1f8
    role: context
  - path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    sha256: 8e34852ceb8dc3ffff0b965aec19b5e4e2ab3c1acf31fb335320ff4772941548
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
  - path: history/records/leucyl_glycine_arylamidase_activity/2026-12-28T100240Z-codex-e73933.yaml
    sha256: b529fe2b6d6b73a82c207feb614f5d498e5b80cf363e1a0344b160b3d5a8e0c5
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
    sha256: d71813b976654018ecdffb38ae521b7be4e4f1851994392cea159cca00efbee9
    role: context
  - path: pages/category/ecology.html
    sha256: 8868ce713a92fcdbf9ca81ad70d20cc4b6c4aefd1fa92b12f0ef2f5019b05048
    role: context
  - path: pages/category/environment.html
    sha256: b859c0c88e3cd30636725756e66758de0b7d1b247bd3fa4e4d856996f2440213
    role: context
  - path: pages/category/genomics.html
    sha256: b0a9fb46c11f273692491577c72f2f4ea03cb0d76fb0d1479270179009cb97ff
    role: context
  - path: pages/category/metabolism.html
    sha256: 196e3d84ea4a928dce959bfff0c7c60895f396896818b9c50bf42d25bed9f9db
    role: context
  - path: pages/category/morphology.html
    sha256: cd06b0f3732b34a3072ae9851068894b3c7764891f168c507e4cffc0ace535b1
    role: context
  - path: pages/category/observation.html
    sha256: bdfb6b78b2e86034481ce8cac72c24f978144b510bd5e83adbfd583aa863cf32
    role: context
  - path: pages/category/other.html
    sha256: dd8a5206763eb19a9f79526b976ffdfd2b367537ec201733c68f33071f40d2e7
    role: context
  - path: pages/category/physiology.html
    sha256: b6d1f081420661c02592ab999cc0e5bb6242bd1fc6d30e6850fb50d546a32f41
    role: context
  - path: pages/category/quantitative_property.html
    sha256: e3a5963f6b90b8cbbeb817e26ea846cf45f9382bc37368124780b8bface54d04
    role: context
  - path: pages/category/upper.html
    sha256: ce4cee0576407730115154160ffb6d42abb6db3698bf808a18baf3cce1d627ec
    role: context
  - path: pages/data/traits.json
    sha256: 53dc5feeeb25efe9f078d0503d457660b3e5105eb383cd470257df2faa4ada8c
    role: context
  - path: pages/graph.html
    sha256: f4e43e8bda093b1ce7debc3a2d317f0fa05fd8a6d1c55de7ee40e77f51eb9e9f
    role: context
  - path: pages/index.html
    sha256: fc8c7e9bea5cd3e760f3baf14a252068490c5d1eddccad391478d75d9e054f18
    role: context
  - path: pages/map.html
    sha256: 74a4dc8e902eb3d1604f28783570d19af139855719b86733db8694aa26c9948c
    role: context
  - path: pages/sequence-map.html
    sha256: 813f6feaab341b194dcefd1db048ec1d2400180ae15f37af8bd4167e11e83518
    role: context
  - path: pages/traits/physiology/leucyl_glycine_arylamidase_activity.html
    sha256: d0fd57b74b3ce8dc96254521e17da335a5f297730cd05e03915855b11dae7d76
    role: context
  - path: pages/umap.html
    sha256: 130f16f999620bd5a1802e758b3d4c3f451e5849c1da58a9b65d87c71f61402a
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
  - path: research/leucyl_glycine_arylamidase_activity-inhibitor-research-2026-12-28.md
    sha256: aafe58c9185eb06db14d77a723e986791a1e5812fe7ba212f6a0ece9499d4450
    role: context
  - path: research/leucyl_glycine_arylamidase_activity-inhibitor-sources-2026-12-28.json
    sha256: 259ee4c3c423f6d9860a31ae887a20f60526d1f6dda0c9bbb7e0a91fb5a4a2a1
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
  - path: reviews/structured/20261227T175052Z-yeast-dipeptidyl-peptidase-assays/review.md
    sha256: b5d1d58032732e3ba0a9a625f9d8225f7e4e711aba24e87d0d80f0dfe7404c35
    role: context
  - path: reviews/structured/20261227T175052Z-yeast-dipeptidyl-peptidase-assays/review.yaml
    sha256: e43bf388edda5bddc63e7f6adf2a52f5e61433bd7f42e7b79425afdb2d285fb4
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
  target_id: traitmech:000178
  path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  label: leucyl glycine arylamidase activity
  ownership_note: Check whether the two yeast studies share a reporter, physical identification
    or primary evidence that links Leu-Gly turnover to a sequence. Examine the image-only
    pages in the dissertation and original assay.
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
  summary: The UniProt audit reported no findings for 657 uses.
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
  summary: Only the Leu-Gly mechanism discussion changed among 1,111 rows.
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
  summary: All 418 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000178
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
  summary: All 2,070 history links passed.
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
  summary: All 1,001 examples passed structural checks. The separate taxonomy check
    resolved their identifiers.
  target_ids:
  - traitmech:000178
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The writer accepted the updated record. Removing a citation and using an
    invalid support value each failed validation on a trial copy.
  target_ids:
  - traitmech:000178
  command: Check the candidate and two invalid copies
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All three new excerpts and five earlier ones matched the selected pages
    and database entry. The paper required visual transcription of a line break and
    two Greek letters. The other 16 excerpts were outside this check.
  target_ids:
  - traitmech:000178
  command: Compare eight excerpts with the original paper, dissertation and UniProt
    entry
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only the target record changed in the trait export. The mechanism discussion
    gained three excerpts. The page preserves all four examples and the open mechanism
    question.
  target_ids:
  - traitmech:000178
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
  - traitmech:000178
  command: Resolve the examples with the local July 2026 taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Offline QC passed with two ENIGMA license warnings.
  target_ids:
  - traitmech:000178
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 145 inputs matched the local source commit.
  target_ids:
  - traitmech:000178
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
  - traitmech:000178
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: The priority scores, rows and dashboard were unchanged. The record still
    needs a graph.
  target_ids:
  - traitmech:000178
  command: Compare priority rows and both HTML views with the source data
  exit_code: 0
  expected_exit_code: 0
- check_id: reagents
  name: reagents
  status: passed
  required: true
  summary: The IAA entry leads to footnote c. The name splits over two lines. The
    page image resolves an OCR error in the first letter. Four passages in the dissertation
    identify the other reagent. Reference 5 points to Watanabe et al.
  target_ids:
  - traitmech:000178
  command: Read the image of Table II alongside the dissertation and its references
  exit_code: 0
  expected_exit_code: 0
- check_id: archive
  name: archive
  status: passed
  required: true
  summary: All three pages of the scanned article and 14 low-text pages in the dissertation
    received OCR. Page images and the extracted Croatian text were used to check the
    readings. The four-reporter comparison gives no Leu-Gly value.
  target_ids:
  - traitmech:000178
  command: Check the original paper and the dissertation in the local archive
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
  locator: Definition, canonical examples and open mechanism discussion
  accessed_at: '2026-12-28T10:09:16Z'
  support: supports
  summary: The record covers activity on a Leu-Gly arylamide. It distinguishes release
    of a dipeptide from sequential cleavage. Both routes could give the same final
    color signal.
  snapshot_sha256: 8e34852ceb8dc3ffff0b965aec19b5e4e2ab3c1acf31fb335320ff4772941548
- evidence_id: native
  kind: primary_source
  reference: DOI:10.1248/cpb.38.246
  locator: Pages 246–247, assay description, Table II and footnote c
  accessed_at: '2026-12-28T10:09:16Z'
  support: supports
  summary: The study of a partially purified IFO 1466 preparation uses IAA to mean
    iodoacetic acid. Both IAA and DTNB inhibited hydrolysis of the Arg-Arg reporter.
  snapshot_sha256: 209d38957276cfabef614a881efc2fe738a870ccb3924efe4ec115c63f1e71cb
- evidence_id: substrate
  kind: primary_source
  reference: DOI:10.1248/cpb.38.246
  locator: Page 247, Table III and discussion extending onto page 248
  accessed_at: '2026-12-28T10:09:16Z'
  support: supports
  summary: Leu-Gly activity was 30.8% of the Arg-Arg reading. Table III compares substrates.
    It supplies neither inhibitor responses on Leu-Gly nor the identity of the first
    products.
  snapshot_sha256: 209d38957276cfabef614a881efc2fe738a870ccb3924efe4ec115c63f1e71cb
- evidence_id: amide
  kind: primary_source
  reference: https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf
  locator: Printed pages 24, 51, 72 and 127
  accessed_at: '2026-12-28T10:09:16Z'
  support: supports
  summary: The materials, methods, results and glossary agree that IAA means jodoacetamid,
    the Croatian term for iodoacetamide. The results report no decrease in activity
    of the tagged enzyme with this compound.
  snapshot_sha256: 9377e02b79bea29ea8fa1a20eae7395059c07b9ffc7f1f6f4cae0b9dac6c0284
- evidence_id: comparison
  kind: primary_source
  reference: https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf
  locator: Printed pages 71 and 96, reference 5 on PDF page 132
  accessed_at: '2026-12-28T10:09:16Z'
  support: supports
  summary: The dissertation reports no effect of DTNB on the tagged enzyme. It discusses
    both DTNB and IAA in comparison with a native preparation and cites the report
    by Watanabe et al.
  snapshot_sha256: 9377e02b79bea29ea8fa1a20eae7395059c07b9ffc7f1f6f4cae0b9dac6c0284
- evidence_id: panel
  kind: primary_source
  reference: https://fulir.irb.hr/2157/1/Nina_Jajcanin_Jozic-2011-disertacija.pdf
  locator: PDF page 69 and printed page 71, substrate specificity
  accessed_at: '2026-12-28T10:09:16Z'
  support: supports
  summary: The dissertation identifies YOL057W. The substrate comparison for tagged
    DPP III lists Arg-Arg, Ala-Ala, Ala-Phe and His-Ser.
  snapshot_sha256: 9377e02b79bea29ea8fa1a20eae7395059c07b9ffc7f1f6f4cae0b9dac6c0284
- evidence_id: acid
  kind: database
  reference: CHEBI:74571
  locator: ChEBI release 254, preferred name and formula
  accessed_at: '2026-12-28T10:09:16Z'
  support: supports
  summary: The entry identifies iodoacetic acid. Its formula is C2H3IO2. The name
    and composition distinguish it from the amide.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: protein
  kind: database
  reference: UniProtKB:Q08225
  locator: Organism, ordered locus and GO cross-references
  accessed_at: '2026-12-28T10:09:16Z'
  support: context_only
  summary: The entry connects YOL057W to S288c and carries a dipeptidyl-peptidase
    activity annotation. It provides no sequence identification for the IFO 1466 sample.
  snapshot_sha256: ec4fa096a8d38b37d45a64f3184ad32ae015b13fb31218b56333067cf397b3f9
- evidence_id: inventory
  kind: record_content
  reference: research/leucyl_glycine_arylamidase_activity-inhibitor-sources-2026-12-28.json
  locator: Source hashes, evidence occurrences and comparison
  accessed_at: '2026-12-28T10:09:16Z'
  support: supports
  summary: The three new excerpts link to two primary documents. The inventory separates
    the source of the Leu-Gly reading from the two inhibitor observations.
  snapshot_sha256: 259ee4c3c423f6d9860a31ae887a20f60526d1f6dda0c9bbb7e0a91fb5a4a2a1
- evidence_id: prior
  kind: record_content
  reference: reviews/structured/20261227T175052Z-yeast-dipeptidyl-peptidase-assays/review.yaml
  locator: Open finding on protein and cleavage order
  accessed_at: '2026-12-28T10:09:16Z'
  support: context_only
  summary: The prior assessment traced the database activity rows and the Leu-Gly
    result to different studies.
  snapshot_sha256: e43bf388edda5bddc63e7f6adf2a52f5e61433bd7f42e7b79425afdb2d285fb4
assessments:
- assessment_id: meaning
  area: identity
  topic: What does the trait establish?
  outcome: supported
  summary: An arylamide readout establishes activity on the named reporter. The signal
    alone leaves the order of cleavage open.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - record
  - substrate
- assessment_id: reading
  area: quantity
  topic: What is the denominator of the reported 30.8%?
  outcome: supported
  summary: Table III uses the Arg-Arg substrate as its reference. The percentage compares
    turnover of two reporters. It gives no measure of inhibition on Leu-Gly.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - native
  - substrate
- assessment_id: abbreviation
  area: consistency
  topic: Can the IAA responses be compared as responses to one inhibitor?
  outcome: supported
  summary: The split word in the original table spells iodoacetic acid. Four passages
    in the dissertation name iodoacetamide. A change of compound prevents the proposed
    comparison.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - native
  - amide
  - acid
- assessment_id: trace
  area: provenance
  topic: Which native study is being discussed?
  outcome: supported
  summary: Reference 5 in the dissertation matches the authors, journal, year and
    pages of Watanabe et al. The later discussion cites the earlier observation.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - native
  - comparison
  - inventory
- assessment_id: dtnb
  area: evidence
  topic: Does DTNB explain the difference between preparations?
  outcome: unknown
  summary: The reports share a reagent and give different responses. Differences in
    the preparations and assay conditions leave the cause unresolved. Neither result
    establishes a response for Leu-Gly turnover.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - native
  - substrate
  - comparison
- assessment_id: sequence
  area: grounding
  topic: Does the reported gene justify a Q08225 example?
  outcome: supported
  summary: YOL057W identifies a locus in the tagged-protein study. Its reported substrate
    panel omits Leu-Gly. The S288c reference does not identify the protein responsible
    in IFO 1466.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - panel
  - protein
  - prior
  - substrate
- assessment_id: route
  area: graph
  topic: Which cleavage route is supported for Leu-Gly?
  outcome: unknown
  summary: Neither study connects the first products of the specified reporter with
    a verified protein. A shared enzyme name or a response on Arg-Arg cannot establish
    that link.
  target_ids:
  - traitmech:000178
  evidence_ids:
  - record
  - substrate
  - native
  - panel
  - protein
findings:
- finding_id: protein-and-cleavage-gap
  issue_key: leucyl-glycine-arylamidase-protein-and-cleavage-gap
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The yeast inhibitor comparison leaves the Leu-Gly mechanism open
  description: The IAA abbreviation hides a change of compound. DTNB results differ
    under different conditions. Neither result identifies the enzyme that acted on
    Leu-Gly in the native sample or the products of its first cut.
  target_ids:
  - traitmech:000178
  field_paths:
  - causal_graphs
  - discussions#leucyl-glycine-arylamidase-activity-causal-graph-source-gap
  evidence_ids:
  - record
  - native
  - substrate
  - amide
  - comparison
  - acid
  - panel
  - protein
  - prior
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
actions:
- action_id: resolve-protein-and-cleavage
  description: Seek a published assignment of the first Leu-Gly products and the responsible
    protein in the same preparation. Keep the two IAA observations separate.
  finding_ids:
  - protein-and-cleavage-gap
  target_ids:
  - traitmech:000178
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/leucyl_glycine_arylamidase_activity.yaml
    role: authoritative trait record
  acceptance_checks:
  - Verify the reporter and its first products against the original source. Distinguish
    direct release of Leu-Gly from a sequence of two cleavages.
  - Require evidence linking the activity to a sequence in the reported strain. A
    broad enzyme annotation cannot supply that link.
  - Check chemical names, substrates and sample identity before comparing inhibitor
    responses. Treat missing values as unreported.
links:
- research/leucyl_glycine_arylamidase_activity-inhibitor-sources-2026-12-28.json
- research/leucyl_glycine_arylamidase_activity-inhibitor-research-2026-12-28.md
- history/records/leucyl_glycine_arylamidase_activity/2026-12-28T100240Z-codex-e73933.yaml
- research/leucyl_glycine_arylamidase_activity-yeast-sources-2026-12-27.json
- reviews/structured/20261227T175052Z-yeast-dipeptidyl-peptidase-assays/review.yaml
limitations:
- The two IAA entries refer to different compounds. This comparison cannot establish
  a difference in sensitivity to the same reagent.
- The DTNB results concern different preparations and conditions. They do not identify
  the cause of the difference.
- The sequence responsible for Leu-Gly turnover in IFO 1466 and the identity of the
  first products remain unresolved. The dissertation reports no Leu-Gly value in its
  four-substrate comparison.
- The review rechecked eight of the 24 excerpts in the record and its discussions.
  OCR helped locate material on scanned pages. The printed table was decisive for
  the acid name.
- Two optional priority assertions failed on both versions. The local product validator
  skipped 122 identifiers without adapters. This is a self-review using archived sources.
tags:
- microbiology
- yeast
- arylamidase
```
