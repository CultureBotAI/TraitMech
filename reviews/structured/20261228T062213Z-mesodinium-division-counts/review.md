# Which prey nuclei did the investigators examine for division in Mesodinium?

- Review: 20261228T062213Z-mesodinium-division-counts
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T06:13:53Z
- Finished UTC: 2026-12-28T06:22:13Z
- Reviewer: codex (self_review)
- Completion: partial
- Verdict: needs_curation
- Scientific review: true

## Summary

The authors examined 723 central prey nuclei for division and reported diameters for 598. The counts answer different questions. The fixed samples cannot identify the fate of a nucleus in either daughter cell.

## Scope And Provenance

Check the published counts for visible division and fusion and their implications for inheritance and retention in Mesodinium rubrum.

Selection: An earlier comparison of the diameter table and Discussion left the number examined unresolved.
Coverage: partial; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 3976a4d9680561f314f65af1c23bd06d6c124b3c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| traitmech:000630 | data/traits/physiology/karyoklepty.yaml | maintained | karyoklepty |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | traitmech:000630 | The maintained command completed successfully. |
| report exact synonyms | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check pathway links | passed | True | traitmech:000630 | The maintained command completed successfully. |
| apply pathway context links | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit graphs | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit predicate domains | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit snippets | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit uniprot | passed | True | traitmech:000630 | The UniProt audit reported no findings for 657 uses. |
| ground nodes | passed | True | traitmech:000630 | The maintained command completed successfully. |
| ground predicates | passed | True | traitmech:000630 | The maintained command completed successfully. |
| audit proposals | passed | True | traitmech:000630 | The maintained command completed successfully. |
| check biolink coverage | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen pages | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | traitmech:000630 | The maintained command completed successfully. |
| gen discussions data | passed | True | traitmech:000630 | The inheritance discussion contains four additional passages. Both questions remain open. |
| validate history | passed | True | traitmech:000630 | The maintained command completed successfully. |
| local ontology products | passed | True | traitmech:000630 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | traitmech:000630 | The maintained command completed successfully. |
| record validation | passed | True | traitmech:000630 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | traitmech:000630 | The dashboard uses the current curation time. |
| focused tests | passed | True | traitmech:000630 | All 429 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | traitmech:000630 | All 2,058 history links passed. |
| strict recheck | passed | True | traitmech:000630 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | traitmech:000630 | All 998 examples passed structural checks. The separate taxonomy check resolved their identifiers. |
| candidate | passed | True | traitmech:000630 | The guarded writer accepted the valid record. The validator rejected a missing reference, an invalid evidence rating, an extra field and a missing discussion prompt. |
| source check | passed | True | traitmech:000630 | All 32 passages matched the eight archived sources after text normalization. The independent parsing reproduced the six table rows, four counts from the text and the conditional calculations. |
| rendered | passed | True | traitmech:000630 | Only karyoklepty changed in the corpus export. The discussion includes all four new citations and the page distinguishes the two sets of counts. |
| taxonomy | passed | True | traitmech:000630 | All 998 identifiers resolved. Both examples on this record have matching labels. The same 88 label differences on other records were present before this edit. |
| qc | passed | True | traitmech:000630 | Offline QC passed with two ENIGMA license warnings. |
| committed inputs | passed | True | traitmech:000630 | All 166 inputs matched the local source commit. |
| Two previously failing priority assertions | failed | False | traitmech:000630 | Both tests expect zero recommendations to combine records. They fail on the source parent and on this revision, with the same 20 recommendations concerning salt and pH. |
| priority baseline | passed | True | traitmech:000630 | The priority rows and both rendered views were unchanged. This record still needs a causal graph. |

## Scientific And Domain Assessments

### What does a central nucleus demonstrate?

identity: supported. Targets: traitmech:000630.

In this ciliate the position and origin of a retained nucleus can be observed. The definition also requires use of that nucleus. Its location cannot identify how the ciliate benefits from it.

### How many nuclei did the investigators check for division?

quantity: supported. Targets: traitmech:000630.

The Results give 388 and 335 central prey nuclei, totaling 723. The Discussion refers to over 600, consistent with that sum. The underlying observations are nuclei in snapshots. A host division followed through both daughters would be a different unit.

### Why does Table 1 give a smaller number?

consistency: supported. Targets: traitmech:000630.

The first diameter row ends at day 11 and lists 255. The division count exceeds that row by 133. The eight baseline nuclei from day 29 appear in the second experiment table before refeeding. The two later rows add to 335. Together these facts account for the difference of 125 between the totals. No identifiers connect individual nuclei across the counts.

### What does the fusion check cover?

evidence: supported. Targets: traitmech:000630.

The authors looked for contact progressing to fusion between two peripheral nuclei or between peripheral and central nuclei. The Results give 181 and 1,959 nuclei. Table 1 supports reading ENPs in the second passage as the extra prey nuclei abbreviated EPNs elsewhere. Over 2,100 observations are accounted for.

### Can the zero counts bound division in a generation?

quantity: supported. Targets: traitmech:000630.

