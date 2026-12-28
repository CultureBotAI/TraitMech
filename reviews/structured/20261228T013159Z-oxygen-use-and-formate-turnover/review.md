# Oxygen use, tolerance and formate turnover in Escherichia coli

- Review: 20261228T013159Z-oxygen-use-and-formate-turnover
- Repository: CultureBotAI/TraitMech
- Started UTC: 2026-12-28T01:20:01Z
- Finished UTC: 2026-12-28T01:31:59Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The classification separates growth in oxygen from respiratory use of oxygen. The mechanistic example relates pyruvate cleavage to the supply of acetyl-CoA during fermentation. Oxygen consumption and transient formate release can occur in the same culture.

## Scope And Provenance

Review the three examples and both graphs, all earlier edges, the quantitative comparisons, the protein reference and both discussion questions.

Selection: The original graph inferred a growth classification from stress responses and contained disconnected nodes. Local biochemical and population measurements allow separate evaluation of respiration, fermentation and growth.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: git_commit at Git base da5630ff554b248b70711278461165fce50893af.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| METPO:1000601 | data/traits/environment/oxygen_preference.yaml | maintained | oxygen preference |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| validate strict | passed | True | METPO:1000601 | The maintained command completed successfully. |
| report exact synonyms | passed | True | METPO:1000601 | The maintained command completed successfully. |
| check pathway links | passed | True | METPO:1000601 | The maintained command completed successfully. |
| apply pathway context links | passed | True | METPO:1000601 | The maintained command completed successfully. |
| audit graphs | passed | True | METPO:1000601 | The maintained command completed successfully. |
| audit graph protein taxa | passed | True | METPO:1000601 | The maintained command completed successfully. |
| audit predicate domains | passed | True | METPO:1000601 | The maintained command completed successfully. |
| audit snippets | passed | True | METPO:1000601 | The maintained command completed successfully. |
| audit uniprot | passed | True | METPO:1000601 | The UniProt audit reported no findings for 654 uses. |
| ground nodes | passed | True | METPO:1000601 | The maintained command completed successfully. |
| ground predicates | passed | True | METPO:1000601 | The maintained command completed successfully. |
| audit proposals | passed | True | METPO:1000601 | The maintained command completed successfully. |
| check biolink coverage | passed | True | METPO:1000601 | The maintained command completed successfully. |
| gen pages | passed | True | METPO:1000601 | The maintained command completed successfully. |
| gen priority dashboard | passed | True | METPO:1000601 | The maintained command completed successfully. |
| gen discussions data | passed | True | METPO:1000601 | The discussion index gained two open questions about survival and the balance between formate release and consumption. |
| validate history | passed | True | METPO:1000601 | The maintained command completed successfully. |
| local ontology products | passed | True | METPO:1000601 | The local validator matched 362 canonical labels, one synonym and one exception. It skipped 122 entries without adapters. |
| audit writers | passed | True | METPO:1000601 | The maintained command completed successfully. |
| record validation | passed | True | METPO:1000601 | The updated record passed LinkML validation. |
| gen qc dashboard | passed | True | METPO:1000601 | The dashboard uses the current curation time. |
| focused tests | passed | True | METPO:1000601 | All 387 focused tests passed. They cover discussion anchors, snippets, guarded writes, graph checks and page rendering. |
| history recheck | passed | True | METPO:1000601 | History validation found zero invalid links. |
| strict recheck | passed | True | METPO:1000601 | Closed-schema validation of the updated record passed. |
| canonical structure | passed | True | METPO:1000601 | All 987 examples passed structural checks. Taxon resolution was checked separately using the pinned taxonomy. |
| discussion and provenance tests | passed | True | METPO:1000601 | A separate run passed all 45 tests on discussion anchors and data, curation events and offline snippet verification. Some also ran in the focused suite. |
| candidate | passed | True | METPO:1000601 | The candidate passed graph, coverage, predicate, discussion and excerpt checks. Validation rejected the deletion of a subject, predicate or evidence reference and the use of an invalid scope. |
| source check | passed | True | METPO:1000601 | The check verified 29 excerpts in 20 source passages and the original rows from three published tables. The inventory covers eleven prior edges, two citations and one prior example. |
| rendered | passed | True | METPO:1000601 | The generated page contains twenty nodes, nineteen edges, three organism examples and one protein example. The check covered the HTML, embedded graph data and evidence text. It did not exercise browser interactions. |
| taxonomy | passed | True | METPO:1000601 | All 987 examples resolved. The 88 existing label differences elsewhere are unchanged. The reviewed PflB example and the K-12 example both use taxon 83333. |
| qc | passed | True | METPO:1000601 | Full offline QC passed with two existing ENIGMA licence warnings. |
| committed inputs | passed | True | METPO:1000601 | All 155 recorded inputs match the local source commit. |
| Corpus priority tests | failed | False | METPO:1000601 | 39 tests passed. The two failed assertions expect zero recommendations to combine records and a message to that effect. Both fail on the preceding revision as well. |
| priority baseline | passed | True | METPO:1000601 | Only oxygen preference changed from DEEPEN_CAUSAL_GRAPH to ALREADY_DEEP. Both revisions yield the same 20 pH and salinity recommendations and both fail the same assertions. |

## Scientific And Domain Assessments

### What does oxygen preference describe?

identity: supported. Targets: METPO:1000601.

The record distinguishes a growth requirement from tolerance and the ability to respire oxygen. Survival alone cannot determine the category.

### Do the classes support a single ordering?

graph: supported. Targets: METPO:1000601.

The categories overlap. A facultative organism can grow aerobically and anaerobically. Strict anaerobiosis and microaerophily impose additional constraints.

### Which lineages support the examples?

grounding: supported. Targets: METPO:1000601.

One soil isolate shows tolerance. The two E. coli entries describe one species at different levels of taxonomic precision. The evidence does not transfer a K-12 enzyme to Lactovum.

### What did air change in the lyase assay?

graph: supported. Targets: METPO:1000601.

