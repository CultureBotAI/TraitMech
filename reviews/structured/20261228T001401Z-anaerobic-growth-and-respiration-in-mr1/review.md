# Growth without oxygen and respiration in Shewanella oneidensis MR-1

- Review: 20261228T001401Z-anaerobic-growth-and-respiration-in-mr1
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T00:03:11Z
- Finished UTC: 2026-12-28T00:14:01Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Anoxybacillus strain JW/VK-KG4 grew both with and without oxygen. Strict anaerobes meet the same positive criterion for growth without oxygen. Shewanella oneidensis MR-1 illustrates a respiratory route. Reduced growth on DMSO coincided with higher artificial-donor activity in the DmsE comparison. The proposed electron path remains open.

## Scope And Provenance

Review the definition and its scope, all three examples, the two growth graphs, three protein examples, the prior claims and the two discussion questions.

Selection: The previous graph mixed anaerobic growth with inhibition by oxygen. A growth comparison in MR-1 permits a specific respiratory explanation alongside the general classification.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base 5d18aaa133cb8121fb2835e837266400ffccd066.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000603 | data/traits/environment/anaerobic.yaml | maintained | anaerobic |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000603 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000603 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000603 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000603 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000603 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000603 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000603 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000603 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000603 | The UniProt audit reported no findings for 647 uses. |
| ground nodes | passed | True | METPO:1000603 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000603 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000603 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000603 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000603 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000603 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000603 | The discussion index gained two open questions linked to the two graphs. |
| validate history | passed | True | METPO:1000603 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000603 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000603 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000603 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000603 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000603 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000603 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000603 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000603 | All 984 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000603 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | METPO:1000603 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | METPO:1000603 | Two independent parses located 22 excerpts in ten text blocks from seven publications. Additional checks covered Figures 2 and 5, three genomic translations and all ten prior edges. |
| rendered | passed | True | METPO:1000603 | The generated page contains the twelve nodes, ten edges, three cited taxa and three protein examples. The check covered the HTML, embedded graph data and evidence text. It did not exercise browser interactions. |
| taxonomy | passed | True | METPO:1000603 | All 984 examples resolved. The 88 earlier label differences elsewhere are unchanged. All three protein examples match the MR-1 taxon NCBITaxon:211586. |
| qc | passed | True | METPO:1000603 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000603 | All 133 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000603 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000603 | Only the node and example counts changed for anaerobic. Its action remains CURATE_ROOT. Both versions produce the same rendered dashboard and the same 20 pH and salinity recommendations. The same two assertions fail in both versions. |

## Scientific And Domain Assessments

### What distinguishes anaerobic growth from oxygen sensitivity?

identity: supported. Targets: METPO:1000603.

A population must grow without oxygen to demonstrate the recorded phenotype. The two growth measurements in JW/VK-KG4 show why an inability to grow in oxygen cannot be part of the general definition. The chapter supplies evidence for the narrower usage.

### Which comparisons belong on the observational graph?

graph: supported. Targets: METPO:1000603.

The strict isolates and the facultative example share the ability to multiply in anoxia. Parallel associations describe that overlap without changing the parent classification. The final edge makes the observation of growth explicit.

### Does the changed species name refer to the measured culture?

grounding: supported. Targets: METPO:1000603.

The earlier abstract links JW/VK-KG4 with DSM 14988. The later species study supplies the synonymy. A species-level label accommodates the change without moving the growth measurements to AB04.

### How do fermentation and respiration relate to this phenotype?

graph: supported. Targets: METPO:1000603.

The Kamchatka isolate fermented glucose under the anaerobic condition in which the investigators reported doubling. The Lake Constance isolate supplies separate evidence of fermentation products. Respiration using another terminal acceptor provides a distinct route to anaerobic growth.

### Which effects support a role of the Dms system?

graph: supported. Targets: METPO:1000603.

The nonpolar loss of DmsB strongly impaired growth on DMSO. Growth in the nonpolar DmsE comparison is intermediate. The reported lack of a corresponding defect with fumarate argues for an acceptor-specific explanation. The polar interruption cannot isolate the effect of DmsE.

### Can the activity measurement stand in for growth?

quantity: supported. Targets: METPO:1000603.

The roughly 3.5-fold increase refers to reductase activity with an artificial donor. In the same genetic comparison the growth curve remains below MR-1. The activity value gives neither the fold change in growth nor the rate of electron transfer in the intact respiratory chain.

### Which numbers can be compared?

quantity: supported. Targets: METPO:1000603.

The two doubling times concern one glucose comparison. Figure 2B in the separate MR-1 study follows optical density over time and displays ranges of duplicate cultures. It supplies no direct viable counts. The graph makes no numerical comparison between species.

### What do the reference proteins establish?

grounding: supported. Targets: METPO:1000603.

All three translations match the archived sequences and the example taxon. The protein references establish locus identity. The direct DmsB comparison and the inferred role of DmsA provide different levels of evidence. Neither the family match for DmsE nor the sequence comparison establishes its immediate partners.

### Do the edges express a specific route to the phenotype?

graph: supported. Targets: METPO:1000603.