Under an equal independent probability of seeing division at each observation, the illustrative one-sided 95% upper limits are 0.769% and 0.890%. Combining observations under one probability gives 0.413%. Sample timing, shared culture and an unknown visible duration prevent a conversion to division per host generation.

### Do the comparison abstracts settle the discrepancy about division?

scope: supported. Targets: traitmech:000630.

One report concerns cryptophyte nuclei without specifying their central or peripheral position. The other relates increasing size and declining number to possible fusion in a tentatively identified Korean isolate. Their observations cannot supply individual trajectories for the Danish isolate.

### Which daughter received which nucleus?

graph: unknown. Targets: traitmech:000630.

The observations leave movement of a peripheral nucleus, division of a central nucleus and loss unresolved at the level of individual lineages. The direction of nuclear control and selective retention also remain unresolved. A graph assigning inheritance to one of these mechanisms would overstate the evidence.

### Which observations come from the same study?

provenance: supported. Targets: traitmech:000630.

The diameter counts, division checks, fusion checks and interpretation are from a single paper. Recalculation and a second parser check their interpretation. They do not constitute independent biological replication. The record and its rendered form agree.

## Findings

### inheritance: Inheritance and selective retention remain unresolved

minor / open / confirmed; issue key: karyoklepty-nuclear-fate.

The studies do not track a specific central or peripheral nucleus through host division and show how the recipient cell uses it.

## Recommended Actions And Acceptance Checks

### check-lineage-evidence

Review further local lineage evidence if it becomes available and assess retention separately from nuclear activity.

- Identify the host and prey and distinguish a central nucleus from a peripheral one.
- Distinguish inheritance, replacement, fusion and new acquisition in the same lineage.
- Require direct evidence connecting any proposed physical or molecular cause to the phenotype.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/physiology/karyoklepty.yaml; Definition, evidence for Kim et al., canonical examples and open discussions | supports | The trait requires retention and use of a prey nucleus. Both example species remain qualified by their source observations. |
| previous | reviews/structured/20261228T050353Z-mesodinium-expression-pairs/review.yaml; Interpretation of transcript correlations | supports | The earlier review kept the mechanism of selective retention open. Correlation of expression profiles cannot identify the fate of a single nucleus. |
| earlier | research/karyoklepty-inheritance-research-2026-12-27.md; Which nuclei did the researchers count? | context_only | The earlier comparison totals 598 central nuclei in the diameter rows and leaves the larger count in the Discussion unexplained. |
| analysis | research/karyoklepty-division-research-2026-12-28.md; Count reconciliation and probability of a visible event | supports | The 125-count difference is the first experiment difference of 133 less eight baseline observations. The conditional calculation illustrates the role of event visibility. |
| manifest | research/karyoklepty-division-sources-2026-12-28.json; Source hashes, table rows, checks for division and fusion | supports | The record of the comparison separates numbers of host cells, nuclei and visible stages. Its derived values use the same source data as the text. |
| display | pages/traits/physiology/karyoklepty.html; Rendered evidence, examples and inheritance discussion | supports | The page distinguishes the 723 observations from the 598 measurements and retains the open question. |
| central | https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml; Results, Experiments 1 and 2, counts of centered prey nuclei | supports | The authors report no sign of nuclear division among 388 and 335 central prey nuclei. They also observed host cells dividing. |
| table | https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml; Materials and Methods, Experiment 2, and Table 1 including its footnote | supports | The diameter data cover specified intervals. The second baseline uses data from the last day of the first experiment. The centered nucleus rows list 255, 8, 293 and 42. |
| peripheral | https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml; Results on peripheral nuclei in both experiments and Discussion on origin of the centered nucleus | supports | Of 181 and 1,959 extra nuclei examined, none showed visible fusion with another peripheral or central nucleus. The authors consider missed transient events. |
| division | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=28073468&amp;retmode=xml; PubMed abstract, PMID 28073468 | partial | Division of cryptophyte nuclei was reported. The abstract leaves the position of those nuclei unspecified. |
| fusion | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=28073503&amp;retmode=xml; PubMed abstract, PMID 28073503 | partial | The authors suggest fusion in a Korean isolate based on changes in size and number. The abstract supplies no trajectory of two nuclei fusing. |

## Limits And Additional Notes

- The aggregate counts do not identify individual nuclei across tables or sampling times. No fresh image review or lineage tracking.
- The 2016 comparisons use indexed abstracts. The 2017 study uses the archived article XML.
- The hypothetical binomial calculations concern visible division in snapshots. Independence, equal detection and a common probability across experiments remain unverified.
- Two optional priority assertions fail on both revisions. The product check skipped 122 entries without adapters.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T062213Z-mesodinium-division-counts
kind: record
repository: CultureBotAI/TraitMech
title: Which prey nuclei did the investigators examine for division in Mesodinium?
started_at: '2026-12-28T06:13:53Z'
finished_at: '2026-12-28T06:22:13Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator reread the source passages, reconstructed the two
    experiments from the XML, checked the calculations and reviewed the rendered evidence.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: partial
verdict: needs_curation
scientific_review: true
summary: The authors examined 723 central prey nuclei for division and reported diameters
  for 598. The counts answer different questions. The fixed samples cannot identify
  the fate of a nucleus in either daughter cell.
