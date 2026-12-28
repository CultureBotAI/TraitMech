# Salinity breadth and colony formation in budding yeast

- Review: 20261228T014805Z-salinity-breadth-and-yeast-colonies
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T01:37:23Z
- Finished UTC: 2026-12-28T01:48:05Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

WH5701 and H. elongata show growth across broad salinity intervals. A separate graph connects Gpd1 activity to the range over which yeast cells form colonies. The glycerol measurements support this interpretation at population level.

## Scope And Provenance

Review the two examples and both graphs, all earlier edges, the quantitative comparisons, the protein reference and both discussion questions.

Selection: The earlier graph combined several stress responses without tying them to a measured range. Archived salinity series and a separate strain comparison allow that relationship to be examined.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base d4b19298ec84cbc22693c89c0d6a1eb8e43fb769.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000627 | data/traits/environment/euryhaline.yaml | maintained | euryhaline |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000627 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000627 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000627 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000627 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000627 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000627 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000627 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000627 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000627 | The UniProt audit reported no findings for 655 uses. |
| ground nodes | passed | True | METPO:1000627 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000627 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000627 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000627 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000627 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000627 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000627 | The discussion index gained two open questions about temperature labels and the glycerol content of cells that form colonies. |
| validate history | passed | True | METPO:1000627 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000627 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000627 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000627 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000627 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000627 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000627 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000627 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000627 | All 987 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000627 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | METPO:1000627 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | METPO:1000627 | The check verified 19 excerpts in 10 source passages, positions of four symbols in Figure 6A and three rows of Table S2. The inventory covers all fourteen prior edges, two citations and two prior examples. |
| rendered | passed | True | METPO:1000627 | The generated page contains thirteen nodes, eleven edges, two organism examples and one protein example. The check covered the HTML, embedded graph data and evidence text. It did not exercise browser interactions. |
| taxonomy | passed | True | METPO:1000627 | All 987 examples resolved. The 88 existing label differences elsewhere are unchanged. Both bacterial labels agree with the taxonomy. The S288c protein example has a separate taxon. |
| qc | passed | True | METPO:1000627 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000627 | All 130 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000627 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000627 | Only euryhaline changed from DEEPEN_CAUSAL_GRAPH to CURATE_ROOT. Both revisions yield the same 20 pH and salinity recommendations and both fail the same assertions. |

## Scientific And Domain Assessments

### What does euryhaline describe?

identity: supported. Targets: METPO:1000627.

The record concerns tolerance over a wide range of salinities. The comparisons support that meaning without assigning a common numerical boundary.

### Which organisms have direct observations of growth?

grounding: supported. Targets: METPO:1000627.

The NCBI names agree with the examples. WH5701 has measured growth across a salinity series. The H. elongata paper gives specific culture comparisons and a wider background interval.

### Where did the cyanobacterium grow?

quantity: supported. Targets: METPO:1000627.

Both WH5701 curves show positive growth at all seven tested salinities. The means at 50 PSU remain above zero. This point does not locate the maximum tolerated salinity.

### Does the temperature discrepancy affect the classification?

evidence: supported. Targets: METPO:1000627.

Both curves span the same salinities. The record leaves the conflicting temperature labels open. The breadth inference is stable under either assignment.

### What does an optimum contribute to the comparison?

graph: supported. Targets: METPO:1000627.

A moderate halophile can grow across a wide interval. The separate H. campisalis study shows that optima may also vary with the respiratory condition. Each study retains its own units.

### Which step belongs to Gpd1?

grounding: supported. Targets: METPO:1000627.

The enzyme produces glycerol 3-phosphate in the direction of synthesis. The pathway yields free glycerol. Q00055 anchors the reference protein while the activity and process terms carry separate meanings.

### How does Gpd1 affect the range over which the population grows?

graph: supported. Targets: METPO:1000627.

The two strains form colonies at low salt. As salt increases the strain lacking Gpd1 loses colony formation over a much narrower interval. This supports a contribution to the observed breadth of growth in BY4741.

### How strongly do the glycerol measurements support the interpretation?

quantity: supported. Targets: METPO:1000627.

At 0.8 M salt the reported means are 6.44 and 3.32 pmol per cell in the parent and the comparison strain. The measurements were made separately from the colony counts. They leave the response of individual colony founders open.

### Does recovery following a brief exposure give the same result?

evidence: supported. Targets: METPO:1000627.

The study distinguishes recovery after brief exposure from growth during sustained exposure. The media also differed, so duration alone cannot explain the contrast.

### How did the review handle the original graph?

provenance: supported. Targets: METPO:1000627.

