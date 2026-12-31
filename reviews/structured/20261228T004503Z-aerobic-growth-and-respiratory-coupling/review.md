# Aerobic growth and respiratory energy conservation in E. coli

- Review: 20261228T004503Z-aerobic-growth-and-respiratory-coupling
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T00:35:04Z
- Finished UTC: 2026-12-28T00:45:03Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

E. coli can grow by aerobic respiration while retaining the ability to grow without oxygen. Separate observations link oxygen reduction and membrane proton movement to ATP synthesis. The succinate comparison supports a contribution to growth. The ATP shares on glucose and xylose depend on the assumed coupling yield.

## Scope And Provenance

Review both examples and graphs, all earlier edges, the quantitative comparisons, the protein reference and both discussion questions.

Selection: The earlier graph combined broad respiratory claims and oxidant defenses. Paired measurements and separate membrane experiments allow a more precise account of aerobic growth.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 612dc0cfd050e39505365bbd0feb4481eb63d0c6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000602 | data/traits/environment/aerobic.yaml | maintained | aerobic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000602 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000602 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000602 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000602 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000602 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000602 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000602 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000602 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000602 | The UniProt audit reported no findings for 650 uses. |
| ground nodes | passed | True | METPO:1000602 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000602 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000602 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000602 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000602 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000602 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000602 | The discussion index gained two open questions linked to the two graphs. |
| validate history | passed | True | METPO:1000602 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000602 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000602 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000602 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000602 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000602 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000602 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000602 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000602 | All 984 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000602 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | METPO:1000602 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | METPO:1000602 | Both parses verified 22 excerpts in 13 text blocks from ten publications and chapter records. Reviewed two tables, seven groups of additional checks and eleven prior edges. |
| rendered | passed | True | METPO:1000602 | The generated page contains the thirteen nodes, eleven edges, two cited taxa and one protein example. The check covered the HTML, embedded graph data and evidence text. It did not exercise browser interactions. |
| taxonomy | passed | True | METPO:1000602 | All 984 examples resolved. The 88 earlier label differences elsewhere are unchanged. The AtpD entry identifies K-12 within the species used for the E. coli growth example. The coverage report correctly counts zero exact matches. |
| qc | passed | True | METPO:1000602 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000602 | All 148 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000602 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000602 | Only the node count changed for aerobic. Its action remains CURATE_ROOT. Both versions produce the same rendered dashboard and the same 20 pH and salinity recommendations. The same two assertions fail in both versions. |

## Scientific And Domain Assessments

### Does every aerobic organism require oxygen?

identity: supported. Targets: METPO:1000602.

The record describes the capacity to grow in oxygen. The chapter imposes an additional restriction. The E. coli review and growth measurements directly support the broader reading.

### What distinguishes the two examples?

grounding: supported. Targets: METPO:1000602.

Micrococcus luteus illustrates oxygen dependence. E. coli grew with and without oxygen. The previous absolute requirement assigned to another species was set aside because its cited paper was not reverified. This decision makes no inference against aerobic growth in that species.

### How strong is the growth comparison?

quantity: supported. Targets: METPO:1000602.

Dividing the published aerobic rates by the anaerobic rates gives about 2.12 on glucose and 3.85 on xylose. These descriptive ratios come from the point estimates. The Methods report a difference in pH control between conditions. The numerical contrasts cannot identify the oxidase in use.

### Are the respiratory ATP shares direct measurements?

quantity: supported. Targets: METPO:1000602.

The calculation uses an assumed coupling yield. Both sets of assumptions give a majority contribution, but their exact estimates differ by seven percentage points on each sugar. Both calculations draw on the same comparison.

### Does oxygen consumption determine membrane potential?

quantity: supported. Targets: METPO:1000602.

The strains showed different electrical responses despite similar oxygen consumption. A voltage measurement describes one part of the electrochemical gradient. Neither quantity gives a direct measure of ATP production or population growth.

### What links oxygen to the membrane gradient?

graph: supported. Targets: METPO:1000602.

The terminal oxidase uses oxygen as an electron acceptor. The reconstructed chain and inverted membranes link quinol oxidation to proton movement. Water follows from the assigned reaction. The ATP assay did not independently quantify water or oxygen consumption.

### What supports a contribution of the gradient to ATP synthesis?

graph: supported. Targets: METPO:1000602.

In the inverted membranes, interference with the oxidase or the proton gradient reduced synthesis. The liposome study detected ATP in a second reconstituted system. The reaction assignments apply to the respective preparations.

### What does the AtpD example identify?

grounding: supported. Targets: METPO:1000602.

The reviewed K-12 beta subunit participates in the catalytic interface. The active enzyme contains additional subunits. The record preserves the archived taxon, entry versions and locus names, with no implied sequence identity to the modified preparations.

### Which observation connects ATP production to growth?

graph: supported. Targets: METPO:1000602.

The succinate study explicitly reports inhibition of aerobic growth. The dark ATP comparison is separate from the illustrated light-driven experiment. The sugar study estimates a respiratory contribution but cannot assign every ATP molecule to bo3.

### What happened to the earlier respiratory and oxidative stress claims?

provenance: supported. Targets: METPO:1000602.

The earlier graph grouped respiratory substrates, energy conservation and oxidant control. Seven edges lacked excerpts and one quotation joined separated phrases. The replacement retains a specific respiratory route. A discussion question distinguishes oxygen stress from an absolute oxygen requirement.

### Do the displayed claims retain the limits of the measurements?

evidence: supported. Targets: METPO:1000602.