scope:
  description: Check the published counts for visible division and fusion and their
    implications for inheritance and retention in Mesodinium rubrum.
  selection: An earlier comparison of the diameter table and Discussion left the number
    examined unresolved.
  coverage: partial
  population_size: 1
  reviewed_target_ids:
  - traitmech:000630
  exclusions:
  - target: Direct assignment of a route of inheritance
    reason: The archived observations do not trace the same nucleus across a host
      division.
source:
  git_revision: 3976a4d9680561f314f65af1c23bd06d6c124b3c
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
    sha256: 4b8e7143d8825b32768cd6477b3fc93ee8023385802408a449e02f7917428a5a
    role: context
  - path: app/dashboard/priority.json
    sha256: 00298dca674b96f9e0ebb1521103905b97ca598200df7b79cb6700b578348f1a
    role: context
  - path: app/discussions/data.js
    sha256: 4de373b911071e64126b5779637574ab978df56d3adc7fa6ded3d9b53da1b79a
    role: context
  - path: conf/causal_graph_audit_baseline.tsv
    sha256: ab9b75d0ea655a87588d2125cca22ad99f2109128103dcc2ccedadd0554563d5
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
    sha256: 3a35343586896bd213f3cc2e06371c332b528988b62824a035ac74ecbff0df16
    role: context
  - path: data/traits/physiology/karyoklepty.yaml
    sha256: ec934cb2a68818e0e60131616a7441c69103bd85f432c070a4abdd8d1ce7c44c
    role: target
  - path: data/traits/physiology/kleptoplasty.yaml
    sha256: 7e6261a01f88844209b59c4e93fca34b9b39e1463dd5bb39b1712393860343f7
    role: context
  - path: data/traits/physiology/myzocytosis.yaml
    sha256: d5801516e4b91ee269dc05307207dbdc136d76014ed0bdbdba460fe4a807392d
    role: context
  - path: data/traits/physiology/phagocytosis.yaml
    sha256: 930e7383840d17107e4da5aade25f77d0f331b122e5517c3e785aa6fc9ca85b1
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
  - path: history/records/karyoklepty/2026-10-05T233908Z-codex-9a2668.yaml
    sha256: 63c028649ebe95731e0885518e8937547717bc69c3effd83f276ca3035282e90
    role: context
  - path: history/records/karyoklepty/2026-12-26T125111Z-codex-6bdf39.yaml
    sha256: 4b28df46aa5cc5ba698442087589daa15c8c229f29cc19455ce871e0a2d9822a
    role: context
  - path: history/records/karyoklepty/2026-12-26T221354Z-codex-b0fb39.yaml
    sha256: eba648f5fe1dac6b3c9e5aaf1f24e1274e43a895db0a15ba727dc892803bf848
    role: context
  - path: history/records/karyoklepty/2026-12-27T000739Z-codex-b19609.yaml
    sha256: 621f17362b235983a6a0fcfa63984c12245769675adb15357e4bdde3729d65c0
    role: context
  - path: history/records/karyoklepty/2026-12-27T034035Z-codex-f3ca7c.yaml
    sha256: e1d04d9fc23b3e86510e9beab5ef0f4fcc8e56eacbf709220eea607db7da77ee
    role: context
  - path: history/records/karyoklepty/2026-12-27T064658Z-codex-279663.yaml
    sha256: 2aab722e6f5cd2d5dad32d260d60933f407292039716268fecb6a954e46b4227
    role: context
  - path: history/records/karyoklepty/2026-12-27T132602Z-codex-e44acd.yaml
    sha256: f44e98d3aa153b16c3d0ffc7efeeb66ad7e5246cbb2c01f762840831d2bce1f4
    role: context
  - path: history/records/karyoklepty/2026-12-27T152201Z-codex-833664.yaml
    sha256: de696b76406b7ec4969a27913980e61059faaddfd095cbec4d348ae2be3c47d6
    role: context
  - path: history/records/karyoklepty/2026-12-27T204044Z-codex-634cec.yaml
    sha256: 217e5afcc28ba87c028d93baf49e5f6627823a888f92a0187232247aca198665
    role: context
  - path: history/records/karyoklepty/2026-12-28T045741Z-codex-dfe745.yaml
    sha256: cd4205e495e50560a9cf7ebed4bed6dddae60e22867e235bd33c44af5fa94ed1
    role: context
  - path: history/records/karyoklepty/2026-12-28T061553Z-codex-0168ad.yaml
    sha256: b1997ffe93b972145c127931e7ecf410f67f16626462825f20e65e21c544f9eb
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
    sha256: c7d408e784aef560854c0f4a2a4cec44f2f179aca830e44531584646242270d9
    role: context
  - path: pages/category/ecology.html
    sha256: 33399672240c1470e2c30d9ed0e834614264bc57c6c6e818441fee02a30a12e4
    role: context
  - path: pages/category/environment.html
    sha256: 01bb94d50b3a60e4a9f5cf267888be0ffe593c4d44993dd90fe6d9ef6760cc33
    role: context
  - path: pages/category/genomics.html
    sha256: 49a3ad925fec2967d494b2c44aee07e0f92106ff87581c99eb8aec8aeb7e29ba
    role: context
  - path: pages/category/metabolism.html
    sha256: fc2d51bf77d598237a2697484d07ee47b3d4c5c0e21b5ce86965e3826dcd8ef7
    role: context
  - path: pages/category/morphology.html
    sha256: bb51ae4e11b937880358a06912e030fa83ec22c08f0913d48450d9de63668ffa
    role: context
  - path: pages/category/observation.html
    sha256: bf599a5e92afafcc76ead89be0815a890aee34c8356be92b6f710b6f5ff61a71
    role: context
  - path: pages/category/other.html
    sha256: 36cb7cd310cc6618e98f661f5644675bdf39f8bb430a09f302d9c2687c9857f3
    role: context
  - path: pages/category/physiology.html
    sha256: c407e12b7da29fd1c2e2f063144be877893b44d9229a65133255950c27021542
    role: context
  - path: pages/category/quantitative_property.html
    sha256: b832a3e2f3852c01852d5a808581cfbee352448ed02b4fbe9edd04511f24f836
    role: context
  - path: pages/category/upper.html
    sha256: dbd42e81a99c0aa8135241f36502a0415995e8f2db4e7a15fa65bd6aa07945db
    role: context
  - path: pages/data/traits.json
    sha256: 44bbd118b9140e2ca40946d57116ebef57ceed549a4464f8888697f7779e99f9
    role: context
  - path: pages/graph.html
    sha256: 3ba36dead2d844ff7fdb8d8fd0bf19ea0cc58dbaf16420a7840d862ddf366b7c
    role: context
  - path: pages/index.html
    sha256: df9f5c73313406fb007e66d01d5861a4921a7b13183754750d5b63a9d7201365
    role: context
  - path: pages/map.html
    sha256: c3cb5861e889c32e9e845624fbe3ffbb5b3a782df8e91757db370eb57bdb5372
    role: context
  - path: pages/sequence-map.html
    sha256: 9083117d602fd071c56c79383b7fc2aeb6783e09e8a0091820500acb0d797f33
    role: context
  - path: pages/traits/physiology/karyoklepty.html
    sha256: 3ba39641b9196a75e51260eac6e54390095053a7a4798b7e44fc1fc27ac22b0b
    role: context
  - path: pages/umap.html
    sha256: 13f5650971856f4e5414620b9f267f87eec45c103bbf17b7f76d35fb92523a44
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: ee4129ba0009375ef24907315b38494aa7904abfb8e6cb925b25c014738b096b
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 33c3cd92cdcdb23e23bc367888e9ed860913fc8d3e251fd22b959e51610654bc
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: be3000f51085f349d30a003fc37d5a83415eb4b9840e1e3407070dc9d5c4e36b
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/metpo_2026_06_12_release_delta.tsv
    sha256: afe858d2aa0ade08322c7808d5917ff370e069ba02c2642d483342db8e9323ac
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 011dc35fb943a819135d1d74ce06d8904b8e3d3ce272bda6d4454d39275c3f7b
    role: context
  - path: research/karyoklepty-accounting-research-2026-12-27.md
    sha256: 0d3f6d0bec491a14ecbe83fb86b354c0d264fb5d08e032bfedb61f1fe6899c1e
    role: context
  - path: research/karyoklepty-accounting-sources-2026-12-27.json
    sha256: c13d5a0bd6df3200563ec087e0e622543928f322d8c90fb6e5f27e31ac0686fd
    role: context
  - path: research/karyoklepty-chamaeleon-research-2026-12-26.md
    sha256: 0713205cea8ac9ec4e4c8d75ab305e87dd98c0c4fdbff94a5a80d58974714c30
    role: context
  - path: research/karyoklepty-chamaeleon-sources-2026-12-26.json
    sha256: 0c20b13aeffde617dc87e938119a2557b39cac1dc413c4956ef97fd0de73d71a
    role: context
  - path: research/karyoklepty-correlations-research-2026-12-28.md
    sha256: e36e30a36e5f17d959eb89875e15fc5afcadf475c67844e7c639118f9443ff60
    role: context
  - path: research/karyoklepty-correlations-sources-2026-12-28.json
    sha256: b46f71b5c89d559eebf3a81fb5c86a250b0944d43378336850c521e0dcbb6ff4
    role: context
  - path: research/karyoklepty-division-research-2026-12-28.md
    sha256: eb5f36881fd8e4a779e0527d90c526362e70752f73896855fc0b8fe31cb779bf
    role: context
  - path: research/karyoklepty-division-sources-2026-12-28.json
    sha256: b4bbb582968a106deffb4b523ad1ee909d0c7b74eaf952e0cdc53cfaf6bcdd91
    role: context
  - path: research/karyoklepty-electron-transport-research-2026-12-27.md
    sha256: f5e68abe4f87376da56b225aea6acd03827eb83b5951125043ea9bb9ec069fa2
    role: context
  - path: research/karyoklepty-electron-transport-sources-2026-12-27.json
    sha256: 29621961e3213453dab32eda91af1031ea7e2139c2e7ef5a8765134a2f25300d
    role: context
  - path: research/karyoklepty-inheritance-research-2026-12-27.md
    sha256: 1d4bdf43d84bd6c88ff655e14a21c6ac37bd13101cad006354295630afebc403
    role: context
  - path: research/karyoklepty-inheritance-sources-2026-12-27.json
    sha256: bdda66253ccec87cf3de0e4a471e5a7a03be17d2adbcab3384e70c5c55da6114
    role: context
  - path: research/karyoklepty-mechanism-assessment-2026-12-17.json
    sha256: 708761069f6109a45f025e151154f60963d5c5d3c4fcbc43ac1cc2d3530e8b88
    role: context
  - path: research/karyoklepty-mechanism-assessment-2026-12-17.md
    sha256: 5c5fd8187424c0504355fc50db544cd423e7abed57795097b5d80e4752b575d4
    role: context
  - path: research/karyoklepty-mechanism-followup-2026-12-19.json
    sha256: f6c01ad58ef00a151da1f6e4c8b49083c07f7582dcf42885302139461214b1c0
    role: context
  - path: research/karyoklepty-mechanism-followup-2026-12-19.md
    sha256: 5350cc0dcc82d73170a5a61d06a9b469b150d8cbd9b210ef17cafe4e3bad5497
    role: context
  - path: research/karyoklepty-nuclear-size-research-2026-12-27.md
    sha256: e27263238c9a2a95a5e5d76f89736ee6f264744b3fdf4d00c2acb93d6e374cc2
    role: context
  - path: research/karyoklepty-nuclear-size-sources-2026-12-27.json
    sha256: 30e9fa9ffac04e94f7d39c8f39fd11edf489539c6e998d3fe009476edabc062d
    role: context
  - path: research/karyoklepty-physiology-research-2026-12-27.md
    sha256: b40c11835564c1ef2950e6325b53ad5e52345bb840aa3c850912e256058d2227
    role: context
  - path: research/karyoklepty-physiology-sources-2026-12-27.json
    sha256: 58ce916cef95c5fce0d43477e290becad77cb734784f3a6858042b3207e879d4
    role: context
  - path: research/karyoklepty-transcription-research-2026-12-26.md
    sha256: a0a02b700be1b554e73547e76694e1228598272f0dd931241143ca6261499fe7
    role: context
  - path: research/karyoklepty-transcription-research-2026-12-27.md
    sha256: 81f018ffa10e6edae2e10427ee96c819c11f4c8f85e2ccc9b27e98752c819ab8
    role: context
  - path: research/karyoklepty-transcription-sources-2026-12-26.json
    sha256: 8320ff8514425742d424ff7bfbd09bd1462d854e2e9bb917c282cf549e24f30a
    role: context
  - path: research/karyoklepty-transcription-sources-2026-12-27.json
    sha256: 57558f6443c32c79d2592b2dd7a37c434c59f323ec11eac6f5c427fabb069de4
    role: context
  - path: research/kleptoplasty-causal-sources-2026-12-26.json
    sha256: 573e1c0a299a6f7866f4bcb8cff4645b0b132d686977017bac32cc644e4dba9c
    role: context
  - path: research/kleptoplasty-inheritance-sources-2026-12-27.json
    sha256: b91fac5d79e493391e372127046503aa90a2ca8ea0ccb8bdfde4ededbb7f077d
    role: context
  - path: research/kleptoplasty-mechanism-followup-2026-12-18.json
    sha256: 74376f4a8825a570e3e56c0a7bfed0f61493e122cd2c59a7aaded20ec6c45a97
    role: context
  - path: reviews/structured/20261227T001300Z-centered-prey-nuclei/review.md
    sha256: 38a4446090dc13649bf1690eb3a1e7f89895a2e924a08959f31e4b3b81cfe723
    role: context
  - path: reviews/structured/20261227T001300Z-centered-prey-nuclei/review.yaml
    sha256: ef3b4de3aefaf23591fc489ee8521b2d8c174c38e8d7e51217bdc435641fd382
    role: context
  - path: reviews/structured/20261227T034726Z-mesodinium-nuclear-function/review.yaml
    sha256: 61e07c91ca5c358151e561c58286e669d5143507f464c1c96495615cd614c18f
    role: context
  - path: reviews/structured/20261227T065306Z-karyoklepty-nuclear-size/review.md
    sha256: fc625626a45477e7aaa3135fc4adc11167ba6026bdc4bbbf0ff50888a4ada5cf
    role: context
  - path: reviews/structured/20261227T065306Z-karyoklepty-nuclear-size/review.yaml
    sha256: 5866348ddf8f7e4447926a129dc80d6431c6a80f81725a1a393e532c386f6072
    role: context
  - path: reviews/structured/20261227T133223Z-mesodinium-prey-protein-processing/review.md
    sha256: 058c3eb5152fa890df716048352ceb72e8559c177c85efd3efb737fd02016d72
    role: context
  - path: reviews/structured/20261227T133223Z-mesodinium-prey-protein-processing/review.yaml
    sha256: 26eea58fd09ecd6cf21544d1f55ac4011a7bf9618a4c43793669a5f093d76c38
    role: context
  - path: reviews/structured/20261227T152831Z-mesodinium-photosynthetic-estimates/review.md
    sha256: 02da543c33950f01b255d494e47ee77223fa17ddcf12fb97543ad7c4c994e352
    role: context
  - path: reviews/structured/20261227T152831Z-mesodinium-photosynthetic-estimates/review.yaml
    sha256: a7e1c6a62cc4d24eafecce129ad5f01a8e6dba9e1612a70e933dba3d8f4b45f3
    role: context
  - path: reviews/structured/20261227T204700Z-mesodinium-nuclear-counts/review.md
    sha256: da4998b904f159b54367db0dc2e23c537c8b1d134b731077687cb2dcb4395a46
    role: context
  - path: reviews/structured/20261227T204700Z-mesodinium-nuclear-counts/review.yaml
    sha256: c7d46b630e959b47cf51d1ab00744a788d972596b7b7a44ffed73246d14752a4
    role: context
  - path: reviews/structured/20261228T050353Z-mesodinium-expression-pairs/review.md
    sha256: b1f72f0c4811124a512ebe5fece4d136e3f49a3a7647f4e1c64787c55a027952
    role: context
  - path: reviews/structured/20261228T050353Z-mesodinium-expression-pairs/review.yaml
    sha256: 7b16ad82a917b6fb30f2665732b356816c4be0638cf0ac2e8774979dc831bd72
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/add_karyoklepty_trait.py
    sha256: 38bcef080d117b28ef30078d1296504ac83331442c2baee82c1e63d03b261c52
    role: context
  - path: scripts/add_pathway_context_links.py
    sha256: 4e9ba44d2306f5d0f86b39fb8f59fc6be5cd200767854dd2987a32b39252fc24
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
  - path: scripts/curate_knowledge_gaps.py
    sha256: 9e0fb7e01a901d84189a28f1912a2552f28d2da8733c113589e4947359d48c73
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
  - path: tests/test_add_karyoklepty_trait.py
    sha256: deacce0ec5d527abbb5ee9dd7599aaa9dd486fbce917c13cb74c8cc6554b7b21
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
  target_id: traitmech:000630
  path: data/traits/physiology/karyoklepty.yaml
  label: karyoklepty
  ownership_note: Test whether the counts of centered and extra prey nuclei in Mesodinium
    support nuclear division, fusion or a particular route of inheritance. Reconcile
    microscopy observations with the diameter table.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 657 uses.
  target_ids:
  - traitmech:000630
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The inheritance discussion contains four additional passages. Both questions
    remain open.
  target_ids:
  - traitmech:000630
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - traitmech:000630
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
  - traitmech:000630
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
  - traitmech:000630
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - traitmech:000630
  command: just validate data/traits/physiology/karyoklepty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - traitmech:000630
  command: just gen-qc-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: focused-tests
  name: focused tests
  status: passed
  required: true
  summary: All 429 focused tests passed. They cover discussion anchors, snippets,
    guarded writes, graph checks and page rendering.
  target_ids:
  - traitmech:000630
  command: uv run --offline pytest -q --tb=short tests/test_add_karyoklepty_trait.py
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
  summary: All 2,058 history links passed.
  target_ids:
  - traitmech:000630
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - traitmech:000630
  command: just validate-strict data/traits/physiology/karyoklepty.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 998 examples passed structural checks. The separate taxonomy check
    resolved their identifiers.
  target_ids:
  - traitmech:000630
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The guarded writer accepted the valid record. The validator rejected a
    missing reference, an invalid evidence rating, an extra field and a missing discussion
    prompt.
  target_ids:
  - traitmech:000630
  command: Validate the candidate and four invalid versions
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: All 32 passages matched the eight archived sources after text normalization.
    The independent parsing reproduced the six table rows, four counts from the text
    and the conditional calculations.
  target_ids:
  - traitmech:000630
  command: Check the snippets, reparse Table 1 and the Results with another XML parser,
    and repeat the visibility calculations with decimal arithmetic
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: Only karyoklepty changed in the corpus export. The discussion includes
    all four new citations and the page distinguishes the two sets of counts.
  target_ids:
  - traitmech:000630
  command: Compare the exported corpus, the discussion entry and the page with the
    record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 998 identifiers resolved. Both examples on this record have matching
    labels. The same 88 label differences on other records were present before this
    edit.
  target_ids:
  - traitmech:000630
  command: Check canonical examples against the local taxonomy release
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Offline QC passed with two ENIGMA license warnings.
  target_ids:
  - traitmech:000630
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 166 inputs matched the local source commit.
  target_ids:
  - traitmech:000630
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
  - traitmech:000630
  scope_note: The comparison called the tests at tests/test_trait_priority.py lines
    96 and 148 directly and caught both assertion errors on each revision.
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: The priority rows and both rendered views were unchanged. This record still
    needs a causal graph.
  target_ids:
  - traitmech:000630
  command: Compare the two prioritization tables and rendered HTML against their sources
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/physiology/karyoklepty.yaml
  locator: Definition, evidence for Kim et al., canonical examples and open discussions
  accessed_at: '2026-12-28T06:22:13Z'
  support: supports
  summary: The trait requires retention and use of a prey nucleus. Both example species
    remain qualified by their source observations.
  snapshot_sha256: ec934cb2a68818e0e60131616a7441c69103bd85f432c070a4abdd8d1ce7c44c
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261228T050353Z-mesodinium-expression-pairs/review.yaml
  locator: Interpretation of transcript correlations
  accessed_at: '2026-12-28T06:22:13Z'
  support: supports
  summary: The earlier review kept the mechanism of selective retention open. Correlation
    of expression profiles cannot identify the fate of a single nucleus.
  snapshot_sha256: 7b16ad82a917b6fb30f2665732b356816c4be0638cf0ac2e8774979dc831bd72