The two protein nodes describe contributions to anaerobic respiration in the named strain. DMSO is an input in this case. The remaining edges link respiration to observed growth and growth in the absence of oxygen to the environmental phenotype. The graph does not require DMSO in all anaerobes.

### What happened to the earlier oxygen stress claims?

provenance: supported. Targets: METPO:1000603.

The earlier graph grouped low oxygen and no oxygen together and included six edges without excerpts. The inventory records the original references and reasons for each change. Oxygen injury and protective enzymes remain plausible in particular settings. They cannot be assigned to every population that grows without oxygen.

### Can the measurements and interpretation be distinguished on the page?

evidence: supported. Targets: METPO:1000603.

The rendered record separates the two growth questions, reports the direction of the comparison, and leaves the electron path open. The article figures and archived descriptions can be traced from the source inventory. The related review addresses the narrower respiratory trait.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/anaerobic.yaml; Definition, PATO cross-reference, strain examples, graphs and open questions | supports | The record requires growth without molecular oxygen. It does not assert that oxygen inhibits all examples or that fermentation is obligatory. |
| previous | reviews/structured/20261211T110924Z-dmso-native-genetics-membrane-activity/review.yaml; Native DMSO genetics and activity measurements | supports | The DMSO respiration review identifies the MR-1 comparison and separates it from an experiment in another organism. It flags the limits of the artificial donor assay and of the proposed electron path. |
| background | research/traits/environment/anaerobic-deep-research-falcon.md; Earlier synthesis, sections on oxygen exclusion and limitations | supports | The report distinguishes metabolism in anoxia from exposure to oxygen. It cautions against inferring lethality, or explaining the phenotype by the absence of individual antioxidant enzymes. |
| terms | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=21413255&amp;retmode=xml; Indexed abstract of the chapter on anaerobes, PMID:21413255 | supports | The older excerpt is exact. The chapter treats facultative organisms separately and reserves the noun anaerobes for those that cannot grow in oxygen. That usage is narrower than the growth property in this record. |
| cold | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=14129668&amp;retmode=xml; Indexed abstract, eleven isolates | supports | The isolates reportedly grew only in the absence of oxygen. Their restriction goes beyond a positive observation of anaerobic growth. |
| lake | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=34198168&amp;retmode=xml; Indexed title, isolate description and product list in the abstract | supports | The title calls the bacterium strictly anaerobic. The abstract identifies BoRhaA from Lake Constance and names fermentation products. The products alone do not give a growth rate. |
| times | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=16142505&amp;retmode=xml; Indexed abstract, growth comparison and strain synonyms | supports | The investigators report doubling times of 34 minutes with oxygen and 40 minutes without oxygen for glucose in JW/VK-KG4. They identify lactate as the major anaerobic fermentation product. They give DSM 14988 as an alternate designation for the same isolate. |
| names | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=36087143&amp;retmode=xml; Indexed abstract, genome comparisons and conclusion | supports | The later study assigns Anoxybacillus kamchatkensis DSM 14988 to A. ayderensis. The two type strains in the study remain distinct cultures. |
| alternatives | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=7747938&amp;retmode=xml; Indexed abstract of the facultative metabolism review | supports | The authors describe anaerobic respiration with several electron acceptors and distinguish it from fermentation. This is a classification of metabolic routes. The illustrated MR-1 experiment is separate. |
| study | https://pmc.ncbi.nlm.nih.gov/articles/PMC1450229/; Abstract and Results on the two gene clusters | supports | The authors identify MR-1 and distinguish the two clusters. Their growth comparison addresses DMSO as a respiratory acceptor. They report no corresponding impairment on fumarate. The cited supplementary control figure was unavailable. |
| assay | https://pmc.ncbi.nlm.nih.gov/articles/PMC1450229/; Results immediately preceding Figure 2 and the account of complementation | supports | Relative to the parent, the nonpolar dmsE deletion had higher reductase activity with an artificial donor and higher dmsFAB transcript levels. The tagged DmsB comparison showed partial recovery. The report of recovery with untagged DmsB lacks displayed data. |
| curves | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5f25/1450229/c61995242820/zpq0110615760002.jpg; Figure 2A and 2B | supports | Panel A measures expression. In panel B the squares reach the highest optical density, followed by the upward triangles. The diamonds and downward triangles remain close to the bottom. The legend defines the symbols and the range of duplicate cultures. |
| model | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5f25/1450229/b688289d8fab/zpq0110615760005.jpg; Figure 5 with the Discussion | supports | The drawing places DmsE between other components of a proposed transfer path. The arrows express a model. They cannot establish a physical interaction or the flux through a particular step. |
| translations | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AE014299&amp;rettype=gbwithparts&amp;retmode=text; AE014299.2, features SO_1429, SO_1430 and SO_1427 | supports | The complete annotated translations of AAN54494.1, AAN54495.1 and AAN54492.1 match Q8EH03, Q8EH02 and Q8EH05 respectively. Sequence identity anchors the examples to the reference genome. |
| entries | https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A211586+AND+%28gene_exact%3AdmsA+OR+gene_exact%3AdmsB+OR+gene_exact%3AdmsE+OR+gene_exact%3AdmsF%29&amp;format=json&amp;size=500; UniProt query snapshot, gene names, ordered loci, proteome and sequences | supports | The three selected entries are unreviewed members of the MR-1 proteome. The DmsA, DmsB and DmsE reference lengths are respectively 836, 224 and 318 residues. The versions and sequence checksums are recorded individually in the inventory. |
| family | https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR020015/; InterPro family IPR020015 | supports | The family describes DmsE decaheme cytochromes. The corresponding MR-1 record includes this family cross-reference. |
| module | https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011888/; InterPro family IPR011888 | supports | The family covers DmsA and YnfE. It is too narrow to identify the complete DmsAB module, which contains two different subunits. |
| acceptor | https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28262; CHEBI:28262, identity and definition | supports | The chemical term describes dimethyl sulfoxide. Its role in the specific growth comparison comes from the primary study. |
| processes | GO; GO:0009061, GO:0006113 and GO:0008283 | supports | Anaerobic respiration, fermentation and population proliferation represent separate processes. The first two can contribute to the third under the conditions in the respective examples. |
| property | PATO:0001456; Definition of anaerobic in the local release | supports | The quality describes independence from oxygen. It does not require oxygen toxicity. |
| relations | RO; RO:0002326 and RO:0002233 | supports | The contributory relation limits a role to one route. The input relation identifies the respiratory acceptor within that route. |
| trace | research/anaerobic-respiratory-growth-sources-2026-12-28.json; Source representations, previous claims, sequence and figure digests | supports | The inventory provides a disposition for each earlier edge and record citation, including the examples that could not be checked against original sources. It distinguishes the primary results from the proposed model. |
| render | pages/traits/environment/anaerobic.html; Rendered examples, graphs and evidence | supports | Both graphs identify growth without oxygen as the defining observation. The MR-1 examples are attached to their respective protein nodes and each question points to the intended graph. |