Air delayed the onset of activity in a preparation with multiple components. A threshold for oxygen inhibition in living cells cannot be read from that experiment.

### Which direction does the reaction take?

grounding: supported. Targets: METPO:1000601.

PflB enables cleavage in the presence of CoA. The graph follows the measured direction toward formate and acetyl-CoA and preserves the uncertainty in acetyl recovery.

### How does fermentation contribute to growth?

graph: supported. Targets: METPO:1000601.

The acetate branch uses acetyl-CoA and generates ATP. Growth declined in the acetate mutants without disappearing. Aerobic respiration supplies another route, and the two routes can overlap.

### Do the extracellular yields reconstruct lyase activity?

quantity: supported. Targets: METPO:1000601.

The three differences have different signs and magnitudes. They compare net products against a simplified balance. Subsequent use of formate or acetyl groups can alter the result.

### Does oxygen uptake exclude formate release?

quantity: supported. Targets: METPO:1000601.

One culture displayed both over the observation period. The timing of the formate maximum is approximate. Gas consumption over the experiment cannot identify the oxygen level experienced by an enzyme at that time.

### Does the negative activity assay resolve the KBM1084 product discrepancy?

evidence: supported. Targets: METPO:1000601.

The test and product measurements address different endpoints. Both readings are retained. The causal graph uses neither to claim complete loss of flux.

### How were earlier explanations evaluated?

provenance: supported. Targets: METPO:1000601.

Growth measurements replace inferences from stress defense. The prior oscillation study remains useful for changing environments. The source inventory records the reasons for replacing the earlier assertions.

### Do the displayed graphs match the record?

evidence: supported. Targets: METPO:1000601.

The two scopes, evidence, examples and discussion anchors match. Only this record changed in the exported corpus.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| record | data/traits/environment/oxygen_preference.yaml; Definition, examples, oxygen classes and pyruvate partition | supports | The phenotype concerns oxygen requirements or tolerance for growth. The two E. coli entries distinguish species from K-12. Lactovum gives a separate comparison. |
| previous | reviews/structured/20261211T220311Z-mixedacid-reaction-branches-and-assay-boundaries/review.yaml; Mixed-acid fermentation, pyruvate cleavage and product recovery | supports | The previous review separates the lyase from its activation system and cautions that the acetyl species were measured together. |
| background | research/traits/environment/oxygen_preference-deep-research-falcon.md; Oxygen availability and stress defense | supports | The earlier report discusses respiratory capacity and responses to stress. An antioxidant measurement cannot replace a growth comparison. |
| classes | https://pmc-oa-opendata.s3.amazonaws.com/PMC4743139.1/PMC4743139.1.xml; Introduction, definitions and treatment of anaerobes | supports | The authors distinguish respiratory use of oxygen from tolerance despite combining two groups for classification. |
| survival | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=42109033&amp;retmode=xml; Indexed abstract, survival without growth | supports | The review identifies survival without growth as a distinct outcome. |
| alternatives | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=7747938&amp;retmode=xml; Indexed abstract, routes available to E. coli | supports | Respiration with oxygen, respiration with other electron acceptors and fermentation can all support growth. |
| soil | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=15567280&amp;retmode=xml; Indexed abstract, anNAG3 | supports | Lactovum miscens grew in the presence of oxygen without significant uptake. The mechanistic interpretation of its products was indirect. |
| vent | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=22307509&amp;retmode=xml; Indexed abstract, strain P2D | supports | The authors identify a strict microaerophile using oxygen as its sole terminal acceptor. The abstract gives no full response curve. |
| lake | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=34198168&amp;retmode=xml; Indexed title and strain description | supports | The title explicitly calls the Lake Constance isolate strictly anaerobic. |
| oscillation | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&amp;id=39548707&amp;retmode=xml; Previous canonical reference, indexed abstract | supports | The oscillation study reports biomass and acetate responses. It cannot by itself establish growth with every alternative acceptor. |
| rates | https://pmc.ncbi.nlm.nih.gov/articles/PMC5845445/; Methods and Table 1 | supports | Glucose and xylose supported growth under both oxygen conditions. The treatment of pH differed. The Methods give the name BW21135. |
| balance | https://pmc.ncbi.nlm.nih.gov/articles/PMC5845445/; Table 1, product yields and carbon partition | supports | The differences between formate and the sum of acetate and ethanol are +0.08 and −0.07 mol per mole of glucose and xylose respectively. Flux analysis assigns the predominant pyruvate routes. |
| k12 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML; Tables 2 and 3, MG1655 | supports | MG1655 grew at 0.43 per hour without oxygen and 0.75 with oxygen. The anaerobic formate yield is 0.25 mol per mole of glucose below the combined acetate and ethanol yield. |
| assay | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML; Results, qualitative test and Table 2, KBM1084 | supports | The text describes undetectable products while Table 2 reports small positive yields. The qualitative lyase assay does not measure extracellular formate. |
| fractions | https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1969.tb00775.x; Printed pages 316, 317, 319 and 326 | supports | K-12 cell extracts supplied the enzyme fractions. Air extended the lag. Attributing the whole delay to an individual component would exceed the observation. |
| cleavage | https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1969.tb00775.x; Printed pages 322 and 324, Figures 6 and 7 | supports | CoA dependence and coupled product recovery support initial acetyl-CoA formation. Pyruvate disappearance tracked formate production. Recovery of acetyl products was incomplete. |
| turnover | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9558352/fullTextXML; Figure 5 caption, Results and Discussion | supports | MG1655 consumed oxygen under a changing atmosphere. Formate rose to about 3 mmol before falling. The report gives two timings for the change in direction. |
| entry | https://rest.uniprot.org/uniprotkb/P09373.json; P09373, K-12, entry 219 and sequence 2 | supports | The reviewed protein record identifies PflB, the reference reaction and family. It does not identify the sequence in the original fractionation study. |
| family | https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005949/; IPR005949, family and function | supports | The accession denotes a family with the relevant activity. |
| direction | https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008861; GO:0008861, reference equation | supports | The equation lists acetyl-CoA and formate to the left. The biochemical evidence establishes the direction in the graph. |
| lineage | https://rest.uniprot.org/taxonomy/83333.json; NCBITaxon:83333 and its parent | supports | The K-12 lineage is within E. coli. Its reference is distinct from the species-level example. |
| chemistry | ChEBI; CHEBI:15361, CHEBI:57287, CHEBI:57288, CHEBI:15740, CHEBI:15379 | supports | The grounded compounds distinguish pyruvate, coenzyme A, acetyl-CoA, formate and oxygen. |
| relations | RO; RO:0002233, RO:0002234, RO:0002327, RO:0002212 and RO:0002326 | supports | Reaction inputs, outputs, enzyme function and contributions to growth have different directions. |
| trace | research/oxygen_preference-formate-sources-2026-12-28.json; Source roles, passages, tables and earlier assertions | supports | The inventory accounts for the earlier graph, evidence and example. It identifies which earlier references were rechecked. |
| render | pages/traits/environment/oxygen_preference.html; Rendered evidence and graph data | supports | The page preserves both graphs, all nineteen edges, the K-12 protein, three examples and two discussion links. |

