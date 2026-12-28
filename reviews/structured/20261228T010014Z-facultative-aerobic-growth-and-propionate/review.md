# Facultative aerobic growth and propionate use in P. freudenreichii

- Review: 20261228T010014Z-facultative-aerobic-growth-and-propionate
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T00:49:45Z
- Finished UTC: 2026-12-28T01:00:14Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The same strain grew with and without oxygen in each example. In P. freudenreichii, consumption of previously secreted propionate accompanied further growth under limited oxygen. The evidence links the 12S core to propionate formation and leaves the direction of the cycle during propionate use open.

## Scope And Provenance

Review both examples and graphs, all earlier edges, the quantitative comparisons, the protein reference and both discussion questions.

Selection: The original graph split regulation, electron acceptors and growth into three components. Matched measurements provide a way to assess the phenotype and one metabolic mechanism separately.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 6d3e1a73283e358f792109157d9200ba057ff3d7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000608 | data/traits/environment/facultatively_aerobic.yaml | maintained | facultatively aerobic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000608 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000608 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000608 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000608 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000608 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000608 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000608 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000608 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000608 | The UniProt audit reported no findings for 651 uses. |
| ground nodes | passed | True | METPO:1000608 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000608 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000608 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000608 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000608 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000608 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000608 | The discussion index gained two open questions about carbon flow and oxygen uptake. |
| validate history | passed | True | METPO:1000608 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000608 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000608 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000608 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000608 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000608 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000608 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000608 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000608 | All 985 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000608 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | METPO:1000608 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | METPO:1000608 | Both parses verified 25 excerpts in 15 text blocks from five publications. The table check verified the four phase-specific rows. The inventory covers all ten earlier edges. |
| rendered | passed | True | METPO:1000608 | The generated page contains the sixteen nodes, sixteen edges, two cited taxa and one protein example. The check covered the HTML, embedded graph data and evidence text. It did not exercise browser interactions. |
| taxonomy | passed | True | METPO:1000608 | All 985 examples resolved. The 88 existing label differences elsewhere are unchanged. The protein record belongs to a subspecies of the species used for the growth example. The coverage report counts zero exact taxon matches. |
| qc | passed | True | METPO:1000608 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000608 | All 142 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000608 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000608 | Only facultatively aerobic changed from DEEPEN_CAUSAL_GRAPH to ALREADY_DEEP. Both revisions yield the same 20 pH and salinity recommendations and both fail the same assertions. |

## Scientific And Domain Assessments

### What establishes that oxygen is optional?

identity: supported. Targets: METPO:1000608.

Paired doubling times on glucose in the same Anoxybacillus isolate show growth in each condition. The DSM 20271 measurements independently show that a capacity for aerobic growth can coexist with fermentation.

### Why does the first example use a different name from the paper?

grounding: supported. Targets: METPO:1000608.

The original paper links JW/VK-KG4 to DSM 14988. Reclassification of that type strain supports the accepted species label under taxon 265546.

### Which comparison isolates the initial lactate phase?

quantity: supported. Targets: METPO:1000608.

The initial rates were 0.100 and 0.078 per hour. At lactate depletion the corresponding yields were 11.6 and 8.6 grams per mole. The discrepancy between the reported uncertainties does not change the point estimates.

### Why does the later microaerobic yield reach 20.5?

quantity: supported. Targets: METPO:1000608.

This cumulative value includes growth during propionate consumption at 0.008 per hour. The final acetate phase has no reported growth rate. The yield after that phase was 20.3 grams per mole. Assigning the whole gain to initial lactate consumption would overstate the effect.

### Does higher final density imply faster lactate use?

quantity: supported. Targets: METPO:1000608.

The second comparison shows the opposite ordering. In the aerobic cultures both viable counts and optical density were higher at 72 hours, while lactate remained available longer. These ratios describe different endpoints.

### How specific is the protein assignment?

grounding: supported. Targets: METPO:1000608.

The 12S component belongs to the species through the shermanii subspecies. The reviewed sequence and its structure links support the component role. The study of DSM 20271 supplies independent evidence for the transcarboxylase gene cluster. The two taxon IDs differ.

### How does transcarboxylase contribute to fermentation?

graph: supported. Targets: METPO:1000608.

The core loads biotin and the 5S component transfers the carboxyl group to pyruvate. This contributes to the propionate-forming branch. Subsequent CoA transfer is a separate step. The graph assigns propionate production to fermentation as a whole.

### Which direction of the cycle is established?

graph: supported. Targets: METPO:1000608.

The assignment to propionate formation is supported by enzyme chemistry and the growth studies. Similar protein levels across growth phases do not resolve the route by which propionate later disappears. The graph therefore represents a net conversion to acetate.

### What connects respiration to continued growth?

graph: supported. Targets: METPO:1000608.