The page separates cell growth, changes in membrane potential, ATP assays and estimates of ATP production. It preserves the distinction between a broad phenotype and a particular experimental branch.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/aerobic.yaml; Definition, examples, two graphs and two questions | supports | The growth pattern includes both obligate and facultative organisms. The mechanistic graph addresses one respiratory route in E. coli. |
| previous | reviews/structured/20261212T054350Z-aerobic-respiration-and-oxidase-boundaries/review.yaml; Respiratory membrane preparations, protein identity and reaction assignments | supports | The aerobic respiration review distinguishes the two experimental systems, the ATP assay and the identities of the protein components. It explains why the K-12 beta chain is a component example. |
| background | research/traits/environment/aerobic-deep-research-falcon.md; Earlier synthesis of the oxygen growth phenotype | supports | The earlier report distinguishes tolerance and detoxification from respiratory use of molecular oxygen. The present comparison addresses the contribution of ATP synthesis to growth. |
| chapter | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=21413255&amp;retmode=xml; Indexed chapter abstract, PMID 21413255 | supports | The source describes organisms that require oxygen for respiratory growth and says that they cannot grow without oxygen. The previous excerpt omitted that restriction. |
| alternatives | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=7747938&amp;retmode=xml; Indexed review abstract, PMID 7747938 | supports | The review describes aerobic respiratory growth in E. coli alongside the ability to respire other acceptors or ferment without oxygen. |
| obligate | https://pmc.ncbi.nlm.nih.gov/articles/PMC2812450/; Introduction, PMID 19948807 | supports | Young and colleagues describe Micrococcus luteus as an obligate aerobe. This is a species description in a genome paper. The paper supplies no paired growth rates for the comparison here. |
| rates | https://pmc.ncbi.nlm.nih.gov/articles/PMC5845445/; Methods and Results, Table 1, growth and biomass yield rows | supports | The authors name E. coli BW21135. With oxygen, glucose and xylose supported respective rates of 0.70 and 0.50 per hour. Without oxygen these were 0.33 and 0.13 per hour. The study also reports higher aerobic biomass yields on both sugars. |
| estimate | https://pmc.ncbi.nlm.nih.gov/articles/PMC5845445/; Results, NADH balance and ATP production estimates | supports | Oxygen consumption was estimated from fluxes. The respiratory contribution to ATP production changed from 68% and 70% for glucose and xylose at a P/O ratio of 2.0 to 61% and 63% at a ratio of 1.5. |
| voltage | https://pmc.ncbi.nlm.nih.gov/articles/PMC1858650/; Table 1, strain rows, footnotes and Discussion | supports | With Tsr and NDH-2 in common, BT3401 and BT3403 differed in terminal oxidase. The reported changes in membrane potential were −23.2 and −42.9 mV. The H⁺ per electron ratios were 1.46 and 2.33. The authors report similar respiration rates across the comparison. |
| growth | https://pmc.ncbi.nlm.nih.gov/articles/PMC1838496/; Results, comparison with dark respiration and rationale for inhibitor use | supports | The text reports inhibition of aerobic growth on succinate under conditions affecting proton coupling or ATP synthase. The ATP gain in the dark is reported without a displayed comparison. Figure 3 addresses light-driven ATP production. |
| terminal | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=38279276&amp;retmode=xml; Indexed abstract, PMID 38279276 | supports | The authors describe oxygen reduction to water and oxygen consumption in E. coli strains with different quinol oxidases. The general reaction and the comparison of respiratory branches are the relevant claims. |
| inverted | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6395684/fullTextXML; Results and Figure 3 caption, inverted membranes | supports | The preparation produced ATP after activation of the quinol oxidase. Oxidase inhibition blocked synthesis. The authors report less than 10% synthesis with the proton ionophore. The assay measures ATP through luminescence. |
| liposomes | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11669383/fullTextXML; Figure 1 caption and description of the reconstituted enzymes | supports | Quinol oxidation accompanies translocation of protons across the liposome membrane. The authors detected ATP synthesis after addition of succinate to the system with fumarate reductase, bo3 oxidase, ubiquinone Q8 and ATP synthase. |
| site | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5214741/fullTextXML; F1 motor description and Results on the modified enzyme | supports | The F1 motor has three alpha–beta pairs. The catalytic site lies at their interface. The authors used an altered complex carrying a tagged beta chain. Their report of hydrolysis-driven pumping serves a different purpose from a synthesis measurement. |
| beta | https://rest.uniprot.org/uniprotkb/P0ABB4.json; Reviewed P0ABB4, entry 157, sequence 2 | supports | The native 460-residue beta chain has the gene symbol atpD, ordered loci b3732 and JW3710 and proteome UP000000625. It represents one component of the complex. |
| taxon | https://rest.uniprot.org/taxonomy/83333.json; K-12 taxonomy, lineage | supports | Taxon 83333 is the K-12 reference within E. coli, taxon 562. The growth observations are recorded at species level. |
| species | https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms?obo_id=NCBITaxon%3A562; NCBITaxon:562, scientific label | supports | The taxon label is Escherichia coli. Using a species record avoids resolving the strain spelling by assumption. |
| activity | https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009486; GO:0009486, terminal oxidase activity | supports | The equation pairs oxidation of ubiquinol with reduction of molecular oxygen to water. |
| assembly | https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259; GO:0045259, proton-transporting ATP synthase complex | supports | The term describes the complete enzyme with a membrane sector and an ATP-forming sector. |
| processes | GO; GO:0009060, GO:0008283 and GO:0015986 | supports | The local ontology distinguishes aerobic respiration, cell population proliferation and ATP synthesis driven by a proton motive force. |
| chemistry | ChEBI; CHEBI:15379 and CHEBI:30616 | supports | Molecular oxygen and ATP are the input and product of different steps. ATP is represented by a defined reference ion. |
| relations | RO; RO:0002233, RO:0002234, RO:0002327 and RO:0002326 | supports | The predicates distinguish chemical input, product, catalytic function and a contribution to population growth. |
| trace | research/aerobic-growth-coupling-sources-2026-12-28.json; Source inventory, prior edges and table rows | supports | The inventory accounts for all eleven earlier edges, both prior citations and both examples. It records seven missing quotations and the replacement of one noncontiguous excerpt. |
| render | pages/traits/environment/aerobic.html; Rendered graph data and evidence | supports | The page separates classification from the representative respiratory pathway. Readers can inspect the growth measurements and the assumptions behind the ATP fractions. |