General osmotic responses were replaced by observations directly relevant to growth breadth. A mechanism proposed for one taxon cannot be assumed for the others. The earlier references remain identifiable in the source inventory.

### Is the distinction between the two graphs preserved on the page?

evidence: supported. Targets: METPO:1000627.

The rendered graph data and evidence agree with the record. The temperature and glycerol questions point to the corresponding graphs.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/euryhaline.yaml; Definition, canonical examples, two graphs and discussions | supports | The record describes breadth of salinity tolerance. The bacterial responses illustrate classification, and the yeast study tests the contribution of an enzyme. |
| previous | reviews/structured/20261226T225337Z-yeast-growth-in-salt/review.yaml; Growth in salt and the dependence on Gpd1 | supports | The halotolerant record addresses high-salt growth without a high salt requirement. Here the comparison concerns the shape of the response across the series. |
| background | research/traits/environment/euryhaline-deep-research-falcon.md; Compatible solutes and salinity transitions | supports | The earlier research offers several possible responses. Evidence about a response to a single shift leaves the full interval of growth open. |
| breadth | https://pmc-oa-opendata.s3.amazonaws.com/PMC11200988.1/PMC11200988.1.xml; Introduction, salinity tolerance | supports | The paper defines euryhaline organisms in terms of their ability to cope with wide variation in salinity. Environmental abundance is a different measurement from growth. |
| series | https://pmc-oa-opendata.s3.amazonaws.com/PMC12834511.1/PMC12834511.1.xml; Methods, salt acclimation, and Results for WH5701 | supports | The authors call WH5701 euryhaline and describe positive growth in two series, both spanning 1.5 to 50 PSU. |
| plot | https://pmc-oa-opendata.s3.amazonaws.com/PMC12834511.1/EMI4-18-e70273-g002.jpg; Figure 1b, WH5701 | supports | Both curves decline at the highest salinity. The symbol key gives 20 and 28 °C while the caption and strain-specific text give 15 and 30 °C. |
| halomonas | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=10721487&amp;retmode=xml; Abstract, complex medium | supports | The authors describe growth at 0.05, 1.37 and 4.3 M NaCl. The 0.05 to 5.2 M interval appears as background. The radiation result plays no role in assigning this trait. |
| taxa | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&amp;id=1979153,69042,290398,2746&amp;retmode=xml; Taxa 69042 and 2746 | supports | The records verify the cyanobacterial strain name WH 5701 and the species Halomonas elongata. |
| chromohalobacter | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=22675587&amp;retmode=xml; Abstract, phenotype of C. salexigens | supports | The genome paper explicitly describes euryhalinity. The statement has no numerical limits. |
| optima | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=17651393&amp;retmode=xml; Abstract, H. campisalis | supports | The authors report a broad growth range with different optima under two respiratory conditions. The comparison illustrates how breadth differs from an optimum. |
| ectoine | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=20849449&amp;retmode=xml; Abstract, H. elongata DSM 2581 | supports | Ectoine production at high salinity is supported. The abstract supplies no comparison quantifying the change in growth range attributable to that process. |
| enzyme | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=8196651&amp;retmode=xml; Abstract, enzyme identification and response to osmotic stress | supports | Gpd1 supplies glycerol 3-phosphate in the pathway to glycerol. The authors associate loss of this enzyme with reduced glycerol production. |
| strain | https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/PMC6333755.1.xml; Methods, YDL022W, and Results, Figures 6 and 7 | supports | The authors distinguish continued colony formation during salt exposure from recovery after brief exposure. The Gpd1 effect differs between these endpoints. |
| curves | https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/PMC6333755.1.pdf; Page 9, Figure 6A, left | supports | At 0.5 M NaCl both curves lie near the control. At 1 M the parent is near 80 percent while the strain lacking Gpd1 lies near the baseline. These are approximate readings of the plotted means. |
| table | https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/Data_Sheet_2.PDF; Supplementary Table S2, glycerol content | supports | In separate cultures the means are close without added NaCl and diverge at 0.8 M. The blank at 1.4 M for the strain lacking Gpd1 does not establish zero glycerol. |
| protein | https://rest.uniprot.org/uniprotkb/Q00055.json; Q00055, entry 229, sequence 4, catalytic activity | supports | The reviewed S288c protein carries the locus name YDL022W and a reaction annotation linked to PMID 8196651. BY4741 is the strain used for the colony comparison. |
| ontology | Gene Ontology; GO:0141152, GO:0006114 and GO:0008283 | supports | The enzyme activity, the glycerol pathway and proliferation are separate concepts. |
| solute | ChEBI; CHEBI:17754 | supports | The chemical is free glycerol, the output of the pathway. The enzyme produces a phosphorylated intermediate. |
| trace | research/euryhaline-breadth-sources-2026-12-28.json; Evidence locators and earlier claims | supports | The inventory accounts for fourteen earlier edges, both organism examples and both evidence entries. It records which citations were rechecked. |
| render | pages/traits/environment/euryhaline.html; Rendered evidence and graph data | supports | The page contains the two graphs with eleven edges, the reference protein and both discussion questions. |