The decline in propionate and rise in optical density coincided with oxygen consumption. The anaerobic cultures retained the acids. This comparison supports oxygen-dependent use of fermentation products in these cultures. Detection of CydA does not quantify its share of electron flow.

### What happened to the earlier regulatory claims?

provenance: supported. Targets: METPO:1000608.

The earlier literature synthesis described FNR and ArcAB. The terminal acceptor study supports concurrent capacities in Bacteroides. The two named growth comparisons give no direct basis for imposing those regulators or a mutually exclusive switch. The inventory explains the disposition of every earlier edge.

### What can a reader verify on the page?

evidence: supported. Targets: METPO:1000608.

The original isolate and accepted name, the two distinct conditions and the taxonomic scope of the 12S reference are visible. The discussions keep the unresolved carbon route and the unquantified respiratory branch separate.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/facultatively_aerobic.yaml; Definition, two examples, graphs and discussions | supports | The first graph describes growth in Anoxybacillus. The second traces the role of fermentation and subsequent oxidation of an organic acid in Propionibacterium. |
| previous | reviews/structured/20261212T040057Z-propionate-reaction-and-culture-boundaries/review.yaml; Propionate fermentation, enzyme chemistry and culture comparisons | supports | The fermentation review distinguishes the 12S component, complete enzyme and measured culture products. The present record also examines growth when oxygen is available. |
| background | research/traits/environment/facultatively_aerobic-deep-research-falcon.md; Earlier synthesis of respiratory regulation | supports | The earlier report discusses ArcAB, FNR and alternative electron acceptors. The two examples here have direct paired growth observations. Their regulatory mechanisms remain unresolved. |
| isolate | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16142505&amp;retmode=xml; Abstract, glucose use, doubling time and strain deposits | supports | JW/VK-KG4 doubled in 34 minutes with oxygen and 40 minutes without it. The isolate also fermented glucose to lactate. Lactate and acetate persisted as aerobic by-products. |
| name | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=36087143&amp;retmode=xml; Abstract, type strain comparison and reclassification | supports | The study treats A. kamchatkensis DSM 14988 as a later heterotypic synonym of A. ayderensis. The historical and current names refer to the same isolate in this record. |
| phases | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8360058/fullTextXML; Figure 2 and Table 1, lactate phase and the two subsequent phases | supports | Lactate fermentation yielded both propionate and acetate. With limited oxygen, optical density rose from 3.7 to 9.2 during propionate use and then ceased increasing during acetate use. The acids persisted after anaerobic lactate depletion. |
| yields | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8360058/fullTextXML; Results, lactate growth and Table 1 | supports | Mean maximum rates on lactate were 0.100 and 0.078 per hour for the microaerobic and anaerobic comparisons. The text gives ±0.002 for the first mean and the table gives ±0.001. The yields at lactate depletion were 11.6 and 8.6 grams of dry cells per mole of lactate. |
| respiration | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8360058/fullTextXML; Figure 2, oxygen time course, proteome results and conclusions | supports | Oxygen consumption accompanied the use of organic acids. The authors detected CydA in both oxygen conditions. Detection of cycle proteins during propionate consumption was consistent with their proposed reversal of the cycle. |
| growth | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11494915/fullTextXML; Figures 1B and 2, independent paired comparison | supports | At 72 hours the aerobic cultures had 3.2 times the optical density and 1.4 times the viable count of anaerobic cultures. Lactate was depleted after 32 hours anaerobically and 52 hours aerobically. |
| cluster | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11494915/fullTextXML; Transcriptome results, transcarboxylase and respiratory chain | supports | The authors assign RM25_RS08835 through RM25_RS08850 to the transcarboxylase of the Wood–Werkman cycle. Expression under both conditions supports the availability of this enzyme. The respiratory gene comparison also addresses cytochrome bd. |
| structure | https://pmc.ncbi.nlm.nih.gov/articles/PMC156002/; Abstract, introduction and Figure 1, half reactions and the substrate-bound 12S core | supports | The core transfers the carboxyl group to biotin on 1.3S. The 5S component transfers it to pyruvate. The overall reaction yields propionyl-CoA and oxaloacetate. The structure addresses the core from P. shermanii. |
| protein | https://rest.uniprot.org/uniprotkb/Q8GBW6.json; Reviewed Q8GBW6, entry 99, sequence 4 | supports | The 524-residue reference links to structures 1ON3 and 1ON9. The entry identifies the shermanii subspecies, taxon 1752. The growth studies used DSM 20271. No cross-strain sequence match is asserted. |
| function | https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047154; GO:0047154, methylmalonyl-CoA carboxytransferase activity | supports | The term identifies the catalytic activity of the entire complex. The subunit and the assembly each have a separate protein node. |
| alternative | https://pmc.ncbi.nlm.nih.gov/articles/PMC9879120/; Abstract, respiratory capacity at very low oxygen | supports | The paper concerns simultaneous capacity for fumarate and oxygen respiration in Bacteroides. Its results do not require an exclusive choice of pathways in the organisms reviewed here. |
| processes | GO; GO:0009060 and GO:0006113 | supports | The ontology provides distinct terms for aerobic respiration and fermentation. |
| chemistry | ChEBI; CHEBI:15379, CHEBI:17272 and CHEBI:30089 | supports | The chemical identifiers distinguish oxygen and the two organic anions. Their use does not specify how the organic acids cross a membrane. |
| relations | RO; RO:0002233, RO:0002234, RO:0002327 and RO:0002326 | supports | The graph distinguishes substrates, products, enzyme activity and contribution to a process. |
| trace | research/facultatively_aerobic-propionate-sources-2026-12-28.json; Source inventory and dispositions | supports | All ten prior edges, the two original citations and the original organism have explicit decisions. The inventory distinguishes prior references checked again from claims replaced with direct observations. |
| render | pages/traits/environment/facultatively_aerobic.html; Graph data, source excerpts, organism examples and protein example | supports | The two graphs have 16 nodes and 16 edges in all. The rendered page retains the strain qualifications, references and two questions. |