## Limits And Additional Notes

- This is a self-review of archived evidence. The general classification, the review of E. coli metabolism and the separate comparison of oxidases were checked at abstract level. The remaining article checks used relevant text, tables and captions. No plot values were digitized.
- The study on succinate reports growth inhibition qualitatively. The ATP measurements on isolated membranes do not establish the contribution of a single oxidase in the sugar cultures.
- The species-level growth record and K-12 component entry have different taxon identifiers. The growth study spells its strain BW21135. The earlier edge references were not all available for rechecking.
- The local product validator skipped 122 entries without adapters. Two optional priority assertions also failed on the previous revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T004503Z-aerobic-growth-and-respiratory-coupling
kind: record
repository: CultureBotAI/TraitMech
title: Aerobic growth and respiratory energy conservation in E. coli
started_at: '2026-12-28T00:35:04Z'
finished_at: '2026-12-28T00:45:03Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator checked the archived articles, compared table entries
    and reaction assignments, verified the protein reference and inspected the committed
    record and rendered graph data.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: E. coli can grow by aerobic respiration while retaining the ability to grow
  without oxygen. Separate observations link oxygen reduction and membrane proton
  movement to ATP synthesis. The succinate comparison supports a contribution to growth.
  The ATP shares on glucose and xylose depend on the assumed coupling yield.
scope:
  description: Review both examples and graphs, all earlier edges, the quantitative
    comparisons, the protein reference and both discussion questions.
  selection: The earlier graph combined broad respiratory claims and oxidant defenses.
    Paired measurements and separate membrane experiments allow a more precise account
    of aerobic growth.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000602