## Limits And Additional Notes

- This is a self-review using archived evidence. The full MR-1 article and its original Figures 2 and 5 were examined. The other six sources were checked through indexed titles and abstracts, including the chapter abstract.
- The fumarate and tagged-protein comparisons rely on the text because the supplementary plots were unavailable. The paper reports untagged complementation without showing data. No points were digitized.
- The three protein entries are unreviewed. Agreement with the genome translations does not independently certify the experimental stocks. The proposed electron path and energy yield remain unresolved.
- The former references that were set aside were not all available for direct rechecking. The inventory identifies their previous uses.
- The offline product check skipped 122 entries without adapters. Two optional priority assertions also failed on the parent revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T001401Z-anaerobic-growth-and-respiration-in-mr1
kind: record
repository: CultureBotAI/TraitMech
title: Growth without oxygen and respiration in Shewanella oneidensis MR-1
started_at: '2026-12-28T00:03:11Z'
finished_at: '2026-12-28T00:14:01Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator compared the primary figures and text, resolved
    strain identifiers, checked the archived translations and verified the committed
    record and rendered evidence.
skill: .claude/skills/research-causal-graphs/SKILL.md
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Anoxybacillus strain JW/VK-KG4 grew both with and without oxygen. Strict
  anaerobes meet the same positive criterion for growth without oxygen. Shewanella
  oneidensis MR-1 illustrates a respiratory route. Reduced growth on DMSO coincided
  with higher artificial-donor activity in the DmsE comparison. The proposed electron
  path remains open.
scope:
  description: Review the definition and its scope, all three examples, the two growth
    graphs, three protein examples, the prior claims and the two discussion questions.
  selection: The previous graph mixed anaerobic growth with inhibition by oxygen.
    A growth comparison in MR-1 permits a specific respiratory explanation alongside
    the general classification.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000603