## Limits And Additional Notes

- This self-review used archived material. The Anoxybacillus description and its reclassification were checked at abstract level. Some older regulatory sources were unavailable for independent verification.
- The limited-oxygen and aerobic comparisons have different oxygen conditions. Their time courses cannot be pooled. The text and Table 1 differ in the uncertainty reported for one rate.
- The shermanii reference identifies a component, with no sequence attribution to DSM 20271. The route of propionate oxidation and the share of oxygen consumed by each respiratory enzyme remain unresolved.
- The offline product validator skipped 122 entries without adapters. Two optional priority assertions failed on both revisions.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T010014Z-facultative-aerobic-growth-and-propionate
kind: record
repository: CultureBotAI/TraitMech
title: Facultative aerobic growth and propionate use in P. freudenreichii
started_at: '2026-12-28T00:49:45Z'
finished_at: '2026-12-28T01:00:14Z'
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
summary: The same strain grew with and without oxygen in each example. In P. freudenreichii,
  consumption of previously secreted propionate accompanied further growth under limited
  oxygen. The evidence links the 12S core to propionate formation and leaves the direction
  of the cycle during propionate use open.
scope:
  description: Review both examples and graphs, all earlier edges, the quantitative
    comparisons, the protein reference and both discussion questions.
  selection: The original graph split regulation, electron acceptors and growth into
    three components. Matched measurements provide a way to assess the phenotype and
    one metabolic mechanism separately.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000608