source:
  git_revision: 612dc0cfd050e39505365bbd0feb4481eb63d0c6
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
    sha256: cbc88491c4c2284e9549158a41777120fe5ab464c9a3b90b6af8112ac117aea7
    role: context
  - path: app/dashboard/priority.json
    sha256: 9bd83943ef63cc5f33784b88bfafd1a481c45fb0b90b5a50c7ca7d41678277cf
    role: context
  - path: app/discussions/data.js
    sha256: e4b1f2b3d45be60a50330b9183c4dcc9b166eb3533168e66d769f96f7ba790f6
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
  - path: dashboard/coverage.png
    sha256: 12e0dcd6ee21ad9e49b9ace793d13bd6973e52da1f76dd38aa0d936727cab4b9
    role: context
  - path: dashboard/index.html
    sha256: 7855af3fe04fd27937abdd31ec16922d5a441ebb0f9f94c0725737a98e6f04b9
    role: context
  - path: data/traits/environment/aerobic.yaml
    sha256: 00279ea85a7e6fe74ddfe282790a062ea237d07ce6ecb3b7953b6515945094e5
    role: target
  - path: data/traits/environment/aerotolerant.yaml
    sha256: 4ae40096583868e5ab9b31f8aec3a81a09938faf24391f57a6a34b32b2efb3a8
    role: context
  - path: data/traits/environment/anaerobic.yaml
    sha256: 8162b61d5a28127006ccacdc34c59328eb9e621a101024a9c0b89f577992630e
    role: context
  - path: data/traits/environment/facultative_oxygen_preference.yaml
    sha256: 146151a10541d48d38410435c282cd022bbafa9630e1f004771c6b85c18c3e6f
    role: context
  - path: data/traits/environment/facultatively_aerobic.yaml
    sha256: 8cbdf86a001a282796f1a651e19f5408020bb44104409b1b69920cd7f87ac2cb
    role: context
  - path: data/traits/environment/facultatively_anaerobic.yaml
    sha256: 0b7a45e6d152fd3776cf5738d35a754a68831375dd76c4345d3b64c132382c02
    role: context
  - path: data/traits/environment/obligately_aerobic.yaml
    sha256: fb0a50f675b9eb7bc7cec7229ec38af195351917d6cb62b3e5c6c751c1924289
    role: context
  - path: data/traits/environment/oxygen_preference.yaml
    sha256: 16829173ea947f2fef083f673c51519aad962d6812fcd54826ea86f055c5a40b
    role: context
  - path: data/traits/metabolism/aerobic_respiration.yaml
    sha256: 84d448d338b597862d7cd0ec77e3c68bc3ceca8874e6fdd284920adac75e8fbc
    role: context
  - path: data/traits/metabolism/anaerobic_respiration.yaml
    sha256: 3c97929df4d9214ae89022e50bd7e7b3f8058c9bbce9994fa3ee42277e1e9dbb
    role: context
  - path: data/traits/metabolism/oxidative_phosphorylation.yaml
    sha256: 81267143aad41dc914ea1e220854edc4bb4769a4ec1148fbfadcba7e23bdd25c
    role: context
  - path: data/traits/metabolism/proteorhodopsin_phototrophy.yaml
    sha256: 1685341ab41ad76de53e3e43a2b9a54abe0835a2e50a44c459ba23ede660afd3
    role: context
  - path: data/traits/metabolism/respiration.yaml
    sha256: 469280df07d5148581ed1d62bb53bdea2479ce62713f642d0a8c794d576c5d4b
    role: context
  - path: data/traits/physiology/aerotaxis.yaml
    sha256: 7e8f80f993d3c3d5d1e17d1b0c119c0f3bdfca9e193993dc3d42c25632003a30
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
  - path: history/records/aerobic/2026-12-28T003807Z-codex-758f63.yaml
    sha256: 5e3a3a316f51e6c74e388c8ead8d0a59a2d8e84f4abbba5c6abbc077f7ea3947
    role: context
  - path: history/records/aerobic_respiration/2026-08-26T102559Z-codex-25662c6.yaml
    sha256: dfe2fddb2de58c702ff1098ae5d99fcc4df193156cd7f0a128685d55756af945
    role: context
  - path: history/records/aerobic_respiration/2026-12-12T051426Z-codex-ad7211.yaml
    sha256: 14c895f053c495f760f4d1f3faf52a5b1e122f6db199d110e8090d1fb649e3fb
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
    sha256: 33dd72a561582ce04a78b759daf27cb31f4668a64e724ca8d6fe57f8f21acdbb
    role: context
  - path: pages/category/ecology.html
    sha256: 3caf9bd7a2bfc6d529a85c2533424a8d46b3c2f3e565bbdc269d51b57bd22b44
    role: context
  - path: pages/category/environment.html
    sha256: 8d255d23204f9f4984b0975f034e9a304f674cd53ec75d5afbf7f81463dcba65
    role: context
  - path: pages/category/genomics.html
    sha256: 05c78dbc3a4c6f9bd8a2424ea4cd54e9e38f7bdcb827a617e7f182e3bbc02799
    role: context
  - path: pages/category/metabolism.html
    sha256: 4f62b675cfacc391e4150af4639e485be22973771b59a428e8b8d207c2076171
    role: context
  - path: pages/category/morphology.html
    sha256: 9a5215d4093edbec6a8965028a8997931d9c616ff8dcabed1b3b2e329f5d4692
    role: context
  - path: pages/category/observation.html
    sha256: 353697d424128a4fc5bb18acccd6cafd8a31b1390dab98eae039a0b73efe0800
    role: context
  - path: pages/category/other.html
    sha256: edf57c0e3ba002f681dccc67bd3096d5b9a21570aed9036a4497c87ac50836ad
    role: context
  - path: pages/category/physiology.html
    sha256: c13a1158743e702d4659ce65f8eb747aac9d66b171e1704439108c0583f78737
    role: context
  - path: pages/category/quantitative_property.html
    sha256: a275e900a730382e194590409169212e27143f2e31f88acbd5606653741519e3
    role: context
  - path: pages/category/upper.html
    sha256: 8d833c724cb5187144af5fb45da756840b3c5a2ea53413335ac991cf32476b7d
    role: context
  - path: pages/data/traits.json
    sha256: 95fb08c6443213f3bf36055a9175d47bbe9b52456386fc583de569abb03f5aaa
    role: context
  - path: pages/graph.html
    sha256: b7cbf44e7128314774bf63d0d4e7156284cddf17c51d4018fb6fcf01dc2bee68
    role: context
  - path: pages/index.html
    sha256: e7da9f2cc747942f427fc26569551c486160194dfae5a6745c3ab14df7fc406a
    role: context
  - path: pages/map.html
    sha256: de11cab3160307a12a1d4ae8d738f602858055b4a8ec7ef269803a1ad8396faf
    role: context
  - path: pages/sequence-map.html
    sha256: 2b82071afc835c7bb4918f5ccf165b0c03018a76fad2d99fc1e7e339b820dc22
    role: context
  - path: pages/traits/environment/aerobic.html
    sha256: 185de03e24aa8c6eedb14b83bce9fe12853264e18fcf4fd334b1acb69865117f
    role: context
  - path: pages/traits/metabolism/aerobic_respiration.html
    sha256: ccc97e6b7b840643866e92de100bdc35a4d4699e6f9ce163eadceccd72651054
    role: context
  - path: pages/umap.html
    sha256: b6a0524735bf38a61ce49c8d14ea6042df30704f822cf4b9e0ef494139bfc690
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 9a79dae7c493831b5b74ef326ad03d9287f3155b29e3d08df082dcd0cae805be
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 6a67facac24a8379d584c842a86131169d04eb7d42a391be284ac763466b00db
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 8e085212581b2c9d6fd8dce854ca5a685b7e67d738495ee34e38df283ee538b1
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: e0788112635c9a3e017ba18e1919cefbe4e6aad12e05b53fcb58435bd1b94c1a
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: a2acc67bbe022530c88e7f4c169e3040b5c7596493012cab662a44774458bb59
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 6e4cb01f992ee184939d70e8fce66b82a7ffc7ce21b1c4c4bded25d1cdc95220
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
    sha256: 973f720bcec691762ede4a1a0613fa3602abe77fbfc4d34166fc1dea6115c4ce
    role: context
  - path: research/aerobic-causal-research-2026-12-12.md
    sha256: 7ef6f94e17466d456dc3f0a29980b9fe2d6a7617eeb1971284b56453e04d89e2
    role: context
  - path: research/aerobic-causal-sources-2026-12-12.json
    sha256: 700a2750e6a2be31cd994f9d7327e441a45008259e2dd66d0b4e4dabf9b1855f
    role: context
  - path: research/aerobic-growth-coupling-research-2026-12-28.md
    sha256: f4e7dc46c73f3e480dc9f297e65dac80c9f133f763080a54f27ab8a6d86f5a8e
    role: context
  - path: research/aerobic-growth-coupling-sources-2026-12-28.json
    sha256: b8782832a17bd2a088cb490c387272f83ef40a69a748049038013977b07c951b
    role: context
  - path: research/aerotaxis-causal-curation-2026-12-10.md
    sha256: 9a3f464c08a96c865d133bca8b5adbcd6f3ff57d4d8c037540a3ec1b7d40bc0d
    role: context
  - path: research/aerotaxis-causal-sources-2026-12-10.json
    sha256: c985b7ca45d763bf07ed73e2350c713aa1bac441fdbdd67c4b07db2804a1555d
    role: context
  - path: research/chemotrophic-causal-research-2026-12-17.md
    sha256: 2fb7803ab69b0cd4d3cde0c4c8d3dd77e4495cfe554786efe36b8c1bd7f2a236
    role: context
  - path: research/chemotrophic-causal-sources-2026-12-17.json
    sha256: 1d81bb2f46d14a11e4cc65c6c3e9041dc05b197e757099df24d2ec7c5efba6fe
    role: context
  - path: research/facultatively_anaerobic-acetate-research-2026-12-28.md
    sha256: 5a51eccd1f0046604d8d29bb56c79042e8c4bf7f9e1d4a099f10ed2b0c842649
    role: context
  - path: research/facultatively_anaerobic-acetate-sources-2026-12-28.json
    sha256: a9992d902cd15fd9bd327bde76ee5a5e55e022e34f4aba017aa487d078dc9e6a
    role: context
  - path: research/proteorhodopsin-phototrophy-causal-research-2026-12-12.md
    sha256: 19fd73e9f7e7d5c2559ebf673112302de56b4ae765efd40d41f22e2052fb4f8b
    role: context
  - path: research/proteorhodopsin-phototrophy-causal-sources-2026-12-12.json
    sha256: 1b21f60e8912ac87621283d7b54c77da8532db725b170729ca052460b35ae0e0
    role: context
  - path: research/traits/environment/aerobic-deep-research-falcon.md
    sha256: 21a412b2e75d51fa1fd36e2ca20c2358bf95232bf8431c10ff22185f8ffbbfbc
    role: context
  - path: reviews/structured/20261210T120413Z-aerotaxis-causal-graph/review.md
    sha256: 76b52fd870313945b81f41cd68ca7ccf42f15fcf98dd6c4f4a2ec819dc4511b0
    role: context
  - path: reviews/structured/20261210T120413Z-aerotaxis-causal-graph/review.yaml
    sha256: 4864827ad7b540d015c6a0c16087acbe8d86f6fbadc98935ad3145f0fa8c2608
    role: context
  - path: reviews/structured/20261212T054350Z-aerobic-respiration-and-oxidase-boundaries/review.md
    sha256: 3f40f8294a07726f9d8b92899c9fe04a19f6d372c951b23da41244dc282b30a7
    role: context
  - path: reviews/structured/20261212T054350Z-aerobic-respiration-and-oxidase-boundaries/review.yaml
    sha256: 5bbde49e621e331dee867d34d0f5aec71ef5405cda18ae008a5d576dafe80102
    role: context
  - path: reviews/structured/20261212T143520Z-proteorhodopsin-energy-transduction/review.md
    sha256: 16da4acb6459bbf71b7fc391e597e8a7f9392b3217d2d31a9cbe26eabfb463b3
    role: context
  - path: reviews/structured/20261212T143520Z-proteorhodopsin-energy-transduction/review.yaml
    sha256: a94f78d950206d3824b6194529e053eb277a1797df7bf6b028a45685e32d4b6c
    role: context
  - path: reviews/structured/20261228T002958Z-facultative-growth-and-acetate-metabolism/review.md
    sha256: de630de3803215b09a00694660becd87496d76ede0d5e970df273807e121d6aa
    role: context
  - path: reviews/structured/20261228T002958Z-facultative-growth-and-acetate-metabolism/review.yaml
    sha256: 166e294988db8a6da43eb41248be3ca590549e2f2fe2bc4dde942b44db214025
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
  target_id: METPO:1000602
  path: data/traits/environment/aerobic.yaml
  label: aerobic
  ownership_note: Distinguish growth in oxygen from obligate dependence on it. Review
    the evidence for respiratory coupling in E. coli, separating measured growth,
    oxygen consumption, membrane energetics and ATP synthesis.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 650 uses.
  target_ids:
  - METPO:1000602
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions linked to the two graphs.
  target_ids:
  - METPO:1000602
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000602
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
  - METPO:1000602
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
  - METPO:1000602
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000602
  command: just validate data/traits/environment/aerobic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000602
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
  - METPO:1000602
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
  - METPO:1000602
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000602
  command: just validate-strict data/traits/environment/aerobic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 984 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000602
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
  - METPO:1000602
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
  - METPO:1000602
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Both parses verified 22 excerpts in 13 text blocks from ten publications
    and chapter records. Reviewed two tables, seven groups of additional checks and
    eleven prior edges.
  target_ids:
  - METPO:1000602
  command: Read archived XML and HTML with two parsers and compare numeric tables
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page contains the thirteen nodes, eleven edges, two cited
    taxa and one protein example. The check covered the HTML, embedded graph data
    and evidence text. It did not exercise browser interactions.
  target_ids:
  - METPO:1000602
  command: Compare both rendered graphs and the discussion data with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 984 examples resolved. The 88 earlier label differences elsewhere are
    unchanged. The AtpD entry identifies K-12 within the species used for the E. coli
    growth example. The coverage report correctly counts zero exact matches.
  target_ids:
  - METPO:1000602
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000602
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 148 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000602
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
  - METPO:1000602
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the node count changed for aerobic. Its action remains CURATE_ROOT.
    Both versions produce the same rendered dashboard and the same 20 pH and salinity
    recommendations. The same two assertions fail in both versions.
  target_ids:
  - METPO:1000602
  command: Compare both priority dashboards and rerun the two failed assertions with
    both versions of the corpus
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/aerobic.yaml
  locator: Definition, examples, two graphs and two questions
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The growth pattern includes both obligate and facultative organisms. The
    mechanistic graph addresses one respiratory route in E. coli.
  snapshot_sha256: 00279ea85a7e6fe74ddfe282790a062ea237d07ce6ecb3b7953b6515945094e5
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261212T054350Z-aerobic-respiration-and-oxidase-boundaries/review.yaml
  locator: Respiratory membrane preparations, protein identity and reaction assignments
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The aerobic respiration review distinguishes the two experimental systems,
    the ATP assay and the identities of the protein components. It explains why the
    K-12 beta chain is a component example.
  snapshot_sha256: 5bbde49e621e331dee867d34d0f5aec71ef5405cda18ae008a5d576dafe80102
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/aerobic-deep-research-falcon.md
  locator: Earlier synthesis of the oxygen growth phenotype
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The earlier report distinguishes tolerance and detoxification from respiratory
    use of molecular oxygen. The present comparison addresses the contribution of
    ATP synthesis to growth.
  snapshot_sha256: 21a412b2e75d51fa1fd36e2ca20c2358bf95232bf8431c10ff22185f8ffbbfbc