source:
  git_revision: 5d18aaa133cb8121fb2835e837266400ffccd066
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
    sha256: c27b78e719d912203f211101ff3f61e27003b64e60c3962ab1cf393a016acda1
    role: context
  - path: app/discussions/data.js
    sha256: 6371696b20dec600980df5bfcb4b9e262ae26ed45d135f69ee90bdbcc0759306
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
    sha256: 2a043021de07f6c897101ef96eceb27875b489ec9b93470f87563cb679ce9dc9
    role: context
  - path: dashboard/index.html
    sha256: e34ef54f8fc27e4ea308637b029ff76f8cef8f9dfde355e8f73dfbccb3558b5f
    role: context
  - path: data/traits/environment/aerobic.yaml
    sha256: 5dc5609f2fe58c2bc0b7a95a38a5593fa48dfb71a16b92c683311d79d0005768
    role: context
  - path: data/traits/environment/aerotolerant.yaml
    sha256: 4ae40096583868e5ab9b31f8aec3a81a09938faf24391f57a6a34b32b2efb3a8
    role: context
  - path: data/traits/environment/anaerobic.yaml
    sha256: 8162b61d5a28127006ccacdc34c59328eb9e621a101024a9c0b89f577992630e
    role: target
  - path: data/traits/environment/facultative_oxygen_preference.yaml
    sha256: 146151a10541d48d38410435c282cd022bbafa9630e1f004771c6b85c18c3e6f
    role: context
  - path: data/traits/environment/facultatively_anaerobic.yaml
    sha256: 705d29c245efc54d1c2df91e2bf8e69ab9be31ec09bf19c60acddbcd6a895ccf
    role: context
  - path: data/traits/environment/obligately_anaerobic.yaml
    sha256: 1b12125f8ec6d84631f89b837dd2568e670cdeca8997b3afabca31c122130a60
    role: context
  - path: data/traits/environment/oxygen_preference.yaml
    sha256: 16829173ea947f2fef083f673c51519aad962d6812fcd54826ea86f055c5a40b
    role: context
  - path: data/traits/environment/strictly_anaerobic.yaml
    sha256: f7872f0e68be32ac4e6ccb62c33212750018544dfe7ab67446f1e1b1b2893bd0
    role: context
  - path: data/traits/metabolism/anaerobic_respiration.yaml
    sha256: 3c97929df4d9214ae89022e50bd7e7b3f8058c9bbce9994fa3ee42277e1e9dbb
    role: context
  - path: data/traits/metabolism/dimethyl_sulfoxide_respiration.yaml
    sha256: 9b0217375b50a89f81320d9446f5a144a9906eaa956e4c48c17d35dc0dfc6ef9
    role: context
  - path: data/traits/metabolism/fermentation.yaml
    sha256: 5ae59f70f8f7a71806db0bac3a07c9773cef674b2677a1736545ee5321b91e0c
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
  - path: history/records/anaerobic/2026-12-28T000711Z-codex-b046ee.yaml
    sha256: a87a9c65a851ba5880f0511b90da7381c90d4162b1716367d579d98434e2e164
    role: context
  - path: history/records/dimethyl_sulfoxide_respiration/2026-09-15T025331Z-codex-7f5282.yaml
    sha256: 0ea3d537d6fca6f2c0ce035768679307481e9ddfd3219470cdf1f8f4d536b637
    role: context
  - path: history/records/dimethyl_sulfoxide_respiration/2026-12-11T104728Z-codex-2b5db5.yaml
    sha256: d3f2c0005ca336341c6141d04bc5de7eaaacd18b40e4e7b90b408899fae7256e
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
    sha256: c9e08ac61a14af62fef31225902fc83614100313dfc89c6eb388c736ffd02476
    role: context
  - path: pages/category/ecology.html
    sha256: f0abada77d7ca3bc44490d5e444a246262f1a0b4fd36767d6bdfaed06e260d83
    role: context
  - path: pages/category/environment.html
    sha256: 451e6c7b51f09dc168a23c7541e5611b2eeb554a6f15fb5aff744dc417358cb4
    role: context
  - path: pages/category/genomics.html
    sha256: cfe0ae47cdf524482e24a8c1d012ab925124eb260c652dae04f8343ac9145488
    role: context
  - path: pages/category/metabolism.html
    sha256: 350a575f07eea3c4dc9941de06eff4cf153915994d10dd02f317fccfc09ddb98
    role: context
  - path: pages/category/morphology.html
    sha256: e48d3319b78470770a4b2f4069d47ec9b16b8b7a7746ad4589c0467ead0551cc
    role: context
  - path: pages/category/observation.html
    sha256: 0203f1cc2a8a94d7032099043332165d652d45fd1065cbcfe79ea9816f2cb8dc
    role: context
  - path: pages/category/other.html
    sha256: 5b8803301a01770c7d45eb93c9f47f80290867b65cd0983fb749e8f0413d4e8d
    role: context
  - path: pages/category/physiology.html
    sha256: 4dfdd9afd83e04794ac1be7ef9b53f458849d79ee70bc964028d585d313cba93
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 18c8107687d3e56f078fc3e98884e864b3b361ac2fbd92310d87011138c59265
    role: context
  - path: pages/category/upper.html
    sha256: bbfe30d5018c1d4b095ab25cf4f0a21e23d2c194b00af14a84aff0afe46d9cca
    role: context
  - path: pages/data/traits.json
    sha256: d818378e241a22ae163432155cea2a77f30ea9d50d0bf6665a7af538ac42df0f
    role: context
  - path: pages/graph.html
    sha256: 373d6b0a26931a293b4da3961c5aaeb48136759aa0afe2e6f87ec97f4ac1b06e
    role: context
  - path: pages/index.html
    sha256: 36f97d637b7aa5b039dc517bc74ccfd805f3e7a6d9b35dc873d2c5628e8ec620
    role: context
  - path: pages/map.html
    sha256: a236f97fca4754e38936b8def06075330112eed5b6b484ffc10e6e6cb286daa7
    role: context
  - path: pages/sequence-map.html
    sha256: c5615bb0a99d5d10369be4f494cd1309530493d253a7fc2554158d5b1009ec2f
    role: context
  - path: pages/traits/environment/anaerobic.html
    sha256: 73310db782da67ecb9cc511ff8182e73fe075d297248f1ac2136972b5c5c9da8
    role: context
  - path: pages/traits/metabolism/dimethyl_sulfoxide_respiration.html
    sha256: 5913455b711e4955ae25bf88f4fd0480e7e195f5c8d3aefc9dd0dfbfd809652d
    role: context
  - path: pages/umap.html
    sha256: 69314ffc393ffef3e75821df1eb7fd9c6a23ffef573cbf86258df36e168cc25b
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 09484ea95c6cdbbe6a1493c77f6da0f739f87d0abc06e1a94a24a4c1b46a0612
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: f517b5d02bb9c3cd668e628a218c944779399a49cf6f3b95d606590a2d7ae888
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: dcfcd4c7c2a07c3cf0b6969f5be2816f908fc106f0d49edd5c1317aec8d6e3b1
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 5523ac5e5000fc0d3e9e9f0a55ea09003555f0ce3967b4282accd3f392a045c6
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: 1b5579fa947062728d987c0081cc36059191360dd4375db7d17eeecce6c9fa69
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 3e09cf0c9b803b696741d9e18d44e4f59791fa263a87af06ad43b68f05a947de
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 0b208817e1025c943b7285be14a4c399c607abdc7fd3489846f3003bbc7d7139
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
    sha256: 3e80a6fb3059d1321d1a552b4ef9d56afae1b0b9419574829f7b27111a376e6d
    role: context
  - path: research/anaerobic-respiratory-growth-research-2026-12-28.md
    sha256: 1cac2627fbe4c612795e514af256547cefb1004ad62a10ac513debcb1f64e35f
    role: context
  - path: research/anaerobic-respiratory-growth-sources-2026-12-28.json
    sha256: d2f846b78da00d5b6877ed2d68879d38699df4ee203daa4c79d4aba613464e57
    role: context
  - path: research/dmso-causal-research-2026-12-11.md
    sha256: ce50fc2a6b01afad8b483c3ac1146f86e2f4f2502d990f0c8eb3f45d4fcb6066
    role: context
  - path: research/dmso-causal-sources-2026-12-11.json
    sha256: 586fb7843e57f0f284827f0540bda8e39f81238288ab5424b9da2af524f45ffa
    role: context
  - path: research/microbe-causal-research-2026-12-17.md
    sha256: 420eaed13cf23fd9b3decebeafb13741c197ecf637c78a8bb0a5c1ffec47594d
    role: context
  - path: research/microbe-causal-sources-2026-12-17.json
    sha256: 3e1b1b3b2b43f881b37efd920d4ab92f8f2201173059e85c2d8031670b9147f6
    role: context
  - path: research/traits/environment/anaerobic-deep-research-falcon.md
    sha256: 88d19a671c32cb835159227abc0f17de7a8c531be56afa45717d35f79012fdea
    role: context
  - path: reviews/structured/20261211T110924Z-dmso-native-genetics-membrane-activity/review.md
    sha256: 2a7db5f56507da1aadba21916592f40d8925a3cb18fe0ab889270977ec6bdde9
    role: context
  - path: reviews/structured/20261211T110924Z-dmso-native-genetics-membrane-activity/review.yaml
    sha256: 275b2134262c3ecbefd7d0d93b6aa28c04463eb568bf38c692a7f3be34ffbff2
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
  target_id: METPO:1000603
  path: data/traits/environment/anaerobic.yaml
  label: anaerobic
  ownership_note: Test evidence of growth without oxygen, distinguishing growth from
    oxygen sensitivity and a specific respiratory contribution from a universal requirement.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 647 uses.
  target_ids:
  - METPO:1000603
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions linked to the two graphs.
  target_ids:
  - METPO:1000603
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000603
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
  - METPO:1000603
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
  - METPO:1000603
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000603
  command: just validate data/traits/environment/anaerobic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000603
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
  - METPO:1000603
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
  - METPO:1000603
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000603
  command: just validate-strict data/traits/environment/anaerobic.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 984 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000603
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
  - METPO:1000603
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
  - METPO:1000603
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: Two independent parses located 22 excerpts in ten text blocks from seven
    publications. Additional checks covered Figures 2 and 5, three genomic translations
    and all ten prior edges.
  target_ids:
  - METPO:1000603
  command: Compare exact passages with two parsers and check the archived images and
    sequences
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page contains the twelve nodes, ten edges, three cited taxa
    and three protein examples. The check covered the HTML, embedded graph data and
    evidence text. It did not exercise browser interactions.
  target_ids:
  - METPO:1000603
  command: Compare both rendered graphs and the discussion data with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 984 examples resolved. The 88 earlier label differences elsewhere are
    unchanged. All three protein examples match the MR-1 taxon NCBITaxon:211586.
  target_ids:
  - METPO:1000603
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000603
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 133 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000603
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
  - METPO:1000603
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only the node and example counts changed for anaerobic. Its action remains
    CURATE_ROOT. Both versions produce the same rendered dashboard and the same 20
    pH and salinity recommendations. The same two assertions fail in both versions.
  target_ids:
  - METPO:1000603
  command: Compare both priority dashboards and rerun the two failed assertions with
    both versions of the corpus
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/anaerobic.yaml
  locator: Definition, PATO cross-reference, strain examples, graphs and open questions
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The record requires growth without molecular oxygen. It does not assert
    that oxygen inhibits all examples or that fermentation is obligatory.
  snapshot_sha256: 8162b61d5a28127006ccacdc34c59328eb9e621a101024a9c0b89f577992630e
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261211T110924Z-dmso-native-genetics-membrane-activity/review.yaml
  locator: Native DMSO genetics and activity measurements
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The DMSO respiration review identifies the MR-1 comparison and separates
    it from an experiment in another organism. It flags the limits of the artificial
    donor assay and of the proposed electron path.
  snapshot_sha256: 275b2134262c3ecbefd7d0d93b6aa28c04463eb568bf38c692a7f3be34ffbff2
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/anaerobic-deep-research-falcon.md
  locator: Earlier synthesis, sections on oxygen exclusion and limitations
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The report distinguishes metabolism in anoxia from exposure to oxygen.
    It cautions against inferring lethality, or explaining the phenotype by the absence
    of individual antioxidant enzymes.
  snapshot_sha256: 88d19a671c32cb835159227abc0f17de7a8c531be56afa45717d35f79012fdea