source:
  git_revision: 6d3e1a73283e358f792109157d9200ba057ff3d7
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
    sha256: a7a089352cf87d2ad4aa7dc0ee91a539ed1ac742a7ab893e28402a59c357a67a
    role: context
  - path: app/dashboard/priority.json
    sha256: 0b6086be25eecdf0cc9545d3537572454de448ddb98853b97a1b3c6ffee3c223
    role: context
  - path: app/discussions/data.js
    sha256: eeefc031c12d10e1f5d3dabe4750318b9acdd5e1fcb57763fdf4302446ea6cea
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
    sha256: 670c0d909bde967e33e832fd588f1739f7b53b14a9629eb41e40ab6ee26fda37
    role: context
  - path: data/traits/environment/aerobic.yaml
    sha256: 00279ea85a7e6fe74ddfe282790a062ea237d07ce6ecb3b7953b6515945094e5
    role: context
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
    sha256: 79b6122277751ca87c776b064b2604acd85fb68935a639899875c2f4f500c972
    role: target
  - path: data/traits/environment/facultatively_anaerobic.yaml
    sha256: 0b7a45e6d152fd3776cf5738d35a754a68831375dd76c4345d3b64c132382c02
    role: context
  - path: data/traits/environment/microaerophilic.yaml
    sha256: fa57dd75a35f503778e764df1e8980a48dbb22e599fe35b96a2102e28ca080a6
    role: context
  - path: data/traits/environment/microaerotolerant.yaml
    sha256: 10a2073270238f7569ea0b93d131438699d93217724f45547f840f707389cbe6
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
  - path: data/traits/metabolism/propionic_acid_fermentation.yaml
    sha256: dbebbf6a714516fde8cdc4cc49550b76be987f8d0d40d9e020d641b3dd8dc9ac
    role: context
  - path: data/traits/metabolism/respiration.yaml
    sha256: 469280df07d5148581ed1d62bb53bdea2479ce62713f642d0a8c794d576c5d4b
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
  - path: history/records/facultatively_aerobic/2026-12-28T005311Z-codex-218cba.yaml
    sha256: bff65244c9ab5c991cd293b9f5513417e77e3caceb19156e604a0ccfbc9ef18f
    role: context
  - path: history/records/propionic_acid_fermentation/2026-08-31T090503Z-codex-0f7ddf.yaml
    sha256: f0fc78f26257068a53ccf3ae7b8d60ebccdfa1bd09a658011860fe87c8c55f24
    role: context
  - path: history/records/propionic_acid_fermentation/2026-12-12T033000Z-codex-d734cd.yaml
    sha256: 898731d6a0575a0bea25ce020e249904edb3f7db871ba9bb8387dd64e91895c1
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
    sha256: 75da407cd3d278ae990925073705faa1d6b5410e76769e56280e8f5d74202a1c
    role: context
  - path: pages/category/ecology.html
    sha256: 5e01644431def8bca8510d9b782f1736da42eea1a5216369112be16771ca8af3
    role: context
  - path: pages/category/environment.html
    sha256: 648c5e3927c8a890419282aebd5a8723f8eab39f812c08892644245b488c7699
    role: context
  - path: pages/category/genomics.html
    sha256: d5e48d0d1572178ba5ec5ffacddfbff3a1ae909741667b7ca41d664fea650962
    role: context
  - path: pages/category/metabolism.html
    sha256: 70449201d8fcf5fa80b7d14b6af5a9cac7d9948984ff64a7d41f1cb5caf50123
    role: context
  - path: pages/category/morphology.html
    sha256: 913642bfa10b5b83e30498085377656f0a8b60cf9bc30cc04057e7894ddd39ab
    role: context
  - path: pages/category/observation.html
    sha256: df19555c61b78d3f9b706b48cd271f0582b9c095b607fc54c16c2ff176090bb6
    role: context
  - path: pages/category/other.html
    sha256: 281df50d6071aaf52c532ae006572eb1dbc4904978382d66d804feeaa23f72f6
    role: context
  - path: pages/category/physiology.html
    sha256: c11ff076ec20eab5806d464e1102b9bfa5f124a7733b4f6269a72e14218844e5
    role: context
  - path: pages/category/quantitative_property.html
    sha256: f849f78835438abb4631b0421272a27020fa157dbb562ba553c7960ff5826ebd
    role: context
  - path: pages/category/upper.html
    sha256: 25449da7c107cb0e362d99685bba24d9093823e50e379eaa6fc0bc25e27dee39
    role: context
  - path: pages/data/traits.json
    sha256: a9f1b58906b89c9d9b42df140514bf212a69e602e09d18caa5260d2f11b98841
    role: context
  - path: pages/graph.html
    sha256: d385938fb9f7fb88f5b23aaf2d9bcef406324576b1bb22dc626974f286c3cee3
    role: context
  - path: pages/index.html
    sha256: b4b6629e40d684a5977ce010c8a181a80ae98422389fd53f0273feeaa44236b1
    role: context
  - path: pages/map.html
    sha256: 9503590fef0d29b9af8211c5e754322f505cfee97dbc836ccba6bf90f4f97543
    role: context
  - path: pages/sequence-map.html
    sha256: 17d08fdf71188956ee94ff82509f4324a97e74065b8d25ce0ce988b124de1f42
    role: context
  - path: pages/traits/environment/facultatively_aerobic.html
    sha256: 441290a9ca63dbd1b640a49201b6e59f0d1d6eeb4dc6c48d4c7457d69cd15dbb
    role: context
  - path: pages/traits/metabolism/propionic_acid_fermentation.html
    sha256: 35ada90e667b76201502780a59b5a2c79acb8962dc787ed700ae6cc225fecc51
    role: context
  - path: pages/umap.html
    sha256: 2a8c6a99945784cf00ea7dc77881ea0427402a825faaf93cfc6e8ae5bde81c63
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 679306db7bd10ba979a0991dc02b876ec65d186eae0985ad7665614474c7a0fa
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 0a8840899502b3369dbb668fcd47816824dbae59d77129b003a72dad4f18df11
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 9648306cc06617df18fa8250762e624be944a51c80ecb47ab87d6f1e57c44b00
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 2263298d49b4b5edb60ef2f56e6aae6ec3c10d4eeeaba4772543d1ad99e4a623
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: c4c54a52838488bdcf07acf30315e1deb2416ddf78d684d3b241f2ad1e8301f3
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: ebbaaf07bd89bcd9ec1b68bf58896cafbe0e7dd425a72e7bfa7a4d8f2c78fa84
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
    sha256: 9c93c161e430c7c41ff5f82a98650e9eacf492f87ae1efe8b96debe144d08a86
    role: context
  - path: research/aerobic-growth-coupling-research-2026-12-28.md
    sha256: f4e7dc46c73f3e480dc9f297e65dac80c9f133f763080a54f27ab8a6d86f5a8e
    role: context
  - path: research/aerobic-growth-coupling-sources-2026-12-28.json
    sha256: b8782832a17bd2a088cb490c387272f83ef40a69a748049038013977b07c951b
    role: context
  - path: research/facultatively_aerobic-propionate-research-2026-12-28.md
    sha256: d7ffc592cfd40e7db3b4a567550481102789ffa490572cebe0db174364447daa
    role: context
  - path: research/facultatively_aerobic-propionate-sources-2026-12-28.json
    sha256: 22ea35799adfde9969ff6b6583f9732cde7fc0ecda60ea71ad84ab62dbf841b3
    role: context
  - path: research/facultatively_anaerobic-acetate-research-2026-12-28.md
    sha256: 5a51eccd1f0046604d8d29bb56c79042e8c4bf7f9e1d4a099f10ed2b0c842649
    role: context
  - path: research/facultatively_anaerobic-acetate-sources-2026-12-28.json
    sha256: a9992d902cd15fd9bd327bde76ee5a5e55e022e34f4aba017aa487d078dc9e6a
    role: context
  - path: research/fumarate-causal-sources-2026-12-11.json
    sha256: a5130f98a604c9a2488738e3f702ac963ca3e601ff33e0318af2ef094a84b42c
    role: context
  - path: research/propionate-causal-research-2026-12-12.md
    sha256: 93a5d8228df6dd3c9104fbf438e5ce0aca821735a1e692ae7b7aded1b2972d47
    role: context
  - path: research/propionate-causal-sources-2026-12-12.json
    sha256: 2135b599f0732f9a18002a65a89c621153c6e834b0c342cd0766c740ace74159
    role: context
  - path: research/traits/environment/facultatively_aerobic-deep-research-falcon.md
    sha256: 47b1718ab68925a26210ba01a3016f36b15ae6fa60d6f818d635bc14b532387a
    role: context
  - path: reviews/structured/20261212T040057Z-propionate-reaction-and-culture-boundaries/review.md
    sha256: be1d0b3a5f41367749d4ee8f66474b9e5becd0239556b34cda50f07a72f349b7
    role: context
  - path: reviews/structured/20261212T040057Z-propionate-reaction-and-culture-boundaries/review.yaml
    sha256: ff19332da0195fae6c1c708f25b784d8543e34e161e0f264ba229af8e3048ac2
    role: context
  - path: reviews/structured/20261228T002958Z-facultative-growth-and-acetate-metabolism/review.md
    sha256: de630de3803215b09a00694660becd87496d76ede0d5e970df273807e121d6aa
    role: context
  - path: reviews/structured/20261228T002958Z-facultative-growth-and-acetate-metabolism/review.yaml
    sha256: 166e294988db8a6da43eb41248be3ca590549e2f2fe2bc4dde942b44db214025
    role: context
  - path: reviews/structured/20261228T004503Z-aerobic-growth-and-respiratory-coupling/review.md
    sha256: e0691dd1f80624119d28d13b2dd5c7daf4a98f24dd1d905771baf38153d3307a
    role: context
  - path: reviews/structured/20261228T004503Z-aerobic-growth-and-respiratory-coupling/review.yaml
    sha256: af7c82c4526c185dd966df978d6e6a2a338d8dac2362d077054329e6b702c7f5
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
  target_id: METPO:1000608
  path: data/traits/environment/facultatively_aerobic.yaml
  label: facultatively aerobic
  ownership_note: Check paired growth with and without oxygen. Separate fermentation
    on lactate from later oxidation of the products and test which steps have direct
    protein evidence in propionibacteria.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 651 uses.
  target_ids:
  - METPO:1000608
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions about carbon flow and oxygen
    uptake.
  target_ids:
  - METPO:1000608
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000608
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
  - METPO:1000608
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
  - METPO:1000608
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000608
  command: just validate data/traits/environment/facultatively_aerobic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000608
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
  - METPO:1000608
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
  - METPO:1000608
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000608
  command: just validate-strict data/traits/environment/facultatively_aerobic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 985 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000608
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
  - METPO:1000608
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
  - METPO:1000608
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Both parses verified 25 excerpts in 15 text blocks from five publications.
    The table check verified the four phase-specific rows. The inventory covers all
    ten earlier edges.
  target_ids:
  - METPO:1000608
  command: Read archived XML and HTML with two parsers and compare the growth table
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page contains the sixteen nodes, sixteen edges, two cited
    taxa and one protein example. The check covered the HTML, embedded graph data
    and evidence text. It did not exercise browser interactions.
  target_ids:
  - METPO:1000608
  command: Compare both rendered graphs and the discussion data with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 985 examples resolved. The 88 existing label differences elsewhere
    are unchanged. The protein record belongs to a subspecies of the species used
    for the growth example. The coverage report counts zero exact taxon matches.
  target_ids:
  - METPO:1000608
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000608
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 142 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000608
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
  - METPO:1000608
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only facultatively aerobic changed from DEEPEN_CAUSAL_GRAPH to ALREADY_DEEP.
    Both revisions yield the same 20 pH and salinity recommendations and both fail
    the same assertions.
  target_ids:
  - METPO:1000608
  command: Compare the two sets of priority data and repeat both failed assertions
    on the parent and current revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/facultatively_aerobic.yaml
  locator: Definition, two examples, graphs and discussions
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: The first graph describes growth in Anoxybacillus. The second traces the
    role of fermentation and subsequent oxidation of an organic acid in Propionibacterium.
  snapshot_sha256: 79b6122277751ca87c776b064b2604acd85fb68935a639899875c2f4f500c972
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261212T040057Z-propionate-reaction-and-culture-boundaries/review.yaml
  locator: Propionate fermentation, enzyme chemistry and culture comparisons
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: The fermentation review distinguishes the 12S component, complete enzyme
    and measured culture products. The present record also examines growth when oxygen
    is available.
  snapshot_sha256: ff19332da0195fae6c1c708f25b784d8543e34e161e0f264ba229af8e3048ac2
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/facultatively_aerobic-deep-research-falcon.md
  locator: Earlier synthesis of respiratory regulation
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: The earlier report discusses ArcAB, FNR and alternative electron acceptors.
    The two examples here have direct paired growth observations. Their regulatory
    mechanisms remain unresolved.
  snapshot_sha256: 47b1718ab68925a26210ba01a3016f36b15ae6fa60d6f818d635bc14b532387a