## Limits And Additional Notes

- This is an author self-review using archived materials. Several organism claims use indexed abstracts. The archived provider synthesis supplied context only.
- The measurements come from distinct strains, extracts and cultures. Net product contrasts are descriptive and do not measure the contribution of each pathway.
- The KBM1084 product discrepancy and the time of peak formate in MG1655 remain uncertain. The original supplementary activity figure was not independently reviewed.
- The offline product check skipped 122 entries without adapters. Two optional priority tests fail on both revisions. The taxonomy check retained 88 earlier label differences elsewhere.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261228T013159Z-oxygen-use-and-formate-turnover
kind: record
repository: CultureBotAI/TraitMech
title: Oxygen use, tolerance and formate turnover in Escherichia coli
started_at: '2026-12-28T01:20:01Z'
finished_at: '2026-12-28T01:31:59Z'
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
summary: The classification separates growth in oxygen from respiratory use of oxygen.
  The mechanistic example relates pyruvate cleavage to the supply of acetyl-CoA during
  fermentation. Oxygen consumption and transient formate release can occur in the
  same culture.
scope:
  description: Review the three examples and both graphs, all earlier edges, the quantitative
    comparisons, the protein reference and both discussion questions.
  selection: The original graph inferred a growth classification from stress responses
    and contained disconnected nodes. Local biochemical and population measurements
    allow separate evaluation of respiration, fermentation and growth.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - METPO:1000601