- evidence_id: chapter
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=21413255&retmode=xml
  locator: Indexed chapter abstract, PMID 21413255
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The source describes organisms that require oxygen for respiratory growth
    and says that they cannot grow without oxygen. The previous excerpt omitted that
    restriction.
  snapshot_sha256: 00b0f4c6f8a1ddb41520e4bbd2400565f94c021ad934b2a1455e04edb26b9ad6
- evidence_id: alternatives
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7747938&retmode=xml
  locator: Indexed review abstract, PMID 7747938
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The review describes aerobic respiratory growth in E. coli alongside the
    ability to respire other acceptors or ferment without oxygen.
  snapshot_sha256: 1a9e824a9f5ea4e7cce26c3a31913bfee023671b44f0fd18d1dd1dd67e2a03a9
- evidence_id: obligate
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2812450/
  locator: Introduction, PMID 19948807
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: Young and colleagues describe Micrococcus luteus as an obligate aerobe.
    This is a species description in a genome paper. The paper supplies no paired
    growth rates for the comparison here.
  snapshot_sha256: 6b17ab2f55a97b8ee84741b392f0651ee81a2e3338033f0387dc291373746d20
- evidence_id: rates
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5845445/
  locator: Methods and Results, Table 1, growth and biomass yield rows
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The authors name E. coli BW21135. With oxygen, glucose and xylose supported
    respective rates of 0.70 and 0.50 per hour. Without oxygen these were 0.33 and
    0.13 per hour. The study also reports higher aerobic biomass yields on both sugars.
  snapshot_sha256: 4734a6e2184c52ea17aadc719529c0f51b40e952d664387464afe85369a76f6b