- evidence_id: isolate
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16142505&retmode=xml
  locator: Abstract, glucose use, doubling time and strain deposits
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: JW/VK-KG4 doubled in 34 minutes with oxygen and 40 minutes without it.
    The isolate also fermented glucose to lactate. Lactate and acetate persisted as
    aerobic by-products.
  snapshot_sha256: a815e832d24401523c563f3c9aa8e706e82ba01e53865098e088800588caa5bd
- evidence_id: name
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36087143&retmode=xml
  locator: Abstract, type strain comparison and reclassification
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: The study treats A. kamchatkensis DSM 14988 as a later heterotypic synonym
    of A. ayderensis. The historical and current names refer to the same isolate in
    this record.
  snapshot_sha256: e158db7d35e8293e04de37b912b510a1145ef9f1777046299a2fe04832c126d8
- evidence_id: phases
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8360058/fullTextXML
  locator: Figure 2 and Table 1, lactate phase and the two subsequent phases
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: Lactate fermentation yielded both propionate and acetate. With limited
    oxygen, optical density rose from 3.7 to 9.2 during propionate use and then ceased
    increasing during acetate use. The acids persisted after anaerobic lactate depletion.
  snapshot_sha256: a69ef6faa3a9d6253a07dc3a5b0c8e114d2fffaeedfef0e72fd12b8dd8bbe65a