## Limits And Additional Notes

- The author reviewed the committed changes using locally archived sources. Independent review remains open.
- Figure 1b and its caption disagree about temperature. Neither WH5701 series establishes an absolute salinity limit.
- The yeast study concerns colony formation. The interpretation in terms of salinity breadth does not assign BY4741 a formal euryhaline classification or establish the same mechanism in bacteria.
- The protein entry represents S288c. Glycerol measurements and colony counts came from separate cultures.
- The offline product check skipped 122 entries without adapters. The taxonomy comparison retains 88 label differences elsewhere. Two priority tests fail on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T014805Z-salinity-breadth-and-yeast-colonies
kind: record
repository: CultureBotAI/TraitMech
title: Salinity breadth and colony formation in budding yeast
started_at: '2026-12-28T01:37:23Z'
finished_at: '2026-12-28T01:48:05Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the archived articles, checked the plotted
    growth curves and the glycerol measurements, verified the protein reference and
    inspected the committed record and rendered graph data.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: WH5701 and H. elongata show growth across broad salinity intervals. A separate
  graph connects Gpd1 activity to the range over which yeast cells form colonies.
  The glycerol measurements support this interpretation at population level.
scope:
  description: Review the two examples and both graphs, all earlier edges, the quantitative
    comparisons, the protein reference and both discussion questions.
  selection: The earlier graph combined several stress responses without tying them
    to a measured range. Archived salinity series and a separate strain comparison
    allow that relationship to be examined.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000627