- evidence_id: terms
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=21413255&retmode=xml
  locator: Indexed abstract of the chapter on anaerobes, PMID:21413255
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The older excerpt is exact. The chapter treats facultative organisms separately
    and reserves the noun anaerobes for those that cannot grow in oxygen. That usage
    is narrower than the growth property in this record.
  snapshot_sha256: 00b0f4c6f8a1ddb41520e4bbd2400565f94c021ad934b2a1455e04edb26b9ad6
- evidence_id: cold
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=14129668&retmode=xml
  locator: Indexed abstract, eleven isolates
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The isolates reportedly grew only in the absence of oxygen. Their restriction
    goes beyond a positive observation of anaerobic growth.
  snapshot_sha256: d1b8eb7fe9ca400d745c019430a64757b6ab2f53b366d250039ae45cebd8c0ee
- evidence_id: lake
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34198168&retmode=xml
  locator: Indexed title, isolate description and product list in the abstract
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The title calls the bacterium strictly anaerobic. The abstract identifies
    BoRhaA from Lake Constance and names fermentation products. The products alone
    do not give a growth rate.
  snapshot_sha256: f4e9b5cf7b5251bae4f3aa1ba58ec86550951bd78fea4ca3399c2451a5f0ce08
- evidence_id: times
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=16142505&retmode=xml
  locator: Indexed abstract, growth comparison and strain synonyms
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The investigators report doubling times of 34 minutes with oxygen and 40
    minutes without oxygen for glucose in JW/VK-KG4. They identify lactate as the
    major anaerobic fermentation product. They give DSM 14988 as an alternate designation
    for the same isolate.
  snapshot_sha256: a815e832d24401523c563f3c9aa8e706e82ba01e53865098e088800588caa5bd