- evidence_id: yields
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8360058/fullTextXML
  locator: Results, lactate growth and Table 1
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: Mean maximum rates on lactate were 0.100 and 0.078 per hour for the microaerobic
    and anaerobic comparisons. The text gives ±0.002 for the first mean and the table
    gives ±0.001. The yields at lactate depletion were 11.6 and 8.6 grams of dry cells
    per mole of lactate.
  snapshot_sha256: a69ef6faa3a9d6253a07dc3a5b0c8e114d2fffaeedfef0e72fd12b8dd8bbe65a
- evidence_id: respiration
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8360058/fullTextXML
  locator: Figure 2, oxygen time course, proteome results and conclusions
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: Oxygen consumption accompanied the use of organic acids. The authors detected
    CydA in both oxygen conditions. Detection of cycle proteins during propionate
    consumption was consistent with their proposed reversal of the cycle.
  snapshot_sha256: a69ef6faa3a9d6253a07dc3a5b0c8e114d2fffaeedfef0e72fd12b8dd8bbe65a
- evidence_id: growth
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11494915/fullTextXML
  locator: Figures 1B and 2, independent paired comparison
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: At 72 hours the aerobic cultures had 3.2 times the optical density and
    1.4 times the viable count of anaerobic cultures. Lactate was depleted after 32
    hours anaerobically and 52 hours aerobically.
  snapshot_sha256: 10546a59b8d9701f947bac265849faafe38d8e7307a361970bf2ee902f91840d
- evidence_id: cluster
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11494915/fullTextXML
  locator: Transcriptome results, transcarboxylase and respiratory chain
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: The authors assign RM25_RS08835 through RM25_RS08850 to the transcarboxylase
    of the Wood–Werkman cycle. Expression under both conditions supports the availability
    of this enzyme. The respiratory gene comparison also addresses cytochrome bd.
  snapshot_sha256: 10546a59b8d9701f947bac265849faafe38d8e7307a361970bf2ee902f91840d