source:
  git_revision: d4b19298ec84cbc22693c89c0d6a1eb8e43fb769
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
    sha256: f7241d861cdba059de38f1a4b408e5c3fc1af02be90bca3ac2546e59330a279d
    role: context
  - path: app/dashboard/priority.json
    sha256: 074e8a877c42bfab94e8adaf1969c2dcbd0b001d6ae135085effee7042fcc0b7
    role: context
  - path: app/discussions/data.js
    sha256: 5cb28e087b85d2a3fe7bbb0e36e59919276af1f429e57101ad65fc007ccdefe5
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
    sha256: ae167eec56fa16ad9b3e1a813075adf17f5214d293dd478b2ef777a8e6bbbcf0
    role: context
  - path: data/traits/environment/euryhaline.yaml
    sha256: 0c3564fd7f5399d38d9ce0a159419d03f032e0266ca320b366150e05066229a3
    role: target
  - path: data/traits/environment/halophilic.yaml
    sha256: 68be1a6259fcc0fe64db3da79a5d924b2930de1bf3a1a5ae42751f66dd641db2
    role: context
  - path: data/traits/environment/halophily_preference.yaml
    sha256: 3c478a6fc62a966b490ddb3ab315f1a70c64fd1e38cba2dd1e2d215c1c461f9e
    role: context
  - path: data/traits/environment/halotolerant.yaml
    sha256: d5614f01af948bdc4c51b52faa6aaf61b29790ee18b019ac260fd4a074015538
    role: context
  - path: data/traits/environment/moderately_halophilic.yaml
    sha256: d9573c420c8313649a367d48e1c45d391199f5cf2f3e65bae3c607dc2c40f31b
    role: context
  - path: data/traits/environment/non_halophilic.yaml
    sha256: d992ae2092eb41b4cb59c1a1d71e975664ee17eb75defede412b020efdaf7168
    role: context
  - path: data/traits/environment/salinity_phenotype_with_numerical_limits.yaml
    sha256: 0900a84c45baf9637658bac83c47fc61c46d41c021e672998d749bace25d801c
    role: context
  - path: data/traits/environment/stenohaline.yaml
    sha256: 174f204b4454f531e9d88ef23c144df9b1f10813e7638edf919ebbdb123cac85
    role: context
  - path: data/traits/other/osmotic_tolerance.yaml
    sha256: 2b31b5a7cdbfcb980b48fec465c33e2da46e46fb5d3509b88d0a8ca30b63c99f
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
  - path: history/records/euryhaline/2026-12-28T014048Z-codex-719ae7.yaml
    sha256: adfd2f488f3e44ef8af1c9561951664d46760467749a18d158d3bcfcec551601
    role: context
  - path: history/records/halotolerant/2026-12-26T224653Z-codex-c84dcf.yaml
    sha256: 6029170600fda30340201939512abbf739cceab621cbdd90823032aa4ef4eb76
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
    sha256: d5573ab7ee77b9179165d9efa6964f7bb9e4e4f35f4b5c054d0d9a20e547ab47
    role: context
  - path: pages/category/ecology.html
    sha256: a1c5e0616e846178ed6bc9ba747417ccd21cdd1cb20f0da2836fc00df964e185
    role: context
  - path: pages/category/environment.html
    sha256: 25557d2994998c9d7d7265451100a2c755d93622240f093bf29f88e23ea862a0
    role: context
  - path: pages/category/genomics.html
    sha256: d0ed7d864516a2bc5073ab175be6d0ab0e9f4bec61eb5552160d6438c77dd0a5
    role: context
  - path: pages/category/metabolism.html
    sha256: edc0e92062eb8cb97fcb415ae745fe0bf621a429b8ecf004abdc76f9af6dfa2c
    role: context
  - path: pages/category/morphology.html
    sha256: e92c058dcb50076824d0e5c7d52f1cbb396a8db5dc58d6214264fb3a0ffcabe9
    role: context
  - path: pages/category/observation.html
    sha256: 30b5a68bf18ee9e588b9b2f04112679122f18ad69dd0db5d4384676b53c7c6ac
    role: context
  - path: pages/category/other.html
    sha256: 50c90192091477542f09fc09ad104aff25c4cb729df332c675cb6a5262701376
    role: context
  - path: pages/category/physiology.html
    sha256: 8d6ba5e01dbcc10ccb085659dcb05b7add9de22341c53afad4f0828299da4122
    role: context
  - path: pages/category/quantitative_property.html
    sha256: c6e5212e1ee7129f9960a63c2874cecd51ba758f2e29ec15fbdb576d85f33891
    role: context
  - path: pages/category/upper.html
    sha256: 4aa2a9f15ba6cf5a40ba7821ec1bd313396c410ad6ed93f92f72cac7d99bd060
    role: context
  - path: pages/data/traits.json
    sha256: 10d9ffde6c96eea02947014502790a72a141e188888384c450b233fc994b98a5
    role: context
  - path: pages/graph.html
    sha256: 007e3c54d9c1bda5e4d97cb18ec9440d1e4267e93ee22459b83b4f6fa6c41af9
    role: context
  - path: pages/index.html
    sha256: c079496315a1e6ea41880037b8ee2542ba3cbe4ef80320d8fc71a4e3f1ea13ad
    role: context
  - path: pages/map.html
    sha256: d4cd300ed5ef3e997413bcf9c30d997895d117b4e7c1daa5098542ca7a57c051
    role: context
  - path: pages/sequence-map.html
    sha256: 68da26bea591a5b3151a856c53d1843bd6552973b3974096e5a2d9df8fa0e73a
    role: context
  - path: pages/traits/environment/euryhaline.html
    sha256: 61fe8f3def546563598d7bebf0629a5b09f7c880384ca81a2ac4408bde88e8e0
    role: context
  - path: pages/traits/environment/halotolerant.html
    sha256: 007a64912e11b7bf30d7d7173e6a16914675a8465572963d055a58590cf1121b
    role: context
  - path: pages/umap.html
    sha256: c4b5d6fb6474bada6fe254cce84d26d48b67bd145c002b9015a696fcbcd95b89
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8bbe8688bb396fcb86935eb22ae6b6db9e7ad5691b01828e5a01e465af95087b
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 03cc4b0f9ae22d738580014dc2b331115c77c2db7b630373f4c65f01e5022c58
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: c4a07cac09caa55d25e5407540e177466f4cc45445d72490d5a1256e51d33684
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 82b0115a13d262a26a19f4b6180409ef10b6faedd0503b8c29b16fd6a827d192
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: bfe3ce4e3535f4c90a07307bc34b953d6563a91a1e729c0ff62c8eb5fc4e9fd5
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: c04498001b4822510305d123dc57008c7980e4ca32d938b3d3634e56592d0cfd
    role: context
  - path: reports/proposal_citation_audit.tsv
    sha256: f6ab2bba1a494235033325317dd25600a6e55cfcf838b30f3f2de3fa0a9c4c05
    role: context
  - path: reports/trait_exact_match_candidates.tsv
    sha256: 0c8cddb4169ea79fa4ea4cb959fbc331e8441dc7c8b6ff8f377a9ba37665c06c
    role: context
  - path: reports/trait_exact_synonym_audit.tsv
    sha256: 003ae7056f5c6ccb7054d42013609edec1a2f3ccb72d943d66ddda0f102a3520
    role: context
  - path: reports/uniprot_grounding_audit.tsv
    sha256: 569ded59786b6cc349215cd4145785b092dba9b3687ea93934fa7eec871d4631
    role: context
  - path: research/euryhaline-breadth-research-2026-12-28.md
    sha256: eec436db6eb395d2e198b96ccd7cfc6a86cdc9aacef3dad9b56e5f51e76bcee5
    role: context
  - path: research/euryhaline-breadth-sources-2026-12-28.json
    sha256: a73fa396adc0496a5cf60482da80665c7b073a23ee945fda1dc9cb8dc41dcd4a
    role: context
  - path: research/halophily_preference-causal-research-2026-12-20.md
    sha256: aaad8eff019b8ced87735a2c853081417a3802b47bb625a865108fea6d1e8fdd
    role: context
  - path: research/halophily_preference-causal-sources-2026-12-20.json
    sha256: 3d4fb61350c27eb513aaafbfef94f7f3112a69fa861a2276c03a75be7674cc9f
    role: context
  - path: research/halotolerant-yeast-research-2026-12-26.md
    sha256: f73a8df5282fd94437367e66611e1742f8949e19f07cd3008a24ca6b8a7ae78c
    role: context
  - path: research/halotolerant-yeast-sources-2026-12-26.json
    sha256: 5918c6d540f95770b2a29874d5fb35c8138b70a00fbf74b94e9b5fd5955471d2
    role: context
  - path: research/salinity_phenotype_with_numerical_limits-causal-sources-2026-12-19.json
    sha256: fd6b7f56a8bb919a7628e491441e2cb3009d237850d5e8068035b3768b032b6d
    role: context
  - path: research/traits/environment/euryhaline-deep-research-falcon.md
    sha256: 1dc40f51615ce21409d15e2cded8a87cf25cbe21ba528ac38275583b51273b06
    role: context
  - path: reviews/structured/20261226T225337Z-yeast-growth-in-salt/review.md
    sha256: 84298c8744042f5cf71a175c411f98bb1c352c0bd604c245c16ab13705a08fe1
    role: context
  - path: reviews/structured/20261226T225337Z-yeast-growth-in-salt/review.yaml
    sha256: 2ba790f0b28a3e69e403db1c8bb2e7ac04829c474246368bebeab27c16830fa5
    role: context
  - path: schema/record_review.yaml
    sha256: 229baf9b69118a1fe318e4c31085c0820e4e3d1365e7b04d6ace451b7c35f9bb
    role: context
  - path: scripts/.vendored_canon_ref
    sha256: 0b149759f0cae8c48e6175432125374296fbdf27c9d23d0868b7e4a056780ad7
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
  target_id: METPO:1000627
  path: data/traits/environment/euryhaline.yaml
  label: euryhaline
  ownership_note: Assess evidence for growth across multiple salinities and determine
    whether a measured molecular contribution changes the breadth of growth.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 655 uses.
  target_ids:
  - METPO:1000627
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions about temperature labels
    and the glycerol content of cells that form colonies.
  target_ids:
  - METPO:1000627
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000627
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
  - METPO:1000627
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
  - METPO:1000627
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000627
  command: just validate data/traits/environment/euryhaline.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000627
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
  - METPO:1000627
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
  - METPO:1000627
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000627
  command: just validate-strict data/traits/environment/euryhaline.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 987 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000627
  command: uv run --offline python scripts/audit_canonical_examples.py --no-resolve
  exit_code: 0
  expected_exit_code: 0