- evidence_id: earlier
  kind: record_content
  reference: research/karyoklepty-inheritance-research-2026-12-27.md
  locator: Which nuclei did the researchers count?
  accessed_at: '2026-12-28T06:22:13Z'
  support: context_only
  summary: The earlier comparison totals 598 central nuclei in the diameter rows and
    leaves the larger count in the Discussion unexplained.
  snapshot_sha256: 1d4bdf43d84bd6c88ff655e14a21c6ac37bd13101cad006354295630afebc403
- evidence_id: analysis
  kind: record_content
  reference: research/karyoklepty-division-research-2026-12-28.md
  locator: Count reconciliation and probability of a visible event
  accessed_at: '2026-12-28T06:22:13Z'
  support: supports
  summary: The 125-count difference is the first experiment difference of 133 less
    eight baseline observations. The conditional calculation illustrates the role
    of event visibility.
  snapshot_sha256: eb5f36881fd8e4a779e0527d90c526362e70752f73896855fc0b8fe31cb779bf
- evidence_id: manifest
  kind: record_content
  reference: research/karyoklepty-division-sources-2026-12-28.json
  locator: Source hashes, table rows, checks for division and fusion
  accessed_at: '2026-12-28T06:22:13Z'
  support: supports
  summary: The record of the comparison separates numbers of host cells, nuclei and
    visible stages. Its derived values use the same source data as the text.
  snapshot_sha256: b4bbb582968a106deffb4b523ad1ee909d0c7b74eaf952e0cdc53cfaf6bcdd91
