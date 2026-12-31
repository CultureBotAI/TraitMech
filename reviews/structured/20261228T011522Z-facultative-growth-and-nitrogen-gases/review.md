# Facultative growth and respiratory products in Paracoccus denitrificans

- Review: 20261228T011522Z-facultative-growth-and-nitrogen-gases
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T01:04:58Z
- Finished UTC: 2026-12-28T01:15:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Growth in the presence and absence of oxygen is supported for both examples. In P. denitrificans the measured gas product helps distinguish nitrate respiration from assimilation. The oxidase subunit and NosZ references support distinct respiratory steps. Neither is a universal requirement for this phenotype.

## Scope And Provenance

Review both examples and graphs, all earlier edges, the quantitative comparisons, the protein reference and both discussion questions.

Selection: The earlier record combined a broad regulatory account with a citation for the wrong organism. Paired cultures, gas measurements and independent enzyme studies allow evaluation of the growth phenotype and the underlying processes.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base ddf715ac92be8cbf706bc6109ac8d787f3884787.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000612 | data/traits/environment/facultative_oxygen_preference.yaml | maintained | facultative oxygen preference |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000612 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000612 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000612 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000612 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000612 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000612 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000612 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000612 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000612 | The UniProt audit reported no findings for 653 uses. |
| ground nodes | passed | True | METPO:1000612 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000612 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000612 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000612 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000612 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000612 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000612 | The discussion index gained two open questions about respiratory alternatives and oxygen uptake. |
| validate history | passed | True | METPO:1000612 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000612 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000612 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000612 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000612 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000612 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000612 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000612 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000612 | All 985 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000612 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | METPO:1000612 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | METPO:1000612 | The check verified 26 excerpts in 13 text blocks and the original rows from two published tables. The source inventory covers all eight earlier edges, two citations and two organism examples. |
| rendered | passed | True | METPO:1000612 | The generated page contains seventeen nodes, fifteen edges, two cited taxa and two protein examples. The check covered the HTML, embedded graph data and evidence text. It did not exercise browser interactions. |
| taxonomy | passed | True | METPO:1000612 | All 985 examples resolved. The 88 existing label differences elsewhere are unchanged. Both protein references match taxon 266, which is also the species in the growth comparison. |
| qc | passed | True | METPO:1000612 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000612 | All 151 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000612 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000612 | Only facultative oxygen preference changed from CURATE_ROOT to ALREADY_DEEP. Both revisions yield the same 20 pH and salinity recommendations and both fail the same assertions. |

## Scientific And Domain Assessments

### What does a facultative oxygen preference establish?

identity: supported. Targets: METPO:1000612.

The same organism can grow under both conditions. The term does not specify the faster condition. The K1 study illustrates that distinction. E. coli can use several routes when oxygen is absent.

### Which organisms have direct support?

grounding: supported. Targets: METPO:1000612.

The E. coli review explicitly addresses aerobic and anaerobic growth. The previously assigned B. subtilis reference actually studies E. coli. The revised example uses a paired study of P. denitrificans, with a separate taxon for each example.

### Did nitrate disappearance identify the respiratory route?

quantity: supported. Targets: METPO:1000612.

Both sets of Pd1222 cultures consumed nitrate. In the later sample Den-N produced 14.2 ± 1.0 mM dinitrogen and Aer-N produced no measurable dinitrogen. The authors attributed the aerobic consumption to nitrogen assimilation. Different nitrate loads prevent treating oxygen as the sole variable.

### How were the two samples matched?

quantity: supported. Targets: METPO:1000612.

The record identifies the samples by absorbance. The growth phase assigned to the later sample differs between the text and table note. Both report absorbance near 0.9. The two measurements demonstrate growth without giving a doubling time.

### What do the growth rate estimates measure?

quantity: supported. Targets: METPO:1000612.

The oxic and anoxic growth constants for DSM413 come from gas exchange. Strains accumulating nitrous oxide required a different readout and had a different strain background. An exact growth penalty attributable to one protein cannot be inferred.

### How does the aerobic branch conserve energy?

graph: supported. Targets: METPO:1000612.

The enzyme couples reduction of oxygen to water to proton translocation. The proton estimate in whole cells concerns the pump. Four additional protons participate in the chemical reduction of one oxygen molecule. These observations do not identify a unique oxidase for the growth comparison.

### Does the subunit sequence identify the oxidase used by the growing cells?

grounding: supported. Targets: METPO:1000612.

P08305 is the ctaDI product. Either isoform can supply subunit I. The assembled complex and its molecular function have separate nodes. There is no sequence or flux assignment to the cultures of either study.

### What links NosZ to dinitrogen?

graph: supported. Targets: METPO:1000612.

The nitrous oxide reduction experiments and the gas change in the strain lacking NosZ support the direction of the terminal reaction. The molecular function identifies catalysis and the species reference identifies an enzyme. Maintaining two nodes preserves these distinctions.

### Does growth without oxygen require the last step?

graph: supported. Targets: METPO:1000612.

The affected strain continued to show positive estimated anoxic growth while accumulating nitrous oxide. NosZ contributes to completion of this route. Earlier steps can supply respiratory energy and other organisms can ferment.