source:
  git_revision: da5630ff554b248b70711278461165fce50893af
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
    sha256: 48a832c5939f1c13a1ad97414d135b0d8117b30d94efdea0dfe4673a60adc6db
    role: context
  - path: app/dashboard/priority.json
    sha256: e927394402527c3c996ca92061122da1c2e785a7ce7e54fa30537fa7b1bd55d7
    role: context
  - path: app/discussions/data.js
    sha256: 36c879450e53aca256b686e5a9c46e704ff3a531afca250ce3c9572cace736a0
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
    sha256: 2d127239a1c30c3e4e320873ffb5efe5cca45a5108cfed893bea066e66d90894
    role: context
  - path: dashboard/index.html
    sha256: ae895a06f8fb022c02c6b21f82ebf130acec51b0b8de5e1bc6e3b8af0e139d36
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
    role: context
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
  - path: data/traits/environment/obligately_anaerobic.yaml
    sha256: 1b12125f8ec6d84631f89b837dd2568e670cdeca8997b3afabca31c122130a60
    role: context
  - path: data/traits/environment/oxygen_preference.yaml
    sha256: e8815540540e8de6c45f369ad799412fcc4b462a3486020abfabc11acdaa2754
    role: target
  - path: data/traits/metabolism/aerobic_respiration.yaml
    sha256: 84d448d338b597862d7cd0ec77e3c68bc3ceca8874e6fdd284920adac75e8fbc
    role: context
  - path: data/traits/metabolism/anaerobic_respiration.yaml
    sha256: 3c97929df4d9214ae89022e50bd7e7b3f8058c9bbce9994fa3ee42277e1e9dbb
    role: context
  - path: data/traits/metabolism/fermentation.yaml
    sha256: 5ae59f70f8f7a71806db0bac3a07c9773cef674b2677a1736545ee5321b91e0c
    role: context
  - path: data/traits/metabolism/mixed_acid_fermentation.yaml
    sha256: db01d31f9f5817aba8ad15ab533dd24be93d42c46cfc9c1852c2a40a5e8f5fb8
    role: context
  - path: data/traits/metabolism/respiration.yaml
    sha256: 469280df07d5148581ed1d62bb53bdea2479ce62713f642d0a8c794d576c5d4b
    role: context
  - path: data/traits/physiology/myzocytosis.yaml
    sha256: d5801516e4b91ee269dc05307207dbdc136d76014ed0bdbdba460fe4a807392d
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
  - path: history/records/mixed_acid_fermentation/2026-08-31T082503Z-codex-534254.yaml
    sha256: 98436e914450f7cc3822f7a6d2c690a90c7ed04586d119f821f40fbece6a9f2f
    role: context
  - path: history/records/mixed_acid_fermentation/2026-12-11T213706Z-codex-874380.yaml
    sha256: b948877979e28e5025ef055dd508c536351b3a4ebe190fa53e78c688e49f3d3c
    role: context
  - path: history/records/oxygen_preference/2026-12-28T012439Z-codex-125c6e.yaml
    sha256: 7db825e9761b2ef585ff1da7d2c06a92a302e99c361920a9b42dda733ee500dd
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
    sha256: 214b1666a7f10a1649f7ae044de356d676f82106bda1c34f7fe6276f3dc9caae
    role: context
  - path: pages/category/ecology.html
    sha256: 3177af741e2574314ba3fa42b298d48f51d677a1056101fc4c38eb61a5d95d80
    role: context
  - path: pages/category/environment.html
    sha256: b838d14d5db8490c427bf19040d45260b97be856f39c964acf0bf464204285ac
    role: context
  - path: pages/category/genomics.html
    sha256: e15c467974494b8d2f1e8337cbbc6871e426d1b63523e034c84f440b2a12ee4d
    role: context
  - path: pages/category/metabolism.html
    sha256: b8a8f789fb61f72a1533e233b19eda2d34a1881cfd4b13d40609eb32d56afe56
    role: context
  - path: pages/category/morphology.html
    sha256: 6d1e7fec83c2fe246fb8f48855477681c43e8c6acaf5ce265f81ff745e7da8b3
    role: context
  - path: pages/category/observation.html
    sha256: 8a4d4c98dfacc6de3db1523a184d78cfcfa1c45798dda38e7c6f0ce18d0514db
    role: context
  - path: pages/category/other.html
    sha256: dfb153e361b4d947e4216bd3e3c4a6862b32fe46ec5eab376638ae930cd43a41
    role: context
  - path: pages/category/physiology.html
    sha256: ca83ba671b544240ef1555a7cdeb5a9a320b09796b2e6578aa44846e826dbd95
    role: context
  - path: pages/category/quantitative_property.html
    sha256: 8647efe02a7039193531360f88313838c9bc4891f75311513b08d01cda5f5d00
    role: context
  - path: pages/category/upper.html
    sha256: 9086bce3563de684d33ad62db1f17b5fdf708ffc9a76af121f23b565983025e3
    role: context
  - path: pages/data/traits.json
    sha256: f771d47a25565929660f686ab68e000b8d7bf3aa70d1ee1bad2aa2ff6b7d3bf6
    role: context
  - path: pages/graph.html
    sha256: 922a372c8ff5cd36c6e00d0767850f66e60b3ef72eec59c37837b9dc8d5cc358
    role: context
  - path: pages/index.html
    sha256: b4790308b9f452e9b77dd8bdba5a83a19ec26ddc89b457371c85a4ff4183738b
    role: context
  - path: pages/map.html
    sha256: f182f4a66ad003657813c9b96cca8df1943480d8d493c0d99961daa6015888c9
    role: context
  - path: pages/sequence-map.html
    sha256: e4c897c5a7c1e928e46ee5a094428081c35b6860e72ae79cb256c5e6e613347a
    role: context
  - path: pages/traits/environment/oxygen_preference.html
    sha256: 6806d7a5abeb4e8508bdf3c589897ed067337b451fa9389ae7009554f3e030dc
    role: context
  - path: pages/traits/metabolism/mixed_acid_fermentation.html
    sha256: 7f28fe5e991ea816ef83975f90c5a27c5e9fd4a259a1e3152eb5dee25961375e
    role: context
  - path: pages/umap.html
    sha256: e5e6441f89ff949d4c30e90b4c42c758b85503d7173cfd4dff5d667e84ab85b7
    role: context
  - path: reports/biolink_coverage.tsv
    sha256: 8af9c1d6f40b39fbd687dbf7eef5ecab9aede30c0c8131b2fba9898a2615b2e0
    role: context
  - path: reports/causal_graph_audit.tsv
    sha256: 0e325363dd16317cd700fd3346e400d41ffd8e66dcff725890cdad67d94be363
    role: context
  - path: reports/causal_graph_connectivity.tsv
    sha256: 0c89e61898b7b24b90412ba23ab39846740829d1b425bc0573979b14ebdf9e5d
    role: context
  - path: reports/causal_grounding_exactness.tsv
    sha256: 310fcc21313d9cf6d4251952c05fe2699ea1d64720628caa2c97c31bf557e321
    role: context
  - path: reports/exact_synonym_collisions.tsv
    sha256: 8d80571958203970af00b9591156d731d7149f72ac7310e854869cdc03fc9503
    role: context
  - path: reports/graph_protein_taxon_coverage.tsv
    sha256: ad26f82b61d766b4d8e800607beb14aa76d32992de7e3b22fb2d0853501f174a
    role: context
  - path: reports/metpo_2026_06_12_active_review.tsv
    sha256: 45e9c6471475635ba1f2602cd636a119d490f5dbd8dd6ac8af1aab89a321379f
    role: context
  - path: reports/node_grounding_residual.tsv
    sha256: 5b9d0a7f3d16f5cadf0620595252e496cbe7926087dbec4abfcba936cbfd6bf5
    role: context
  - path: reports/ontology_snapshot_manifest.tsv
    sha256: 4a157279a8c4e3fc2afb5382a45c31961991bbd1f330f26d0061b0cfd0b4d213
    role: context
  - path: reports/predicate_grounding_residual.tsv
    sha256: 715f77c03862ebb54b6249c3f844ddb2994733bfc25a130cad3cd88b68641074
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
    sha256: 72a9df0ad31561fc75e338c23f37b2d19b557459e59b986c44dc146e28b21fd9
    role: context
  - path: research/aerobic-growth-coupling-research-2026-12-28.md
    sha256: f4e7dc46c73f3e480dc9f297e65dac80c9f133f763080a54f27ab8a6d86f5a8e
    role: context
  - path: research/aerobic-growth-coupling-sources-2026-12-28.json
    sha256: b8782832a17bd2a088cb490c387272f83ef40a69a748049038013977b07c951b
    role: context
  - path: research/anaerobic-respiratory-growth-research-2026-12-28.md
    sha256: 1cac2627fbe4c612795e514af256547cefb1004ad62a10ac513debcb1f64e35f
    role: context
  - path: research/anaerobic-respiratory-growth-sources-2026-12-28.json
    sha256: d2f846b78da00d5b6877ed2d68879d38699df4ee203daa4c79d4aba613464e57
    role: context
  - path: research/facultative_oxygen_preference-respiration-research-2026-12-28.md
    sha256: 094e3471ec847e36afb991109dfe25572ffe36e2c04da026c46deca13beb08b4
    role: context
  - path: research/facultative_oxygen_preference-respiration-sources-2026-12-28.json
    sha256: e0252f94affba33b4194e22b6124096f631e0486d1558e33ca3eb221e2cb8de8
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
  - path: research/mixedacid-causal-research-2026-12-11.md
    sha256: c45f6efe9554842c4b3028371aae55eb7a221e15a355897c6d752a22493d9c8f
    role: context
  - path: research/mixedacid-causal-sources-2026-12-11.json
    sha256: aa79f5a2e2c7aeaf2411b566bcee6bacc97b002610409687ef9cd117b064bee6
    role: context
  - path: research/myzocytosis-conduit-sources-2026-12-27.json
    sha256: 4ee2c7913137ab06f05dd7d82091f269c89fbfaa45ebfca21a438116ef9d1bb9
    role: context
  - path: research/myzocytosis-geometry-sources-2026-12-27.json
    sha256: 89d45d48dd91fa5f245f203cd6596c7530d26581c11cfe5481efdad62040ae8d
    role: context
  - path: research/oxygen_preference-formate-research-2026-12-28.md
    sha256: 5c280fd612ffff403c6845c9156c52e5ab8319c8a3c917361ec99ffc070c5986
    role: context
  - path: research/oxygen_preference-formate-sources-2026-12-28.json
    sha256: c82426b0c7f8d3f88d59eb82463025a4979b7c4af0bc9312bc7e2c75bc6f0b6b
    role: context
  - path: research/traits/environment/oxygen_preference-deep-research-falcon.md
    sha256: 7652f996d6e0d4e3df5588844ec6858738265684d5ac3024a95b820d595c524a
    role: context
  - path: reviews/structured/20261211T220311Z-mixedacid-reaction-branches-and-assay-boundaries/review.md
    sha256: 005efc4734618cdde949279a6d2cfde661027a91401244f4d3fb9b3077a590b0
    role: context
  - path: reviews/structured/20261211T220311Z-mixedacid-reaction-branches-and-assay-boundaries/review.yaml
    sha256: 00368fdfb54d5465bfa9e8e9e033623443e5cce6362180bbb9243822bee0c897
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
  - path: reviews/structured/20261228T011522Z-facultative-growth-and-nitrogen-gases/review.md
    sha256: 98aec94a13247c99ef3cf64c64776caf48647d9e315239b2c2630de068261e93
    role: context
  - path: reviews/structured/20261228T011522Z-facultative-growth-and-nitrogen-gases/review.yaml
    sha256: 74e4f4a99e5dc2d1ddc843c1f4489ab0b90e4e182bb43f429dad680868d3f42c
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
  target_id: METPO:1000601
  path: data/traits/environment/oxygen_preference.yaml
  label: oxygen preference
  ownership_note: Separate oxygen requirement, tolerance and use. Check evidence for
    oxygen-sensitive pyruvate cleavage and compare formate release with growth in
    E. coli.