- evidence_id: display
  kind: record_content
  reference: pages/traits/physiology/karyoklepty.html
  locator: Rendered evidence, examples and inheritance discussion
  accessed_at: '2026-12-28T06:22:13Z'
  support: supports
  summary: The page distinguishes the 723 observations from the 598 measurements and
    retains the open question.
  snapshot_sha256: 3ba39641b9196a75e51260eac6e54390095053a7a4798b7e44fc1fc27ac22b0b
- evidence_id: central
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml
  locator: Results, Experiments 1 and 2, counts of centered prey nuclei
  accessed_at: '2026-12-28T06:22:13Z'
  support: supports
  summary: The authors report no sign of nuclear division among 388 and 335 central
    prey nuclei. They also observed host cells dividing.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: table
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml
  locator: Materials and Methods, Experiment 2, and Table 1 including its footnote
  accessed_at: '2026-12-28T06:22:13Z'
  support: supports
  summary: The diameter data cover specified intervals. The second baseline uses data
    from the last day of the first experiment. The centered nucleus rows list 255,
    8, 293 and 42.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: peripheral
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5359308.1/PMC5359308.1.xml
  locator: Results on peripheral nuclei in both experiments and Discussion on origin
    of the centered nucleus
  accessed_at: '2026-12-28T06:22:13Z'
  support: supports
  summary: Of 181 and 1,959 extra nuclei examined, none showed visible fusion with
    another peripheral or central nucleus. The authors consider missed transient events.
  snapshot_sha256: a10e22a57dea9ff8b0dfd0a5ea495b4025603282a7ca52a829b9092f2ca3d480