- evidence_id: estimate
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5845445/
  locator: Results, NADH balance and ATP production estimates
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: Oxygen consumption was estimated from fluxes. The respiratory contribution
    to ATP production changed from 68% and 70% for glucose and xylose at a P/O ratio
    of 2.0 to 61% and 63% at a ratio of 1.5.
  snapshot_sha256: 4734a6e2184c52ea17aadc719529c0f51b40e952d664387464afe85369a76f6b
- evidence_id: voltage
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC1858650/
  locator: Table 1, strain rows, footnotes and Discussion
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: With Tsr and NDH-2 in common, BT3401 and BT3403 differed in terminal oxidase.
    The reported changes in membrane potential were −23.2 and −42.9 mV. The H⁺ per
    electron ratios were 1.46 and 2.33. The authors report similar respiration rates
    across the comparison.
  snapshot_sha256: e43372121b0b15854302c8583562c9ebaf74b065eaa2f517fa1172c21f39afee
- evidence_id: growth
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC1838496/
  locator: Results, comparison with dark respiration and rationale for inhibitor use
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The text reports inhibition of aerobic growth on succinate under conditions
    affecting proton coupling or ATP synthase. The ATP gain in the dark is reported
    without a displayed comparison. Figure 3 addresses light-driven ATP production.
  snapshot_sha256: e26c581d05da0723e4bba65a646758af039265bcdeed4c1ecf4b37677d627523
- evidence_id: terminal
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38279276&retmode=xml
  locator: Indexed abstract, PMID 38279276
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The authors describe oxygen reduction to water and oxygen consumption in
    E. coli strains with different quinol oxidases. The general reaction and the comparison
    of respiratory branches are the relevant claims.
  snapshot_sha256: 2feb53987351c671f5a528cb0e1de89baeda623ab211f815ff2dc58da5810749