- check_id: discussion-and-provenance-tests
  name: discussion and provenance tests
  status: passed
  required: true
  summary: A separate run passed all 45 tests on discussion anchors and data, curation
    events and offline snippet verification. Some also ran in the focused suite.
  target_ids:
  - METPO:1000627
  command: uv run --offline pytest -q --tb=short tests/test_audit_discussion_anchors.py
    tests/test_audit_discussions_data.py tests/test_curation_event.py tests/test_verify_snippets.py
  exit_code: 0
  expected_exit_code: 0
- check_id: candidate
  name: candidate
  status: passed
  required: true
  summary: The candidate passed graph, coverage, predicate, discussion and excerpt
    checks. Validation rejected the deletion of a subject, predicate or evidence reference
    and the use of an invalid scope.
  target_ids:
  - METPO:1000627
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The check verified 19 excerpts in 10 source passages, positions of four
    symbols in Figure 6A and three rows of Table S2. The inventory covers all fourteen
    prior edges, two citations and two prior examples.
  target_ids:
  - METPO:1000627
  command: Reparse the XML and supplementary data and verify Figure 6A against its
    axes
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page contains thirteen nodes, eleven edges, two organism
    examples and one protein example. The check covered the HTML, embedded graph data
    and evidence text. It did not exercise browser interactions.
  target_ids:
  - METPO:1000627
  command: Compare both rendered graphs and the discussion data with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 987 examples resolved. The 88 existing label differences elsewhere
    are unchanged. Both bacterial labels agree with the taxonomy. The S288c protein
    example has a separate taxon.
  target_ids:
  - METPO:1000627
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000627
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 130 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000627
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
  - METPO:1000627
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only euryhaline changed from DEEPEN_CAUSAL_GRAPH to CURATE_ROOT. Both revisions
    yield the same 20 pH and salinity recommendations and both fail the same assertions.
  target_ids:
  - METPO:1000627
  command: Compare the two sets of priority data and repeat both failed assertions
    on the parent and current revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/euryhaline.yaml
  locator: Definition, canonical examples, two graphs and discussions
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The record describes breadth of salinity tolerance. The bacterial responses
    illustrate classification, and the yeast study tests the contribution of an enzyme.
  snapshot_sha256: 0c3564fd7f5399d38d9ce0a159419d03f032e0266ca320b366150e05066229a3
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261226T225337Z-yeast-growth-in-salt/review.yaml
  locator: Growth in salt and the dependence on Gpd1
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The halotolerant record addresses high-salt growth without a high salt
    requirement. Here the comparison concerns the shape of the response across the
    series.
  snapshot_sha256: 2ba790f0b28a3e69e403db1c8bb2e7ac04829c474246368bebeab27c16830fa5
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/euryhaline-deep-research-falcon.md
  locator: Compatible solutes and salinity transitions
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The earlier research offers several possible responses. Evidence about
    a response to a single shift leaves the full interval of growth open.
  snapshot_sha256: 1dc40f51615ce21409d15e2cded8a87cf25cbe21ba528ac38275583b51273b06