- evidence_id: division
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=28073468&retmode=xml
  locator: PubMed abstract, PMID 28073468
  accessed_at: '2026-12-28T06:22:13Z'
  support: partial
  summary: Division of cryptophyte nuclei was reported. The abstract leaves the position
    of those nuclei unspecified.
  snapshot_sha256: baf63904f6aef365054a0106f22bf75b73022846282168abda3b8458131b418e
- evidence_id: fusion
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=28073503&retmode=xml
  locator: PubMed abstract, PMID 28073503
  accessed_at: '2026-12-28T06:22:13Z'
  support: partial
  summary: The authors suggest fusion in a Korean isolate based on changes in size
    and number. The abstract supplies no trajectory of two nuclei fusing.
  snapshot_sha256: dc903d1ed5c9a73f88d579099c36a6124be9b156ad59af5640268aca3b1f75bd
assessments:
- assessment_id: identity
  area: identity
  topic: What does a central nucleus demonstrate?
  outcome: supported
  summary: In this ciliate the position and origin of a retained nucleus can be observed.
    The definition also requires use of that nucleus. Its location cannot identify
    how the ciliate benefits from it.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - previous
  - central
- assessment_id: denominators
  area: quantity
  topic: How many nuclei did the investigators check for division?
  outcome: supported
  summary: The Results give 388 and 335 central prey nuclei, totaling 723. The Discussion
    refers to over 600, consistent with that sum. The underlying observations are
    nuclei in snapshots. A host division followed through both daughters would be
    a different unit.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - central
  - table
  - earlier