### How are earlier regulatory claims treated?

provenance: supported. Targets: METPO:1000612.

The previous evidence included general statements about regulators and low oxygen respiration in another organism. The revised graph uses species-specific observations. The inventory gives a decision for every prior edge and preserves the distinction between inaccessible sources and references that were checked again.

### Do the rendered graphs retain the measurement limits?

evidence: supported. Targets: METPO:1000612.

Both graphs show supported pathways and indicate where individual enzymes remain unresolved. The page separates the two organism examples and exposes both protein references. The questions concern oxygen effects and enzyme-specific contributions.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/facultative_oxygen_preference.yaml; Definition, examples, both graphs and discussions | supports | The growth comparison requires growth with and without oxygen. E. coli illustrates alternatives, and the P. denitrificans graph traces two routes through a respiratory network. |
| previous | reviews/structured/20261211T185320Z-denitrification-intermediates-and-preparation-boundaries/review.yaml; Denitrification intermediates and assay scope | supports | The denitrification review distinguishes whole-cell gas exchange, action of the terminal enzyme and protein sequence identity. It also notes the different nitrate concentrations in the oxygen comparison. |
| background | research/traits/environment/facultative_oxygen_preference-deep-research-falcon.md; Earlier discussion of nitrate-dependent anoxic growth | supports | The earlier report distinguishes growth under both conditions from survival and treats nitrate respiration as one possible mechanism. |
| ecoli | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=7747938&amp;retmode=xml; Review abstract, alternatives to oxygen | supports | E. coli can grow with oxygen and can use respiratory acceptors other than oxygen or rely on fermentation in its absence. |
| preference | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=13130048&amp;retmode=xml; Abstract, growth of strain K1 | supports | The authors describe aerobic growth and a preference for anaerobic growth in the same isolate. Their use of aerotolerant in the taxonomic conclusion makes the measurements important. |
| oldcite | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=38279276&amp;retmode=xml; Title and abstract, organism identification | supports | The former reference for Bacillus subtilis describes E. coli. The correction concerns that citation and does not establish absence of facultative growth in Bacillus. |
| oscillations | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=39548707&amp;retmode=xml; Title and abstract, combined oscillations | supports | The earlier E. coli source examines changing oxygen and glucose. The review supplies a more direct statement about growth routes. |
| density | https://pmc.ncbi.nlm.nih.gov/articles/PMC5987163/; Results, Table 1, Den-N and Aer-N samples | supports | Both sets of cultures reached absorbance near 0.91 from an earlier sample near 0.30. At the later sample Den-N had produced 14.2 mM dinitrogen and Aer-N had produced none detectable. Starting nitrate concentrations differed. |
| stage | https://pmc.ncbi.nlm.nih.gov/articles/PMC5987163/; Results paragraph and Table 1 note | supports | The authors call the later sample stationary in the text and late exponential in the note. The absorbance identifies the same sample in both places. |
| rates | https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/; Table 2 and its footnote, strain list and Results | supports | For DSM413, the authors inferred rates of 0.218 and 0.126 per hour from oxygen reduction and dinitrogen production, respectively. The studies of individual proteins used derivatives of Pd1222. They sometimes used a different gas as the proxy for growth. |
| product | https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/; Figure 2, Table 2 and the supplied-nitrous-oxide assays | supports | Loss of NosZ function changed the end product from dinitrogen to nitrous oxide. The authors still observed a positive estimated anoxic growth rate. Their separate assay followed reduction of available nitrous oxide as oxygen approached depletion. |
| locus | https://www.ebi.ac.uk/europepmc/webservices/rest/search; Indexed abstract of the oxidase gene study | supports | The study distinguishes the subunit I coding locus from the other two subunit genes. |
| alternative | https://www.ebi.ac.uk/europepmc/webservices/rest/search; Indexed abstract, respiratory branches and isoform complementation | supports | Either ctaDI or ctaDII could supply subunit I in the functional comparison. This oxidase is one of several possible oxygen-reducing branches. |
| proton | https://www.ebi.ac.uk/europepmc/webservices/rest/search; Whole-cell study abstract, proton movement | supports | The authors estimated two translocated protons per two electrons for cytochrome c oxidase. This observation supports energy conservation without assigning a quantitative ATP yield. |
| oxidation | https://pmc.ncbi.nlm.nih.gov/articles/PMC3053992/; Abstract and introduction, terminal oxygen reaction | supports | The enzyme couples four-electron reduction of oxygen to water to formation of an electrochemical proton gradient. |
| reaction | https://www.ebi.ac.uk/europepmc/webservices/rest/search; Indexed abstract, overall reaction | supports | The chemical reduction of one oxygen molecule uses four electrons and four protons. Translocation of protons across the membrane is a separate part of the coupling. |
| ctaref | https://rest.uniprot.org/uniprotkb/P08305.json; P08305, taxon 266, entry 134, sequence 1 | supports | The 554-residue ctaDI product carries the IPR000883 cross-reference. The example represents one form of the catalytic subunit. |
| nosref | https://rest.uniprot.org/uniprotkb/Q51705.json; Q51705, taxon 266, entry 136, sequence 1 | supports | The 652-residue NosZ entry links to structure 1FWX. The reference supports protein identity at the species level. Whole-cell gas measurements leave sequence identity to the measured stock open. |
| direction | https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050304; GO:0050304, molecular function definition | supports | The ontology equation displays the reaction in the opposite direction to the physiological reduction of nitrous oxide. Gas profiles establish the direction in the graph. |
| butler | https://pmc.ncbi.nlm.nih.gov/articles/PMC9879120/; Earlier terminal oxidase citation, abstract | supports | The referenced work measures respiratory capacity in Bacteroides. It cannot identify the oxidase responsible for oxygen use by P. denitrificans. |
| processes | GO; GO:0009060, GO:0009061, GO:0006113, GO:0004129 and GO:0045277 | supports | Distinct terms represent two respiratory processes, fermentation, the oxidase reaction and the enzyme complex. |
| chemistry | ChEBI; CHEBI:15379, CHEBI:15377, CHEBI:17632, CHEBI:17045 and CHEBI:17997 | supports | The chemical nodes distinguish oxygen, water, nitrate, nitrous oxide and dinitrogen. |
| relations | RO; RO:0002233, RO:0002234, RO:0002327 and RO:0002326 | supports | The graph separates reaction inputs and outputs from catalytic activity and contribution to a growth route. |
| trace | research/facultative_oxygen_preference-respiration-sources-2026-12-28.json; Source inventory, matched rows and earlier claims | supports | All eight prior edges, two citations and both original examples have explicit decisions. The inventory identifies references that were replaced without rechecking the original paper. |
| render | pages/traits/environment/facultative_oxygen_preference.html; Embedded data and displayed evidence | supports | The page contains both examples and both graph scopes. It includes the protein records, the two organism assignments and the qualifications about sample identity and gas measurements. |