- evidence_id: breadth
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC11200988.1/PMC11200988.1.xml
  locator: Introduction, salinity tolerance
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The paper defines euryhaline organisms in terms of their ability to cope
    with wide variation in salinity. Environmental abundance is a different measurement
    from growth.
  snapshot_sha256: 380bcc5d8982298ff7de2e32f01b4b93768a046d026a0460de8dabac54948250
- evidence_id: series
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12834511.1/PMC12834511.1.xml
  locator: Methods, salt acclimation, and Results for WH5701
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The authors call WH5701 euryhaline and describe positive growth in two
    series, both spanning 1.5 to 50 PSU.
  snapshot_sha256: 772bb795d709d2e7351b6567d624d614ed08e0d4d9dd7f2f5a140396f39a5f33
- evidence_id: plot
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12834511.1/EMI4-18-e70273-g002.jpg
  locator: Figure 1b, WH5701
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: Both curves decline at the highest salinity. The symbol key gives 20 and
    28 °C while the caption and strain-specific text give 15 and 30 °C.
  snapshot_sha256: ab9910ee2b562ce80c8d66ecdbdf73f99c974dada4a1bff6cc1fc0c1bc19ff43
- evidence_id: halomonas
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=10721487&retmode=xml
  locator: Abstract, complex medium
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The authors describe growth at 0.05, 1.37 and 4.3 M NaCl. The 0.05 to 5.2
    M interval appears as background. The radiation result plays no role in assigning
    this trait.
  snapshot_sha256: dc216eb08a5bb7b2d4910dd196e206c811a8463ca9f69c90a79b90ccc042cd9e
- evidence_id: taxa
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=taxonomy&id=1979153,69042,290398,2746&retmode=xml
  locator: Taxa 69042 and 2746
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The records verify the cyanobacterial strain name WH 5701 and the species
    Halomonas elongata.
  snapshot_sha256: 69e08716f6ef9895959fad9d597aee178319500f001fb978491adabd4a4b0f01
- evidence_id: chromohalobacter
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22675587&retmode=xml
  locator: Abstract, phenotype of C. salexigens
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The genome paper explicitly describes euryhalinity. The statement has no
    numerical limits.
  snapshot_sha256: bc67c1f9852ab702199f31cfe452b2e241ae5583233bd7fdab726a8cb131ebdd
- evidence_id: optima
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=17651393&retmode=xml
  locator: Abstract, H. campisalis
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The authors report a broad growth range with different optima under two
    respiratory conditions. The comparison illustrates how breadth differs from an
    optimum.
  snapshot_sha256: 02b868254bbab6bff847072089f8b0d87c52710dd5b81754b1c366f25fb1424d