- evidence_id: inverted
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6395684/fullTextXML
  locator: Results and Figure 3 caption, inverted membranes
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The preparation produced ATP after activation of the quinol oxidase. Oxidase
    inhibition blocked synthesis. The authors report less than 10% synthesis with
    the proton ionophore. The assay measures ATP through luminescence.
  snapshot_sha256: c0808cd5631e643372b1c596a42ff9e3655fa2b057cb5659d19cf8a12e02189d
- evidence_id: liposomes
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11669383/fullTextXML
  locator: Figure 1 caption and description of the reconstituted enzymes
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: Quinol oxidation accompanies translocation of protons across the liposome
    membrane. The authors detected ATP synthesis after addition of succinate to the
    system with fumarate reductase, bo3 oxidase, ubiquinone Q8 and ATP synthase.
  snapshot_sha256: 111896e7585d0dd9dd312382fd5d6ab73d318e4a032553810d3fa281bd8fe9b2
- evidence_id: site
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5214741/fullTextXML
  locator: F1 motor description and Results on the modified enzyme
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The F1 motor has three alpha–beta pairs. The catalytic site lies at their
    interface. The authors used an altered complex carrying a tagged beta chain. Their
    report of hydrolysis-driven pumping serves a different purpose from a synthesis
    measurement.
  snapshot_sha256: 5c1c3a5446e7f8f3bd083196d5be22aa065a1ae071b62f905236418b019b7540
- evidence_id: beta
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/P0ABB4.json
  locator: Reviewed P0ABB4, entry 157, sequence 2
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The native 460-residue beta chain has the gene symbol atpD, ordered loci
    b3732 and JW3710 and proteome UP000000625. It represents one component of the
    complex.
  snapshot_sha256: 0333aebb104e2735baf022a6b30f4653c47d10030e61a58725a4ac9c9cda47d2
- evidence_id: taxon
  kind: database
  reference: https://rest.uniprot.org/taxonomy/83333.json
  locator: K-12 taxonomy, lineage
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: Taxon 83333 is the K-12 reference within E. coli, taxon 562. The growth
    observations are recorded at species level.
  snapshot_sha256: 83c59ae9694d1874b8a175d7ce7608f77f5688d35adf307a0859dbb20f9e1c17
- evidence_id: species
  kind: database
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms?obo_id=NCBITaxon%3A562
  locator: NCBITaxon:562, scientific label
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The taxon label is Escherichia coli. Using a species record avoids resolving
    the strain spelling by assumption.
  snapshot_sha256: 699883aae0dd861089f0ce0972ddca65ac74ac458833fbca22a5851e11b524cf
- evidence_id: activity
  kind: database
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0009486
  locator: GO:0009486, terminal oxidase activity
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The equation pairs oxidation of ubiquinol with reduction of molecular oxygen
    to water.
  snapshot_sha256: 654baf3389690b779e5ab88893aff5e741fc13488aaf20f85ae2cf68f329f923
- evidence_id: assembly
  kind: database
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0045259
  locator: GO:0045259, proton-transporting ATP synthase complex
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The term describes the complete enzyme with a membrane sector and an ATP-forming
    sector.
  snapshot_sha256: e98a58c789be65326841bc6ab9e481f1167635e602a5446626326b2f4890db80
- evidence_id: processes
  kind: database
  reference: GO
  locator: GO:0009060, GO:0008283 and GO:0015986
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The local ontology distinguishes aerobic respiration, cell population proliferation
    and ATP synthesis driven by a proton motive force.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: chemistry
  kind: database
  reference: ChEBI
  locator: CHEBI:15379 and CHEBI:30616
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: Molecular oxygen and ATP are the input and product of different steps.
    ATP is represented by a defined reference ion.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: relations
  kind: database
  reference: RO
  locator: RO:0002233, RO:0002234, RO:0002327 and RO:0002326
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The predicates distinguish chemical input, product, catalytic function
    and a contribution to population growth.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: trace
  kind: record_content
  reference: research/aerobic-growth-coupling-sources-2026-12-28.json
  locator: Source inventory, prior edges and table rows
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The inventory accounts for all eleven earlier edges, both prior citations
    and both examples. It records seven missing quotations and the replacement of
    one noncontiguous excerpt.
  snapshot_sha256: b8782832a17bd2a088cb490c387272f83ef40a69a748049038013977b07c951b
- evidence_id: render
  kind: record_content
  reference: pages/traits/environment/aerobic.html
  locator: Rendered graph data and evidence
  accessed_at: '2026-12-28T00:45:03Z'
  support: supports
  summary: The page separates classification from the representative respiratory pathway.
    Readers can inspect the growth measurements and the assumptions behind the ATP
    fractions.
  snapshot_sha256: 185de03e24aa8c6eedb14b83bce9fe12853264e18fcf4fd334b1acb69865117f
assessments:
- assessment_id: identity
  area: identity
  topic: Does every aerobic organism require oxygen?
  outcome: supported
  summary: The record describes the capacity to grow in oxygen. The chapter imposes
    an additional restriction. The E. coli review and growth measurements directly
    support the broader reading.
  target_ids:
  - METPO:1000602
  evidence_ids:
  - record
  - chapter
  - alternatives
  - rates
- assessment_id: examples
  area: grounding
  topic: What distinguishes the two examples?
  outcome: supported
  summary: Micrococcus luteus illustrates oxygen dependence. E. coli grew with and
    without oxygen. The previous absolute requirement assigned to another species
    was set aside because its cited paper was not reverified. This decision makes
    no inference against aerobic growth in that species.
  target_ids:
  - METPO:1000602
  evidence_ids:
  - obligate
  - species
  - rates
  - trace