## Limits And Additional Notes

- This is a self-review of archived evidence. The E. coli review, K1 study, oxidase gene and isoform studies, proton translocation estimate and overall oxidase reaction were checked in indexed abstracts. Some earlier regulation papers were unavailable for direct verification.
- The Pd1222 comparison changed nitrate supply along with oxygen. The later sample carries different phase names in the Results and table note.
- Gas-based growth rates are indirect. DSM413 and the Pd1222 derivatives differ in background. Neither reviewed sequence establishes which oxidase carried the measured flux.
- The offline product check skipped 122 entries without adapters. Two optional priority assertions failed on the parent revision and on this revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T011522Z-facultative-growth-and-nitrogen-gases
kind: record
repository: CultureBotAI/TraitMech
title: Facultative growth and respiratory products in Paracoccus denitrificans
started_at: '2026-12-28T01:04:58Z'
finished_at: '2026-12-28T01:15:22Z'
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
summary: Growth in the presence and absence of oxygen is supported for both examples.
  In P. denitrificans the measured gas product helps distinguish nitrate respiration
  from assimilation. The oxidase subunit and NosZ references support distinct respiratory
  steps. Neither is a universal requirement for this phenotype.
scope:
  description: Review both examples and graphs, all earlier edges, the quantitative
    comparisons, the protein reference and both discussion questions.
  selection: The earlier record combined a broad regulatory account with a citation
    for the wrong organism. Paired cultures, gas measurements and independent enzyme
    studies allow evaluation of the growth phenotype and the underlying processes.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000612