checks:
- check_id: validate-strict
  name: validate strict
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just validate-strict
  exit_code: 0
  expected_exit_code: 0
- check_id: report-exact-synonyms
  name: report exact synonyms
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just report-exact-synonyms $LOCAL_RESEARCH/ontology-locked-20261212
  exit_code: 0
  expected_exit_code: 0
- check_id: check-pathway-links
  name: check pathway links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just check-pathway-links
  exit_code: 0
  expected_exit_code: 0
- check_id: apply-pathway-context-links
  name: apply pathway context links
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just apply-pathway-context-links
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graphs
  name: audit graphs
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just audit-graphs
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-graph-protein-taxa
  name: audit graph protein taxa
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just audit-graph-protein-taxa
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-predicate-domains
  name: audit predicate domains
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just audit-predicate-domains
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-snippets
  name: audit snippets
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just audit-snippets
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-uniprot
  name: audit uniprot
  status: passed
  required: true
  summary: The UniProt audit reported no findings for 654 uses.
  target_ids:
  - METPO:1000601
  command: just audit-uniprot --merge-existing
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-nodes
  name: ground nodes
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just ground-nodes
  exit_code: 0
  expected_exit_code: 0
- check_id: ground-predicates
  name: ground predicates
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just ground-predicates
  exit_code: 0
  expected_exit_code: 0
- check_id: audit-proposals
  name: audit proposals
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just audit-proposals
  exit_code: 0
  expected_exit_code: 0
- check_id: check-biolink-coverage
  name: check biolink coverage
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just check-biolink-coverage
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-pages
  name: gen pages
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just gen-pages
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-priority-dashboard
  name: gen priority dashboard
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
  command: just gen-priority-dashboard
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-discussions-data
  name: gen discussions data
  status: passed
  required: true
  summary: The discussion index gained two open questions about survival and the balance
    between formate release and consumption.
  target_ids:
  - METPO:1000601
  command: just gen-discussions-data
  exit_code: 0
  expected_exit_code: 0
- check_id: validate-history
  name: validate history
  status: passed
  required: true
  summary: The maintained command completed successfully.
  target_ids:
  - METPO:1000601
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
  - METPO:1000601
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
  - METPO:1000601
  command: just audit-writers
  exit_code: 0
  expected_exit_code: 0
- check_id: record-validation
  name: record validation
  status: passed
  required: true
  summary: The updated record passed LinkML validation.
  target_ids:
  - METPO:1000601
  command: just validate data/traits/environment/oxygen_preference.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: gen-qc-dashboard
  name: gen qc dashboard
  status: passed
  required: true
  summary: The dashboard uses the current curation time.
  target_ids:
  - METPO:1000601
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
  - METPO:1000601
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
  - METPO:1000601
  command: just validate-history
  exit_code: 0
  expected_exit_code: 0
- check_id: strict-recheck
  name: strict recheck
  status: passed
  required: true
  summary: Closed-schema validation of the updated record passed.
  target_ids:
  - METPO:1000601
  command: just validate-strict data/traits/environment/oxygen_preference.yaml
  exit_code: 0
  expected_exit_code: 0