- evidence_id: ectoine
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=20849449&retmode=xml
  locator: Abstract, H. elongata DSM 2581
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: Ectoine production at high salinity is supported. The abstract supplies
    no comparison quantifying the change in growth range attributable to that process.
  snapshot_sha256: 2a7b5c4fe560d7f81ae67f919295c7c281840f869fd10cfab9aaf31a3980d214
- evidence_id: enzyme
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=8196651&retmode=xml
  locator: Abstract, enzyme identification and response to osmotic stress
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: Gpd1 supplies glycerol 3-phosphate in the pathway to glycerol. The authors
    associate loss of this enzyme with reduced glycerol production.
  snapshot_sha256: 746af3dae49282d4d3ecadfc28a1e0b287436d23388d07a5024eb677006c0d9f
- evidence_id: strain
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/PMC6333755.1.xml
  locator: Methods, YDL022W, and Results, Figures 6 and 7
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The authors distinguish continued colony formation during salt exposure
    from recovery after brief exposure. The Gpd1 effect differs between these endpoints.
  snapshot_sha256: f99200d393e7c8e24cd2ba38081129729038a8847d2b02a4a44fa762e74dacf7
- evidence_id: curves
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/PMC6333755.1.pdf
  locator: Page 9, Figure 6A, left
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: At 0.5 M NaCl both curves lie near the control. At 1 M the parent is near
    80 percent while the strain lacking Gpd1 lies near the baseline. These are approximate
    readings of the plotted means.
  snapshot_sha256: d89ab70a2bd14f98948715ec767c9d851bef9735995c3da30f7ecf5d84173650
- evidence_id: table
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6333755.1/Data_Sheet_2.PDF
  locator: Supplementary Table S2, glycerol content
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: In separate cultures the means are close without added NaCl and diverge
    at 0.8 M. The blank at 1.4 M for the strain lacking Gpd1 does not establish zero
    glycerol.
  snapshot_sha256: f9d8f9efdcabaca738fc8858abdbbdd84a393cbe908ae245b898618a2e980bce
- evidence_id: protein
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q00055.json
  locator: Q00055, entry 229, sequence 4, catalytic activity
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The reviewed S288c protein carries the locus name YDL022W and a reaction
    annotation linked to PMID 8196651. BY4741 is the strain used for the colony comparison.
  snapshot_sha256: a87da4ce0188584719d216b3899bb491d398bd2c3ff11ff0462f72954c447834
- evidence_id: ontology
  kind: database
  reference: Gene Ontology
  locator: GO:0141152, GO:0006114 and GO:0008283
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The enzyme activity, the glycerol pathway and proliferation are separate
    concepts.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: solute
  kind: database
  reference: ChEBI
  locator: CHEBI:17754
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The chemical is free glycerol, the output of the pathway. The enzyme produces
    a phosphorylated intermediate.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: trace
  kind: record_content
  reference: research/euryhaline-breadth-sources-2026-12-28.json
  locator: Evidence locators and earlier claims
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The inventory accounts for fourteen earlier edges, both organism examples
    and both evidence entries. It records which citations were rechecked.
  snapshot_sha256: a73fa396adc0496a5cf60482da80665c7b073a23ee945fda1dc9cb8dc41dcd4a
- evidence_id: render
  kind: record_content
  reference: pages/traits/environment/euryhaline.html
  locator: Rendered evidence and graph data
  accessed_at: '2026-12-28T01:48:05Z'
  support: supports
  summary: The page contains the two graphs with eleven edges, the reference protein
    and both discussion questions.
  snapshot_sha256: 61fe8f3def546563598d7bebf0629a5b09f7c880384ca81a2ac4408bde88e8e0
assessments:
- assessment_id: definition
  area: identity
  topic: What does euryhaline describe?
  outcome: supported
  summary: The record concerns tolerance over a wide range of salinities. The comparisons
    support that meaning without assigning a common numerical boundary.
  target_ids:
  - METPO:1000627
  evidence_ids:
  - record
  - breadth
  - chromohalobacter
- assessment_id: examples
  area: grounding
  topic: Which organisms have direct observations of growth?
  outcome: supported
  summary: The NCBI names agree with the examples. WH5701 has measured growth across
    a salinity series. The H. elongata paper gives specific culture comparisons and
    a wider background interval.
  target_ids:
  - METPO:1000627
  evidence_ids:
  - series
  - halomonas
  - taxa