source:
  git_revision: ddf715ac92be8cbf706bc6109ac8d787f3884787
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
    sha256: 3129abcf96f679827bfb842518cdc81df87382adedbd7710126ec4ba6e80fa93
    role: context
  - path: app/dashboard/priority.json
    sha256: 687a04f63cfa100dab6267486bb3a7621a64a380b0554b5393be0ffc99516ce2
    role: context
  - path: app/discussions/data.js
    sha256: 3d6925485efeced78d0335b880ed6952f16665feae7d4d89e4b5915100db42b2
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
    sha256: 7deb03f6fd7073d889fc17cf007c2daaf077e168eed9829d3e2f78ee3682ec55
    role: context
  - path: dashboard/index.html
    sha256: e95b8a26241bfde894fa0cccd76871d12f509c3109e0899d7a3ed8a9d9bf4619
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
    sha256: f078acf73d16767b9b5a5a23e3e875909d3c42ac70c9cbf1d337fa2b507b3a31
    role: target
  - path: data/traits/environment/facultatively_aerobic.yaml
    sha256: 79b6122277751ca87c776b064b2604acd85fb68935a639899875c2f4f500c972
    role: context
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
  - path: data/traits/metabolism/denitrification.yaml
    sha256: c1474bbacebb400b734b34a6fd3e9873880db1c225274342d23404d99e6ad82e
    role: context
  - path: data/traits/metabolism/respiration.yaml
    sha256: 469280df07d5148581ed1d62bb53bdea2479ce62713f642d0a8c794d576c5d4b
    role: context
  - path: data/traits/physiology/oxidase_activity.yaml
    sha256: feafad171e89a9ae22d862232c934fa1ea03443717f760e50e3174662ab5ca12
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
  - path: history/records/denitrification/2026-08-26T101919Z-codex-a461f6e.yaml
    sha256: c09c2d0dab809cbbd04916dfcf3513608f2f6bb57e2ff590e3d97c977ae4e2f3
    role: context
  - path: history/records/denitrification/2026-12-11T182140Z-codex-35553a.yaml
    sha256: 0fc96e7dbacb72c874cc0556f4a2c68a510c674bfe2a551d21ffa52bb2268ca4
    role: context
  - path: history/records/facultative_oxygen_preference/2026-12-28T010840Z-codex-a909c0.yaml
    sha256: 38f863bdd2c56ff2d02eafd9e91d5033bad5b8ba4c8d361b87a00cca4ef53c19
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
    sha256: 795bda5b67ecbe00efbd22605ae95c35b7f1c8d3c2c95d4d2ef9852e9584b8b9
    role: context
  - path: pages/category/ecology.html
    sha256: ad12ae4111d23d3097f06b8b7774553c71f0ba9ff89bf1d8699a1292eed444f9
    role: context
  - path: pages/category/environment.html
    sha256: c14ee7e6724706697911752fd48ba31016a28cb678b10228e892b8699289530c
    role: context
  - path: pages/category/genomics.html
    sha256: 4a1c04f88dbfbd7c804462c5e6420450006d8e5923d8df63c0eda4a5e9a53fc4
    role: context
  - path: pages/category/metabolism.html
    sha256: e78c0320cdcd87bd24b0853bc18e0c8d28f8a3f8b84cf20fc180cfbf104c5a71
    role: context
  - path: pages/category/morphology.html
    sha256: 45f60090a357d86c5a6240d649b24521bde053f7e3ad5f21f2225ed29b501125
    role: context
  - path: pages/category/observation.html
    sha256: 0aec5f756ef2f6a980019593d84ea3ab87401e4415c13d87eea867d607c16110
    role: context
  - path: pages/category/other.html
    sha256: 9159d85a53b442217c7bacb248bbca472e85b38703eae1c0cbfb6a75fbbb0c30
    role: context
  - path: pages/category/physiology.html
    sha256: ed1c2ca3fd38fd4bf7112753e42eb361690fae67348dcbc9f3d05f23556361bb
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 17d619bca400402658bfda6a03b5937e049b6a707d084f698dcd865e6cc9d8a7
    role: context
  - path: pages/category/upper.html
    sha256: d6142c286917fa4ccfebf7ec16db6f05feb769ec28461ecb30d4f10f731fe9f3
    role: context
  - path: pages/data/traits.json
    sha256: dcfa766146884d052c110552e9ab52b4b2b987fe526389bb3e5f319b8149db8c
    role: context
  - path: pages/graph.html
    sha256: 99eb1dd3ee0a5a9ab5a54d932a34cb5b66b763881e1a5ead04a0cf27feb6f3cc
    role: context
  - path: pages/index.html
    sha256: b15fcaa5fedcff347a3d1813d718f5bb7502a433859342bcd25ecac3363825d8
    role: context
  - path: pages/map.html
    sha256: 0b31fc8f7bb1af718756d440de730093349c2993f880198579a7ca869af497d4
    role: context
  - path: pages/sequence-map.html
    sha256: d1d4abae832d13f14027082cd3a0565a85f07c25496f77b6b1f60a6d8dd937ee
    role: context
  - path: pages/traits/environment/facultative_oxygen_preference.html
    sha256: 73fd3709c73dd3503316267b8ee05addc851c0d2e8e3f83da0d7c735b8a2a9ea
    role: context
  - path: pages/traits/metabolism/denitrification.html
    sha256: 5728f9560f3e4393d894fca6712f64294e8622b506f7971a41c03994292995de
    role: context
  - path: pages/umap.html
    sha256: 2463361e34235fbb9055df7c9bad7205e8c886492daca3ea5f0d179040d16b64
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 55b577439b51b7d294ff0dfb21ff889d70d4be25edc8f1ef51fb047ffd154d96
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: fc5c6e97fad15f1b683152ec6d1ba6c0e25dbfa0dec9c9eed77b4e3f644054c8
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 293d1b90593a0497620b23572e3ba2d9e6861c6e7cd5ad301c6b2d8bea0a4a87
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 8e390854cd44cc75b9d80221fe6b3a148555e3e6912f899cde86c04dc5641566
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 490470335082777d010fedba4160f5443810e5b0dc9474222edd9a8a4b497811
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 9099a849df45cf722530144adf188dfbe3a6e8ee69a5c68d26509bf43304498c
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
    sha256: 7e70bbc6290d4ec2432555ff426eda74af9b912bfcc6a3a5849a98d6cd01562e
    role: context
  - path: research/aerobic-growth-coupling-research-2026-12-28.md
    sha256: f4e7dc46c73f3e480dc9f297e65dac80c9f133f763080a54f27ab8a6d86f5a8e
    role: context
  - path: research/aerobic-growth-coupling-sources-2026-12-28.json
    sha256: b8782832a17bd2a088cb490c387272f83ef40a69a748049038013977b07c951b
    role: context
  - path: research/denitrification-causal-research-2026-12-11.md
    sha256: 59850ea09b82314ffa27c55364670e08a6f1e9cd83383d161cb22a1906317b0c
    role: context
  - path: research/denitrification-causal-sources-2026-12-11.json
    sha256: 79b4b91160ce9f43f9ca0766b74f6e36e1c84f3504e3485eb49760b41e9c691a
    role: context
  - path: research/facultative_oxygen_preference-respiration-research-2026-12-28.md
    sha256: 094e3471ec847e36afb991109dfe25572ffe36e2c04da026c46deca13beb08b4
    role: context
  - path: research/facultative_oxygen_preference-respiration-sources-2026-12-28.json
    sha256: e0252f94affba33b4194e22b6124096f631e0486d1558e33ca3eb221e2cb8de8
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
  - path: research/oxidase_activity-causal-research-2026-12-17.md
    sha256: fe46d5e0ef80a0f20131ee69b4cdba84ff256aba3ae5733215fc9d678fbf404a
    role: context
  - path: research/oxidase_activity-causal-sources-2026-12-17.json
    sha256: f5b63d530eb44400e6ed8dfbf0ca9a289f6e9da5b45e8026c9ad3c05649f789f
    role: context
  - path: research/traits/environment/facultative_oxygen_preference-deep-research-falcon.md
    sha256: 5f63089c9e11d9d531591d00f4fef65502bd987d5c681e703e24a489e6af115d
    role: context
  - path: reviews/structured/20261211T185320Z-denitrification-intermediates-and-preparation-boundaries/review.md
    sha256: 6bb63673c343b425a3d4e6b0d02872f3a1e65258944d976b1d0bbcd3c5ad5016
    role: context
  - path: reviews/structured/20261211T185320Z-denitrification-intermediates-and-preparation-boundaries/review.yaml
    sha256: b5504a1044097517298d52df0770aca33327a5834bfd741c1884f80740f7db9a
    role: context
  - path: reviews/structured/20261217T061226Z-cytochrome-c-oxidase-electrons-and-protons/review.md
    sha256: ee644a1a9cffdc1a7b91b58bcc12bfd9a971c12bd5ede1bdac0e2e2f8a785361
    role: context
  - path: reviews/structured/20261217T061226Z-cytochrome-c-oxidase-electrons-and-protons/review.yaml
    sha256: 6c03de57770a56aec97af09579746c5f92b2500c6b21098e9d5908b896f16c65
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
  - path: reviews/structured/20261228T010014Z-facultative-aerobic-growth-and-propionate/review.md
    sha256: 476090bc3c84a5b2b8e0dddd40b1528d2dcbefb29f94075afe96897bf0fab2ca
    role: context
  - path: reviews/structured/20261228T010014Z-facultative-aerobic-growth-and-propionate/review.yaml
    sha256: c357aca1b37f60ba661a07b19852f4879d4731c2272b27efdc355adbcf335a49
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
  target_id: METPO:1000612
  path: data/traits/environment/facultative_oxygen_preference.yaml
  label: facultative oxygen preference
  ownership_note: Compare evidence for growth in both oxygen conditions. Check respiratory
    acceptor use in Paracoccus denitrificans and separate the contribution of the
    terminal reductases from growth itself.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 653 uses.
  target_ids:
  - METPO:1000612
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions about respiratory alternatives
    and oxygen uptake.
  target_ids:
  - METPO:1000612
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000612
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
  - METPO:1000612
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
  - METPO:1000612
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000612
  command: just validate data/traits/environment/facultative_oxygen_preference.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000612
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
  - METPO:1000612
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
  - METPO:1000612
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000612
  command: just validate-strict data/traits/environment/facultative_oxygen_preference.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 985 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000612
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
  - METPO:1000612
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
  - METPO:1000612
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The check verified 26 excerpts in 13 text blocks and the original rows
    from two published tables. The source inventory covers all eight earlier edges,
    two citations and two organism examples.
  target_ids:
  - METPO:1000612
  command: Reparse HTML, XML and structured abstracts and compare the tables
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page contains seventeen nodes, fifteen edges, two cited taxa
    and two protein examples. The check covered the HTML, embedded graph data and
    evidence text. It did not exercise browser interactions.
  target_ids:
  - METPO:1000612
  command: Compare both rendered graphs and the discussion data with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 985 examples resolved. The 88 existing label differences elsewhere
    are unchanged. Both protein references match taxon 266, which is also the species
    in the growth comparison.
  target_ids:
  - METPO:1000612
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000612
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 151 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000612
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
  - METPO:1000612
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only facultative oxygen preference changed from CURATE_ROOT to ALREADY_DEEP.
    Both revisions yield the same 20 pH and salinity recommendations and both fail
    the same assertions.
  target_ids:
  - METPO:1000612
  command: Compare the two sets of priority data and repeat both failed assertions
    on the parent and current revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/facultative_oxygen_preference.yaml
  locator: Definition, examples, both graphs and discussions
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The growth comparison requires growth with and without oxygen. E. coli
    illustrates alternatives, and the P. denitrificans graph traces two routes through
    a respiratory network.
  snapshot_sha256: f078acf73d16767b9b5a5a23e3e875909d3c42ac70c9cbf1d337fa2b507b3a31
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261211T185320Z-denitrification-intermediates-and-preparation-boundaries/review.yaml
  locator: Denitrification intermediates and assay scope
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The denitrification review distinguishes whole-cell gas exchange, action
    of the terminal enzyme and protein sequence identity. It also notes the different
    nitrate concentrations in the oxygen comparison.
  snapshot_sha256: b5504a1044097517298d52df0770aca33327a5834bfd741c1884f80740f7db9a
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/facultative_oxygen_preference-deep-research-falcon.md
  locator: Earlier discussion of nitrate-dependent anoxic growth
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The earlier report distinguishes growth under both conditions from survival
    and treats nitrate respiration as one possible mechanism.
  snapshot_sha256: 5f63089c9e11d9d531591d00f4fef65502bd987d5c681e703e24a489e6af115d