- assessment_id: baseline
  area: consistency
  topic: Why does Table 1 give a smaller number?
  outcome: supported
  summary: The first diameter row ends at day 11 and lists 255. The division count
    exceeds that row by 133. The eight baseline nuclei from day 29 appear in the second
    experiment table before refeeding. The two later rows add to 335. Together these
    facts account for the difference of 125 between the totals. No identifiers connect
    individual nuclei across the counts.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - table
  - central
  - analysis
  - earlier
- assessment_id: periphery
  area: evidence
  topic: What does the fusion check cover?
  outcome: supported
  summary: The authors looked for contact progressing to fusion between two peripheral
    nuclei or between peripheral and central nuclei. The Results give 181 and 1,959
    nuclei. Table 1 supports reading ENPs in the second passage as the extra prey
    nuclei abbreviated EPNs elsewhere. Over 2,100 observations are accounted for.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - peripheral
  - table
  - manifest
- assessment_id: visibility
  area: quantity
  topic: Can the zero counts bound division in a generation?
  outcome: supported
  summary: Under an equal independent probability of seeing division at each observation,
    the illustrative one-sided 95% upper limits are 0.769% and 0.890%. Combining observations
    under one probability gives 0.413%. Sample timing, shared culture and an unknown
    visible duration prevent a conversion to division per host generation.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - analysis
  - manifest
  - central