- evidence_id: names
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36087143&retmode=xml
  locator: Indexed abstract, genome comparisons and conclusion
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The later study assigns Anoxybacillus kamchatkensis DSM 14988 to A. ayderensis.
    The two type strains in the study remain distinct cultures.
  snapshot_sha256: e158db7d35e8293e04de37b912b510a1145ef9f1777046299a2fe04832c126d8
- evidence_id: alternatives
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7747938&retmode=xml
  locator: Indexed abstract of the facultative metabolism review
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The authors describe anaerobic respiration with several electron acceptors
    and distinguish it from fermentation. This is a classification of metabolic routes.
    The illustrated MR-1 experiment is separate.
  snapshot_sha256: 1a9e824a9f5ea4e7cce26c3a31913bfee023671b44f0fd18d1dd1dd67e2a03a9
- evidence_id: study
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC1450229/
  locator: Abstract and Results on the two gene clusters
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The authors identify MR-1 and distinguish the two clusters. Their growth
    comparison addresses DMSO as a respiratory acceptor. They report no corresponding
    impairment on fumarate. The cited supplementary control figure was unavailable.
  snapshot_sha256: 73e98040568bf1ddfc3a40f6698f4ad3b33509fc7a24c94583dba093102b2aa4
- evidence_id: assay
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC1450229/
  locator: Results immediately preceding Figure 2 and the account of complementation
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: Relative to the parent, the nonpolar dmsE deletion had higher reductase
    activity with an artificial donor and higher dmsFAB transcript levels. The tagged
    DmsB comparison showed partial recovery. The report of recovery with untagged
    DmsB lacks displayed data.
  snapshot_sha256: 73e98040568bf1ddfc3a40f6698f4ad3b33509fc7a24c94583dba093102b2aa4
- evidence_id: curves
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5f25/1450229/c61995242820/zpq0110615760002.jpg
  locator: Figure 2A and 2B
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: Panel A measures expression. In panel B the squares reach the highest optical
    density, followed by the upward triangles. The diamonds and downward triangles
    remain close to the bottom. The legend defines the symbols and the range of duplicate
    cultures.
  snapshot_sha256: 3a7d1568a801992a37772f4acf21c95b53285383d57c95ff28d919e3dd0f7533
- evidence_id: model
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5f25/1450229/b688289d8fab/zpq0110615760005.jpg
  locator: Figure 5 with the Discussion
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The drawing places DmsE between other components of a proposed transfer
    path. The arrows express a model. They cannot establish a physical interaction
    or the flux through a particular step.
  snapshot_sha256: 154ecfbcb4d6a0dba6af0cf6cbe391c42deb0a446a39796f107e58d3e1fcb77f