- evidence_id: ecoli
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7747938&retmode=xml
  locator: Review abstract, alternatives to oxygen
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: E. coli can grow with oxygen and can use respiratory acceptors other than
    oxygen or rely on fermentation in its absence.
  snapshot_sha256: 1a9e824a9f5ea4e7cce26c3a31913bfee023671b44f0fd18d1dd1dd67e2a03a9
- evidence_id: preference
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=13130048&retmode=xml
  locator: Abstract, growth of strain K1
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The authors describe aerobic growth and a preference for anaerobic growth
    in the same isolate. Their use of aerotolerant in the taxonomic conclusion makes
    the measurements important.
  snapshot_sha256: 1624f2558d8947e57cab24f3ae7362dba663cca55d57c11ee7f87681ec8f4521
- evidence_id: oldcite
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38279276&retmode=xml
  locator: Title and abstract, organism identification
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The former reference for Bacillus subtilis describes E. coli. The correction
    concerns that citation and does not establish absence of facultative growth in
    Bacillus.
  snapshot_sha256: 2feb53987351c671f5a528cb0e1de89baeda623ab211f815ff2dc58da5810749
- evidence_id: oscillations
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=39548707&retmode=xml
  locator: Title and abstract, combined oscillations
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The earlier E. coli source examines changing oxygen and glucose. The review
    supplies a more direct statement about growth routes.
  snapshot_sha256: 60d42def287a9b72f5a22eebd9d899c7937d6dc3a7a7e69384c098a76566d7e6