- assessment_id: growth
  area: quantity
  topic: How strong is the growth comparison?
  outcome: supported
  summary: Dividing the published aerobic rates by the anaerobic rates gives about
    2.12 on glucose and 3.85 on xylose. These descriptive ratios come from the point
    estimates. The Methods report a difference in pH control between conditions. The
    numerical contrasts cannot identify the oxidase in use.
  target_ids:
  - METPO:1000602
  evidence_ids:
  - rates
  - trace
- assessment_id: fractions
  area: quantity
  topic: Are the respiratory ATP shares direct measurements?
  outcome: supported
  summary: The calculation uses an assumed coupling yield. Both sets of assumptions
    give a majority contribution, but their exact estimates differ by seven percentage
    points on each sugar. Both calculations draw on the same comparison.
  target_ids:
  - METPO:1000602
  evidence_ids:
  - estimate
  - rates
- assessment_id: gradient
  area: quantity
  topic: Does oxygen consumption determine membrane potential?
  outcome: supported
  summary: The strains showed different electrical responses despite similar oxygen
    consumption. A voltage measurement describes one part of the electrochemical gradient.
    Neither quantity gives a direct measure of ATP production or population growth.
  target_ids:
  - METPO:1000602
  evidence_ids:
  - voltage
  - processes
- assessment_id: input
  area: graph
  topic: What links oxygen to the membrane gradient?
  outcome: supported
  summary: The terminal oxidase uses oxygen as an electron acceptor. The reconstructed
    chain and inverted membranes link quinol oxidation to proton movement. Water follows
    from the assigned reaction. The ATP assay did not independently quantify water
    or oxygen consumption.
  target_ids:
  - METPO:1000602
  evidence_ids:
  - terminal
  - activity
  - chemistry
  - inverted
  - liposomes
- assessment_id: coupling
  area: graph
  topic: What supports a contribution of the gradient to ATP synthesis?
  outcome: supported
  summary: In the inverted membranes, interference with the oxidase or the proton
    gradient reduced synthesis. The liposome study detected ATP in a second reconstituted
    system. The reaction assignments apply to the respective preparations.
  target_ids:
  - METPO:1000602
  evidence_ids:
  - inverted
  - liposomes
  - assembly
  - relations
- assessment_id: component
  area: grounding
  topic: What does the AtpD example identify?
  outcome: supported
  summary: The reviewed K-12 beta subunit participates in the catalytic interface.
    The active enzyme contains additional subunits. The record preserves the archived
    taxon, entry versions and locus names, with no implied sequence identity to the
    modified preparations.
  target_ids:
  - METPO:1000602
  evidence_ids:
  - beta
  - site
  - assembly
  - taxon
  - previous
- assessment_id: link
  area: graph
  topic: Which observation connects ATP production to growth?
  outcome: supported
  summary: The succinate study explicitly reports inhibition of aerobic growth. The
    dark ATP comparison is separate from the illustrated light-driven experiment.
    The sugar study estimates a respiratory contribution but cannot assign every ATP
    molecule to bo3.
  target_ids:
  - METPO:1000602
  evidence_ids:
  - growth
  - rates
  - estimate
  - inverted
- assessment_id: former
  area: provenance
  topic: What happened to the earlier respiratory and oxidative stress claims?
  outcome: supported
  summary: The earlier graph grouped respiratory substrates, energy conservation and
    oxidant control. Seven edges lacked excerpts and one quotation joined separated
    phrases. The replacement retains a specific respiratory route. A discussion question
    distinguishes oxygen stress from an absolute oxygen requirement.
  target_ids:
  - METPO:1000602
  evidence_ids:
  - background
  - trace
  - record
- assessment_id: evidence
  area: evidence
  topic: Do the displayed claims retain the limits of the measurements?
  outcome: supported
  summary: The page separates cell growth, changes in membrane potential, ATP assays
    and estimates of ATP production. It preserves the distinction between a broad
    phenotype and a particular experimental branch.
  target_ids:
  - METPO:1000602
  evidence_ids:
  - render
  - rates
  - voltage
  - estimate
  - growth
  - liposomes
findings: []
actions: []
links:
- research/aerobic-growth-coupling-sources-2026-12-28.json
- research/aerobic-growth-coupling-research-2026-12-28.md
- history/records/aerobic/2026-12-28T003807Z-codex-758f63.yaml
- data/traits/metabolism/aerobic_respiration.yaml
- research/aerobic-causal-sources-2026-12-12.json
- research/traits/environment/aerobic-deep-research-falcon.md
- reviews/structured/20261212T054350Z-aerobic-respiration-and-oxidase-boundaries/review.yaml
- research/aerobic-causal-research-2026-12-12.md
limitations:
- This is a self-review of archived evidence. The general classification, the review
  of E. coli metabolism and the separate comparison of oxidases were checked at abstract
  level. The remaining article checks used relevant text, tables and captions. No
  plot values were digitized.
- The study on succinate reports growth inhibition qualitatively. The ATP measurements
  on isolated membranes do not establish the contribution of a single oxidase in the
  sugar cultures.
- The species-level growth record and K-12 component entry have different taxon identifiers.
  The growth study spells its strain BW21135. The earlier edge references were not
  all available for rechecking.
- The local product validator skipped 122 entries without adapters. Two optional priority
  assertions also failed on the previous revision.
tags:
- microbiology
- aerobic-growth
- respiration
```