- evidence_id: translations
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=AE014299&rettype=gbwithparts&retmode=text
  locator: AE014299.2, features SO_1429, SO_1430 and SO_1427
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The complete annotated translations of AAN54494.1, AAN54495.1 and AAN54492.1
    match Q8EH03, Q8EH02 and Q8EH05 respectively. Sequence identity anchors the examples
    to the reference genome.
  snapshot_sha256: 24867620ed19ec41ecc65c2cadc102116af035f94a76adbfe54b61bba78fb308
- evidence_id: entries
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/search?query=organism_id%3A211586+AND+%28gene_exact%3AdmsA+OR+gene_exact%3AdmsB+OR+gene_exact%3AdmsE+OR+gene_exact%3AdmsF%29&format=json&size=500
  locator: UniProt query snapshot, gene names, ordered loci, proteome and sequences
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The three selected entries are unreviewed members of the MR-1 proteome.
    The DmsA, DmsB and DmsE reference lengths are respectively 836, 224 and 318 residues.
    The versions and sequence checksums are recorded individually in the inventory.
  snapshot_sha256: d7b228a98f688090d5457561f48041f1435b2fd6d6a7b3188a3171dea11929ca
- evidence_id: family
  kind: database
  reference: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR020015/
  locator: InterPro family IPR020015
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The family describes DmsE decaheme cytochromes. The corresponding MR-1
    record includes this family cross-reference.
  snapshot_sha256: 2fbc2fc62ab2f4057c7890633be892c1b92786eac9b2a26fc25dfa3807cd44a7
- evidence_id: module
  kind: database
  reference: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR011888/
  locator: InterPro family IPR011888
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The family covers DmsA and YnfE. It is too narrow to identify the complete
    DmsAB module, which contains two different subunits.
  snapshot_sha256: f6f0ac11257fb53db5a14907af9c7053aafe4acddc42c9724c920e59a6f392e2
- evidence_id: acceptor
  kind: database
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms?obo_id=CHEBI%3A28262
  locator: CHEBI:28262, identity and definition
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The chemical term describes dimethyl sulfoxide. Its role in the specific
    growth comparison comes from the primary study.
  snapshot_sha256: 0b338f9061991f4f53a42ec0e535911b4edf5cc427992889bc17a292cd83562d
- evidence_id: processes
  kind: database
  reference: GO
  locator: GO:0009061, GO:0006113 and GO:0008283
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: Anaerobic respiration, fermentation and population proliferation represent
    separate processes. The first two can contribute to the third under the conditions
    in the respective examples.
  snapshot_sha256: b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc
- evidence_id: property
  kind: database
  reference: PATO:0001456
  locator: Definition of anaerobic in the local release
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The quality describes independence from oxygen. It does not require oxygen
    toxicity.
  snapshot_sha256: 9b65efdf7d8d96bafd54637041cc615404ac2c88608efbcf54efa0a369bb1f75
- evidence_id: relations
  kind: database
  reference: RO
  locator: RO:0002326 and RO:0002233
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The contributory relation limits a role to one route. The input relation
    identifies the respiratory acceptor within that route.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: trace
  kind: record_content
  reference: research/anaerobic-respiratory-growth-sources-2026-12-28.json
  locator: Source representations, previous claims, sequence and figure digests
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: The inventory provides a disposition for each earlier edge and record citation,
    including the examples that could not be checked against original sources. It
    distinguishes the primary results from the proposed model.
  snapshot_sha256: d2f846b78da00d5b6877ed2d68879d38699df4ee203daa4c79d4aba613464e57
- evidence_id: render
  kind: record_content
  reference: pages/traits/environment/anaerobic.html
  locator: Rendered examples, graphs and evidence
  accessed_at: '2026-12-28T00:14:01Z'
  support: supports
  summary: Both graphs identify growth without oxygen as the defining observation.
    The MR-1 examples are attached to their respective protein nodes and each question
    points to the intended graph.
  snapshot_sha256: 73310db782da67ecb9cc511ff8182e73fe075d297248f1ac2136972b5c5c9da8
assessments:
- assessment_id: identity
  area: identity
  topic: What distinguishes anaerobic growth from oxygen sensitivity?
  outcome: supported
  summary: A population must grow without oxygen to demonstrate the recorded phenotype.
    The two growth measurements in JW/VK-KG4 show why an inability to grow in oxygen
    cannot be part of the general definition. The chapter supplies evidence for the
    narrower usage.
  target_ids:
  - METPO:1000603
  evidence_ids:
  - record
  - terms
  - property
  - times
  - cold
- assessment_id: scope
  area: graph
  topic: Which comparisons belong on the observational graph?
  outcome: supported
  summary: The strict isolates and the facultative example share the ability to multiply
    in anoxia. Parallel associations describe that overlap without changing the parent
    classification. The final edge makes the observation of growth explicit.
  target_ids:
  - METPO:1000603
  evidence_ids:
  - cold
  - lake
  - times
  - alternatives
  - record
- assessment_id: isolate
  area: grounding
  topic: Does the changed species name refer to the measured culture?
  outcome: supported
  summary: The earlier abstract links JW/VK-KG4 with DSM 14988. The later species
    study supplies the synonymy. A species-level label accommodates the change without
    moving the growth measurements to AB04.
  target_ids:
  - METPO:1000603
  evidence_ids:
  - times
  - names