- assessment_id: comparison
  area: scope
  topic: Do the comparison abstracts settle the discrepancy about division?
  outcome: supported
  summary: One report concerns cryptophyte nuclei without specifying their central
    or peripheral position. The other relates increasing size and declining number
    to possible fusion in a tentatively identified Korean isolate. Their observations
    cannot supply individual trajectories for the Danish isolate.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - division
  - fusion
  - central
  - peripheral
- assessment_id: inheritance
  area: graph
  topic: Which daughter received which nucleus?
  outcome: unknown
  summary: The observations leave movement of a peripheral nucleus, division of a
    central nucleus and loss unresolved at the level of individual lineages. The direction
    of nuclear control and selective retention also remain unresolved. A graph assigning
    inheritance to one of these mechanisms would overstate the evidence.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - record
  - central
  - peripheral
  - previous
  - analysis
- assessment_id: provenance
  area: provenance
  topic: Which observations come from the same study?
  outcome: supported
  summary: The diameter counts, division checks, fusion checks and interpretation
    are from a single paper. Recalculation and a second parser check their interpretation.
    They do not constitute independent biological replication. The record and its
    rendered form agree.
  target_ids:
  - traitmech:000630
  evidence_ids:
  - manifest
  - table
  - central
  - peripheral
  - display
findings:
- finding_id: inheritance
  issue_key: karyoklepty-nuclear-fate
  category: completeness
  severity: minor
  status: open
  certainty: confirmed
  title: Inheritance and selective retention remain unresolved
  description: The studies do not track a specific central or peripheral nucleus through
    host division and show how the recipient cell uses it.
  target_ids:
  - traitmech:000630
  field_paths:
  - causal_graphs
  - discussions#karyoklepty-control-and-inheritance-mechanism
  evidence_ids:
  - record
  - central
  - peripheral
  - table
  - analysis
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
actions:
- action_id: check-lineage-evidence
  description: Review further local lineage evidence if it becomes available and assess
    retention separately from nuclear activity.
  finding_ids:
  - inheritance
  target_ids:
  - traitmech:000630
  owner_paths:
  - repository: CultureBotAI/TraitMech
    path: data/traits/physiology/karyoklepty.yaml
    role: authoritative trait record
  acceptance_checks:
  - Identify the host and prey and distinguish a central nucleus from a peripheral
    one.
  - Distinguish inheritance, replacement, fusion and new acquisition in the same lineage.
  - Require direct evidence connecting any proposed physical or molecular cause to
    the phenotype.
links:
- research/karyoklepty-division-sources-2026-12-28.json
- research/karyoklepty-division-research-2026-12-28.md
- history/records/karyoklepty/2026-12-28T061553Z-codex-0168ad.yaml
- research/karyoklepty-inheritance-sources-2026-12-27.json
- research/karyoklepty-inheritance-research-2026-12-27.md
- reviews/structured/20261228T050353Z-mesodinium-expression-pairs/review.yaml
limitations:
- The aggregate counts do not identify individual nuclei across tables or sampling
  times. No fresh image review or lineage tracking.
- The 2016 comparisons use indexed abstracts. The 2017 study uses the archived article
  XML.
- The hypothetical binomial calculations concern visible division in snapshots. Independence,
  equal detection and a common probability across experiments remain unverified.
- Two optional priority assertions fail on both revisions. The product check skipped
  122 entries without adapters.
tags:
- microbiology
- ciliates
- karyoklepty
- nuclear-inheritance
```