- evidence_id: density
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5987163/
  locator: Results, Table 1, Den-N and Aer-N samples
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: Both sets of cultures reached absorbance near 0.91 from an earlier sample
    near 0.30. At the later sample Den-N had produced 14.2 mM dinitrogen and Aer-N
    had produced none detectable. Starting nitrate concentrations differed.
  snapshot_sha256: 1a40f16b08c67ec7d2418b1b2916564d1a9ee8834144eea9c4d89d21f14bf5df
- evidence_id: stage
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5987163/
  locator: Results paragraph and Table 1 note
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The authors call the later sample stationary in the text and late exponential
    in the note. The absorbance identifies the same sample in both places.
  snapshot_sha256: 1a40f16b08c67ec7d2418b1b2916564d1a9ee8834144eea9c4d89d21f14bf5df
- evidence_id: rates
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/
  locator: Table 2 and its footnote, strain list and Results
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: For DSM413, the authors inferred rates of 0.218 and 0.126 per hour from
    oxygen reduction and dinitrogen production, respectively. The studies of individual
    proteins used derivatives of Pd1222. They sometimes used a different gas as the
    proxy for growth.
  snapshot_sha256: f520cbe094f613b94356f05dabe328c8a9ce01b83be1f985cac616c9dc14d835
- evidence_id: product
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3541799/
  locator: Figure 2, Table 2 and the supplied-nitrous-oxide assays
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: Loss of NosZ function changed the end product from dinitrogen to nitrous
    oxide. The authors still observed a positive estimated anoxic growth rate. Their
    separate assay followed reduction of available nitrous oxide as oxygen approached
    depletion.
  snapshot_sha256: f520cbe094f613b94356f05dabe328c8a9ce01b83be1f985cac616c9dc14d835
- evidence_id: locus
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  locator: Indexed abstract of the oxidase gene study
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The study distinguishes the subunit I coding locus from the other two subunit
    genes.
  snapshot_sha256: ac967dba6cd284a4d503936d35c1ae06216e6418600631cc039d7052387884f4
- evidence_id: alternative
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  locator: Indexed abstract, respiratory branches and isoform complementation
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: Either ctaDI or ctaDII could supply subunit I in the functional comparison.
    This oxidase is one of several possible oxygen-reducing branches.
  snapshot_sha256: 9709931ad41364c8f93dfb64acefce8d1bc1ac8f6c0b259c15d38ea795a3e110
- evidence_id: proton
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  locator: Whole-cell study abstract, proton movement
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The authors estimated two translocated protons per two electrons for cytochrome
    c oxidase. This observation supports energy conservation without assigning a quantitative
    ATP yield.
  snapshot_sha256: 8219ad869a389af074c81deacdd2fa78948d7a2aef2974838a3b6446f0b25bcb