- evidence_id: structure
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC156002/
  locator: Abstract, introduction and Figure 1, half reactions and the substrate-bound
    12S core
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: The core transfers the carboxyl group to biotin on 1.3S. The 5S component
    transfers it to pyruvate. The overall reaction yields propionyl-CoA and oxaloacetate.
    The structure addresses the core from P. shermanii.
  snapshot_sha256: c3e6c8568e138789684beb1df96b4f91c78700972a5e3a6a9bd51bf85c416be4
- evidence_id: protein
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q8GBW6.json
  locator: Reviewed Q8GBW6, entry 99, sequence 4
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: The 524-residue reference links to structures 1ON3 and 1ON9. The entry
    identifies the shermanii subspecies, taxon 1752. The growth studies used DSM 20271.
    No cross-strain sequence match is asserted.
  snapshot_sha256: 3112d01f3984cc59eddfadea817109813e1eb30df4ee0c3ace34d34686460aa2
- evidence_id: function
  kind: database
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0047154
  locator: GO:0047154, methylmalonyl-CoA carboxytransferase activity
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: The term identifies the catalytic activity of the entire complex. The subunit
    and the assembly each have a separate protein node.
  snapshot_sha256: 97b71729b5692f29ab50ea0db6f44a29ea2b4c3af54acd7a8996ebded784ac8b
- evidence_id: alternative
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC9879120/
  locator: Abstract, respiratory capacity at very low oxygen
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: The paper concerns simultaneous capacity for fumarate and oxygen respiration
    in Bacteroides. Its results do not require an exclusive choice of pathways in
    the organisms reviewed here.
  snapshot_sha256: b56e0c88e57644033e7769a9ca2152d78d7d2dfb600ef903425269a4c5002ab7
- evidence_id: processes
  kind: database
  reference: GO
  locator: GO:0009060 and GO:0006113
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: The ontology provides distinct terms for aerobic respiration and fermentation.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: chemistry
  kind: database
  reference: ChEBI
  locator: CHEBI:15379, CHEBI:17272 and CHEBI:30089
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: The chemical identifiers distinguish oxygen and the two organic anions.
    Their use does not specify how the organic acids cross a membrane.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: relations
  kind: database
  reference: RO
  locator: RO:0002233, RO:0002234, RO:0002327 and RO:0002326
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: The graph distinguishes substrates, products, enzyme activity and contribution
    to a process.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: trace
  kind: record_content
  reference: research/facultatively_aerobic-propionate-sources-2026-12-28.json
  locator: Source inventory and dispositions
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: All ten prior edges, the two original citations and the original organism
    have explicit decisions. The inventory distinguishes prior references checked
    again from claims replaced with direct observations.
  snapshot_sha256: 22ea35799adfde9969ff6b6583f9732cde7fc0ecda60ea71ad84ab62dbf841b3
- evidence_id: render
  kind: record_content
  reference: pages/traits/environment/facultatively_aerobic.html
  locator: Graph data, source excerpts, organism examples and protein example
  accessed_at: '2026-12-28T01:00:14Z'
  support: supports
  summary: The two graphs have 16 nodes and 16 edges in all. The rendered page retains
    the strain qualifications, references and two questions.
  snapshot_sha256: 441290a9ca63dbd1b640a49201b6e59f0d1d6eeb4dc6c48d4c7457d69cd15dbb
assessments:
- assessment_id: identity
  area: identity
  topic: What establishes that oxygen is optional?
  outcome: supported
  summary: Paired doubling times on glucose in the same Anoxybacillus isolate show
    growth in each condition. The DSM 20271 measurements independently show that a
    capacity for aerobic growth can coexist with fermentation.
  target_ids:
  - METPO:1000608
  evidence_ids:
  - record
  - isolate
  - growth
  - phases
- assessment_id: names
  area: grounding
  topic: Why does the first example use a different name from the paper?
  outcome: supported
  summary: The original paper links JW/VK-KG4 to DSM 14988. Reclassification of that
    type strain supports the accepted species label under taxon 265546.
  target_ids:
  - METPO:1000608
  evidence_ids:
  - isolate
  - name
  - record
- assessment_id: rate
  area: quantity
  topic: Which comparison isolates the initial lactate phase?
  outcome: supported
  summary: The initial rates were 0.100 and 0.078 per hour. At lactate depletion the
    corresponding yields were 11.6 and 8.6 grams per mole. The discrepancy between
    the reported uncertainties does not change the point estimates.
  target_ids:
  - METPO:1000608
  evidence_ids:
  - yields
  - phases
  - trace