- assessment_id: routes
  area: graph
  topic: How do fermentation and respiration relate to this phenotype?
  outcome: supported
  summary: The Kamchatka isolate fermented glucose under the anaerobic condition in
    which the investigators reported doubling. The Lake Constance isolate supplies
    separate evidence of fermentation products. Respiration using another terminal
    acceptor provides a distinct route to anaerobic growth.
  target_ids:
  - METPO:1000603
  evidence_ids:
  - times
  - lake
  - alternatives
  - study
  - processes
- assessment_id: contrast
  area: graph
  topic: Which effects support a role of the Dms system?
  outcome: supported
  summary: The nonpolar loss of DmsB strongly impaired growth on DMSO. Growth in the
    nonpolar DmsE comparison is intermediate. The reported lack of a corresponding
    defect with fumarate argues for an acceptor-specific explanation. The polar interruption
    cannot isolate the effect of DmsE.
  target_ids:
  - METPO:1000603
  evidence_ids:
  - study
  - curves
  - assay
  - acceptor
- assessment_id: activity
  area: quantity
  topic: Can the activity measurement stand in for growth?
  outcome: supported
  summary: The roughly 3.5-fold increase refers to reductase activity with an artificial
    donor. In the same genetic comparison the growth curve remains below MR-1. The
    activity value gives neither the fold change in growth nor the rate of electron
    transfer in the intact respiratory chain.
  target_ids:
  - METPO:1000603
  evidence_ids:
  - assay
  - curves
  - model
- assessment_id: units
  area: quantity
  topic: Which numbers can be compared?
  outcome: supported
  summary: The two doubling times concern one glucose comparison. Figure 2B in the
    separate MR-1 study follows optical density over time and displays ranges of duplicate
    cultures. It supplies no direct viable counts. The graph makes no numerical comparison
    between species.
  target_ids:
  - METPO:1000603
  evidence_ids:
  - times
  - curves
  - study
- assessment_id: role
  area: grounding
  topic: What do the reference proteins establish?
  outcome: supported
  summary: All three translations match the archived sequences and the example taxon.
    The protein references establish locus identity. The direct DmsB comparison and
    the inferred role of DmsA provide different levels of evidence. Neither the family
    match for DmsE nor the sequence comparison establishes its immediate partners.
  target_ids:
  - METPO:1000603
  evidence_ids:
  - entries
  - translations
  - family
  - module
  - study
  - model
- assessment_id: relations
  area: graph
  topic: Do the edges express a specific route to the phenotype?
  outcome: supported
  summary: The two protein nodes describe contributions to anaerobic respiration in
    the named strain. DMSO is an input in this case. The remaining edges link respiration
    to observed growth and growth in the absence of oxygen to the environmental phenotype.
    The graph does not require DMSO in all anaerobes.
  target_ids:
  - METPO:1000603
  evidence_ids:
  - relations
  - processes
  - acceptor
  - curves
  - study
  - record
- assessment_id: former
  area: provenance
  topic: What happened to the earlier oxygen stress claims?
  outcome: supported
  summary: The earlier graph grouped low oxygen and no oxygen together and included
    six edges without excerpts. The inventory records the original references and
    reasons for each change. Oxygen injury and protective enzymes remain plausible
    in particular settings. They cannot be assigned to every population that grows
    without oxygen.
  target_ids:
  - METPO:1000603
  evidence_ids:
  - background
  - trace
  - terms
  - times
- assessment_id: evidence
  area: evidence
  topic: Can the measurements and interpretation be distinguished on the page?
  outcome: supported
  summary: The rendered record separates the two growth questions, reports the direction
    of the comparison, and leaves the electron path open. The article figures and
    archived descriptions can be traced from the source inventory. The related review
    addresses the narrower respiratory trait.
  target_ids:
  - METPO:1000603
  evidence_ids:
  - render
  - trace
  - previous
  - curves
  - model
findings: []
actions: []
links:
- research/anaerobic-respiratory-growth-sources-2026-12-28.json
- research/anaerobic-respiratory-growth-research-2026-12-28.md
- history/records/anaerobic/2026-12-28T000711Z-codex-b046ee.yaml
- data/traits/metabolism/dimethyl_sulfoxide_respiration.yaml
- research/dmso-causal-sources-2026-12-11.json
- research/traits/environment/anaerobic-deep-research-falcon.md
- reviews/structured/20261211T110924Z-dmso-native-genetics-membrane-activity/review.yaml
- research/dmso-causal-research-2026-12-11.md
limitations:
- This is a self-review using archived evidence. The full MR-1 article and its original
  Figures 2 and 5 were examined. The other six sources were checked through indexed
  titles and abstracts, including the chapter abstract.
- The fumarate and tagged-protein comparisons rely on the text because the supplementary
  plots were unavailable. The paper reports untagged complementation without showing
  data. No points were digitized.
- The three protein entries are unreviewed. Agreement with the genome translations
  does not independently certify the experimental stocks. The proposed electron path
  and energy yield remain unresolved.
- The former references that were set aside were not all available for direct rechecking.
  The inventory identifies their previous uses.
- The offline product check skipped 122 entries without adapters. Two optional priority
  assertions also failed on the parent revision.
tags:
- microbiology
- anaerobic-growth
- respiration
```