- evidence_id: oxidation
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC3053992/
  locator: Abstract and introduction, terminal oxygen reaction
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The enzyme couples four-electron reduction of oxygen to water to formation
    of an electrochemical proton gradient.
  snapshot_sha256: 1629ed8472c34f112dee9d485696e512a9b92065e178e3dd9844f04b9cfb6b1d
- evidence_id: reaction
  kind: database
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search
  locator: Indexed abstract, overall reaction
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The chemical reduction of one oxygen molecule uses four electrons and four
    protons. Translocation of protons across the membrane is a separate part of the
    coupling.
  snapshot_sha256: dc56b8c693512c8f82abb5e70067cce084f448e0fd8a39b9ae60426dcf0a9e42
- evidence_id: ctaref
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/P08305.json
  locator: P08305, taxon 266, entry 134, sequence 1
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The 554-residue ctaDI product carries the IPR000883 cross-reference. The
    example represents one form of the catalytic subunit.
  snapshot_sha256: 93a249f9d99def4ac9afb4927700c57ba40a6e744e6cd91a1a744ac41dae5150
- evidence_id: nosref
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/Q51705.json
  locator: Q51705, taxon 266, entry 136, sequence 1
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The 652-residue NosZ entry links to structure 1FWX. The reference supports
    protein identity at the species level. Whole-cell gas measurements leave sequence
    identity to the measured stock open.
  snapshot_sha256: 7411bce6c7132e43fe726010ef1f51c13555a266ff4cb7a579a3d69bc9a9c5e9
- evidence_id: direction
  kind: database
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0050304
  locator: GO:0050304, molecular function definition
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The ontology equation displays the reaction in the opposite direction to
    the physiological reduction of nitrous oxide. Gas profiles establish the direction
    in the graph.
  snapshot_sha256: 144db55536287c43385ef05c20b6dc336340ca525197db98a2add09d59b34740
- evidence_id: butler
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC9879120/
  locator: Earlier terminal oxidase citation, abstract
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The referenced work measures respiratory capacity in Bacteroides. It cannot
    identify the oxidase responsible for oxygen use by P. denitrificans.
  snapshot_sha256: b56e0c88e57644033e7769a9ca2152d78d7d2dfb600ef903425269a4c5002ab7
- evidence_id: processes
  kind: database
  reference: GO
  locator: GO:0009060, GO:0009061, GO:0006113, GO:0004129 and GO:0045277
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: Distinct terms represent two respiratory processes, fermentation, the oxidase
    reaction and the enzyme complex.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: chemistry
  kind: database
  reference: ChEBI
  locator: CHEBI:15379, CHEBI:15377, CHEBI:17632, CHEBI:17045 and CHEBI:17997
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The chemical nodes distinguish oxygen, water, nitrate, nitrous oxide and
    dinitrogen.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: relations
  kind: database
  reference: RO
  locator: RO:0002233, RO:0002234, RO:0002327 and RO:0002326
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The graph separates reaction inputs and outputs from catalytic activity
    and contribution to a growth route.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: trace
  kind: record_content
  reference: research/facultative_oxygen_preference-respiration-sources-2026-12-28.json
  locator: Source inventory, matched rows and earlier claims
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: All eight prior edges, two citations and both original examples have explicit
    decisions. The inventory identifies references that were replaced without rechecking
    the original paper.
  snapshot_sha256: e0252f94affba33b4194e22b6124096f631e0486d1558e33ca3eb221e2cb8de8
- evidence_id: render
  kind: record_content
  reference: pages/traits/environment/facultative_oxygen_preference.html
  locator: Embedded data and displayed evidence
  accessed_at: '2026-12-28T01:15:22Z'
  support: supports
  summary: The page contains both examples and both graph scopes. It includes the
    protein records, the two organism assignments and the qualifications about sample
    identity and gas measurements.
  snapshot_sha256: 73fd3709c73dd3503316267b8ee05addc851c0d2e8e3f83da0d7c735b8a2a9ea
assessments:
- assessment_id: definition
  area: identity
  topic: What does a facultative oxygen preference establish?
  outcome: supported
  summary: The same organism can grow under both conditions. The term does not specify
    the faster condition. The K1 study illustrates that distinction. E. coli can use
    several routes when oxygen is absent.
  target_ids:
  - METPO:1000612
  evidence_ids:
  - record
  - ecoli
  - preference
- assessment_id: examples
  area: grounding
  topic: Which organisms have direct support?
  outcome: supported
  summary: The E. coli review explicitly addresses aerobic and anaerobic growth. The
    previously assigned B. subtilis reference actually studies E. coli. The revised
    example uses a paired study of P. denitrificans, with a separate taxon for each
    example.
  target_ids:
  - METPO:1000612
  evidence_ids:
  - ecoli
  - oldcite
  - oscillations
  - density
- assessment_id: comparison
  area: quantity
  topic: Did nitrate disappearance identify the respiratory route?
  outcome: supported
  summary: Both sets of Pd1222 cultures consumed nitrate. In the later sample Den-N
    produced 14.2 ± 1.0 mM dinitrogen and Aer-N produced no measurable dinitrogen.
    The authors attributed the aerobic consumption to nitrogen assimilation. Different
    nitrate loads prevent treating oxygen as the sole variable.
  target_ids:
  - METPO:1000612
  evidence_ids:
  - density
  - stage
  - trace