- assessment_id: yield
  area: quantity
  topic: Why does the later microaerobic yield reach 20.5?
  outcome: supported
  summary: This cumulative value includes growth during propionate consumption at
    0.008 per hour. The final acetate phase has no reported growth rate. The yield
    after that phase was 20.3 grams per mole. Assigning the whole gain to initial
    lactate consumption would overstate the effect.
  target_ids:
  - METPO:1000608
  evidence_ids:
  - phases
  - yields
  - trace
- assessment_id: endpoints
  area: quantity
  topic: Does higher final density imply faster lactate use?
  outcome: supported
  summary: The second comparison shows the opposite ordering. In the aerobic cultures
    both viable counts and optical density were higher at 72 hours, while lactate
    remained available longer. These ratios describe different endpoints.
  target_ids:
  - METPO:1000608
  evidence_ids:
  - growth
  - phases
- assessment_id: component
  area: grounding
  topic: How specific is the protein assignment?
  outcome: supported
  summary: The 12S component belongs to the species through the shermanii subspecies.
    The reviewed sequence and its structure links support the component role. The
    study of DSM 20271 supplies independent evidence for the transcarboxylase gene
    cluster. The two taxon IDs differ.
  target_ids:
  - METPO:1000608
  evidence_ids:
  - protein
  - structure
  - cluster
  - function
- assessment_id: cycle
  area: graph
  topic: How does transcarboxylase contribute to fermentation?
  outcome: supported
  summary: The core loads biotin and the 5S component transfers the carboxyl group
    to pyruvate. This contributes to the propionate-forming branch. Subsequent CoA
    transfer is a separate step. The graph assigns propionate production to fermentation
    as a whole.
  target_ids:
  - METPO:1000608
  evidence_ids:
  - previous
  - structure
  - function
  - cluster
  - chemistry
  - relations
- assessment_id: direction
  area: graph
  topic: Which direction of the cycle is established?
  outcome: supported
  summary: The assignment to propionate formation is supported by enzyme chemistry
    and the growth studies. Similar protein levels across growth phases do not resolve
    the route by which propionate later disappears. The graph therefore represents
    a net conversion to acetate.
  target_ids:
  - METPO:1000608
  evidence_ids:
  - phases
  - cluster
  - structure
  - respiration
- assessment_id: oxygen
  area: graph
  topic: What connects respiration to continued growth?
  outcome: supported
  summary: The decline in propionate and rise in optical density coincided with oxygen
    consumption. The anaerobic cultures retained the acids. This comparison supports
    oxygen-dependent use of fermentation products in these cultures. Detection of
    CydA does not quantify its share of electron flow.
  target_ids:
  - METPO:1000608
  evidence_ids:
  - phases
  - respiration
  - processes
  - chemistry
- assessment_id: scope
  area: provenance
  topic: What happened to the earlier regulatory claims?
  outcome: supported
  summary: The earlier literature synthesis described FNR and ArcAB. The terminal
    acceptor study supports concurrent capacities in Bacteroides. The two named growth
    comparisons give no direct basis for imposing those regulators or a mutually exclusive
    switch. The inventory explains the disposition of every earlier edge.
  target_ids:
  - METPO:1000608
  evidence_ids:
  - background
  - alternative
  - trace
- assessment_id: display
  area: evidence
  topic: What can a reader verify on the page?
  outcome: supported
  summary: The original isolate and accepted name, the two distinct conditions and
    the taxonomic scope of the 12S reference are visible. The discussions keep the
    unresolved carbon route and the unquantified respiratory branch separate.
  target_ids:
  - METPO:1000608
  evidence_ids:
  - render
  - record
  - trace
findings: []
actions: []
links:
- research/facultatively_aerobic-propionate-sources-2026-12-28.json
- research/facultatively_aerobic-propionate-research-2026-12-28.md
- history/records/facultatively_aerobic/2026-12-28T005311Z-codex-218cba.yaml
- data/traits/metabolism/propionic_acid_fermentation.yaml
- research/propionate-causal-sources-2026-12-12.json
- research/traits/environment/facultatively_aerobic-deep-research-falcon.md
- reviews/structured/20261212T040057Z-propionate-reaction-and-culture-boundaries/review.yaml
- research/propionate-causal-research-2026-12-12.md
limitations:
- This self-review used archived material. The Anoxybacillus description and its reclassification
  were checked at abstract level. Some older regulatory sources were unavailable for
  independent verification.
- The limited-oxygen and aerobic comparisons have different oxygen conditions. Their
  time courses cannot be pooled. The text and Table 1 differ in the uncertainty reported
  for one rate.
- The shermanii reference identifies a component, with no sequence attribution to
  DSM 20271. The route of propionate oxidation and the share of oxygen consumed by
  each respiratory enzyme remain unresolved.
- The offline product validator skipped 122 entries without adapters. Two optional
  priority assertions failed on both revisions.
tags:
- microbiology
- facultative-growth
- propionate
```