- assessment_id: endpoints
  area: quantity
  topic: Where did the cyanobacterium grow?
  outcome: supported
  summary: Both WH5701 curves show positive growth at all seven tested salinities.
    The means at 50 PSU remain above zero. This point does not locate the maximum
    tolerated salinity.
  target_ids:
  - METPO:1000627
  evidence_ids:
  - series
  - plot
- assessment_id: labels
  area: evidence
  topic: Does the temperature discrepancy affect the classification?
  outcome: supported
  summary: Both curves span the same salinities. The record leaves the conflicting
    temperature labels open. The breadth inference is stable under either assignment.
  target_ids:
  - METPO:1000627
  evidence_ids:
  - series
  - plot
- assessment_id: preference
  area: graph
  topic: What does an optimum contribute to the comparison?
  outcome: supported
  summary: A moderate halophile can grow across a wide interval. The separate H. campisalis
    study shows that optima may also vary with the respiratory condition. Each study
    retains its own units.
  target_ids:
  - METPO:1000627
  evidence_ids:
  - halomonas
  - optima
  - record
- assessment_id: reaction
  area: grounding
  topic: Which step belongs to Gpd1?
  outcome: supported
  summary: The enzyme produces glycerol 3-phosphate in the direction of synthesis.
    The pathway yields free glycerol. Q00055 anchors the reference protein while the
    activity and process terms carry separate meanings.
  target_ids:
  - METPO:1000627
  evidence_ids:
  - protein
  - enzyme
  - ontology
  - solute
- assessment_id: spread
  area: graph
  topic: How does Gpd1 affect the range over which the population grows?
  outcome: supported
  summary: The two strains form colonies at low salt. As salt increases the strain
    lacking Gpd1 loses colony formation over a much narrower interval. This supports
    a contribution to the observed breadth of growth in BY4741.
  target_ids:
  - METPO:1000627
  evidence_ids:
  - strain
  - curves
  - previous
- assessment_id: measurement
  area: quantity
  topic: How strongly do the glycerol measurements support the interpretation?
  outcome: supported
  summary: At 0.8 M salt the reported means are 6.44 and 3.32 pmol per cell in the
    parent and the comparison strain. The measurements were made separately from the
    colony counts. They leave the response of individual colony founders open.
  target_ids:
  - METPO:1000627
  evidence_ids:
  - table
  - strain
  - curves
- assessment_id: survival
  area: evidence
  topic: Does recovery following a brief exposure give the same result?
  outcome: supported
  summary: The study distinguishes recovery after brief exposure from growth during
    sustained exposure. The media also differed, so duration alone cannot explain
    the contrast.
  target_ids:
  - METPO:1000627
  evidence_ids:
  - strain
  - previous
- assessment_id: scope
  area: provenance
  topic: How did the review handle the original graph?
  outcome: supported
  summary: General osmotic responses were replaced by observations directly relevant
    to growth breadth. A mechanism proposed for one taxon cannot be assumed for the
    others. The earlier references remain identifiable in the source inventory.
  target_ids:
  - METPO:1000627
  evidence_ids:
  - background
  - trace
  - ectoine
- assessment_id: display
  area: evidence
  topic: Is the distinction between the two graphs preserved on the page?
  outcome: supported
  summary: The rendered graph data and evidence agree with the record. The temperature
    and glycerol questions point to the corresponding graphs.
  target_ids:
  - METPO:1000627
  evidence_ids:
  - record
  - render
findings: []
actions: []
links:
- research/euryhaline-breadth-sources-2026-12-28.json
- research/euryhaline-breadth-research-2026-12-28.md
- history/records/euryhaline/2026-12-28T014048Z-codex-719ae7.yaml
- data/traits/environment/halotolerant.yaml
- research/halotolerant-yeast-sources-2026-12-26.json
- research/traits/environment/euryhaline-deep-research-falcon.md
- reviews/structured/20261226T225337Z-yeast-growth-in-salt/review.yaml
- research/halotolerant-yeast-research-2026-12-26.md
- research/halophily_preference-causal-sources-2026-12-20.json
limitations:
- The author reviewed the committed changes using locally archived sources. Independent
  review remains open.
- Figure 1b and its caption disagree about temperature. Neither WH5701 series establishes
  an absolute salinity limit.
- The yeast study concerns colony formation. The interpretation in terms of salinity
  breadth does not assign BY4741 a formal euryhaline classification or establish the
  same mechanism in bacteria.
- The protein entry represents S288c. Glycerol measurements and colony counts came
  from separate cultures.
- The offline product check skipped 122 entries without adapters. The taxonomy comparison
  retains 88 label differences elsewhere. Two priority tests fail on both revisions.
tags:
- microbiology
- salinity
- glycerol
```