- check_id: canonical-structure
  name: canonical structure
  status: passed
  required: true
  summary: All 987 examples passed structural checks. Taxon resolution was checked
    separately using the pinned taxonomy.
  target_ids:
  - METPO:1000601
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
  - METPO:1000601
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
  - METPO:1000601
  command: Validate the candidate and four invalid variants
  exit_code: 0
  expected_exit_code: 0
- check_id: source-check
  name: source check
  status: passed
  required: true
  summary: The check verified 29 excerpts in 20 source passages and the original rows
    from three published tables. The inventory covers eleven prior edges, two citations
    and one prior example.
  target_ids:
  - METPO:1000601
  command: Reparse XML, HTML and the two-column PDF and compare the tables
  exit_code: 0
  expected_exit_code: 0
- check_id: rendered
  name: rendered
  status: passed
  required: true
  summary: The generated page contains twenty nodes, nineteen edges, three organism
    examples and one protein example. The check covered the HTML, embedded graph data
    and evidence text. It did not exercise browser interactions.
  target_ids:
  - METPO:1000601
  command: Compare both rendered graphs and the discussion data with the record
  exit_code: 0
  expected_exit_code: 0
- check_id: taxonomy
  name: taxonomy
  status: passed
  required: true
  summary: All 987 examples resolved. The 88 existing label differences elsewhere
    are unchanged. The reviewed PflB example and the K-12 example both use taxon 83333.
  target_ids:
  - METPO:1000601
  command: Check identifiers and scientific names in the pinned taxonomy
  exit_code: 0
  expected_exit_code: 0
- check_id: qc
  name: qc
  status: passed
  required: true
  summary: Full offline QC passed with two existing ENIGMA licence warnings.
  target_ids:
  - METPO:1000601
  command: just qc
  exit_code: 0
  expected_exit_code: 0
- check_id: committed-inputs
  name: committed inputs
  status: passed
  required: true
  summary: All 155 recorded inputs match the local source commit.
  target_ids:
  - METPO:1000601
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
  - METPO:1000601
  command: uv run --offline pytest -q --tb=short tests/test_trait_priority.py
  exit_code: 1
  expected_exit_code: 0
- check_id: priority-baseline
  name: priority baseline
  status: passed
  required: true
  summary: Only oxygen preference changed from DEEPEN_CAUSAL_GRAPH to ALREADY_DEEP.
    Both revisions yield the same 20 pH and salinity recommendations and both fail
    the same assertions.
  target_ids:
  - METPO:1000601
  command: Compare the two sets of priority data and repeat both failed assertions
    on the parent and current revisions
  exit_code: 0
  expected_exit_code: 0
evidence:
- evidence_id: record
  kind: record_content
  reference: data/traits/environment/oxygen_preference.yaml
  locator: Definition, examples, oxygen classes and pyruvate partition
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The phenotype concerns oxygen requirements or tolerance for growth. The
    two E. coli entries distinguish species from K-12. Lactovum gives a separate comparison.
  snapshot_sha256: e8815540540e8de6c45f369ad799412fcc4b462a3486020abfabc11acdaa2754
- evidence_id: previous
  kind: prior_review
  reference: reviews/structured/20261211T220311Z-mixedacid-reaction-branches-and-assay-boundaries/review.yaml
  locator: Mixed-acid fermentation, pyruvate cleavage and product recovery
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The previous review separates the lyase from its activation system and
    cautions that the acetyl species were measured together.
  snapshot_sha256: 00368fdfb54d5465bfa9e8e9e033623443e5cce6362180bbb9243822bee0c897
- evidence_id: background
  kind: record_content
  reference: research/traits/environment/oxygen_preference-deep-research-falcon.md
  locator: Oxygen availability and stress defense
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The earlier report discusses respiratory capacity and responses to stress.
    An antioxidant measurement cannot replace a growth comparison.
  snapshot_sha256: 7652f996d6e0d4e3df5588844ec6858738265684d5ac3024a95b820d595c524a
- evidence_id: classes
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC4743139.1/PMC4743139.1.xml
  locator: Introduction, definitions and treatment of anaerobes
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The authors distinguish respiratory use of oxygen from tolerance despite
    combining two groups for classification.
  snapshot_sha256: e709017599469074eb49aee0d45af0ee5f84a114a9f24a5d901977d2d420e2b0
- evidence_id: survival
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=42109033&retmode=xml
  locator: Indexed abstract, survival without growth
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The review identifies survival without growth as a distinct outcome.
  snapshot_sha256: 48f7a92d81767df1c91101e76daf60cb92127c4470bc4ca6d030a24be4edf8d7
- evidence_id: alternatives
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7747938&retmode=xml
  locator: Indexed abstract, routes available to E. coli
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: Respiration with oxygen, respiration with other electron acceptors and
    fermentation can all support growth.
  snapshot_sha256: 1a9e824a9f5ea4e7cce26c3a31913bfee023671b44f0fd18d1dd1dd67e2a03a9
- evidence_id: soil
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=15567280&retmode=xml
  locator: Indexed abstract, anNAG3
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: Lactovum miscens grew in the presence of oxygen without significant uptake.
    The mechanistic interpretation of its products was indirect.
  snapshot_sha256: 03f4a1a8d841107bf18fa4bbdb130fb82d6cfe9621da7fc44e80f6f3fcb52191
- evidence_id: vent
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22307509&retmode=xml
  locator: Indexed abstract, strain P2D
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The authors identify a strict microaerophile using oxygen as its sole terminal
    acceptor. The abstract gives no full response curve.
  snapshot_sha256: 22d57c519b741253d257f1eac1d88e29eb415c4988b24b27fb1a3d3bd02bf9ac
- evidence_id: lake
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=34198168&retmode=xml
  locator: Indexed title and strain description
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The title explicitly calls the Lake Constance isolate strictly anaerobic.
  snapshot_sha256: f4e9b5cf7b5251bae4f3aa1ba58ec86550951bd78fea4ca3399c2451a5f0ce08