- assessment_id: sampling
  area: quantity
  topic: How were the two samples matched?
  outcome: supported
  summary: The record identifies the samples by absorbance. The growth phase assigned
    to the later sample differs between the text and table note. Both report absorbance
    near 0.9. The two measurements demonstrate growth without giving a doubling time.
  target_ids:
  - METPO:1000612
  evidence_ids:
  - density
  - stage
- assessment_id: estimates
  area: quantity
  topic: What do the growth rate estimates measure?
  outcome: supported
  summary: The oxic and anoxic growth constants for DSM413 come from gas exchange.
    Strains accumulating nitrous oxide required a different readout and had a different
    strain background. An exact growth penalty attributable to one protein cannot
    be inferred.
  target_ids:
  - METPO:1000612
  evidence_ids:
  - rates
  - product
- assessment_id: oxidase
  area: graph
  topic: How does the aerobic branch conserve energy?
  outcome: supported
  summary: The enzyme couples reduction of oxygen to water to proton translocation.
    The proton estimate in whole cells concerns the pump. Four additional protons
    participate in the chemical reduction of one oxygen molecule. These observations
    do not identify a unique oxidase for the growth comparison.
  target_ids:
  - METPO:1000612
  evidence_ids:
  - proton
  - oxidation
  - reaction
  - alternative
  - chemistry
- assessment_id: isoforms
  area: grounding
  topic: Does the subunit sequence identify the oxidase used by the growing cells?
  outcome: supported
  summary: P08305 is the ctaDI product. Either isoform can supply subunit I. The assembled
    complex and its molecular function have separate nodes. There is no sequence or
    flux assignment to the cultures of either study.
  target_ids:
  - METPO:1000612
  evidence_ids:
  - ctaref
  - locus
  - alternative
  - processes
- assessment_id: reduction
  area: graph
  topic: What links NosZ to dinitrogen?
  outcome: supported
  summary: The nitrous oxide reduction experiments and the gas change in the strain
    lacking NosZ support the direction of the terminal reaction. The molecular function
    identifies catalysis and the species reference identifies an enzyme. Maintaining
    two nodes preserves these distinctions.
  target_ids:
  - METPO:1000612
  evidence_ids:
  - product
  - direction
  - nosref
  - previous
  - relations
- assessment_id: growth
  area: graph
  topic: Does growth without oxygen require the last step?
  outcome: supported
  summary: The affected strain continued to show positive estimated anoxic growth
    while accumulating nitrous oxide. NosZ contributes to completion of this route.
    Earlier steps can supply respiratory energy and other organisms can ferment.
  target_ids:
  - METPO:1000612
  evidence_ids:
  - product
  - rates
  - ecoli
  - previous
- assessment_id: prior
  area: provenance
  topic: How are earlier regulatory claims treated?
  outcome: supported
  summary: The previous evidence included general statements about regulators and
    low oxygen respiration in another organism. The revised graph uses species-specific
    observations. The inventory gives a decision for every prior edge and preserves
    the distinction between inaccessible sources and references that were checked
    again.
  target_ids:
  - METPO:1000612
  evidence_ids:
  - trace
  - butler
  - background
- assessment_id: display
  area: evidence
  topic: Do the rendered graphs retain the measurement limits?
  outcome: supported
  summary: Both graphs show supported pathways and indicate where individual enzymes
    remain unresolved. The page separates the two organism examples and exposes both
    protein references. The questions concern oxygen effects and enzyme-specific contributions.
  target_ids:
  - METPO:1000612
  evidence_ids:
  - render
  - record
  - trace
findings: []
actions: []
links:
- research/facultative_oxygen_preference-respiration-sources-2026-12-28.json
- research/facultative_oxygen_preference-respiration-research-2026-12-28.md
- history/records/facultative_oxygen_preference/2026-12-28T010840Z-codex-a909c0.yaml
- data/traits/metabolism/denitrification.yaml
- research/denitrification-causal-sources-2026-12-11.json
- research/traits/environment/facultative_oxygen_preference-deep-research-falcon.md
- reviews/structured/20261211T185320Z-denitrification-intermediates-and-preparation-boundaries/review.yaml
- research/denitrification-causal-research-2026-12-11.md
- data/traits/physiology/oxidase_activity.yaml
- research/oxidase_activity-causal-sources-2026-12-17.json
limitations:
- This is a self-review of archived evidence. The E. coli review, K1 study, oxidase
  gene and isoform studies, proton translocation estimate and overall oxidase reaction
  were checked in indexed abstracts. Some earlier regulation papers were unavailable
  for direct verification.
- The Pd1222 comparison changed nitrate supply along with oxygen. The later sample
  carries different phase names in the Results and table note.
- Gas-based growth rates are indirect. DSM413 and the Pd1222 derivatives differ in
  background. Neither reviewed sequence establishes which oxidase carried the measured
  flux.
- The offline product check skipped 122 entries without adapters. Two optional priority
  assertions failed on the parent revision and on this revision.
tags:
- microbiology
- facultative-growth
- denitrification
```