- evidence_id: oscillation
  kind: primary_source
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=39548707&retmode=xml
  locator: Previous canonical reference, indexed abstract
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The oscillation study reports biomass and acetate responses. It cannot
    by itself establish growth with every alternative acceptor.
  snapshot_sha256: 60d42def287a9b72f5a22eebd9d899c7937d6dc3a7a7e69384c098a76566d7e6
- evidence_id: rates
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5845445/
  locator: Methods and Table 1
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: Glucose and xylose supported growth under both oxygen conditions. The treatment
    of pH differed. The Methods give the name BW21135.
  snapshot_sha256: 4734a6e2184c52ea17aadc719529c0f51b40e952d664387464afe85369a76f6b
- evidence_id: balance
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC5845445/
  locator: Table 1, product yields and carbon partition
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The differences between formate and the sum of acetate and ethanol are
    +0.08 and −0.07 mol per mole of glucose and xylose respectively. Flux analysis
    assigns the predominant pyruvate routes.
  snapshot_sha256: 4734a6e2184c52ea17aadc719529c0f51b40e952d664387464afe85369a76f6b
- evidence_id: k12
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML
  locator: Tables 2 and 3, MG1655
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: MG1655 grew at 0.43 per hour without oxygen and 0.75 with oxygen. The anaerobic
    formate yield is 0.25 mol per mole of glucose below the combined acetate and ethanol
    yield.
  snapshot_sha256: c3e4ee9d44393214db5b1beeea15e2c5c91205a04ab7ee59f25b86d72564d954
- evidence_id: assay
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7047895/fullTextXML
  locator: Results, qualitative test and Table 2, KBM1084
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The text describes undetectable products while Table 2 reports small positive
    yields. The qualitative lyase assay does not measure extracellular formate.
  snapshot_sha256: c3e4ee9d44393214db5b1beeea15e2c5c91205a04ab7ee59f25b86d72564d954
- evidence_id: fractions
  kind: primary_source
  reference: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1969.tb00775.x
  locator: Printed pages 316, 317, 319 and 326
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: K-12 cell extracts supplied the enzyme fractions. Air extended the lag.
    Attributing the whole delay to an individual component would exceed the observation.
  snapshot_sha256: 05e141d991f8aee7ce5d2bbff2145e1ac72a0e839a69cd0a2523587ad7e28c72
- evidence_id: cleavage
  kind: primary_source
  reference: https://api.wiley.com/onlinelibrary/tdm/v1/articles/10.1111%2Fj.1432-1033.1969.tb00775.x
  locator: Printed pages 322 and 324, Figures 6 and 7
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: CoA dependence and coupled product recovery support initial acetyl-CoA
    formation. Pyruvate disappearance tracked formate production. Recovery of acetyl
    products was incomplete.
  snapshot_sha256: 05e141d991f8aee7ce5d2bbff2145e1ac72a0e839a69cd0a2523587ad7e28c72
- evidence_id: turnover
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9558352/fullTextXML
  locator: Figure 5 caption, Results and Discussion
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: MG1655 consumed oxygen under a changing atmosphere. Formate rose to about
    3 mmol before falling. The report gives two timings for the change in direction.
  snapshot_sha256: 451b499c86e439c096a2c0b10636f157805a068603497f060af84287f2c79432
- evidence_id: entry
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/P09373.json
  locator: P09373, K-12, entry 219 and sequence 2
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The reviewed protein record identifies PflB, the reference reaction and
    family. It does not identify the sequence in the original fractionation study.
  snapshot_sha256: 5079cadedae0f4879c59e9317e9ad69fd14bdd2598915bc2e7f80c312796fb63
- evidence_id: family
  kind: database
  reference: https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR005949/
  locator: IPR005949, family and function
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The accession denotes a family with the relevant activity.
  snapshot_sha256: 84554bc7d4308c006720c108aed493cc0ec0488c4e786bac9d964be572a10acc
- evidence_id: direction
  kind: database
  reference: https://www.ebi.ac.uk/ols4/api/ontologies/go/terms?obo_id=GO%3A0008861
  locator: GO:0008861, reference equation
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The equation lists acetyl-CoA and formate to the left. The biochemical
    evidence establishes the direction in the graph.
  snapshot_sha256: 39b882155db35b7e6ef9c741d5b41c6546edf360253db71af2a3cca359246609
- evidence_id: lineage
  kind: database
  reference: https://rest.uniprot.org/taxonomy/83333.json
  locator: NCBITaxon:83333 and its parent
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The K-12 lineage is within E. coli. Its reference is distinct from the
    species-level example.
  snapshot_sha256: 83c59ae9694d1874b8a175d7ce7608f77f5688d35adf307a0859dbb20f9e1c17
- evidence_id: chemistry
  kind: database
  reference: ChEBI
  locator: CHEBI:15361, CHEBI:57287, CHEBI:57288, CHEBI:15740, CHEBI:15379
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The grounded compounds distinguish pyruvate, coenzyme A, acetyl-CoA, formate
    and oxygen.
  snapshot_sha256: dabc949efd44a9778307ff76cefa227cf0c8ec4e0dcb83c15dc9fb2bbac6703f
- evidence_id: relations
  kind: database
  reference: RO
  locator: RO:0002233, RO:0002234, RO:0002327, RO:0002212 and RO:0002326
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: Reaction inputs, outputs, enzyme function and contributions to growth have
    different directions.
  snapshot_sha256: e34a2ea60fc15114edd4494c912ac0558ae51d31a1e5d62c6c0db0dac9e90449
- evidence_id: trace
  kind: record_content
  reference: research/oxygen_preference-formate-sources-2026-12-28.json
  locator: Source roles, passages, tables and earlier assertions
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The inventory accounts for the earlier graph, evidence and example. It
    identifies which earlier references were rechecked.
  snapshot_sha256: c82426b0c7f8d3f88d59eb82463025a4979b7c4af0bc9312bc7e2c75bc6f0b6b
- evidence_id: render
  kind: record_content
  reference: pages/traits/environment/oxygen_preference.html
  locator: Rendered evidence and graph data
  accessed_at: '2026-12-28T01:31:59Z'
  support: supports
  summary: The page preserves both graphs, all nineteen edges, the K-12 protein, three
    examples and two discussion links.
  snapshot_sha256: 6806d7a5abeb4e8508bdf3c589897ed067337b451fa9389ae7009554f3e030dc
assessments:
- assessment_id: definition
  area: identity
  topic: What does oxygen preference describe?
  outcome: supported
  summary: The record distinguishes a growth requirement from tolerance and the ability
    to respire oxygen. Survival alone cannot determine the category.
  target_ids:
  - METPO:1000601
  evidence_ids:
  - record
  - classes
  - survival
- assessment_id: categories
  area: graph
  topic: Do the classes support a single ordering?
  outcome: supported
  summary: The categories overlap. A facultative organism can grow aerobically and
    anaerobically. Strict anaerobiosis and microaerophily impose additional constraints.
  target_ids:
  - METPO:1000601
  evidence_ids:
  - classes
  - alternatives
  - lake
  - vent
- assessment_id: examples
  area: grounding
  topic: Which lineages support the examples?
  outcome: supported
  summary: One soil isolate shows tolerance. The two E. coli entries describe one
    species at different levels of taxonomic precision. The evidence does not transfer
    a K-12 enzyme to Lactovum.
  target_ids:
  - METPO:1000601
  evidence_ids:
  - soil
  - rates
  - k12
  - entry
  - lineage
- assessment_id: oxygen
  area: graph
  topic: What did air change in the lyase assay?
  outcome: supported
  summary: Air delayed the onset of activity in a preparation with multiple components.
    A threshold for oxygen inhibition in living cells cannot be read from that experiment.
  target_ids:
  - METPO:1000601
  evidence_ids:
  - fractions
  - previous
- assessment_id: reaction
  area: grounding
  topic: Which direction does the reaction take?
  outcome: supported
  summary: PflB enables cleavage in the presence of CoA. The graph follows the measured
    direction toward formate and acetyl-CoA and preserves the uncertainty in acetyl
    recovery.
  target_ids:
  - METPO:1000601
  evidence_ids:
  - entry
  - family
  - direction
  - cleavage
  - chemistry
  - relations
- assessment_id: growth
  area: graph
  topic: How does fermentation contribute to growth?
  outcome: supported
  summary: The acetate branch uses acetyl-CoA and generates ATP. Growth declined in
    the acetate mutants without disappearing. Aerobic respiration supplies another
    route, and the two routes can overlap.
  target_ids:
  - METPO:1000601
  evidence_ids:
  - k12
  - alternatives
  - turnover
  - balance
- assessment_id: recovery
  area: quantity
  topic: Do the extracellular yields reconstruct lyase activity?
  outcome: supported
  summary: The three differences have different signs and magnitudes. They compare
    net products against a simplified balance. Subsequent use of formate or acetyl
    groups can alter the result.
  target_ids:
  - METPO:1000601
  evidence_ids:
  - balance
  - k12
  - assay
  - trace
- assessment_id: time
  area: quantity
  topic: Does oxygen uptake exclude formate release?
  outcome: supported
  summary: One culture displayed both over the observation period. The timing of the
    formate maximum is approximate. Gas consumption over the experiment cannot identify
    the oxygen level experienced by an enzyme at that time.
  target_ids:
  - METPO:1000601
  evidence_ids:
  - turnover
  - fractions
- assessment_id: contradiction
  area: evidence
  topic: Does the negative activity assay resolve the KBM1084 product discrepancy?
  outcome: supported
  summary: The test and product measurements address different endpoints. Both readings
    are retained. The causal graph uses neither to claim complete loss of flux.
  target_ids:
  - METPO:1000601
  evidence_ids:
  - assay
  - trace
- assessment_id: prior
  area: provenance
  topic: How were earlier explanations evaluated?
  outcome: supported
  summary: Growth measurements replace inferences from stress defense. The prior oscillation
    study remains useful for changing environments. The source inventory records the
    reasons for replacing the earlier assertions.
  target_ids:
  - METPO:1000601
  evidence_ids:
  - oscillation
  - background
  - trace
  - survival
- assessment_id: display
  area: evidence
  topic: Do the displayed graphs match the record?
  outcome: supported
  summary: The two scopes, evidence, examples and discussion anchors match. Only this
    record changed in the exported corpus.
  target_ids:
  - METPO:1000601
  evidence_ids:
  - render
  - trace
  - record
findings: []
actions: []
links:
- research/oxygen_preference-formate-sources-2026-12-28.json
- research/oxygen_preference-formate-research-2026-12-28.md
- history/records/oxygen_preference/2026-12-28T012439Z-codex-125c6e.yaml
- data/traits/metabolism/mixed_acid_fermentation.yaml
- research/mixedacid-causal-sources-2026-12-11.json
- research/traits/environment/oxygen_preference-deep-research-falcon.md
- reviews/structured/20261211T220311Z-mixedacid-reaction-branches-and-assay-boundaries/review.yaml
- research/mixedacid-causal-research-2026-12-11.md
- research/aerobic-growth-coupling-sources-2026-12-28.json
- research/facultatively_anaerobic-acetate-sources-2026-12-28.json
limitations:
- This is an author self-review using archived materials. Several organism claims
  use indexed abstracts. The archived provider synthesis supplied context only.
- The measurements come from distinct strains, extracts and cultures. Net product
  contrasts are descriptive and do not measure the contribution of each pathway.
- The KBM1084 product discrepancy and the time of peak formate in MG1655 remain uncertain.
  The original supplementary activity figure was not independently reviewed.
- The offline product check skipped 122 entries without adapters. Two optional priority
  tests fail on both revisions. The taxonomy check retained 88 earlier label differences
  elsewhere.
tags:
- microbiology
- oxygen-preference
- formate
```
